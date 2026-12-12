"""Shared helpers for the Dell EMC devices (import from a device draw.py after adding this dir to sys.path)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

def db9(x, y, w=16, h=8, fill="#3b6d8c"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="{fill}" stroke="#222" stroke-width="0.3"/>'
            f'<path d="M{x+2},{y+1.6} h{w-4} l-1.2,{h-3.2} h{-(w-6.4)} z" fill="#b8b8b8" stroke="#555" stroke-width="0.25"/>'
            + "".join(f'<circle cx="{x+3.6+i*(w-7.2)/4}" cy="{y+3}" r="0.55" fill="#222"/>' for i in range(5))
            + "".join(f'<circle cx="{x+5.4+i*(w-10.8)/3}" cy="{y+5}" r="0.55" fill="#222"/>' for i in range(4)))

def vga(x, y, w=16, h=8):
    return db9(x, y, w, h, fill="#2a4fb0")

def usb_a(x, y, w=13, h=6):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/>'
            f'<rect x="{x+1}" y="{y+1.2}" width="{w-2}" height="{h-2.4}" fill="#111"/>'
            f'<rect x="{x+1.6}" y="{y+2.6}" width="{w-3.2}" height="1.1" fill="#9a9a9a"/>')

def iec_c14(x, y, w=22, h=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#111" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+3}" y="{y+3}" width="{w-6}" height="{h-6}" fill="#050505" stroke="#444" stroke-width="0.3"/>'
            + "".join(f'<rect x="{x+w/2+dx-0.8}" y="{y+5}" width="1.6" height="{h-10}" fill="#999"/>' for dx in (-4, 0, 4)))

def fan_round(cx, cy, r, blades=7):
    import math
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0c0c0c" stroke="#444" stroke-width="0.5"/>'
    for i in range(blades):
        a = i * 2 * math.pi / blades
        s += f'<line x1="{cx}" y1="{cy}" x2="{cx+(r-1)*math.cos(a):.2f}" y2="{cy+(r-1)*math.sin(a):.2f}" stroke="#2a2a2a" stroke-width="{r*0.28:.2f}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*0.32}" fill="#2d5da8" stroke="#111" stroke-width="0.3"/>'
    return s

def vent_plate(x, y, w, h, fill="#d6d8da", slots=True):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#777" stroke-width="0.4"/>'
    if slots:
        n = max(2, int(h // 3.2))
        for i in range(n):
            yy = y + 2 + i * (h - 4) / n
            s += f'<rect x="{x+3}" y="{yy:.2f}" width="{w-6}" height="1.2" fill="#555"/>'
    return s

def lff_drive(x, y, w, h, color="#3c3c3c"):
    """3.5in SAS carrier, landscape: latch at left, LEDs top right."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="{BLK}" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" fill="#0d0d0d" stroke="#333" stroke-width="0.3"/>'
            + "".join(f'<rect x="{x+w*0.18+i*w*0.115}" y="{y+h*0.3}" width="{w*0.07}" height="{h*0.4}" fill="#050505"/>' for i in range(6))
            + f'<rect x="{x+3}" y="{y+h*0.35}" width="{w*0.07}" height="{h*0.3}" rx="1" fill="{color}"/>'
            f'<rect x="{x+w-9}" y="{y+2.5}" width="2.2" height="1.2" fill="#3c3"/><rect x="{x+w-5.5}" y="{y+2.5}" width="2.2" height="1.2" fill="#555"/>')

def hex_cell(cx, cy, r, stroke="#8a8a8a", sw=0.8, fill="#0a0a0a"):
    import math
    pts = " ".join(f"{cx+r*math.cos(math.radians(a)):.2f},{cy+r*math.sin(math.radians(a)):.2f}" for a in range(0, 360, 60))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def hex_bezel(x, y, w, h, r, stroke="#8a8a8a", sw=0.8, skip=None):
    """Honeycomb of flat-top hexagons covering a rectangle (Dell 14G/15G style bezel)."""
    import math
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#141414"/>'
    dx = 1.5 * r; dy = math.sqrt(3) * r
    col = 0; cx = x + r
    while cx < x + w - r * 0.5:
        cy = y + (dy / 2 if col % 2 else 0) + (dy / 2 if col % 2 == 0 else 0)
        cy = y + dy / 2 + (dy / 2 if col % 2 else 0)
        while cy < y + h + dy / 2:
            if cy - dy / 2 >= y - 0.01 and cy + dy / 2 <= y + h + 0.01 and not (skip and skip(cx, cy)):
                s += hex_cell(cx, cy, r * 0.92, stroke, sw)
            cy += dy
        cx += dx; col += 1
    return s

def svgdoc(W, H, title, body, defs=""):
    return svg_open(W, H, title, defs) + body + svg_close()
