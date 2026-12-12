"""Shared drawing module for HPE ProLiant rack servers (units = mm).
Used by devices/hpe/<model>/draw.py so drive bays, ears, front-panel controls and
rear components look the same across models.  Import with:

    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    import hpe_family as hf
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

RU = 44.45
RACK_W = 482.6
CHASSIS = "#232323"; BEZEL = "#2e2e2e"; TRAY = "#191919"; LATCH = "#6e2029"; GREEN = "#2fc24a"
AMBER = "#f0a020"; BLUE = "#2b7bd8"

# pitch constants shared by all models
SFF_V_W = 17.6       # vertical SFF carrier pitch (2U, 8 per box)
SFF_V_H = 80.0
SFF_F_W = 76.0       # flat SFF carrier (1U, two rows)
SFF_F_H = 19.2
LFF_W = 105.75       # horizontal LFF carrier
LFF_H = 27.6

def svg_head(W, H, title):
    defs = (f'<pattern id="vent" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="#161616"/>'
            f'<circle cx="1.5" cy="1.5" r="0.85" fill="#000"/></pattern>'
            f'<pattern id="mesh10" width="3.4" height="3.4" patternUnits="userSpaceOnUse"><rect width="3.4" height="3.4" fill="#17181a"/>'
            f'<rect x="0.5" y="0.5" width="1.5" height="1.5" rx="0.3" fill="#5a5d61"/><rect x="2.2" y="2.2" width="1.5" height="1.5" rx="0.3" fill="#5a5d61"/></pattern>'
            f'<pattern id="brick11" width="12" height="4.4" patternUnits="userSpaceOnUse"><rect width="12" height="4.4" fill="#17181a"/>'
            f'<rect x="0.6" y="0.5" width="10.2" height="1.5" rx="0.3" fill="#5a5d61"/><rect x="6.6" y="2.7" width="10.2" height="1.5" rx="0.3" fill="#5a5d61"/>'
            f'<rect x="-5.4" y="2.7" width="10.2" height="1.5" rx="0.3" fill="#5a5d61"/></pattern>'
            f'<pattern id="grille" width="3" height="2.2" patternUnits="userSpaceOnUse"><rect width="3" height="2.2" fill="#2a2a2a"/>'
            f'<rect y="0" width="3" height="1.2" fill="#0a0a0a"/></pattern>')
    return svg_open(W, H, title, defs)

# ------------------------------------------------------------------ drive carriers
def _leds(x, y, vertical=False):
    d = (0, 2.2) if vertical else (2.2, 0)
    return led(x, y, GREEN, 0.7) + led(x + d[0], y + d[1], AMBER, 0.7)

def sff_vertical(x, y, w=SFF_V_W, h=SFF_V_H):
    """2U SFF SmartCarrier (drive standing on edge)."""
    s = f'<rect x="{x+0.3}" y="{y}" width="{w-0.6}" height="{h}" rx="0.8" fill="{TRAY}" stroke="#000" stroke-width="0.3"/>'
    s += f'<rect x="{x+1.2}" y="{y+2}" width="{w-2.4}" height="{h*0.62}" fill="url(#vent)"/>'
    s += f'<rect x="{x+1.2}" y="{y+h*0.62+4}" width="{w-2.4}" height="{h*0.2}" rx="0.8" fill="{LATCH}" stroke="#000" stroke-width="0.2"/>'
    s += _leds(x + w/2 - 1.1, y + h - 5)
    return s

def sff_flat(x, y, w=SFF_F_W, h=SFF_F_H):
    """1U SFF SmartCarrier (drive lying flat, two rows)."""
    s = f'<rect x="{x+0.3}" y="{y+0.3}" width="{w-0.6}" height="{h-0.6}" rx="0.8" fill="{TRAY}" stroke="#000" stroke-width="0.3"/>'
    s += f'<rect x="{x+2}" y="{y+2}" width="{w*0.62}" height="{h-4}" fill="url(#vent)"/>'
    s += f'<rect x="{x+w*0.62+4}" y="{y+2.2}" width="{w*0.2}" height="{h-4.4}" rx="0.8" fill="{LATCH}" stroke="#000" stroke-width="0.2"/>'
    s += _leds(x + w - 7, y + h/2 - 0.0)
    return s

def lff(x, y, w=LFF_W, h=LFF_H):
    """LFF SmartCarrier (horizontal)."""
    s = f'<rect x="{x+0.4}" y="{y+0.3}" width="{w-0.8}" height="{h-0.6}" rx="0.9" fill="{TRAY}" stroke="#000" stroke-width="0.3"/>'
    s += f'<rect x="{x+3}" y="{y+2.6}" width="{w*0.62}" height="{h-5.2}" fill="url(#vent)"/>'
    s += f'<rect x="{x+w*0.62+8}" y="{y+3}" width="{w*0.22}" height="{h-6}" rx="0.9" fill="{LATCH}" stroke="#000" stroke-width="0.2"/>'
    s += _leds(x + w - 9, y + h/2 - 1.1, vertical=True)
    return s

def blank_vent(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BEZEL}" stroke="#000" stroke-width="0.3"/>'
            f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="url(#vent)"/>')

def box_sff8(x, y, h=SFF_V_H):          # 8 vertical SFF drives, one DL380 "box"
    return "".join(sff_vertical(x + i*SFF_V_W, y, SFF_V_W, h) for i in range(8))

def grid_lff(x, y, cols=4, rows=3):
    return "".join(lff(x + c*LFF_W, y + r*LFF_H) for r in range(rows) for c in range(cols))

def grid_sff_flat(x, y, cols, rows=2):
    return "".join(sff_flat(x + c*SFF_F_W, y + r*(SFF_F_H+1.2)) for r in range(rows) for c in range(cols))

def usb_front(x, y, w=13.4, h=6.0, color="#d8d8d8"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="#555" stroke-width="0.3"/>'
            f'<rect x="{x+1}" y="{y+1.4}" width="{w-2}" height="{h-2.8}" fill="#111"/><rect x="{x+1.8}" y="{y+2.3}" width="{w-3.6}" height="0.9" fill="#bbb"/>')

def universal_media_bay(x, y, w, h):
    """Universal media bay: DisplayPort centre, two USB 2.0 ports."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#111" stroke="#000" stroke-width="0.3"/>'
    s += f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" fill="{BEZEL}"/>'
    cx = x + w/2
    s += f'<path d="M{cx-6},{y+h*0.30} h12 v4 l-1.4,1.8 h-9.2 l-1.4,-1.8 z" fill="#0a0a0a" stroke="#888" stroke-width="0.3"/>'
    s += usb_front(x + w*0.14, y + h*0.62) + usb_front(x + w*0.86 - 13.4, y + h*0.62)
    s += label(cx, y + h*0.30 - 2.5, "DP", 2.2, "#aaa", "middle")
    return s

