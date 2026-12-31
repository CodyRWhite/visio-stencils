<h1 align="center">Visio Stencils</h1>

<p align="center">
  <a href="https://github.com/CodyRWhite/visio-stencils/actions/workflows/checks.yml"><img alt="Checks" src="https://github.com/CodyRWhite/visio-stencils/actions/workflows/checks.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/CodyRWhite/visio-stencils"></a>
  <img alt="39 devices" src="https://img.shields.io/badge/devices-39-4468BB">
  <img alt="Visio stencils" src="https://img.shields.io/badge/format-vssx%20%7C%20svg%20%7C%20png-4468BB">
</p>

Drawing a rack and the vendor has no usable stencil for that one box? Visio Stencils has to-scale
drawings of rack and network hardware, published as **SVG**, **PNG** and **Visio stencils
(.vssx)**. Grab a file and drop it into your diagram.

## A Quick Look

| Device | Drawing |
|---|---|
| APC SRT3000RMXLA UPS, front | <img alt="APC SRT3000RMXLA UPS, front, drawing from this repository" src="assets/png/apc/SRT3000RMXLA_front.png" width="560"> |
| Cisco WS-C2960X-48FPS-L switch, front | <img alt="Cisco WS-C2960X-48FPS-L switch, front, drawing from this repository" src="assets/png/cisco/WS-C2960X-48FPS-L_front.png" width="560"> |
| HPE DL380 Gen11 server, 8 SFF front | <img alt="HPE DL380 Gen11 server, 8 SFF front, drawing from this repository" src="assets/png/hpe/DL380-Gen11_front_8sff.png" width="560"> |
| Cisco Meraki CW9172I access point, top | <img alt="Cisco Meraki CW9172I access point, top, drawing from this repository" src="assets/png/cisco-meraki/CW9172I_top.png" width="160"> |

## What's in It

| Folder | What you find there |
|---|---|
| [assets/visio](assets/visio) | Visio stencils (`.vssx`), one per device and one per vendor |
| [assets/svg](assets/svg), [assets/png](assets/png) | The same views as pictures |
| [assets/samples](assets/samples) | Sample drawings with the shapes placed |
| [devices](devices) | The source of each device, with its notes |
| [templates](templates) | Blank rack-unit outlines |
| [tools](tools) | The build scripts and the repository check |

## Status

