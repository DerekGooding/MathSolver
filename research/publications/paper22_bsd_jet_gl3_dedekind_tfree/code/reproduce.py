#!/usr/bin/env python3
"""Reproduce every theorem, table, and adversarial red-team check in Paper 22 (Cycles 17-18)."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
VERIF = ROOT / "research" / "verification"

SCRIPTS = [
    "weil_bsd_higher_rank_resolvent_cert.py",
    "dedekind_robin_quadratic_landscape_cert.py",
    "weil_gl3_sym2_rankin_selberg_cert.py",
    "weil_bsd_jet_sonin_rank4_cert.py",
    "dedekind_robin_gapfree_tfree_cert.py",
    "weil_rankin_selberg_gl2xgl2_cert.py",
    "redteam_cycles17_18_adversarial_audit.py",
]


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    for name in SCRIPTS:
        print(f"\n=== Running {name} ===")
        proc = subprocess.run([sys.executable, str(VERIF / name)], cwd=VERIF, env=env)
        if proc.returncode != 0:
            print(f"[FAIL] {name} exited with {proc.returncode}")
            return proc.returncode
    print(f"\n[OK] All Paper 22 certificates & red-team checks passed ({len(SCRIPTS)}/{len(SCRIPTS)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
