# Midnight Express v1.4.3 — builder review

## Clip fix · 13 Dec 2026 · Builder review for Mr. Tux

The mirror now hangs below the roof with the reflected street cleanly framed even through rain. The left door pull runs behind the receiver, the right sits entirely below the side pane, and both posts meet the lining. The radio has a dark rim on every side. At speed my attention goes back to the road. The old spoke crossing is still distracting on a hard turn. See [the pose-by-pose review](STATUS.md) before reading the checks.

Evidence below is relative to tests/clip-fix/. In paired shots the candidate is on the right.

| Element | Visual finding | Evidence |
|---|---|---|
| C1 Dash | Vinyl meets the cowl skirt and both sides without a bright slit. | pair-junction.png, audit3.log |
| C2 Pillars | Both posts run to the liner and land at the window ledges. | doors-review.png |
| C3 Windshield | Rain ends at the posts and stays behind the mirror. | pair-rain1797.png |
| C4 Wipers | Arms meet blades and sweep outside the cabin. | 1280.png, clip-check.png |
| C5 Wheel | Upright, unchanged through heave and lock. | 640.png, hashes.txt |
| C6 Main dials | Both needles clear straight ahead. Original tach crossing at negative lock. | 640.png |
| C7 Speed and gear | Clear straight. Original spoke crosses gear in transit and speed at positive lock. | motion.png, gauge-fix.log |
| C8 Small gauges | Visible straight. Inherited side losses at lock. | 1280.png |
| C9 Warnings and detector | Lamp row clears the cowl. Tiny legends and old spoke crossing remain. | radio-detail.png, gauge-before.log, gauge-fix.log |
| C10 Radio | Whole angled case, readable green station and amber clock, foot seated. | radio-high-zero.png |
| C11 Mirror | Entire housing below header. Rear road visible past the stalk. | mirror-detail.png |
| C12 Slip | Paper stays left of the rear view. | clip-hud.png |
| C13 Bobble | Coil meets collar and head, base sits on dash. | bobble.png |
| C14 Bonnet and hood | Lower glass edge closed, hood retains Trial A position and clears dial face. | fix-1920-mid-zero.png, audit3.log |
| C15 Doors | Closed trim, pulls below glass, no duplicate exterior handles. | left-detail.png, right-detail.png, chase.png |
| C16 Header | Mount sits on roof pad, corners closed. No separate sun visors in build. | mirror-low-zero.png, doors-review.png |
| C17 HUD | Panels and driving overlays stay distinct. | clip-check.png, clip-hud.png |
| C18 Aspect | Long sills on wide frames, receiver retained on taller frame. | other.png |
| C19 Light | Instruments retain warm contrast in the darker cabin. | clip-pairs.png, ../logs/clip-luminance.txt |
| C20 Chase | Glass and waistline hold through quarter and profile views. | chase.png, junctions.log |

**Verified** — Candidate c17c322235994d8546cac9b2d30db8d8. Both suites 125/125 with zero console errors, smoke and all five luminance comparisons passed. Matching instrument visibility samples against Trial A. No remaining clipping seen in this matrix.

**Unverified** — Independent judge drive and final owner review. **Residual risks** — Inherited spoke occlusion, small warning text and finite camera sampling. Hold for judge before push.


## Spec re-audit round 2 · 12 Dec 2026 · staging proof

**HOLD for Mr. Tux. Push frozen.** Candidate index.html MD5 `9c481ac43fae58d45ef413db2d66a41b`, wheel GLB `55ce7a2bb69b0506a9a0e67d234ebe1a`. Supersedes the earlier STOP and interim hashes. Prior reports follow below.

| Gate | Verdict | Evidence |
|---|---|---|
| S1 wheel | Builder PASS | Full-size Blender model, 1.032 rim/cluster ratio, 3.99 px minimum gap at 640. See tests/r2/wheel/compare_*.png and tests/r2/judge-wheel.log. |
| 50 | PASS for playthrough and numbers | Normal 1× tour, ¥15,000 paid once. Comfortable on this route. See tests/r2/proof.log. |
| 51 | PASS for Intel paired measurement | All eight moving city cases in tests/r2/gpu-final.log. Original draw-call target remains open. |
| 52 | FAIL / Unverified | Human listening required. |
| 53 | FAIL / Unverified | Physical pad required. |
| 57 | PASS for requested coverage | 139 captures under tests/r2/art. Seven repaint requests remain. |

