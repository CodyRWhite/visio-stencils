# HPE ProLiant DL360 Gen10 - notes

Status: needs-review. No DL360 Gen10 photo could be inspected (browser pane hidden / PDF viewer unusable). Photo check pending for all views; drive-bay geometry below is a reading, not confirmed.

## Sources
- QuickSpecs PDF (item lists, dimensions): https://cdn.shopify.com/s/files/1/0554/7982/8649/files/a00008159enw.pdf
- HPE page: https://www.hpe.com/us/en/collaterals/collateral.a00008159enw.html
- Front item lists: 8SFF (UMB, drive support label, quick-removal panel, serial pull tab, power, health, NIC, UID, USB 3.0, iLO service port); 10SFF NVMe Premium; 4LFF (optional DVD, display port + USB 2.0 kit, optional SID).
- Rear list: slot 1 (FH), slot 2 (LP), optional slot 3 (2nd CPU), PS1/PS2, VGA, embedded 4x1GbE (not on Network Choice), iLO, optional serial, USB 3.0 x2, optional FlexibleLOM.

## Dimensions
SFF 4.29 x 43.46 x 70.7 cm; LFF 4.29 x 43.46 x 74.98 cm; 13.04-16.27 kg (SFF), 13.77-16.78 kg (LFF).
Fronts 482.6 x 44.45 mm; rear 434.6 x 42.9 mm.

## Assumptions (flag)
- SFF drives drawn lying flat in 2 rows (4 columns for 8SFF, 5 for 10SFF), media/blank area on the right; 4LFF drawn as 4 LFF in one row (optional DVD/SID area not drawn). Right-ear controls copied from DL380 Gen11 layout. All unverified.
- Rear positions are an assumption (slots left, ports centre, PSUs right; PS2 left of PS1).

## Front Bezel view
- Part: 867998-B21 "HPE 1U Gen10 Bezel Kit" (QuickSpecs PDF https://cdn.shopify.com/s/files/1/0554/7982/8649/files/a00008159enw.pdf); lock kit 875519-B21 (requires the bezel kit). The coordinator's guess 867999-B21 was not found; 867998-B21 is the HPE part. Listing: https://www.cdw.com/product/HPE-system-cabinet-bezel-kit-1U/4743172 (1U, DL360 Gen10), size 4.45 x 43.18 cm per Digitec/Galaxus.
- NOT photo-checked for the 1U (reseller pages blocked by bot checks/CAPTCHA, not bypassed). Drawn as the Gen10 look seen on the 2U bezel images (see DL380-Gen10 NOTES), scaled to 1U. Key-lock position and ear visibility are assumptions.

## Open questions
- Verify drive arrangement for 8SFF/10SFF/4LFF and the rear layout from photos.
