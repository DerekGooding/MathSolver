#!/usr/bin/env python3
"""Reproduce every computation in Paper 18 from this folder alone.

    pip install -r requirements.txt
    python reproduce.py            # about 5 minutes on a laptop (scripts run in parallel)

Each certificate exits non-zero if any of its checks fails; this driver reports each one and exits
non-zero if any failed. Typical single-core runtimes are given in the table below.
"""

import concurrent.futures as cf
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

SCRIPTS = [
    ("robin_ca_exact_enumeration.py", "every CA number with x1 <= 1e9, and every n in (5040, 55440]", "~35 s"),
    ("robin_ca_height_cert.py", "Theorem 1 box cover [2e8, 1.430e22] (beta < 1 tail)", "~25 s"),
    ("robin_ca_height_crosscheck.py", "independent psi-based derivation of the same cover", "~50 s"),
    ("robin_height_extensions.py", "zero-free region to 2.650e22; near-Robin; horizon table", "~15 s"),
    ("robin_tfree_independent_audit.py", "t-free reduction and error budget (26-free at p_N; 41-free via pivot)", "~2 s"),
    ("robin_nicolas_cert.py", "Nicolas' inequality to p_k <= 1.89e23", "~15 s"),
    ("robin_ca_exact_control.py", "exact CA numbers at x1 ~ 1e8, 1e9, 1e10 vs every bound piece", "~60 s"),
    ("robin_arb_crosscheck.py", "main inequalities re-evaluated in Arb ball arithmetic", "~3 s"),
    ("robin_lagarias_corollary.py", "Lagarias / Kaneko-Lagarias corollary: small n checked directly", "~1 s"),
    ("robin_tca_extremal_cert.py", "Attack R2: t-CA extremal hull & 43-free unconditional theorem", "~5 s"),
    ("robin_zero_density_sliced_cert.py", "Attack R4 closed-form horizon & C2 two-zone zero-density", "~45 s"),
]


def run(name):
    t0 = time.time()
    p = subprocess.run([sys.executable, os.path.join(HERE, name)], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    last = (p.stdout.strip().splitlines() or [""])[-2:]
    return name, p.returncode, time.time() - t0, " | ".join(s.strip() for s in last)


def main():
    print(f"Paper 18 reproduction ({len(SCRIPTS)} certificates)\n")
    for name, what, rt in SCRIPTS:
        print(f"  {name:<36} {rt:>6}  {what}")
    print()
    bad = 0
    with cf.ProcessPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as ex:
        for name, rc, dt, tail in ex.map(run, [s[0] for s in SCRIPTS]):
            status = "ok" if rc == 0 else f"FAILED (exit {rc})"
            bad += rc != 0
            print(f"  [{status}] {name} ({dt:.0f} s)")
            if rc != 0:
                print(f"           {tail}")
    print("\nAll certificates passed." if not bad else f"\n{bad} certificate(s) FAILED.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
