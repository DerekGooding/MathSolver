#!/usr/bin/env python3
"""Reproduce every theorem, table, and adversarial red-team check in Paper 23 (Cycle 19)."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
VERIF = ROOT / "research" / "verification"

SCRIPTS = [
    "weil_bsd_legendre_jet_monotonicity_cert.py",
    "weil_sym3_sym4_gl4_gl5_functoriality_cert.py",
    "dedekind_cubic_classgroup_weil_robin_cert.py",
    "redteam_cycle19_adversarial_audit.py",
]


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    for name in SCRIPTS:
        print(f"\n=== Running {name} ===")
        proc = subprocess.run([sys.executable, str(VERIF / name)], cwd=VERIF, env=env)
        if proc.returncode != 0:
            print(f"[FAIL] {name} exited with {proc.returncode}")
            return proc.returncode
    print(f"\n[OK] All Paper 23 certificates & red-team checks passed ({len(SCRIPTS)}/{len(SCRIPTS)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
