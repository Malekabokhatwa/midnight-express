<p align="center">
  <img src="docs/screenshots/banner.png" alt="Midnight Express title screen: amber lettering over a rain-soaked service area at night" width="100%">
</p>

<h1 align="center">Midnight Express</h1>

<p align="center"><i>No destination. No witnesses. Just the road.</i></p>

<p align="center">
  <img alt="version" src="https://img.shields.io/badge/version-1.3.2-ffb347?style=flat-square&labelColor=16120c">
  <img alt="tests" src="https://img.shields.io/badge/tests-79%2F79-6fbf73?style=flat-square&labelColor=16120c">
  <img alt="three.js" src="https://img.shields.io/badge/three.js-0.180-e8e2d0?style=flat-square&labelColor=16120c">
  <img alt="single file" src="https://img.shields.io/badge/build-none%2C%20one%20HTML%20file-e8e2d0?style=flat-square&labelColor=16120c">
  <img alt="music" src="https://img.shields.io/badge/radio-CC0-e8e2d0?style=flat-square&labelColor=16120c">
</p>

A 1998 PS1-style night drive. You owe ¥250,000 on an old Kitsune 86. Run courier jobs between expressway
service areas, thread traffic for near-miss cash, race the strangers who flash their lights at you, stay ahead
of the police, and have ¥15,000 in your pocket when the sun comes up at 05:00.

<p align="center">
  <img src="docs/screenshots/city.png" alt="Chase camera on the city expressway, shopfronts lit along both sides" width="49%">
  <img src="docs/screenshots/rival.png" alt="A rival pulls alongside and the 3 km race bar appears" width="49%">
</p>

## Features

