#!/usr/bin/env python3
"""Dell EMC Unity XT 15x3.5in 3U DAE (D3123F): Front, Front no bezel, Rear. Units = mm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dellcommon import *  # noqa

W, H = 482.6, 133.35      # 3U incl. ears
CH = 444.5                # 17.5 in chassis
EAR = (W - CH) / 2        # 19.05

def ears(o):
    for x0 in (0, W - EAR):
        o.append(f'<rect x="{x0}" y="0.4" width="{EAR}" height="{H-0.8}" fill="#262626" stroke="{LINE}" stroke-width="0.4"/>')
    for hx in (EAR/2, W - EAR/2):
        for hy in (7, 44.4, 66.7, 88.9, 126.3):
            if hy in (44.4, 88.9):
                continue
            o.append(f'<rect x="{hx-3.2}" y="{hy-3}" width="6.4" height="6" rx="3" fill="#000"/>')
        for hy in (44.4, 88.9):
            o.append(f'<rect x="{hx-3.2}" y="{hy-3}" width="6.4" height="6" rx="3" fill="#000"/>')

def front_bezel():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="#10141c" stroke="{LINE}" stroke-width="0.5"/>')
    o.append(hex_bezel(EAR + 4, 5, CH - 8, H - 10, 8.5, stroke="#3b63d9", sw=1.0,
                       skip=lambda cx, cy: (abs(cx - (W/2 - 60)) < 44 and abs(cy - H/2) < 18) or (abs(cx - (W - EAR - 45)) < 30 and abs(cy - H/2) < 22)))
    o.append(f'<rect x="{W/2-104}" y="{H/2-10}" width="88" height="20" fill="#0b0d12"/>')
    o.append(label(W/2 - 60, H/2 + 4, "DELL EMC", 9, "#f2f2f2", "middle", "bold"))
    o.append(label(W - EAR - 45, H/2 + 3, "UNITY XT", 6, "#e8e8e8", "middle", "bold"))
    return svgdoc(W, H, "Dell EMC Unity XT 15x3.5in DAE - Front (bezel on, 3U)", "".join(o))

def front_open():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="{DARK}" stroke="{LINE}" stroke-width="0.5"/>')
    # blue side tabs with enclosure LEDs
    o.append(f'<rect x="{EAR}" y="2" width="9" height="{H-4}" fill="#2a4a9a" stroke="#111" stroke-width="0.3"/>')
    o.append(f'<rect x="{W-EAR-9}" y="2" width="9" height="{H-4}" fill="#2a4a9a" stroke="#111" stroke-width="0.3"/>')
    o.append(led(EAR + 4.5, 12, "#3a8dde", 1.1)); o.append(led(EAR + 4.5, 20, "#fc3", 1.1))
    # 15 vertical 3.5in drives, 0-14 left to right
    pitch = (CH - 28) / 15; x0 = EAR + 14
    for i in range(15):
        x = x0 + i * pitch
        o.append(f'<rect x="{x}" y="6" width="{pitch-1.4}" height="{H-12}" rx="1" fill="#0d0d0d" stroke="#555" stroke-width="0.4"/>')
        o.append(f'<rect x="{x+1.2}" y="8" width="{pitch-3.8}" height="{H-34}" fill="#1b1b1b" stroke="#2f2f2f" stroke-width="0.3"/>')
        o.append(f'<rect x="{x+1.2}" y="{H-24}" width="{pitch-3.8}" height="9" fill="#d0722a" stroke="#6a3a10" stroke-width="0.3"/>')
        o.append(led(x + pitch*0.3, H - 10, "#3c3", 0.7)); o.append(led(x + pitch*0.62, H - 10, "#444", 0.7))
    return svgdoc(W, H, "Dell EMC Unity XT 15x3.5in DAE - Front, no bezel (3U)", "".join(o))

def rear():
    Wc, Hc = CH, H
    o = []
    o.append(f'<rect x="0.4" y="0.4" width="{Wc-0.8}" height="{Hc-0.8}" fill="#9fa1a3" stroke="{LINE}" stroke-width="0.7"/>')
    ph = 46; mid = Hc - 2 * ph          # PSU band height / LCC band
    def psu(y, flip):
        g = []
        g.append(f'<rect x="1" y="{y}" width="{Wc-2}" height="{ph}" fill="#d0d2d4" stroke="#666" stroke-width="0.4"/>')
        inlet = iec_c14(8, y + 14, 20, 15)
        g.append(inlet)
        g.append(f'<rect x="40" y="{y+6}" width="{Wc*0.45}" height="{ph-12}" fill="#e8c21f" stroke="#7a6600" stroke-width="0.3"/>')
        g.append(vent_plate(Wc - 120, y + 5, 112, ph - 10, fill="#bfc1c3"))
        g.append(led(32, y + 6, "#3c3", 1.0)); g.append(led(37, y + 6, "#fc3", 1.0))
        return g
    o.extend(psu(1, False))
    o.append(f'<g transform="translate({Wc},{Hc}) rotate(180)">' + "".join(psu(1, True)) + '</g>')
    # LCC strip: LCC A (left) and LCC B (right), each with 2 mini-SAS HD ports + status LEDs
    y0 = ph + 1
    o.append(f'<rect x="1" y="{y0}" width="{Wc-2}" height="{mid-2}" fill="#bfc1c3" stroke="#666" stroke-width="0.4"/>')
    for n, x in enumerate((6, Wc/2 + 3)):
        w = Wc/2 - 9
        o.append(f'<rect x="{x}" y="{y0+3}" width="{w}" height="{mid-8}" fill="#d0d2d4" stroke="#555" stroke-width="0.4"/>')
        o.append(label(x + 6, y0 + 9, f"LCC {'AB'[n]}", 3.4, "#222", "start", "bold"))
        for k in range(2):
            px = x + 60 + k * 36
            o.append(f'<rect x="{px}" y="{y0+8}" width="18" height="{mid-20}" rx="1.5" fill="#b8b8b8" stroke="#444" stroke-width="0.4"/>'
                     f'<rect x="{px+2}" y="{y0+10}" width="14" height="{mid-24}" rx="1" fill="#0b0b0b"/>')
            o.append(label(px + 9, y0 + mid - 6, f"SAS {k}", 2, "#222", "middle"))
        for k, c in enumerate(("#3c3", "#fc3", "#3a8dde")):
            o.append(led(x + w - 14 + k*0 , y0 + 10 + k*6, c, 1.2))
        o.append(f'<rect x="{x+w-40}" y="{y0+8}" width="14" height="{mid-20}" fill="#222"/>')
    return svgdoc(Wc, Hc, "Dell EMC Unity XT 15x3.5in DAE - Rear (3U, PSU / LCC A+B / PSU)", "".join(o))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/UnityXT-DAE-15x3.5_front.svg", "w").write(front_bezel())
    open(f"{out}/UnityXT-DAE-15x3.5_front_nobezel.svg", "w").write(front_open())
    open(f"{out}/UnityXT-DAE-15x3.5_rear.svg", "w").write(rear())
    print("ok")
