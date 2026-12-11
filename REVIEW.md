# Playtest review (reviewer pass, 9-10 Dec)

Status key: FIXED / ASKED (waiting on Malek) / TODO (next session).
Round notes from Mr. Tux (Malek's supervising bot, night of 9-10 Dec) are folded in as R1/R2.

## Found and fixed
- FIXED (code, tests not yet run) Settings were one lowercase list: now six Title Case sections plus Reset to Default (NOTES "Settings redesign").
- FIXED Shop sides and back wore the apartment-tower texture. Now Malek's shop_konbini_side / _back paintings (10 Dec).
- FIXED Forecourt black beyond the canopy: 5 lamp posts (lot, parking, crossing) with light pools and collision.
- FIXED Vending machines (station + town) were flat coloured slabs: vending.png, one machine per third of the sheet.
- FIXED Town fronts repeated (4 panels): town_shops_2 adds 4 more (square panels, taller buildings); town_side on shop side walls.
- FIXED Traffic all shared one code skin: sedan/taxi/police/van/truck wear Malek's painted atlases (measured rects in SKIN_RECTS,
  slight self-light so they read at night; sedans/vans/trucks keep a paint tint so the road isn't clones).
- FIXED R1/R2 town only on the far side: near-side town (townBlock side -1, the same block turned 180 degrees so signs read),
  near towers pushed behind it, walkers on both sidewalks, no near town or walkers at service areas.
- FIXED R2 rain drops stayed on the windscreen inside tunnels: drops and film dry off under cover in a few seconds.
- FIXED R2 tunnel a bare tube: jet fan pairs, emergency bays (exit + SOS signs, extinguisher, recess), amber delineators,
  wall grime, extra entrance-zone lighting near the portals.
- FIXED R1/R2 road a flat brown band: asphalt in shaded strips (dark wheel tracks, lighter lane centres, dull shoulders, wandering
  along), puddles in the wheel tracks, lamp reflections streaked on the wet road, tail-light streaks behind every car, lamp pools
  no longer float in the air past the rail (that was the brown sheet beside the road), puddles on town streets.
- FIXED R1/R2 coast a void: sea fog forced far less often (0.35 to 0.18, haze +0.15 to +0.06), surf + rocks at the waterline,
  pine silhouettes on the ridge, wind turbines with beacons, harbour villages (windows, quay lamps, red/green breakwater lights,
  their streaks on the water), more and nearer fishing boats with reflections, far-shore town lights on the horizon, sea lifted.
- FIXED R1 people were black silhouettes: mid-tone coat palette + a little self-fill light (PED_MAT shader), proof close-ups taken.

- FIXED R3 coast from the cockpit: fishing hamlets on a road-level terrace beside the far carriageway in about half the coast
  500 m blocks (houses with lit windows, quay lamps, vending, boats on trailers, blue harbour sign); red/white arrow poles on the sea
  rail; the far carriageway darkened (no lamps of its own) and right-hand lamp pools kept inside the median: the brown band is gone.
- FIXED R3 tunnel amber squares: crash sparks were distance-scaled points, huge beside the cockpit. Now fixed 1.6 px.
- FIXED debug teleport past the median produced a NaN car (black screen); teleport clamps to our carriageway. Normal play is
  covered by the median tests.
- CHECKED toll plaza approach (cockpit), bus in motion; sparks scale.

- FIXED R4 coast hillside: concrete toe wall + lattice-framed slope (法枠) or banded rock face per 240 m, no stair seams
  (slopes interpolate both ends), far-side sodium lamps every 64 m lighting the far lanes and washing the wall.
- FIXED R4 hamlets read from the cockpit: houses 4.5-9 m tall from u 23 (was 27+), 1-3 floors of bigger windows, red lanterns,
  quay lamps along the terrace edge. Sea-side villages cannot read by design: the coast road is 43-64 m above the sea, so the
  rail hides anything not near the horizon. Road-level interest now lives inland + SOS phone posts on the sea rail.
- FIXED R4 city gantry sign 8x4 m -> 6.8x3.4 m at 4.5 m; lamp pools 6.8x11 -> 4.8x7.5 and dimmer, streaks shorter.
- FIXED R4 ME.openStation() with no argument opens the nearest station.
- FIXED negative cash showed as ¥-3,600 (now -¥3,600); repair line says "N% damage".
- FIXED dawn was invisible: last 35 min blend zenith, horizon and glow to blue/violet (dawn.png).
- FIXED ME.teleport clamps to the real wall at s (wallOffsets), so station forecourts are reachable again.
- PLAYED rival race (challenge, F flash, 3 km bar, loss result), police pursuit (heat -> cop spawns behind -> busted fine
  ¥13,600 when stopped), courier loop Mikura -> Hayase (slip, toll ¥700, paid on arrival), dawn screen, motorbike in motion,
  cockpit at 360p (gauges readable). Proof: /tmp/tour/proof-r4/.
- PERF (software renderer only, no real GPU here): city 345 draw calls / 90k tris per frame, coast 174 / 75k, tunnel 188 / 61k.

- FIXED R5 tunnel: fixtures are housings with lit lenses + wall wash (were edge-on strips = diagonal dashes); road pools
  brighter; amber delineators bigger with halos.
- FIXED R5 works zones: a night roadworks site every ~420 m at road level (advance 工事中 board, cones, yellow/black barrier,
  arrow-board truck with chevrons + obb, tripod work lights, excavator and dump truck past the rail). Shoulders darker
  everywhere (base 0.48/0.5): the brown band is gone in works and coast too.
- FIXED R5 coast sea side: tall guide posts with reflectors every 36 m, rail delineators every 12 m, far-shore town raised
  onto the far hills (it sat below the rail line) and fog-free (MAT.distant), squid-fishing boat lights on the horizon.
- FIXED R5 city lamp streaks: one short dim streak per lamp.
- FIXED R5 race balance: the rival held 209 km/h through every bend (unwinnable on the coast). It now brakes for bends
  (37/47/58 m/s), mild catch-up either way, and spawns 70 m back so it can reach a fast player. WON a race on the coast
  ("Beat The Wangan Ghost +¥5,000", win.png).
- FIXED R5 pursuit escape: hiding in a service area never worked (loseT was reset every frame) and a cop passing on the
  road could bust a car parked 26 m away in the forecourt. ESCAPED by pulling into Hayase (esc1.png).
- FIXED R5 radio at 360p: station name 32 px on the LCD + a toast on tuning. Wipers read (blade + toast).
- Note: Tux's s=9000/20000 are tunnel/works on his seed; on seed 1 they are coast. Checked tunnels at 5900/11700, works at 29300+.

## Round 1 (10 Dec, v1.1.0, staging)
- FIXED shop texture glitch: town shopfronts and vending fronts z-fought their own box faces (1-6 cm apart, PS1 snap
  makes them tear). Hidden box faces removed. Proof: shots-round1/shops-before-ztears.png vs shops-after-*.png.
- FIXED fuel "doesn't decrease": relaxed/cruise skipped fuel entirely. Now half rate in relaxed, full in normal; fuel bar in
  chase view; low-fuel warning; free tow in relaxed says it is free. ASK Malek: keep half rate in relaxed? (recommended yes)
- TUNED slide: rear cornering stiffness +7%, about 10% less sideslip in a lane change, 15% less holding full lock.
- ADDED settings panel (O), credits and changes (I), tips + objective line, save backup/recovery/export/import, autopause
  on focus loss, controller menu bridge. FIXED softlocks: empty tank on a station ramp, wreck with no cash.
- NOT DONE: real controller test (no pad here), tower facades still show distant dark streaks (building overlap, not shops).

## Round 2 (10 Dec, v1.2.0, staging)
- FIXED settings in six sections + Reset to Default; economy rebalanced (¥1,300 per km, fines x0.68; NOTES "Economy balance");
  tunnel signs painted; distant towers no longer overlap; controller A on the courier board no longer takes a job.
- Perf measured on Malek's laptop by the Round 2 session (README table).

## v1.3.0 (10 Dec, drift on Shift, staging)
- FIXED drift only while Shift / pad LB is held; without Shift a held full lock at 90 km/h peaks at 20 degrees (v1.2 spun at 80).
  Space alone stops straight. Numbers in NOTES "v1.3.0".
- FIXED crash, thud and click sounds ignored Master Volume (played at full level at 0%) and bypassed the compressor.
- FIXED Controls help overflowed at 640x360.
- UNVERIFIED real controller (stub pad only). UNVERIFIED audio by ear: the pass is analyser measurements, nobody listened.
- FIXED (judge fix round 1) courier and economy test flakes: both were the harness (toll-island bot crash, inherited damage and
  weather; boards priced on the loaded road). Now fixed road sets. No balance change.
- FIXED (judge fix round 1) title text crossed by the station canopy at 720p: the text has its own dark panel.
- FIXED (judge fix round 1) drift proof shots retaken from a road-locked camera with heading/velocity arrows.

## v1.3.1 (10 Dec, Malek playtest 21:32: traffic "swallowed by black things", "appear randomly and I clip into them")
- FIXED cars leaving a service area lagged the narrowing merge and drove up to 8.2 m past the guardrail (over the dark verge,
  through lamp posts with no collision), then snapped 7.8 m sideways into lane 0. Now they follow the merge, min 1.46 m
  from the rail, and join at u -6.2 with no jump. Proof: shots-round2/trafficfix-before.png / -after.png / -arrival.png.
- FIXED arrivals conjured on the entry ramp 115-221 m ahead in view: arrivals are now lane-0 cars that turn in.
- FIXED every spawn (traffic, toll cop) is >= 420 m ahead / 300 m behind, deep in fog; rival + pursuer wait for a clear lane.
- CHECKED drawn bodies match collision boxes (<= 12 cm), every live car collides, no tunnelling at 216 km/h. +6 tests.
- UNVERIFIED by Malek's hand at Tsurumi; traffic ~12% sparser (wider despawn window), judge whether he notices.

## v1.3.2 (11 Dec, Tux root cause: "black things swallow cars, roads, whole gas station")
- FIXED: road height bounded 4..30 m by a grade braking envelope plus a real pull to each region's height; old range -36..+65.
  Shinonome (seed 1) was -7.9 m under the ground plane, now 19.9 m. Before/after shots: shots-round2/blackplane-*.png.
- To check by hand: drive a long works stretch (it rides the 4 m floor often) and a city climb near 27 m.

## Waiting on Malek / Tux
- FIXED tunnel_signs.png: Malek's painting is wired (Round 2, v1.2.0); exit + SOS quarters of the tunnel sign sheet.

## TODO: still to play through and judge (not yet reviewed)
- ASKED Malek: real-GPU frame time on his machine; a lowered sea-level coast stretch (road-plan change).
- Nothing else open from the reviewer list. Next pass: replay start to dawn in one sitting at real speed.

## v1.4.0 MWAH visual round (11 Dec): Tux audit items
- FIXED: S1-1 crushed blacks (the 16 audit frames now 28-41 mean luminance; before 12-31, toll chase 62), S1-2 cockpit (pillar, mirror, wheel, radio, tip), S1-3 title
  framing + panel ghosting + 640x360 settings scroll, S1-4 chase tail bar, S1-6 solar-panel slope, S1-9 toll sign clip (reads now),
  S2-11 markings, S2-13 dawn, S2-15 map, S2-16/17 station menu + Esc stack, S2-18 help palette, S2-23 shop weather falloff, S2-24 contact shadows
  (poles, pumps), S2-25 prompt size, S3-34 settings row/value spacing.
- PARTIAL: S1-5 city depth (lift only; no parked layer/curbs), S1-7 tunnel (lift; no new fixtures/signage), S1-8 stations (no forecourt work),
  S1-10 weather (splashes + flash; no road reflection change, wipers unverified), S2-14 traffic lamps (halos), S1-1 works props (pipe rack, tanks).
- OPEN: S2-12 gantry legibility at 360p, S2-19 credits wall, S2-20 sky stars/moon, S2-21 roadworks site props, S2-22 PS1 dosage on text,
  S3-29/30/31 canopy stripe, shop repeats (waiting textures), guardrail ends, S1-9 booths/arms, shop textures (TEXTURE-REQUESTS).

## v1.4.1 MWAH round 2 (11 Dec): judge-2 list
- FIXED cockpit (side-by-side vs live in shots-mwah2/cockpit-live-vs-staging), bobblehead with spring physics, loan advance-payment rule,
  finish-the-job-at-dawn rule, toll booths, station pumps + attendant, chase-car rear, police edge wash, tunnel signs, gantry plate, city kerb +
  parked cars + front tints, works block details, splashes/stars/moon.
- TODO: UI items (title bottom void, settings title ghost, map brightness, station menu depth); wet sheen + wiper check; fog markings;
  oncoming read; city building depth; works pipe rack; gauges ~15% smaller than live (judge by eye at 360p).
- ASK Malek: early "paid" = cash handed over at a service area (recommended) vs counting earnings; generic SA gantry plate vs his painted
  Mikura plate (recommended: generic, or one painting per station).

## v1.4.2 judge 3 + Malek 20:30 (12 Dec): fixed in staging, waiting on Tux
- Fixed: bobble spring + mount, radio whole/unblocked, cluster readable at 360p, mirror, wheel, UI item 10, wet sheen, fog paint, wipers
  checked, works rack, narrow-window cockpit. Status: ~/muse-agent/work/midnight-mwah-status.md top.
- TODO/ask: gantry plate question still open; overtime sky; city depth.