- **One night, one loan.** 23:47 to 05:00 in about 11 minutes of real time. A clean night of courier work clears
  the dawn payment with roughly ¥15,000 to spare; a wreck at the wrong moment eats all of it. Numbers in
  [NOTES.md](NOTES.md#economy-balance-round-2).
- **Courier board** at every service area: envelopes, koi, wedding cakes, blood plasma on a rush timer. Fragile
  cargo pays less when it arrives broken.
- **A road that keeps going.** City strip, coast road with sea rails and fishing boats, tunnels with emergency
  bays, an industrial belt with night roadworks. Toll gates every 9 km.
- **Living traffic.** Sedans, taxis, buses, trucks and vans that change lanes, slow for tolls and pull in for fuel.
  People walk the towns and cross at the zebras.
- **Rivals and police.** Flash your high beams back to race 3 km. Run a toll at 120 and expect company.
- **The car remembers.** Fuel, body damage, engine temperature, cash, clock and exact position persist. Come back
  and choose where to pick up.
- **PS1 pipeline.** Low internal resolution, affine texture warp, vertex snapping, ordered dither, CRT vignette.
  Painted textures for shopfronts, towers, cars and signs.
- **Radio.** Several stations on the dial, a lo-fi one playing CC0 tracks, and something on 79.9 out by the coast.
- **Drift when you ask for it.** Hold Shift (LB on a pad) and the rear steps out; counter-steer holds the slide, let
  go and the grip comes back. Without Shift the car grips, even at full lock.
- **Three paces.** Normal (loan and tolls), Relaxed (no loan, no tolls, half fuel burn) and Cruise (relaxed, and no job timers).

<p align="center">
  <img src="docs/screenshots/coast.png" alt="Coast road in rain, sea rail on the left, service area lights ahead" width="32%">
  <img src="docs/screenshots/tunnel-signs.png" alt="Painted emergency exit and SOS phone signs in a tunnel bay" width="32%">
  <img src="docs/screenshots/industrial.png" alt="Kurogane Industrial Belt, warehouses under rain" width="32%">
</p>

## How to play

1. Press **Space** on the title. Hold **W** to turn the key and pull out of the pumps.
2. At a service area, stop under the canopy and press **E**: fuel, repairs, the courier board, garage parts.
3. Take a job, drive it to the named service area before the timer runs out, stop under the canopy again to get paid.
4. Keep an eye on the line at the top. It counts what you still need for the dawn payment.

| Keys | Action |
|---|---|
| W / S (or arrows) | Throttle, brake, hold to reverse |
| A / D | Steer (gentler at speed) |
| Shift (hold) | Drift: the rear steps out, counter-steer to hold it, let go to grip again |
| Space | Handbrake: a hard straight stop. With Shift held, it flicks the rear out |
| E | Service area menu, hold for a tow |
| L / F | Headlights / high beams (flash back to race) |
| V / R / H | Wipers / radio / horn |
| C / M | Cockpit or chase camera / road atlas |
| Z / X | Gear down / up (manual gearbox) |
| O / I | Settings / credits and changes |
| Esc or P | Pause |

**Controller** (standard mapping): left stick steers, RT throttle, LT brake, LB drift (like Shift), A handbrake
and select, B back, X service area, Y camera, Start pause, D-pad menus. Only checked with a stub pad so far; no real
controller has been tried yet.

<p align="center">
  <img src="docs/screenshots/courier-board.png" alt="The courier board at Mikura service area" width="49%">
  <img src="docs/screenshots/settings.png" alt="Settings grouped into Audio, Controls, Display and more" width="49%">
</p>

## Run it

**Play online:** https://midnight-express-rho.vercel.app (private: a password gate, ask Malek for the password).

Or locally: it is one HTML file. No build, no server.

```sh
# from the folder that holds three.min.js and midnight-express/
xdg-open midnight-express/index.html
```

It is made for Omarchy's Game Vibes Studio, which expects `three.min.js` (r180) one folder up. Any recent
Chromium or Firefox works. Saves live in the browser's local storage; Settings > Data exports and imports them.

**Self-test:** open `index.html#test=1` and read the console: `TESTS 82/82 passed`.

## Performance

Measured on the owner's laptop at 1920x1080, default render scale (360p internal), uncapped:

| Area | RTX 4050 (Vulkan) | Intel iGPU, vsync on |
|---|---|---|
| City | 218 fps, p95 14.0 ms | 95 fps, p95 20.9 ms |
| Service area | 219 fps, p95 13.8 ms | 98 fps, p95 20.9 ms |
| Tunnel | 526 fps, p95 9.1 ms | 114 fps, p95 14.0 ms |
| Coast | 344 fps, p95 11.7 ms | 105 fps, p95 20.8 ms |
| Industrial | 309 fps, p95 12.7 ms | 104 fps, p95 20.8 ms |

## Tech

- `index.html`: the whole game. three.js 0.180 (global build), WebGL, Web Audio.
- `assets/textures.js`, `assets/models.js`, `assets/music.js`: textures, Blender-built GLB models and music,
  embedded as data URIs so the game runs from `file://`.
- `assets/models/build.sh`: rebuilds the models in headless Blender from `assets/models/src/*.py`.

## Docs

| File | What |
|---|---|
| [NOTES.md](NOTES.md) | Round-by-round design log, economy table, audio and performance measurements |
| [REVIEW.md](REVIEW.md) | Reviewer playtest log: fixed, asked, still to do |
| [LESSONS.md](LESSONS.md) | How this game gets made, and the standing rules |
| [TEXTURE-REQUESTS.md](TEXTURE-REQUESTS.md) | Every painted texture slot and its spec |
| [HANDOFF.md](HANDOFF.md) | Where the work stands |

## Credits

- **Game and paintings:** Malek (textures generated from his own prompts)
- **Code:** Claude, for Malek
- **Radio:** HoliznaCC0, *Small Towns Smaller Lives*, *Vintage*, *Something In the Air*, *Lo-Fi #1*, *Busted Jazz* (CC0)
- **Engine:** [three.js](https://threejs.org) (MIT), [Blender](https://www.blender.org) for the models