### Verified

The 50 checklist rows now total **30 PASS, 15 FAIL, 5 N/A**. Eight of the ten finish rows pass within the requested scope. See [SPEC-AUDIT.md](SPEC-AUDIT.md) for all rows, finance and timing.

- Fixed a separate overtime defect found during the first drive. The driver could collect delivery four, take job five and delay settlement until the hard cap. The board now opens only after checking for a finished overtime job. The A/B probe with isolated storage shows ¥8,000 + ¥9,000 − ¥15,000 = ¥2,000, Night 2 and ¥235,000 debt (tests/r2/overtime-final.log). The new built-in test exercises openStation. No payment amount or tuning changed.
- Review history in this pass includes the rain depth correction, the 640 px luminance miss and vinyl adjustment, the block overrun, clipped tunnel lettering, missing quay fixtures and duplicate vending backing. After the overtime fix I repeated both suites and the visual gates. I found no additional S1/S2 defect in the inspected views.

The final drive ran for 1,250.05 real seconds without a pause. Five deliveries grossed ¥52,990. After ¥6,530 in fuel, ¥2,100 in tolls and the ¥15,000 loan, cash grew from ¥8,000 to ¥37,360. No earnings from racing or near misses. Night 2 retained ¥28,070 and ¥235,000 debt at the handover. Intel Mesa ANGLE averaged 60.48–61.72 fps across the four moving cockpit settings.

### Art and geometry

- The Blender-built wheel stays at its authored 370 mm diameter. The 64×16 section has a 32 mm radial tube, inward thumb swells, a segmented seam and a contrasting top index. A stepped boss supports the domed horn. The beveled arms slope down to the rim. Blender QA found 2,996 triangles, 1,516 vertices, eight roles and zero nonmanifold edges. The below-ground warning is expected with a central steering pivot. See tests/r2/{models.png,qa.log,assets.log}.
- Authored normals now pass through readGLB and cockModel. The expanded wheel's 26,964 normal components match the GLB exactly. Bobble, motorcycle and phone are byte-identical and have no NORMAL accessors. The fallback remains flat. The existing wheel shader is unchanged.
- The wheel uses a steep −1.555 rad pitch and a lower centre. The pod moved up, with perspective-preserving depth adjustment to clear the glass. Projected rim and cluster widths are 208.81 and 202.34 px at 640, ratio 1.032 against the requested approximate 1.0. Baseline projected widths were 393.06 and 250.40 px, ratio 1.570, with part of the rim off screen. Measured minimum gaps at 640/1280/1920 are 3.99/7.98/11.97 px. The tightest bottom margin is 2.36 px. The reference-image step was skipped due to the provider 429. Proportion was judged by measurement and comparison photos as directed. No retry.
- The art sweep covers every in-use town front on both sides at near, middle and far distances (48), portals, exit/SOS and overhead signs in white and sodium tunnels (30), both station variants (40), and three coast locations (21). See tests/r2/art/photos.json, individual PNGs and tests/r2/{shopL,shopR,amber,white,fresh,worn,coast}.png. These are seeded samples of each group. Individual placements vary.
- The last building could extend into the following block. See tests/r2/before-overlap.png and tests/r2/art/shopR50.png. Fitting slot widths to each block and allowing for curves retains the original draws and trade sequence. A separate geometry stress probe across four 100 km roads measured 9,050 boundary overruns before and zero after in 9,200 synthetic rows (37,275 fronts). Minimum edge margin 0.15 m, zero random sequence or panel changes. See tests/r2/rows.log. Boundary overruns indicate the potential for overlap.
- Bilingual portal text now fits within its border (tests/r2/before-name.png and art/amberentry0.png). Restored the coast lamp pole and lens accidentally inside a comment, aligned the vending shell to its painted face and omitted the underlying face. See art/coast0lamp.png and art/coast00.png under tests/r2. No new painted art.

### Verification and remaining human checks

