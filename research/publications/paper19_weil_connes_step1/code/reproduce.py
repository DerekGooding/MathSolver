#!/usr/bin/env python3
"""Reproduce every theorem and table in Paper 19 (weil_connes_step1)."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
VERIF = ROOT / "research" / "verification"

SCRIPTS = [
    "weil_spectral_toolbox.py",
    "weil_continuous_interval_positivity_cert.py",
    "weil_infinite_dim_positivity_cert.py",
    "weil_chi4_infinite_dim_cert.py",
    "weil_aronszajn_krein_secular_cert.py",
]


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    for name in SCRIPTS:
        print(f"\n=== Running {name} ===")
        proc = subprocess.run([sys.executable, str(VERIF / name)], cwd=VERIF, env=env)
        if proc.returncode != 0:
            print(f"[FAIL] {name} exited with {proc.returncode}")
            return proc.returncode
    print("\n[OK] All Paper 19 certificates passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
