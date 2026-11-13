#!/usr/bin/env python3
"""Wrapper. The canonical copy of this certificate lives in
research/publications/paper18_robin_height/code/robin_tfree_independent_audit.py (Paper 18 is self-contained there).
This file runs it so that run_all_certificates.py and older links keep working; its exit status
is that of the canonical script."""
import os
import runpy
import sys

CODE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "publications", "paper18_robin_height", "code"))
TARGET = os.path.join(CODE, "robin_tfree_independent_audit.py")
sys.path.insert(0, CODE)
sys.argv[0] = TARGET
try:
    runpy.run_path(TARGET, run_name="__main__")
except SystemExit as exc:
    sys.exit(exc.code)
