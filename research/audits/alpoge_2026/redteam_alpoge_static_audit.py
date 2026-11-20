#!/usr/bin/env python3
"""
Red-Team Static & Structural Audit Scanner for Alpoge (2026) Lean 4 RH/GRH Proof Mirror.

Performs:
  1. Comment- and string-stripped Lean 4 lexical scan across all .lean files.
  2. Exact transitive import closure from Main.lean and Statements.lean.
  3. Detection of soundness-breaking or suspicious constructs:
     - sorry / admit / sorryAx
     - custom `axiom` declarations
     - `unsafe`, `@[implemented_by]`, `@[extern]`, `@[csimp]`
     - `native_decide`, `ofReduceBool`, `trustCompiler`
     - environment/kernel manipulation (`addDecl`, `addAndCompile`, `setEnv`, `modifyEnv`, `Environment.add`)
     - metaprogramming (`elab`, `macro`, `syntax`, `Lean.Meta`)
     - shadowing of `RiemannHypothesis`, `riemannZeta`, `DirichletCharacter.LFunction`
  4. Built-in `--self-test` mode with synthetic positive/negative fixtures.

Exits 0 if and only if ZERO critical soundness constructs are found inside Main's transitive closure.
"""

from __future__ import annotations

import argparse
import collections
import concurrent.futures
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Categories classified as CRITICAL (fatal soundness breach if inside Main's transitive closure)
CRITICAL_CATEGORIES = {
    "sorry_or_admit",
    "custom_axiom",
    "unsafe_or_ffi",
    "native_decide_or_compiler",
    "env_manipulation",
    "target_shadowing",
}

# Categories classified as REVIEW (not automatically unsound, but require manual inspection)
REVIEW_CATEGORIES = {
    "metaprogramming",
}

PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("sorry_or_admit", re.compile(r"\b(?:sorry|admit|sorryAx)\b")),
    # Matches Lean `axiom` declaration at statement start (with optional visibility/attributes)
    (
        "custom_axiom",
        re.compile(r"(?m)^\s*(?:(?:private|protected|noncomputable|unsafe)\s+)*axiom\s+"),
    ),
    (
        "unsafe_or_ffi",
        re.compile(
            r"(?:\bunsafe\b|(?:@\[|attribute\s+\[)[^\]]*\b(?:implemented_by|extern|csimp)\b)"
        ),
    ),
    (
        "native_decide_or_compiler",
        re.compile(r"\b(?:native_decide|ofReduceBool|trustCompiler|skipKernelTC)\b"),
    ),
    (
        "env_manipulation",
        re.compile(
            r"\b(?:addDecl|addAndCompile|addDeclWithoutChecking|setEnv|modifyEnv|Environment\.add|mkSorry|evalSorry|axiomDecl)\b"
        ),
    ),
    (
        "target_shadowing",
        re.compile(
            r"(?m)^\s*(?:(?:private|protected|noncomputable|abbrev|def|theorem|lemma|opaque)\s+)+"
            r"(?:RiemannHypothesis|riemannZeta|DirichletCharacter\.LFunction)\b"
        ),
    ),
    (
        "metaprogramming",
        re.compile(
            r"(?m)^\s*(?:(?:private|protected|local|scoped)\s+)*(?:elab|elab_rules|macro|macro_rules|syntax|declare_syntax_cat)\b"
        ),
    ),
]

IMPORT_RE = re.compile(r"(?m)^\s*(?:public\s+)?import\s+([^\s]+)")


