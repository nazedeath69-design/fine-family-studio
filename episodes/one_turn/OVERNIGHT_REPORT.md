# Overnight report: "One Turn", Part 1

The director asked (18 Dec, evening) to keep working overnight, resume after usage limits, gate every phase on a clean check
(errors, missing, wrong or out of place), and report everything in the morning. Newest entries at the bottom of each section.

## Status
| Step | State |
|---|---|
| Phase 3: voices re-recorded with the human-sounding engine | done, checked, committed (93664e9) |
| Phase 3 gate check | done: 5 problems found and fixed (below) |
| Phase 2 picture: all 21 scenes built and rendered (23 clips) | done, every scene gated (motion check + contact sheet) |
| Phase 4: effects | done: audit only, nothing added (below) |
| Phase 5: alignment | done: `part1_full.mp4` (1080p, 18:23) and `part1_review_720p.mp4` |

## Phase 3 gate: what the check found and what was fixed
1. **Line 17 (Pip) was missing its first word "But".** Re-performed (take 1); now word-perfect.
2. **Three garbled one-word lines.** "Alone!" (Pip, line 7) came out as "WOWN", "Help?" (Krell, line 73) as "Yelp", and line 20 (Mina, "Backwards") had an ad-libbed yell before it. The voice engine now says a lone word twice and keeps the first saying, and trims stray sounds before and after the scripted words. All three are now clean.
3. **The take check was too strict.** Spelling differences ("30" for thirty, "Mmm" for Mm) caused 67 pointless retakes. The check now treats numbers and humming fillers as the same word.
4. **18 sound effects were computer-generated, against the "real recordings only" rule.** Thunder, paper, door, crumbs, metal clang, page flutter, gate creak, coin, steam, coat thump, HUD scan, salt-shaker clink, glass smash, broom, fire, ice and lightning were all made by a sound generator in earlier test runs. All were replaced with real CC0 / CC BY recordings from Openverse. Each was checked by the listening tool, and all are credited in `skills/fine-family-studio/assets/sfx/CREDITS.md`. One download, a flamethrower, scored as likely synthesized, so it was rejected and a real fire whoosh is used instead.
5. **Timing.** Some new takes run longer than the old ones, so 12 lines start later, by 0.07 to 2.08 s (the largest moves are lines 50 to 55 in the scene 12 plan). No line overlaps another now.

Final Phase 3 numbers: the MP3 measures -14.5 LUFS with a -2.2 dBTP peak, and the review video -14.2 LUFS with -1.9 dBTP. Dialogue sits a median 10 dB above the beds.

## Things that need your decision or ears
- Listen to `voice_AB_example.mp3` and the new `part1_audio_mix_review.mp4`. I can't hear, so whether the voices sound human is your call. The engine verifies every word, but it can't judge the acting.
- Whisper hears "Otto" as "Auto" and "And Mina" as "Amina". This is probably only a speech-to-text spelling, but please listen to line 11 ("Otto. It's sunny.") and line 51.
- Loudness range is only 2.8 LU. I left it alone; there's an option to widen it in the Phase 4 notes below.
- The new voices carry Resemble AI's inaudible Perth watermark, which marks the speech as AI-made.

## Log
- **Scenes 1-4 rendered** (picture only, scenes/out/sc01-04.mp4, 22 + 10 + 88 + 74 s); the motion check is OK on all four and the contact sheets look right.
  - Fixed on the way: the scene helper's opening idle pose used each character's *final* x (Fine slid across the frame in scene 4), and a scene with no events crashed the renderer. Both are fixed in scenes/lib.js.
  - **Director's decision needed, scene 4.1:** the engine can't show a carried sofa (or any big carried prop), so Brick's lamppost/sofa gag currently plays as Brick alone looking embarrassed on "Sorry. Sorry." The options are adding a big-prop carry to the engine or rewriting the gag.
- **Scenes 5-21 written** (scene 8 is three clips: 08a, 08m = the memory, 08b). Fight contacts in scenes 9, 14 and 18 are timed to the mix's existing hit sounds; the scene helper shifts them earlier by the hit-stop frames so they land on the sound (self-checked).
  - Fixed: 'chat' is a two-person activity, not a move, and crashed scene 5. render.sh now skips a failed scene instead of stopping the batch.
  - Fixed: the gravity wave can only target fighters, so the Guard's float (5.4) uses the gravity lift instead.
  - Fixed: the memory (8.2) rendered as a classroom; it is now the family living room.
  - Scene 7: the motion check flags 3 frames at 21.5 s. That is Fine's intended dash, which the checker only exempts in fight mode.
  - Simplifications to review:
    - Smoke weather is not used in scenes 8-9.
    - Soup and bowls are not on the table (12.1); Brick holds a mug.
    - No "climbs out the window" (13.1); Pip walks out the right side.
    - Krell walks off right instead of climbing the light stairs (19.3); the crack closes behind him.
    - No slow-motion ramp on the hero punch (18): SLOW would shift every later line out of sync.
