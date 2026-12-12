#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import hpe_family as hf
from hpe_family import *  # noqa

"""HPE ProLiant DL380 Gen10 (2U). Fronts 482.6 x 88.9 incl. ears; rear = chassis 448 x 87.5."""
H = 2 * RU; LW, RW = 24, 35; X0 = LW; BOXW = 8 * SFF_V_W
BY = (H - SFF_V_H) / 2

def front_8sff():
    b = universal_media_bay(X0, BY, BOXW, SFF_V_H) + blank_vent(X0 + BOXW, BY, BOXW, SFF_V_H) + box_sff8(X0 + 2*BOXW, BY)
    return front_frame("HPE ProLiant DL380 Gen10 - Front 8SFF", H, LW, RW, b)

def front_24sff():
    return front_frame("HPE ProLiant DL380 Gen10 - Front 24SFF", H, LW, RW, "".join(box_sff8(X0 + i*BOXW, BY) for i in range(3)))

def front_12lff():
    return front_frame("HPE ProLiant DL380 Gen10 - Front 12LFF", H, LW, RW, grid_lff(X0 + 0.6, (H - 3*LFF_H)/2))

def front_bezel_view():
    return front_bezel("HPE ProLiant DL380 Gen10 - Front Bezel", H, LW, RW, "gen10")

def rear():
    W, Hh = 445.4, 87.3
    o = []
    o.append(riser(4, 4, 135, 60, 3, "Primary riser (slots 1-3)"))
    o.append(riser(166, 4, 123, 60, 3, "Secondary riser (slots 4-6, optional)"))
    o.append(riser(293, 4, 100, 36, 2, "Tertiary riser (7-8, optional)"))
    by = Hh - 21
    o.append(slot_grille(4, by, 82, 17, "FlexibleLOM (optional)"))
    o.append("".join(rj45(92 + i*12, by + 3, 11, 9, leds=True) for i in range(4)) + label(116, by + 16.5, "Embedded 4x 1GbE", 2, anchor="middle"))
    o.append(usb_a_rear(146, by + 1) + usb_a_rear(146, by + 8.5) + uid_led(143, by + 8))
    o.append(rj45(164, by + 3, 11, 9, leds=True) + label(169.5, by + 16.5, "iLO", 2, anchor="middle"))
    o.append(db9(182, by + 3.5) + label(190, by + 16.5, "Serial (opt.)", 2, anchor="middle"))
    o.append(db15(204, by + 3.5) + label(212.5, by + 16.5, "VGA", 2, anchor="middle"))
    o.append(psu_flex(291, Hh - 4 - 40.5) + psu_flex(291 + 73.5 + 2, Hh - 4 - 40.5))
    o.append(label(328, Hh - 1.2, "PS1", 2, anchor="middle") + label(402, Hh - 1.2, "PS2", 2, anchor="middle"))
    return rear_frame("HPE ProLiant DL380 Gen10 - Rear", W, Hh, "".join(o))

if __name__ == "__main__":
    out = sys.argv[1]
    for name, fn in (("front_8sff", front_8sff), ("front_24sff", front_24sff), ("front_12lff", front_12lff), ("front_bezel", front_bezel_view), ("rear", rear)):
        open(os.path.join(out, f"DL380-Gen10_{name}.svg"), "w").write(fn())
