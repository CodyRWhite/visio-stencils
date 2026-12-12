# visio-stencils — notes for Claude sessions

Purpose: to-scale SVG/PNG/Visio stencils of hardware with no usable vendor stencil.

## Workflow for a new device
1. Research: vendor product page, datasheet, install guide (dimensions H x W x D, RU, weight,
   front/rear port layout) and a straight-on front and rear product photo. Record every source
   URL and any assumption in `devices/<vendor>/<model>/NOTES.md`.
2. Draw: `devices/<vendor>/<model>/draw.py OUTDIR` writes the view SVGs (or commit hand-made SVGs).
   SVG units are millimetres; viewBox = real size. Start from `templates/` outlines.
   Rack fronts: 482.6 mm wide incl. ears, height = RU x 44.45 mm. Rears: chassis width/height.
   Non-rack gear (APs, desktop appliances): use the real footprint, views named e.g. Top/Front/Rear.
3. `device.json`: vendor, model, category, rack_units, status, props (Shape Data), views
   (svg, width_mm, height_mm, prompt). Copy `devices/apc/SRT3000RMXLA/device.json` as a pattern.
4. `python3 tools/build_all.py <vendor>/<model>` then look at the PNGs and the sample .vsdx
   (`soffice --headless --convert-to png assets/samples/...vsdx`) before committing.
5. Commit source AND rebuilt assets together.

## Rules
- Never commit vendor photos or vendor artwork. Draw from them; link them in NOTES.md.
- Never invent port layouts. If a view can't be confirmed from a source, set status "needs-review"
  and list the open question in NOTES.md.
- Git: one topic per `feature/<topic>` branch; merge into `main` (integration branch); push both.
  Author commits as Cody White <56890437+CodyRWhite@users.noreply.github.com>, no co-author / "generated with" footers.
- Don't hand-edit anything under `assets/`; it is rebuilt by `tools/build_all.py`.
- Asset file names use the vendor name with spaces replaced by hyphens (e.g. `Cisco-Meraki_MR36.vssx`).
- LibreOffice previews paint transparent areas of a shape's image in its default blue and add a thin
  blue outline. That's a LibreOffice rendering quirk, not a stencil defect; Visio honours PNG transparency.
- Visio needs `visio/pages/pages.xml` (page ID 0, which document.xml's TopPage points at) and
  `visio/windows.xml` even in a stencil; without them it reports "some parts are missing or invalid".
  LibreOffice doesn't care, so a LibreOffice render is NOT proof a file opens in Visio.
