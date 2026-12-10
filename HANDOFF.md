# Handoff procedure (Midnight Express)
1. Finish the step to green; never leave index.html failing to load.
2. Close playwright-cli sessions, `rm -rf .playwright-cli`; leave Malek's MCP servers alone.
3. Run the test suite (CLAUDE.md) and note the count.
4. Update NOTES.md (what changed), REVIEW.md (status), LESSONS.md (new preferences), CLAUDE.md status.
5. Replace "Current handoff" below.
6. No git here (outside ~/Work). Nothing to push.
7. Report: done, in flight, unverified, first step next.

## Judge fix round 1 (10 Dec, Tux): DONE, waiting for re-judge. Details: ~/muse-agent/work/midnight-r2-status.md "Fix round 1"
- Title: text block has its own feathered dark panel (#title > div); canopy can't cross it. Shots retaken (720p, 854x480, 640x360, 1280x400).
- Drift proof: shotdrift2.sh pattern = road-locked overhead ME.view (getter pos/at), ME.bot scripted input counted in
  physics steps, ME.freeze = true at the hold time (new debug hook in frame()), ArrowHelpers added to ME.scene for the shot.
- Tests: courier now 12 fixed roads x 3 weathers via courierBotRun(wet) (healthy car, middle toll lane); economy via
  econSurplus(n) which rebuilds each board's own road. Both restore the player's road. ME.courierRun(seed, wet) and
  ME.econSurplus(n, seedOf) are debug entries for sweeps. No balance change.

## Current handoff (10 Dec 2026 evening, after Round 2 + v1.3.0 drift, staging copy)
- Worked ONLY in ~/muse-agent/work/midnight-round1-staging. Live copy (~/Games/vibes/midnight-express) untouched; Mr. Tux judges,
  then swaps. The repo (~/muse-agent/work/midnight-express-repo, v1.2.0) was not touched or pushed.
- v1.3.0 done: drift only while Shift (pad LB) is held; grip-mode stability limit (no-Shift full lock no longer spins); Space
  alone is a hard stop; measured audio pass; one-shot SFX now follow Master Volume and the compressor (they skipped both);
  help overlay fits at 640x360; Round 2 written up. Details: NOTES "Round 2", "v1.3.0", "Audio pass".
- Tests: 73/73, 0 console errors (`#test=1`), twice in a row after fix round 1. No known flakes. Do not pin with `seed=1`:
  a fixed seed skips the save slot, so two save tests fail (checked).
- Proof shots: shots-round2/drift-noshift.png, drift-shift.png, drift-pair.png (road-locked camera, heading/velocity arrows),
  title/settings/controls at 720p and 640x360, title at 854x480 and 1280x400.
- UNVERIFIED: real controller (stub pad only); audio by ear (measured only, nobody listened); real-GPU frame time of v1.3 (the
  README perf table is Round 2's); Firefox Shift behaviour; drift feel by a human hand (numbers only).
- Questions for Malek (recommended answer first): drift strength OK at 40 degrees max, or looser? (keep); the grip limit
  changes no-Shift handling only past 7 degrees of slide: keep? (yes); radio about 12 dB over the road at default: OK? (lower
  the radio default to 60%).
- First step next: wait for Mr. Tux's judge pass on ~/muse-agent/work/midnight-r2-status.md. Then whatever he briefs.
- Scratch (session only): /tmp/claude-1000/s/795773558997/scratchpad (runtests2.sh, shotdrift.sh, audio.js, sfx.js, lane.js).
