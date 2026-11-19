#!/usr/bin/env python3
"""One-command reproducibility driver for Paper 26 (Cycle 22 — RH-Angled Frontier Mechanisms)."""

import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SCRIPTS = [
    os.path.join(ROOT, "research", "verification", "dbn_euler_heat_mollifier_barrier_cert.py"),
    os.path.join(ROOT, "research", "verification", "weil_double_obstruction_dh_beurling_cert.py"),
    os.path.join(ROOT, "research", "verification", "weil_krein_sherman_morrison_commutator_cert.py"),
    os.path.join(ROOT, "research", "verification", "redteam_cycle22_adversarial_audit.py"),
]


def main():
    for script in SCRIPTS:
        print(f"\n>>> Running {os.path.relpath(script, ROOT)}")
        res = subprocess.run([sys.executable, script], cwd=ROOT)
        if res.returncode != 0:
            print(f"[FAIL] {script} exited with code {res.returncode}")
            sys.exit(res.returncode)
    print("\n[OK] All Paper 26 (Cycle 22) certificates and red-team audits passed.")


if __name__ == "__main__":
    main()
