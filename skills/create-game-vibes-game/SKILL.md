---
name: create-game-vibes-game
description: Use when Malek wants a new game built in Omarchy Game Vibes (~/Games/vibes/<name>/), or a fix/finish round on one. Covers spec audit, Claude Opus medium as builder, Mr Tux supervising/judging never coding, ChatGPT-in-Zen textures, Blender/Forma 3D, brutal human-reviewer rinse/repeat, token-lean sessions, limit handling, and finished-game checklist. Triggers - "create-game-vibes-game", "new game vibes game", "build me a game", ROOT ACCESS / MIDNIGHT EXPRESS style builds.
---

# Create a Game Vibes Game (Malek's pipeline)

Distilled from ROOT ACCESS + MIDNIGHT EXPRESS, 7-10 Dec 2026. Full history:
`~/workspace/game-prompts-20261207/` on Muse (MASTER-PLAN.md, SUPERVISION-LOG.md,
FINISHED-CHECKLIST.md) and `LESSONS.md` beside this skill. Read LESSONS.md before
first use in a session; it exists so we never go in circles again.

## Roles — never blur these

- **Builder: Claude Code, Opus, medium effort**, in Game Vibes (`~/Games/vibes/<name>/index.html`,
  separate menu entry per game, separate workspace per game: game 1 ws1, game 2 ws2).
- **Supervisor/judge: Mr. Tux.** Briefs Claude, generates/reviews textures, tests brutally,
  sends defect notes, judges. **Never edits game code himself. Never fixes the builder's work.**
- **Malek:** specs, taste verdicts, decisions only he can make. Anything needing him waits
  (after school ~4:45pm) unless he explicitly delegates overnight management.

## Hard rules (each was learned the expensive way)

1. **Problem = text Malek immediately.** Auth expired, usage limit, tool missing, laptop
   unreachable: stop, report what blocked + tried + resume time + options, wait.
   **Never silently pivot** model/agent/tool (the 8 Dec Kimi pivot), never lower effort,
   never do the builder's work yourself. Resume with the same named builder.
2. **Account for everything the spec left unaccounted** before briefing: collision/physics,
   save versioning/migration/corruption, fail states, economy balance numbers, pause/settings,
   accessibility, audio, performance budgets, input incl. gamepad, onboarding, determinism.
   Write decisions into an ACCOUNTED-FOR SYSTEMS appendix in the submit prompt.
3. **Done = 0 visible mistakes, perfect and beautiful, full visual pass — and not boring.**
   Tests passing is never done. If Malek says boring/plain, ask where it hits; do not guess
   (trace pressure already existed when suggested). Human playtest verdict is the real bar.
4. **Never cut Malek off while playing.** Build/test in staging, atomic-swap `index.html`
   at the end; changes land when he closes/reopens. No focus steal, no restarting his
   session/game/browser. Headless + light load while he games (Minecraft gets 8GB RAM).
5. **Back up before undo/overwrite**, verify backup (file count/bytes/diff), state location.
6. **Honesty:** state you're the bot when messaging Claude for Malek. Report verified vs
   unverified separately. Disclose damage (e.g. playtest totalled car, save cash -6,600).
   Test on copy/fresh save; never destroy his progress. English only, never Franco-Arabic back.

## Pipeline

### 0. Plan before running anything
Master plan + ready prompts first, Malek reviews, then run. Specs are multi-month scope:
**vertical slice first** proving fun + beauty, art bible with numbers (durations, easing,
hex, px, tri budgets) before code, MVP cut line agreed, expansion in fixed order.
Reference lock: name real comparable games as the bar, not a clone. Reject-on-sight list
(rounded cards, purple gradients, glow orbs, emoji icons, SaaS dashboards, generic
three.js demo, bilinear textures, pop-in, placeholder anything).