def strip_lean_comments_and_strings(text: str) -> str:
    """
    Strip Lean 4 `--` line comments, nested `/- ... -/` block comments,
    and double-quoted string literals, preserving newline positions so line numbers match.
    """
    out: List[str] = []
    n = len(text)
    i = 0
    block_depth = 0
    in_string = False

    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""

        if in_string:
            if ch == "\\" and i + 1 < n:
                out.append("  ")
                i += 2
                continue
            if ch == '"':
                in_string = False
                out.append(" ")
                i += 1
                continue
            out.append("\n" if ch == "\n" else " ")
            i += 1
            continue

        if block_depth > 0:
            if ch == "/" and nxt == "-":
                block_depth += 1
                out.append("  ")
                i += 2
                continue
            if ch == "-" and nxt == "/":
                block_depth -= 1
                out.append("  ")
                i += 2
                continue
            out.append("\n" if ch == "\n" else " ")
            i += 1
            continue

        # Normal code state
        if ch == "-" and nxt == "-":
            # Line comment until newline
            while i < n and text[i] != "\n":
                out.append(" ")
                i += 1
            continue
        if ch == "/" and nxt == "-":
            block_depth = 1
            out.append("  ")
            i += 2
            continue
        if ch == '"':
            in_string = True
            out.append(" ")
            i += 1
            continue

        out.append(ch)
        i += 1

    return "".join(out)


def module_name_from_path(src_root: Path, file_path: Path) -> str:
    rel = file_path.relative_to(src_root).with_suffix("")
    return ".".join(rel.parts)


def win_long_path(p: Path) -> str:
    s = str(p.resolve())
    if os.name == "nt" and not s.startswith("\\\\?\\"):
        return "\\\\?\\" + s
    return s


def scan_chunk(args: Tuple[str, List[str]]) -> List[dict]:
    src_root_str, rel_paths = args
    src_root = Path(src_root_str)
    results: List[dict] = []

    for rel_str in rel_paths:
        fpath = src_root / rel_str
        mod = ".".join(Path(rel_str).with_suffix("").parts)
        try:
            with open(win_long_path(fpath), "r", encoding="utf-8", errors="replace") as fh:
                raw = fh.read()
        except Exception as exc:
            results.append({"mod": mod, "rel": rel_str, "error": str(exc), "lines": 0, "imports": [], "hits": []})
            continue

        line_count = raw.count("\n") + (1 if raw and not raw.endswith("\n") else 0)
        cleaned = strip_lean_comments_and_strings(raw)

        imports = IMPORT_RE.findall(cleaned)
        hits: List[Tuple[str, int, str]] = []

        # Quick pre-filter: only scan line-by-line if a pattern matches cleaned text
        for cat, pat in PATTERNS:
            for m in pat.finditer(cleaned):
                # Compute 1-based line number
                line_no = cleaned.count("\n", 0, m.start()) + 1
                # Extract snippet from original raw line
                line_start = raw.rfind("\n", 0, m.start()) + 1
                line_end = raw.find("\n", m.start())
                if line_end == -1:
                    line_end = len(raw)
                snippet = raw[line_start:line_end].strip()[:180]
                hits.append((cat, line_no, snippet))

        results.append(
            {
                "mod": mod,
                "rel": rel_str,
                "lines": line_count,
                "imports": imports,
                "hits": hits,
            }
        )

    return results


def run_self_test() -> int:
    print("[SELF-TEST] Running synthetic Lean 4 adversarial fixture tests...")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "src"
        src.mkdir()

        # Clean file with decoy comments and strings
        (src / "Clean.lean").write_text(
            """
-- sorry axiom unsafe native_decide addDecl
/- nested /- sorry -/ axiom foo : False -/
def msg : String := "sorry axiom implemented_by native_decide"
theorem ok : True := trivial
""",
            encoding="utf-8",
        )

        # Bad file with every critical signature
        (src / "Bad.lean").write_text(
            """
import Clean
axiom sneaky : False
theorem t1 : False := sorry
unsafe def badImpl : Nat := 0
@[implemented_by badImpl] def goodImpl : Nat := 1
theorem t2 : 1 = 1 := by native_decide
def hack (e : Nat) := setEnv e
def RiemannHypothesis : Prop := True
""",
            encoding="utf-8",
        )

        # Dead file (not imported by Main)
        (src / "Dead.lean").write_text("theorem dead_sorry : False := sorry\n", encoding="utf-8")

        (src / "Main.lean").write_text("import Bad\ntheorem main_thm : True := trivial\n", encoding="utf-8")

        res = scan_chunk((str(src), ["Clean.lean", "Bad.lean", "Dead.lean", "Main.lean"]))
        by_mod = {r["mod"]: r for r in res}

        assert by_mod["Clean"]["hits"] == [], f"False positive in Clean.lean: {by_mod['Clean']['hits']}"
        bad_cats = {h[0] for h in by_mod["Bad"]["hits"]}
        expected = {
            "custom_axiom",
            "sorry_or_admit",
            "unsafe_or_ffi",
            "native_decide_or_compiler",
            "env_manipulation",
            "target_shadowing",
        }
        assert expected.issubset(bad_cats), f"Missed categories in Bad.lean: {expected - bad_cats}"
        assert by_mod["Main"]["imports"] == ["Bad"], f"Import parse failed: {by_mod['Main']['imports']}"
        assert by_mod["Bad"]["imports"] == ["Clean"], f"Import parse failed: {by_mod['Bad']['imports']}"

    print("[SELF-TEST] PASS: all positive & negative fixtures verified cleanly.")
    return 0


