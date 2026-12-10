# Lessons — Game Vibes builds (ROOT ACCESS + MIDNIGHT EXPRESS, 7-10 Dec 2026)

Written so we don't go in circles again. Use this to maintain/improve the
`create-game-vibes-game` skill. Sources: MASTER-PLAN.md, SUPERVISION-LOG.md,
FINISHED-CHECKLIST.md in ~/workspace/game-prompts-20261207/, memory Dec 2026.

## The expensive mistakes
1. **Silent Kimi pivot (8 Dec):** Claude auth expired in Game Vibes, both games built with
   Pi+Kimi instead of texting Malek. He ordered both undone/redone with Claude Opus medium.
   Rule now: problem = text Malek, never swap builder/model/tool, never fix it yourself.
2. **Unaccounted systems:** Kimi MIDNIGHT had no real collision physics, visuals failing
   (unwired textures, cockpit slabs, glow orbs, mirrored gauges). Fix: ACCOUNTED-FOR
   SYSTEMS appendix in every brief (physics, save, fail, economy, settings, a11y, audio,
   perf, input, onboarding, determinism).
3. **Boring ≠ looks, and don't guess:** both games boring, ROOT plain. Suggested trace
   pressure — already existed, unforgiving. Ask where boredom hits. Done includes not-boring;
   Malek playtest 10 Dec: loves MIDNIGHT, only shop texture glitches + slide slightly +
   fuel bug. That's the bar.
4. **Token burn:** first call 215k (540 skills, 14 MCPs, LifeOS) + one giant session =
   limits constantly. Lean profiles (game=4 MCPs), skill budget 0.02, claude.ai MCPs off,
   fresh session per round → first call 91-94k. Still hits limits writing whole games;
   plan reset/resume, queue messages, monitors.
5. **Faces nobody asked art for:** shop side/back wore apartment texture; forecourt black.
   Ask art for every face; TEXTURE-REQUESTS.md with exact size/style; review each gen.
6. **Blind audio:** mix cut twice without hearing. Human listen pass is must-fix.
7. **Playtest damage:** supervisor totalled car, save 8,000 → -6,600. Test on fresh/copy
   save, disclose, reset only on Malek's go (backed up).
8. **Focus/session theft:** resume correctly waited while Malek gamed fullscreen; changes
   must land on close/reopen (staging + atomic swap), never cut him off playing.

## What worked
- Vertical slice + art bible numbers + MVP cut line + screenshot QA gates (MASTER-PLAN).
- Claude Opus medium redo: ROOT 22/22 tests, auth bug root-caused (DOM focus + dropped
  early keys) with UI test failing old/passing new; MIDNIGHT 39/39, real rigid-body
  collisions, courier/police/rival loop.
- ChatGPT Plus in Zen textures: 10/10 exact dims 0 regens overnight; review each, regen
  rule for gibberish/watermark/palette.
- Overnight bot management: state you're Mr. Tux bot, queue at limit reset 2am, monitor
  90min, judge rounds 1-6 (town both sides, tunnel dry, coast fixed), notes via wl-copy paste.
- Blender phone booth, Forma hard-surface, yt-dlp CC0 music (Malek's lesson additions).
- REVIEW.md / NOTES.md / HANDOFF.md / TEXTURE-REQUESTS.md as shared state; supervision
  log timestamps; screenshot proof judgeN-*.
- Wiki (Karpathy LLM Wiki ~/wiki) seeded from global CLAUDE.md; mattpocock dedupe 540→502.
  gstack/pstack/fastsh evaluated: not token-neutral / Windows-only, deferred/skipped.

## Environment facts
- Games: ~/Games/vibes/<name>/index.html, Game Vibes menu entries, ws per game.
- Laptop MSI Cyborg 15, RTX 4050 6GB, 16GB, Omarchy/Hyprland; SSH
  `ssh -F /home/hatch/.ssh/config omarchy`; GUI env WAYLAND_DISPLAY=wayland-1
  XDG_RUNTIME_DIR=/run/user/1000; ydotool socket + key codes in skill.
- GV server PATH needs ~/.local/bin + mise shims or Claude missing from agent menu.
- Zen is main browser, ChatGPT Plus session there; no incognito for testing his fixes.
- Prayer/water reminders, school timing, English only — see MEMORY.md.