- tests/logs/tests-dawn-{a,b}-console.log each report 125/125 with zero console errors in independent fresh sessions. Smoke passed (tests/r2/dawn-smoke.log). The refreshed shoot has 13 standard frames, three jobs and 16 baseline pairs. See tests/r2/dawn-pairs.png. UI matrix returned 33 clean checks and 48 views. Audit found no out-of-bounds panels in 75 cases. Unseeded position and yaw matched after reload. See tests/logs/{matrix,audit,resume,wheel}.log and tests/r2/dawn-{check,hud,settings,title}.png.
- Gate 52 FAIL / Unverified. The 48 kHz post-compressor analyser measured peaks of 0.488 rain, 0.433 tunnel, 0.777 overlapping impact, horn, thunder, near-miss and cash cues, then zero after volume settled at zero. Zero sampled values at or above full scale. These are overlapping analyser windows from a synthetic stress test. Malek should listen first at comfortable playback volume on headphones and speakers. Compare idle, acceleration, shifts and wet road with lofi on/off, enter and exit a tunnel, switch to chase, then test horn, impact and siren together, pause, mute and resume. Check voice-free music balance, distortion, pops, pumping, fatiguing tones and whether the alerts stay distinct.
- Gate 53 FAIL / Unverified. 23 stub assertions cover stick response, triggers, buttons, edge suppression and disconnect. See tests/r2/{inputs.cjs,inputs.log}. Malek should connect a standard physical pad before launch, confirm detection, centre and release the stick, sweep both locks, vary RT/LT, test A handbrake and LB drift, Y camera once per press, X station and hold X for a tow away from the station at rest. Check Start pause/resume, D-pad navigation, A single confirm and B back. Unplug with a direction and trigger held, check immediate release, reconnect and check keyboard coexistence and actual steering feel.

### C1–C20 final visual inventory

Evidence paths below start in tests/. I inspected the comparison sheets and the native compact cockpit, job and narrow views. The final matte vinyl change follows an initial −36.2% city miss at 640 px (r2/luma-before.log).

| ID | Result | Evidence |
|---|---|---|
| C1 | PASS | Continuous dash skin and backed cowl in shots-v143/cockpit-city-640x360.png. |
| C2 | PASS | Both pillars flank the scene in wheel/city-1280.png and matrix/1280x400-2-hud.png. |
| C3 | PASS | Full windshield, 0 alpha holes across 768×384 texels in logs/audit.log. |
| C4 | PASS | audit/rain.png and audit/sweep.png show both blade positions. The scaled pod is in front of the glass. |
| C5 | PASS | r2/wheel/compare_*.png shows the rolled rim, amber index, grip seam, three chamfered arms, inlays and raised horn. Minimum gap 3.99 px at 640. |
| C6 | PASS | Both large dials framed at full lock, 49 angles × two heaves × three sizes in logs/wheel.log. |
| C7 | PASS | Digital 65 legible in shots-v143/job-640.png. Active speeds in r2/gpu.png. |
| C8 | PASS | Outer fuel and temperature needles visible in wheel/city-1280.png and audit/rain.png. |
| C9 | PASS | Warning indications, high beam and heat LEDs change under low fuel, hot engine and damage in audit/rain.png. |
| C10 | PASS | Whole angled radio face, frequency, lofi label and clock in shots-v143/job-640.png. |
| C11 | PASS | Stalk, trim and reflected road in audit/sweep.png. Mirror refresh counted directly in r2/perf.cjs. |
| C12 | PASS | Slip right edge clears mirror in all 18 HUD layouts, logs/matrix.log and r2/dawn-hud.png. |
| C13 | PASS | Bobble head, neck spring, body and mount visible in r2/dawn-check.png. Original model bytes and flat normals path retained. |
| C14 | PASS | Bonnet lip and binnacle meet the dash in shots-v143/cockpit-coast-1280x720.png. |
| C15 | PASS | Both door tops and window edges present in matrix/1280x400-2-hud.png. |
| C16 | PASS | Continuous top liner and header in wheel/city-1920.png. |
| C17 | PASS | No tip or gauge collision in r2/dawn-hud.png. Minimum feed clearance to prompt and tips 3 px in logs/resume.log. |
| C18 | PASS | matrix/{800x600,854x480,1280x400}-2-hud.png retain radio, wheel, mirror and bobble. |
| C19 | PASS | City −33.1/−25.3/−25.1%, coast −29.0/−28.5% in logs/dawn-luminance.txt. |
| C20 | PASS | Chase hatch, spoiler, bumper, rear glass, wheels and tail lamps present in pairs/pair-chase-city-*.png. |

