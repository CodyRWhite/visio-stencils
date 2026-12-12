# Dell EMC Data Domain DD3300 - sources and notes
Status: needs-review (rear slot geometry from a low-res diagram).
## Sources
- DD3300 Hardware Overview and Installation Guide 6.2: https://www.delltechnologies.com/asset/en-us/products/data-protection/technical-support/docu87489.pdf
- Hardware Features and Specifications 6.2 / 7.x (12x 3.5in 4x3, left/right control panels, rear slots, NDC ethMa-d, serial, iDRAC9, 3.42 x 17.09 x 28.17 in, 72.91 lb): https://www.delltechnologies.com/asset/en-us/products/data-protection/technical-support/docu95868.pdf
- Dell KB 000009376 (numbered rear/front diagrams, based on PowerEdge R740xd): https://www.dell.com/support/kbdoc/en-bb/000009376/data-domain-dd3300-unsupported-connection-types ; rear diagram image https://supportkb.dell.com/img/ka0Do000000r2P8IAI/ka0Do000000r2P8IAI_en_US_1.jpeg
- Front bezel-off photo (reseller): https://files.ekmcdn.com/itinstock/images/dell-emc-r740xd-powerprotect-dd3300-silver-4110-48gb-ram-40.48tb-storage-server-4-94499-p.jpg
- Bezel look: Bing image results for "Dell EMC Data Domain DD3300" (dark mesh bezel, DELL EMC + DATA DOMAIN text).
## Dimensions used
Front 482.6 x 88.9 (2U, ears 24.25 mm); rear 434.1 x 86.9 mm; depth 715.5 mm.
## Assumptions / open questions
- All 12 bays drawn populated; base configs ship with 7 (photo shows blanks in the last bays).
- Control-panel LED/port positions inside the ears are schematic (guide lists the items, not geometry).
- Rear drawn from the KB R740xd diagram: 3 full-height slots (top = opt. 2x10GbE, middle = opt. 4x16G FC, bottom unsupported), half-height slot unsupported, 2 rear drive bays (SSD in 8/16/32 TB), 2 PSUs, NDC 4x RJ45 (4x10GbE), iDRAC9, serial, VGA (unsupported), USB3 (unsupported). Drawn with 2 rear drive bays and 2 PSUs; 1-PSU and bay-count variants not shown. Rear VGA/USB drawn but marked unsupported by Dell.
- DD3300 spec sheet h11340 gives 17.1 x 27.6 x 3.5 in; the hardware guide (28.17 in deep, 3.42 in high) was used.
