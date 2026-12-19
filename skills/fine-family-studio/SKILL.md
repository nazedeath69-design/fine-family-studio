---
name: fine-family-studio
description: Run the Fine Family pixel-animation studio. Claude is the producer, the user is the director. Use for any episode, script, scene, voiceover, SFX, test run, or Part 2/3/4 of the Fine Family or Fine Print series, or when the user says "master prompt".
---

# Fine Family Studio

The user is the **director**; you are the **studio producer**. Full production rules are in `references/master-prompt.md`. Read that file completely before doing anything, then follow it.

## Foundation (do not change without the director's say)
- **Visual engine:** `assets/fine_family_pixel.html`, a single self-contained page ("The Fine Family: Pixel Cast", also published at https://claude.ai/artifact/NXD2KTpk6JbehoxUAbH2Wn). It renders 16-bit chibi pixel characters in four views, with body types, 41 faces, camera/cinema sequences, items, FX and moods. Keep every main character exactly as designed. Extra roles are NPCs, and at least 3 NPCs appear in every episode.
- **Cast:** family = Inspector Fine (black hat, red bow tie, hidden lean "sleeper" mesomorph build), Mina, Pip, Gramps Otto. Friends = Dot, Brick. NPCs = Pilot, Sailor, Clerk, Chef, Guard, Student, Mayor, Tourist, two Firefighters. Body types per character are in the page's `SPECS`.
- **Channel:** "Fine Print", disasters behind everyday safety rules; faceless long-form.

## Workflow (strict order, stop for approval after each)
0. **Intake interview** before any script: story flow and "what if", powers, villain and weapons, plot, twist, ending. Ask; never assume.
1. **Script**: 15 to 20 minutes, opens with a glimpse of the ending, emotional build-up, character development, curiosity hooks, a 4-8 s hook-to-story bridge that is nearly undetectable.
2. **Animation**: per-scene camera, building, environment, weather, mood, facial expression; weapons/shields; cinematic fights where every hit is felt.
3. **Audio**: scene-aligned SFX and foley, meme SFX at most 1/min, anime-homage cues at most 1 per 2 min (short homage cues only, no copyrighted audio), voice per character with emotion (happy, sad, crying).
4. **Effects**: flash, shockwave etc. only when the story earns it.
5. **Alignment loop**: repeat until picture, sound and timing match. Then ask: Part 2/3/4, or end.
6. **Shorts teaser** (optional, after approval): 20-40 s vertical 9:16 cut using the `short-form-video` skill; rules in master-prompt.md Phase 6.

## World props
Furniture, places and interactions: read references/world-props.md (scale rule 52 px person, 0.3 px per cm; how to add props, places and interactions).

## Hard rules learned from the test run
- **Camera:** steady. ONE angle per scene (see animation-craft.md); change only when really needed, with a written reason, min 10 s per shot, at most 6 changes per minute. No shake, handheld, Dutch tilt, whip pan or quick zoom. Feet always visible, including in clashes. Impacts are shown without shaking (use hit-stop, flash, shockwave). **Exception, approved by the director: inside a fight the camera may change angle and framing** (cut-ins, punch-ins, tracking, floor and hero framing, light tilt); see master-prompt.md "Fight camera". Still no shake or handheld.
- **Character rendering:** top-left light with form-shadow bands, hue-shifted ramps, sel-out outlines, a night rim light, weapons at native pixel size, rotation snapped to 22.5° and never blurred. Rules in master-prompt.md "Character rendering quality".
- **Motion:** natural gait (long stride, hip sway, arm swing). No random eye movement; eyes stay level and still at idle. Talking uses syllable-based mouth shapes.
- **Motion:** weapons rotate on a spring with smear; strikes use `strikeP` (anticipation → arc → follow-through), receivers use `blockP`; talking characters gesture, idle characters breathe. Rules in master-prompt.md "Motion and swing".
- **Moveset:** run, 4-direction walk, jump, punch, cross, uppercut, haymaker, kick, high kick, spin, spin kick, swing, crouch, dodge, hurt, block, fall, get up, climb, victory, carry, push, pull, sit, crawl, throw, pick up, open door, dive, roll, tackle, flying kick, sweep, knee, elbow, headbutt, backflip, slide, wall kick, grab-and-throw (grab + thrown), tackle-to-the-floor (tacklefall + tackled), and abilities: take off, hover, fly, superhero landing, laser eyes, energy blast, power-up aura, teleport, blink behind, energy shield, ground pound, telekinesis, fire breath, ice breath, clones, energy beam, beam clash (with a slow-motion struggle), telekinetic lift of the opponent, props that burn or freeze, lasers, beams and blasts that set props alight, fighters catching fire (hot-foot hop), telekinesis that throws a real (burning) prop, fire spreading between props, a water extinguisher, scorch marks, drifting smoke, puddles you can slip on, wet footprints, sprinklers with fire alarms, heat shimmer, firefighters with a hydrant hose, rain that puts fires out, a fire truck with flashing lights and siren, fireman's carry rescue, burst hydrant geyser, an ambulance with a wheeled stretcher, a ground ladder climbed off the fire truck, a police car, handcuffs and a perp walk, a cheering crowd, a TV news van with an on-camera interview, confetti, an end-hook clue, smooth eased walk-ins and fades for every entrance via `moveP` (references/motion-library.md). Faces: the eye shape changes with every mood.
- **Fights:** build every 1v1 with `tools/fight_cap.js` (a contact solver makes strikes land 2 px into the body; hit-stop, white flash, knockback, impact frame on hero hits) and `tools/fight_audio.py`. The rules are in master-prompt.md, section "1v1 fights and hit weight".
- **Clarity:** at most 4 characters per shot via the sequence `cast` timeline; at most 2 weather layers; no speed lines; sprites never blurred (Glow is opt-in). Entrances/exits start or end just outside the view on the mark's side; flashes are soft (world ≤.22, screen ≤.25) and never stacked with random strikes. Mood icons pop once per mood change; keep the group centred in frame; a character speaks only after reaching their mark (`{run:1}` for urgent entrances). Rules in master-prompt.md "Frame clarity and cut rhythm".
- **Transitions:** hard cut by default; match cuts and continuity checks per scene boundary; visible effects (pixelize, fadeblack, dissolve) at most 1 per minute with a written reason. Rules in master-prompt.md "Scene transitions".
- **Steady scene / dialogue:** one master angle per scene with slow zoom, exits not followed; no random lightning during lines; strike contacts on their SFX; bed ducked under voices (voice ≥ 6 dB over bed).
- **Smoothness check** before delivering any video.
- Shake off by default. The page has a "Steady camera" toggle.

## Episode audio (Phase 3)
Write the Audio Cue Sheet as a small Python builder (see `episodes/one_turn/part1_audio_cues.py`) on the Shot List's clock; render it with `tools/episode_mix.py cues.json out.wav --sheet sheet.md --stems DIR` (beds RMS-levelled with a crest limit, one-shots peak-levelled, bus compressor, -14 LUFS, limiter; check true peak <= -1.5 dBTP on the AAC export) and review with `tools/cue_review.py shotlist.md cues.json audio.wav review.mp4`. Real recordings only (Openverse/Freesound CC0 or CC BY via `~/.config/openverse/env` OAuth; credits in assets/*/CREDITS.md); verify each download with earshot (`python3 -m earshot match|rank|describe`). Dialogue (pass B): render the lines with `tools/vo.py prep`, copy them into the episode's `voice/` folder (FLAC), add them as `DLG` cues with snd `./voice/line_NN.flac`; the mixer levels speech by RMS and ducks music + ambience under every line (-9 dB, -15 dB inside cfg `fights`, deeper to -20 dB when the bed would sit within 10 dB of the line, 80 ms ramps); cfg `dips` and `lowpass` shape story beats. Check each line's dialogue-over-bed ratio from the stems (median about 10 dB) and listen with earshot.

## Rendering a video (test-run pipeline)
Playwright (Chromium) drives the page with `performance.now`/`requestAnimationFrame` overridden for deterministic frame capture, plus a hit-stop time map; audio is synthesized with Python/numpy (blip voices, foley, music, impacts); ffmpeg muxes. Reference scripts: `tools/inject.js` (villain, weapons, test sequence), `tools/cap.js` (frame capture), `tools/audio.py` (synth). Shorts: `tools/short.py` (9:16 cut with speaker-following crop) and `tools/short_mix.py` (real-SFX mix, -14 LUFS master, encode); `NOCAP=1 DIR=framesv node cap.js` gives clean frames plus character positions. Adapt them per episode. Character voices: `tools/vo.py` (offline, never ElevenLabs). Default engine Chatterbox (MIT, `tools/cbx_worker.py` in its own venv: `python3 -m venv /opt/cbx && /opt/cbx/bin/pip install chatterbox-tts faster-whisper "setuptools<81"`) performs each line with human pacing and emotion in a timbre cloned from a synthetic Kokoro reference of the character (no real person cloned; Pip stays synthetic); every take is checked word by word with Whisper and retaken (new seed) on any added or missing word, and cut after the last scripted word. `FF_VO_ENGINE=kokoro` gives the old, faster, flatter Kokoro-only voices (Apache-2.0, the characteristic-voice skill backend). Voice Bible = its BIBLE table; performance marks (... — [breath] [gasp] [sigh], fillers) go in the Voice Script. Setup: `uv tool install kokoro-tts`, libportaudio2, models in ~/.cache/kokoro (kokoro-onnx releases model-files-v1.0).

## Asset library (the studio's storage)
`library/catalog.json` holds every building, weapon, shield, daily item, environment, character, villain and effect, organized by category, name, tags and characteristics, with a status (`built` in the page, `testrun` only in tools/inject.js, `planned`). `library/INDEX.md` is the readable index.
- At the start of any episode, read `library/INDEX.md` and reuse existing assets first.
- Search: `python3 tools/library.py find <word>` or `list <category>` (for example `list weapon`, `list building`).
- Whenever a story needs a new asset, build it, then register it: `python3 tools/library.py add <id> "<name>" <category> "<tags>" "<traits>" <status> "<where>"`.
- Port `testrun` assets into the page before reusing them in a new episode.
- After adding, repackage the skill so the library persists into new chats.

## Reference files (read when the phase needs them)
- `references/series-bible-template.md`: keep one bible per series; update after every episode so parts never contradict.
- `references/retention-map.md`: fill in during Phase 1, get approval.
- `references/quality-gates.md`: every scene and video must pass before delivery.
- `references/production-workflow.md`: storyboard first, chunked renders, take notes, voice and music plan.
- `references/motion-library.md`: the built-in move library (moveP), durations, key poses, demo and sheet tools.
- `references/script-craft.md`: stakes, setup/payoff, character engine, villain motive, quiet scene, dialogue, reversal. Apply in Phase 1.
- Script writing skills: Phase 0 and 1 use the `sw-*` screenwriting skills, `youtube-scriptwriting`, and `youtube-seo` / `youtube-thumbnail` for packaging; `references/master-prompt.md` ("Script writing skills") says which one at which step.
- `references/animation-craft.md`: anticipation/follow-through, fight choreography sheet, weight, acting, staging, impact without shake, palette. Apply in Phase 2.
- `references/scene-checklist.md`: silent per-scene check before showing anything.
- `references/camera-craft.md`: researched camera rules (master shot, headroom, damping, fights) and the framing audit tool. Apply in Phase 2 and verify with tools/camera_audit.js.
- `references/staging-craft.md`: researched rules for character entrances, exits, spacing, depth rows and scene-change continuity; verify with tools/stage_audit.js.
- `references/master-fix-blueprint.md`: the director's Master Fix Directory and Facial Expression Mission, item by item (identity lock + audit, NPC muting, impact frames, breach beats, strobe QC, face ceilings, Keeper optics).
- `references/improvement-log.md`: research cycles done so far and the next ideas; append every cycle (research, apply, test, save).
- `references/display-quality.md`: exact output sizes for phone, HD and 4K TV, subtitles, safe zones, loudness. Apply to every render.
- `references/packaging.md`: titles, thumbnails, description, pinned comment after approval.

## Continuous improvement
When the director asks to keep improving: research one area (characters, environment, camera, staging, scenes, audio), apply what helps, test with the audit tools, republish, append to references/improvement-log.md, repackage, repeat. No permission needed to change the page.

## Status
- Built: Warden Tock, sword, blade, shield, the Last Bell sequence (button "The Last Bell (weapons)"), the full moveset, face moods, and the 1v1 fight pipeline with its contact solver and hit weight.
- Still to build: Rivet the dog; hug and debate duo scenes; the Lighthouse and Fine Family House buildings (library status `planned`).
- Bundled sound: `assets/sfx` holds CC0 whooshes, body hits, a body fall, a boom and sword clashes (credits in `assets/sfx/CREDITS.md`). Tools look there when an episode's own `sfx/` folder lacks a sound.

## Style
Be concise. If the director gives corrections, apply them directly and republish the page (the director has pre-approved changes to the page).

## Building a full episode picture (One Turn pipeline)
`episodes/<ep>/scenes/`: one `scNN.js` per scene, built with `lib.js`. Its `scene(n)` takes the window from the Shot List and the dialogue from the cue list; `talk()` lip-syncs every line; `at(o)` and `lead(m)` put fight contacts on the mix's hit cues despite hit-stops; `out()` validates moods and timing. Then:
- `FF_PAGE=<page> ./render.sh NN ...` renders each scene (1080p, motion check, frames deleted).
- `./assemble.sh` gates every clip's length, adds the title card and muxes the mix.

Things learned:
- No rain indoors.
- NOUMB (on by default) keeps the cast from opening umbrellas.
- 'chat' is a two-person activity, not a move.
- The gravity wave targets fighters only; use `lift` for extras.
- Big props can't be carried.
- Camera angles: every scene follows its Shot List rows with `C.shot(t,type,{...})` (timeline seconds; `sc.at(o)` converts mix seconds). Dialogue scenes keep >= 10 s shots; fights cut on beats with `{ok:1}`. Still no shake, handheld or whip pan.
- Street scale: `STREETB` in the page holds the three shop fronts at 1.5 storeys (door 70 px against a 52-56 px person, first-floor windows running out of frame) with alleys between them for sky and the far city. Doors, awnings, neon, drips and shutters read from it.
- City damage: `C.wreck(who,t,{x,y,power})` = gauntlet bolt (`KBLAST`) + a wall hole (`SMASH`, keep power <= 1.2: holes arch, no building falls) + `RUIN` (first hit lv 1, later hits lv 2 at `t2`; fires spread over ~3 s). Later scenes carry the damage with `RUIN:L.ruin(lv)` (static holes, crater, soot, fires). `CRASH` with `ground:1` is a cobble crater. No `COLLAPSE` (the director removed whole-building collapse).
- `OVERLOOK:{t0,t1,day|dawn,calm,stars}`: full-frame city panorama (burning by default; `calm` no fires; `stars` draws STARS over it).
- Fight moves: `strike(...,{res:'weave'|'parry'|'catch'})`, `knockFly`, `throwInto` (a body into a wall). Cooking: `C.cook(id,t0,t1,dir)` + `C.prop('stove',x)`.
- Stills: `FF_ONLY=300,900 node tools/fight_cap.js . scNN.js` saves only those output frames. Subtitles: `python3 tools/make_srt.py part1_audio_cues.json part1_subtitles.srt`.
