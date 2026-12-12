#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa

M, L, W = "MR44", 306, 128.4
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{M}_top.svg", "w").write(wedge_top(M, L, W))
    open(f"{out}/{M}_ports.svg", "w").write(wedge_ports(M, L, W, "Eth0, PoE"))
