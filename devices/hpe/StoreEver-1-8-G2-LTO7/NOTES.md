# HPE StoreEver 1/8 G2 Tape Autoloader (LTO-7) — sources and notes

Status: needs-review — photo check pending for the rear view; drive interface not specified.

## Sources
- QuickSpecs (1.7 x 19 x 31.9 in out of box, 11.5 kg, 80 W, 100-240 VAC): https://ik.imagekit.io/pimberly/65707b38e31f5a94719d7ba0/ce43999c/65f3ff8709f3e800122cbb21/mmo_15604649_1504868008_7434_13613.pdf
- User and service guide (front panel, back panel, OCP LEDs, 4-key OCP, 2x16 LCD): https://www.hitachi.co.jp/products/it/ha8000v/download/manuals/tepe/20-STV18AL-UG-ED19.pdf
  (rear figure partial: controller section with fan, Ethernet, Serial, health LED, USB, page ~11) and ED17 copy https://itpfdoc.hitachi.co.jp/manuals/ha8000v/tepe/20-STV18AL-UG-ED17.pdf
- Front photo reference: HPE MSL 1/8 G3 image https://assets.ext.hpe.com/is/image/hpedam/c04154359_block1img (G3 front closely matches G2 line drawing at https://assets.ext.hpe.com/is/image/hpedam/c04123291enw-3200x2133?fmt=png)
- HPE part numbers: N7P34A (LTO-7 FC), N7P35A (LTO-7 SAS).

## Dimensions used
Front 482.6 x 44.45 mm (1U incl. ears); rear 440 x 43.2 mm (width ASSUMED; QuickSpecs gives 19 in incl. ears). Depth ~810 mm.

## Open questions for Cody
1. RESOLVED 2026-12-11: Cody confirmed the drive is SAS (N7P35A); rear drawn with Ethernet, SAS A, SAS B. Rear port positions still need a photo check.
2. Rear photo check pending (no usable straight-on rear photo; only the guide's partial back-panel figure). Position of the power inlet (drawn far left with vent slots) and exact drive/fan/controller spacing are NOT confirmed.
3. Chassis rear width (440 mm) is an assumption.

## Assumptions
- Front proportions from the G3/G2 images: left magazine (mailslot configurable), vents, operator panel (power button, 2x16 LCD, Ready/Clean/Attention/Error LEDs, 4 keys Cancel/Enter/Previous/Next), vents, right magazine. Right ear shows a plain green bar, not the HPE logo.
- Controller section order (Ethernet, Serial factory-use, health LED lower right, USB) from the guide figure.
