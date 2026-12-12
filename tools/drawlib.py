"""Shared SVG drawing helpers (units = mm). Import from a device draw.py:

    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../tools"))
    from drawlib import *
"""

import math

BLK = "#1b1b1b"; DARK = "#2a2a2a"; MID = "#3c3c3c"; SIL = "#c9cbcd"; LINE = "#0d0d0d"

def screw(x, y, r=2.2):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9a9a9a" stroke="#555" stroke-width="0.4"/>'
            f'<line x1="{x-r*0.6}" y1="{y}" x2="{x+r*0.6}" y2="{y}" stroke="#444" stroke-width="0.5"/>')

def hexmesh_pattern(pid, s=4.2):
    h = s * math.sqrt(3)
    pts = lambda cx, cy: " ".join(f"{cx+s*0.82*math.cos(math.radians(a)):.2f},{cy+s*0.82*math.sin(math.radians(a)):.2f}" for a in range(0, 360, 60))
    return (f'<pattern id="{pid}" width="{3*s:.2f}" height="{h:.2f}" patternUnits="userSpaceOnUse">'
            f'<rect width="{3*s:.2f}" height="{h:.2f}" fill="#3a3a3a"/>'
            f'<polygon points="{pts(0, 0)}" fill="#050505"/><polygon points="{pts(3*s, 0)}" fill="#050505"/>'
            f'<polygon points="{pts(0, h)}" fill="#050505"/><polygon points="{pts(3*s, h)}" fill="#050505"/>'
            f'<polygon points="{pts(1.5*s, h/2)}" fill="#050505"/></pattern>')

def nema_520r(x, y, w=17, h=22):
    """5-20R face, white body. x,y top-left."""
    cx = x + w/2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#f2f2f2" stroke="#888" stroke-width="0.4"/>'
            f'<rect x="{cx-5.5}" y="{y+5}" width="1.6" height="6" fill="#111"/>'           # hot
            f'<path d="M{cx+3.6},{y+5} h1.6 v6 h-1.6 z M{cx+3.6},{y+7.2} h-2.6 v1.6 h2.6 z" fill="#111"/>'  # T neutral
            f'<path d="M{cx-2},{y+19} v-2.6 a2,2 0 0 1 4,0 v2.6 z" fill="#111"/>')       # ground

def l530r(cx, cy, r=17):
    s = ""
    s += f'<circle cx="{cx}" cy="{cy}" r="{r+2}" fill="#1a1a1a"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f2f2f2" stroke="#888" stroke-width="0.4"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.62}" fill="none" stroke="#bbb" stroke-width="0.4"/>'
    for a in (100, 220, 340):
        a0, a1 = math.radians(a-14), math.radians(a+14); rr = r*0.62
        s += (f'<path d="M{cx+rr*math.cos(a0):.2f},{cy+rr*math.sin(a0):.2f} A{rr},{rr} 0 0 1 '
              f'{cx+rr*math.cos(a1):.2f},{cy+rr*math.sin(a1):.2f}" stroke="#111" stroke-width="2" fill="none"/>')
    return s

def rj45(x, y, w=11, h=9, leds=False):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b5b5b5" stroke="#555" stroke-width="0.4"/>'
         f'<rect x="{x+1.2}" y="{y+1.2}" width="{w-2.4}" height="{h-2.4}" fill="#111"/>'
         f'<rect x="{x+w/2-1.8}" y="{y+h-2.4}" width="3.6" height="1.6" fill="#b5b5b5"/>')
    if leds:
        s += f'<rect x="{x+1.4}" y="{y+1.4}" width="1.6" height="1" fill="#3c3"/><rect x="{x+w-3}" y="{y+1.4}" width="1.6" height="1" fill="#fc3"/>'
    return s

def label(x, y, t, size=2.4, fill="#ddd", anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')


def sfp(x, y, w=14, h=9.5):
    """SFP/SFP+ cage, x,y top-left."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c0c0c0" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+1}" y="{y+1.4}" width="{w-2}" height="{h-2.8}" fill="#111"/>')

def led(x, y, color="#3c3", r=0.9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

def rack_ears(W, H, ear=25.3, holes_y=None, fill=BLK):
    """Left/right 19in rack ears for a front view of width W (482.6) and height H."""
    holes_y = holes_y or [y for u in range(round(H / 44.45)) for y in (u*44.45 + 6.35, u*44.45 + 38.1)]
    s = ""
    for x0 in (0, W - ear):
        s += f'<rect x="{x0}" y="0" width="{ear}" height="{H}" fill="{fill}" stroke="{LINE}" stroke-width="0.4"/>'
        hx = x0 + (8 if x0 == 0 else ear - 8)
        for hy in holes_y:
            s += f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>'
    return s

def svg_open(W, H, title, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<title>{title}</title><defs>{defs}</defs>')

def svg_close():
    return "</svg>"
