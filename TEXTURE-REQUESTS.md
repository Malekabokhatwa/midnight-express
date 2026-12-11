# Texture requests

## Car skin (replaces CAR_SKIN, a code-drawn stand-in)

Square 256x256 PNG, used as a multiply layer over the paint colour: mostly light neutral grey (about 80%
grey), with details darker. No colour except the amber and red side markers. Hard pixel edges, no
anti-aliasing blur, and no lighting baked in except subtle grime.

Layout (y from the top):
- **y 0-112, the left side:** front bumper at x 0, rear at x 256, sill at the bottom. The wheel arches
  are centred at x 53 and x 200 (ground level is y 112, the roof is y 0). The door runs from x 78 to x
  158 with its handle at x 150, the belt line is at y 41, and the side windows are y 2-40 (dark glass
  with two thin diagonal glints). The fuel flap is at x 190, y 52. Road grime fades in toward the sill.
- **y 112-192, the top view:** front at the left, the car's right side at the top. Two pop-up headlight
  lids at x 5-22, the hood (x 0-75), the cowl line at x 75, the roof and the trunk lid from x 212.
- **y 192-256, x 0-128, the nose:** grille slats, the bumper intake, a small plate.
- **y 192-256, x 128-256, the tail:** trunk seam, a black garnish band at y 216-222, the bumper split, a
  plate recess.

## Round 5 (9 Dec): wanted, in priority order
1. shop_konbini.png 512x256: service-area shop front, tiles horizontally (kiosk currently borrows a tower facade).
2. town_shops.png 1024x256: four 256x256 night shopfronts (ramen, laundromat, tobacco/lottery, pachinko) for the town street.
3. car_bus.png 256x256: city bus livery in the same atlas layout as car_kitsune.png.
Prompts are in the session reply of that date.

## Round 6 (9 Dec, reviewer pass): asked, prompts as sent
Style for all: PS1-era 1998 Japan at night, straight-on orthographic, chunky pixel art (~4x upscaled), 32-colour
palette, dithered shading, wet rain-dark surfaces, no readable text, no people, matching the konbini front.
1. shop_konbini_side.png 512x358: side wall of that konbini: cream panels, red fascia band continuing round the corner, a staff side door, a drinks poster, an AC unit, pipes, drink crates at the base.
2. shop_konbini_back.png 1024x320: back wall: plain cream panels, two AC units, a steel staff door with a small lamp, a bin enclosure, pipes, grime streaks.
3. town_shops_2.png 2508x627 like town_shops: four more fronts: izakaya with red lantern, kissaten coffee shop, closed shop with pulled metal shutter, video-rental / bookshop.
4. town_side.png 512x512, seamless left-right: weathered side wall of a 2-storey Japanese street shop: tiles or mortar, drainpipe, small frosted window, AC unit, wires.
5. vending.png 512x256: three vending machine fronts side by side (drinks blue, drinks white, cigarettes red), lit buttons and cans.
6. car_truck.png / car_sedan.png / car_taxi.png / car_police.png / car_van.png 256x256, same atlas layout as car_bus.png.

## Round 7 (10 Dec): tunnel signs
- tunnel_signs.png, 256 x 128, two square panels side by side. Left: Japanese expressway tunnel emergency exit sign,
  green field, white running figure toward a door, "非常口" under it. Right: SOS emergency telephone sign, orange field,
  white "SOS" and "非常電話", small phone pictogram. Flat front view, pixel-art, PS1 1998 night expressway style matching
  the other paintings, lit from inside (signs glow), slight grime at edges, no perspective, no background outside the panels.

## MWAH round (11 Dec 2026): shop repaint, for Mr. Tux to generate. Swap is 1:1.
Why: Malek says the current shopfronts read AI-sloppy (gibberish lettering, mushy detail, stretched to the wrong
aspect). Every slot below is mapped by normalised UV, so a PNG at the exact size drops in with no code change:
put it in assets/textures/ under the same filename, re-embed into assets/textures.js (snippet in NOTES), reload.
Faces are lit by the scene now (v1.4.0), so paint them at even "neutral lit" brightness, not pre-glowed.

Style for every slot: PS1-era 1998 Japan at night, straight-on orthographic elevation (no perspective, no vanishing
point), chunky pixel art drawn at 1/4 size then nearest-neighbour upscaled 4x (hard pixel edges, no blur, no AA),
32-colour palette per sheet, ordered-dither shading, rain-damp surfaces, warm interior light from windows only.
NO readable text and NO pseudo-letters: signs carry symbols, kanji-like blocks of 2-3 simple strokes at most, or
pictograms (bowl, cup, coin, ball). No people, no photoreal, no clean modern low-poly, no bevel/glow filters.
Frame edge to edge: the image IS the wall; no sky, no ground strip, no border.

| # | File | Exact WxH | Face in game | Content |
|---|---|---|---|---|
| 1 | shop_konbini.png | 1024x320 | service-area kiosk front (18 m x 5.6 m) | konbini front: glass door centre, two big lit windows with shelves, red/cream fascia band top 20%, pictogram logo, posters, newspaper rack, bin at base |
| 2 | shop_konbini_side.png | 512x358 | kiosk short sides (8 m x 5.6 m) | cream panels, fascia band wrapping round, staff door, AC unit, pipes, crates at base |
| 3 | shop_konbini_back.png | 1024x320 | kiosk back (18 m x 5.6 m) | plain panels, two AC units, steel door + small lamp, bin cage, pipes, grime streaks |
| 4 | town_shops.png | 1024x192 | town street fronts, 4 panels of 256x192 (4:3) side by side | ramen shop / laundromat / tobacco-lottery kiosk / pachinko entrance, each a full ground-floor front with its own sign board |
| 5 | town_shops_2.png | 1024x256 | town street fronts, 4 panels of 256x256 (1:1) | izakaya with red lantern / kissaten coffee / closed shop with pulled shutter / video-rental shop |
| 6 | town_shops_3.png (NEW) | 1024x256 | 4 more 1:1 fronts, kills the visible repeat | dry cleaner / tiny bar with sliding door / florist (closed, buckets) / bicycle shop with shutter half down |
| 7 | town_side.png | 512x512, seamless left-right | side walls of the town shops (7 m deep) | weathered mortar/tile side wall, drainpipe, frosted window, AC unit, wires |

Panel rule for 4-6: each 256-px panel is one shop, centred, edge to edge, and must not bleed into its neighbour
(the code samples each panel with a 0.002 inset). Bottom 6 px of each panel = the shop's step/threshold.
Done looks like: at 360p render with dither on, each shop reads as a different trade from 20 m by colour and
pictogram alone, and nothing looks like writing you could try to read.

Status: current files stay as placeholders until these arrive. town_shops_3 is optional: the code uses it if
the key exists in assets/textures.js and falls back to the 8 current fronts otherwise.
