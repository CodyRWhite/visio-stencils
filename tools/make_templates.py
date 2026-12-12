#!/usr/bin/env python3
"""Write blank rack outlines to templates/: <n>U_front.svg (19in incl. ears) and <n>U_rear.svg (17in chassis)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "templates")
U = 44.45


def front(n):
    W, H = 482.6, n * U; ear = (W - 432) / 2
    holes = "".join(
        f'<rect x="{x-3.5}" y="{u*U+y-3}" width="7" height="6" rx="3" fill="#000"/>'
        for u in range(n) for y in (6.35, 22.225, 38.1) for x in (8, W - 8))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<title>{n}U front template</title>'
            f'<rect x="0" y="0" width="{ear}" height="{H}" fill="#1b1b1b"/>'
            f'<rect x="{W-ear}" y="0" width="{ear}" height="{H}" fill="#1b1b1b"/>'
            f'<rect x="{ear}" y="0.5" width="432" height="{H-1}" fill="#2a2a2a" stroke="#0d0d0d"/>{holes}</svg>')


def rear(n):
    W, H = 432, n * U - 3
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<title>{n}U rear template</title>'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="#1b1b1b" stroke="#0d0d0d"/></svg>')


os.makedirs(OUT, exist_ok=True)
for n in (1, 2, 3, 4):
    open(os.path.join(OUT, f"{n}U_front.svg"), "w").write(front(n))
    open(os.path.join(OUT, f"{n}U_rear.svg"), "w").write(rear(n))
print("templates written")
