# Avocent MergePoint Unity MPU2032 — sources and notes

Status: needs-review (two small questions below; layout otherwise photo-verified).

## Sources
- Product page (MPU2032DAC): https://www.vertiv.com/en-us/products-catalog/monitoring-control-and-management/ip-kvm/avocent-mpu2032dac-digital-kvm-switch/
- Installer/User guide (17.00 x 13.38 x 1.72 in W x D x H, 17 W / 40 W max, ports list): https://www.vertiv.com/491bd0/globalassets/shared/vertiv-avocent-mergepoint-unity-kvm-over-ip-and-serial-console-switch-installer-user-guide.pdf
- Quick install guide: https://vertiv.com/4adbcd/globalassets/products/monitoring-control-and-management/ip-kvm/avocent-mergepoint-unity-quick-installation-guide.pdf
- Photos (not committed): rear https://www.vertiv.com/492ded/globalassets/shared/avocent-mpu2032dac-digital-kvm-switch.png ; front angle https://www.vertiv.com/492df2/globalassets/shared/avocent-mpu2032dac-digital-kvm-switch2.png

## Dimensions used
Front 482.6 x 44.45 mm (1U incl. ears); rear 432 x 43.7 mm. Depth 340 mm. Weight not found (8.6 lb listed only for the 8032).

## Open questions for Cody
1. Single RJ45-style port between PDU 2 and VGA: drawn and labelled "ACI" (guide lists an ACI port for cascading); photo is too small to read the silkscreen.
2. Target port numbering: drawn odd numbers on the top row, even on the bottom row (1/2 ... 31/32) from the photo's two label rows; unconfirmed.
3. Photo is low resolution (800 px); small labels (LAN/PDU/MODEM/SETUP) from the guide's port names.

## Assumptions
- Front: LINK 1, PWR, LINK 2 LEDs and one front USB-A in the centre between two vent areas, orange bottom stripe, Vertiv wordmark as plain text. Ear shapes simplified.
- Both rear AC inlets (A, B) are IEC C14 (dual power model).
