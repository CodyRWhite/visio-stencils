#!/usr/bin/env python3
"""Cisco WS-C2960X-48FPS-L front/rear SVGs (shared code in ../_lib_2960x.py). Usage: draw.py OUTDIR"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _lib_2960x import write_views
if __name__ == "__main__":
    write_views("WS-C2960X-48FPS-L", sys.argv[1] if len(sys.argv) > 1 else ".")
