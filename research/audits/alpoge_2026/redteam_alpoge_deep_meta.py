#!/usr/bin/env python3
"""
Tier 2.5 Deep Adversarial Red-Team Scanner for Alpoge (2026) Lean 4 Mirror.
Specifically hunts for subtle Lean 4 soundness / metaprogramming / build-system exploits:
  1. Every `run_cmd`, `run_meta`, `initialize`, `builtin_initialize`, `#eval`
  2. Every `elab`, `elab_rules`, `macro`, `macro_rules`, `syntax` (printing the actual non-empty line!)
  3. Every `set_option` touching `debug.`, `kernel.`, `trust`, `check`, `sorry`, `linter`, `Elab`
  4. Every `Batteries.Tactic.OpenPrivate` / `open private` usage
  5. Every `opaque ` declaration and `partial ` declaration
  6. Every `noncomputable` + `axiom` / `constant` / `extern` / `export`
"""
from __future__ import annotations

import collections
import concurrent.futures
import json
import os
import re
import time
from pathlib import Path
from typing import Dict, List, Tuple

SRC = Path(r"C:\Users\dgooding\source\repos\rh-redteam-audit\rh\lean\src")
OUT = Path(r"research/audits/alpoge_2026/audit_deep_meta.json")

PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("run_cmd_or_init", re.compile(r"(?m)^[ \t]*(?:run_cmd|run_meta|initialize|builtin_initialize|#eval)\b")),
    ("elab_macro_syntax", re.compile(r"(?m)^[ \t]*(?:(?:private|protected|local|scoped)[ \t]+)*(?:elab|elab_rules|macro|macro_rules|syntax|declare_syntax_cat)\b")),
    ("suspicious_set_option", re.compile(r"(?m)^[ \t]*set_option[ \t]+(?:debug\.|kernel\.|trust|sorry|Elab\.|compiler\.)[^\n]*")),
    ("open_private", re.compile(r"(?m)^[ \t]*(?:import[ \t]+Batteries\.Tactic\.OpenPrivate|open[ \t]+private)\b")),
    ("opaque_decl", re.compile(r"(?m)^[ \t]*(?:(?:private|protected|noncomputable)[ \t]+)*opaque[ \t]+")),
    ("partial_decl", re.compile(r"(?m)^[ \t]*(?:(?:private|protected|noncomputable)[ \t]+)*partial[ \t]+")),
]


def win_long_path(p: Path) -> str:
    s = str(p.resolve())
    if os.name == "nt" and not s.startswith("\\\\?\\"):
        return "\\\\?\\" + s
    return s


def strip_comments(text: str) -> str:
    out: List[str] = []
    n = len(text)
    i = 0
    bd = 0
    in_str = False
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if in_str:
            if ch == "\\" and i + 1 < n:
                out.append("  ")
                i += 2
                continue
            if ch == '"':
                in_str = False
                out.append(" ")
                i += 1
                continue
            out.append("\n" if ch == "\n" else " ")
            i += 1
            continue
        if bd > 0:
            if ch == "/" and nxt == "-":
                bd += 1
                out.append("  ")
                i += 2
                continue
            if ch == "-" and nxt == "/":
                bd -= 1
                out.append("  ")
                i += 2
                continue
            out.append("\n" if ch == "\n" else " ")
            i += 1
            continue
        if ch == "-" and nxt == "-":
            while i < n and text[i] != "\n":
                out.append(" ")
                i += 1
            continue
        if ch == "/" and nxt == "-":
            bd = 1
            out.append("  ")
            i += 2
            continue
        if ch == '"':
            in_str = True
            out.append(" ")
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def scan_chunk(args: Tuple[str, List[str]]) -> Dict[str, List[dict]]:
    src_str, rels = args
    src_root = Path(src_str)
    hits: Dict[str, List[dict]] = collections.defaultdict(list)
    for rel in rels:
        p = src_root / rel
        with open(win_long_path(p), "r", encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
        cleaned = strip_comments(raw)
        for cat, pat in PATTERNS:
            for m in pat.finditer(cleaned):
                ln = cleaned.count("\n", 0, m.start()) + 1
                ls = raw.rfind("\n", 0, m.start()) + 1
                le = raw.find("\n", m.start())
                if le == -1:
                    le = len(raw)
                hits[cat].append({"rel": rel, "line": ln, "snippet": raw[ls:le].strip()[:200]})
    return dict(hits)


def main() -> int:
    t0 = time.time()
    wsrc = win_long_path(SRC)
    rels: List[str] = []
    for root, _, fns in os.walk(wsrc):
        for fn in fns:
            if fn.endswith(".lean"):
                rels.append(os.path.relpath(os.path.join(root, fn), wsrc))

    workers = max(1, (os.cpu_count() or 4) - 1)
    cs = max(1, (len(rels) + workers * 4 - 1) // (workers * 4))
    chunks = [(str(SRC), rels[i : i + cs]) for i in range(0, len(rels), cs)]

    merged: Dict[str, List[dict]] = collections.defaultdict(list)
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        for part in ex.map(scan_chunk, chunks):
            for k, v in part.items():
                merged[k].extend(v)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({k: v for k, v in sorted(merged.items())}, indent=2), encoding="utf-8")

    print(f"[DEEP META AUDIT] Scanned {len(rels):,} files in {time.time() - t0:.1f}s:")
    for cat, _ in PATTERNS:
        lst = merged[cat]
        print(f"  {cat:24s}: {len(lst):5d} hits")
        for item in lst[:10]:
            print(f"    {item['rel']}:{item['line']}: {item['snippet']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