- Fixed: rain weather made every extra open an umbrella, and in scenes 12 and 13 it rained *inside* the kitchen and bedroom.
  - Indoor scenes no longer use rain.
  - New renderer option NOUMB, on by default in the scene helper: the cast never opens umbrellas. Bystanders could still opt in.
- Fixed: my own wait-for-render loop deadlocked (it matched its own command line) and cost about 15 minutes; the batch now runs directly.

### Phase 4: effects audit
No effects added beyond what the story earns. Every effect is in-engine and fires only on its beat:
- Gold adaptation ring on each CLICK (1, 8b, 9 ×2, 18).
- Hit-stop and impact flash on the three hero hits only: the helm hook (9), the pillar pin (14) and the gauntlet punch (18).
- Bell sound ring (17).
- Mina's camera flash on the visor (17).
- Gauntlet shatter with scattering gems (18).
- Visor projection (19).
- Sky crack and stairs (5).
- Constellation (21).
- Memory vignette (8m).

There is no screen shake anywhere, and no added flash or shockwave on ordinary hits.
**Option for the director:** the mix's loudness range is 2.8 LU (flat but normal for dialogue-led YouTube). Lowering the bus compressor in episode_mix.py from 3:1 to about 1.6:1 would widen it to roughly 4–5 LU, so fights hit harder against the quiet scenes. I haven't changed it because it alters the approved sound.
- Fixed in scenes 15, 16 and 21 after the contact-sheet check:
  - Pip vanished after his fall in 15 (a slip move carried him off-screen); now he stumbles and falls in place.
  - The low roof moved inward so Pip lands in frame.
  - The Keeper now faces Pip with the lantern, then leaves before the quiet beat.
  - Fine's kneel holds for the whole scene.
  - Scene 16 continues from those positions.
  - In 21 the six were bunched (Mina and Pip hidden behind Fine); they're now spread out.
- Scene 9: the motion check flags 4 frames at 22.5 s, the frost hit's knockback. Scenes 15 and 17 have flags on the intended dashes (Fine's dive, Brick's charge). All other scenes are clean.

### Phase 5: alignment
- **Gate passed.** All 23 clips are present, and each is exactly its Shot List length (frame count checked). Picture plus the 4 s title card is 1103.00 s; the mix is 1103.04 s.
- Export loudness is -14.5 LUFS, true peak -2.0 dBTP.
- **Lip sync.** Every line's talking mouth starts on its voice file's start time from the cue list. Inside fights the scene helper moves each line earlier by the hit-stop frames before it, so lines don't drift after a hit.
- **Hits measured on the finished file.** The impact flashes land within 1 frame of the cue times:
  - helm hook 7:07.6
  - pillar pin 13:20.0
  - gauntlet punch 16:30.1

  The hit sounds' sharpest onsets come 70-180 ms *before* the flashes, because each recording's attack sits before its impact.
  **Please check these three with headphones.** If the sound feels early, I can slide those three SFX cues later by that amount.
- Files: the 1080p master is not in git or the zip (217 MB); rebuild it with `scenes/render.sh` and `scenes/assemble.sh`. The 720p review copy (92 MB) is in the episode folder.

