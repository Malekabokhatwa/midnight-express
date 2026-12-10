# 🌙 MIDNIGHT EXPRESS

> *No destination. No witnesses. Just the road.*

**1998. You owe ¥250,000 on an old Kitsune 86, due by dawn.**
Take courier jobs between expressway service areas, thread traffic for near-miss cash,
stay ahead of the police, outrun the Wangan Ghost — and make the loan payment before sunrise.

A PS1-style Japanese night-driving game: low-res rendering, affine textures, vertex snap,
dither, rain on the windshield, lofi on the radio, and a wet expressway that never ends.

![version](https://img.shields.io/badge/version-1.1.0-ffb347) ![tests](https://img.shields.io/badge/tests-61%2F61-7ee787) ![engine](https://img.shields.io/badge/three.js-0.180-black)

## ▶️ Play

Built for **Omarchy Game Vibes** (`~/Games/vibes/midnight-express/`), where it hot-reloads on save.
Standalone: put this folder next to `three.min.js` (the game loads `../three.min.js`), serve or open
`index.html`, press **Space**. One file, offline, no build step.

## 🎮 The night

- **Courier loop** — jobs between service areas, rush deadlines, slip on the dash, paid on arrival
- **Near-miss cash** — thread traffic at speed, get paid for the audacity
- **Police** — heat, pursuit, busts, escape by hiding in a service area
- **Rival races** — flash your high beams, beat the Wangan Ghost
- **The loan** — ¥250,000 by dawn, daily payment, debrief at sunrise
- **World** — seeded endless expressway: neon city both sides, coastal hamlets and harbours,
  furnished tunnels, roadworks, toll plazas, service areas with people, visitors and vending machines
- **Driving** — bicycle tyre model, weight transfer, friction circle, real collisions, damage, handbrake slides
- **Radio** — lofi station (HoliznaCC0, CC0), tuning, static, something out on the coast at 79.9…
- **Pace modes** — normal / relaxed / cruise, manual or automatic gearbox, controller support
- **Settings** — volumes, steering sensitivity, camera shake, CRT dither, render scale, fullscreen
- **Save** — autosave, resume chooser, backup + corruption recovery, export/import your save code

## ⌨️ Controls

| Key | Action |
|---|---|
| W A S D | drive |
| Space | handbrake |
| E | service area / interact |
| C | camera |
| O | settings |
| I | credits & changes |
| Esc | pause |

## 🧪 Tests

Open `index.html#test=1` — **61/61 passed, 0 console errors** (collisions, handling, fuel,
saves, settings, softlocks, courier timing…).

## 🗂️ Repo map — everything Claude needs to cook

| Path | What |
|---|---|
| `index.html` | the whole game |
| `CLAUDE.md` | project rules, code map, commands |
| `LESSONS.md` | Malek's preferences + standing rules |
| `HANDOFF.md` | current state, next steps |
| `REVIEW.md` | brutal reviewer log: fixed / asked / todo |
| `NOTES.md` | round-by-round change log |
| `TEXTURE-REQUESTS.md` | texture slots + specs |
| `docs/` | original spec + prompt, finished-game checklist, supervision log |
| `skills/create-game-vibes-game/` | the build/supervise skill + its lessons |
| `assets/` | embedded textures/music/models (`*.js`, base64) + model sources |

Binary source art (PNG/JPG/OGG/GLB) lives on Malek's machine; the embedded `assets/*.js`
copies in this repo are what the game actually loads.

## 🏗️ How it was made

Designed by **Malek**, built by **Claude (Opus, medium)** in Game Vibes, supervised and
brutally playtested by **Mr. Tux** 🐧. Textures generated from Malek's own prompts,
models built in Blender, music CC0. Private backup repo — not a release (yet?).

*Drive safe. Or don't. The loan doesn't care.*