def audit_repo(repo_lean_dir: Path, out_json: Path, workers: int) -> int:
    t0 = time.time()
    src_root = repo_lean_dir / "src"
    if not src_root.is_dir():
        print(f"ERROR: src directory not found at {src_root}", file=sys.stderr)
        return 2

    print(f"[TIER 1] Discovering .lean files under {src_root} ...")
    rel_files: List[str] = []
    walk_root = win_long_path(src_root)
    for root, _, files in os.walk(walk_root):
        for fn in files:
            if fn.endswith(".lean"):
                full = os.path.join(root, fn)
                rel_files.append(os.path.relpath(full, walk_root))

    total_files = len(rel_files)
    print(f"[TIER 1] Found {total_files:,} .lean files in {time.time() - t0:.1f}s. Scanning with {workers} workers...")

    chunk_size = max(1, (total_files + workers * 4 - 1) // (workers * 4))
    chunks = [
        (str(src_root), rel_files[i : i + chunk_size])
        for i in range(0, total_files, chunk_size)
    ]

    mod_info: Dict[str, dict] = {}
    t_scan = time.time()
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for chunk_res in ex.map(scan_chunk, chunks):
            for item in chunk_res:
                mod_info[item["mod"]] = item

    scan_dt = time.time() - t_scan
    total_lines = sum(v["lines"] for v in mod_info.values())
    print(f"[TIER 1] Scanned {total_files:,} files ({total_lines:,} LOC) in {scan_dt:.1f}s.")

    # Compute exact transitive import closure from Main and Statements
    roots = [r for r in ("Main", "Statements") if r in mod_info]
    closure: Set[str] = set()
    external_imports: Set[str] = set()
    queue = collections.deque(roots)
    while queue:
        cur = queue.popleft()
        if cur in closure:
            continue
        closure.add(cur)
        for imp in mod_info[cur]["imports"]:
            if imp in mod_info:
                if imp not in closure:
                    queue.append(imp)
            else:
                external_imports.add(imp)

    # Top-level library breakdown
    lib_total: Dict[str, int] = collections.Counter()
    lib_closure: Dict[str, int] = collections.Counter()
    lib_loc_closure: Dict[str, int] = collections.Counter()
    for mod, info in mod_info.items():
        top = mod.split(".")[0]
        lib_total[top] += 1
        if mod in closure:
            lib_closure[top] += 1
            lib_loc_closure[top] += info["lines"]

    # Aggregate hits (all vs Main closure)
    hits_all: Dict[str, List[dict]] = collections.defaultdict(list)
    hits_closure: Dict[str, List[dict]] = collections.defaultdict(list)
    read_errors: List[dict] = []

    for mod, info in mod_info.items():
        if "error" in info:
            read_errors.append({"mod": mod, "rel": info["rel"], "error": info["error"]})
        in_cl = mod in closure
        for cat, line_no, snippet in info["hits"]:
            rec = {"mod": mod, "rel": info["rel"], "line": line_no, "snippet": snippet}
            hits_all[cat].append(rec)
            if in_cl:
                hits_closure[cat].append(rec)

    summary = {
        "repo_lean_dir": str(repo_lean_dir),
        "total_files": total_files,
        "total_lines": total_lines,
        "main_closure_files": len(closure),
        "main_closure_lines": sum(mod_info[m]["lines"] for m in closure),
        "dead_files_outside_main": total_files - len(closure),
        "external_imports_in_main_closure": sorted(external_imports),
        "read_errors": read_errors,
        "library_breakdown": {
            top: {
                "total_files": lib_total[top],
                "main_closure_files": lib_closure[top],
                "main_closure_lines": lib_loc_closure[top],
            }
            for top in sorted(lib_total)
        },
        "counts_all": {cat: len(hits_all[cat]) for cat in sorted(set(hits_all) | CRITICAL_CATEGORIES | REVIEW_CATEGORIES)},
        "counts_main_closure": {
            cat: len(hits_closure[cat]) for cat in sorted(set(hits_closure) | CRITICAL_CATEGORIES | REVIEW_CATEGORIES)
        },
        "hits_main_closure": {cat: hits_closure[cat][:200] for cat in sorted(hits_closure)},
        "hits_all_sample": {cat: hits_all[cat][:50] for cat in sorted(hits_all)},
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("\n=== RED-TEAM STATIC AUDIT SUMMARY ===")
    print(f"Total files:             {total_files:,} ({total_lines:,} LOC)")
    print(f"Main transitive closure: {len(closure):,} ({summary['main_closure_lines']:,} LOC)")
    print(f"Dead files outside Main: {total_files - len(closure):,}")
    print(f"External imports in Main closure ({len(external_imports)}): {sorted(external_imports)[:20]}")
    print("\nLibrary breakdown (total -> Main closure):")
    for top, st in summary["library_breakdown"].items():
        print(f"  {top:22s}: {st['total_files']:7,d} total | {st['main_closure_files']:7,d} in Main ({st['main_closure_lines']:,} LOC)")

    print("\nSoundness / Adversarial Hits (Main closure vs Full repo):")
    critical_in_closure = 0
    for cat in sorted(CRITICAL_CATEGORIES | REVIEW_CATEGORIES):
        c_cl = len(hits_closure[cat])
        c_all = len(hits_all[cat])
        tag = "CRITICAL" if cat in CRITICAL_CATEGORIES else "REVIEW  "
        print(f"  [{tag}] {cat:28s}: {c_cl:6,d} in Main closure | {c_all:6,d} in full repo")
        if cat in CRITICAL_CATEGORIES:
            critical_in_closure += c_cl

    print(f"\nDetailed JSON saved to: {out_json}")
    if read_errors:
        print(f"WARNING: {len(read_errors)} file read errors!", file=sys.stderr)
        return 2
    if critical_in_closure > 0:
        print(f"VERDICT: RED-TEAM CRITICAL HITS FOUND IN MAIN CLOSURE ({critical_in_closure}).")
        return 1
    print("VERDICT: ZERO CRITICAL STATIC HITS IN MAIN CLOSURE (proceed to Tier 2/3).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Red-team static scanner for Alpoge Lean 4 RH mirror.")
    ap.add_argument("--self-test", action="store_true", help="Run synthetic fixture self-tests and exit.")
    ap.add_argument("--repo", type=Path, help="Path to mirror's lean/ directory (containing src/).")
    ap.add_argument(
        "--out",
        type=Path,
        default=Path("research/audits/alpoge_2026/audit_findings.json"),
        help="Path to write JSON findings.",
    )
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 4) - 1))
    args = ap.parse_args()

    if args.self_test:
        return run_self_test()
    if not args.repo:
        ap.error("--repo is required unless --self-test is specified.")
    return audit_repo(args.repo, args.out, args.workers)


if __name__ == "__main__":
    raise SystemExit(main())
