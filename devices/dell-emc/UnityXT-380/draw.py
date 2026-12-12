#!/usr/bin/env python3
"""Dell EMC Unity XT 380 DPE (2U, 25x 2.5in): Front, Front no bezel, Rear (SPA top, SPB inverted below). Units = mm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dellcommon import *  # noqa

W, H = 482.6, 88.9
CH = 447.6                # 17.62 in
EAR = (W - CH) / 2        # 17.5

def ears(o):
    for x0 in (0, W - EAR):
        o.append(f'<rect x="{x0}" y="0.4" width="{EAR}" height="{H-0.8}" fill="#262626" stroke="{LINE}" stroke-width="0.4"/>')
    for hx in (EAR/2, W - EAR/2):
        for hy in (7, 44.4, 81.8):
            o.append(f'<rect x="{hx-3.2}" y="{hy-3}" width="6.4" height="6" rx="3" fill="#000"/>')

def front_bezel():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="#10141c" stroke="{LINE}" stroke-width="0.5"/>')
    # honeycomb with blue-lit rims
    o.append(hex_bezel(EAR + 4, 4, CH - 8, H - 8, 7.0, stroke="#3b63d9", sw=1.0,
                       skip=lambda cx, cy: (abs(cx - (W/2 - 45)) < 42 and abs(cy - H/2) < 17) or (abs(cx - (W-EAR-30)) < 20 and cy > H - 42)))
    o.append(f'<rect x="{W/2-85}" y="{H/2-9}" width="80" height="18" fill="#0b0d12"/>')
    o.append(label(W/2 - 45, H/2 + 4, "DELL EMC", 9, "#f2f2f2", "middle", "bold"))
    o.append(f'<circle cx="{W-EAR-30}" cy="{H-25}" r="14" fill="#0b0d12" stroke="#3b63d9" stroke-width="0.8"/>')
    o.append(label(W-EAR-30, H-27, "UNITY", 4, "#e8e8e8", "middle", "bold"))
    o.append(label(W-EAR-30, H-22, "XT", 4, "#e8e8e8", "middle", "bold"))
    return svgdoc(W, H, "Dell EMC Unity XT 380 DPE - Front (bezel on, 2U)", "".join(o))

def front_open():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="{DARK}" stroke="{LINE}" stroke-width="0.5"/>')
    # left status LEDs (enclosure power/fault) in ear area
    o.append(f'<rect x="{EAR+2}" y="10" width="11" height="{H-20}" rx="1.5" fill="#161616" stroke="#555" stroke-width="0.3"/>')
    o.append(led(EAR + 7.5, 18, "#3a8dde", 1.1)); o.append(led(EAR + 7.5, 28, "#fc3", 1.1))
    o.append(label(EAR + 7.5, 40, "DPE", 2.2, "#ccc", "middle"))
    # 25 vertical 2.5in carriers (0-24 left to right); first 4 are system drives
    pitch = 16.6; x0 = EAR + 17.5
    for i in range(25):
        x = x0 + i * pitch
        o.append(f'<rect x="{x}" y="5" width="15.4" height="{H-10}" rx="1" fill="#0d0d0d" stroke="#555" stroke-width="0.4"/>')
        o.append(f'<rect x="{x+1.4}" y="7" width="12.6" height="{H-30}" fill="#1b1b1b" stroke="#2f2f2f" stroke-width="0.3"/>')
        o.append(f'<rect x="{x+1.4}" y="{H-21}" width="12.6" height="10" fill="#d0722a" stroke="#6a3a10" stroke-width="0.3"/>')
        o.append(led(x + 4.5, H - 8, "#3c3", 0.7)); o.append(led(x + 10.5, H - 8, "#444", 0.7))
    return svgdoc(W, H, "Dell EMC Unity XT 380 DPE - Front, no bezel (2U, 25x 2.5in)", "".join(o))

def sp(o, Wc, y0, h, tag):
    """Draw one storage processor row (SPA orientation). Fractions measured from rear reference image."""
    f = lambda a: a * Wc
    def box(a, b, fill="#c9cbcd"):
        return f'<rect x="{f(a)}" y="{y0+1}" width="{f(b)-f(a)}" height="{h-2}" fill="{fill}" stroke="#555" stroke-width="0.4"/>'
    g = []
    # PSU (0 - 16.5%)
    g.append(box(0, 0.165, "#d0d2d4"))
    g.append(iec_c14(f(0.012), y0 + 5, 18, 14))
    g.append(f'<rect x="{f(0.012)}" y="{y0+26}" width="{f(0.14)}" height="8" fill="#2a2a2a"/>')
    g.append(f'<rect x="{f(0.03)}" y="{y0+37}" width="10" height="3" fill="#f08a24"/>')
    g.append(led(f(0.12), y0 + 9, "#3c3", 0.9))
    # 2x 12Gb SAS (mini-SAS HD), stacked
    g.append(box(0.176, 0.228, "#9fa1a3"))
    for i in range(2):
        g.append(f'<rect x="{f(0.18)}" y="{y0+5+i*18}" width="{f(0.044)}" height="14" rx="1.5" fill="#b8b8b8" stroke="#444" stroke-width="0.4"/>'
                 f'<rect x="{f(0.185)}" y="{y0+7+i*18}" width="{f(0.034)}" height="10" rx="1" fill="#0b0b0b"/>')
    # 2x embedded CNA ports (SFP+ cages)
    g.append(box(0.228, 0.294, "#9fa1a3"))
    for i in range(2):
        g.append(sfp(f(0.234) + i * f(0.03), y0 + 15, 11, 11))
    # 2x embedded 10GbE BaseT
    g.append(box(0.300, 0.375, "#9fa1a3"))
    for i in range(2):
        g.append(rj45(f(0.305) + i * 15.5, y0 + 15, 14, 12, leds=True))
    # fan
    g.append(box(0.394, 0.528, "#b9bbbd"))
    g.append(fan_round(f(0.461), y0 + h / 2, 17.5))
    # mgmt (top) / service (bottom) RJ45
    g.append(box(0.535, 0.598, "#9fa1a3"))
    g.append(rj45(f(0.542), y0 + 4, 15, 12, leds=True)); g.append(rj45(f(0.542), y0 + 22, 15, 12, leds=True))
    # I/O module slots 0/1
    g.append(box(0.606, 0.795, "#d0d2d4"))
    for i in range(4):
        g.append(rj45(f(0.611) + i * 19.2, y0 + 14, 17.5, 13.5, leds=True))
    g.append(box(0.800, 0.990, "#d0d2d4"))
    g.append(f'<rect x="{f(0.806)}" y="{y0+7}" width="{f(0.178)}" height="{h-14}" fill="#111" stroke="#444" stroke-width="0.4"/>')
    for i in range(4):
        g.append(sfp(f(0.812) + i * 18.8, y0 + 15, 16, 11))
    o.extend(g)

def rear():
    Wc, Hc = CH, 88.9
    o = []
    o.append(f'<rect x="0.4" y="0.4" width="{Wc-0.8}" height="{Hc-0.8}" fill="#9fa1a3" stroke="{LINE}" stroke-width="0.7"/>')
    h = Hc / 2
    sp(o, Wc, 0, h, "SPA")
    # SPB: same layout rotated 180 degrees
    inner = []
    sp(inner, Wc, 0, h, "SPB")
    o.append(f'<g transform="translate({Wc},{Hc}) rotate(180)">' + "".join(inner) + '</g>')
    o.append(f'<rect x="0.4" y="{h-0.4}" width="{Wc-0.8}" height="0.8" fill="#222"/>')
    return svgdoc(Wc, Hc, "Dell EMC Unity XT 380 DPE - Rear (2U, SPA top / SPB inverted)", "".join(o))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/UnityXT-380_front.svg", "w").write(front_bezel())
    open(f"{out}/UnityXT-380_front_nobezel.svg", "w").write(front_open())
    open(f"{out}/UnityXT-380_rear.svg", "w").write(rear())
    print("ok")