### Unverified and residual risks

Human listening and a physical controller remain mandatory. The Intel timings cover a short moving sample. Both builds exceed the original draw-call budget here. RTX 4050, texture bytes, a 30-minute heap soak, beginner economy and independent race and near-miss strategies remain unverified. The steep wheel angle and 2.36 px compact bottom margin deserve Mr. Tux's visual judgment. The art sweep samples every requested category. Future seeded combinations can vary.

**Resume point** · Mr. Tux to judge this staging hash, wheel comparisons and open risks. Keep push frozen. No release action taken.

---

## Prior history · superseded

## Spec re-audit · 12 Dec 2026

**HOLD for Mr. Tux. Staging only.** Candidate index.html MD5 2ccb2a56b98597233d3ae192e291573f. This section supersedes the older wheel-only verdict below. No push or deployment.

[Full original-spec comparison and every checklist verdict](SPEC-AUDIT.md) · **24 PASS / 21 FAIL / 5 N/A** across 50 items. The ten core rows pass. Five of the ten finish gates pass. Open gates are real-speed play and balance (50), laptop performance (51), human listening (52), physical controller verification (53) and exhaustive art coverage (57). Failures include repeated proof gaps and deferred design features. The complete 7 Dec game is not present.

### Verified

- Read the complete pack in order before inspecting the build. REF-SPEC-original.md, REF-PROMPT-v1.txt, REF-FINISHED-CHECKLIST.md, REF-SUPERVISION-LOG.md, REF-MASTER-PLAN.md, REF-LESSONS.md, REF-CLAUDE-v142.md, REF-HANDOFF-v142.md, REF-NOTES-v142.md, REF-README-v142.md, REF-REVIEW-v142.md, REF-TEXTURE-REQUESTS.md, AGENTS.md, BRIEF.md, STATUS.md and REVIEW.md.
- Round 1 reproduced S2 cargo loss on import and the second read after backup recovery. Both paths now write the same cargo index as autosave. Older named jobs resolve against trusted catalog entries. Towing to delivery pumps keeps the unpaid job until E. Invalid destinations, array imports and runaway road offsets are rejected or dropped. See tests/logs/spec-save-before.log, spec-save.log and spec-loop.log in the same directory.
- Round 1 also fixed station billing. Near-full credit bills the litres delivered. A rounded full-tank price cannot overdraw cash. Cruise shows no rush. The cassette name matches Aoi Circuit. Fitted parts omit a dummy price and the existing icon is linked. Initial suite 122/122.
- Round 2 surfaced a cramped resume chooser and controller disconnect risk. Compact resume now shows four choices plus instructions. Released pad keys clear on disconnect or menu transition. Added seven checks total since 117. Two intermediate 124/124 runs. Round 3 corrected tips for cash location, fuel and Relaxed tolls, shortened the job cancellation text and consolidated pad key release. See tests/spec/{resume,loaded,credit,fuel,toll}.png. The toll fixture teleports immediately after low fuel so the prior timed notification is still fading.
- Final independent unseeded runs via bash tests/run-tests.sh spec-proof1 and spec-proof2 each passed **124/124 with 0 console errors**. See tests/logs/tests-spec-proof{1,2}-{console,eval}.log. The harness now polls the actual result array in place of a fixed sleep. Warnings include WebGL readback and autoplay on the synthetic test page. bash tests/smoke.sh passed with 0 errors. Legacy settings loaded Classic 1.000. See tests/logs/smoke-{console,eval}.log.
- bash tests/shoot.sh tests/shots-v143, probe.sh spot and pairs.sh produced 16 comparisons. All five tests/luminance.py comparisons passed. Matrix rerun produced 48 images and 33 clean checks. See tests/logs/{spec-pairs,matrix,audit,spot}.log and tests/logs/spec-luminance.txt. Headless probes under tests/spec-*.js ran through bash tests/probe.sh. The intentional WebGL denial in spec-controls raised the expected context creation error and displayed tests/spec/webgl.png.

