#!/usr/bin/env python3
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import hpe_family as hf
from hpe_family import *  # noqa

"""HPE ProLiant DL380 Gen11 (2U). Fronts 482.6 x 88.9 incl. ears; rear = chassis 448 x 87.5."""
H = 2 * RU; LW, RW = 24, 35; X0 = LW; BOXW = 8 * SFF_V_W
BY = (H - SFF_V_H) / 2

def front_8sff():
    b = universal_media_bay(X0, BY, BOXW, SFF_V_H) + blank_vent(X0 + BOXW, BY, BOXW, SFF_V_H) + box_sff8(X0 + 2*BOXW, BY)
    return front_frame("HPE ProLiant DL380 Gen11 - Front 8SFF", H, LW, RW, b)

def front_24sff():
    return front_frame("HPE ProLiant DL380 Gen11 - Front 24SFF", H, LW, RW, "".join(box_sff8(X0 + i*BOXW, BY) for i in range(3)))

def front_12lff():
    return front_frame("HPE ProLiant DL380 Gen11 - Front 12LFF", H, LW, RW, grid_lff(X0 + 0.6, (H - 3*LFF_H)/2))

def front_12edsff():
    b = blank_vent(X0, BY, BOXW, SFF_V_H) + edsff_cage(X0 + BOXW, BY) + blank_vent(X0 + 2*BOXW, BY, BOXW, SFF_V_H)
    return front_frame("HPE ProLiant DL380 Gen11 - Front 12EDSFF", H, LW, RW, b)

def front_bezel_view():
    return front_bezel("HPE ProLiant DL380 Gen11 - Front Bezel", H, LW, RW, "gen11")

def rear():
    W, Hh = 448, 87.5
    o = []
    o.append(riser(4, 4, 135, 60, 3, "Primary riser (PCIe 5.0 slots 1-3)"))
    o.append(riser(166, 4, 123, 60, 3, "Secondary riser (slots 4-6)"))
    o.append(riser(293, 4, 100, 36, 2, "Tertiary riser (7-8, optional)"))
    o.append(slot_grille(396, 4, 42, 36, "NS204i-u opt."))
    by = Hh - 21
    o.append(slot_grille(4, by, 82, 17, "OCP 3.0 slot 1"))
    o.append(usb_a_rear(96, by + 1) + usb_a_rear(96, by + 8.5) + uid_led(92, by + 8))
    o.append(rj45(114, by + 3, 11, 9, leds=True) + label(119.5, by + 16.5, "iLO", 2, anchor="middle"))
    o.append(db9(136, by + 3.5) + label(144, by + 16.5, "Serial (opt.)", 2, anchor="middle"))
    o.append(slot_grille(170, by, 76, 17, "OCP 3.0 slot 2"))
    o.append(db15(262, by + 3.5) + label(270.5, by + 16.5, "VGA", 2, anchor="middle"))
    o.append(psu_flex(293 - 2, Hh - 4 - 40.5) + psu_flex(293 + 73.5, Hh - 4 - 40.5))
    o.append(label(331, Hh - 1.2, "PS2", 2, anchor="middle") + label(404, Hh - 1.2, "PS1", 2, anchor="middle"))
    return rear_frame("HPE ProLiant DL380 Gen11 - Rear", W, Hh, "".join(o))

if __name__ == "__main__":
    out = sys.argv[1]
    for name, fn in (("front_8sff", front_8sff), ("front_24sff", front_24sff), ("front_12lff", front_12lff), ("front_12edsff", front_12edsff), ("front_bezel", front_bezel_view), ("rear", rear)):
        open(os.path.join(out, f"DL380-Gen11_{name}.svg"), "w").write(fn())
