#!/usr/bin/env python3
"""Wrapper. The canonical copy of this certificate lives in
research/publications/paper18_robin_height/code/robin_zero_density_sliced_cert.py."""
import os
import runpy
import sys

CODE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "publications", "paper18_robin_height", "code"))
TARGET = os.path.join(CODE, "robin_zero_density_sliced_cert.py")
sys.path.insert(0, CODE)
sys.argv[0] = TARGET
try:
    runpy.run_path(TARGET, run_name="__main__")
except SystemExit as exc:
    sys.exit(exc.code)
