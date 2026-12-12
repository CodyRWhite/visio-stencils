# Visio Stencils

To-scale front/rear drawings of rack and network hardware, published as **SVG**, **PNG** and
**Visio stencils (.vssx)**, for gear that has no usable vendor stencil online.

## Layout

```
devices/<vendor>/<model>/     SOURCE (edit here)
  device.json                   metadata, views, real dimensions, Visio shape data
  draw.py                       optional generator for the view SVGs (or commit SVGs directly)
  NOTES.md                      sources used, assumptions, open questions
assets/                       BUILT OUTPUT (regenerate, don't hand-edit)
  svg/<vendor>/                 <Model>_<view>.svg       vector, 1 unit = 1 mm
  png/<vendor>/                 <Model>_<view>.png       300 DPI at real size
  visio/<vendor>/               <Vendor>_<Model>.vssx    one stencil per device
                                <Vendor>_All.vssx        every device for that vendor
  samples/<vendor>/             <Vendor>_<Model>_sample.vsdx  drawing with the shapes placed
templates/                    blank rack-unit outlines (1U-4U front/rear) to start a new drawing
tools/                        build_all.py, build_vssx.py, make_templates.py
docs/                         how-to and conventions
```

Vendor folders are lowercase (`apc`, `cisco`, `hpe`, `dell-emc`, `cisco-meraki`, ...). Model folders
use the vendor's part number. Category (UPS, Switch, Router, Server, Storage, Backup, KVM,
Firewall, Wireless) lives in `device.json` and drives the catalog below.

## Build

```bash
sudo apt install librsvg2-bin && pip install pillow
python3 tools/build_all.py                 # everything
python3 tools/build_all.py apc/SRT3000RMXLA  # one device (vendor bundle is always rebuilt)
```

In Visio: **More Shapes > Open Stencil** and pick a `.vssx` from `assets/visio/<vendor>/`.
Shapes are sized to real dimensions (rack fronts are 19" wide including ears; 1U = 1.75"),
carry Shape Data (model, power, ports, asset tag, serial, hostname, rack location) and have a
connection point on each side.

## Catalog

<!-- CATALOG:START -->
| Vendor | Model | Category | RU | Views | Stencil | Status |
|---|---|---|---|---|---|---|
| Cisco Meraki | MX67W | Firewall | 0U | Front, Rear | [Cisco-Meraki_MX67W.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MX67W.vssx) | needs-review |
| Cisco Meraki | MX68W | Firewall | 0U | Front, Rear | [Cisco-Meraki_MX68W.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MX68W.vssx) | needs-review |
| Cisco | WS-C2960X-24PS-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24PS-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-24PS-L.vssx) | complete |
| Cisco | WS-C2960X-24TD-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24TD-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-24TD-L.vssx) | complete |
| Cisco | WS-C2960X-24TS-LL | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24TS-LL.vssx](assets/visio/cisco/Cisco_WS-C2960X-24TS-LL.vssx) | needs-review |
| Cisco | WS-C2960X-48FPS-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48FPS-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-48FPS-L.vssx) | complete |
| Cisco | WS-C2960X-48TD-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48TD-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-48TD-L.vssx) | complete |
| Cisco | WS-C2960X-48TS-LL | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48TS-LL.vssx](assets/visio/cisco/Cisco_WS-C2960X-48TS-LL.vssx) | needs-review |
| APC | SMX2000RMLV2U | UPS | 2U | Front, Rear | [APC_SMX2000RMLV2U.vssx](assets/visio/apc/APC_SMX2000RMLV2U.vssx) | complete |
| APC | SRT3000RMXLA | UPS | 2U | Front, Rear | [APC_SRT3000RMXLA.vssx](assets/visio/apc/APC_SRT3000RMXLA.vssx) | complete |
| Tripp Lite | SMART1500RM2U | UPS | 2U | Front, Rear | [Tripp-Lite_SMART1500RM2U.vssx](assets/visio/tripp-lite/Tripp-Lite_SMART1500RM2U.vssx) | complete |
| Cisco Meraki | CW9172I | Wireless | 0U | Top, Ports | [Cisco-Meraki_CW9172I.vssx](assets/visio/cisco-meraki/Cisco-Meraki_CW9172I.vssx) | complete |
| Cisco Meraki | CW9176I | Wireless | 0U | Top, Ports | [Cisco-Meraki_CW9176I.vssx](assets/visio/cisco-meraki/Cisco-Meraki_CW9176I.vssx) | needs-review |
| Cisco Meraki | MR36 | Wireless | 0U | Top, Ports | [Cisco-Meraki_MR36.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MR36.vssx) | needs-review |
| Cisco Meraki | MR44 | Wireless | 0U | Top, Ports | [Cisco-Meraki_MR44.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MR44.vssx) | needs-review |
| Cisco Meraki | MR46 | Wireless | 0U | Top, Ports | [Cisco-Meraki_MR46.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MR46.vssx) | needs-review |
| Cisco Meraki | MR56 | Wireless | 0U | Top, Ports | [Cisco-Meraki_MR56.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MR56.vssx) | needs-review |
| Cisco Meraki | MR57 | Wireless | 0U | Top, Ports | [Cisco-Meraki_MR57.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MR57.vssx) | needs-review |
<!-- CATALOG:END -->

## Notes

Drawings are original illustrations made from vendor product photos and datasheets; they are not
vendor artwork. Product names and logos are trademarks of their owners.
