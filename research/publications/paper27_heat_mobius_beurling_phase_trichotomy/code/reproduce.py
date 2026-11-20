#!/usr/bin/env python3
"""One-command reproducibility driver for Paper 27 (Cycle 23 — RH-Angled Frontier Mechanisms)."""

import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SCRIPTS = [
    os.path.join(ROOT, "research", "verification", "dbn_heat_deformed_mobius_barrier_cert.py"),
    os.path.join(ROOT, "research", "verification", "weil_beurling_critical_exponent_phase_cert.py"),
    os.path.join(ROOT, "research", "verification", "weil_sherman_morrison_pole_trichotomy_cert.py"),
    os.path.join(ROOT, "research", "verification", "redteam_cycle23_adversarial_audit.py"),
]


def main():
    for script in SCRIPTS:
        print(f"\n>>> Running {os.path.relpath(script, ROOT)}")
        res = subprocess.run([sys.executable, script], cwd=ROOT)
        if res.returncode != 0:
            print(f"[FAIL] {script} exited with code {res.returncode}")
            sys.exit(res.returncode)
    print("\n[OK] All Paper 27 (Cycle 23) certificates and red-team audits passed.")


if __name__ == "__main__":
    main()
