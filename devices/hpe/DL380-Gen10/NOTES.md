# HPE ProLiant DL380 Gen10 - notes

Status: needs-review. No straight-on Gen10 photo could be inspected (QuickSpecs figures are embedded in the PDF only; browser pane was hidden/PDF viewer unusable). Photo check pending for all views.

## Sources
- QuickSpecs: https://www.hpe.com/uk/en/collaterals/collateral.a00008180enw.html (PDF https://www.hpe.com/psnow/doc/a00008180enw.pdf)
- Front 8LFF + UMB figure viewed: https://assets.ext.hpe.com/is/image/hpedam/a00008180enw_block1img?$crimg$
- Rear component list (text): QuickSpecs rear view - primary riser slots 1-3, secondary 4-6, tertiary 7-8, PS1/PS2, serial (optional), VGA, embedded 4x1GbE, iLO, 2x USB 3.0, UID LED, FlexibleLOM.
- Layout structure borrowed from the verified Gen11 figures (same chassis family): https://assets.ext.hpe.com/is/image/hpedam/a50004307enw_block1img2?$crimg$

## Dimensions
SFF 8.73 x 44.54 x 67.94 cm; LFF 8.73 x 44.54 x 73.02 cm; 14.9-19.5 kg (SFF), 17.1-24.5 kg (LFF).
Fronts 482.6 x 88.9 mm; rear 445.4 x 87.3 mm.

## Assumptions (flag)
- Fronts reuse the Gen11 family layout: 8SFF = UMB (box 1) + blank (box 2) + 8 SFF in box 3 (QuickSpecs: 8SFF ships in bay 3; UMB only in box 1). 24SFF = 3 boxes. 12LFF = 4x3.
- Gen10 right-ear control position assumed same as Gen11 (seen on the 8LFF Gen10 figure: LEDs/iLO/USB at right).
- Rear: component set is from the QuickSpecs list; horizontal positions (FlexibleLOM bottom-left, embedded 4x1GbE, ports centre) are an assumption.

## Front Bezel view
- Part: 867809-B21 "HPE Gen10 2U Bezel Kit" (QuickSpecs https://www.hpe.com/uk/en/collaterals/collateral.a00008180enw.html); lock kit 875519-B21 (requires the bezel kit). Reseller listing: https://www.newegg.com/hp-867809-b21/p/181-0083-001E8
- Partly photo-checked: Newegg product images https://c1.neweggimages.com/productimage/nb640/A8UC_1_201907151448257238.jpg (bezel, angled/rotated: silver frame, fine staggered perforation, green HPE mark) and https://c1.neweggimages.com/productimage/nb640/V1DSD201112LAON4.jpg (marketing shot, fine mesh). No straight-on installed-server photo: key-lock position, wing shape and ear visibility are assumptions (drawn like Gen11).

## Open questions
- Confirm rear arrangement (FlexibleLOM vs embedded 4x1GbE position, riser extents) and front ear layout against photos.