### Final visual review

Reviewed all 16 comparisons and the 48-image matrix via contact sheets with native-size spot checks. See tests/spec/{pair-0,pair-1,title,settings,hud,menus}.png, full images in tests/pairs/, tests/matrix/ and tests/shots-v143/. No remaining S1 or S2 observed on changed surfaces in these cases. No modern material or plain-box regression observed. Existing shop art repeats and broad original-scope gaps are called out separately.

| Elements | Recheck and evidence under tests/ |
|---|---|
| C1–C4 PASS | Dash/cowl continuous, both pillars framed, no missing glass wedge. logs/audit.log counted 0 transparent holes on 768×384 glass. Both blades change position in audit/rain.png and sweep.png. |
| C5–C9 PASS | Three spokes, raised hub, rim highlight and both dial faces clear. Digital 65 visible at 360p and 720p. Fuel, temp and lamps change in audit/rain.png versus shots-v143/cockpit-city-1280x720.png. Earlier unchanged projection minima 2.90/5.79/8.69 px in logs/wheel.log. |
| C10–C13 PASS | Whole radio face, 77.7, clock, stalk, live mirror, courier paper and bobble with visible spring and mount in shots-v143/job-640.png and spec/loaded.png. Long cargo stayed off mirror in all 18 HUD cases. |
| C14–C18 PASS | Hood lip, door tops, glass edges and top liner frame the road. Tips clear instruments at all three sizes. Checked 854×480, 1280×400 and 800×600 in spec/hud.png. Short windows constrain the physical display size of panels. |
| C19 PASS | Lower 45% city 640/1280/1920 down 27.5/20.3/22.6%. Coast 1280/1920 down 23.8/25.5%. See logs/spec-luminance.txt. |
| C20 PASS | Rear hatch, glass, bumper, wheels and tail lamps in shots-v143/chase-city-{1280x720,1920x1080}.png. |

Classic stayed at 1.000. Revamped returned 0.750/1.000/1.500. Custom 50/150/200% stayed fixed. tests/logs/audit.log records the live 105% change, reset to Classic, import and reload. Settings scroll when necessary. No new UI collisions measured. The earlier C1–C20 table below retains separate element-level evidence.

### Unverified

No human listening, physical pad, current laptop GPU pair, VRAM measurement, 30-minute heap trace, standalone file launch or continuous real-time night. The accelerated clock exercise used a stationary car and a fixture wallet of ¥18,000. Natural encounter pacing and all scenery angles remain unverified. The narrower 1.4.3 brief and checklist's post-finish scope were applied to the larger original design. No route network, additional cars, physical garage, story expansion, personal music, snow, remapping or cloud services were added.

### Residual Risks

- 720p city was 20.3% dimmer, close to the 20% edge. Rain, mirror content and prompt timing affect the lower-frame measurement. The freeze harness can retain a station prompt after teleport.
- 112.77 ms headless city interval versus historical 97.77–99.16 ms on 1.4.2. Different sampling windows. Full-frame spot 275 calls with mirror and 207 without. No locked frame-rate claim.
- An already overwritten null contract cannot be reconstructed. Position resume restarts stationary and near the home pumps uses the station spawn. Text at Custom 50% can be extremely small. The seven existing shop texture requests remain with Malek. No new texture requests, generated art, shop, world lighting or handling changes.

**Resume point** · Mr. Tux to judge this hash and the open finish gates. No authorization to publish. Prior history follows unchanged.


## S2-1 wheel follow-up · 12 Dec 2026

**Builder PASS for C5. Push remains on HOLD for Mr. Tux.** Final index.html MD5 `ccb858c3d2566547ee547bcd52d8d9e7`. This supersedes the earlier interrupted verification notes. Mr. Tux passed the other cockpit and UI checks before this wheel-only round.

