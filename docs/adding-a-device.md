# Adding a Device

Got a box that isn't in the catalog yet? Six steps get it there. Draw from vendor photos and
datasheets, but **never commit vendor photos or artwork**, and don't invent port layouts.

1. **Make the folder:** `mkdir -p devices/<vendor>/<model>` (vendor lowercase, model = vendor part number).
2. **Copy the metadata:** take `devices/apc/SRT3000RMXLA/device.json` and edit vendor/model/category/props/views.
3. **Draw the views:** either a `draw.py` that writes the SVGs to the folder given as argv[1]
   (see the SRT3000RMXLA one for helpers: outlets, RJ45, screws, hex mesh), or hand-made SVGs
   saved next to device.json. Use mm units with viewBox = real size; start from `templates/`.
4. **Write `NOTES.md`:** source URLs, dimensions used, assumptions, open questions.
5. **Build and look:** run `python3 tools/build_all.py <vendor>/<model>`, then check `assets/png/<vendor>/` and the sample drawing.
6. **Commit** on `feature/<model>`, merge to `main`, push both.

**Status values** in device.json: `complete`, `needs-review` (layout assumption to confirm), `draft`.
If a view can't be confirmed from a source, use `needs-review` and list the open question in `NOTES.md`.
