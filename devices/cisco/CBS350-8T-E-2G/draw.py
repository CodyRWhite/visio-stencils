#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cbs_lib as L
out = sys.argv[1] if len(sys.argv) > 1 else "."
open(f"{out}/CBS350-8T-E-2G_front.svg", "w").write(L.desktop_front())
open(f"{out}/CBS350-8T-E-2G_rear.svg", "w").write(L.desktop_rear())
