# Cisco CBS350-8T-E-2G - sources and notes

Status: needs-review (photo check pending).

## Sources
- Datasheet (dimensions, weight, fan/PSU, console RJ45, USB-A, reset): https://www.cisco.com/c/en/us/products/collateral/switches/business-350-series-managed-switches/datasheet-c78-744156.html
- Quick Start Guide callouts (front: 1 System LED, 2 Reset button, 3 Mini USB console port, 4 USB port): https://coloradosos.gov/pubs/elections/VotingSystems/DVS-DemocracySuite517/documentation/Cisco350SeriesSwitchesQuickStart.pdf (mirror of the Cisco Business 350 QSG)
- Product images used for layout only (small angled Cisco comparison-table renders): https://www.cisco.com/c/en/us/products/switches/business-350-series-managed-switches/models-comparison.html
  (cisco-business-switch-350-8-ports.png, -24-ports.png, -48-ports.png under https://www.cisco.com/c/dam/en_us/solutions/small-business/img/comparison-table/)
- Older Sx350 'get to know' page (rear: RJ45 console left, fan(s) middle, IEC power right; SG350 not CBS350): https://www.cisco.com/c/en/us/support/docs/smb/switches/cisco-350-series-managed-switches/smb5417-get-to-know-the-sx350-series-fully-managed-switches.html

## Assumptions (photo check pending)
- No straight-on front photo or any rear photo of a CBS350 could be obtained (vendor/reseller image hosts blocked or low-res). Front layout comes from low-res angled renders; rear is drawn from the SG350 rear diagram plus datasheet text.
- Colour is light grey (as on the renders), not dark; no vendor artwork, plain 'cisco' text wordmark only.
- RJ45 jack 11.8 x 13.2 mm, pitch 12.7 mm, 5 mm gap between 6-column (12-port) blocks; port numbering: odd ports top row, even bottom row (assumed). Exact pitch and left-cluster width are estimates.
- Left cluster: wordmark, System LED, Reset pinhole, mini-USB console, USB-A.
- Rear: RJ45 console, Kensington lock slot, ground screw, IEC C14 inlet, vents. POSITIONS ARE GUESSES; Kensington lock location in particular is unconfirmed.
- 268 x 185 x 44 mm, 1.39 kg, fanless, EXTERNAL power adapter (DC jack on rear instead of IEC inlet). Real footprint, no ears. Views: Front and Rear only (no Top).
## Open questions
- Front: 8 RJ45 in one row, combo ports 9-10 drawn as RJ45 over SFP in two columns (render is ambiguous: could be RJ45 pair + SFP pair). Confirm.
- Rear: DC jack type/position, console, Kensington, vents unconfirmed.
