# Midnight Express: notes

It's 1998 and you owe ¥250,000 on an old Kitsune 86. Each night runs from 23:47 to dawn on an endless
night expressway. You carry courier jobs between service areas, thread traffic for near-miss cash,
race rivals, stay ahead of the police, and make the loan payment by dawn.

Open `index.html` from Game Vibes. Everything lives in that one file; the textures are embedded
(`assets/` holds the source images).

## Controls

| Key | Action |
|---|---|
| W / ↑, S / ↓ | Throttle; brake (hold to reverse) |
| A D / ← → | Steer (gentler at speed) |
| Shift (hold) | Drift mode (pad LB): rear steps out, counter-steer holds it, release to grip |
| Space | Handbrake: hard straight stop; with Shift a rear flick (also starts a round) |
| E | Service-area menu; hold for a tow |
| L · F | Headlights · high beams (flash a rival to race) |
| V · R · H | Wipers · radio · horn |
| C · M | Cockpit / chase camera · paper road atlas |
| Z X | Gear down / up (manual gearbox) |
| Esc / P · Q · N | Pause · back to Game Vibes (from pause) · sound |
| 1 2 3 4 0 (title) | Render scale · reduced motion · relaxed mode · gearbox · erase save |

## Systems

- **Road:** a seeded, endless expressway with city, coast and works regions. It has tunnels, service
  areas about every 4 km, toll plazas about every 9 km, and gantry signs.
- **Car:** a 2D rigid body on a bicycle tyre model, with weight transfer, a torque curve and an auto or
  manual gearbox. Damage covers the body, lamps and temperature.
- **Collisions:** an SAT solver for car against traffic and structures (pillars, islands, booths), plus
  a wall solver for the guardrail and median. Positional correction runs first, then the impulse and
  Coulomb friction.
- **Traffic:** IDM car-following, lane changes, and recovery after being shunted. Police pursue when your
  heat rises, and rivals stalk you and race on a headlight flash.
- **Economy:** fuel, repairs, courier jobs, garage parts, tolls, tows, and the dawn payment.
  Progress saves to `localStorage`.
- **Look:** a PS1-style pipeline renders at low resolution, upscales with nearest-neighbour, then
  applies ordered dither and 5-bit colour. The cockpit (gauges, mirror, radio) is drawn crisp on top.
  Rain, wipers, and a dawn sky grade finish it.
- **Debug:** `#test=1` runs the in-game test suite (results land on `window.__tests`). `#seed=N` fixes the
  world. `window.ME` exposes `teleport`, `spawnTraffic`, `startPursuit`, `openStation`, `scene` and the
  rest for QA.

## This QA round (2026-12-09)

Fixed:
1. **Canopy lights:** the pure-white slabs are now real fixtures, each a dark housing with two cool
   fluorescent tubes and a faint spill on the ceiling. Worn stations get dead and green-tinted tubes.
   The toll canopy's single white slab became a grid of the same fixtures. The canopy point lights went
   from 45 to 16 and moved down off the ceiling, which also removes the hot spot.
2. **Road readability:** the road and paint shaders now get a headlight-wash term keyed to the car's
   position, heading, beam and range. It follows curves and elevation, and markings retroreflect at
   2.6× gain. High beams reach about 150 m. The spot apex moved back into the body and intensity
   dropped, so nearby walls and pumps no longer blow out.
3. **Blown whites:** the post pass now has a soft highlight shoulder above 0.72 linear, so values no
   longer hard-clip. The pumps, pillars and toll booths got darker bodies with dark bands. The tunnel
   strip lights were toned down from near-white.
4. **Gauges:** the odometer had covered the speedo's "180"; it now sits below the scale. "km/h" and
   "x1000 r/min" moved to positions the needle doesn't cross while driving.
5. **Text and layout:**
   - The title settings no longer wrap mid-option.
   - The atlas places its labels away from the route and from each other, and now fits small windows.
   - The debrief splits stats from the payment line.
   - The feed and prompt sit above the dashboard visor, and they hide while pause, help or debrief
     is open.
6. **Collision:**
   - A near-perpendicular wall hit spun the car at 8.4 rad/s, which felt like a launch. The yaw rate
     that wall contacts leave behind is now capped at 3.5 rad/s.
   - Pursuing police never actually made contact (their IDM gap was 3 m + 0.7 s). Now, when squarely
     behind you, they close in and nudge at +1.5 m/s, which is below the damage threshold.

## Verified

- **In-game tests:** 36/36 pass (up from 29), repeated over 4+ runs with 0 console errors. The 7 new
  tests are wall head-on (no pass-through, no launch, real damage), no sticking (scrape the median,
  then drive off), and police push (contact made, no overlap, no launch). The existing tests cover
  rear-end, head-on, side scrape, a 20° barrier hit, a station pillar, toll tunnelling at 216 km/h,
  reversing off a wall, and a gentle bump.
- **Collision results:**
  - Max penetration is 0.005 m in every contact case.
  - A wall hit at 25 m/s stops the car at the wall with no speed gain.
  - Police shoves push you from 20 to about 26 m/s with a yaw rate under 0.1 rad/s.
- **Screenshot tour** (headless Chromium, SwiftShader, 1920×1080, each frame viewed): title, cockpit at the
  station, station menu, chase cam, toll (under the canopy), tunnel (cockpit and chase), coast road
  (low and high beam), radio, paper atlas, police chase (chase cam and mirror), pause, help, dawn,
  and debrief. Repeated at 960×540 for the title, cockpit, menu, atlas, pause and debrief.

## Known limits (honest)

- The QA ran in headless SwiftShader. Frame rate and GPU-specific looks were not measured on real
  hardware.
- Screenshots were reached by teleporting. No full real-time night was played start to finish this
  round.
