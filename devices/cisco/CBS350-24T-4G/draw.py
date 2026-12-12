#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cbs_lib as L
out = sys.argv[1] if len(sys.argv) > 1 else "."
open(f"{out}/CBS350-24T-4G""_front.svg", "w").write(L.front_rack("CBS350-24T-4G", 24, 1))
open(f"{out}/CBS350-24T-4G""_rear.svg", "w").write(L.rear_rack("CBS350-24T-4G", 24))
