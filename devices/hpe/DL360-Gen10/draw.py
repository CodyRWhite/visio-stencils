#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import hpe_family as hf
from hpe_family import *  # noqa

"""HPE ProLiant DL360 Gen10 (1U). Fronts 482.6 x 44.45 incl. ears; rear = chassis 434.6 x 42.9."""
H = RU; LW, RW = 24, 35; X0 = LW; BODY = RACK_W - LW - RW
Y0 = (H - (2*SFF_F_H + 1.2)) / 2

def front_8sff():
    b = grid_sff_flat(X0 + 0.5, Y0, 4) + blank_vent(X0 + 4*SFF_F_W + 2, 2, BODY - 4*SFF_F_W - 4, H - 4)
    return front_frame("HPE ProLiant DL360 Gen10 - Front 8SFF", H, LW, RW, b)

def front_10sff():
    b = grid_sff_flat(X0 + 0.5, Y0, 5) + blank_vent(X0 + 5*SFF_F_W + 2, 2, BODY - 5*SFF_F_W - 4, H - 4)
    return front_frame("HPE ProLiant DL360 Gen10 - Front 10SFF", H, LW, RW, b)

def front_4lff():
    return front_frame("HPE ProLiant DL360 Gen10 - Front 4LFF", H, LW, RW, grid_lff(X0 + 0.6, (H - LFF_H)/2, 4, 1))

def front_bezel_view():
    return front_bezel("HPE ProLiant DL360 Gen10 - Front Bezel", H, LW, RW, "gen10")

def rear():
    W, Hh = 434.6, 42.9
    o = [riser(4, 2, 135, 39, 2, None)]
    o.append(label(71, 5.4, "Slot 1 / Slot 2 (primary riser)", 2, "#ccc", "middle"))
    o.append(slot_grille(142, 2, 68, 18, "Slot 3 (opt.)"))
    o.append(slot_grille(142, 22, 68, 19, "FlexibleLOM (opt.)"))
    o.append("".join(rj45(216 + i*12, 24, 11, 9, leds=True) for i in range(4)) + label(240, 38.5, "Embedded 4x 1GbE", 2, anchor="middle"))
    o.append(rj45(216, 5, 11, 9, leds=True) + label(221.5, 18.5, "iLO", 2, anchor="middle"))
    o.append(usb_a_rear(232, 4) + usb_a_rear(232, 11) + uid_led(230, 8))
    o.append(db9(244, 5) + db15(262, 5) + label(252, 18.5, "Serial (opt.)", 2, anchor="middle") + label(270.5, 18.5, "VGA", 2, anchor="middle"))
    o.append(psu_flex(W - 4 - 147 - 2, 1.2) + psu_flex(W - 4 - 73.5, 1.2))
    return rear_frame("HPE ProLiant DL360 Gen10 - Rear", W, Hh, "".join(o))

if __name__ == "__main__":
    out = sys.argv[1]
    for name, fn in (("front_8sff", front_8sff), ("front_10sff", front_10sff), ("front_4lff", front_4lff), ("front_bezel", front_bezel_view), ("rear", rear)):
        open(os.path.join(out, f"DL360-Gen10_{name}.svg"), "w").write(fn())
