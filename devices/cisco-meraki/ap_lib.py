"""Shared drawing helpers for the Cisco Meraki / Cisco Wireless access points and MX desktop appliances.
Units = mm. Import from a model draw.py:

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
    from drawlib import *; from ap_lib import *
"""
from drawlib import svg_open, svg_close, label, rj45, screw  # noqa: F401

WHITE = "#f1f2f3"; WHITE2 = "#e2e4e6"; EDGE = "#8b8f94"; SEAM = "#b9bcc0"; HOLE = "#1d1f21"; TEXTG = "#6b6f74"
GREEN = "#43b02a"


def pad_view(o):
    return "\n".join(o)


# ---------------------------------------------------------------- generic parts
def dc_jack(cx, cy, r=4.2):
    """5.5 x 2.5 mm barrel jack seen face-on."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#9a9da1" stroke="#555" stroke-width="0.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.68}" fill="{HOLE}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.2}" fill="#8a8d90"/>')


def reset_hole(cx, cy, r=0.9):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+0.5}" fill="{WHITE2}" stroke="{EDGE}" stroke-width="0.3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HOLE}"/>')


def kensington(cx, cy, w=7.0, h=3.0, vertical=False):
    if vertical:
        w, h = h, w
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{min(w,h)/2}" fill="{HOLE}" '
            f'stroke="{EDGE}" stroke-width="0.4"/>')


def foot(cx, cy, w=7.0, h=3.0):
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="0.8" fill="{WHITE2}" '
            f'stroke="{EDGE}" stroke-width="0.4"/><rect x="{cx-w/2+1}" y="{cy-h/2+0.8}" width="{w-2}" height="{h-1.6}" fill="#cfd2d5"/>')


def usb_a(x, y, w=13.5, h=6.0):
    """USB-A receptacle, x,y top-left (face-on)."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b9bcc0" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" fill="{HOLE}"/>'
            f'<rect x="{x+2}" y="{y+h/2-0.3}" width="{w-4}" height="1.4" fill="#bbb"/>')


