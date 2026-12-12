#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa
M, W = "MX68W", 284.0
# port x positions (mm) read from the install guide rear-panel diagram (2.623 px/mm, body starts x=18 px)
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{M}_front.svg", "w").write(mx_front(M, W))
    open(f"{out}/{M}_rear.svg", "w").write(mx_rear(M, W, [("WAN", 44.0, 2, 15.0), ("LAN", 77.0, 8, 14.5), ("PoE+ LAN", 196.0, 2, 15.0)],
                                                   power_x=236.0, reset_x=248.2, ant_x=(24.4, W - 24.0)))