def optical_bay(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{BEZEL}" stroke="#000" stroke-width="0.3"/>'
            f'<rect x="{x+3}" y="{y+h/2-1}" width="{w-6}" height="2" fill="#0a0a0a"/>')

# ------------------------------------------------------------------ ears / front panel
def ear_left(x0, w, H):
    s = f'<rect x="{x0}" y="0" width="{w}" height="{H}" fill="{CHASSIS}" stroke="{LINE}" stroke-width="0.4"/>'
    for u in range(round(H/RU)):
        s += f'<rect x="{x0+4}" y="{u*RU+RU/2-3}" width="7" height="6" rx="3" fill="#000"/>'
    s += f'<rect x="{x0+14}" y="3" width="5.5" height="{min(24, H*0.4):.1f}" rx="1" fill="#cfcfcf" stroke="#777" stroke-width="0.3"/>'   # serial number pull tab
    s += f'<rect x="{x0+13}" y="{H-14 if H>60 else H-11}" width="8" height="9" fill="#e8e8e8" stroke="#777" stroke-width="0.3"/>'      # drive support label
    return s

def ear_right(x0, w, H):
    """Right ear: power/health/NIC/UID, iLO service port, USB 3.x, HPE ear slot."""
    s = f'<rect x="{x0}" y="0" width="{w}" height="{H}" fill="{CHASSIS}" stroke="{LINE}" stroke-width="0.4"/>'
    for u in range(round(H/RU)):
        s += f'<rect x="{x0+w-7.5}" y="{u*RU+RU/2-3}" width="7" height="6" rx="3" fill="#000"/>'
    if H > 60:   # 2U: vertical LED column + ports
        ly = 9
        s += f'<circle cx="{x0+6}" cy="{ly}" r="2.6" fill="#111" stroke="#777" stroke-width="0.3"/><circle cx="{x0+6}" cy="{ly}" r="1.3" fill="{GREEN}"/>'  # power
        s += led(x0+6, ly+8, GREEN, 1.0) + led(x0+6, ly+14, GREEN, 1.0)   # health, NIC
        s += f'<circle cx="{x0+6}" cy="{ly+21}" r="2.2" fill="{BLUE}" stroke="#124" stroke-width="0.3"/>'  # UID
        s += rj45(x0+13.5, 4, 10, 8) + label(x0+18.5, 15, "iLO", 1.8, "#aaa", "middle")
        s += usb_front(x0+13, 20, 10.5, 5.2) + label(x0+18.5, 29, "USB", 1.8, "#aaa", "middle")
        s += f'<rect x="{x0+9}" y="{H-27}" width="{w-18}" height="12" rx="1.5" fill="#0f3d2c" stroke="#000" stroke-width="0.3"/>'  # HPE ear slot (plain, no logo)
    else:        # 1U: LEDs in a row, ports below
        s += f'<circle cx="{x0+5}" cy="7" r="2.4" fill="#111" stroke="#777" stroke-width="0.3"/><circle cx="{x0+5}" cy="7" r="1.2" fill="{GREEN}"/>'
        s += led(x0+12, 7, GREEN, 0.9) + led(x0+17, 7, GREEN, 0.9) + f'<circle cx="{x0+22}" cy="7" r="1.8" fill="{BLUE}"/>'
        s += rj45(x0+4, 17, 9, 7.5) + usb_front(x0+16, 17.5, 10, 5.2)
        s += label(x0+8.5, 28, "iLO", 1.8, "#aaa", "middle") + label(x0+21, 28, "USB", 1.8, "#aaa", "middle")
    return s

