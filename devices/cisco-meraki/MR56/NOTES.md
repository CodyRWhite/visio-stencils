# Cisco Meraki MR56 - sources and notes

Status: needs-review (see open questions). Not opened in Microsoft Visio; sample validated in LibreOffice.

## Sources
- Datasheet: https://documentation.meraki.com/MR/MR_Overview_and_Specifications/MR56_Datasheet (comparison table lists MR36/MR44/MR46/MR56)
- Install guide: https://documentation.meraki.com/MR/Installation_Guides/MR56_Installation_Guide
- Dimensions used: 326 x 140.8 x 44.7 mm, 1 kg (excluding desk-mount feet and mount plate). Interfaces: Eth0 5G mGig, 802.3at, 12 V DC 5.5x2.5 mm, reset, Kensington.
- Diagrams used: guide product-view images (side view with LED on the end plate, Kensington on the end plate, back panel with cable access bay); image URLs are under documentation.meraki.com/@api/deki/files/ (MR36 guide 'Back Panel'; MR45 top view 7451, MR45 LED view 8457). Not stored in the repo.
- Reseller/teardown photos of the cable bay (Bing image search 'meraki MR46 back ethernet port DC reset cable bay'): bay holds DC jack (left), RJ45 PoE, reset pinhole (right), per the photo labels '12V DC / PoE+ 802.3at / Reset'.

## Views
- Top: drawn as the face seen from below: footprint L x W, bowed long edges, end-cap seams at 24%/76% (from the guide side/back diagrams), plain-text 'Cisco Meraki' wordmark, LED slot on the left end cap.
- Ports: back (mount) face L x W: 4 desk feet, 2 mount-cradle slots, cable bay at the right end (80-97% of length, 20-78% of width) with DC jack, RJ45, reset; Kensington slot shown on the left end edge.

## Assumptions / open questions (why needs-review)
- Footprint outline is simplified (the real body is a wedge with a curved profile; only the plan outline is drawn).
- Exact positions of DC/RJ45/reset inside the cable bay, and the bay's real size, are estimated from diagram proportions and photos. Reset hole side differs between sources (photo: right of the port; a Meraki community post: left of the port on MR46E).
- LED is physically on the end plate; drawn as a slot at the left end of the Top view. Wordmark text on the real top face not verified for this model.
- USB: none on this model.
