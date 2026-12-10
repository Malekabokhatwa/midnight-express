# MIDNIGHT EXPRESS — what's left to call it finished
Audit 10 Dec 2026. Malek playtest: loves it; 2 notes (shop texture glitches sometimes; car slide dial down a bit, not too much).
Sources: index.html 310,627B, REVIEW.md R1-R5, NOTES.md, TEXTURE-REQUESTS.md, spec, supervision log. Tests 39/39, 0 console errors repeatedly (headless re-run this audit hit about:blank/file-URL quirk, not counted).
Verdict: content-complete core game; not yet production-finished. Gap is mostly finish-line work: balance proof, settings/accessibility completeness, audio heard-check, real-GPU perf, save robustness, credits/version, final full-night playthrough.

## DONE (ship-quality already)
- Core loop: night 23:47→dawn, courier jobs, near-miss cash, rival races, police heat/pursuit/bust/escape, tolls, fuel/repair/tow, ¥250k loan payment at dawn, debrief.
- Modes: standard / relaxed / cruise (job clock off) from title; manual+auto gearbox.
- World: seeded endless expressway, city both sides, coast hamlets/harbour, tunnels furnished, works zones, service areas ~4km, tolls ~9km, gantry signs, paper atlas, people/visitors at stations+town.
- Driving: bicycle tyre model, weight transfer, friction circle, SAT collisions, wall solver, damage (body/lamps/temp), slide/handbrake.
- Traffic: IDM, lane change, recovery; sedan/taxi/police/van/truck/bus/moto skins; rival brakes for bends, race winnable; police nudge/bust/escape-by-hiding fixed.
- Visuals: PS1 pipeline (low-res, dither, 5-bit), cockpit gauges/mirror/radio crisp, rain+wipers+drying in tunnels, dawn grade, 10+ painted textures wired, wet road/puddles/streaks.
- Audio: synthesized engine/tyres/wind/rain/horn/chimes, lofi station CC0 tracks, radio tuning+toast, mute.
- Save: localStorage, autosave 5s/pause/station/pagehide, resume chooser (carry on/drop job/tow/station), erase save.
- Menus: title settings (render scale, reduced motion, relaxed, gearbox), pause, help, station menu, job slip, atlas, debrief; icon.svg.
- Tests: 39/39 incl collisions, handling, station exit, courier timing.

## PARTIAL (exists, needs finish pass)
- Physics feel: slide a bit weird (Malek) — tune down slightly, re-verify braking-spin/handling tests.
- Shop textures: occasional glitches (Malek) — reproduce (which shop/distance/angle?), likely UV/seam/z-fight/affine; fix + close-up proof.
- Economy balance: systems exist, no full-night real-speed proof that loan is payable-but-tight, prices/upgrades pacing, negative-cash recovery path.
- Progression: garage parts/upgrades exist; spec cars (Akuma/Raijin/Yoru), interiors per car, cassette collection, memorabilia — mostly absent/thin.
- Content variety: city/coast/works/tunnel done; spec mountain/industrial/rural regions, junctions/exits/route choice, roadside events (convoy, café, silent driver, repeating tunnel), Lost Frequency mystery — largely missing. Road is one expressway, not a network.
- Weather: rain/fog/dawn done; snow/thunderstorm/clear-starry, gradual transitions, aquaplaning — partial/absent.
- Radio: lofi + tuning; spec 4 named stations + unknown signal, region reception, talk/traffic, cassette unlocks/import — partial.
- Onboarding: title/help/prompts; no first-5-minutes guided teach (start engine, first job, toll, dawn goal) — spec wanted world-teaches, but finished game needs soft onboarding + objective clarity.
- Settings: title keys only; no proper settings menu (audio sliders separate music/engine/ambience, steering sensitivity, camera shake, CRT/dither toggle, resolution, key rebinding, controller mapping).
- Accessibility: reduced motion + relaxed + render scale; missing colourblind-safe warnings, subtitle/toast for audio cues, steering assist levels, text size.
- Controller: gamepad code present (2 refs, QA fake-gamepad used); not verified with real pad, no prompts/remap.
- Audio quality: never listened to by builder (headless); mix halved twice blind. Needs human listen pass (Malek) + loudness/clipping check.
- Performance: draw calls known (city 345/90k tris); real-GPU frame time on RTX 4050/Intel unmeasured (ASKED). Long-session stability/memory leak soak untested.
- Save robustness: single localStorage slot; no version migration test, corruption recovery, export/import, multiple profiles, cloud-style backup.
- Fail/recovery: tow/bust/fine/out-of-fuel paths exist; verify each end-to-end + softlock hunt (stuck geometry, job impossible, station exit, resume edge cases).
- Polish/juice: strong; missing credits screen, version number, changelog, loading/first-input grace, window focus-loss auto-pause proof, alt-tab/resize proof.

## MISSING (finished-game traits)
- Credits + version + build date on title/pause.
- tunnel_signs.png texture (code stand-ins still).
- Full-night replay start→dawn at real speed in one sitting (REVIEW TODO) + second night (progression carries).
- Real-GPU perf pass + settings defaults chosen from it.
- Human audio pass.
- Balance pass with numbers (income/hour by activity vs loan/fuel/repair/toll/tow).
- QA matrix: fresh save, old save, erased save, relaxed/cruise, manual, 360p/1080p, resize, focus loss, controller, long session.
- Packaging traits: favicon/icon done; add meta description, offline single-file proof (already), fullscreen toggle, prevent context-menu/key scroll, error screen if WebGL unavailable.
- Localization: EN UI + Japanese signage (intentional); Arabic UI optional — decide, not required for finished.
- Store-page traits if ever Steam: capsule art, screenshots set, trailer/GIF, description, system requirements, age/content notes — nice-to-have per Malek definition.

## MUST-FIX to call it finished (priority)
1. Malek's 2 notes: shop texture glitches; slide dial down slightly.
2. Full-night real-speed playthrough + balance numbers; fix economy if loan trivial/impossible.
3. Real-GPU perf on his laptop; defaults + render-scale guidance.
4. Human audio listen/mix pass.
5. Settings menu proper (audio sliders, sensitivity, camera, CRT, fullscreen) + controller verified or explicitly dropped.
6. Onboarding first-night soft teach + goal clarity.
7. Save hardening: version field, corrupt-save recovery, export/import.
8. Softlock/fail-state sweep (fuel, tow, bust, damage, job expiry, resume).
9. tunnel_signs.png + final visual consistency pass (all faces, no stand-ins).
10. Credits/version/changelog + WebGL-fail screen + focus-loss pause.

## NICE-TO-HAVE (post-finished / 1.1)
- Extra regions (mountain/industrial/rural), junctions/route choice, roadside events, Lost Frequency mystery arc.
- More cars/interiors/garage physical space/cassettes/memorabilia.
- Snow/thunderstorm, named radio stations + talk, personal audio import.
- Arabic localization, Steam capsule/trailer/achievements/cloud saves (only if real Steam).

## Estimate
- Must-fix: 3-5 Claude rounds (1 feel+textures, 1 balance+playthrough fixes, 1 settings/save/credits, 1 perf/audio/QA, buffer 1).
- Nice-to-have spec completion: 6-12+ rounds; that's expansion, not finish line.
