# Cisco WS-C3850-48P - sources and notes
Status: needs-review (no product photo could be viewed; see open questions).

## Sources
- Data sheet: https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-3850-series-switches/datasheet_c78-720918.html
- Hardware installation guide ch.1 (front/rear component lists, network modules): https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3850/hardware/installation/guide/b_c3850_hig/b_c3850_hig_chapter_01.html
- Dimensions 44.5 x 44.5 x 4.45 cm (reseller sheet) https://www.router-switch.com/pdf2html/pdf/ws-c3850-48p-l-datasheet.pdf ; CDW spec 1.8 in x 17.5 in x 17.7 in https://m.cdw.com/product/cisco-catalyst-3850-48p-l-switch-48-ports-managed-rack-mountable/3303335
- No photos were saved or used (browser pane hidden, screenshots impossible; router-switch.com blocked by Cloudflare).

## Dimensions used
Front 482.6 x 44.45 (1U with ears). Rear/chassis 444.5 x 43.9 (1.73 in), depth 449.6 mm (17.7 in), ~7.9 kg.

## Assumptions
- Front: control block (Mode, LEDs, USB-A, USB mini-B console) left, 48 RJ45 in 2 rows x 24 (odd top, even bottom, groups of 4), 4-SFP network module (C3850-NM-4-1G style, 2x2) at right. Component list is from the HIG; exact positions/spacing are approximate.
- Rear: component set from HIG callouts (ground, RJ45 console, MGMT, reset, StackWise x2, StackPower x2, fan modules, PSU modules). Order and spacing are from memory of the product, not confirmed. Three fans, PSU A populated (PWR-C1-715WAC), PSU B empty.
## Open questions
- Confirm rear left-to-right order and which side the PSU bays sit on, and port-group spacing/numbering on the front, from a straight-on photo.
