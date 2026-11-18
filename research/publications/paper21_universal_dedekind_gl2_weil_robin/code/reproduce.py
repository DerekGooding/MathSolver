#!/usr/bin/env python3
"""Reproduce every theorem, table, and red-team check in Paper 21."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
VERIF = ROOT / "research" / "verification"

SCRIPTS = [
    "weil_conductor_universal_step1_cert.py",
    "weil_chi5_real_quadratic_step1_cert.py",
    "dedekind_robin_ca_frontier_cert.py",
    "dedekind_robin_qsqrt5_cert.py",
    "weil_gl2_automorphic_step1_cert.py",
    "redteam_cycles15_16_adversarial_audit.py",
]


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    for name in SCRIPTS:
        print(f"\n=== Running {name} ===")
        proc = subprocess.run([sys.executable, str(VERIF / name)], cwd=VERIF, env=env)
        if proc.returncode != 0:
            print(f"[FAIL] {name} exited with {proc.returncode}")
            return proc.returncode
    print("\n[OK] All Paper 21 certificates & red-team checks passed (6/6).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
