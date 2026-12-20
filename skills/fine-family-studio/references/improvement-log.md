# Improvement Log (research-driven cycles; keep appending, newest last)

## Cycle 1: characters (pixel-art look)
Research: Lospec outlines (outline darker than object and background; selective outlining), color ramps (hue-shift: highlights warmer, shadows cooler/purpler; luminosity first), Innkeep pixel-art tips (contrast, bright face, slight leg bend, angled feet, folds, character-revealing arm poses).
Applied: highlights shift warm yellow, shadows shift cool violet on every part (more color, less muddy gray). Outline already selective and hue-tinted.
Fixed: a NaN in walk physics could leave characters legless if a frame had zero time; now guarded.
Next ideas: chin shadow under heads; fabric fold zones on coats; arm poses per personality; hand shapes.

## Cycle 2: environment
Research: pixel-art backgrounds, sky banding, wet-ground reflections, depth by haze and shadow.
Applied: sky is an 8-step gradient with dithered band edges (no hard split); rain scenes mirror characters on the wet ground (20% opacity); earlier: haze layer, building shadows, window and lamp glow, pavement detail.
Next ideas: puddle ripples, steam from drains, flickering signs at night, passing clouds with shadows, seasonal variants.

## Cycle 3: scene progression
Research: PremiumBeat pacing (match cut frequency to intent; emotional scenes get long shots and few cuts; plan pace early); LongStories (hook in 15-30 s; Freytag five acts mapped to timestamps; scene breaks on location change or rising stakes; sparing pattern interrupts; keep intentional pauses; chapters); Videomaker short films (hook early, start in medias res, show rather than tell, character dilemma first).
Applied: scene slug captions ("EARLIER THAT DAY", "THAT NIGHT"...) that fade in/out for 3.5 s at each scene start; per-scene color grade (a color script: cool for night and dread, warm for memory, red for confrontation).
Rules for scripts: map Freytag acts to timestamps before writing (cold open 0-5%, exposition 5-20%, rising conflict 20-60%, crisis 60-85%, resolution 85-100%); pace is set by scene length, music tempo, character motion and silence, NOT by camera cuts or shake (director's rule); every scene change has a slug caption and a grade.
Next ideas: chapter markers in the description, recurring visual motif per act, a quiet beat before each climax.

Sources: https://lospec.com/articles/pixel-art-outlines-part-2-using-color ; https://lpc.opengameart.org/node/20643 ; https://www.moddb.com/games/innkeep/tutorials/eight-ways-to-improve-your-pixel-art-characters ; https://www.premiumbeat.com/blog/5-film-pacing-secrets/ ; https://longstories.ai/blog/long-form-video-storytelling-guide ; https://www.videomaker.com/videonews/2015/01/5-tips-for-engaging-short-films/

## Cycle 5: facial expressions
Research: simple eye shapes with brows and mouth carrying emotion (Playgama); don't mirror the face, balance whites vs lids (CG Channel); shade instead of outlining under eyes, check at actual size (Moddb).
Applied: one accent effect per face (removed steam from nosebleed/shy/rage, extra blush from pout/heart/nervous, sweat from panic/shock, aura from evil, sparkles from bigbrain); sparkles 4->2, sweat2 3->2, steam 3->2, shockLines 7->5 rays, gloom bars 6->4 and kept above the eyes; the "sharp" brow trait no longer overrides Joy, Love, Sad, Shock and Tired faces (Dot and Tock looked angry while crying or sparkling).
Verified headless (smoke 0 errors, Dot and Inspector contact sheets).
Next ideas: chin shadow, fabric folds, hand shapes per personality, puddle ripples, flickering signs, cloud shadows, quiet beat before climax, chapter markers.

## Cycle 6: puddle ripples
Applied: 7 expanding ground ripples (thin 1 px rings, fading) on street and harbor in rain. Smoke 0 errors.
Next: flickering signs, cloud shadows, chin shadow, coat folds, hand shapes, quiet beat before climax, chapter markers.

## Cycle 7: quiet beat before the climax
Applied: in "The Last Bell" the vignette darkens by +.3 over 30.5-34 s (the hush before the confrontation breaks), released at the scene cut. Smoke 0 errors.
Skipped: flickering signs and cloud shadows (baked into the static background, would need a layered background; logged as a bigger task).
Next: chin shadow, coat folds, hand shapes, chapter markers, layered background.

## Cycle 8: chin shadow
Applied: a darker skin band (20% darker, no outline) on the top of the neck so the head sits on the body with a soft chin shadow. Smoke 0 errors; face crops show no artifacts.
Next: coat folds, hand shapes per personality, chapter markers, layered background (signs, cloud shadows).

## Cycle 9: living background
Applied: night street lamps now flicker (the unused flicker value drives dimming) with a slow glow pulse; daytime street gets a drifting cloud shadow across buildings and ground. Smoke 0 errors.
Next: acting beats (glance before speaking, pause after bad news), coat folds, hand shapes, chapter markers, crowd rows, sound design.

## Cycle 10: live-browser check
Ran the page in real Chromium (1280x720): 60 fps while the Last Bell sequence plays, the Fullscreen / TV button enters fullscreen, 0 console errors.
Decided against automatic gaze shifts toward other characters: the director asked for eyes that do not move or bounce, so eyelines stay a camera and staging job.
Acting-beat guidance (for scripts): glance, then speak; hold a beat after bad news; breathe before a line. Needs the director's animation skills to implement as motion clips.
Next: coat folds, hand shapes, chapter markers, crowd rows, sound design, layered background for signs. Waiting on voice and animation skills.

## Cycle 11: coat creases
Applied: two waist creases on long coats, cardigans, vests and whites (side view draws one), on top of the existing hem and chest folds. Smoke 0 errors; day street render checked.
Next: hand shapes per personality, chapter markers, crowd rows, sound design, sign layer.

## Cycle 12: idle hands per personality
Applied: an optional `hand` field on a character spec sets the resting hand shape (Brick and Warden Tock: fist, Pip: open); everyone else stays relaxed. Scripted gestures (point, fist, open) still override it. Smoke 0 errors; Last Bell frame checked, captions and framing fine.
Next: chapter markers, crowd rows, sound design, sign layer. Waiting on voice and animation skills.

## Cycle 13: America expansion
Applied: 12 new American places (kitchen, living room, bedroom, diner, classroom, supermarket, park, suburb, gas station, office, garage, subway), all with day and night, pre-furnished through LOCLAY. 25 new carried items (mug, lamp, toaster, kettle, remote, keys, pizza, soda, burger, hammer, wrench, clock, laptop, backpack, helmet, flashlight, bat, trophy, cake, pan, microwave, blender, football, radio, grocery bag, donut). 36 floor props (fridge, stove, counter, washer, TV, sofa, armchair, chair, table, coffee table, bed, bookshelf, desk, floor lamp, plant, trash can, mailbox, hydrant, bench, vending machine, shopping cart, lockers, water cooler, piano, dresser, bike, hoop, gas pump, taxi, booth, jukebox, copier, tool chest, school desk, register). Place buttons and a Furniture row in the page. To add more: regI() in the props block, LOCB and LOCLAY for places.
Note: the font has no digits, so signs use letters only.

## Cycle 14: true scale and interaction
Rescaled all 35 props to real size against a 52 px person (lineup checked), set per-item draw scales (ISC), and made everything usable: 13 interaction types across the props (see world-props.md). Fixed a stuck case at the screen edge (plant) with a clamp on the stand position. Tests: prop_audit over all 35 props, hoop arc, car return, UI buttons and canvas click.

## Cycle 15: more places
Added bathroom, library, hospital, airport and bank with day and night, 5 new interactive fixtures and the suitcase. Audit: all 5 finish, nobody stays hidden. Smoke 0 errors. Wrong-sized sign hidden behind the vending machine at the airport fixed.
Next: school bus, restaurant kitchen, hotel lobby, farm, beach, cinema; more small items; sound design; voices.

## Cycle 16: depth, realism, turning wheels
Director feedback: flat, no depth, wheels do not move. Applied: silhouette cast shadows, wall shadows, glossy-floor reflections, room depth pass, spinning wheels with tread, pedals, bounce and dust. Verified: rooms rendered, wheel angle changes frame to frame, 60 fps, interactions still finish, smoke 0 errors.
Next ideas: window light shafts at night lamps, per-character wheel legs on the bike, water and mirror reflections in the bathroom, door and drawer animations, more places.

## Cycle 17: night lighting
Applied: night rooms get a cool dark base, three warm ceiling light pools (screen blend) with floor spill, floor lamps lit by default at night with a soft radial glow on wall and floor, and a warm grade over night interiors in sequences. Smoke 0 errors; night kitchen, living room, library and hospital rendered.
Next: rider legs pedaling on the bike, door and drawer animations, bathroom mirror and water reflections, shadows tinted by room light colour, more places.

## Cycle 18: how clothes interact
Checked idle, sit, cheer and storm for coat, dress, cardigan and chef whites. Found: one slow sway only, hems hung straight when seated, no reaction to jumping, raised arms or wind. Applied: spring cloth with overshoot, vertical lag, sit splay, arm lift, outdoor wind. Verified in renders; smoke 0 errors.
Next: hat and hood lag on jumps, scarf and tie flutter, sleeves bunching at the elbow, hair sway, bike rider legs.

## Cycle 19 - hats, hair, scarf (V41)
- Hats ride the head with a lag offset (HLX/HLY in HP): hop velocity (P.cy) drops the hat on jumps, cloth sway shifts it sideways. Reset before the cane/baton.
- Bun sways with cloth spring and drops slightly on jumps. Scarf tail is now two segments with wind flutter.
- Still open: hood lag, tie flutter, sleeve bunching, rider legs.

## Cycle 20 - scene light, glow, pedaling, hood (V42)
- sceneLight(): characters take the place's light (night street cool blue, night rooms warm lamp, storm grey, diner/garage warm, hospital/office cool). Mood tints still win.
- Soft glow pass in compose (quarter-size blur, screen blend; .3 at night, .06 by day). "Glow" button toggles (window.BLOOM).
- Bike ride: I.pedal drives feet in a crank circle. Hood lags like hats.

## Cycle: motion and swing (skills: action-choreography-reference, 2d-character-rig-animation, secondary-action-mastery)
- Problem: swords stayed upright and slid; there was no wind-up, arc or follow-through; talkers stood still.
- Added to the page: weapon angle spring and smear, strikeP/blockP, talk gestures, idle breathing and weight shift, a bigger walk swing, crisper arrivals, run exits.
- Test fixes: Pip runs off; Dot lands before her line; Brick and Dot no longer share a spot at night; the short's limiter is set to 0.56 so AAC can't clip.

## Cycle: character rendering (references: Lospec, Pixnote, itch.io sel-out, ModDB; skills: pixel-art, pixel-art-professional)
- Problem: edge-only (pillow-like) shading, so big areas looked flat; weak hue shift; dark characters vanished at night; weapons were smoothed at 0.75 scale and rotated with interpolation (two pixel sizes, blur).
- Applied: form-shadow band, stronger hue-shifted ramps, night rim light, weapons redrawn at native size, rotation snapped to 16 steps with nearest-neighbour.

## Cycle: finish not-done (watch/listen review + character polish)
- Found: in-scene quick zooms on focus change, camera chasing exits, lightning over lines, clash SFX 0.2–0.26 s off strike contact, bed masking quiet lines.
- Applied: master angle per scene with slow easing, `_leave` excluded, lightning waits for silence, strikes retimed, voice bus with ducking. Eyes, hair sheen, Inspector's hat and Gramps's palette polished.
- Tested: camera audit 0 errors (edgeClip 5%), stage audit 0, over-4 0, speaker off-screen 0, voice/bed ≥ 6.9 dB every line, test -14.5 LUFS / -1.3 dBTP, short -14.2 LUFS / -1.3 dBTP.
- Next: proportion and outfit variants per character (needs director sign-off on the designs).

## Cycle: faces + essential moveset
- References: chibi face guides (eyes carry the emotion, joy = closed arcs, worry = brows raised in the middle); pixel animation frame counts (run 6–8, attack 4–9 with a brief hit frame, jump = crouch/rise/apex/fall/land); combat-design frame data and hit-stop tiers (read, not installed: mostly game-input systems).
- Applied: mood eye shapes, rounded eyes, mouth placement, cheeks; key-pose move library (15 moves plus a 4-direction walk and run), shoulder-relative hand targets, a hit-frame limb stretch, smear trails, feet that follow a jump.
- Found and fixed: in 3/4 view the near arm cannot reach past the body (strikes moved to side view); fixed-pixel hand targets were out of reach for small characters (now in arm lengths); jump stretched the legs (feet now rise with the hop).
- Next: fall and get up (body rotation), blocks without a weapon, director feedback.
- Added block, fall, get up, climb (with a ladder prop) and victory. These needed a whole-body rotation (22.5° steps, re-grounded) and an arm-in-front-of-head option. Fixed: mood fields became NaN when only one key set them.
- Added carry (with a drawn box), push and pull (with a crate prop), crawl and sit (bench). Fixed: hRel was blended into NaN when only one key set it.
- Cycle: master prompt updated with the 1v1 fight rules (contact solver, hit-weight table, impact audio).

## Cycle: pre-publish audit (portability, stale text, missing moves)
- Portability: cap.js, moves_cap.js and fight_cap.js find the engine at ../assets/fine_family_pixel.html (override with FF_PAGE). fight_audio.py and short_mix.py fall back to the bundled CC0 sounds in assets/sfx (override with FF_SFX). The skill now runs from any folder on a fresh machine.
- Bundled sound: 11 CC0 files (about 600 KB) plus assets/sfx/CREDITS.md. Attribution-licensed sounds are left out.
- Stale text fixed: the SKILL.md "Pending" note became a "Status" section; the master prompt no longer waits for animation skills; the "not yet available" row lists only what is still missing (Rivet the dog, hug, debate).
- Contradictions fixed: no push-in during an exchange (animation-craft); hit-stop numbers marked as 60 fps vs the studio's 30 fps; fight gates added to quality-gates.md.
- New moves: pickup, throw (underhand heave, so the big head never hides the box), opendoor. New props: parcel, door and dooropen (crate and ladder also registered in the library).
- Next ideas: Rivet the dog, the hug and debate duo scenes, a doors-in-buildings hook so street doors can open, and a weapon variant of the contact solver (blade tip).

## Cycle: fast-paced delivery (reference: a fast anime-style fight video, technique only)
- New choreography file `tools/fight_choreo.js`: exchanges generate the contact times and defender reactions from hit keys and move speed (row field 6 = speed).
- New in fight_cap.js: `dash` rows with afterimages, `clash` events (both pushed apart), launch knockback with an arc, a 4-frame impact sequence on hero hits, a slow-motion ramp (`SLOW`) with output length kept at exactly 900 frames.
- Contact solver cap raised to 40 px (flurry knockback pushes a target 30+ px). Result: 24 strikes, all within 2.4 px on the final render.
- Audio: 160 bpm bed, clash layer, reversed-whoosh riser through the slow-mo.

## Cycle: fight camera (director approved angle changes in fights)
- Research (web): impact frames as high-contrast silhouettes and angle changes for kinetic punch (Ufotable / MAPPA write-ups); super-move cut-ins and finish zoom gated to critical moments (fighting games); tracking shots that follow strikes, low/high angles for power shifts, floor-level shots for knockdowns (live-action fight coverage).
- Built: camUpdate override driven by the `CAM` shot list (wide, two, track, face, floor, hero), a dimmed-background cut-in, and a punch-in during hit-stop that re-renders frozen frames at dt=0, so every frame stays pixel-crisp.
- Bugs found and fixed: the punch-in compounded into an extreme close-up (now applied on top of a separate base camera); a cut-in timed during a dash lost the face; the victory framing clipped the hat.


## Cycle: acrobatic and close-range moves
- Added dive, roll, tackle, flykick, sweep, knee, elbow, headbutt, backflip, slide to MOVES. Checked on sheets for Fine and Brick, and in a 12.6 s demo with three body types.
- Registered the six strikes with the fight choreographer and capture (contact solver, swish audio).
- Next ideas: grab/throw pair (two-body clinch), wall kick-off, ground pound, a receiver "tackled" reaction that falls with the attacker.

## Cycle: grab and throw, wall kick, tackle fall
- New moves grab/thrown, tacklefall/tackled, wallkick and a wall prop; Choreo helpers grabThrow, tackleFall, wallKick; END/FLIP so travel carries into the next row.
- Found and fixed: rotation pivots on the feet, so the thrown body, roll, backflip and dive jumped sideways when upside down. dx keys now follow the body centre.
- Solver: grapple contacts measured only up to contact (prone body was read as reach). Throw/tackle distances set from measured grips (46 px bodies).
- fight_cap FRAMES option; fight_audio beat bed follows the video length.
- Checked in a 14 s demo (fight_grapple_demo.mp4): contacts 0.8 / 0.3 / 0.6 px.

## Cycle: abilities
- Page effects layer (abBack/abFront) driven by move keys; 11 ability moves; checked on three body types in the move reel.
- Fight: helpers for laser, blast, ground pound, flight, teleport, turn; ranged events skip the contact solver; knockback now follows the attacker's actual facing (fighters can swap sides); slam hit-stop was being dropped (fired events lost the tag) — fixed.
- Sounds: teleport (Freesound 172207, CC0); zap and charge made with earshot (Openverse throttled; swap for real recordings when available).
- Next ideas: telekinesis (lift a prop and throw it), ice/fire breath, clone split, beam clash (two beams meeting), flying combat (strikes while airborne).

## Cycle: telekinesis, breath, clones, beam clash
- Effects layer 2 (abBack2/abFront2) and 7 moves; beam clash point moves with the power keys and flares where the beams meet.
- Helpers and a 15 s demo (fight_powers_demo.mp4). Sounds: fire, ice made with earshot; beam clash = boom + zap with the music ducked.
- Lesson: knockback piles up until the fighter's next walk row, so give a `go` row before a second knockdown or they slide off screen.
- Next ideas: lift the opponent with telekinesis, beam clash with a slow-mo push, fire breath lighting props, clones with their own poses.

## Cycle: telekinetic lift, slow-mo beam struggle, burning props
- New two-body lift/slam, 3.6 s struggle variant with the slow-motion window set by the helper, props that burn/freeze from breath (abIgnite/abProps).
- Demo fight_powers2_demo.mp4 (17 s): freeze → burn props, lift and slam, slow-motion struggle with push-in.
- Next ideas: beams/blasts igniting props, burning props hurting a fighter who stands in them, telekinesis throwing a burning crate.

## Cycle: ignition and fire damage
- Laser/beam/blast impacts light flammable props; fighters touching a burning prop catch fire (3 s); new `hotfoot` move and `C.burn`; telekinesis lifts the real nearest prop (burning first) and a burning throw sets the foe alight.
- Fixes found while testing: the scene's coffee cup and newspaper stand caught fire (only real-scale props are flammable now); telekinesis must only take props, or old demos lift a coffee cup.
- Demo fight_fire_demo.mp4 (13 s): laser on a shield lights a parcel, a blast launches Tock into a crate that bursts into flame, he hops out burning, lifts the burning crate and hurls it, Fine catches fire.
- Next ideas: fire spreading between touching props, a fire extinguisher/water prop, scorch marks left on the ground.

## Cycle: fire spreading, extinguisher, scorch
- Fire spreads prop to prop; new `extinguish` move douses props and fighters (char, steam, drips, 10 s wet); soot marks stay on the pavement.
- SFX: water.wav (earshot hose/spray) and steam.wav (earshot water/sizzle), both generated; swap for real recordings when Openverse is back.
- Fix found while testing: scorch hidden under the prop that made it; drawn wider than the prop now.
- Demo fight_fire2_demo.mp4 (10 s): blast lights a crate behind Tock, fire runs crate → parcel → crate, Tock hops out burning, Fine douses him and the row.
- Next ideas: smoke drifting across the scene, a water puddle that makes fighters slip, sprinklers.

## Cycle: smoke, puddles, sprinklers
- Drifting smoke from burnt spots; extinguisher/sprinkler puddles with splashes and a `slip` move; sprinkler heads (`C.sprinkler`) that douse fire and fighters; fire breath now sets a fighter alight.
- Fixes found while testing: fire breath lit the newspaper stand at the breather's own feet (now only flammable props in front of the mouth) and relit a soaked crate (wet props now resist breath too).
- Demo fight_fire3_demo.mp4 (14 s): breath lights crate and parcel, smoke drifts, Fine douses them and Tock, Tock charges through the puddle and slips, his next breath sets Fine alight and the sprinkler puts him out.
- Next ideas: a fire alarm bell with the sprinkler, wet footprints, heat shimmer above fire.

## Cycle: fire alarm, footprints, heat shimmer
- Alarm bell box with strobe tied to sprinklers; wet footprints after puddles; heat shimmer over fire. alarm.wav built with an earshot recipe (64 rapid bell strikes; its plain "alarm" pick was a marimba note).
- Fixes found while testing: footprints were time-limited, so none appeared after a slip and get-up (now counted by steps); they sat on the feet line, hidden by props and shoes (moved 2 px forward); the capture log now carries an event's tag value (alarm length).
- Demo fight_alarm_demo.mp4 (14 s): the fire demo with the alarm ringing before the sprinkler, prints from the puddle and shimmer over the burning props.
- Next ideas: firefighters NPC arriving, a hydrant, rain putting fires out.

## Cycle: firefighters, hydrant, rain
- Two firefighter NPCs, hydrant prop with hose coupling and a long stream, rain that fights fire; fight_cap can now drive extra characters (EXTRA) and timed rain (RAIN). rain.wav from earshot (rain/street, seamless loop).
- Fixes found while testing: the stream reached Fine (shortened to ~115 px), the hydrant hid behind the second firefighter (moved in front).
- Demo fight_firefighters_demo.mp4 (13 s): breath lights crate and parcel, firefighters run in, couple the hose and blast it out (Tock soaked), rain starts and puts Fine's flames out.
- Next ideas: a fire truck with flashing lights, firefighters carrying someone out, a burst hydrant geyser.

## Cycle: fire truck, carry rescue, burst hydrant
- Added truck (lights, siren), fireman's carry, hydrant geyser; demo fight_demo_rescue.js.
- Fixed: lifted lying bodies drifted ~30-40 px sideways (hop is body-space, rotated). New `lift` key applied post-rotation.
- Fixed: geyser hidden behind the newspaper stand; now wider and drawn in the front layer, hydrant moved clear of the stand.
- Next ideas: ambulance/stretcher, ladder climb from the truck, crowd cheering NPCs.

## Cycle: ambulance, stretcher, ladder climb
- Added ambulance (side door, lights, leave), wheeled stretcher rescue with two paramedic NPCs, ground ladder taken off the truck and climbed; hide-at-time for any character; wide shot locked on a world x.
- Fixed: stretcher roll length now follows the real distance (long roll move cut by the loading time) so the stretcher stops at the door; firefighter left in a climbing pose after the descent now turns and idles.
- Next ideas: aerial turntable ladder, crowd of cheering NPCs, police car with the cuffing of Tock.

## Cycle: police car, handcuffs, cheering crowd
- Added police car, arrest (cuff/cuffed with drawn cuffs), perp walk into the car, cheering/clapping crowd, two officer NPCs; earshot cuffs (ratchet) and crowd cheer sounds.
- Fixed: crowd packed too tight (merged silhouettes) -> ~25 px spacing; second officer used as crowd control so the perp-walk path stays clear.
- Next ideas: news van and reporter, confetti, Tock escaping from the car (Part 2 hook).

## Improvement pass after the 100 cycles (director: "go until 8, skip the voices", better audio)
1. Depth lanes (back/main/front rows, `C.lane`, `LANES`); the skater now carves behind people via the back lane.
2. Hands: spread finger-tips on open hands, knuckle line on fists, new `grip` for held cups/tools; skater balance arms low and open.
3. Prop contrast rule + `tools/contrast_audit.py` (brightness 1.6 or colour dE 25); cafe cup outlined.
4. Shop-window reflection masked to real glass pixels (doorways cut out), no more ghost on the door.
6. Audio master: -14 LUFS / <= -1.5 dBTP measured on the MP4; buses, overlap control, sidechain ducking, real-music plan (`MUSIC`).
7. Shot types `single` and `insert`; capture warns on shots under 10 s; showcase re-cut wide / single / wide.
8. `motion_check.py` (teleport, jitter, pop-in), `visual_diff.py` (baseline compare), `regress.sh` runs both per demo.
   First catch: ambulance demo - the firefighter was shuffled aside by the vehicle "parting" rule for a truck already
   parked at the start, then snapped back 12 px; parting now skips vehicles present when the scene opens.
Sourcing real music and power SFX: Openverse anonymous search quota exhausted (10/day, shared); resumes at the reset.
Power-sound layering reference: `references/power-sound-design.md`.

- Regression fixes after the pass: holdDoor, meet, cross and tip measured walk time after `o.go` had already moved the walker (distance 0), so walkers dashed 40-75 px in half a second; now timed before the move at WS() speed. The door holder walks into the doorway before `enter` (was a 16 px snap). motion_check exempts car/truck door exits ('door' event) and carried bodies ('carried' event from C.carry). Grapple's visual change is the contact solver re-fitting to the new hand shapes.

## One Turn Phase 2 assets (Krell, watch, Keepers, sky)
- New: Sovereign Krell (SPECS.krl, crown-helm, armour, Dominion Gauntlet), pocket watch (hand, vest chain, 4x insert), gold adaptation ring, adapted hits, Keepers (kp1-4) with lantern beams and scrap, sky crack + light stairs with a stair walk.
- Fixes found in look tests: gauntlet at the chin read as a pipe (now a forearm bracer); the watch hid under the sleeve (drawn after it); a shimmer layer made the CLICK sound like a record scratch (removed, music drops out under the click); stairs drawn behind the walker made him float (stairs now in front); Keeper punches must not use 'hit' events (the contact solver and camera punch-in assume ins vs vil) - use 'kphit'; a sped-up hum gave true-peak overs.
- motion_check: 'appear' events exempt pop-in and the first 6 frames of the fade-in.

## Rounds 9-11 (One Turn, 19-20 Dec): key poses, melee spacing, skid spray
- **Key poses, not more frames:** stay at 30 fps (pixel art reads harder on held poses; 60 fps looks floaty and doubles render
  cost; never interpolate frames). Engine `kpPass` (page, before `moveP`): every strike with a contact key (hk >= 55) gets an
  anticipation HOLD halfway from windup to contact (coil held, then a shorter snap) and a weight SETTLE pose after the
  follow-through. Contact key times are untouched, so `fight_choreo` HK and hit sounds stay on the frame. `window.KEYPOSE=false` turns it off.
- **Melee spacing:** in an all-at-once battle give each fight its own third of the 240 px street (sc17: Gramps vs Keeper 4 left,
  Brick vs Keepers 1-3 middle, Fine vs Krell right); bystander Keepers go to the back lane AWAY from the duel, or they cover it in
  a tracking shot.
- **Skid spray (fight_cap):** a non-airborne shove of 7 px or more puts two `dustAt` puffs at the feet once (spray when wet).
- **motion_check `--fight`:** non-lead characters may move 12 px a frame in fight scenes (blocked-hit shoves); render.sh passes
  `--fight` when the scene has strikes.
- **Keeper scrap:** 18 parts (flickering lantern head, tumbling limbs, plates, bolts) land, bounce once and rest; sparks, smoke column.
- **R12 trade:** `C.trade(firstContact,[[attacker,move,res,g],...],{gap=.418,spd=1.3})` alternates blows on the fight score's beat;
  snap the first contact with `sc.on(o,'punch')+L.lead('punch')`. Use g1 hits, blocks, weaves and parries inside a trade (no hit-stop,
  no impact frame, so it stays fast and flash-safe) and end it with one g2 blow. In a scene that mixes raw scene times and
  `sc.on` output times, convert with `O=x=>x+sc.F(x)/30` so beat-snapped moves do not land on top of raw-timed casts.
- **Ranged res 'dodge' / 'flip':** any ranged power (laser, blast, ground pound, telekinesis) can be side-stepped or backflipped;
  `groundPound` takes `res`.
- **R13 trade with any pair:** a trade row takes a 5th field, the receiver: `[attacker,move,res,g,to]`, so Keepers, Brick and
  Gramps can trade too (`other()` only pairs ins/vil). `groundPound(t,a,{res,to,g,reach})` aims the shockwave at any receiver
  within `reach` px. Air lasers with `res:'dodge'` give a two-shot strafe: the first is side-stepped, the second tags.
- **R14 review fixes:** `stairWalk()` puts the sky stairs in front only during a STAIRWALK (fight_cap exposes `window.STAIRWALK`);
  VPROJ projects above head height (GY-106); the KFUSED beam is a braid (two strands round a white core, glow, travelling pulse);
  SMASH breaches use a per-cell break radius `R*(.72+.5*cl.sh)` plus a soot falloff; `LAMPS` entries can be `[x,h]` for a shorter post.
  Check a reviewer's claims on the real frames first: map clip time to film time from the quoted lines (several of the "ASR errors"
  were the reviewer's own speech recognition).
- **R15 pauses + review proposals:** voice hitches are trimmed in the voice file itself (`silencedetect -38 dB, d .35`, keep 0.2 s,
  10 ms crossfade), then Rhubarb is re-run for that line. Conversation gaps close by moving the next line in `STARTS` when the
  scene has room, or with a hand cut listed in `cutplan.js` (R15 list; touching cuts merge) when acting fills the rest of the scene.
  Run `part1_audio_cues.py` before AND after `cutplan.js`: the cut plan reads the talk spans from the cue file.
  Engine: `BREATHE:[ids]` gives a slower, deeper idle breath; Mina's held surprise is a small "o" after a 0.45 s gasp
  (her `wide` cap 0.25 s); Keeper idle routines are 2.6 s apart per unit with their own servo tick rate; `STARS.waves:n` brings the
  sky of lights in n density waves with slight parallax. Huddles: keep 2-4 px between silhouettes (about 26 px between centres
  for adults, more next to Brick).
- **R15 overlook (ruined city):** every skyline row stands on a solid mass down to the ground (no sky under far buildings), and a
  broken-roof bite shows the row behind, not the sky. Burning mode (`OVERLOOK` without `calm`): smoke-pall sky over a fire-lit
  horizon, a fire glow behind each row, near rows almost black, a few towers leaning on their corner, tapered flickering flames with
  a glow, darker smoke, embers rising. The calm dawn view (sc21) is unchanged apart from the grounding.

## R16: dialogue overlap scan
- Scan every DLG cue pair (start + file length) for gaps <0.1 s (overlap) and >3 s (dead air outside fights); move the later line or hand-cut in cutplan.js. Same-speaker run-ons count too.
- Crowd lineups: keep ≥25 px between character x positions so props/arms don't cross a neighbour.

## R17: acting and texture pass (five upgrades)
- Listeners face the speaker: fight_cap `TALKER(t,e)` - an idle or seated character turns to whoever has a talk event running (within 150 px, held .6 s after the line, each listener 3-8 frames late). A fighter squared up to a visible opponent (<90 px) keeps facing them. 'look' events still win.
- Talk gestures: lib.js picks the stressed syllables of every line from the Rhubarb cues (longest open-vowel shapes D/C/E, one per ~4 s of speech) and writes `GEST [t,id,kind]`; the kind comes from the words (question = palms-up shrug, you/look/there = point, ! = beat, else open hand). fight_cap `GESTURE` blends the hand in/out over 1.1 s, side view while standing (a forward hand foreshortens to nothing in 3/4), smaller and lower when sad, a fist chop when angry, an open hand instead of a point when a listener stands within 36 px.
- Knockdown aftermath: every fall gets a settling dust cloud (`SETTLE`, pale mist on wet streets); a soft-hat wearer who gets up in the same scene loses the hat (it tumbles past the head, rocks onto its brim, rim-lit) and it rises back onto the head during the get-up. Body lies ~50 px behind the next row's x after a 'fall'.
- Rain on people (`abRainTouch`): 2-px splashes off the crown (face centre -17 px) and shoulders (+15 px), a drip from hat brims, a faint crown sheen; skipped under an open umbrella; drawn on the person's own depth-of-field layer (`window._isF`).
- Match cuts: a walk-out ending a scene is trimmed to .5 s (cutplan `MTAIL`) and the next scene starts its walk-in on frame 0 (sc03->04, sc04->05, sc17 opens in stride). cutplan now slides any cut that would leave a picture sliver under 0.6 s back onto the previous cut.

## R18: listener nods, readable knocked hat
- `NODALONG`: a listener (standing or seated) nods twice, small, .3 s after the speaker's gesture starts; one listener in three stays still so the group never moves as one.
- Knocked-off hat: brighter rim (.8) and a splash/dust puff where it lands, so the eye finds it on a dark wet street.
- Tried and dropped: gestures in 3/4 view with a lifted hand (reads as scratching the neck); the side-view turn from R17 stays.
- Skill search "manage all models": nothing worth installing (router skills <200 installs; azure-aigateway is Azure-only). The installed omni-models / cli-models / omni-combos-routing skills cover model catalog, aliases and routing.
