# Dell EMC Unity XT 380 DPE - sources and notes
Status: needs-review.
## Sources
- Unity XT spec sheet (DPE 88.8 x 447.6 x 613.9 mm, 24.6 kg empty, 2 PSUs 100-240 VAC): https://www.delltechnologies.com/asset/en-iq/products/storage/technical-support/h17713_dell_emc_unity_xt_series_ss.pdf
- Unity XT Introduction to the Platform (380/F DPE: per SP 2x 12Gb SAS, 2x 10GbE BaseT, 2x CNA, mgmt, service, up to 2 I/O modules; no mezzanine on 380): https://delltechnologies.com/asset/en-us/products/storage/industry-market/h17782-dell-emc-unity-xt-introduction-to-the-platform.pdf.external
- Rear annotated photo: https://www.compuway.ru/wp-content/uploads/2019/05/Dell-EMC-Unity-XT-380-Rear.png
- Front drive row photo (infohub): Bing result "Disk Array Enclosure (DAE) Options - 380/F ..." (infohub.delltechnologies.com); bezel look: Bing/SANStorageWorks/Inside Systems images of "Unity XT 380 2U Front Bezel" (hex mesh, blue rims, DELL EMC, UNITY XT badge).
## Dimensions used
Front 482.6 x 88.9 (chassis 447.6 mm, ears 17.5 mm); rear 447.6 x 88.9 mm; depth 613.9 mm.
## Assumptions / open questions
- Rear: SPA on top upright, SPB below rotated 180 degrees (matches photo). Order per SP, left to right: PSU, 2x mini-SAS HD (stacked), 2x CNA SFP+ cages, 2x 10GbE BaseT RJ45, fan, mgmt over service RJ45, I/O module slot 0, slot 1. The photo's colour legend is ambiguous about which pair is CNA vs BaseT; assignment follows the Dell text. I/O modules are optional/configurable: drawn as one 4x RJ45 (10GbE BaseT) and one 4x SFP module as in the photo. Confirm.
- Front no bezel: enclosure LED block at left is schematic; drive carriers generic with orange handle; first 4 are system drives (not marked). Spec sheet says 4 embedded SAS ports total (2 per SP) consistent.
