# Midnight Express (Game Vibes game)

A 1998 PS1-style night driving game: courier jobs between expressway service areas, near-miss cash, police, a loan
due by dawn. Single file `index.html` (three.js 0.180 global from `../three.min.js`). Built for Malek, who plays it
in Game Vibes Studio (hot reload on save). Follow the omarchy-make-game conventions; keep the frame (pause, Esc, Q,
theme palette). NEVER run `omarchy-games-vibes-launch` or open a browser window for him.

## Docs
| File | What | When |
|---|---|---|
| LESSONS.md | Malek's preferences and the standing rules (ASK, ask for textures, play-test like a reviewer) | First, every session |
| HANDOFF.md | Handoff procedure + current in-flight state | Right after this file |
| REVIEW.md | Reviewer playtest log: fixed / asked / todo | Before choosing work |
| NOTES.md | Round-by-round change log with design details | When touching a system |
| TEXTURE-REQUESTS.md | Texture slots and specs | When art arrives |

## Status
v1.4.1 (11 Dec evening, MWAH round 2: cockpit, bobblehead, loan/dawn rules; status ~/muse-agent/work/midnight-mwah-status.md): NOTES "v1.4.1"; then "v1.4.0"; before that "v1.3.2" (black plane), "v1.3.1" (traffic), "Round 2", "v1.3.0",
"Audio pass". Live (private, password gate): https://midnight-express-rho.vercel.app. Tests: `#test=1` → TESTS 107/107 passed,
0 console errors, no known flakes (courier/economy run on fixed road sets since judge fix round 1; do not add seed=1, it
breaks two save tests). Proof-shot hooks: ME.bot, ME.view {pos, at}, ME.freeze.
Active: waiting on Mr. Tux's judge pass (~/muse-agent/work/midnight-r2-status.md), Malek's ear and a real controller.

## Next session: start like this
1. Read LESSONS.md, HANDOFF.md "Current handoff", REVIEW.md.
2. Check Malek's answers: `mcp__human-in-the-loop__list_tasks` and ~/Downloads for new PNGs.
3. Baseline: run the test suite (command below), expect 107/107.
4. Wire any arrived textures (pattern below), screenshot every side and distance.
5. Continue REVIEW.md TODO: play each area like a player, fix, screenshot, ask questions with a recommended answer.
6. Wrap up: update NOTES/REVIEW/HANDOFF, run tests.

## Commands
- Tests: `PLAYWRIGHT_MCP_ALLOW_UNRESTRICTED_FILE_ACCESS=1 playwright-cli open "file://$PWD/index.html#test=1"`, wait ~45 s,
  `playwright-cli console | grep TESTS`, then `playwright-cli close; rm -rf .playwright-cli`.
- Quick error check + screenshot: `omarchy agent look page "index.html#seed=1" --keys "Space +3000" --after 1000 --out /tmp/x.png`.
- Tour helpers: `/tmp/tour/lib.sh` pattern (pw/ev/shot/grid with magick montage); `window.ME` exposes car, G, traffic, people,
  road, dmg, regionAt, teleport(s,u,v), spawnTraffic, view {yaw,dist,h} for the chase cam (press C first).
- Models: `assets/models/build.sh` (headless Blender 5.3 builds assets/models/src/*.py → .glb → assets/models.js).
- Textures: put PNG in assets/textures/, then append `'name': 'data:image/png;base64,...'` to assets/textures.js
  (python snippet in NOTES.md history), `loadTex('name', false)` in buildMaterials, a MAT + Builder bucket + add().

## Code map (index.html)
- PS1 pipeline: ps1(), carPS1() (affine UVs), low-res target, dither. Builder class for all geometry.
- Road/regions/stations: planRoad, stationGeo (mid = s0+180), buildStation (kiosk, pavement, zebra, pumps, lights).
- Town: townBlock (painted fronts via B.shops). People: makePerson, stepPeople, PED_* graph, crossingClear.
- Traffic: spawnTraffic/stepTraffic (IDM); station visitors stepVisitor/manageVisitors (t.visit).
- Car: stepCar (bicycle model, kickdown), physicsStep (collisions incl. people), handleImpact.
- Save: loadSave/writeSave (pos, clock, temp, contract), autosave 5 s; resume chooser resumeOptions/openResume.
- Audio: updateAudio mix, LOFI radio (assets/music.js, CC0 HoliznaCC0).

## Rules and traps
- Ask Malek before assuming anything he didn't specify; ask for textures for every face that needs art.
- A fresh save must contain every field the code reads.
- reset() order matters: resume placement must run after placeAtStation.
- pagehide autosave overwrites hand-edited localStorage unless you edit at the title screen.
- Response format hook: ≤15 prose lines, 🗣️ closer ≤110 chars last, ≤2 em dashes, blank line between bullets.

## Environment
Game lives in ~/Games (not ~/Work): no git repo, no push/work-sync. Blender 5.3 at /usr/bin/blender (headless only).
