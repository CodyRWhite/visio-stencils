# Cisco Secure Firewall 1230 (CSF1230-TD-K9 / CSF1230-ASA-K9): Sources and Notes

Status: needs-review (no straight-on photo of either side; width/depth ordering question below).

## Form Factor
- 1RU, 19in rack mount via 2 supplied rack-mount brackets (spare PID CSF1200-BRKT=; cable guides CSF1200-CBL-MGMT=), 8x 6-32 screws. Guide says 'EIA-310D (19-inch) rack (2-post mounting)'. Front drawn 482.6 wide with brackets attached.
- I/O is on the FRONT (RJ45/SFP+/mgmt/console/USB/SSD); the REAR has only the power switch, AC inlet, 2 fans and a grounding lug pad. Airflow rear to front. Not PoE.

## Sources
- Hardware install guide: https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/hardware/1230-40-50/hw-install-1230-40-50/m_overview.html (front callouts 1-11, rear callouts 1-5, specs, PIDs) and .../m_mount.html (bracket installation)
- Data sheet: https://cisco.com/c/en/us/products/collateral/security/firewalls/secure-firewall-1200-series-ds.html
- Images viewed (not saved): front line art https://www.cisco.com/c/dam/en/us/td/i/400001-500000/480001-490000/484001-485000/484851.jpg ; rear line art .../484846.jpg ; angled product photo .../485001-486000/485593.jpg ; bracket-install drawings .../484848.jpg and .../484849.jpg

## Dimensions
- Guide/data sheet: 1.72 x 11.22 x 17.25 in (4.37 x 28.49 x 43.81 cm), labelled H x W x D; 4.24 kg (1230).
- Drawn as 43.7 H x 438.1 W x 285 D mm, i.e. 17.25 in is the WIDTH and 11.22 in the DEPTH. Reason: the unit mounts in a 19in 2-post rack with brackets, the install drawings and product photo show a wide, shallow chassis, and the 1100 guide uses the same swapped order.

## Ports (Guide Callouts, Front, Left to Right)
Reset (pinhole), USB-A 3.0, USB-C console, mgmt RJ45 (top) over RJ45 console, status LEDs, 8x 1000BASE-T RJ45 (1-8, 2 rows x 4), 4x SFP+ 1/10G (9-12, 2x2), SSD LED, SSD slot (960 GB NVMe, CSF1200-SSD960). 1240 has the same layout; 1250 uses 2.5G ports.

## Assumptions / Open Questions
- QUESTION: confirm width = 438 mm / depth = 285 mm (the spec table order says W 11.22 in). If the chassis really is 285 mm wide the views need redrawing.
- Positions are scaled from the guide line art (front about 1.76 px/mm, rear about 1.54 px/mm); LED row (5 drawn), vent patches and the SSD carrier artwork are approximate.
- Rear: switch, C14 inlet, two fans and grounding pad positions from the guide figure; no rear photo seen.
