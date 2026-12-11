# Handoff procedure (Midnight Express)
1. Finish the step to green; never leave index.html failing to load.
2. Close playwright-cli sessions, `rm -rf .playwright-cli`; leave Malek's MCP servers alone.
3. Run the test suite (CLAUDE.md) and note the count.
4. Update NOTES.md (what changed), REVIEW.md (status), LESSONS.md (new preferences), CLAUDE.md status.
5. Replace "Current handoff" below.
6. No git here (outside ~/Work). Nothing to push.
7. Report: done, in flight, unverified, first step next.

## v1.4.2 judge 3 + Malek 20:30 must-fix (12 Dec 2026): DONE in staging, waiting for Tux
- Status/self-review: ~/muse-agent/work/midnight-mwah-status.md top. NOTES "v1.4.2". Proof shots-mwah3/. 111/111 x2, 0 errors.
- Nothing pushed: live 17ca1b11, repo, Vercel, Saga untouched. Push order when Tux approves is in the status file.

## v1.4.1 MWAH round 2 (11 Dec 2026 evening): DONE in staging, waiting for Tux's judge pass
- Status, gates, brutal self-review: ~/muse-agent/work/midnight-mwah-status.md (top section). NOTES "v1.4.1", REVIEW "v1.4.1".
- 107/107 tests (+20: loan rules, dawn overtime, bobble spring), 0 errors. Proof: shots-mwah2/{after,cockpit-live-vs-staging,bobble}, lumtable.md.
- Scratch harness (session only): /tmp/mwah/shoot.mjs (BASE env = other page dir, e.g. live), bob.mjs, tests.mjs, ck.sh, lum.sh.
- Next: Tux's verdict; UI items 10; Malek's two ASKs (REVIEW v1.4.1).

## Judge fix round 1 (10 Dec, Tux): DONE, waiting for re-judge. Details: ~/muse-agent/work/midnight-r2-status.md "Fix round 1"
- Title: text block has its own feathered dark panel (#title > div); canopy can't cross it. Shots retaken (720p, 854x480, 640x360, 1280x400).
- Drift proof: shotdrift2.sh pattern = road-locked overhead ME.view (getter pos/at), ME.bot scripted input counted in
  physics steps, ME.freeze = true at the hold time (new debug hook in frame()), ArrowHelpers added to ME.scene for the shot.
- Tests: courier now 12 fixed roads x 3 weathers via courierBotRun(wet) (healthy car, middle toll lane); economy via
  econSurplus(n) which rebuilds each board's own road. Both restore the player's road. ME.courierRun(seed, wet) and
  ME.econSurplus(n, seedOf) are debug entries for sweeps. No balance change.

## v1.4.0 MWAH visual round (11 Dec 2026): DONE in staging, waiting for Tux's brutal review
- Status + brutal self-review: ~/muse-agent/work/midnight-mwah-status.md. Details NOTES "v1.4.0", REVIEW "v1.4.0".
- 87/87 tests (5 new visual), 0 errors. Proof: shots-mwah/before|after|ui, shots-mwah/lumtable.txt.
- Waiting on: Mr. Tux's shop textures (TEXTURE-REQUESTS "MWAH round", drop-in 1:1); his review list. Live/repo/Vercel untouched.
- Scratch harness (session only): /tmp/mwah/shoot.mjs (name:s:cam:weather:clock:u specs, PAGE env), ui.mjs, tests.mjs, lum.sh.

## v1.3.2 black-plane fix (11 Dec 2026, Tux judge root cause): DONE, waiting for Tux's re-judge
- Report: ~/muse-agent/work/midnight-blackplane-status.md. Details: NOTES "v1.3.2", REVIEW "v1.3.2".
- extendRoad grade controller bounds road Y to ROAD_Y [4, 30] (braking envelope, no Y clamp); +3 tests; 82/82 twice, 0 errors.
- First step next: Tux's judge pass; Malek drives Shinonome in rain on the default road.

## v1.3.1 traffic fix (10 Dec 2026 ~22:30 local, Malek playtest bug 21:32): DONE, waiting for Tux's judge pass
- Report: ~/muse-agent/work/midnight-trafficfix-status.md. Details: NOTES "v1.3.1", REVIEW "v1.3.1".
- Fixed: leaving service-area visitors drove through the guardrail (up to 8.2 m) then snapped 7.8 m into lane 0; arrivals
  conjured on the ramp in view; every spawn now out of sight (`outOfSight`, 420 m ahead / 300 m behind); rival + pursuer lane check.
- Tests 79/79 (+6 traffic tests), fresh playwright sessions. Do not run the suite in a session whose localStorage you
  dirtied by playing (one such run failed two handling tests; fresh sessions pass).
- First step next: Tux's judge pass, then Malek's hand at Tsurumi in rain.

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