9 of 39 devices are marked `complete` and 30 `needs-review`. The [catalog](#catalog) says which is which. The
checks on pull requests don't rebuild the drawings or open them in Visio.

## Using a Stencil

1. **Pick your device** in the [catalog](#catalog) and download its `.vssx` from the Stencil column.
   Every device for one vendor is also bundled as `<Vendor>_All.vssx` in `assets/visio/<vendor>/`.
2. **Open it in Visio** with **More Shapes > Open Stencil** and pick the `.vssx`.
3. **Place the shapes.** They're sized to real dimensions (rack fronts are 19" wide including ears;
   1U = 1.75"), carry Shape Data (model, power, ports, asset tag, serial, hostname, rack location)
   and have a connection point on each side.

**Check the status before you rely on a drawing.** `needs-review` means a layout assumption still
has to be confirmed, and the device's `NOTES.md` says which one. The notes also say what a drawing
was checked against, and some haven't been opened in Microsoft Visio yet.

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

## Building

You only need this to change a drawing or add a device. It takes Python 3, `rsvg-convert`
(`librsvg2-bin`) and Pillow:

```bash
sudo apt install librsvg2-bin && pip install pillow
python3 tools/build_all.py                 # everything
python3 tools/build_all.py apc/SRT3000RMXLA  # one device (vendor bundle is always rebuilt)
```

[Adding a Device](docs/adding-a-device.md) walks you through a new one.

## Catalog

<!-- CATALOG:START -->
| Vendor | Model | Category | RU | Views | Stencil | Status |
|---|---|---|---|---|---|---|
| Dell EMC | DD2200 | Backup | 2U | Front, Rear | [Dell-EMC_DD2200.vssx](assets/visio/dell-emc/Dell-EMC_DD2200.vssx) | needs-review |
| Dell EMC | DD3300 | Backup | 2U | Front, Front no bezel, Rear | [Dell-EMC_DD3300.vssx](assets/visio/dell-emc/Dell-EMC_DD3300.vssx) | needs-review |
| Dell EMC | DD6400 | Backup | 2U | Front, Front no bezel, Rear | [Dell-EMC_DD6400.vssx](assets/visio/dell-emc/Dell-EMC_DD6400.vssx) | needs-review |
| HPE | StoreEver-1-8-G2-LTO7 | Backup | 1U | Front, Rear | [HPE_StoreEver-1-8-G2-LTO7.vssx](assets/visio/hpe/HPE_StoreEver-1-8-G2-LTO7.vssx) | needs-review |
| Cisco Meraki | MX67W | Firewall | 0U | Front, Rear | [Cisco-Meraki_MX67W.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MX67W.vssx) | needs-review |
| Cisco Meraki | MX68W | Firewall | 0U | Front, Rear | [Cisco-Meraki_MX68W.vssx](assets/visio/cisco-meraki/Cisco-Meraki_MX68W.vssx) | needs-review |
| Cisco | CSF1230 | Firewall | 1U | Front, Rear | [Cisco_CSF1230.vssx](assets/visio/cisco/Cisco_CSF1230.vssx) | needs-review |
| Cisco | FMC1600 | Firewall | 1U | Front, Rear | [Cisco_FMC1600.vssx](assets/visio/cisco/Cisco_FMC1600.vssx) | needs-review |
| Cisco | FMC2600 | Firewall | 1U | Front, Rear | [Cisco_FMC2600.vssx](assets/visio/cisco/Cisco_FMC2600.vssx) | complete |
| Cisco | FPR1120 | Firewall | 1U | Front, Rear | [Cisco_FPR1120.vssx](assets/visio/cisco/Cisco_FPR1120.vssx) | needs-review |
| Avocent | MPU2032 | KVM | 1U | Front, Rear | [Avocent_MPU2032.vssx](assets/visio/avocent/Avocent_MPU2032.vssx) | needs-review |
| Cisco | C1111-8P | Router | 0U | Top, Front, Rear | [Cisco_C1111-8P.vssx](assets/visio/cisco/Cisco_C1111-8P.vssx) | needs-review |
| Cisco | C8200-1N-4T | Router | 1U | Front, Rear | [Cisco_C8200-1N-4T.vssx](assets/visio/cisco/Cisco_C8200-1N-4T.vssx) | needs-review |
| Cisco | C8300-1N1S-4T2X | Router | 1U | Front, Rear | [Cisco_C8300-1N1S-4T2X.vssx](assets/visio/cisco/Cisco_C8300-1N1S-4T2X.vssx) | needs-review |
| HPE | DL360-Gen10 | Server | 1U | Front 8SFF, Front 10SFF, Front 4LFF, Front Bezel, Rear | [HPE_DL360-Gen10.vssx](assets/visio/hpe/HPE_DL360-Gen10.vssx) | needs-review |
| HPE | DL380-Gen10 | Server | 2U | Front 8SFF, Front 24SFF, Front 12LFF, Front Bezel, Rear | [HPE_DL380-Gen10.vssx](assets/visio/hpe/HPE_DL380-Gen10.vssx) | needs-review |
| HPE | DL380-Gen11 | Server | 2U | Front 8SFF, Front 24SFF, Front 12LFF, Front 12EDSFF, Front Bezel, Rear | [HPE_DL380-Gen11.vssx](assets/visio/hpe/HPE_DL380-Gen11.vssx) | needs-review |
| Dell EMC | UnityXT-380 | Storage | 2U | Front, Front no bezel, Rear | [Dell-EMC_UnityXT-380.vssx](assets/visio/dell-emc/Dell-EMC_UnityXT-380.vssx) | needs-review |
| Dell EMC | UnityXT-DAE-15x3.5 | Storage | 3U | Front, Front no bezel, Rear | [Dell-EMC_UnityXT-DAE-15x3.5.vssx](assets/visio/dell-emc/Dell-EMC_UnityXT-DAE-15x3.5.vssx) | needs-review |
| Cisco | CBS350-24T-4G | Switch | 1U | Front, Rear | [Cisco_CBS350-24T-4G.vssx](assets/visio/cisco/Cisco_CBS350-24T-4G.vssx) | needs-review |
| Cisco | CBS350-48T-4G | Switch | 1U | Front, Rear | [Cisco_CBS350-48T-4G.vssx](assets/visio/cisco/Cisco_CBS350-48T-4G.vssx) | needs-review |
| Cisco | CBS350-8T-E-2G | Switch | 0U | Front, Rear | [Cisco_CBS350-8T-E-2G.vssx](assets/visio/cisco/Cisco_CBS350-8T-E-2G.vssx) | needs-review |
| Cisco | WS-C2960X-24PS-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24PS-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-24PS-L.vssx) | complete |
| Cisco | WS-C2960X-24TD-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24TD-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-24TD-L.vssx) | complete |
| Cisco | WS-C2960X-24TS-LL | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-24TS-LL.vssx](assets/visio/cisco/Cisco_WS-C2960X-24TS-LL.vssx) | needs-review |
| Cisco | WS-C2960X-48FPS-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48FPS-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-48FPS-L.vssx) | complete |
| Cisco | WS-C2960X-48TD-L | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48TD-L.vssx](assets/visio/cisco/Cisco_WS-C2960X-48TD-L.vssx) | complete |
| Cisco | WS-C2960X-48TS-LL | Switch | 1U | Front, Rear | [Cisco_WS-C2960X-48TS-LL.vssx](assets/visio/cisco/Cisco_WS-C2960X-48TS-LL.vssx) | needs-review |
| Cisco | WS-C3850-48P | Switch | 1U | Front, Rear | [Cisco_WS-C3850-48P.vssx](assets/visio/cisco/Cisco_WS-C3850-48P.vssx) | needs-review |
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

## Trademarks

Drawings are original illustrations made from vendor product photos and datasheets; they are not
vendor artwork. Product names and logos are trademarks of their owners.

## Contributing and Security

- **Ideas and bugs** are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) says how a change gets in.
- **Security problems** go in private: see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) for the drawings and scripts in this repository. Product names and logos belong to their owners (see
[Trademarks](#trademarks)), and the MIT license gives you no rights to them.
