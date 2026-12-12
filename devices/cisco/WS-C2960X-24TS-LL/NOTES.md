# Cisco WS-C2960X-24TS-LL - sources and notes

Status: needs-review. Shared drawing code: devices/cisco/_lib_2960x.py (LAN Lite; **no** FlexStack-Plus slot (rear left is blank)).

## Sources
- Data sheet (models, uplinks, PoE, dimensions Table 15, weight, power, FlexStack-Plus support Table 27):
  https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-2960-x-series-switches/datasheet_c78-728232.html
- Hardware Installation Guide (front/rear callouts, LEDs):
  https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960x/hardware/installation/guide/b_c2960x_hig/b_c2960x_hig_chapter_01.html
- Q&A (LL models have no stacking slot): https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-2960-x-series-switches/qa_c67-728348.html
- Reference pictures viewed (not saved): HIG figures 346516.jpg (front), 346520.jpg (front detail), 346519.jpg (rear),
  355315.jpg (FlexStack-Plus module) under https://www.cisco.com/c/dam/en/us/td/i/300001-400000/ ; data-sheet photo
  datasheet_c78-728232_0.jpg (family fronts, 24/48 port, 4xSFP vs 2-uplink).

## Dimensions
1U; data sheet H x D x W 1.75 x D x 17.5 in (44.5 x 445 mm chassis, depth in device.json props). Front drawn 482.6 x 44.45 incl. ears; rear 445 x 44.45.

## Assumptions / open questions
- Cisco's own figures cover 24PD/48FPD-class fronts; layout for this model is inferred from them plus the family photo.
- Port pitch, left-panel width and LED/USB positions are estimated to scale from photos, not measured.
- Left front panel: top strip = cisco logo, Mode button, SYST/STAT/SPED/STCK LEDs, 2x USB-A, USB mini-B console; mgmt RJ45 over RJ45 console. Exact LED set/order not verified at high zoom.
- Non-PoE 24-port models drawn with a plain plate left of the ports (as in the family photo); PoE 24-port with vent mesh (as in HIG figure).
- Uplink arrangement: 4xSFP drawn 2x2; 2-uplink models drawn as two stacked cages at the far right (HIG figure). The family photo may show the 2 uplinks side by side - confirm.
- Rear: FlexStack-Plus slot (left viewed from rear), fan exhaust, RPS connector, AC inlet (right) per HIG callouts; exact positions/sizes estimated. Fanless vs fan on non-PoE models not verified (same grille drawn).
- LAN Lite (-LL) front/rear not seen in a dedicated photo: assumed same front as the -L model with 2 SFP uplinks; slot absence is from Cisco text only.
