#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/MR57_top.svg", "w").write(squircle_top("MR57", 260, "CISCO"))
    open(f"{out}/MR57_ports.svg", "w").write(squircle_ports_mr57(260))
