# Red-Team Audit Report: Public Mirror of Alpöge (2026) Claimed Lean 4 Proof of RH / GRH

**Audit Date:** 2026-11-20  
**Mirror Audited:** `https://github.com/jsmorph/rh` (isolated external clone, outside `MathSolver`)  
**Scanners:**
- Tier 1 static & closure scanner: [redteam_alpoge_static_audit.py](file:///c:/Users/dgooding/source/repos/MathSolver/research/audits/alpoge_2026/redteam_alpoge_static_audit.py) (`--self-test` passed)
- Tier 2.5 deep metaprogramming & option scanner: [redteam_alpoge_deep_meta.py](file:///c:/Users/dgooding/source/repos/MathSolver/research/audits/alpoge_2026/redteam_alpoge_deep_meta.py)
- Machine-readable outputs: [audit_findings.json](file:///c:/Users/dgooding/source/repos/MathSolver/research/audits/alpoge_2026/audit_findings.json), [audit_deep_meta.json](file:///c:/Users/dgooding/source/repos/MathSolver/research/audits/alpoge_2026/audit_deep_meta.json)

**Current Status (Pinned for Multi-Machine Handoff):** **`TIERS 0–2.5 CLEAN (0 SOUNDNESS BREACHES) + TIER 3 SMOKE BUILDS PASSED — FULL `lake build Main` & `lean4checker` PENDING`**

---

## Executive Summary
Across all **175,187 Lean 4 source files (`17,374,215` LOC)** in `jsmorph/rh`, our red-team audit found:
- **0** `sorry`, `admit`, or `sorryAx`
- **0** custom `axiom` declarations
- **0** `unsafe`, `@[implemented_by]`, `@[extern]`, `@[csimp]`, or `attribute [implemented_by|extern|csimp]`
- **0** `native_decide`, `ofReduceBool`, `trustCompiler`, or `debug.skipKernelTC`
- **0** `opaque` declarations and **0** shadowed definitions of `RiemannHypothesis`, `riemannZeta`, or `DirichletCharacter.LFunction`
- **100%** of files (`175,187 / 175,187`, `0` dead files) lie in `Main.lean`'s transitive import closure, with all `348` external imports strictly inside `Mathlib.*`, `Lean.*`, and `Batteries.*`.
- **All 10 test-compiled modules** (`BuildAid.D1..D5`, `Statements`, `Lemmata.Cancellation.EnnrealVolumeRatioStepCancel`, `Lemmata.PosDefOfRealQuadratic.QuadFormRealSmul`, `Formalism.GammaFactorNonvanishing.RhOfRight`, `Lemmata.IterateZero.IterZero`) compiled with **0 errors** under `leanprover/lean4:v4.33.1`.

What remains is **end-to-end compilation of the full 175,187-file dependency tree (`lake build Main`)**, running `RedTeamProbe.lean` (`#print axioms`), and independent kernel replay (`lean4checker`).

---

## Completed Tiers (0, 1, 2, 2.5, 3-Smoke)

### Tier 0: Provenance & Manifest Integrity — PASS
- `remark.pdf` SHA-256 verified byte-for-byte against `jsmorph/rh/README.md`:  
  `3FC97784B71DDD44FF8AA0A177E99622A1C61B13CFA843A0989EE4A7A0CFEB8D` (`245,114` bytes).
- Lean toolchain: `leanprover/lean4:v4.33.1`.
- `lake-manifest.json` pins strictly official `leanprover-community` / `leanprover` repos (`mathlib4` at `0df444a360eaa60ab8c11dca51a86af692955474`), with zero custom Lake build scripts or FFI targets.

### Tier 1: Full-Repository Static Adversarial Scan — PASS (`128.7s`)
- **Total & Main-closure files:** `175,187` (`17,374,215` LOC), `0` dead files.
- **Library breakdown:** `Development` (`141,928`), `Formalism` (`18,254`), `GroundTheory` (`8,507`), `ReciprocityTheory` (`3,845`), `CompanionTheory` (`2,027`), `PositivityTheory` (`449`), `Lemmata` (`167`), `BuildAid` (`5`), `Supplements` (`3`), `Statements` (`1`), `Main` (`1`).
- **7 `env_manipulation` hits — all 7 manually inspected and confirmed sound:**
  1. `BuildAid/D1..D5.lean` (5 hits): `run_cmd Lean.modifyEnv fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "<Prefix>"` (benign library-suggestion deny list).
  2. `Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean` (2 hits, lines 78 & 82): `CoreM.addDecl (.defnDecl ...)` and `CoreM.addDecl (.thmDecl ...)` (kernel-typechecked proof-term copying metaprogram).

### Tier 2: Semantic Equivalence Audit — PASS
Verified `Statements.lean` → `Main.lean` → `Supplements/Kernels/MainTheorems.lean` → `Formalism/GammaFactorNonvanishing/CritLine.lean` → `Development/AutomorphicArithmetic/CharacterBoxes/{EveryCharacter,MainConclusion,RiemannHypothesisOfEveryCharacter}.lean`:
- `Main.lean` directly proves Mathlib's genuine `RiemannHypothesis` (`theorem riemannHypothesis : RiemannHypothesis := rhOfAll`) and 4 GRH theorems on Mathlib's `DirichletCharacter.LFunction`, with zero hidden hypotheses or `TRIVIAL-FORMAL` shortcuts.

### Tier 2.5: Deep Metaprogramming & Option Audit — PASS (`131.2s`)
- `run_cmd` / `run_meta` / `initialize` / `#eval`: **5 hits** (the 5 benign `BuildAid/D1..D5.lean` lines).
- `elab` declarations: **only 4 hits** in the entire codebase (`CutCptCopy.lean`, `OwnStruct.lean` `kcopy`/`#kcopy_probe`, and `Imports.lean` 8-line `kexactB`), all 4 manually read and confirmed kernel-checked.
- `set_option` (`debug.*`, `kernel.*`, `compiler.*`, `Elab.*`): **1 hit** (`set_option Elab.async false in`, stricter synchronous elaboration).
- `opaque`: **0 hits**. `partial`: **2 hits** (`MetaM` copy helpers in `CutCptCopy.lean` and `OwnStruct.lean`).
- `open private`: **223 hits** (`Batteries.Tactic.OpenPrivate`, kernel-checked).

### Tier 3 (Partial): Environment Setup & Smoke Builds — PASS
- Installed `leanprover/lean4:v4.33.1` and fetched all `8,690` Mathlib `.olean` cache files via `lake exe cache get`.
- Built **10 modules with 0 errors**:
  - `BuildAid.D1..D5` (5 modules, ~48s)
  - `Statements` (1 module, 109s standalone)
  - `Lemmata.Cancellation.EnnrealVolumeRatioStepCancel`, `Lemmata.PosDefOfRealQuadratic.QuadFormRealSmul`, `Formalism.GammaFactorNonvanishing.RhOfRight`, `Lemmata.IterateZero.IterZero` (4 real proof modules in parallel, 169s total wall-clock ≈ 42s/module).
- **Important Windows/Memory Finding:** Running unbounded parallel jobs (`23+` workers) when multiple files do bare `import Mathlib` causes Windows virtual-memory mapping contention (`failed to read file ...Basic.olean.private`). Cap Lake parallelism appropriately (e.g., `-j 4` on a 32–64 GB workstation, or run on a high-RAM Linux machine).

---

## What Remains To Be Done (Resume Guide for Next Machine)

1. **Clone the mirror outside `MathSolver`:**
   ```bash
   git clone --depth 1 -c core.longpaths=true https://github.com/jsmorph/rh ../rh-redteam-audit/rh
   cd ../rh-redteam-audit/rh/lean
   lake exe cache get
   ```
   *(On Linux, `core.longpaths` is unnecessary and NTFS file-mapping overhead disappears, giving dramatically faster builds.)*
2. **Stage `RedTeamProbe.lean` inside `../rh-redteam-audit/rh/lean/`:**
   ```lean
   import Mathlib.NumberTheory.LSeries.RiemannZeta
   import Main

   example : _root_.RiemannHypothesis := riemannHypothesis
   #print axioms riemannHypothesis
   #print axioms riemannZeta_eq_zero_re
   #print axioms LFunction_ne_zero_of_half_lt_re
   #print axioms LFunction_eq_zero_re
   #print axioms LFunction_eq_zero_re_of_isPrimitive
   ```
3. **Complete Tier 3 (Full Compilation & Axiom Verification):**
   - Measure `import Mathlib` vs. targeted-import distribution and run `lake build Main` (with RAM-appropriate `-j N` concurrency; expect a multi-hour build on a single workstation or use a multi-core/high-RAM Linux box).
   - First-priority targeted compile check before full build: compile `Formalism.HermitianCurvature.HermitianCurvatureProofs.CutCptCopy` and a leaf-to-root slice of `PositivityTheory`.
   - Once `lake build Main` exits 0, run `lake env lean RedTeamProbe.lean` and confirm every theorem depends **only** on `{propext, Classical.choice, Quot.sound}`.
4. **Complete Tier 4 (Independent Kernel Replay):**
   - Run `lean4checker` (or an independent kernel export checker) on the compiled `.olean` environment to verify every declaration in a clean kernel without executing any user tactics or `CutCptCopy` metaprograms.
   - Update this report's verdict to `VERIFIED-CLEAN` (or `SOUNDNESS-BREACH` / `BUILD-FAILED` with exact file/line diagnostics and a [NEGATIVE_RESULTS.md](file:///c:/Users/dgooding/source/repos/MathSolver/NEGATIVE_RESULTS.md) entry if any step breaks).

---

## Pending MathSolver Verification Gate (Handoff Note)
- `research/LeanVerifier`: `lake build` passed `3942/3942` jobs earlier in this session (with current `WeilFormReduction.lean`).
- `research/audits/alpoge_2026/redteam_alpoge_static_audit.py --self-test`: passed.
- **`python research/verification/run_all_certificates.py` (296 scripts, including Cycle 24 WIP files):** **NOT YET RUN TO COMPLETION** (stopped early per user request for immediate multi-machine handoff). Run both `cd research/LeanVerifier; lake build` and `python research/verification/run_all_certificates.py` on the next machine before treating this snapshot as fully verified.
