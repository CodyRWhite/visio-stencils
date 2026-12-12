# HPE ProLiant DL380 Gen11 - notes

Status: needs-review (photo check pending for the 24SFF front; everything else was read from HPE QuickSpecs figures).

## Sources
- QuickSpecs (HTML): https://www.hpe.com/us/en/collaterals/collateral.a50004307enw.html
- QuickSpecs (API text): https://support.hpe.com/hpesc/public/api/document/a50004307enw
- Figures viewed (HPE QuickSpecs overview, not stored in repo):
  - Front 8SFF + Universal Media Bay: https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img2?$crimg$
  - Front 12LFF: https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img3?$crimg$
  - Front 12EDSFF: https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img5?$crimg$
  - Rear (standard for all DL380 Gen11): https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img8?$crimg$

## Dimensions
SFF/EDSFF 8.75 x 44.8 x 72.7 cm; LFF 8.75 x 44.8 x 73.25 cm; 16-33 kg (SFF), 18-37 kg (LFF).
Fronts drawn 482.6 x 88.9 mm; rear 448 x 87.5 mm.

## Views and assumptions
- Front 8SFF: Box 1 = Universal Media Bay (DisplayPort + 2x USB 2.0), Box 2 = blank, Box 3 = 8 SFF (matches photo + QuickSpecs).
- Front 24SFF: three 8SFF boxes (QuickSpecs: 8SFF upgradable to 24SFF). Composed from the 8SFF box; no 24SFF photo seen.
- Front 12LFF: 4 x 3 grid (photo).
- Front 12EDSFF (added at Cody's request): box 1 blank, box 2 = 12 slim EDSFF carriers, box 3 blank, per the figure https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img5?$crimg$ . Carrier artwork generic.
- Right ear: power, health, NIC, UID, iLO service port, USB 3.2 Gen1; left ear: serial-number pull tab, drive support label.
- Rear: primary riser slots 1-3, secondary riser 4-6, tertiary riser 7-8 (optional), OCP 3.0 slots (x2, covered), 2 USB 3.2, iLO, serial (optional), VGA, 2 flex-slot PSUs, optional NS204i-u. Horizontal positions scaled from the QuickSpecs rear figure (approximate).
- Variants drawn: 8SFF, 24SFF, 12LFF, 12EDSFF. Other Gen11 cages not drawn: 24/36-bay EDSFF layouts, 8LFF, 8SFF with NVMe/U.3 cages (same face as 8SFF), 2LFF/4LFF/2SFF rear cages.
- Drive carrier artwork (vents, red latch, LEDs) is a generic drawing, not a copy of HPE artwork.

## Front Bezel view
- Part: P50400-B21 "HPE Gen11 2U Bezel Kit" (QuickSpecs: https://support.hpe.com/hpesc/public/api/document/a50004307enw); lock kit 875519-B21 (requires the bezel kit). Note: the coordinator's suggested P48876-B21 is not the bezel in the QuickSpecs.
- Photo-checked (reseller product image, not stored): https://c1.neweggimages.com/productimage/nb1280/16-269-069-02.jpg (Newegg listing https://www.newegg.com/p/N82E16816269069). Shows silver frame with tapered end wings, brick-slot grille, centre HPE mark, small key lock at left. Drawn: frame, wings, brick grille, keyhole, plain text "HPE" (no logo artwork).
- Bezel width 17 in (CDW/Staples listings) = between the rack ears, so ears, left-ear items and right-ear controls are drawn visible. Not directly confirmed on a photo of an installed bezel (open question).

## Open questions
- Confirm 24SFF look and exact rear slot spacing against a straight-on photo (photo check pending, browser pane was hidden).
