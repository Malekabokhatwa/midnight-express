# Lessons: making games with Malek

Written to become a skill later. Each line is something learned the hard way on Midnight Express (Dec 2026).

## Standing rules

- **Don't skip what Malek didn't mention. ASK.** If something in the request touches anything he didn't spell out
  (other sides of a building, what happens on load, how a new system meets an old one), raise it before building.
  Any roadblock that doesn't need him to read code: ask him. Questions are cheap; wrong guesses cost his trust.
- **Ask for textures whenever art is involved.** He generates them in ChatGPT and wants to. A painted front with
  untextured or wrong-textured sides is a bug. When one face gets art, list every other face that needs it and ask.
- **Play it like a paid reviewer before saying done.** Drive it in Playwright the way a player would: title, first
  minute, station entry and exit, every new feature from every angle and distance, chase and cockpit cams, reload.
  Screenshot and look. Tests passing is not "done".
- **Consider everything around a change.** New thing → check: its other sides, night lighting, collisions, spawn
  safety, save/load, the title screen, both cameras, performance, how the player meets it at speed.
- **Keep the frame**: pause, Esc, Q, theme palette. Never launch the game window or a browser for him.
- **Report honestly**: Verified / Unverified / Risks. Never claim polish that wasn't looked at.

## Use the tools he named, for what he named them for

- **Music and sound: yt-dlp** for free, uncopyrighted tracks (CC0 / public domain; e.g. HoliznaCC0). Run it as
  `uv run python /usr/bin/yt-dlp` (the system one is broken). Check the licence on the source page, normalise with
  ffmpeg (loudnorm, Opus) and embed as base64. Find every sound a scene needs; don't settle for synth-only.
- **3D models: Blender and its tools** (the blender-* skills; MCP for Blender when Blender is open, otherwise headless
  `blender -b --factory-startup --python script.py`), or forma for hard-surface CSG. Never ship primitive-box stand-ins
  for things he can see up close. Render a preview, look at it, then check it in-game from several angles.
- **Textures: ask him.** He generates them in ChatGPT from a prompt you write (style, size, layout, what done looks
  like). Placeholders are allowed only while waiting, and you say they're placeholders.
- **Testing: Playwright** (playwright-cli) to actually play the game, not just run the suite.
- **Handoffs: the /handoff (session-handoff) skill** whenever context gets heavy, with CLAUDE.md + HANDOFF.md current.

## His taste

- PS1 identity: low-poly but *detailed*, visible facets, pixel textures, dither, vertex snap. Plain coloured cubes are
  never acceptable; build real shapes (Blender headless → GLB → embedded) or ask for textures.
- Calm night drive: the road and rain are the soundscape; engine and driving noise quiet; lofi radio (CC0) on.
- Relaxing over punishing: generous courier timers, a no-timer "cruise" mode, nothing that silently drains power or
  money without telling the player.
- A living world: towns, people walking, buses, motorbikes, cars filling up at stations. People must never be in the
  player's way at spawn and must get out of the way of cars.
- Everything persists: car condition, fuel, money, clock, job, and exact location, with a choice on return.
- Menus and the title must stay beautiful; new UI matches the amber-on-dark title style, no emoji, no em dashes.

## How he works

- He tests in Game Vibes Studio (hot reload on save). He drops textures in ~/Downloads with descriptive names.
- He wants questions with a recommended answer for each, so he can just say "yes".
- He gets (rightly) angry when the same kind of miss repeats. Read this file at the start of every session.

## Technical notes

- file:// can't fetch: textures, music and models ride in as base64 JS (assets/textures.js, music.js, models.js).
- Models: assets/models/src/*.py run in headless Blender (`blender -b --factory-startup --python`), build.sh embeds them;
  readGLB()/modelBuild() map material names to colour roles.
- Headless checks: `omarchy agent look page` for errors/screens; playwright-cli with
  PLAYWRIGHT_MCP_ALLOW_UNRESTRICTED_FILE_ACCESS=1 for driving, `window.ME` for state. `#test=1` runs the suite.
- A fresh save must carry every field the code reads (a missing `clock` made the clock NaN).
- Test save/load through a real reload; pagehide autosave will overwrite hand-edited localStorage unless you edit at the title.
- Before adding a mode Malek asks for ("drift only with Shift"), measure the state without it: the v1.2 car already slid
  25-42 degrees at keyboard full lock, so the ask was really about the base car too.
- One-shot sounds must go through the master bus (_sfxBus): the frame's sound()/noise() went straight to the speakers.
- Never lay a painted quad a few cm over a box face: with PS1 vertex snapping they tear at range. Skip the box face (Builder.box skip).
