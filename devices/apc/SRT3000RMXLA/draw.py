#!/usr/bin/env python3
"""Generate to-scale front/rear SVGs for APC SRT3000RMXLA (units = mm).
Front: 19in rack face 482.6 x 88.9 (2U incl. ears). Rear: chassis 432 x 85."""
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

# ---------------- FRONT ----------------
def front():
    W, H = 482.6, 88.9
    ear = (W - 432) / 2  # 25.3 each side
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">',
         '<title>APC SRT3000RMXLA - Front (2U)</title>',
         f'<defs>{hexmesh_pattern("hex")}'
         '<linearGradient id="lcd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8ecef"/><stop offset="1" stop-color="#c9d0d6"/></linearGradient></defs>']
    # rack ears
    for x0 in (0, W - ear):
        o.append(f'<rect x="{x0}" y="0.5" width="{ear}" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.5"/>')
        hx = x0 + (8 if x0 == 0 else ear - 8)
        for hy in (7.5, 22, 66.9, 81.4):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')
        # handle
        gx = x0 + (16 if x0 == 0 else ear - 22)
        o.append(f'<rect x="{gx}" y="25" width="6" height="39" rx="2" fill="{MID}" stroke="#555" stroke-width="0.4"/>')
    # chassis face / bezel
    o.append(f'<rect x="{ear}" y="0.5" width="432" height="{H-1}" fill="{DARK}" stroke="{LINE}" stroke-width="0.6"/>')
    bx, by, bw, bh = ear + 4, 6, 312, H - 12
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="{BLK}" stroke="#555" stroke-width="0.6"/>')
    o.append(f'<rect x="{bx+3}" y="{by+3}" width="{bw-6}" height="{bh-6}" rx="2" fill="url(#hex)"/>')
    o.append(label(bx + 32, H/2 + 4, "APC", size=12, fill="#e6e6e6", weight="bold"))
    # display module
    dx, dy, dw, dh = bx + bw + 6, 4, W - ear - (bx + bw + 6) - 4, H - 8
    o.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="3" fill="#111" stroke="#555" stroke-width="0.6"/>')
    cx = dx + dw/2
    o.append(f'<rect x="{cx-7}" y="{dy+4}" width="14" height="6" rx="1.5" fill="{MID}"/>')
    o.append(f'<circle cx="{cx}" cy="{dy+7}" r="1.6" fill="none" stroke="#eee" stroke-width="0.5"/>')
    lx, ly, lw, lh = dx + 8, dy + 13, dw - 16, 37
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="1" fill="url(#lcd)" stroke="#888" stroke-width="0.4"/>')
    o.append(label(lx + 3, ly + 8, "LOAD ▮▮▮", 3.2, "#222"))
    o.append(f'<rect x="{lx+lw-19}" y="{ly+3}" width="15" height="6" rx="1" fill="none" stroke="#222" stroke-width="0.6"/>')
    o.append(label(lx + 3, ly + 24, "Output", 4.4, "#111", weight="bold"))
    o.append(label(lx + lw - 3, ly + 25, "120.0V", 7.2, "#111", "end", "bold"))
    o.append(label(lx + lw/2, ly + 33, "Online", 3.4, "#222", "middle"))
    for i, t in enumerate(("ESC", "▲", "OK", "▼")):
        bxx = lx + 2 + (i % 2) * (lw/2)
        byy = ly + lh + 4 + (i // 2) * 9
        o.append(f'<rect x="{bxx}" y="{byy}" width="{lw/2-4}" height="7" rx="1.5" fill="{MID}" stroke="#555" stroke-width="0.3"/>')
        o.append(label(bxx + (lw/2-4)/2, byy + 5, t, 3, "#eee", "middle"))
    o.append('</svg>')
    return "\n".join(o)

# ---------------- REAR ----------------
def rear():
    W, H = 432, 85
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">',
         '<title>APC SRT3000RMXLA - Rear (2U)</title>',
         '<defs><pattern id="vent" width="5" height="4.33" patternUnits="userSpaceOnUse">'
         f'<rect width="5" height="4.33" fill="{BLK}"/><circle cx="1.25" cy="1.08" r="1.4" fill="#000"/><circle cx="3.75" cy="3.25" r="1.4" fill="#000"/></pattern></defs>']
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.8"/>')
    # --- comms column (left)
    o.append(f'<rect x="4" y="5" width="28" height="75" fill="{DARK}"/>')
    o.append(f'<rect x="9" y="11" width="12" height="5" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="10" y="12.3" width="10" height="2.4" fill="#111"/>')
    o.append(label(15, 20.5, "USB", 2.2, anchor="middle"))
    o.append(rj45(9.5, 27)); o.append(label(15, 39.5, "SERIAL", 2.2, anchor="middle"))
    o.append(rj45(9.5, 47, leds=True)); o.append(label(15, 59.5, "NETWORK", 2.2, anchor="middle"))
    # EPO
    o.append(f'<rect x="36" y="64" width="14" height="7" fill="#2b7bd8" stroke="#124" stroke-width="0.3"/>')
    for i in range(3):
        o.append(f'<circle cx="{38.8+i*4.2}" cy="67.5" r="1.1" fill="#0b2d55"/>')
    o.append(label(30, 69, "EPO", 2.2, anchor="end"))
    # --- SmartSlot / vent area
    o.append(f'<rect x="34" y="5" width="160" height="56" fill="url(#vent)" stroke="#444" stroke-width="0.4"/>')
    o.append(f'<rect x="60" y="8" width="88" height="24" fill="{DARK}" stroke="#666" stroke-width="0.5"/>')
    o.append(label(104, 22, "SmartSlot", 3.2, "#bbb", "middle"))
    o.append(screw(64, 20)); o.append(screw(144, 20))
    o.append(label(110, 77, "SEE TOP COVER FOR SAFETY, REGULATORY, CAUTIONARY AND POWER RATING INFORMATION", 1.6, "#999", "middle"))
    # --- AC input cord (L5-30P)
    o.append(f'<circle cx="176" cy="22" r="11" fill="#111" stroke="#333" stroke-width="0.6"/>')
    o.append(f'<path d="M176,22 C176,50 170,70 150,85" stroke="#111" stroke-width="13" fill="none"/>')
    o.append(label(176, 39.5, "AC IN L5-30P", 2, "#999", "middle"))
    # --- 96VDC external battery connector
    o.append(label(214, 9, "96VDC", 3.2, "#eee", "middle", "bold"))
    o.append(f'<rect x="203" y="12" width="22" height="48" rx="1" fill="#2a2a2a" stroke="#777" stroke-width="0.5"/>')
    for yy in (15, 30, 45):
        o.append(f'<rect x="207" y="{yy}" width="14" height="12" fill="#8a5a2b" stroke="#5a3a1a" stroke-width="0.4"/>')
    o.append(screw(199, 10)); o.append(screw(199, 70)); o.append(screw(229, 70))
    # --- output panel (silver)
    px, py, pw, ph = 240, 4, 186, 77
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="1.5" fill="{SIL}" stroke="#777" stroke-width="0.6"/>')
    o.append(l530r(px + 23, py + 36))
    o.append(label(px + 23, py + 63, "GROUP 3", 2.2, "#222", "middle", "bold"))
    o.append(label(px + 23, py + 66.5, "30 AMP MAX", 2, "#222", "middle"))
    o.append(label(px + 72, py + 6, "OUTPUT: 120 VAC 50/60 Hz", 2, "#222", "middle"))
    for gi, gy in enumerate((py + 9, py + 42)):
        o.append(f'<rect x="{px+60}" y="{gy}" width="{pw-66}" height="30" rx="1" fill="#dfe1e3" stroke="#888" stroke-width="0.4"/>')
        # breaker / group button
        o.append(f'<circle cx="{px+52}" cy="{gy+10}" r="5" fill="#222"/><circle cx="{px+52}" cy="{gy+10}" r="3" fill="#444"/>')
        o.append(label(px + 52, gy + 21, f"GROUP {gi+1}", 1.9, "#222", "middle", "bold"))
        o.append(label(px + 52, gy + 24, "20 AMP MAX", 1.7, "#222", "middle"))
        for k in range(4):
            o.append(nema_520r(px + 66 + k * 28, gy + 4))
    o.append(screw(px + pw - 3.5, 8)); o.append(screw(px + pw - 3.5, 77))
    # chassis ground
    o.append(f'<circle cx="{W-4}" cy="42" r="2.4" fill="#9a9a9a" stroke="#555" stroke-width="0.4"/>')
    o.append(label(W - 4, 49, "⏚", 4, "#ddd", "middle"))
    for (x, y) in ((6, 82), (110, 82), (W-60, 82)):
        pass
    o.append('</svg>')
    return "\n".join(o)

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/SRT3000RMXLA_front.svg", "w").write(front())
    open(f"{out}/SRT3000RMXLA_rear.svg", "w").write(rear())
    print("ok")