### Verified
- Reused the original Blender three-spoke mesh. Reduced its pitch from 0.89 to 0.55 radians and scale from 0.54 to 0.29 to present more of its face in the space below the instruments. A wheel-only reflection follows the model's facet normals. Brushed inserts, stepped horn pad and gold badge are distinct. No camera, HUD, shared lighting, asset, physics or built-in test changes.
- First sweep found only 0.10 px of cluster clearance at 360p. Lowered the wheel centre by 3.5 mm and refined the highlight. Final projection check sampled all wheel vertices at 49 steering angles from −2.4 to +2.4 radians at both camera heave limits for each size. See tests/wheel.js and tests/logs/wheel.log.
- Inspected the three close-up pairs, both turn views and city/coast comparisons. Before is above after in tests/wheel/wheel-pair-{640,1280,1920}.png. Full frames in tests/wheel/judge-pair-*.png and v142-pair-*.png have before on the left. Judge captures and v1.4.2 baselines were preserved. No remaining S1, S2 or S3 wheel defect found.

| View | Min cluster gap | Min bottom gap | Visual result |
|---|---:|---:|---|
| 640×360 | 2.90 px | 3.13 px | Three separate inserts, unbroken rim, gold centre and readable 65 |
| 1280×720 | 5.79 px | 6.26 px | Leather facets, raised grips and bevel on horn pad visible. All gauges clear in both turns |
| 1920×1080 | 8.69 px | 9.40 px | Rim highlight follows the upper arc. Three spoke edges and hub remain distinct |

- tests/logs/wheel-luminance.txt passed all four comparisons against v1.4.2. City 360p −28.7%, 720p −22.9%, 1080p −25.0%. Coast 720p −27.7%.
- Three separate unseeded runs completed, 117/117 each, zero errors and 25 browser warnings each. See tests/logs/tests-wheel{2,3,4}-{open,console,eval}.log. The first run also recorded 117 PASS lines and zero errors before its wrapper received SIGTERM during the fixed sleep. That raw console is tests/logs/tests-wheel1-console.log. No reset time was reported. For runs 2–4 tests/wheel-suite.sh uses the same Playwright CLI and #test=1 harness, polling the current browser for 117 results instead of waiting 50 seconds. No cases or thresholds changed.
- tests/logs/tests-judge2-eval.log identifies the single failure as “no sticking: drives off the barrier”. Displayed lateral position moved 5.54 to 4.36 m, about 1.18 m against a strict >1.20 m requirement. Speed 22.1 m/s passed >12. The setup uses a generated road and a variable test location. Runs 2–4 moved 1.41, 1.70 and 3.64 m at 22.1, 22.4 and 22.4 m/s. Classified as intermittent under the requested three-run criterion.

### Unverified
The exact failing road seed was not recorded. No fresh hardware, performance, audio or controller assessment in this wheel-only round.

### Residual Risks
The barrier assertion may recur on another road. The wheel occupies less horizontal space to keep its complete rim clear of the cluster. Mr. Tux should judge its apparent size using tests/wheel/city-640.png and tests/wheel/city-1280.png. No push or deployment.

