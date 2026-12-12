"""Shared helpers for Cisco Firepower 1000 / Secure Firewall 1200 1U appliances (units = mm)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

SILV = "#c4c6c9"; SILD = "#a9acaf"; PORT = "#0f0f0f"

def hexdefs():
    return hexmesh_pattern("hex", 1.8)

def vent(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="url(#hex)" stroke="#666" stroke-width="0.3"/>'

def rj45_pair(x, y, w, h, leds=True):
    return rj45(x, y, w, h, leds=leds)

def sfp_cage(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b9bbbd" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+1.2}" y="{y+1.6}" width="{w-2.4}" height="{h-3.2}" fill="{PORT}"/>'
            f'<path d="M{x+w/2-1.6},{y+h-1.2} h3.2 l-1.6,-1.8 z" fill="#888"/>')

def usb_a_vert(x, y, w=7, h=14):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/>'
            f'<rect x="{x+1.4}" y="{y+1.2}" width="{w-2.8}" height="{h-2.4}" fill="{PORT}"/>'
            f'<rect x="{x+2.6}" y="{y+1.6}" width="{w-5.2}" height="{h-3.2}" fill="#2a64c8"/>')

def c14(x, y, w=27, h=22):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#151515" stroke="#444" stroke-width="0.4"/>'
            f'<path d="M{x+3},{y+3.5} h{w-6} v{h*0.42} l-3.5,{h*0.28} h-{w-13} l-3.5,-{h*0.28} z" fill="#050505" stroke="#666" stroke-width="0.3"/>'
            f'<rect x="{x+5}" y="{y+5.5}" width="2.6" height="4" fill="#aaa"/><rect x="{x+w-7.6}" y="{y+5.5}" width="2.6" height="4" fill="#aaa"/>'
            f'<rect x="{x+w/2-1.3}" y="{y+h-8.5}" width="2.6" height="3.4" fill="#aaa"/>')

def rocker(x, y, w=11, h=19):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="#e8e8e8" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+1.6}" y="{y+1.6}" width="{w-3.2}" height="{h/2-1.6}" fill="#2b2b2b"/>'
            f'<line x1="{x+w/2}" y1="{y+h*0.62}" x2="{x+w/2}" y2="{y+h*0.62+3.4}" stroke="#333" stroke-width="0.6"/>'
            f'<circle cx="{x+w/2}" cy="{y+h*0.8}" r="1.5" fill="none" stroke="#333" stroke-width="0.5"/>')

def fan(cx, cy, r=18):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#222" stroke="#666" stroke-width="0.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-2.6}" fill="url(#hex)"/>'
            + "".join(f'<circle cx="{cx+dx*(r-1.8)}" cy="{cy+dy*(r-1.8)}" r="0.9" fill="#888"/>' for dx in (-0.7, 0.7) for dy in (-0.7, 0.7)))

def ssd_bay(x, y, w, h, text):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d3d5d7" stroke="#666" stroke-width="0.4"/>'
    s += f'<rect x="{x+9}" y="{y+1.6}" width="{w-18}" height="1.4" fill="#555"/><rect x="{x+9}" y="{y+h-3}" width="{w-18}" height="1.4" fill="#555"/>'
    for sx in (x + 4.5, x + w - 4.5):
        s += f'<circle cx="{sx}" cy="{y+h/2}" r="2.6" fill="#9a9a9a" stroke="#555" stroke-width="0.4"/><line x1="{sx-1.6}" y1="{y+h/2}" x2="{sx+1.6}" y2="{y+h/2}" stroke="#444" stroke-width="0.5"/>'
    s += label(x + w/2, y + h/2 + 0.8, text, 1.8, "#444", "middle")
    return s

def leds_row(x, y, n=3, pitch=4.5, colors=None):
    colors = colors or ["#3c3"] * n
    return "".join(f'<circle cx="{x+i*pitch}" cy="{y}" r="0.8" fill="{colors[i]}" opacity="0.85"/>' for i in range(n))
