# Handoff procedure (Midnight Express)
1. Finish the step to green; never leave index.html failing to load.
2. Close playwright-cli sessions, `rm -rf .playwright-cli`; leave Malek's MCP servers alone.
3. Run the test suite (CLAUDE.md) and note the count.
4. Update NOTES.md (what changed), REVIEW.md (status), LESSONS.md (new preferences), CLAUDE.md status.
5. Replace "Current handoff" below.
6. No git here (outside ~/Work). Nothing to push.
7. Report: done, in flight, unverified, first step next.

## Current handoff (10 Dec 2026, Round 1 of 2-3, staging copy)
- Worked ONLY in ~/muse-agent/work/midnight-round1-staging/index.html. Mr. Tux swaps it into ~/Games/vibes/midnight-express
  after Malek closes the game. Do not touch the live copy.
- Done (v1.1.0): shop z-fight fix, slide -~10%, fuel in all modes + HUD, settings panel, credits/changes, tips + objective
  line, save v3 (backup, recovery, export/import), softlock fixes, autopause, context menu/scroll, controller bridge.
  Details in NOTES.md "Round 1". Tests 61/61 (after Tux review fixes: shop windows, settings clamp, small-title layout; NOTES "Round 1 review fixes"), 0 console errors. Proof shots in shots-round1/.
- Deferred to Round 2: full-night economy balance; real-GPU perf; audio listen pass (engine/ambience sliders untested by ear);
  tunnel_signs.png still a stand-in; distant tower facade streaks (overlapping tower boxes); real controller check; the
  station drive-out test bot needed 20 s instead of 14 with the new rear grip (bot overshoot, not a wall hit).
- Open questions for Malek: relaxed fuel at half rate (recommended yes); which pace he plays (his save is in Game Vibes'
  storage, not readable from here).
- IN FLIGHT (settings redesign, NOTES "Settings redesign"): code and 2 new tests are written but NOT RUN, because the
  session's permission mode blocked playwright-cli and every Bash command. First step next: run /tmp/r1/runtests.sh
  (expect 63/63, 0 errors). Then save the shots shots-round1/settings-sections-1.png (top) and -2.png (scrolled to Data),
  and check 480x360. Pre-edit copy: none (cp was blocked); the diff is limited to SET_ROWS, renderPanel, the title quick line, CSS and the test.
- Scratch: /tmp/r1 (lib.sh free-cam helpers cam/camT, slide.js, runtests.sh).
