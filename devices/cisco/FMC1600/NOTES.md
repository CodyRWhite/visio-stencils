# Cisco FMC 1600 - sources and notes

Status: needs-review (photo check pending).

## Sources
- Hardware install guide (front panel, rear panel, specs): https://www.cisco.com/c/en/us/td/docs/security/firepower/fmc-1600-2600-4600/hw/guide/install-fmc-1600-2600-4600/overview.html
- Getting started guide, rear-panel callout table (USB, eth0/eth1 'labeled 1/2', VGA, CIMC 'M', serial RJ45, UID, PSU1/2, eth2/eth3 SFP+): https://www.cisco.com/c/en/us/td/docs/security/firepower/hw/getting-started/fmc-1600-2600-4600/fmc-1600-2600-4600.html
- Install-guide diagrams viewed (line art, not copied): https://www.cisco.com/c/dam/en/us/td/i/400001-500000/420001-430000/427001-428000/427327.jpg (FMC 1600 front), .../427567.jpg (FMC 2600 front), .../427742.jpg (rear, all models)
- Manual text mirror: https://manualmachine.com/cisco/firepower1600/21775168-hardware-installation-manual

## Dimensions / assumptions
- Chassis 43.2 H x 430 W x 756 D mm (1.7 x 16.89 x 29.8 in), UCS C220-class 1RU; front drawn 482.6 x 44.45 with ears, rear 430 x 43.2.
- Front drawn with the bezel REMOVED so the drives show: 10 SFF bay positions (5 columns x 2 rows), KVM connector + power/UID buttons + status LEDs on the right end. Bezel is not drawn.
- Rear positions read from the install-guide diagram (relative positions, ~1.8 px/mm); PSUs are 2x 770 W AC with C14 inlet. Slot cover contents and exact PSU width are approximations.
- Drive-bay filler panels are shown in the unused bays. Port/LED icons are simplified.
- Source is diagrams only (no product photo viewed; browser pane photo check pending).

## Open questions
- Drive population: 2x SAS HDD in bays 1-2 (top row, columns 1-2, per 'Slot 1 / Slot 2' labels in the guide diagram). Confirm against a photo of a shipping unit that the other 8 positions carry blanks.
- 1600 has no eth2/eth3 SFP+ NIC per the install guide; the upper-middle PCIe slot is drawn as a blank cover. Confirm against a rear photo.
