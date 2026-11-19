#!/usr/bin/env python3
"""One-command reproducibility driver for Paper 25 (Cycle 21 — Tier B Structural Mechanisms)."""

import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SCRIPTS = [
    os.path.join(ROOT, "research", "verification", "weil_bsd_2jet_schur_zero_locator_cert.py"),
    os.path.join(ROOT, "research", "verification", "weil_dh_closed_form_euler_phase_cert.py"),
    os.path.join(ROOT, "research", "verification", "dedekind_narrow_cubic_non2torsion_robin_cert.py"),
    os.path.join(ROOT, "research", "verification", "redteam_cycle21_adversarial_audit.py"),
]


def main():
    for script in SCRIPTS:
        print(f"\n>>> Running {os.path.relpath(script, ROOT)}")
        res = subprocess.run([sys.executable, script], cwd=ROOT)
        if res.returncode != 0:
            print(f"[FAIL] {script} exited with code {res.returncode}")
            sys.exit(res.returncode)
    print("\n[OK] All Paper 25 (Cycle 21) certificates and red-team audits passed.")


if __name__ == "__main__":
    main()
