#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa
M, W = "MX67W", 239.0
# port x positions (mm) read from the install guide rear-panel diagram (2.586 px/mm, body starts x=22 px)
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{M}_front.svg", "w").write(mx_front(M, W))
    open(f"{out}/{M}_rear.svg", "w").write(mx_rear(M, W, [("WAN", 86.7, 1, 17.0), ("LAN", 107.0, 4, 16.3)],
                                                   power_x=181.0, reset_x=191.0, ant_x=(18.6, W - 19.4), usb=54.1))
