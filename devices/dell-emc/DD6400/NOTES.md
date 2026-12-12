# Dell EMC PowerProtect DD6400 (controller head only) - sources and notes
Status: needs-review (rear slot positions approximate; "photo check" done on reseller images only).
## Sources
- DD6400 System Installation and Storage Expansion Guide (weight 63.05 lb / 28.6 kg, 2U controller, ES40 shelves out of scope): https://www.manualslib.com/manual/3620096/Dell-Dd6400.html
- Dell spec sheet h12927 (DD6410/DD6400-class: 17.1 x 28.5 x 3.4 in, 2U): https://www.delltechnologies.com/asset/en-au/products/data-protection/technical-support/h12927-dellemc-powerprotect-dd-ss.pdf
- Front with bezel photo: https://www.compuway.ru/wp-content/uploads/2022/01/Dell-EMC-PowerProtect-DD6400-Front-768x146.jpeg
- Rear photo: https://www.compuway.ru/wp-content/uploads/2022/01/Dell-EMC-PowerProtect-DD6400-Rear.jpg
- Drive layout (bezel off, 12 bays, boot/cache/8TB positions) and ethMa-d note: Dell Info Hub DD6400 overview (infohub.delltechnologies.com) and https://www.dell.com/community/assets/community/687062f5-603c-4f5f-ab9d-31aa7cacb376/communityasset-fc784cc2-f0ad-4e46-892f-f1243f4f5cdd-843465895
## Dimensions used
Front 482.6 x 88.9; rear 434.3 x 86.8 mm (17.1 x 3.4 in); depth ~724 mm (28.5 in) NOT confirmed specifically for DD6400.
## Open questions
- Rear: slot numbering/population (FC, SAS HBA355e, Ethernet I/O modules) differs per config; all slots drawn as blank covers. Left stack 3 slots, centre 2 + 1 half-height, right 2 slots, NDC 4x RJ45 (ethMa-d), iDRAC, serial, VGA, 2x USB, 2x 1100 W PSU positions read from the photo. No rear SSD bays drawn (photo shows none visible).
- Front no bezel: only a low-res drive-layout diagram (Dell Info Hub) was available; carriers drawn generic, right control panel (power, USB, iDRAC direct) from photo/text.
- Dell lists the left front control panel as absent in the guide; left ear drawn plain.
