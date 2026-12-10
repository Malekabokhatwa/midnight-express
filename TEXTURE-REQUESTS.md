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
