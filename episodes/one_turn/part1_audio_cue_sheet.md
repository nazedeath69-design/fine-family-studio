# Audio Cue Sheet: "One Turn", Part 1

Phase 3, pass A (music, ambience, foley/SFX, homage and meme cues), on the Shot List's clock (18:23).
Pass B adds the dialogue bus (80 performed lines) with the ducking rule: beds -9 dB under lines (-15 dB in fights), 80 ms ramps.
Every recording is real and licensed (CC0 or CC BY, Freesound via Openverse); credits in `assets/music/CREDITS.md` and `assets/sfx/CREDITS.md`.
Fight micro-hits come from the fight renders themselves (`tools/fight_audio.py`) in the alignment phase; the key hits are placed here.
**[MEME]** and **[ANIME]** cues can each be removed with one line in `part1_audio_cues.py` (`mute=1`).
Built with `python3 part1_audio_cues.py && python3 ../../skills/fine-family-studio/tools/episode_mix.py part1_audio_cues.json part1_audio_draft.wav --sheet part1_audio_cue_sheet.md`.

| Shot | Start | Dur | Layer | Sound | Level / mix | Story reason |
|---|---|---|---|---|---|---|
| 1.1 | 0:00.0 | 21.5 s | AMB | Heavy rain and thunder on the square (`amb_storm.mp3`) | -14 dB, fade out 1.5 s, loop | The ending glimpse: night, storm, alone |
| 1.1 | 0:00.0 | 21 s | MUS | Low threat drone (`threat_drone.mp3`) | -16 dB, fade in 3 s, fade out 2 s | Something huge is behind him |
| 1.1 | 0:02.5 | one-shot | SFX | Knee into the puddle (`fountain_splash.mp3`) | -15 dB | He is down |
| 1.1 | 0:05.0 | 4 s | SFX | Wet coat as he rises, one foot at a time (`cloth.mp3`) | -17 dB | Effort is audible |
| 1.1 | 0:06.0 | 6 s | SFX | Krell's visor whine far behind (`krell_hum.mp3`) | -23 dB, fade in 1 s, fade out 2 s | The threat is present before he is seen |
| 1.1 | 0:09.0 | one-shot | SFX | One thunder roll before the line (`thunder.wav`) | -11 dB | Punctuates the vow |
| 1.2 | 0:13.4 | one-shot | SFX | CLICK of the watch crown (`w_click.wav`) | -7 dB | The hook's question lives in this sound |
| 1.2 | 0:13.6 | one-shot | SFX | Soft gold chime as the ring washes the glass (`k_bell.wav`) | -19 dB | The power, felt not explained |
| 1.2 | 0:14.2 | 10.5 s | SFX | The second hand ticking (backwards) (`clock_tick.mp3`) | -13 dB; continues unbroken across 0:22 (Transition Spec) | Carries over the cut into Scene 2 |
| 2.1 | 0:21.6 | 11 s | AMB | Morning birds, wet streets drying (`amb_birds_after_rain.mp3`) | -12 dB, fade in 1.5 s, fade out 1 s | Hook-to-story bridge: same tick, new world |
| 2.1 | 0:22.0 | 98 s | MUS | Family theme enters on the tick (`family_theme.mp3`) | -12 dB, fade in 3 s, fade out 4 s; pivots in under the tick, no stop | The family's theme, first statement |
| 2.1 | 0:24.0 | one-shot | SFX | Pigeons lift off the tower (`pigeons.mp3`) | -17 dB | Life in the square; tilt-down motivation |
| 3.1 | 0:31.6 | 88 s | AMB | Breakfast kitchen room tone (`amb_kitchen.mp3`) | -16 dB, fade in 0.4 s, fade out 1 s, loop | Everyday family |
| 3.1 | 0:32.0 | 8 s | SFX | Mina's pan sizzling (`sizzle.mp3`) | -21 dB, fade out 1 s, loop | Mina at the stove |
| 3.1 | 0:40.0 | one-shot | SFX | Gramps turns the newspaper (`page.wav`) | -19 dB | Gramps present, half-listening |
| 3.1 | 0:47.0 | one-shot | SFX | Pip bursts in (`door.wav`) | -15 dB | Pip's entrance: "Case partner, reporting!" |
| 3.1 | 0:48.0 | 20 s | MUS | Pip's music-box motif (`pip_cute.mp3`) | -14 dB, fade in 1 s, fade out 3 s | Pip's want, played light |
| 3.2 | 1:12.0 | one-shot | SFX | The watch stutters: one tick backwards (`w_tick.wav`) | -9 dB | Clue plant 1 must be heard as well as seen |
| 3.3 | 1:36.0 | one-shot | MEME | Record scratch on "Before... weather?" **[MEME]** (`meme_scratch.mp3`) | -15 dB; source: Freesound CC0 (musicvision31); one line to remove | Comic beat: everyone stops |
| 3.3 | 1:50.0 | one-shot | SFX | Pip drops toast crumbs (`crumbs.wav`) | -21 dB | Breakfast chaos |
| 4.1 | 1:59.6 | 62 s | AMB | Morning street (`amb_street.mp3`) | -16 dB, fade in 0.4 s, fade out 2 s, loop | New location |
| 4.1 | 2:00.0 | 50 s | MUS | Light street groove (`street_day.mp3`) | -14 dB, fade in 2 s, fade out 4 s | The walk; momentum |
| 4.1 | 2:00.0 | 24 s | SFX | Two pairs of footsteps (adult + kid) (`steps_pavement.mp3`) | -21 dB, fade out 1 s | Footsteps on the right surface |
| 4.1 | 2:13.0 | one-shot | SFX | Brick's sofa clangs the lamppost (`clank.wav`) | -11 dB | Runner gag 1 |
| 4.1 | 2:13.3 | one-shot | MEME | Cartoon bonk **[MEME]** (`meme_bonk.mp3`) | -15 dB; source: Freesound CC0 (box2228) | Comic beat: "Sorry. (to the lamppost) Sorry." |
| 4.2 | 2:25.0 | one-shot | SFX | Dot jogs in, notebook pages (`flutter.wav`) | -19 dB | Dot enters |
| 4.2 | 2:30.0 | 4 s | SFX | Compass needle spinning (fast ticks) (`clock_tick.mp3`) | -19 dB | The case starts with a concrete clue |
| 4.3 | 2:50.0 | 24 s | MUS | Family theme, soft, solo (`family_theme.mp3`) | -14 dB, fade in 2 s, fade out 4 s | Emotional turn: "The job is to come home." |
| 4.4 | 3:02.0 | one-shot | SFX | School bell (`school_bell.mp3`) | -17 dB | Location + Pip has to go in |
| 4.4 | 3:02.0 | 12 s | AMB | Children in the schoolyard (`amb_playground.mp3`) | -20 dB, fade in 1 s, fade out 1.5 s | Pip alone among the noise |
| 5.1 | 3:13.6 | 26.4 s | AMB | Noon square, pigeons (`amb_street.mp3`) | -16 dB, fade out 3 s, loop | New location |
| 5.1 | 3:14.0 | 22 s | MUS | Light comic motif for the Clerk (`pip_cute.mp3`) | -16 dB, fade in 1 s, fade out 3 s | Comedy before awe |
| 5.1 | 3:24.0 | one-shot | SFX | The Clerk's backwards-pigeon flap (`pigeons.mp3`) | -15 dB | The gag's sound |
| 5.2 | 3:40.0 | 3 s | SFX | Tower clock ticks to 12:00... and no chime (`clock_tick.mp3`) | -13 dB, fade out 0.3 s; everything else drops out for 1.0 s after the last tick | Silence before the big moment |
| 5.2 | 3:44.0 | 10 s | ANIME | "Menacing" rumble sting as the sky splits **[ANIME]** (`anime_menace.mp3`) | -9 dB, fade in 0.2 s, fade out 3 s; source: Freesound CC0 (mmasonghi); one line to remove | Homage: the JoJo-style "menacing" aura cue (original recording, no copied audio) |
| 5.2 | 3:44.0 | one-shot | SFX | The sky cracks like glass (`ice_crack.mp3`) | -9 dB | Inciting event |
| 5.2 | 3:44.0 | 50 s | AMB | Wind rises over the square (`amb_wind.mp3`) | -14 dB, fade in 4 s, fade out 3 s | Weather changes with the threat |
| 5.2 | 3:45.2 | one-shot | SFX | Light stairs fold down, step tones (`k_bell.wav`) | -21 dB | Otherworldly, precise |
| 5.3 | 3:54.0 | 40 s | MUS | Krell's theme (dark, tense) (`krell_theme.mp3`) | -10 dB, fade in 2 s, fade out 4 s | The villain's theme, first statement |
| 5.3 | 3:54.0 | 14 s | SFX | Gauntlet and visor hum as he descends (`krell_hum.mp3`) | -21 dB, fade in 2 s, fade out 2 s | His signature sound |
| 5.4 | 4:12.0 | 3 s | SFX | Gravity core: the Guard floats up (`pw_hum.wav`) | -17 dB, fade out 0.5 s | Power shown without cruelty |
| 5.4 | 4:16.0 | one-shot | SFX | Guard settles on the lamppost (soft) (`clank.wav`) | -19 dB | Starts the lamppost runner |
| 5.5 | 4:27.0 | one-shot | SFX | Visor scan locks: ping (`k_ping.wav`) | -13 dB | Act-out: "An anomaly." |
| 6.1 | 4:34.0 | 10 s | AMB | Crowd screaming, running (`crowd_scream.mp3`) | -16 dB, fade out 4 s | Panic |
| 6.1 | 4:34.0 | 50 s | MUS | Suspense bed (`suspense.mp3`) | -14 dB, fade in 1 s, fade out 3 s, loop | Threat closing in |
| 6.1 | 4:36.0 | 30 s | SFX | Keepers' heavy mechanical march (`keeper_march.mp3`) | -17 dB, fade out 2 s, loop | Keepers advancing |
| 6.1 | 4:40.0 | one-shot | SFX | Iron gate strains under Brick (`creak.wav`) | -13 dB | Brick holding the gate |
| 6.1 | 4:52.0 | one-shot | SFX | Keeper hits the gate bars (`clank.wav`) | -11 dB | Brick takes it |
| 6.2 | 5:10.0 | one-shot | SFX | Mina's camera shutter (`k_shutter.wav`) | -13 dB | Clue plant: she records the tell |
| 6.2 | 5:12.0 | 2 s | SFX | Gauntlet swap whine (2 s white tell) (`pw_charge.wav`) | -17 dB, fade out 0.3 s | The tell must be audible too |
| 7.1 | 5:24.0 | 50 s | AMB | Wind in the square (`amb_wind.mp3`) | -18 dB, fade in 0.5 s, fade out 2 s | Continuity |
| 7.1 | 5:26.0 | one-shot | SFX | Badge flips up (brass glint) (`coin.wav`) | -21 dB | Human comedy: "Unlicensed universe entry" |
| F1 | 5:44.0 | 20 s | MUS | Fight drums (`fight_drums.mp3`) | -10 dB, fade in 0.3 s, fade out 1.5 s | Round one |
| F1 | 5:47.0 | one-shot | SFX | Fine's dash (`whoosh.mp3`) | -13 dB | First strike |
| F1 | 5:50.0 | 3 s | SFX | Fire cone roars (`fire.wav`) | -11 dB, fade out 0.6 s | The hero loses honestly |
| F1 | 5:50.4 | one-shot | SFX | Heavy hit (hit-stop + bass on resume) (`hit4.wav`) | -9 dB | Every hit felt |
| F1 | 5:52.0 | one-shot | SFX | Fine rolls across the cobbles (`bodyfall.mp3`) | -11 dB | The fall |
| 7.3 | 6:04.0 | 4 s | SFX | Smoke off the coat (`steam.wav`) | -21 dB, fade out 2 s | Aftermath; quiet |
| 8.1 | 6:14.0 | 40 s | AMB | Smoke and low wind over the cobbles (`amb_wind.mp3`) | -20 dB, fade in 0.5 s, fade out 1 s | Ambience holds through the whole scene (memory beat included, filtered in pass B) |
| 8.1 | 6:14.0 | 12 s | MUS | Sad piano, distant (`sad_piano.mp3`) | -14 dB, fade in 2 s, fade out 1 s | The decision, at ground level |
| 8.2 | 6:26.0 | 5.5 s | MUS | Family theme, warm, filtered (memory) (`family_theme.mp3`) | -12 dB, fade in 0.4 s, fade out 0.8 s; memory vignette: low-pass 2.5 kHz in pass B | The promise: "Only when there's no other way." |
| 8.2 | 6:26.0 | 5 s | SFX | A slower, older tick under the memory (`clock_tick.mp3`) | -23 dB | Ties the watch to Gramps |
| 8.3 | 6:31.0 | one-shot | SFX | CLICK (`w_click.wav`) | -7 dB | The power reveal |
| 8.3 | 6:31.2 | 4 s | ANIME | Power-up rising whoosh into the gold ring **[ANIME]** (`anime_riser.mp3`) | -11 dB, fade out 0.5 s; source: Freesound CC BY (original_sound); one line to remove | Homage: the transformation power-up rise (original recording, no voice) |
| 8.3 | 6:33.0 | 4 s | SFX | Fire parts around him (he walks through) (`fire.wav`) | -13 dB, fade in 0.2 s, fade out 1 s | Untouched |
| 8.4 | 6:46.0 | 8 s | MUS | (near-silence under Mina's MCU) (`sad_piano.mp3`) | -22 dB, fade in 0.5 s, fade out 2 s | Trust crack; let the face carry it |
| F2 | 6:54.0 | one-shot | SFX | The scorched coat thumps down (`rustle.wav`) | -11 dB | Stare-down in silence |
| F2 | 6:56.0 | 106 s | MUS | Heroic battle score (`battle_heroic.mp3`) | -12 dB, fade in 2 s, fade out 4 s | Round two: he is learning |
| F2 | 6:56.0 | 108 s | AMB | Smoke and wind (`amb_wind.mp3`) | -20 dB, fade in 1 s, fade out 3 s, loop | Continuity |
| F2 | 7:00.0 | 3 s | SFX | Fire passes around him (`fire.wav`) | -13 dB, fade out 0.6 s | Adapted |
| F2 | 7:06.0 | one-shot | SFX | Block spark (`pw_shieldhit.wav`) | -11 dB | Flurry |
| F2 | 7:06.4 | one-shot | SFX | Block spark (`pw_shieldhit.wav`) | -11 dB | Flurry |
| F2 | 7:07.0 | one-shot | SFX | Body blow (`hit2.wav`) | -11 dB | Flurry |
| F2 | 7:07.6 | one-shot | SFX | HERO HIT: the hook turns Krell's helm (`hit4.wav`) | -8 dB | Flurry |
| F2 | 7:14.0 | 2 s | SFX | Swap tell (white, 2 s) to frost (`pw_charge.wav`) | -17 dB | The tell |
| F2 | 7:17.0 | one-shot | SFX | Frost locks his legs (`ice_crack.mp3`) | -10 dB | Ice crack |
| F2 | 7:22.0 | one-shot | SFX | CLICK, then the ice shatters off (`w_click.wav`) | -8 dB | The rule shown again |
| F2 | 7:22.3 | one-shot | SFX | Ice shatter (`ice.wav`) | -11 dB | Freedom |
| F2 | 7:32.0 | one-shot | SFX | Fist vs gauntlet clash (`clash1.mp3`) | -9 dB | Exchange 3 |
| F2 | 7:40.0 | one-shot | SFX | Lightning drops him to one knee (`zap.wav`) | -9 dB | Hero hit on Fine |
| F2 | 7:40.2 | one-shot | SFX | Thunder tail (`thunder.wav`) | -15 dB | Weight |
| F2 | 7:58.0 | one-shot | SFX | CLICK; he stands (`w_click.wav`) | -8 dB | Finisher of the round |
| F2 | 8:20.0 | 10 s | SFX | Visor begins to glow (`krell_hum.mp3`) | -21 dB, fade in 2 s, fade out 2 s | Into Scene 10 |
| 10.1 | 8:44.0 | 60 s | AMB | The wind drops; distant city (`amb_street.mp3`) | -20 dB, fade in 2 s, fade out 2 s, loop | Late afternoon, uneasy calm |
| 10.1 | 8:48.0 | one-shot | SFX | HUD scan over Fine (`xbeep.wav`) | -19 dB | Krell studies him |
| 10.2 | 9:04.0 | 14 s | MUS | Threat drone swells (`threat_drone.mp3`) | -8 dB, fade in 3 s, fade out 2 s | "Then I will wound what you love." |
| 10.3 | 9:18.0 | 26 s | MUS | Krell's theme (`krell_theme.mp3`) | -12 dB, fade in 1 s, fade out 3 s | Deadline set |
| 10.3 | 9:30.0 | one-shot | SFX | The tower clock restarts: one bell (`tower_bell.mp3`) | -11 dB | Ticking clock to midnight |
| 10.3 | 9:31.0 | 6 s | SFX | Clock ticking again (`clock_tick.mp3`) | -17 dB, fade out 1 s | Deadline |
| 10.3 | 9:34.0 | 8 s | SFX | Keepers march into the hall (`keeper_march.mp3`) | -19 dB, fade out 2 s, loop | Occupation |
| 11.1 | 9:43.6 | 70 s | AMB | Evening living room (`amb_living.mp3`) | -20 dB, fade in 0.4 s, fade out 2 s, loop | New location: home, but tense |
| 11.1 | 9:44.0 | 70 s | AMB | First rain on the windows (faint) (`amb_rain.mp3`) | -28 dB, fade in 10 s, fade out 2 s | Weather turning |
| 11.1 | 10:00.0 | 50 s | MUS | Sad piano (enters only when Mina breaks) (`sad_piano_long.mp3`) | -16 dB, fade in 6 s, fade out 4 s; silent under the first half of the argument | The relationship conflict |
| 11.2 | 10:44.0 | 2 s | SFX | Pip takes off the paper hat (paper rustle) (`cloth.mp3`) | -23 dB | Pip as witness |
| 12.1 | 10:53.6 | 70 s | AMB | Kitchen at night (`amb_kitchen.mp3`) | -18 dB, fade in 0.4 s, fade out 1.5 s, loop | The quiet scene |
| 12.1 | 10:54.0 | 70 s | AMB | Rain on the kitchen window (`amb_rain.mp3`) | -24 dB, fade in 2 s, fade out 2 s | Storm coming |
| 12.1 | 10:56.0 | 44 s | MUS | Family theme, warm (`family_theme.mp3`) | -16 dB, fade in 3 s, fade out 3 s | Relief |
| 12.1 | 11:00.0 | 10 s | SFX | Soup ladled, spoons in bowls (`spoon_bowl.mp3`) | -19 dB, fade out 2 s | The table |
| 12.1 | 11:18.0 | 3 s | SFX | Brick's 4th bowl (`spoon_bowl.mp3`) | -17 dB | "Sorry. It's very good soup." |
| 12.2 | 11:30.0 | one-shot | SFX | Salt shakers moved as the plan (`clink.wav`) | -19 dB | Object reveal |
| 12.4 | 11:54.0 | 10 s | MUS | Piano under Gramps (`sad_piano.mp3`) | -16 dB, fade in 1 s, fade out 2 s | "Standing with someone." |
| 13.1 | 12:03.6 | 25 s | AMB | Rain on the bedroom window (`amb_rain.mp3`) | -16 dB, fade in 0.4 s, fade out 1 s | Night |
| 13.1 | 12:06.0 | 3 s | SFX | Hat on, slingshot into a pocket (`cloth.mp3`) | -21 dB | The silent choice |
| 13.1 | 12:20.0 | one-shot | SFX | Window slides open; rain gets louder (`window_open.mp3`) | -13 dB | He climbs out |
| 14.1 | 12:28.6 | 65 s | AMB | Steady rain on the plaza (`amb_rain.mp3`) | -12 dB, fade in 0.4 s, loop | Weather |
| 14.1 | 12:29.0 | 15 s | MUS | Krell's theme (`krell_theme.mp3`) | -12 dB, fade in 1 s, fade out 2 s | "You came alone." |
| F3 | 12:44.0 | 48 s | MUS | Battle score, faster section (`battle_heroic.mp3`) | -11 dB, fade in 0.5 s, fade out 0.06 s; hard cut on "Look behind you." (13:32) | The fake victory |
| F3 | 12:47.0 | one-shot | SFX | Lightning passes around him (`zap.wav`) | -13 dB | Adapted |
| F3 | 12:55.0 | one-shot | SFX | Frost: adapted (`ice.wav`) | -13 dB | Adapted |
| F3 | 13:02.0 | 3 s | SFX | Fire hisses off the puddles (`steam.wav`) | -13 dB, fade out 1 s | Fire skipped off wet ground |
| F3 | 13:08.0 | one-shot | SFX | Flurry up the steps (`pw_shieldhit.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:08.5 | one-shot | SFX | Flurry up the steps (`pw_shieldhit.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:09.0 | one-shot | SFX | Flurry up the steps (`hit2.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:09.6 | one-shot | SFX | Flurry up the steps (`hit3.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:10.3 | one-shot | SFX | Flurry up the steps (`hit1.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:20.0 | one-shot | SFX | HERO HIT: pinned to the pillar (`hit4.wav`) | -8 dB | The pin |
| F3 | 13:20.1 | one-shot | SFX | Stone dust from the pillar (`stone_crumble.mp3`) | -13 dB | Weight |
| 15.1 | 13:34.0 | 60 s | AMB | Rain (`amb_rain.mp3`) | -12 dB, loop | Continuity |
| 15.1 | 13:36.0 | 2 s | SFX | Keeper lantern beam hum (`steam.wav`) | -21 dB | Pip is seen |
| 15.1 | 13:38.0 | 1.2 s | SFX | Pip slips on the wet roof (`steps_stone.mp3`) | -15 dB | The slip |
| 15.1 | 13:40.0 | 1.5 s | SFX | Gravity blast at Pip (`pw_hum.wav`) | -11 dB | The threat aimed at the child |
| 15.1 | 13:41.0 | one-shot | SFX | Fine smashed into the fountain (`fountain_splash.mp3`) | -8 dB | He takes it for Pip |
| 15.1 | 13:41.1 | one-shot | SFX | Fountain cracks (`stone_crumble.mp3`) | -11 dB | Weight |
| 15.1 | 13:42.0 | one-shot | SFX | Pip falls off the roof (`body_fall.mp3`) | -9 dB | The dark moment |
| 15.2 | 14:05.0 | 17 s | MUS | Sad piano enters late, very soft (`sad_piano.mp3`) | -18 dB, fade in 4 s, fade out 4 s; music out for the first 11 s of 15.2 (rain only) | "Sorry. I wanted to help." |
| 15.3 | 14:22.0 | 6 s | SFX | Krell walks away (heavy, slow) (`keeper_march.mp3`) | -21 dB, fade out 2 s | "Midnight, Inspector." |
| 16.1 | 14:34.0 | 30 s | AMB | Rain (`amb_rain.mp3`) | -14 dB, fade out 1 s | Continuity |
| 16.1 | 14:34.0 | 4 s | SFX | The family running in (`steps_stone.mp3`) | -17 dB | They come |
| 16.1 | 14:40.0 | 24 s | MUS | Family theme returns (`family_theme.mp3`) | -14 dB, fade in 4 s, fade out 2 s | Fine lets them in |
| 16.2 | 14:56.0 | one-shot | SFX | Watch ticks under both their hands (`w_tick.wav`) | -17 dB | "Then don't." |
| F4 | 15:04.0 | 50 s | AMB | Storm at midnight (`amb_storm.mp3`) | -14 dB, loop | Climax weather |
| F4 | 15:04.0 | 48 s | MUS | Battle score, full (`battle_heroic.mp3`) | -10 dB, fade in 1 s, fade out 2 s | Every family member gets a beat |
| F4 | 15:06.0 | one-shot | SFX | Thunder (not under the line) (`thunder.wav`) | -13 dB | Storm |
| F4 | 15:14.0 | one-shot | SFX | Brick tackles two Keepers (`hit3.wav`) | -9 dB | Heavy and slow |
| F4 | 15:14.2 | one-shot | SFX | Metal clang (`clank.wav`) | -11 dB | Keepers are brass |
| F4 | 15:22.0 | one-shot | SFX | Dot hauls the bell: BONG (`tower_bell.mp3`) | -5 dB | The plan works |
| F4 | 15:22.1 | 2 s | SFX | Krell's HUD fills with static (`xbeep.wav`) | -17 dB | His sight is jammed |
| F4 | 15:27.0 | one-shot | SFX | Gramps trips a Keeper: "Mind the step." (`body_fall.mp3`) | -13 dB | Gramps's beat |
| F4 | 15:33.0 | one-shot | SFX | Mina's FLASH hits the visor (`camera_flash.mp3`) | -8 dB | Mina's beat |
| F4 | 15:44.0 | one-shot | SFX | Fused fire+gravity blast (`pw_blast.wav`) | -8 dB | Krell cornered |
| F4 | 15:45.0 | one-shot | SFX | Fine drops into the puddle (`fountain_splash.mp3`) | -11 dB | Into 18.1 |
| 18.1 | 15:54.0 | 40 s | AMB | Storm (same as the cold open) (`amb_storm.mp3`) | -14 dB, fade out 3 s, loop | The promise paid off: it rhymes |
| 18.1 | 15:54.0 | 14 s | MUS | Threat drone (as in 1.1) (`threat_drone.mp3`) | -16 dB, fade out 2 s | Rhyme with the opening |
| 18.2 | 16:08.0 | one-shot | SFX | CLICK (now ticking forward) (`w_click.wav`) | -7 dB | Mirror of 1.2 |
| 18.2 | 16:08.2 | 5 s | SFX | Forward tick (`clock_tick.mp3`) | -13 dB, fade out 1 s | The payoff |
| F5 | 16:10.0 | 19.9 s | MUS | Climax anthem (`climax_anthem.mp3`) | -11 dB, fade in 0.5 s, fade out 0.06 s; drops 60 ms before the hit (16:30.0) | Finisher: family-earned opening |
| F5 | 16:14.0 | 6 s | SFX | Fused beam roars and bends around him (`pw_laser.wav`) | -13 dB, fade out 1 s | Adapted |
| F5 | 16:24.0 | 2 s | SFX | White tell: he's switching (`pw_charge.wav`) | -15 dB | Pip's line |
| F5 | 16:30.1 | one-shot | SFX | HERO HIT: the gauntlet shatters (`smash.wav`) | -5 dB | Finisher |
| F5 | 16:30.1 | one-shot | SFX | Shockwave sub boom, delayed tail (`boom.mp3`) | -9 dB | Weight |
| F5 | 16:30.5 | one-shot | SFX | Gems and shards tinkle on the cobbles (`clink.wav`) | -15 dB | The cores scatter; one into the gutter |
| 19.1 | 16:34.0 | 40 s | AMB | Rain easing (`amb_rain.mp3`) | -16 dB, fade out 10 s | Rain easing |
| 19.1 | 16:36.0 | 10 s | SFX | Cracked visor projection flickers (`krell_hum.mp3`) | -23 dB, fade in 1 s, fade out 2 s | His dying world |
| 19.2 | 16:46.0 | 28 s | MUS | Sad piano for Krell (`sad_piano_long.mp3`) | -16 dB, fade in 2 s, fade out 3 s | "Thirty days..." |
| 19.3 | 17:06.0 | one-shot | SFX | Light stairs, step tones as he climbs (`k_bell.wav`) | -23 dB | He is gone |
| 20.1 | 17:14.0 | 35 s | AMB | Birds after rain, drying puddles (`amb_birds_after_rain.mp3`) | -16 dB, fade out 2 s, loop | Relief |
| 20.1 | 17:14.0 | 6 s | SFX | Townsfolk sweeping (`sweep.wav`) | -21 dB, fade out 2 s, loop | The town rebuilds |
| 20.1 | 17:17.0 | 30 s | MUS | Family theme, full (`family_theme.mp3`) | -14 dB, fade in 2 s, fade out 4 s | Relief, home |
| 20.1 | 17:21.0 | one-shot | MEME | Sad trombone on "It's been twelve hours." **[MEME]** (`meme_trombone.mp3`) | -17 dB; source: Freesound CC0 (kirbydx); one line to remove | Runner payoff: the Guard still on the lamppost |
| 20.2 | 17:33.0 | one-shot | SFX | Magnifying glass catches the light (`k_bell.wav`) | -23 dB | "Partners." |
| 20.3 | 17:43.0 | one-shot | SFX | The second hand ticks backwards once (`w_tick.wav`) | -11 dB; music ducks -12 dB 17:42-17:46 | Re-plants the mystery |
| 21.1 | 17:49.0 | 14 s | AMB | Birds thin out as the hum grows (`amb_birds_after_rain.mp3`) | -18 dB, fade out 10 s | Continuity into the cliffhanger |
| 21.1 | 17:49.0 | 12 s | SFX | The scar hums (`krell_hum.mp3`) | -19 dB, fade in 3 s | Cliffhanger begins |
| 21.1 | 17:52.0 | one-shot | SFX | The scar splits into two lights (`ice_crack.mp3`) | -17 dB | Cell-like split |
| 21.2 | 17:55.0 | 24 s | MUS | Airy choir as the sky fills with lights (`sky_choir.mp3`) | -10 dB, fade in 6 s, fade out 0.06 s; hard cut at 18:19 | The strongest final image |
| 21.2 | 17:58.0 | 21 s | MUS | Threat drone rising under the choir (`threat_drone.mp3`) | -12 dB, fade in 8 s, fade out 0.06 s | "All of them." |
| title | 18:19.0 | one-shot | SFX | One bell on the title card (`tower_bell.mp3`) | -11 dB | Part 2: The Other Sky |
