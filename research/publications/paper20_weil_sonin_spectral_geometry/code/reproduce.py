#!/usr/bin/env python3
"""Reproduce every theorem and table in Paper 20 (weil_sonin_spectral_geometry)."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
VERIF = ROOT / "research" / "verification"

SCRIPTS = [
    "weil_spectral_toolbox.py",
    "weil_pontryagin_sonin_duality_cert.py",
    "weil_prime_quantum_graph_interference_cert.py",
    "weil_continuous_prime2_interval_cert.py",
    "weil_chi4_continuous_interval_cert.py",
    "weil_slepian_prolate_commutator_cert.py",
    "weil_prime_graph_asymptotic_cert.py",
    "weil_birman_schwinger_krein_cert.py",
    "weil_toeplitz_verblunsky_cert.py",
]


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", MPLBACKEND="Agg")
    for name in SCRIPTS:
        print(f"\n=== Running {name} ===")
        proc = subprocess.run([sys.executable, str(VERIF / name)], cwd=VERIF, env=env)
        if proc.returncode != 0:
            print(f"[FAIL] {name} exited with {proc.returncode}")
            return proc.returncode
    print("\n[OK] All Paper 20 certificates passed (9/9).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
