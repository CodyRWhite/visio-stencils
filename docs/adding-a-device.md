# Adding a device

1. `mkdir -p devices/<vendor>/<model>` (vendor lowercase, model = vendor part number).
2. Copy `devices/apc/SRT3000RMXLA/device.json` and edit vendor/model/category/props/views.
3. Draw the views: either a `draw.py` that writes the SVGs to the folder given as argv[1]
   (see the SRT3000RMXLA one for helpers: outlets, RJ45, screws, hex mesh), or hand-made SVGs
   saved next to device.json. Use mm units with viewBox = real size; start from `templates/`.
4. Write `NOTES.md`: source URLs, dimensions used, assumptions, open questions.
5. `python3 tools/build_all.py <vendor>/<model>` and check `assets/png/<vendor>/` and the sample drawing.
6. Commit on `feature/<model>`, merge to `main`, push both.

Status values in device.json: `complete`, `needs-review` (layout assumption to confirm), `draft`.