def rj45_port(x, y, w=14.0, h=12.0, shield=True):
    """RJ45 jack face-on (metal shell, dark opening, contacts)."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0.6" fill="#b9bcc0" stroke="#555" stroke-width="0.4"/>'
         f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" fill="{HOLE}"/>'
         f'<rect x="{x+w/2-2.2}" y="{y+h-2.6}" width="4.4" height="1.6" fill="#b9bcc0"/>')
    for i in range(8):
        s += f'<rect x="{x+2+i*(w-4)/8+0.2}" y="{y+1.4}" width="0.7" height="{h*0.3}" fill="#d9b44a"/>'
    return s


def led_dot(cx, cy, r=0.9, color=GREEN):
    return f'<circle cx="{cx}" cy="{cy}" r="{r+0.5}" fill="#d4d6d9"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'


def hasp(cx, cy, w=5.0, h=12.0):
    """Security hasp (flat loop)."""
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{w/2}" fill="#c4c7cb" stroke="{EDGE}" stroke-width="0.4"/>'
            f'<rect x="{cx-w/2+1.2}" y="{cy-h/2+1.2}" width="{w-2.4}" height="{h-2.4}" rx="{(w-2.4)/2}" fill="#8e9297"/>')


def wordmark(x, y, t, size, fill=TEXTG, anchor="middle"):
    return label(x, y, t, size, fill, anchor, "bold")


# ---------------------------------------------------------------- outlines
def squircle_path(W, H, r):
    k = 0.5523
    return (f"M{r},0 H{W-r} C{W-r+r*k},0 {W},{r-r*k} {W},{r} V{H-r} C{W},{H-r+r*k} {W-r+r*k},{H} {W-r},{H} "
            f"H{r} C{r-r*k},{H} 0,{H-r+r*k} 0,{H-r} V{r} C0,{r-r*k} {r-r*k},0 {r},0 Z")


def wedge_path(L, W, bow=None, rc=3.0):
    """Footprint of the elongated MR36/44/46/56 body: bowed long edges, small corner radius."""
    b = bow if bow is not None else 0.035 * W
    return (f"M{rc},{b} Q{L/2},{-b} {L-rc},{b} Q{L},{b} {L},{b+rc} V{W-b-rc} Q{L},{W-b} {L-rc},{W-b} "
            f"Q{L/2},{W+b} {rc},{W-b} Q0,{W-b} 0,{W-b-rc} V{b+rc} Q0,{b} {rc},{b} Z")


# ---------------------------------------------------------------- family views
def wedge_top(model, L, W, logo="Cisco Meraki", status="draw"):
    """MR36/44/46/56 'Top' = face seen from below when ceiling mounted: footprint L x W,
    end caps, logo text and the status LED (LED sits on the left end cap)."""
    b = 0.035 * W
    o = [svg_open(L, W, f"Cisco Meraki {model} - Top (face seen from below)")]
    o.append(f'<path d="{wedge_path(L, W)}" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    for x in (0.24 * L, 0.76 * L):  # panel seams between end caps and centre section
        o.append(f'<line x1="{x}" y1="{b*0.6}" x2="{x}" y2="{W-b*0.6}" stroke="{SEAM}" stroke-width="0.4"/>')
    o.append(f'<path d="M{0.04*L},{W*0.5} H{0.22*L}" stroke="none"/>')
    o.append(wordmark(L / 2, W / 2 + W * 0.04, logo, W * 0.12))
    o.append(f'<rect x="{1.6}" y="{W/2-3}" width="1.6" height="6" rx="0.8" fill="{GREEN}"/>')  # LED on end cap
    o.append(label(L / 2, W - b - 3, model, W * 0.07, TEXTG, "middle"))
    o.append(svg_close())
    return pad_view(o)


def squircle_top(model, W, logo="CISCO", led_y=0.82, rr=0.2, ring=False):
    """MR57 / CW917x 'Top': square footprint W x W, logo and LED below it."""
    o = [svg_open(W, W, f"{model} - Top (face seen from below)")]
    o.append(f'<path d="{squircle_path(W, W, W*rr)}" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    if ring:
        o.append(f'<circle cx="{W/2}" cy="{W/2}" r="{W*0.40}" fill="none" stroke="{SEAM}" stroke-width="0.5"/>')
    else:  # two shallow concave scoops on the left/right sides
        for sx in (0.14, 0.86):
            o.append(f'<path d="M{W*sx},{W*0.17} Q{W*(sx+(0.015 if sx<0.5 else -0.015))},{W*0.5} {W*sx},{W*0.83}" fill="none" stroke="{SEAM}" stroke-width="0.5"/>')
    o.append(wordmark(W / 2, W * 0.5, logo, W * 0.075))
    o.append(f'<rect x="{W/2-0.5}" y="{W*led_y-2.2}" width="1.0" height="4.4" rx="0.5" fill="{GREEN}"/>')
    o.append(svg_close())
    return pad_view(o)


def wedge_ports(model, L, W, eth_label="Eth0, PoE"):
    """MR36/44/46/56 'Ports' = back (mount) face L x W: desk-mount feet, mount-cradle slots and the
    cable access bay holding DC jack, Eth0/PoE RJ45 and reset pinhole. Kensington on the left end edge."""
    b = 0.035 * W
    o = [svg_open(L, W, f"Cisco Meraki {model} - Ports (back panel)")]
    o.append(f'<path d="{wedge_path(L, W)}" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    for x in (0.24 * L, 0.76 * L):
        o.append(f'<line x1="{x}" y1="{b*0.6}" x2="{x}" y2="{W-b*0.6}" stroke="{SEAM}" stroke-width="0.4"/>')
    # feet and mount-cradle attachment slots (positions read from the MR36/MR56 guide diagram)
    for fx in (0.32 * L, 0.68 * L):
        for fy in (0.28 * W, 0.72 * W):
            o.append(foot(fx, fy, 7.0, 3.2))
    for fy in (0.135 * W, 0.865 * W):
        o.append(f'<rect x="{0.5*L-7.5}" y="{fy-2.2}" width="15" height="4.4" rx="1" fill="{WHITE2}" stroke="{EDGE}" stroke-width="0.4"/>')
    # cable access bay
    bx, by, bw, bh = 0.795 * L, 0.20 * W, 0.17 * L, 0.575 * W
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="#d5d8db" stroke="{EDGE}" stroke-width="0.5"/>')
    pw = min(bw - 4, 14.0)
    cy = by + bh * 0.55
    o.append(dc_jack(bx + bw / 2, cy - 11, 3.4))
    o.append(rj45_port(bx + bw / 2 - pw / 2, cy - 4.5, pw, 11.0))
    o.append(reset_hole(bx + bw / 2, cy + 11))
    o.append(label(bx + bw / 2, by + bh - 2.4, eth_label, 2.2, TEXTG, "middle"))
    o.append(label(bx + bw / 2, cy - 17, "12V DC", 2.0, TEXTG, "middle"))
    o.append(kensington(3.2, W / 2, 3.0, 7.0, vertical=False))  # Kensington hard point on the left end edge
    o.append(svg_close())
    return pad_view(o)


def squircle_ports_mr57(W):
    """MR57 'Ports' = back panel 260 x 260 (layout from the MR57 guide 'Back Panel' diagram)."""
    o = [svg_open(W, W, "Cisco Meraki MR57 - Ports (back panel)")]
    o.append(f'<path d="{squircle_path(W, W, W*0.2)}" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    o.append(f'<path d="{squircle_path(W*0.68, W*0.76, W*0.07).replace("M", "M", 1)}" transform="translate({W*0.16},{W*0.17})" fill="{WHITE2}" stroke="{SEAM}" stroke-width="0.5"/>')
    for fx in (0.277, 0.677):
        for fy in (0.26, 0.69):
            o.append(f'<circle cx="{W*fx}" cy="{W*fy}" r="4.2" fill="#cfd2d5" stroke="{EDGE}" stroke-width="0.5"/><circle cx="{W*fx}" cy="{W*fy}" r="2.2" fill="#9ea2a6"/>')
    o.append(f'<rect x="{W*0.405}" y="{W*0.455}" width="{W*0.2}" height="{W*0.16}" rx="2" fill="none" stroke="{SEAM}" stroke-width="0.5"/>')  # label recess
    # cable access bay (top) with ETH0/ETH1/DC
    bx, by, bw, bh = W * 0.27, W * 0.03, W * 0.50, W * 0.20
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="4" fill="#d5d8db" stroke="{EDGE}" stroke-width="0.5"/>')
    py = by + bh * 0.42
    o.append(dc_jack(bx + bw * 0.16, py + 6, 4.0)); o.append(label(bx + bw * 0.16, by + bh - 3, "12V DC", 2.2, TEXTG, "middle"))
    o.append(rj45_port(bx + bw * 0.34, py, 14, 12)); o.append(label(bx + bw * 0.34 + 7, by + bh - 3, "ETH0, PoE", 2.2, TEXTG, "middle"))
    o.append(rj45_port(bx + bw * 0.62, py, 14, 12)); o.append(label(bx + bw * 0.62 + 7, by + bh - 3, "ETH1, PoE", 2.2, TEXTG, "middle"))
    o.append(reset_hole(bx + bw * 0.90, py + 6))
    o.append(usb_a(1.0, W * 0.49 - 7.0, 6.0, 13.5).replace('width="6.0" height="13.5"', 'width="6.0" height="13.5"'))  # USB-A on the left edge (side-on)
    o.append(label(9, W * 0.49 + 11, "USB", 2.4, TEXTG, "start"))
    o.append(kensington(W * 0.735, 2.2, 7.0, 2.4))  # Kensington hard point, top-right edge
    o.append(svg_close())
    return pad_view(o)


def cw_edge_view(model, W, H, parts, title):
    """CW917x 'Ports' = edge view W x H with a recessed port panel. parts(o) appends the connectors."""
    o = [svg_open(W, H, f"{model} - {title}")]
    ft = 3.2  # rubber feet
    top = 0
    o.append(f'<path d="M1,{H-ft-9} L{W*0.2},{H*0.12} L{W/2},{top} L{W*0.8},{H*0.12} L{W-1},{H-ft-9} V{H-ft} H1 Z" '
             f'fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    for fx in (W * 0.18, W * 0.62):
        o.append(f'<rect x="{fx}" y="{H-ft}" width="6" height="{ft}" rx="0.8" fill="#9a9da1" stroke="#555" stroke-width="0.3"/>')
    parts(o)
    o.append(svg_close())
    return pad_view(o)


# ---------------------------------------------------------------- MX67W / MX68W desktop appliances
def mx_front(model, W, H=27.0):
    o = [svg_open(W, H, f"Cisco Meraki {model} - Front")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" rx="2.5" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    o.append(f'<line x1="1" y1="{H*0.78}" x2="{W-1}" y2="{H*0.78}" stroke="{SEAM}" stroke-width="0.4"/>')
    o.append(f'<rect x="{0.12*W-4}" y="{H*0.62}" width="8" height="2.6" rx="1.3" fill="#dfe1e3" stroke="{EDGE}" stroke-width="0.4"/>')  # status LED slot
    o.append(f'<rect x="{0.12*W-3}" y="{H*0.62+0.7}" width="6" height="1.2" rx="0.6" fill="{GREEN}"/>')
    o.append(svg_close())
    return pad_view(o)


def _ant(cx, base_y, ln=85.0, w=9.0):
    return (f'<rect x="{cx-w/2}" y="{base_y-ln}" width="{w}" height="{ln}" rx="{w/2}" fill="#2b2d2f" stroke="#111" stroke-width="0.4"/>'
            f'<rect x="{cx-3.2}" y="{base_y-3}" width="6.4" height="6" fill="#c9a24a" stroke="#7a5f1d" stroke-width="0.3"/>')


def mx_rear(model, W, groups, power_x, reset_x, ant_x, usb=None, H=27.0, ANT=85.0):
    """Rear (port face). View height = body H + ANT (the two dipole antennas stand upright on the rear).
    groups = [(label, x_mm_start, count, pitch_mm)]; usb = x_mm of a rear USB-A or None."""
    T = H + ANT
    o = [svg_open(W, T, f"Cisco Meraki {model} - Rear")]
    for ax in ant_x:
        o.append(_ant(ax, ANT + 3, ANT))
    o.append(f'<rect x="0.3" y="{ANT+0.3}" width="{W-0.6}" height="{H-0.6}" rx="2.5" fill="{WHITE}" stroke="{EDGE}" stroke-width="0.6"/>')
    py = ANT + 5.0
    for (lab, x0, n, pitch) in groups:
        pw = pitch - 1.2
        o.append(f'<rect x="{x0-1.2}" y="{py-1.6}" width="{n*pitch+0.6}" height="{12.2+3.2}" rx="1" fill="#d3d6d9" stroke="{EDGE}" stroke-width="0.4"/>')
        for i in range(n):
            o.append(rj45_port(x0 + i * pitch, py, pw, 11.5))
            o.append(f'<rect x="{x0+i*pitch+1.0}" y="{py-1.1}" width="1.6" height="1.0" fill="{GREEN}"/><rect x="{x0+i*pitch+pw-2.6}" y="{py-1.1}" width="1.6" height="1.0" fill="#e8a317"/>')
        o.append(label(x0 + n * pitch / 2, ANT + H - 3.0, lab, 2.4, TEXTG, "middle"))
    if usb is not None:
        o.append(usb_a(usb, py + 1.5, 13.5, 6.0)); o.append(label(usb + 6.75, ANT + H - 3.0, "USB", 2.4, TEXTG, "middle"))
    o.append(dc_jack(power_x, py + 5.7, 4.4)); o.append(label(power_x, ANT + H - 3.0, "DC", 2.4, TEXTG, "middle"))
    o.append(reset_hole(reset_x, py + 5.7)); o.append(label(reset_x, ANT + H - 3.0, "RESET", 2.0, TEXTG, "middle"))
    o.append(svg_close())
    return pad_view(o)