## Morning checklist (watch `part1_review_720p.mp4` with headphones)
1. 0:00-0:32: the cold open and the bridge into "That morning."
2. 2:13: Brick's "Sorry. Sorry." **This needs your decision:** the sofa gag can't be shown yet (no big-prop carry in the engine).
3. 7:07, 13:20, 16:30: the three hero hits. Does the sound land on the punch?
4. 13:34 onward (scene 15): the fall and "Pip. Look at me." I re-blocked this overnight.
5. 18:01: the sky of lights is subtle (the street set has only a thin strip of sky). Options: a night sky, or leave it for Part 2's opening.
6. The simplifications listed in the Log above (smoke, soup, window climb, Krell's exit up the stairs, no slow motion on the last punch).
7. Optional: widen the loudness range (Phase 4 notes).

## Round 3 (1.5-storey street, Krell wrecks the city, fights, cooking, subtitles, Krell theme)

**Changes**
- Street: realistic 1.5-storey shops (70 px doors, awnings, signs, display windows, first-floor windows), with alleys between buildings so sky and the far city show through.
- Scene 5: Krell turns and blasts three buildings, then cracks the road (crater). Only the walls break; no building falls down.
- The city stays in ruins after that: the same holes, fire and crater appear in every later scene (scenes 1 and 6-19 burning; 20-21 smouldering).
- Scene 6 opens on a smoky daytime overlook of the ruined city; scene 21 ends on the calm overlook under the stars.
- Fights: weaves, parries, a punch catch (scene 7), a throw into a wall that breaks (scene 9) and a parry in the hall (scene 14). Every scene now has its own camera plan (wide, two-shot, low angle, push-in, tracking, singles). No shake.
- Cooking: Mina stirs at the stove in scene 3.
- Subtitles: `part1_subtitles.srt` (80 lines). They are burned into `part1_review_720p.mp4`.
- Krell theme: replaced with "Epic Dark Fantasy" by Daniel Prellball (CC0). It plays at 3:54, 9:18, 12:29 and 14:22.
- Correction to the earlier hit-sync note: the hero-hit sounds already land on the contact frames, so no shift was needed.

**Depth decision**: 2.5D was left off. The street is flat, and sky shows only through the alleys.

**Checks**
- Stills checked for scenes 3, 5, 6, 7, 9, 14 and 21.
- Character snapping fixed in scenes 9 and 14. The slides that remain are deliberate (lunge, clash slide, flight into the wall).
- Every new sound effect sits at least 3 dB under the voices.
- Mix: -14.3 LUFS, peak -1.9 dBTP.
- Assemble gate: OK.
- Overlook zoom bug: fixed, and scenes 6 and 21 re-rendered.

## Round 4 (sofa gag, cooking, wider sound, upload package)

**Changes**
- Scene 4: new street-lamp prop; Brick's sofa now hits it on "Sorry. Sorry." (2:13).
- Scene 3: Mina's pan sits on the hob (it was at face height).
- Final punch (16:30): the slow-motion ramp was already in place and in sync; the earlier "no slow motion" note was out of date.
- Mix: bus compressor off (ratio 1.0). Loudness range 3.6 → 5.1 LU, so fights hit harder against quiet scenes. -14.6 LUFS, peak -2.1 dBTP.
- Upload package: `part1_packaging.md` (6 title options, 3 thumbnail concepts, description with chapters and all 16 CC BY credits, pinned comment, end-screen line) and `part1_thumbnail.jpg`.

**Checks**
- Krell theme realness: real or pro-produced (p_real 0.93; 0 of 30 windows lean synthetic).
- Scenes 3 and 4 motion check OK; assemble gate OK (picture 1103.00 s, mix 1103.04 s).
- Credits: every sound the mix uses has a credit line; hit1-4 are CC0.

**Desktop (DESKTOP-5MU4NMR)**: installed Git, Python 3.12, Node.js, FFmpeg and uv. Blender was not installed: the admin prompt was declined, and the Intel HD Graphics 3000 (OpenGL 3.1) can't run current Blender, which needs OpenGL 4.3. So a Blender MCP can't work on that PC.

## Round 5 (audit fixes, snappier hits, camera)

From a frame-every-20-seconds audit of the whole episode:
- **Town hall (scenes 14-16, 12:29-15:04):** it was smaller than the shop behind it, with the CLOCKS sign and fires poking out above its roof. It's now a proper civic building: walls up to the cornice line, pediment to the frame edge, three rows of windows, 120 px wide.
- **11:28 (scene 12):** an "insert" shot cut Dot's and Brick's heads off at the top. It's now a two-shot that frames both faces.
- **Krell's visor scan (4:24, scene 5):** the push-in on Krell left Fine, the one being scanned, out of frame. It's now a two-shot of Krell and Fine.
- **Freeze frames on hits halved** (they read as lag): light 3→1, medium 5→2, heavy 9→4 frames; block 2→1, clash 4→2, slam 5→2. `lib.js` uses the same table, so contacts still land on their sounds. Scenes 7, 9, 14 and 18 re-rendered.
- Brick holds a soup bowl instead of a mug for "It's very good soup."
- Stale notes: the soup pot, smoke, Krell's stair exit and the slow-motion punch were all already in the episode.

## Round 7 (ruined-city music)
- Director picked option 2: cue 6.1 (4:34, 50 s) now plays `war_braams.mp3` (Lost_Dream "Viking.wav", 47.5-99.5 s), gain -12 dB, no loop. The old 31 s suspense loop is gone from that scene.
- Trim checked real (p_real 0.87, 0 of 13 windows synthetic). Mix: -14.9 LUFS, true peak -2.1 dBFS, LRA 6.2; ruin stretch -14.8 LUFS.
- Credit added to CREDITS.md and the description. Licence confirmed on freesound.org: CC BY 4.0.
- Options 1-7 and the original theme script stay in `ruin_music_choices/` for later.

## Round 7 (19 Dec): flow, streets, motivating lines, powers, matter.js
- **Ruined-city music:** the director's pick, dark war braams (Lost_Dream, freesound 576581, CC BY 4.0), raised from -12 to -9 dB.
- **Continuous flow:** `scenes/cutplan.js` reads every scene's script (moves, walks, lines, effects) and cuts idle spans over 2 s,
  keeping 1 s of breath and cutting on a camera change; fight cuts are whole beats of the fight music. 62 cuts, 216 s of waiting removed.
  `assemble.sh` applies `cuts.json`; the audio cues are remapped to the cut clock (`part1_audio_cues_cut.json`), no line lands in a cut.
- **Episode length is now 14:47**, just under the studio's 15-20 min target. Options: keep it, or add a scene.
- **Unique streets:** five street sets (home, school row, bank square, hotel gate, theatre plaza), each with its own shop signs,
  palettes, upper floors, awnings, window displays and props. Every street scene names its set (`STREET`).
- **Motivating lines (lines 81-86):** only where an action needed a reason: leaving for school (sc03, sc04), Krell's
  "You should have stayed down." (sc09), Pip's "Hold on, Dad. I'm coming." (sc13), Fine's "Then let's finish this." (sc14),
  Krell's "Keepers. Bring me the watch." (sc17).
- **Powers:** every ranged power charges first (inward sparks, growing core, release ring and ground flash), with a real charge hum
  0.7 s before; Fine is blasted into the bank (sc07), the wall bursts into rigid brick chunks, and the hole stays in the later
  scenes; Keepers fly on boot jets (sc14 hover, sc17 take-off and air laser) with a real jet whoosh.
- **matter.js 0.20** installed (`skills/fine-family-studio/tools/node_modules`, not committed; `npm install` in that folder) and
  used for the destruction debris; the page falls back to its own integrator if it is missing.
- References: 80.lv Kamehameha-style VFX and giant-laser case study, realtimevfx pulse cannon breakdown, stylized energy-beam
  breakdown, befores & afters "The feel of flight", ILM.
- Checks: 20 scenes re-rendered, no render errors; motion flags are the known 7-9 px steps and the intended dash in sc07.
  Mix -14.7 LUFS, peak -2.1 dBFS; only the hero gauntlet hit sits near voice level (intended).
- **Arm movement on every ability (director's note, mid-round):** built on anticipation → release → follow-through
  (Animation Mentor spell-cast walkthrough, Last Epoch skill-feel breakdown, posemy.art casting poses: the arms show where
  the energy comes from and where it goes). Krell's gauntlet: the arm sweeps up and back, the free hand aims, the palm thrusts, and
  the free hand grips the wrist to brace it. The arm recoils through the hold, then flicks up. Blast: the hands gather the charge to the chest,
  sink to the hip, thrust, and the recoil kicks them up. Keeper laser: fists clench, fingers go to the temple, and the free hand points the beam
  and shakes with it. Fire/ice breath: the hands cup at the mouth, then open forward around the stream. Re-rendered sc05, 07, 08b, 09, 14, 15 and 17.

## Round 8 (19 Dec): continuity, bigger arms, hostage, ducking, gasps, trees, Master Fix blueprint, faces
- **Continuity (Pip on the right, then on the left):** `scenes/continuity.js` runs every scene headless and compares each character's
  last frame in one scene with their first in the next: screen side and world position (teleport), left/right order, facing, and the
  exit/entrance rule (leave frame right, enter from the left). Sources: screen direction and the 180-degree rule (Videomaker,
  StudioBinder, Wikipedia). Fixed sc09 (Krell still faces Mina, then turns on Fine), sc10 (Mina runs from the shop door to Pip),
  sc18 (Mina comes back to Pip from where 17 left her) and sc21 (everyone where 20 left them; Dot walks in). **0 flags over 22 cuts.**
- **Arms:** ability poses 35 % wider (gauntlet, blast, laser, fire and ice breath).
- **Pip hostage:** the Keeper's lantern pins Pip, Krell walks at him, a push-in on Pip's face, a real heartbeat (CC0) and Fine's
  "Pip! No!" (line 87); the music dips under it.
- **Music ducking (loud, then silent):** lines less than 3 s apart are one conversation with ONE duck depth, held through the gaps
  and released slowly (0.6 s), following ducker hold/release practice (Logic Ducker hold, Adobe Audition auto-ducking, the Salford
  study, BBC's ~4 dB guidance). Measured: between lines the bed now stays 5.5 dB lower than R7 (no swell), and stretches with no
  talking are unchanged (-13.1 vs -13.2 dBFS). Mix -14.8 LUFS, true peak -2.1 dBFS, LRA 6.1.
- **Gasps:** `vo.py` added a gasp to every scared/surprised line by itself, so the same breath repeated. That is turned off, and
  the 10 repeated gasps in lines 22-71 are 14 dB softer.
- **Trees:** layered canopy (dark underside, mid, lit top), a lit trunk, limbs, a ragged rim and day/night palettes.
- **Master Fix Directory + Facial Expression Mission** (director's blueprints): see `skills/fine-family-studio/references/master-fix-blueprint.md`.
  Identity lock bible plus `tools/identity_audit.js` (0 drift, 0 adjacent clones); NPCs 22 % less saturated with staggered startles;
  pixel-quantized circles and dithered smoke; pulsing beams; no floating HUD panel or "!" stamps; jagged breach holes, cracks before a
  wall shatters and a dust hold inside; impact frames now ONE localized frame (no full-screen strobe) checked by `tools/strobe_qc.py`;
  face ceilings per character, a blink on every mood change, 3-shape lip sync, Keeper optic acting (slit / flicker / dim bar);
  real CC0 distant sirens and Keeper servo whirs. Kept the director's no-shake rule where the blueprint allowed shake.
- **Installed:** VoiceStudio (API on :3900; models not downloaded, licence not accepted) and Open-Higgsfield / Open Generative AI
  (studio on :3000; needs a paid Muapi.ai key). Neither is used in the episode.
- **Flash safety (WCAG 2.3.1, max 3 flashes a second):** R7 had 4 failing windows (34 flashes). R8 has 0 failing windows (12 flashes
  in the whole episode). The last failure at 10:16.9 was the face-insert dark overlay dropping out during the hit freeze; it now holds.
- **Next ideas:** micro-asymmetry and rim light on faces, a diegetic watch cooldown meter, Keeper unit marks, J/L audio leads at cuts,
  3-lane NPC depth, smoother sc17 knockback steps, and the length (14:47) is still under the 15-minute target.

## Round 9 (19 Dec): faces, watch meter, Keeper marks, depth lanes, split edits, 15 minutes, subtitles
- **Faces:** a one-pixel brow asymmetry when the main cast emote (a natural, lopsided look), and a warm daytime rim light on the main cast.
- **Watch cooldown meter:** 12 pips round the rim of the watch insert. They are lit before the click, drain over 0.65 s after it,
  and flicker on a backward tick. The meter lives on the watch itself, with no floating HUD panel.
- **Keeper unit marks:** Keepers 1 to 4 carry 1 to 4 stencilled bars on the cheek, so you can tell them apart in the melee.
- **3-lane NPC depth:** clerk, student, tourist and mayor stand in back lanes (sc02, sc05, sc06, sc20).
- **Knockback:** the push-back now drains over 0.45 s instead of snapping back on the next step (this caused the 7-12 px jumps in sc17).
- **J/L split edits:** at 17 scene and shot changes the next place's ambience starts 0.6 s early and the old one trails 0.5 s
  ([StudioBinder: J and L cuts](https://www.studiobinder.com/blog/j-cut-and-l-cut/), Walter Murch's "In the Blink of an Eye").
- **Story (+15 s):** a quiet supper beat in sc12 ("You haven't touched your soup, son." / "I keep hearing it ticking." / "Then
  listen to us instead. Eat.") and Pip's "Everyone gets to help... but me." in sc13 (lines 88-91, with lip sync), plus smiles after Brick's gag.
- **Subtitles** (`tools/make_srt.py`, rewritten): at most 2 lines of 42 characters, at most 17 characters a second, 5/6 s minimum, a
  2-frame gap, balanced line breaks at punctuation, long speeches split at sentences, a quick exchange shown as one two-speaker
  subtitle with dashes, grey sound captions ("[watch clicks]", "[bell tolls]") only in gaps, and a coloured `.ass` version (Fine
  white, Pip yellow, Mina cyan, Gramps green, Dot pink, Brick orange, Krell red) that is burned into the review copy. Sources:
  [Netflix Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide),
  [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/).

## Round 10 (19-20 Dec, overnight): the final battle, longer fights, key poses
- **Rain:** rain and storm beds 3 dB quieter.
- **Final battle (sc17) rebuilt:** on "Keepers. Bring me the watch." all four Keepers AND Krell charge at once and the family runs to
  meet them, three fights at the same time with their own part of the street. Gramps fights Keeper 4 on the left (ducks a swing, cane
  across the faceplate, "Mind the step." sweep, scrap). Brick fights Keepers 1+2 in the middle (shoulder tackle, block, cross,
  uppercut), then Keeper 3 strafes him with its laser from the air until his pipe brings it down. Fine and Krell trade blows on the
  right (clash, weave, blocks, parry, high kick, elbow). Dot's bell jams Krell's scan and Fine's flurry launches him. When the last
  Keeper is scrap it narrows to the 1v1: gravity pull, flying kick parried, punch caught, Fine hurled across the square, Mina's
  flash, a flying kick through the cobbles, a missed bolt that wrecks the bakery facade, a clash, a knee, and the fused attack.
- **Keeper destruction:** each Keeper now comes apart: the lantern head flickers out, the limbs and plates tumble and bounce once,
  bolts scatter, there are sparks and a smoke column.
- **sc18:** five more exchanges in the 1v1 before the finish.
- **sc14:** two new exchanges. Fine rushes the steps, Krell slaps the jab away, slips the cross and backhands him down the plaza
  (flight, crash and get-up). Then a second rush: a kick into Krell's guard, a knee to the ribs, and Fine backs off. A Keeper that
  stood in front of Krell now waits in the back lane by the steps.
- **Key poses on every strike (engine):** every punch, kick, swing, elbow, knee etc. now has an anticipation HOLD (the coil is held,
  then snaps to contact, so the release is sharper) and a weight-SETTLE pose between follow-through and guard. Contact times are
  unchanged, so hit sounds still land on the frame. We stay at 30 fps: more drawn poses, not more frames.
- **Fine looks at Pip:** in sc15 Fine turns to Pip when Pip is shot and kneels by him; in sc16 he faces Pip, and Mina turns to Pip
  before she kneels.
- **Checks:** all 8 changed scenes re-rendered; the motion check now allows short melee shoves in fight scenes (up to 12 px a
  frame); flash safety 0 failing windows (18 flashes); assemble OK (picture = mix, 909.8 s). **Length 15:09.8.** Continuity 0 flags over 22 cuts; identity audit 0 issues;
  loudness -15.1 LUFS, LRA 5.7 LU, peak -2.9 dBFS.
- **Not checked by ear:** the new fight hit sounds land on the frames by design, but I can't hear the result. Please listen to the
  final battle (12:05 to 13:25) and the plaza fight (9:50 to 10:46) with headphones.

## Round 11 (20 Dec, overnight): skid spray, clean plaza duel
- **Skid spray:** a heavy shove (a hit of power 2 or 3) makes the feet skid, with a spray of water on the wet street (dust when
  dry). This is secondary action, so you see the weight of the hit in the feet, not just the body.
- **sc14:** the Keeper that hovered in the duel's tracking shot now walks to the back lane on Fine's side, so the whole plaza
  fight reads as Fine vs Krell.
- **Re-rendered** sc07, sc09, sc14, sc17, sc18 (motion checks clean); mix, subtitles and assembly rebuilt (picture = mix, 910.8 s, **15:10.8**); flash safety 0 failing windows (16 flashes); continuity 0 flags over 22 cuts.

## Round 12 (20 Dec): fast exchanges on the beat, more powers
- **Fast trades (director: "a fast base fight where they keep exchanging blows"):** a new `C.trade()` in the choreography tool
  makes Fine and Krell swap blows on every beat of the fight score (0.418 s contact to contact, moves at 1.3x speed): each blow
  is answered (block, weave, parry or a landed hit) and the next comes straight back from the other side.
  - sc09 (about 6:20): after the elbow, four more blows on the beat before they part for the lightning.
  - sc14 plaza (about 10:18): eight blows toe to toe, ended by Krell's knee to the ribs.
  - sc17 final battle (about 12:45): out of the clash, eight blows on the beat in the close two-shot, ended by the knee, then the fused attack.
  - sc18 (about 13:20): six blows on the beat before the parry and the slow-motion gauntlet punch.
- **Power: ground pound.** In the plaza fight Krell's gauntlet glows, he leaps and slams the steps; the shockwave rolls out and
  Fine backflips over it, then dashes straight back in for his flurry. (New: ranged attacks can now be side-stepped or backflipped.)
- **Fixed on the way:** in sc17 the clash after the bolt was landing on top of Krell's wreck cast (two clocks mixed); it now comes
  after it, and the close two-shot starts with the clash so the trade fills the frame.
- **Checks:** motion checks clean except one "jitter" flag in sc17, which is Krell rocking back and forth inside the trade (checked
  on the frames: it reads as blows landing, not a shake). Assemble OK (picture = mix, 912.5 s, **15:12.5**); flash safety 0 failing windows (16 flashes);
  continuity 0 flags over 22 cuts; -15.1 LUFS, LRA 5.7 LU; 382 sound cues (the new blows get their own hit sounds).

## Round 13 (20 Dec): Keeper fights get trades and powers; awkward-pause scan
- **Keeper trades (director: "add more powers and trades to the keeper fights too"):** in the final battle's street brawl (about 12:17 to 12:28):
  - Brick and Keeper 2 swap five blows on the beat (Keeper punch blocked, Brick's cross lands, Keeper haymaker weaved, elbow blocked,
    kick blocked), then Brick's uppercut launches it.
  - Gramps and Keeper 4 trade cane against fists (cane lands, punch blocked, cane blocked, kick weaved, cane lands hard).
- **Keeper powers:** the flying Keeper strafes Brick with two air lasers: he side-steps the first and the second tags him. Keeper 4
  slams the cobbles with a ground pound and Gramps steps off the shockwave before the fight goes on.
- **Engine bug fixed on the way:** the contact solver measured every blow against Fine, whoever was actually hit. Brick's, Gramps' and
  the Keepers' blows were up to 127 px off and got dragged up to 40 px to compensate (that made Keeper 2 jump 17 px in one frame).
  It now measures against the real receiver: every blow in the brawl lands within about 3 px. Only sc17 uses these fights.
- **Awkward-pause scan:** installed the herk-edit-kit (nateherkai/herk-edit-kit) and ran its `cut-silences` tool in plan-only mode
  on a transcript built from our own voice files (no ElevenLabs). Results are in `PAUSE_SCAN.md`: 7 voice hitches inside lines and
  about 8 long conversation gaps worth tightening. Nothing was cut yet; that is the next round once approved.
- **Checks:** sc17 motion check: the Keeper 2 jump is gone. One "jitter" flag remains on Gramps inside his trade, during the
  cut to Brick's uppercut close-up (checked on the frames: it is the cane swing and block rocking). Assemble OK (picture = mix,
  912.5 s, **15:12.5**); 391 sound cues; flash safety 0 failing windows (17 flashes); -15.1 LUFS, LRA 5.7 LU; identity audit 0 issues; continuity 0 flags over 22 cuts.

## Round 14 (20 Dec): the four-clip review, checked claim by claim
Every point in the review of clips 1000083812-15 was checked against the scene code, the subtitles, the script and the real frames.
Verdicts are in `correction_directory/` (same structure as the review). Clip times map to the film as +0:00, +4:55, +9:53 and +13:40.
- **Fixed:**
  - Krell's light stairs no longer cut across faces: in front only while someone walks them, behind the cast otherwise (sc05, sc19).
  - Krell's visor projection of his dying world now hangs in the rain above head height, not across Fine's face (sc19).
  - The fused fire + gravity beam is a braided strand round a white-hot core instead of striped blocks (sc17, sc18).
  - The brick breaches are ragged and soot-scorched instead of flat brown octagons (sc05, sc07, sc09, sc17).
  - The Guard "stuck on the lamppost" finally has a lamppost under him (sc05, sc20).
  - Caption: "Sovereign, whoever-you-are."
- **Already correct:** caption style (one style, one colour per speaker) and safe margins; "core swap", "Keepers",
  "Midnight, Inspector.", "Mind the step.", "Thirty days", "Inspector" (the review's speech recognition misheard these);
  contact shadows; 180-degree axis (0 flags); no camera shake; flash safety.
- **By design:** "perm—" is cut off on purpose; signs differ because each location has its own street (R7); the corner brackets are
  Mina's camera viewfinder; "Part 2: The Other Sky" is the planned cliffhanger.
- **Proposals, not done yet:** 2-4 px separation in huddles, Pip breathing on long idles, a softer surprise face for Mina, Keeper idle
  stagger, curb-level knockdown framing and inserts, 3 density waves for the sky of lights.
- **Checks:** re-rendered sc05, sc07, sc09, sc17, sc18, sc19, sc20 (motion clean apart from the Gramps trade jitter accepted in R13).
  Assemble OK (picture = mix, 912.5 s, **15:12.5**); flash safety 0 failing windows (17 flashes); continuity 0 flags over 22 cuts;
  -15.1 LUFS, LRA 5.7 LU, peak -2.9 dBFS; identity audit 0 issues.

## Round 15 (20 Dec): pauses tightened, the review proposals done, the city polished
- **Voice hitches:** the 7 lines with a pause in the middle (Fine x3, Pip, Young Gramps, Mina, Krell) are trimmed in the voice file
  itself (each pause now 0.2 s, Krell's sentence breaks 0.3 s) and their lip sync redone with Rhubarb.
- **Conversation gaps:** closed to about 1.2-1.9 s. The Mayor now shouts "Stop! Stop!" as he runs in; the sofa talk in sc11 moves
  about 1 s faster; the soup beat, Krell -> Fine and "Sorry." -> "So... partners?" lose their dead air. The two dramatic beats
  ("It's over" -> "Look behind you", "All of them") are kept. Details in `PAUSE_SCAN.md`.
- **Review proposals (now FIXED in `correction_directory/`):** a clear gap in the sc05 family huddle and between Dot and Brick in
  the kitchen; Pip breathes in his long bedroom hold; Mina's shock is a short gasp, then a small "o"; Keepers no longer idle in step;
  a curb-level shot on Fine's knockdown (sc17) and a tight insert on Krell's gauntlet at each core swap (sc14); the sky of lights
  arrives in 3 waves with slight parallax (sc21).
- **City view (director's notes):** the far buildings no longer float: every skyline row stands on the ground. The ruined city
  (sc06) is dramatic now: smoke pall over a fire-lit horizon, glow behind each row, leaning half-fallen towers, real flame shapes,
  darker smoke, embers rising.
- **Checks:** re-rendered sc01, 04, 05, 06, 08m, 10, 11, 12, 13, 14, 16, 17, 21 (motion clean apart from the Gramps trade jitter
  accepted in R13). Assemble OK (picture = mix, 900.4 s, **15:00.4**); 391 sound cues; flash safety 0 failing windows (18 flashes);
  continuity 0 flags over 22 cuts; -15.1 LUFS, LRA 5.7 LU, peak -2.9 dBFS; identity audit 0 issues.

## Round 16: overlapping lines, long gaps, sc21 huddle
- Overlaps fixed: Gramps→Pip (was -0.49 s) and Brick→Krell (was -0.42 s); Fine's run-on (0.04 s) given air. Every dialogue gap is now ≥0.1 s.
- Long gaps closed: sc12 Chef→Gramps (Gramps speaks 3.2 s sooner as the Chef leaves), sc16 Mina→Gramps (hand cut 887.2–892.0, gap now ~2.6 s).
- sc21 huddle respaced (Mina 11, Gramps 39, Fine 67, Pip 94): no more overlapping bodies.
- QA: assemble OK 900.0 s; strobe 0 failing windows; continuity 0 flags / 22 cuts; -15.1 LUFS, LRA 5.7, peak -2.4; identity audit 0 issues.

## Round 17: five animation upgrades
1. Listeners turn to whoever is talking (staggered, fighters keep eyes on their opponent).
2. Talk gestures on the stressed syllables of every line (point / open hand / shrug / fist chop by words and mood; side view so they read).
3. Knockdown aftermath: settling dust (spray mist in rain); Fine's hat flies off on a knockdown and goes back on as he gets up (sc14, sc15, sc17).
4. Rain touches people: splashes on crowns and shoulders, brim drips, a wet sheen.
5. Match cuts on the walk-outs/walk-ins (sc03->04, sc04->05, sc17 in stride); no picture slivers between cuts. Length kept at 15:00 (two R15 hand cuts loosened 0.5 s each).

## Round 18: listeners nod, the hat reads
- Listeners nod along when the speaker gestures (two of three, staggered).
- Fine's knocked-off hat lands with a splash and a lit brim (seen in a wide test render). In sc14's real camera it lands off the left edge and the Krell face insert covers the ground, so it barely shows: next-round fix.
- Kept the R17 side-view gesture turn (a 3/4-view version was tested and read worse).
- Final build: all 23 scenes re-rendered (only the two known motion flags: sc15 Fine's dash, sc17 melee flash). 56 cuts, length 15:00.0.
- QA: assemble OK (picture 900.000 s, mix 900.072 s), strobe 0 failing windows, continuity 0 flags over 22 cuts, -15.1 LUFS / LRA 5.7 / peak -2.9 dBFS, identity audit 0 issues.