## Element-by-element cockpit checklist (Malek 12 Dec: missing parts + glass must not recur)
| # | Element | Check | Builder proof | Judge |
|---|---|---|---|---|
| C1 | Dash top + cowl | present, continuous, no gap to glass | PASS · tests/wheel/city-1280.png | |
| C2 | A-pillars L/R | present, slim, no clipping into view centre | PASS · tests/wheel/city-640.png | |
| C3 | Windshield glass (full WS area) | glass across whole extent, no missing wedge/void | PASS · tests/audit/rain.png and audit/judge-glassL-1280.png, judge-glassR-1280.png | |
| C4 | Rain drops + wipers on glass | drops sit on glass, both wipers sweep visibly | PASS · tests/audit/rain.png and audit/sweep.png | |
| C5 | Steering wheel rim/spokes/hub | complete, frames gauges, no missing spoke | PASS · tests/wheel/wheel-pair-{640,1280,1920}.png and logs/wheel.log | |
| C6 | Speed cluster (all dials) | all dials present + legible 720p and 640x360 | PASS · tests/wheel/city-640.png and wheel/city-1280.png | |
| C7 | Digital km/h readout | legible 720p and 640x360 | PASS · tests/wheel/wheel-pair-640.png and wheel/wheel-pair-1280.png | |
| C8 | Fuel + temp gauges | present, readable, needle moves | PASS · tests/audit/rain.png vs wheel/city-1280.png | |
| C9 | Warning/indicator lamps | present, state changes visible | PASS · tests/audit/rain.png vs wheel/city-1280.png | |
| C10 | Radio unit + LCD | whole unit visible, station text readable, unclipped | PASS · tests/audit/judge-radio-1280.png and wheel/city-640.png | |
| C11 | Rear-view mirror + stalk + frame | present, live image, usable brightness | PASS · tests/audit/judge-mirror-1280.png | |
| C12 | Courier slip vs mirror | slip fully clear of mirror with active job, all UI sizes | PASS · tests/matrix/*-hud.png and logs/matrix.log | |
| C13 | Bobblehead body/head/spring/mount | all present, spring bends, mount on dash | PASS · tests/audit/judge-bobble-1280.png and logs/tests-wheel4-console.log | |
| C14 | Hood/cowl edge through glass | visible vehicle bodywork, no missing panels | PASS · tests/wheel/coast-1280.png | |
| C15 | Door tops / side glass edges | present at frame edges, no void | PASS · tests/audit/judge-narrow-1280x400.png | |
| C16 | Headliner / roof edge | present top of frame, no gap | PASS · tests/audit/judge-glassTop-1920.png | |
| C17 | Tip box vs gauges | no overlap at 3 sizes x 3 UI modes | PASS · tests/matrix/*-hud.png and logs/resume.log | |
| C18 | Narrow window (e.g. 854x480, 1280x400) | radio + bobble + mirror still in frame | PASS · tests/audit/judge-narrow-*.png | |
| C19 | Cockpit luminance | -20% to -35% vs v1.4.2 same seed/spot (number attached) | PASS · tests/logs/wheel-luminance.txt | |
| C20 | Chase view regression | vehicle complete from chase cam, no new missing parts | PASS · tests/audit/judge-chase-1280.png | |

## UI Size matrix
| Case | 640x360 | 1280x720 | 1920x1080 |
|---|---|---|---|
| Classic (default; --ui=1) | PASS · 640-classic | PASS · 1280-classic | PASS · 1920-classic |
| Revamped (0.75 / 1.0 / 1.5) | PASS · 640-revamped | PASS · 1280-revamped | PASS · 1920-revamped |
| Custom 50% | PASS · 640-0.5 | PASS · 1280-0.5 | PASS · 1920-0.5 |
| Custom 150% | PASS · 640-1.5 | PASS · 1280-1.5 | PASS · 1920-1.5 |
| Custom 200% (Settings usable) | PASS · 640-2 | PASS · 1280-2 | PASS · 1920-2 |
Carried from the accepted UI matrix. See tests/matrix/ for width-mode-settings and width-mode-title, plus width×height-mode-hud.

## Settings behaviour checks (previously judged)
- [x] Fresh save -> Classic, --ui=1 at 1080p
- [x] Migrated v1.4.2 save (no ui keys) -> Classic + 100%
- [x] Revamped -> 1.5 @1080p, 1.0 @720p, 0.75 @360p
- [x] Custom 150% -> 1.5 at any window; Custom 50% -> 0.5
- [x] Slider touch switches mode to Custom live
- [x] Persistence round-trip + export/import carry uiMode/uiCustom
- [x] Bad stored uiMode/uiCustom -> defaults (sanitize)
- [x] Reset to Default -> Classic + 100%, save/cash untouched

## Gates (wheel evidence above supersedes older notes)
- [x] Three fresh runs at 117/117, zero console errors
- [ ] Smoke (load, console, migration): tests/logs/
- [x] Cockpit pairs city + coast vs v1.4.2 backup
- [x] Speed readability pairs 720p + 640x360
- [x] Slip/mirror proof with active job
- [ ] Perf note vs v1.4.2 (SwiftShader same spot)
- [ ] Mr. Tux judge verdict: (pending — no push before this)

## Judge notes (Mr. Tux)
- (pending)

## Round 1 findings
- S1 wheel obscures speed display and lower dials. S2 goal crosses teaching panel at 360p. S3 binnacle backing protrudes above hood. Proof in tests/shots-v143/probe-{640,1280}.png. Rework before judging.

## Round 2 findings
- S1 digital speed clear again. S2 tip over prompt at 640. S3 wheel reads too flat and hub too dark. See tests/shots-v143/review-*.png.

## Round 3 findings
S2 compact panel fade caused 20px horizontal overflow. Selected row and section otherwise in bounds. S3 frozen HUD fixture lacked teaching text. Add longest cargo and station prompt to matrix. Original contact sheet tests/logs/contact.jpg.

## Round 4 findings
S2 map overflow at 1280x720 Custom 150/200 and 1080p Revamped/150/200. Station 40px outside at 720p 200. Pause and dawn height double-compensated. S3 tint diagonal beyond pillars at 1280x400, radar lamps under wheel. Rain pass showed both blades, 0 clear texels. Preserve evidence in tests/logs/audit-round4.log and aux.jpg.

## Round 5 findings
S2 auxiliary screens now fit. Wiper pass reached 1.96 rad with both blades, wet alpha holes 0. S2 transient feed and station prompt could intersect at 360p, race and combo shared a top position. Reserve a stack below mirror. Check chase tip below fuel.

## Interrupted review, 12 Dec 2026

**No builder signoff.** Combined verification exited 143 during the second run. See STATUS.md for resume steps. Judge column reserved for Mr. Tux.

### Verified on intermediate revisions
- C1, C2, C5–C7, C10, C11, C13–C16 visible in tests/shots-v143/cockpit-city-1280x720.png and cockpit-city-640x360.png. Complete wheel below gauges, mirror centered. Radio ray test and spring checks in tests/logs/tests-final1-console.log.
- C3, C4, C8, C9 in tests/audit/rain.png and sweep.png. Both wipers reached 1.96 radians, zero transparent texels in the wet canvas. Low fuel, hot temperature, high beam and heat visible. Recheck all glass edges at final aspect ratios.
- C12, C17, C18 in tests/matrix/*-hud.png and tests/logs/matrix.log. 15 main combinations plus 854x480, 1280x400 and 800x600. All selected settings rows and headers measured, no fixture overlaps on that revision.
- C19 interim 720p city -22.2%, coast -26.2%. C20 tests/audit/play-chase.png and tests/shots-v143/chase-city-1280x720.png. No external car mesh edited.
- Settings and surrounding screens in tests/logs/audit.log. Arrow switched to Custom 105%, Enter wrapped 200% to 50%, Escape closed. Legacy import returned Classic 100%, reimport and reload Custom 50%. Pause, help, simulated dawn, station, atlas bounds checked across 15 cases.

### Unverified
Full matrix after last edits, close-ups and pair inspection, two final suite runs, smoke, matched timing. No real GPU, controller or listening test.

### Residual risks
UI fit limits may make adjacent extreme sizes look alike on short windows. Recheck tip visibility in chase. Keep all builder checklist cells pending until final evidence is in.

## Round 6 — 14:13 EET

### Verified
- Unseeded save and resume restored both road coordinates exactly, including the lateral offset. The earlier test used the seeded replay path which skips writeSave and returns a fresh save from loadSave. See tests/logs/resume.log and tests/audit/unseeded-*.png.
- S2 race + combo + wrapped feed overlapped station prompt by 8px at 360p and 16px at 720p Custom 200%. See tests/logs/resume-before.log and tests/audit/before-stack-640.png. Adjusted notice scale only with prompt shown, plus spacing of the payout. Visually inspected moving-stack.png and stack-640.png after correction. Rechecked all 15 combinations with zero errors, minimum gap 8px above prompt and 3px to tip. The moving check injects race and combo state during a drive. The simultaneous prompt stress check freezes motion.

### Unverified
Standalone bash tests/probe.sh spot exited 143. No timing returned, no reset reported. See STATUS.md. Double suite, smoke, final matrix, pairs, luminance and element signoff remain open.

### Residual Risks
Earlier luminance, suite and C1-C20 evidence predates the centre layout correction. No performance conclusion can be drawn from a partial run. Hold for verification.