- The pump and booth faces right in front of the headlights are still bright, though no longer
  clipped. That's intentional: lit objects at arm's length.
- The 3.5 rad/s yaw cap on wall contact is a gameplay limit, not physics. Handbrake spins away from
  walls are unaffected.
- Police only nudge from directly behind, within 0.6 m laterally. Side PIT manoeuvres aren't modelled.

## Textures

None needed. The existing embedded set covers everything, so there is no `TEXTURE-REQUESTS.md`.

## Round 2026-12-09 (afternoon): handling, station exit, car look, rain

- **Left pull:** damage pull used to be a fixed left steer (pullSign defaults to 1) worth ~40% of
  highway lock, so a car with >25% body damage circled. It is now a fixed toe-out of at most ~1 mrad
  (`env.pull`), about 0.5° per second. Clean cars track dead straight. A car held straight on a
  bending road still drifts toward the outside of the bend: that's the road, not the car.
- **Station exit:** the lay-by wall closed over 50 m (42° taper across the car's path). The exit taper
  is now 120 m (`ST_RAMP_OUT`, STATION_LEN 310). The station layout keeps its old offset (`mid = s0 + 120`).
- **Car:** Phong paint (specular), baked height and underside shading (`shadeBody`), a soft contact shadow
  under every car (`CAR_SHADOW`), twin exhausts, a diffuser, reverse lenses, an off-axis fill light, and a
  chase cam at 2.45 m.
- **Rain:** world-space drops around the car. Each streak is motion blur along the drop's velocity
  relative to the eye. Drops are lit by the headlight cone and nearby lamps and stay dark elsewhere
  (additive blending), and they splash on the road inside the beam. Windshield beads now have a lens
  crescent and wind trails.
- **Tests:** 38/38. Two new tests: "handling: straight and true" and "station: drives out cleanly".
- **UI (antislop: during):** the prompt is now a green expressway-sign plate with keycaps, below the car in chase cam (body.chase). The title has no frosted card: left falloff, amber keycaps, a separate start line, text-shadow over the canopy. The station menu, job slip and atlas are unchanged (they already had identity).

## Round 2026-12-09 (late afternoon): braking spin, courier jobs, sound, PS1 car

- **Braking spin (the real "unstable" bug):** at 150 km/h, braking with 5% steer used to spin the car 96°.
  The front tyres had no friction circle (full brake force plus full side grip), the rear brakes took 36%,
  and weight transfer made the car oversteer-unstable. The fix has four parts:
  - a front friction circle with 15% ABS headroom;
  - rear brakes capped at 40% of rear grip;
  - tyre load sensitivity, where stiffness grows with sqrt(load);
  - a stiffer rear tyre (B 14 vs 8; the handbrake still drops to 9).
  Full brake with 30% steer now curves at 0.27 rad/s. Cornering radius is unchanged.
- **Courier jobs:** 17 cargo types, each with a client line on the slip. Rush jobs are tagged, and a board
  never repeats a cargo. The time is `contractTime`: dist / 21 m/s × tight × (relaxed 1.5) + 60 s. The old
  formula asked for 29.5 m/s, and 34.7 m/s for koi, while a flawless bot with no traffic averages
  33.4 m/s. New test: a clean run beats the tightest rush job (0.75) by more than 35% (255 s vs 364 s over 8.5 km).
- **Sound:**
  - Engine: an inline-four harmonic periodic wave, a half-order rumble, exhaust noise pulsed at the firing
    rate, soft clipping that rises with load, and a non-resonant low-pass.
  - Tyre squeal is band-passed noise; the horn is a 415/494 Hz pair; near-misses whoosh.
  - Cash and chimes are struck-bar bells, and a compressor sits on the master.
  - None of it has been listened to (headless).
- **Car look:** `CAR_SKIN`, a 256² code-drawn skin multiplied over the paint and atlas-mapped by `skinUVs`
  (side, top, nose and tail regions). `carPS1` gives Lambert shading, vertex snap and affine texturing. The
  Phong specular is gone. A hand-painted skin (TEXTURE-REQUESTS.md) can replace CAR_SKIN one-to-one.
- **Tests:** 39/39.

## Round 2026-12-09 (evening): skin, gauges, cruise, lofi, town, people, station

- **Car skin:** Malek's "Retro Hatchback Texture Atlas.png" is cropped into the 256² UV atlas as
  `assets/textures/car_kitsune.png` and embedded in textures.js. Only the player uses it (`carMats.player`);
  traffic keeps the code-drawn CAR_SKIN. The code pinstripe was removed.
- **Gauges and radio:** drawn on the big canvas, then `pixelate()` shrinks them (3×/3×) with a 4×4 Bayer
  dither and 5-bit colour, filtered nearest. The speedo labels every 40 km/h in bigger numerals.
- **Jobs:**
  - Only 1 or 2 stations away now, with time = dist / 17 m/s.
  - Title key 3 cycles relaxed: off, then on, then cruise. Cruise stops the job clock, shows "no rush"
    and hides times on the board.
- **Station entry:** the entry ramp went from 50 to 110 m (STATION_LEN 370).
- **Sound:**
  - New lofi station, "77.7 MIDNIGHT LOFI", on by default: five HoliznaCC0 tracks (CC0 public domain,
    downloaded with yt-dlp, loudnorm −20 LUFS, Opus 56k) in `assets/music.js` as base64, decoded by WebAudio.
    The sources are in assets/music/.
  - Driving mix cut hard: engine about ⅓, wind about ¼, rain and hiss about ½. Road roar now leads the mix.
- **World:**
  - `townBlock`: 30 m blocks on the city's right side, on an embankment level with the road. Each has a
    frontage road, a sidewalk, gabled two-storey shops with lit windows, awnings, signs and light pools,
    utility poles with wires and sodium lamps, and vending machines. Right-side city towers moved out to u 58+.
  - `stepPeople`: up to 14 walkers on the town sidewalk and 3 at each station. They are box-built with
    swinging limbs, some carry umbrellas, and they despawn past 260 m.
  - Traffic now includes `bus` (lofted, lit windows, destination sign) and `moto` (bike plus rider).
  - Station: octagonal pillars on plinths, faceted pumps (red band, lit price head, holsters, hoses),
    bollards, a 12 m Mikura pole sign, a kiosk awning, a bench and bins.
- **Tests:** 39/39, 0 console errors.
- **Not done yet / next:**
  - The pedestrians haven't been seen up close in the town.
  - No horn or collision check for motorcycles beyond the shared SAT solver.
  - Audio not heard by me (headless).
  - The station entry "jank" was only addressed by the longer ramp; if it persists, ask Malek what exactly
    feels janky (the camera? the stop zone? bumping the island?).

- Pause screen: "Main menu" button (or T) returns to the title. Progress since the last station save is dropped, same as quitting.
- People: station walkers moved off the forecourt onto a raised kerb in front of the shop (blocks cars). Anyone the car bears down on steps aside, then drifts back.
- Station life (night 9 Dec): pavement wraps the shop (kerb obb 'kerb'), zebra at a 5.8-8.6 to the pumps, phone booth moved to a 10.
  Walkers follow PED_EDGES between shop door (hidden inside), bench, vending, phone, pumps and parked-car doors; they wait at the
  zebra until crossingClear(), jog sideways when the player bears down, and stop the car like a bollard if hit ('person' impact, no damage).
  Visitors (traffic with t.visit): 1-2 parked by the shop, up to 2 at the outer pump lane (u -16, slots a -4.2 / 2.6), driver stands at the pump,
  then they leave along u -16 to -20 and hand over to lane 0. Never in the centre lane (u -22), where you spawn and leave.
- Driving mix halved again (9 Dec): engine, exhaust, intake, wind, road roar, wet hiss and squeal roughly x0.5.
- Speed sag under full throttle (9 Dec): auto box now kicks down (throttle>0.7, rpm<4200, lower gear <6400). Overheat cut 0.55 -> 0.8 with a one-time feed warning at 112 C.
- 3D model pipeline (9 Dec): assets/models/src/*.py build GLBs in headless Blender (blender -b --factory-startup --python X.py -- out.glb [preview.png]); assets/models.js embeds them (regenerate with the python snippet in the session or by hand: base64 of each glb). readGLB()/modelBuild() bake material-name colour roles into Builder geometry. Motorcycle + rider is the first model (3.1k tris), box version kept as fallback.
- Textures in (9 Dec): shop_konbini (kiosk front, kiosk now 5.6 m tall, code awning removed), town_shops (4 panels on town shopfronts, UVs flipped so text reads, vertical signs dropped), car_bus (carMats.bus, skinH 3.7, emissive so the windows glow; code windows removed).
- Save (9 Dec): state now also keeps temp, clock and the active job; autosaves every 5 s, on pause, on leaving a station, on pagehide/hidden. Resume is still at the last service area. DEFAULT_SAVE carries temp/clock/contract (missing them made the clock NaN on a fresh save).
- Resume (9 Dec): save keeps pos {s,u,yaw}. Space on the title opens a chooser when the car was left >80 m from its last service area: carry on here (free), carry on and drop the job (free), tow to the last service area before the drop and still ahead (3000 + 900/km, skipped if unaffordable), start at the last service area with the job cancelled (free). Logic: resumeOptions/openResume/chooseResume; reset() applies G.resumeMode after placeAtStation.
- Reviewer pass started (9 Dec): see REVIEW.md for found/fixed/asked/todo.
- Round 10 Dec (night, supervised by Mr. Tux for Malek): all 10 requested textures wired. shop_konbini_side/_back on the kiosk
  (MAT.konbiniSide/Back), vending (station + town, one machine per third), town_shops_2 (k8 picks one of 8 fronts; sheet 2 panels
  are square so buildings get taller), town_side on shop side walls (up to depth height, tint above). Traffic skins: SKIN_RECTS
  holds each atlas's measured side/top/front/rear rects; skinUVs(g,t,R) maps ground-to-roof; loftBody extras.skin drops code
  glass, bumpers, grille and truck ribs; skinPaint keeps taxi/police white and tints sedan/van/truck; emissiveMap 0.2 self-light.
  Near-side town: townBlock(B,s,rng,side) with U(u)=17-u and al()*side (180-degree turn); near towers start at u -34; walkers
  on both sidewalks (nearSide), removed at tunnels / service areas. Tunnels: drops + film dry under cover; fans, emergency bays
  (MAT.tsign code sign sheet), delineators, grime, entrance lighting. Wet road: 9 shaded strips per carriageway, puddles in
  wheel tracks, lamp reflection streaks, tail streaks (tail builder), left lamp pools kept on the asphalt, town puddles.
  Coast: fog forced 0.18 (was 0.35), haze +0.06; surf, rocks, pines, turbines, harbour villages + breakwater lights, nearer
  boats with reflections, far-shore lights, sea colour lifted. People: mid-tone coats, PED_MAT adds vColor*0.42 emissive.
  ME.playerMesh getter added for screenshots. Tests 39/39, 0 errors.
- Round 3 (10 Dec, Tux R3): hamletAt(s) (coast, ~half the 500 m blocks, offset 140-340) cuts a road-level terrace u 19.5-42 with a
  retaining wall into the cliff and dresses it (coast branch of buildScenery). Arrow poles on the sea rail. Far carriageway strips x0.62,
  right lamp pools centre u 0.9 r 5.4. Sparks PointsMaterial sizeAttenuation false, 1.6 px. ME.teleport clamps u to the carriageway.
  Tests 39/39, 0 errors.
- Round 4 (10 Dec, Tux R4): coast terrain non-hamlet = toe wall u 19.5 (3 m) + lattice slope or rock bands (kind per 240 m),
  quadAt(..., yA2, yB2) for seamless slopes, far-side lamps every 64 m (u 19.2, head 15.8). Hamlet houses u 23+, 1-3 floors,
  lanterns, quay lamps at u 20.4. SOS posts on the sea rail (22% per scenery step, tsign SOS half). Gantry sign 6.8x3.4 at 4.5 m.
  Lamp pools 4.8/4.2 x 7.5, 0x3a2009. Dawn: dawnE smoothstep, zenith 0x15264a, horizon 0x4a4a78, glow 0x6a3a4a.
  yen() prints -¥. ME.openStation() = nearest; ME.renderer exposed; ME.teleport clamps to wallOffsets(s).
  Play-test autopilot: /tmp/tour/ad.js (heading-assist + real W/S keys, lane picking; window.__adGen++ stops it).
- Round 5 (10 Dec, Tux R5): tunnel fixtures = detail housing + lamp lens box 2.4 m every 8 m at u -6.6/5.0 (PS(i*DS+2)),
  pools 7.5x6. worksSite(B, PS, s0, obbs, lamps, rng) once per 420 m block (B._wk guard). MAT.tsign canvas is 256x64 in quarters:
  exit, SOS, 工事中 board, arrow board. B.distant / MAT.distant (fog false) for far shore + isaribi boats. Guardrail delineators
  i%3, guide posts i%9. Shoulder strip base 0.48/0.5. Rival race want by bend over 70 m, lead rubber band, spawn car.s-70.
  stepPolice: hidden = |d|>420 or (in a station, u < WALL_L-4, |d|>60); bust needs |du|<9. tuneRadio feeds the station.
  Play-test tools: /tmp/tour/gp.js (fake gamepad running the test-suite steering law: window.__cap, __bendCap, __forceLane).

## Round 1 (10 Dec 2026, Mr. Tux R1 brief, staging copy only) -- v1.1.0
- Shops: town shopfronts were painted quads 6 cm in front of a box face (sides 1 cm), vending fronts 1 cm: with
  near 0.1 / far 1400 and PS1 vertex snapping (each quad snaps its own corners) they tore through each other at range.
  Builder.box takes `skip: '+z -z +x -x +y -y'`; town shops now keep only the box's back, the painted front/sides ARE the
  walls (front at u 40.8, plain wall above hq), vending skips its front face. Station konbini had no overlay (clean).
- Slide: SPEC.rearB rear cornering stiffness 14 -> 15 (+7%). Lane change at 108 km/h: mean sideslip about 9-11% less dry;
  holding full lock about 15-17% less. Handbrake (9) untouched.
- Fuel: burnFuel(ds, throttle, dt) in every mode; relaxed/cruise at 0.5x (was: no drain at all in relaxed, the reported bug).
  Chase-cam FUEL bar under cash (#fuel-hud, hidden in cockpit), one low-fuel feed at 15% with the next SA distance.
  Out of fuel in relaxed: tow is free and says so.
- Settings panel (O on title and pause, PANEL/SET_ROWS/adjustSetting): master, radio, engine (A.engVol), ambience (A.ambVol
  scales wind/road/rain/hiss/amb/waves), steering sens, camera shake (impact shake + head motion), CRT (post dither,
  5-bit, vignette all x uniform), render scale, reduced motion, gearbox, pace (normal/relaxed/cruise), fullscreen,
  tips reset, export, import, controller (info row). All persist in the 'settings' key; export carries them.
- Credits and changes (I): VERSION, CHANGES, CREDITS. Title shows v1.1.0 · 10 Dec 2026.
- Saves: SAVE_V 3 (adds teach{}); normalizeSave(raw) migrates v1/v2 (seenTutorial => all tips done). readSlot() reports junk;
  damaged main slot is kept in 'state-corrupt', 'state-backup' (written at most once a minute) restores, else fresh;
  G.notice shows on the title and once as a feed. exportCode()/exportSave() (clipboard + .json download), importSave()
  (refuses non-JSON, other games, newer versions; old save becomes the backup). Erase clears the backup too.
- Onboarding: TEACH steps goal, engine, toll, fuel (<25%), job, deliver; one card bottom-left, done for good, B hides all,
  Settings > First-night tips brings them back. #goal objective line top centre: loan due, now, short/covered, next step.
- Softlocks: out of fuel on a station ramp/lay-by could not tow (tow only off-station). canTow = stuck, not in the canopy
  zone, and (off-station or empty or totalled); tow() takes you to the station you are in if its pumps are ahead.
  Totalled with no cash: "Repair on credit" (1.5x into the loan).
- Frame: autoPause on blur/visibility hidden; contextmenu blocked page-wide; PageUp/Down/Home/End no longer scroll;
  typing in the import textarea is not driving; webglcontextlost pauses with a note. No-WebGL screen already existed (verified).
- Controller: padBridge maps Start=Esc (pause), D-pad=arrows, X=E (station + hold to tow), and A=Enter / B=Backspace only
  in menus. Driving still reads the pad in input(). Verified with a stub pad in the suite only; no real controller here.
- Debug: ME.view = { pos, at } free camera; ME.roadFrame, ME.townLevel exposed.
- Tests 60/60 (was 39): fuel x5, tow x2, repair credit, job expiry, slide vs rearB 14, saves x7, settings x3, controller.
  Station drive-out bot now gets 20 s (was 14): with rearB 15 its crude steering law overshoots once before it exits.

### Round 1 review fixes (Mr. Tux brutal pass, 10 Dec)
- Shop "blank sign" slabs were the upstairs-window lamp box (flat lit rectangle, grey-blue/green tints). Now a real
  window in townBlock: dark frame, mullion gap, two warm amber panes, brown blind on the top third. RNG stream unchanged.
  Proof: shots-round1/shops-windows-fixed.png.
- Steering sensitivity: shipped default was already 1.0x; the UI caps at 1.4x, so 1.8x came from an unclamped stored or
  imported value. New sanitizeSettings() (after SET_ROWS) resets any out-of-range slider/list value to its default on
  load and on import. New test: sens 1.8 -> 1.0.
- Title at 640x360/480x360 overflowed (start line off screen, hint groups split). Drive hints now nowrap .opt groups;
  @media (max-height:480px),(max-width:560px) hides the lede and shrinks logo/text. 720p unchanged.
  Proof: shots-round1/title-small-widths.png.
- Tests 61/61, 0 console errors.

### Settings redesign (Malek's ask via Mr. Tux, 10 Dec)
- SET_ROWS rows carry `sec`; renderPanel inserts an `<h2 class="set-sec">` wherever it changes. Order: Audio (Master,
  Radio, Engine, Ambience Volume) / Controls (Steering Sensitivity, Gearbox, Controller) / Display (Render Scale, CRT
  Effect, Fullscreen) / Accessibility (Camera Shake, Reduced Motion) / Gameplay (Pace, First-Night Tips) / Data
  (Export Save, Import Save, Reset to Default). No lone one-item sections, so no Camera section.
- Title Case for the panel title, headers, labels, values, footer, and the title-screen quick-settings line.
- Reset to Default (resetSettings): first press shows "Press Again to Confirm" for 3 s; the second press restores
  SETTINGS_DEFAULT, persists it, refreshes the panel and title line. Only settings change: save, cash, best and tips stay.
- Scroll keeps a section header in view when its first row is selected.
- New tests: section order; reset (two-step, defaults restored and persisted, save string unchanged). Expected 63.

## Round 2 (10 Dec 2026, v1.2.0, staging): what shipped
Written up after the fact (v1.3 session) from the code, CHANGES and test output; the Round 2 session left no notes.
- Settings in six sections with Reset to Default (see "Settings redesign" above).
- Painted tunnel signs: Malek's tunnel_signs.png (256x128, exit + SOS) is embedded as `tunnel_signs` in assets/textures.js
  and drawn over the left half of the MAT.tsign canvas (index.html ~793); the roadworks board and arrow board quarters stay code-drawn.
- Distant towers: one row never overlaps (`fit()` in the city tower loop, ~1113), which removed the far streaks.
- Controller: A on the courier board opens it without taking the first job (test "controller: A opens the courier board").
- Audio mix: engine about 3 dB under the road, road and rain about 3 dB up (updateAudio, "R2 mix" comments).

### Economy balance (Round 2)
- PRICES: courier ¥1,300 per km (x rate per cargo), fuel ¥120/L, repair ¥150 per % damage, tow ¥4,000, toll ¥700,
  dawn payment ¥15,000, missed payment +¥20,000 on the loan. Police fine (2,800 + 2,000 x heat), rounded to ¥100 (scaled x0.68 with pay).
- Test model (v1.3 fix round): median over 24 FIXED roads, each job board priced on its own road (econSurplus rebuilds the
  road per seed), three best one-hop jobs, fuel at cruise for the real distance, two tolls, the dawn payment, from ¥8,000.
  Median surplus ¥16,182 (¥9,572 to ¥21,453); bounds ¥5,000 to ¥25,000; one ¥15,000 wreck leaves ¥1,182.
  Over 400 roads: median ¥16,412, p5 ¥11,904, p95 ¥21,371, so on the longest ~10% one wreck leaves over ¥5,000.
- History: before the fix round every board used whatever road the page had loaded (only the cargo used the board seed),
  so the median moved with the random road (¥14,908 / ¥15,208 / ¥20,408) and the wreck check failed once at ¥5,408.
- Courier test (fix round): the bot clipped a toll island on some roads and inherited damage and random weather. Now
  courierBotRun(wet) starts healthy in fixed weather, lines up on the middle toll lane; 12 fixed roads x dry/damp/soaked.
  Sweep 300 roads x 3 weathers: 0/900 fail, limit/clean min x1.65, median x1.84.

### Performance (Round 2)
- The README table (RTX 4050 Vulkan and Intel iGPU, 1080p, 360p internal) is the Round 2 session's measurement on Malek's laptop.
  Not re-measured in v1.3: this session is headless on a software renderer.

## v1.3.0 (10 Dec 2026, Mr. Tux R2 brief, staging): drift only while Shift is held
Malek's ask: drifting only when Shift is held. Supervisor's call: the handbrake must not be a back door to drifting.
- Input: ACTIONS.drift = ShiftLeft/ShiftRight (preventDefault, like every bound key), pad LB (button 4) ORed in input().
  LB was free (A handbrake, B back, X service, Y camera, LT/RT pedals) and sits under the left hand while RT is held.
- car.drift (0..1) eases in over 0.3 s, out over DRIFT.out = 0.9 s, and only rises above 5 m/s going forward: no drift mode in
  reverse, at a crawl or on a forecourt.
- Drift mode: rear lateral capacity x DRIFT.cap 0.8; past DRIFT.lim (0.55 rad, 31 degrees) of sideslip the yaw is pulled back
  toward the travel direction (gain DRIFT.K 60), so a held drift is a slide, never a spin.
- Grip mode (no Shift): past DRIFT.grip (0.12 rad, about 7 degrees) of sideslip the yaw rate is pulled toward what the
  steering asks for, capped at mu*g/v (stability control, gain DRIFT.Kv 15). Below 7 degrees nothing changes, so ordinary
  driving is the Round 1 car. Why: with keyboard steering (digital full lock) v1.2 slid 25 to 42 degrees and could swap ends at
  90 km/h without Shift, which is exactly the drifting Malek did not want. Tried and rejected: yaw injection toward travel in
  grip mode (made lane changes pendulum, mean sideslip 6.0 -> 7.6 deg) and turning the velocity toward the nose (left a
  steady 11 to 25 degree crab with the wheel straight).
- Handbrake: Space alone is now a hard straight stop through the ABS (brake = 1); the rear-lock slide (rear capacity x0.42,
  stiffness 9) only happens in proportion to car.drift, so Shift + Space flicks the rear out. Stopping from 90 km/h:
  42.9 m with Space, 42.9 m with S.
- Measured (free body, 90 km/h in 3rd, same input script both states; numbers from the suite):

| Script | No Shift | Shift held |
|---|---|---|
| Bend, steer 0.3, full throttle, 2 s: sideslip peak / mean | 5.2 / 3.7 deg | 39.8 / 17.3 deg |
| Same: peak yaw rate | 0.43 rad/s | 1.26 rad/s |
| Held full lock + throttle 3 s: sideslip peak | 20 deg, ends 21.5 m/s (v1.2: 80 deg, spun to 3 m/s) | 41 deg, recovers |
| Handbrake with steer 0.3 | 6.1 deg, hard stop | 42.2 deg (Shift + Space) |
| Lane change 108 km/h, mean sideslip (road, walls, random road) | 2.7 to 5.4 deg (v1.2 car on the same road: 5.2 to 5.6) | n/a |

- Recovery (all no NaN, end yaw rate under 0.05 rad/s): release Shift after 1 s of drift with no counter-steer: peak 39 deg,
  ends 17.5 m/s; wet (mu 0.7) 39 deg; damaged (60% power, pull) 39 deg; reverse with Shift held: drift stays 0; low-speed donut
  with Shift held stops turning once Shift is let go.
- Gameplay shots (judge fix round 1; the first pair used the chase cam, which turns with the car and hid the slip):
  camera locked to the road heading 26 m up, same start (s 1500, left lane, 90 km/h) and scripted input (ME.bot: steer 0.35
  right, full throttle) for 1.2 s of game time, then ME.freeze; white arrow = heading, orange = velocity.
  shots-round2/drift-noshift.png (sideslip 6.1 deg), drift-shift.png (28.7 deg), drift-pair.png. Repeatable to 0.8 deg.
- Surfaces: title hint line, Controls help (Shift row, Space row, Z X renamed "Gear down / up" so it doesn't read as the Shift
  key), Settings > Controls > Drift info row ("Hold Shift · Pad LB"), the engine tip, README, CHANGES 1.3.0.
- Help overlay at small heights (<= 480 px or <= 560 px wide): compact font, nowrap keys, scrolls; it overflowed at 640x360.
- Tests 73 (was 66): six drift checks plus "grip limit adds no real slide to a hard lane change (within 10%)"; on most
  roads it lowers the mean, on one it was 5.2 -> 5.4 deg. The old "rearB 15 vs 14"
  lane-change check now runs with the grip limit opened up, since the limit would mask the rear-stiffness trim.
- Controller: stub pad only (no pad connected here). A real controller is UNVERIFIED.
- Not covered: Windows Sticky Keys (five Shift taps) is an OS feature the page cannot block. In Chromium the Shift keydown
  default is prevented (suite test); Firefox was not tried.

## Audio pass (v1.3.0): MEASURED, NOT HEARD
Nobody has listened to this pass: the session is headless. These are analyser readings in headless Chromium (48 kHz),
with AnalyserNodes tapped onto each bus while driving at 90 km/h in rain on the lofi station. Malek's ear is the final check.

| Bus (RMS dBFS / peak) | Default settings | Change |
|---|---|---|
| Engine (cruise) | -42.2 / 0.015 | Engine 50%: -48.3 (-6.1 dB); 0%: silent |
| Road | -39.4 / 0.037 | Ambience 50%: -44.6; 0%: silent |
| Rain (highpass) | -37.3 / 0.039 | Ambience 50%: -45.9; 0%: -82 after 3 s (slow 0.5 s glide, still fading) |
| Wind, wet hiss, ambient bed | -58.7, -46.4, -43.1 | Ambience 0%: wind and hiss silent, bed -66 after 3 s (1 s glide) |
| Lofi radio | -26.9 / 0.159 | Radio 50% (0.4): -33.0 (-6.1 dB); 0%: -69 (gone) |
| Master out (after compressor) | -22.0 / 0.297 | Master 0.45: -27.1 (-5.1 dB); 0: silent |
| All sliders 100%, FM station, rain | out -22.6 / 0.54 | no clipping |
| Every one-shot at once (crash, thud, horn, cash, near miss, chime, click, shift) | out peak 0.82 | no clipping |

- FIXED: the one-shot sounds that use the frame's sound()/noise() (crash crunch, thud, clicks, ticks, gear shift) were wired
  straight to the speakers: they skipped the Master Volume slider and the compressor, so Master 0% still played every crash at
  full level. They now go through AU.master (`_sfxBus`, set in audioInit). Measured after: crash at Master 0 is silent
  (-116 dBFS); all one-shots together peak 0.82. The before state is from reading the code (connect(_audio.destination)),
  and a crash did not show on the master bus at all.
- Mix observation, not changed: at default volumes the lofi radio sits about 12 dB over the road and 15 dB over the engine.
  LESSONS says road and rain are the soundscape with the radio on; whether the radio is too forward is for Malek's ear.


## v1.3.1 (10 Dec 2026, Malek playtest bug 21:32, staging): traffic swallowed by black, then clipping him
Malek, at Tsurumi SA in rain: "sometimes they get entirely swallowed up in these black things with no collision, and
sometimes they appear randomly in the street and i clip into them as i drive."
Root causes (measured with a headless sweep that checked every car every step against walls, static OBBs and spawn distance):
1. **Leaving visitors drove through the guardrail.** stepVisitor 'out' aimed at `leftWallAt(t.s) + 2.2` with a 1.6 m/s lateral
   limit, but the lay-by narrows 30 m over 120 m on the way out. The car lagged up to 8.2 m outside the rail, over the
   unlit verge (the "black things"), through lamp posts (`pole` OBBs, 0.6 m deep) that only the player collides with.
2. **Then it teleported into lane 0.** At `s1 + 2` the handover made it ordinary traffic; stepTraffic's clamp
   `u >= WALL_L + hw` snapped it 7.8 m sideways in one step, into the lane next to (or onto) the player.
3. **Arrivals were conjured in view.** Arriving visitors spawned on the entry ramp (u -6.4, lane-0 edge) when the player
   was only 80 m away: measured 115-221 m ahead in plain sight.
4. **Ordinary spawns were inside the visible fog.** Ahead 300-460 m (fog ~80% at 300 m clear), behind 170-290 m (mirror);
   the toll police car spawned from 100 m out; the rival and the heat pursuer spawned without a lane check.
Fix (index.html): `outOfSight(s)` (>= 420 m ahead or >= 300 m behind) gates every spawn (traffic, toll cop); despawn and
draw distance 560 ahead / 440 behind. Leaving visitors aim at the wall 8 m + 1 s ahead, lateral limit max(1.6, 0.3 v), and are
hard-clamped inside `leftWallAt(t.s) + hw + 0.15` (min clearance measured 1.46 m, peak yaw 17 deg, merge at u -6.2, no snap).
Arrivals are now existing lane-0 civilians (sedan/taxi/van, 15-70 m before the ramp) converted into visitors; the station
keeps asking every frame until one passes. Rival and pursuer wait for laneClear.
Checked and fine: every traffic kind's drawn body matches its collision box within 12 cm (mirrors, rival bumper); every
car in `traffic` is in the scene and in the player-vs-traffic loop; no tunnelling at 60 m/s (1/120 s steps).
Tests: +6 (79): in-sight spawns / arrivals from the road, rail+structure overlap sweep (6 seeds, 18-58 m/s, rain/dry,
service areas + tolls, plus 3 min parked at the pumps), lateral teleport, car-car overlap, footprint match, 216 km/h ram.
Side effect: the despawn window is 1000 m instead of 880 m with the same car count, so traffic is about 12% sparser.

## v1.3.2 (11 Dec 2026, Tux judge root cause, staging): black plane swallowing cars, road and a whole service area
- Cause (reproduced in node from the shipped extendRoad, seeds 1-16 to 30 km): road Y drifted unbounded, -36..+65 m; the
  pull to yWant (0.0000025/m) was negligible against the random grade. Below 0 the city/works ground quad (y 0) and the sea
  (y -0.4) cut through the deck: seed 1 Shinonome forecourt -7.9 m, seed 8 Tsurumi -1.1, seed 4 Akebono -32.3. Visual only.
- Fix (extendRoad + ROAD_Y/GRADE_MAX/GRADE_SLEW above it): grade target = random grade + 0.004 x (yWant - y), clamped to
  +-5%, then to a braking envelope +-sqrt(1.6 x slew x distance to the bound), then slewed at 0.00012/m as before. The road
  levels out before 4 m or 30 m on its own: no Y clamp, no kink. Stations keep target 0 (flat) as before.
- Band: floor 4 m because ground/street grid sit at y 0, sea -0.4, pillars run ground to Y-1.3 (drawn when Y>3), coast
  rocks Y-1.5 to the water. Ceiling 30 m: city designed at ~22 m, town street on a retaining wall up to road level.
- Result, 40 seeds x 100 km: Y 3.999..27.7. Per region p10/p50/p90: city 18/21.5/25, coast 10.6/15.9/21, works 4/6.6/10.7.
  Max grade 5.00%, grade change per 4 m sample <= 0.00048 (the slew). Seed 1 Shinonome now 19.9 m, Tsurumi 16.0, Akebono 4.0.
- Saves store (s, u), so old saves load onto the new heights unchanged. Road layout in plan (X/Z, stations, tunnels) unchanged.
- Tests (+3, 82 total): height in band 24 seeds x 100 km; every station sample in band; grade bounded and smooth.
- Proof: shots-round2/blackplane-*.png (old|new pairs at Shinonome cockpit and chase in rain and at seed 1's former
  min-Y spot; Tsurumi; Akebono and works at the 4 m floor; coast; city at 27.7 m). Note: `#seed=N` pins the RNG but the
  road is always seed 1; use ME.setRoad(n) to visit another road.

## v1.4.0 MWAH visual round (11 Dec 2026, staging, from Mr. Tux's visual audit REPORT.md)
- Lighting floor: REGIONS gained `amb` (hemisphere tint/intensity) and `lift` (post-pass sRGB black floor); fog colours
  lifted so far shapes separate from the sky. Post: `c = lift + c * (1 - lift)` after toSRGB; vignette 0.55 -> 0.22;
  storm flash 0.04 -> 0.10. Tunnel scales lift 0.6, fog raises it. Dawn lerps hemi, lift and fog toward first light.
- Contact shadows: MAT.shadow (radial canvas texture) + Builder.blob(); lamp poles and pump islands (cars already had CAR_SHADOW).
- Markings: colour 0xb8b8b8, emissive 0x0a0a0b, headWash gain 2.6 -> 1.6. Painted fronts (MeshBasic) dim with fog/rain via MAT[k].color.
- Cockpit: ambient 0x5c5e70 x3 (lit Lambert; vinyl grain was multiplying to black), pillar 0.016, mirror 0.255x0.07
  on a 288x80 RT lifted x1.6, wheel rim 0x5a5048 + worn grip arc, radio pod a group parallel to the screen at x -0.5.
- HUD/panels: `--ui` = clamp(min(h/720, w/1280), 0.75, 2) set in resized(); `zoom: var(--ui)` on #hud2, #station,
  #map .sheet, .screen > div. #teach moved to bottom 40% (above the dash).
- Player tail: two ribbed red clusters + amber + clear reverse (popup lamps). Tyres 0x1e1e20.
- Coast lattice slope: per-cell scrub greens (linear colour), weathered ribs, ~1/3 hidden. Sea 0x12263c, moon path wider/brighter.
- Works: pipe rack along the left verge at road height, sodium floods, tanks past the far carriageway (own hash, rng stream untouched).
- Rain splashes: 200 additive points re-scattered ahead each frame. Traffic/oncoming lamp halos larger, oncoming lane pools.
- UI: opaque #panel/#help (rgb 10,9,7), amber help card, sticky scroll fade + amber scrollbar, map brightness 0.8 and
  HUD hidden while open, Esc closes station menu / map (no PAUSED stack), prompt 15 px at bottom 34%, readable disabled rows.
  Title camera: ME.titleCam default [-30, -8, 1.6, -9, -35, 1.4] (station lit on the right, clear of the text).
- Debug: ME.COCK, ME.postMat(), ME.titleCam. Tests +5 (87): luminance floor per district through the real post pass,
  settings panel opaque + fits + scrolls, help opaque.
- Shop textures: TEXTURE-REQUESTS.md "MWAH round" lists 7 slots at exact sizes (town_shops_3 is a new optional slot, not yet wired).

## v1.4.1 MWAH round 2 (11 Dec 2026, staging, Tux judge-2 list + Malek's afternoon gates)
- Rules: `dawnDue()` / `payLoan()` near spend(); `G.paidNight` (save field `paid`, SAVE_V stays 3, old saves read 0). Station menu "Pay tonight's
  loan now (counts at dawn)". nightEnd settles `left = min(debt+paid, 15k) - paid` from the wallet. `dawnCheck()` (called from update) keeps the
  night open while a job is on board (`G.overtime`, cap OVERTIME_MAX = 180 game min); load clamps clock to DAWN + OVERTIME_MAX - 1.
- Cockpit: wheel.glb (spokes swept 0.45 rad, no stitch teeth) at (0, -0.3, -0.46) x1.26, tilt -0.34; cluster 0.52 x 0.147; fuel/temp dials at
  the cluster's lower corners (212 px) so the rim does not cut them; cowl 0.31. Bobble: stepBobble spring (K 190, D 3.2, 120 Hz substeps).
- World: toll booths/arms/ETC (MAT.etcSign, B.etc), thin island paint; pumps 1.8 m with nozzles, worn/clean livery; attendant person
  (where 'attendant', static, island y +0.24); town kerb face, parked cars and front tint hashed from s (rng stream untouched); tunnel name
  plate (MAT.tunName, B.tname) and hanging exit signs every 200 m; canvas SA gantry plate replaces TEX.sign_c1_mikura (file kept); works
  blocks get a sign strip, loading door + lamp, roof tank, plant room; #copwash edge wash for a pursuer within 90 m behind; smaller tail streaks;
  rear-glass trim + reflection + plate lamp on the player car; splashes 120 at 0.24; star layer of 60 bright; moon disc.
- Tests +20 (loan 8, dawn 5, bobble 7) -> 107. Shots: shots-mwah2/. Status + self-review: ~/muse-agent/work/midnight-mwah-status.md.

## v1.4.2 MWAH judge 3 + Malek 20:30 must-fix (12 Dec 2026, staging only)
- Bobble mount: model's 11 mm METAL neck spring dropped (hidden under the chin). JS TubeGeometry helix (5.5 turns, wire 1.7 mm, coil r 6.2 mm,
  height 21 mm) at the collar; head pivot rides on its top. stepBobble splits the angle: coil rotates half, head the other half (total = px/pz).
  Rubber pedestal (cyl 26 mm) + suction cup under the base, cup world y ~ -0.326 (dash top). BOB.spring added.
- Radio: pod at (-0.6, -0.262, -0.86) lookAt the driver, above the vinyl and left of the rim; bezel, console stem, face 3.5 mm proud. COCK.radio.
- Cluster: lowResTex div 3 -> 2, plane 0.52 -> 0.54 m, dial R 132 -> 136, cream numerals R*0.27, thicker ticks/needle, warmer backlight,
  lights-off dim 0.7 -> 0.85. Big digital km/h (50 px) in the speedo's unswept bottom; odometer + trip moved to the tach's bottom.
- Cockpit fov: narrower than 16:9 keeps the 16:9 horizontal fov (vert-), so radio and bobble stay on screen at 4:3/tiled windows.
- Judge 3 partial (earlier tonight, now tested): title bottom-left, menus hide title text, map dimmer, station sign-board header, fog-carrying
  lane paint (MAT.mark fog 0.6x), MAT.wet puddles + lamp streaks scaled by w.wet, bobble full-lock 0.42, darker spokes, rim 17.5 mm, mirror
  exposure 4.0 + slim bezel + lighter stalk.
- Works pipe rack: overhead bent, posts 5.6 m above road, two crossbeams, three pipes in 30 m runs with gaps, a riser + valve box.
- Test fix: visual district test plans the road until city/coast/works each have a 1.2 km run (random road could miss works in 60 km).
- Tests 111/111 (+4: bobble mount x2, radio unblocked/on screen, speedo readout + 30% width). Proof: shots-mwah3/.
