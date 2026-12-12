# Cisco Firepower 1120 (FPR1120-NGFW-K9) - sources and notes

Status: needs-review (front photo-verified; rear from install-guide line art only).

## Form factor
- 1RU, native full-width 19in chassis (436.9 mm); two rack-mount brackets + four M4 screws ship in the box (spare PID FPR1K-RM-BRKT=). No separate rack kit needed. Front drawn 482.6 mm wide with the brackets/ears attached.
- ALL I/O is on the REAR ("I/O side"); the front panel has no connectors or LEDs (logo, hex vent, 'Firepower 1000 Series' text only).
- Airflow I/O side to non-I/O side. Not PoE.

## Sources
- Hardware install guide (features, front/rear panel callouts, specs, PIDs): https://www.cisco.com/c/en/us/td/docs/security/firepower/1100/hw/guide/hw-install-1100/overview.html
- Mirror of the guide text: https://data.nag.wiki/Cisco/Datasheets/FPR1100/FPR1100_Hardware_installation_guide.pdf
- Data sheet (1.72 x 17.2 x 10.58 in HxWxD, 8x RJ45 + 4x SFP, 1RU): https://www.cisco.com/c/en/us/products/collateral/security/firepower-1000-series/datasheet-c78-742469.html
- Front product photo (viewed, straight-on, NOT saved): https://www.cisco.com/c/dam/en/us/td/i/400001-500000/430001-440000/435001-436000/435698.jpg ; front line art https://www.cisco.com/c/dam/en/us/td/i/400001-500000/430001-440000/431001-432000/431601.jpg
- Rear panel line art with 12 numbered callouts (viewed): https://www.cisco.com/c/dam/en/us/td/i/400001-500000/430001-440000/431001-432000/431571.jpg

## Dimensions
- 43.7 H x 436.9 W x 268.7 D mm (1.72 x 17.2 x 10.58 in; the install guide lists the same numbers in H x D x W order). 3.63 kg.

## Ports (guide callouts)
Rear, left to right: power rocker switch, C14 inlet, USB-A 3.0, USB mini-B console, mgmt RJ45 (top) over RJ45 console, 8x GE RJ45 (2 rows x 4, numbered top-to-bottom, left-to-right), 4x SFP (9-12, 2x2), 3 status LEDs, reset button, SSD LED, SSD bay (200 GB SATA).

## Assumptions / open questions
- Rear positions are scaled from the guide line art (about 1.74 px/mm); small items (LED row, reset, vent patches) are approximate.
- USB-A is drawn vertical as in the line art; confirm orientation with a rear photo.
- Exact status-LED count/labels (3 drawn) and SFP numbering order (9,10 top / 11,12 bottom assumed) are not photo-confirmed. Question for Cody: is a straight-on rear photo available to confirm?