### 1. Brief Claude
Fresh session per phase/fix round (token-lean). `mcp-profiles game` (playwright, fetch,
forma, blender only); skill listing budget 0.02; claude.ai MCPs off; rea off.
Global `~/.claude/CLAUDE.md` overrides pasted prompts; prompt-preferences v44 sections 0/1/2
+ routed sections; UI order antialgorithm → antislop → antislop-ui → frontend-design → unslop.
Brief contains: spec, accounted-for appendix, art bible numbers, texture slots, proof expected
(screenshots in-game, tests, 0 console errors), stop conditions, handoff at ~80% context.
Game Vibes gotchas: server PATH must include `~/.local/bin` + mise shims or Claude won't
appear as agent; GUI via ydotool (`YDOTOOL_SOCKET=/run/user/1000/.ydotool_socket`, Ctrl+V=29+47,
Enter=28, Tab navigation, absolute clicks unreliable); Esc can close Game Vibes; verify with grim.

### 2. Textures — ChatGPT Plus in Zen, as Malek
Art-directed textures: detailed generation prompts, **never generic procedural substitutes**.
Generate non-headlessly in his Zen ChatGPT Plus session, review every image yourself
(gibberish text/watermark/photoreal/wrong palette = regenerate, not fix in code),
exact dimensions/filenames, drop in `~/Downloads/` + `assets/textures/`, tell Claude paths.
Batch requests via game's `TEXTURE-REQUESTS.md` (filename, size, style: era/place/night,
straight-on, chunky pixel, palette, no readable text). Placeholder slots swap 1:1 so Claude
never blocks. Ask art for **every face** (shop side/back wore tower texture until asked).
Canvas-procedural only for functional surfaces (scanlines, glow, dither, rain mask).

### 3. 3D / audio tools — use the right tool
Blender for organic/smooth/materials/animation + hero assets (headless `blender -b` scripts,
GLB, meters, -Z forward, ground-center origin); Forma for precise hard-surface/CAD → GLB →
Blender. Asset budgets measured (tris, draw calls, fps on RTX 4050 6GB + iGPU preset).
Music: yt-dlp for uncopyrighted/CC0 tracks; synthesized SFX; **human listen pass required**
(builder is deaf headlessly — mix was cut blind twice). Named tools in prompt, exact MCPs/skills.

### 4. Supervise + brutal review, rinse/repeat
Play it yourself like a human, like a 6-figure Unity reviewer: full loop start→finish,
every mode/menu/button, edge/fail paths, at speed, close-ups, 360p + 1080p.
Headless Playwright separate session (`-s=tuxjudgeN`, close after, kill leftovers),
`#test=1` tests + tour screenshots (`judgeN-*.png`), 0 console errors.
Defect notes to Claude: exact repro, screenshot, severity, what good looks like.
Claude fixes; re-test; repeat until nothing left to judge. Maintain `REVIEW.md`
(done/TODO/asked), `NOTES.md`, `HANDOFF.md`, supervision log with timestamps.
Screenshot proof from inside gameplay, never menus only. Status to Malek at milestones
and at first problem — never silence.

### 5. Limits + overnight
Claude Pro 5-hour limits will hit mid-build (twice in one night). Note reset time
(Africa/Cairo), queue bot message in open session if auto-continue, schedule monitor
after reset (~90min cadence), resume same builder/session state. Token-lean setup
(first-call ~91-94k vs ~215k before) delays but doesn't prevent limits; Opus writing
whole game files is the volume. Never burn usage on verification pings.

### 6. Finished = production traits, not just content
Checklist (full: FINISHED-CHECKLIST.md): core loop + modes, progression/economy balance
proof (full-session playthrough with numbers), onboarding/goal clarity, settings menu
(audio sliders, sensitivity, camera, CRT, fullscreen), controller verified or dropped,
save hardening (version, corruption recovery, export/import), softlock/fail sweep,
audio heard-check, real-GPU perf + defaults, no visual stand-ins, credits/version/changelog,
WebGL-fail screen, focus-loss pause, packaging (icon, offline single-file, fullscreen).
Pack finish work into 2-3 Claude rounds when Malek asks. Expansion (new regions/mystery/
cars) is post-finished, not finish line.

## Invocation
- Muse / Mr. Tux: skill `create-game-vibes-game` (custom-skills)
- Claude Code: `/create-game-vibes-game`
- Pi: `/skill:create-game-vibes-game` (or name it in prompt)
