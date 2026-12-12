#!/usr/bin/env python3
"""Build every device under devices/<vendor>/<model>/ into assets/.

  devices/<vendor>/<model>/device.json   metadata, views, shape data (source of truth)
  devices/<vendor>/<model>/draw.py       optional: generates the view SVGs (python draw.py OUTDIR)
  devices/<vendor>/<model>/*.svg         or hand-made SVGs committed directly

Outputs:
  assets/svg/<vendor>/<Model>_<view>.svg
  assets/png/<vendor>/<Model>_<view>.png        (300 DPI)
  assets/visio/<vendor>/<Vendor>_<Model>.vssx   (one stencil per device)
  assets/visio/<vendor>/<Vendor>_All.vssx       (every device for that vendor)
  assets/samples/<vendor>/<Vendor>_<Model>_sample.vsdx
  README.md catalog table (between CATALOG markers)

Usage: python3 tools/build_all.py [--device-only] [vendor/model ...]   (no args = everything)
  --device-only: skip vendor bundles + README catalog (safe for parallel work)
Needs: python3, rsvg-convert (librsvg2-bin), Pillow.
"""
import glob, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_vssx as bv  # noqa: E402

MM_PER_IN = 25.4
DPI = 300


def slug(name):
    """File-name-safe vendor name: spaces -> hyphens ('Cisco Meraki' -> 'Cisco-Meraki')."""
    return name.replace(" ", "-")


def devices(filters):
    for f in sorted(glob.glob(os.path.join(ROOT, "devices", "*", "*", "device.json"))):
        d = os.path.dirname(f)
        key = os.path.relpath(d, os.path.join(ROOT, "devices")).replace(os.sep, "/")
        if filters and key not in filters:
            continue
        yield key, d, json.load(open(f))


def masters_for(dev, svg_dir):
    out = []
    for v in dev["views"]:
        props = dict(dev.get("props", {}))
        props["View"] = v["view"]
        out.append({
            "name": f'{dev["vendor"]} {dev["model"]} {v["view"]}',
            "prompt": v.get("prompt", ""),
            "svg": os.path.join(svg_dir, v["svg"]),
            "width_in": v["width_mm"] / MM_PER_IN,
            "height_in": v["height_mm"] / MM_PER_IN,
            "props": props,
        })
    return out


def build_device(key, ddir, dev):
    vendor_dir = key.split("/")[0]
    vend, model = slug(dev["vendor"]), dev["model"]
    svg_out = os.path.join(ROOT, "assets", "svg", vendor_dir)
    png_out = os.path.join(ROOT, "assets", "png", vendor_dir)
    vis_out = os.path.join(ROOT, "assets", "visio", vendor_dir)
    smp_out = os.path.join(ROOT, "assets", "samples", vendor_dir)
    for p in (svg_out, png_out, vis_out, smp_out):
        os.makedirs(p, exist_ok=True)

    # 1. SVGs: generate with draw.py if present, else use committed SVGs
    with tempfile.TemporaryDirectory() as tmp:
        if os.path.exists(os.path.join(ddir, "draw.py")):
            subprocess.run([sys.executable, os.path.join(ddir, "draw.py"), tmp], check=True, cwd=ddir)
            src = tmp
        else:
            src = ddir
        for v in dev["views"]:
            shutil.copyfile(os.path.join(src, v["svg"]), os.path.join(svg_out, v["svg"]))

    # 2. PNGs at 300 DPI of real size
    for v in dev["views"]:
        w_px = int(round(v["width_mm"] / MM_PER_IN * DPI))
        png = os.path.join(png_out, v["svg"].rsplit(".", 1)[0] + ".png")
        subprocess.run(["rsvg-convert", "-w", str(w_px), os.path.join(svg_out, v["svg"]), "-o", png], check=True)

    # 3. Per-device stencil + sample drawing
    spec = {"title": f"{vend} {model}", "masters": masters_for(dev, svg_out)}
    bv.build(spec, os.path.join(vis_out, f"{vend}_{model}.vssx"))
    bv.build_sample_vsdx(spec, os.path.join(smp_out, f"{vend}_{model}_sample.vsdx"))
    return spec["masters"]


def update_catalog(all_devs):
    readme = os.path.join(ROOT, "README.md")
    txt = open(readme).read()
    start, end = "<!-- CATALOG:START -->", "<!-- CATALOG:END -->"
    if start not in txt:
        return
    rows = ["| Vendor | Model | Category | RU | Views | Stencil | Status |",
            "|---|---|---|---|---|---|---|"]
    for key, _, dev in sorted(all_devs, key=lambda x: (x[2]["category"], x[0])):
        vd = key.split("/")[0]
        views = ", ".join(v["view"] for v in dev["views"])
        stencil = f'[{slug(dev["vendor"])}_{dev["model"]}.vssx](assets/visio/{vd}/{slug(dev["vendor"])}_{dev["model"]}.vssx)'
        rows.append(f'| {dev["vendor"]} | {dev["model"]} | {dev["category"]} | {dev.get("rack_units", "")}U '
                    f'| {views} | {stencil} | {dev.get("status", "")} |')
    pre, rest = txt.split(start, 1)
    post = rest.split(end, 1)[1]
    open(readme, "w").write(pre + start + "\n" + "\n".join(rows) + "\n" + end + post)


def main():
    device_only = "--device-only" in sys.argv
    filters = set(a for a in sys.argv[1:] if not a.startswith("--"))
    all_devs = list(devices(set()))
    by_vendor = {}
    for key, ddir, dev in devices(filters):
        print(f"== {key}")
        build_device(key, ddir, dev)
    if device_only:
        return
    # vendor bundles always rebuilt from everything for that vendor
    for key, ddir, dev in all_devs:
        by_vendor.setdefault((key.split("/")[0], dev["vendor"]), []).extend(
            masters_for(dev, os.path.join(ROOT, "assets", "svg", key.split("/")[0])))
    for (vd, vend), ms in by_vendor.items():
        if all(os.path.exists(m["svg"]) for m in ms):
            bv.build({"title": f"{vend} - All", "masters": ms},
                     os.path.join(ROOT, "assets", "visio", vd, f"{slug(vend)}_All.vssx"))
    update_catalog(all_devs)


if __name__ == "__main__":
    main()