def front_frame(title, H, left_w, right_w, body, W=RACK_W):
    o = [svg_head(W, H, title)]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{CHASSIS}"/>')
    o.append(ear_left(0, left_w, H)); o.append(ear_right(W - right_w, right_w, H))
    o.append(f'<rect x="{left_w}" y="0" width="{W-left_w-right_w}" height="{H}" fill="{BEZEL}" stroke="{LINE}" stroke-width="0.3"/>')
    o.append(body); o.append(svg_close())
    return "\n".join(o)

# ------------------------------------------------------------------ rear components
def psu_flex(x, y, w=73.5, h=40.5, label_w="800W"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2b2b2b" stroke="#000" stroke-width="0.4"/>'
    s += f'<rect x="{x+3}" y="{y+4}" width="{w*0.40}" height="{h-8}" fill="url(#grille)"/>'
    # C14 inlet
    ix = x + w*0.52
    s += f'<rect x="{ix}" y="{y+7}" width="{w*0.30}" height="{h-18}" rx="1.5" fill="#0c0c0c" stroke="#666" stroke-width="0.4"/>'
    for k in range(3):
        s += f'<rect x="{ix+4+k*(w*0.30-10)/2.5}" y="{y+12}" width="1.8" height="{h-30}" fill="#bbb"/>'
    s += f'<rect x="{x+w-8}" y="{y+5}" width="4.5" height="{h-10}" rx="1" fill="#3a3a3a" stroke="#555" stroke-width="0.3"/>'  # handle
    s += led(x + w*0.52 + 2, y + h - 5, GREEN, 1.1) + label(x + 3, y + h - 2.2, label_w, 2.0, "#aaa")
    return s

def riser(x, y, w, h, n, tag=None, vertical=False):
    """Stack of n slot covers (PCIe riser)."""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1a1a1a" stroke="#555" stroke-width="0.4"/>'
    gap = 1.2; sh = (h - gap*(n+1)) / n
    for i in range(n):
        s += f'<rect x="{x+1.5}" y="{y+gap+i*(sh+gap)}" width="{w-3}" height="{sh}" fill="url(#grille)" stroke="#444" stroke-width="0.3"/>'
    if tag:
        s += f'<rect x="{x+w/2-len(tag)*0.95}" y="{y+h/2-2.4}" width="{len(tag)*1.9}" height="4.2" fill="#111"/>' + label(x + w/2, y + h/2 + 0.7, tag, 2.0, "#ddd", "middle")
    return s

def slot_grille(x, y, w, h, tag=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#grille)" stroke="#555" stroke-width="0.4"/>'
    if tag: s += label(x + w/2, y + h/2 + 0.8, tag, 2.0, "#cfcfcf", "middle")
    return s

def usb_a_rear(x, y, w=13.4, h=6.2):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfc4c8" stroke="#555" stroke-width="0.3"/>'
            f'<rect x="{x+1}" y="{y+1.4}" width="{w-2}" height="{h-2.8}" fill="#2a6fd0"/>')

def db15(x, y, w=17, h=8.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/>'
            f'<path d="M{x+2.2},{y+1.6} h{w-4.4} l-1.2,{h-3.2} h{-(w-6.8)} z" fill="#1c4f9c"/>')

def db9(x, y, w=16, h=8.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/>'
            f'<path d="M{x+2.2},{y+1.6} h{w-4.4} l-1.2,{h-3.2} h{-(w-6.8)} z" fill="#222"/>')

def rear_frame(title, W, H, body):
    return "\n".join([svg_head(W, H, title),
                      f'<rect x="0.4" y="0.4" width="{W-0.8}" height="{H-0.8}" fill="{CHASSIS}" stroke="{LINE}" stroke-width="0.8"/>',
                      body, svg_close()])

def uid_led(x, y): return led(x, y, BLUE, 1.0)

def edsff_cage(x, y, w=8*SFF_V_W, h=SFF_V_H, n=12):
    """EDSFF (E3.S) cage: n slim vertical carriers in one box."""
    p = w / n
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101010" stroke="#555" stroke-width="0.4"/>'
    for i in range(n):
        cx = x + i*p
        o += f'<rect x="{cx+0.8}" y="{y+1.5}" width="{p-1.6}" height="{h-3}" rx="0.5" fill="{TRAY}" stroke="#000" stroke-width="0.25"/>'
        o += f'<rect x="{cx+2.2}" y="{y+4}" width="{p-4.4}" height="{h*0.55}" fill="url(#vent)"/>'
        o += f'<rect x="{cx+2.0}" y="{y+h*0.55+8}" width="{p-4}" height="{h*0.16}" rx="0.5" fill="{LATCH}"/>'
        o += led(cx + p/2, y + h - 6, GREEN, 0.7)
    return o

# ------------------------------------------------------------------ front bezel (optional HPE security bezel)
FRAME = "#a2a5a8"; FRAME_D = "#7d8084"

def bezel(x, w, H, style="gen11"):
    """HPE security bezel covering the drive area between the ears.
    style gen11: brick-slot grille (P50400-B21 look); gen10: fine staggered perforation.
    Plain text wordmark only; key lock on the left."""
    m = 4.0 if H > 60 else 2.6
    pat = "brick11" if style == "gen11" else "mesh10"
    il, ir = (22, 22) if H > 60 else (16, 16)
    o = f'<rect x="{x}" y="1" width="{w}" height="{H-2}" rx="1.5" fill="{FRAME}" stroke="#555" stroke-width="0.4"/>'
    # slanted end wings (handles)
    o += f'<polygon points="{x+1},{m} {x+il-4},{m+0.5} {x+il+6},{H-m} {x+1},{H-m}" fill="{FRAME_D}"/>'
    o += f'<polygon points="{x+w-1},{m} {x+w-ir+4},{m+0.5} {x+w-ir-6},{H-m} {x+w-1},{H-m}" fill="{FRAME_D}"/>'
    o += f'<rect x="{x+1.5}" y="{H*0.28}" width="5" height="{H*0.44}" rx="1" fill="#0e0e0e"/>'
    o += f'<rect x="{x+w-6.5}" y="{H*0.28}" width="5" height="{H*0.44}" rx="1" fill="#0e0e0e"/>'
    # grille panel (slightly slanted ends)
    o += (f'<polygon points="{x+il},{m} {x+w-ir},{m} {x+w-ir-5},{H-m} {x+il+5},{H-m}" fill="url(#{pat})" stroke="#2a2a2a" stroke-width="0.5"/>')
    # key lock
    kx, ky = x + il + (14 if H > 60 else 10), H/2
    o += f'<circle cx="{kx}" cy="{ky}" r="{3.4 if H>60 else 2.6}" fill="{FRAME_D}" stroke="#444" stroke-width="0.3"/>'
    o += f'<circle cx="{kx}" cy="{ky-0.6}" r="0.9" fill="#111"/><rect x="{kx-0.35}" y="{ky-0.6}" width="0.7" height="{2.0 if H>60 else 1.4}" fill="#111"/>'
    # text wordmark
    cx = x + w/2
    fs = 7.5 if H > 60 else 5
    o += f'<rect x="{cx-fs*1.9}" y="{H/2-fs*0.95}" width="{fs*3.8}" height="{fs*1.9}" fill="#111"/>'
    o += label(cx, H/2 + fs*0.36, "HPE", fs, "#2fcfa0", "middle", "bold")
    return o

def front_bezel(title, H, left_w, right_w, style="gen11", W=RACK_W):
    """Front with the bezel installed: ears (left items, right-ear controls) stay visible."""
    o = [svg_head(W, H, title), f'<rect x="0" y="0" width="{W}" height="{H}" fill="{CHASSIS}"/>',
         ear_left(0, left_w, H), ear_right(W - right_w, right_w, H),
         bezel(left_w, W - left_w - right_w, H, style), svg_close()]
    return "\n".join(o)
