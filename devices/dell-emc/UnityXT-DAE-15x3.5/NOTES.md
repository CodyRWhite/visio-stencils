# Dell EMC Unity XT 15-drive 3.5in 3U DAE (D3123F) - sources and notes
Status: needs-review (rear layout not confirmed at port level).

Why this device: the Unity XT 380 DPE exists ONLY as a 2U 25x 2.5in enclosure (spec sheet h17713; platform paper h17782). 3.5in drives on an XT 380 go in a DAE: the 3U 15x 3.5in DAE (hybrid arrays only). Other DAEs for the 380: 2U 25x 2.5in DAE (see UnityXT-380 front for the drive look) and 3U 80x 2.5in DAE (not drawn; the spec sheet gives no dimensions for it). A 2U 12x 3.5in DPE existed only on the original Unity (non-XT) hybrid models, not on XT 380.

## Sources
- Spec sheet (15x3.5in DAE: 3U, 133.35 x 444.5 x 355.6 mm = 5.25 x 17.5 x 14 in, 14.5 kg empty / 30.8 kg full, 2 PSUs, 12Gb SAS, hybrid only): https://www.delltechnologies.com/asset/en-iq/products/storage/technical-support/h17713_dell_emc_unity_xt_series_ss.pdf
- Unity XT Introduction to the Platform, 3.5.2/3.5.3 (15-drive DAE attaches by mini-SAS HD; 80-drive 2.5in DAE exists): https://delltechnologies.com/asset/en-us/products/storage/industry-market/h17782-dell-emc-unity-xt-introduction-to-the-platform.pdf.external
- Photo, bezel on (blue-lit hex bezel, DELL EMC + XT logo; reseller listings found via Bing images for "Unity D3123F"): e.g. DAE listing images on vfmweb / alibaba.
- Photo, bezel off (15 vertical drives in one row, blue side tabs): https://shop.vcenter.ir/wp-content/uploads/2020/06/D3123F.jpg
- Photo, rear (angled, low resolution): alibaba listing "D4123F Unity 3U 15x3.5 Storage Devices Disk Array"; also a straight-on small rear image: https://img2.tradewheel.com/uploads/images/products/4/7/high-performance-d3123f-unity-3u-15x35-drive-dae-fld-rck-storage-devices-d3123f-disk-array-sdd-hard-drive2-0725807001721364283.jpg (looked colour-altered; not relied on).

## Photo-verified
- Front no bezel: 15 vertical 3.5in drives, one row, with side tabs (verified).
- Front with bezel: verified from small listing images (hex pattern, DELL EMC text, XT badge at right; exact badge position approximate).
## Not confirmed (needs-review)
- Rear: only an angled, low-res photo. It shows a PSU band (IEC inlet at one end, fan grille at the other, yellow warning label) at top, a similar PSU band inverted at the bottom, and an LCC strip in between. Drawn as PSU / LCC A + LCC B side by side / PSU. Open questions: are the two LCCs side by side or stacked; the exact port set per LCC (drawn 2x mini-SAS HD + LEDs; the photo suggests RJ45-looking ports that may be a service/other port); PSU width (drawn full width, may be half width with fans).
- Dell's 15-drive DAE figures 26/27 in h17782 and the Unity Hardware Information Guide (Dell Online Support, login) would settle the rear.
