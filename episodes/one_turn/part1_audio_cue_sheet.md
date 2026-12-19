# Audio Cue Sheet: "One Turn", Part 1

Phase 3, pass B: music, ambience, foley/SFX, homage and meme cues, and the dialogue bus (80 performed lines), on the Shot List's clock (18:23).
Under every line music and ambience duck -9 dB (-15 dB in fights), 80 ms ramps; voices are synthetic (tools/vo.py), files in `voice/`.
Every recording is real and licensed (CC0 or CC BY, Freesound via Openverse); credits in `assets/music/CREDITS.md` and `assets/sfx/CREDITS.md`.
Fight micro-hits come from the fight renders themselves (`tools/fight_audio.py`) in the alignment phase; the key hits are placed here.
**[MEME]** and **[ANIME]** cues can each be removed with one line in `part1_audio_cues.py` (`mute=1`).
Built with `python3 part1_audio_cues.py && python3 ../../skills/fine-family-studio/tools/episode_mix.py part1_audio_cues.json part1_audio_mix.wav --sheet part1_audio_cue_sheet.md`.

| Shot | Start | Dur | Layer | Sound | Level / mix | Story reason |
|---|---|---|---|---|---|---|
| 1.1 | 0:00.0 | 21.5 s | AMB | Heavy rain and thunder on the square (`amb_storm.mp3`) | -14 dB, fade out 1.5 s, loop | The ending glimpse: night, storm, alone |
| 1.1 | 0:00.0 | 21 s | MUS | Low threat drone (`threat_drone.mp3`) | -16 dB, fade in 3 s, fade out 2 s | Something huge is behind him |
| 1.1 | 0:02.5 | one-shot | SFX | Knee into the puddle (`fountain_splash.mp3`) | -15 dB | He is down |
| 1.1 | 0:05.0 | 4 s | SFX | Wet coat as he rises, one foot at a time (`cloth.mp3`) | -17 dB | Effort is audible |
| 1.1 | 0:06.0 | 6 s | SFX | Krell's visor whine far behind (`krell_hum.mp3`) | -23 dB, fade in 1 s, fade out 2 s | The threat is present before he is seen |
| 1.1 | 0:06.5 | one-shot | SFX | One thunder roll before the line (`thunder_short.mp3`) | -11 dB | Punctuates the vow |
| 1 | 0:08.8 | one-shot | DLG | Fine: One turn is all I need. (`line_01.flac`) | +0 dB | line 1 (quiet) |
| 1.2 | 0:13.4 | one-shot | SFX | CLICK of the watch crown (`w_click.wav`) | -7 dB | The hook's question lives in this sound |
| 1.2 | 0:13.6 | one-shot | SFX | Soft gold chime as the ring washes the glass (`k_bell.wav`) | -19 dB | The power, felt not explained |
| 1.2 | 0:14.2 | 10.5 s | SFX | The second hand ticking (backwards) (`clock_tick.mp3`) | -13 dB; continues unbroken across 0:22 (Transition Spec) | Carries over the cut into Scene 2 |
| 2.1 | 0:21.6 | 11 s | AMB | Morning birds, wet streets drying (`amb_birds_after_rain.mp3`) | -12 dB, fade in 1.5 s, fade out 1 s | Hook-to-story bridge: same tick, new world |
| 2.1 | 0:22.0 | 98 s | MUS | Family theme enters on the tick (`family_theme.mp3`) | -12 dB, fade in 3 s, fade out 4 s; pivots in under the tick, no stop | The family's theme, first statement |
| 2.1 | 0:24.0 | one-shot | SFX | Pigeons lift off the tower (`pigeons.mp3`) | -17 dB | Life in the square; tilt-down motivation |
| 2 | 0:25.0 | one-shot | DLG | Narrator: Every family has a secret. This one fits in a pocket. (`line_02.flac`) | +0 dB | line 2 (neutral) |
| 3.1 | 0:31.6 | 88 s | AMB | Breakfast kitchen room tone (`amb_kitchen.mp3`) | -16 dB, fade in 0.4 s, fade out 1 s, loop | Everyday family |
| 3.1 | 0:32.0 | 8 s | SFX | Mina's pan sizzling (`sizzle.mp3`) | -21 dB, fade out 1 s, loop | Mina at the stove |
| 3.1 | 0:40.0 | one-shot | SFX | Gramps turns the newspaper (`newspaper.mp3`) | -19 dB | Gramps present, half-listening |
| 3.1 | 0:47.0 | one-shot | SFX | Pip bursts in (`door_slam.mp3`) | -15 dB | Pip's entrance: "Case partner, reporting!" |
| 3 | 0:47.4 | one-shot | DLG | Pip: Case partner, reporting for duty! (`line_03.flac`) | +0 dB | line 3 (excited) |
| 3.1 | 0:48.0 | 20 s | MUS | Pip's music-box motif (`pip_cute.mp3`) | -14 dB, fade in 1 s, fade out 3 s | Pip's want, played light |
| 3 | 0:50.0 | one-shot | DLG | Fine: School partner, reporting for school. (`line_04.flac`) | +0 dB | line 4 (amused) |
| 3 | 0:54.5 | one-shot | DLG | Pip: Dad. I found Mrs. Pell's cat yesterday. Alone. (`line_05.flac`) | +0 dB | line 5 (excited) |
| 3 | 0:59.1 | one-shot | DLG | Mina: He found it in our laundry basket. (`line_06.flac`) | +0 dB | line 6 (amused) |
| 3 | 1:01.9 | one-shot | DLG | Pip: Alone! (`line_07.flac`) | +0 dB | line 7 (excited) |
| 3.2 | 1:12.0 | one-shot | SFX | The watch stutters: one tick backwards (`w_tick.wav`) | -9 dB | Clue plant 1 must be heard as well as seen |
| 3 | 1:22.5 | one-shot | DLG | Mina: That old thing still running late? (`line_08.flac`) | +0 dB | line 8 (happy) |
| 3 | 1:25.6 | one-shot | DLG | Fine: Running... differently. (`line_09.flac`) | +0 dB | line 9 (quiet) |
| 3 | 1:29.0 | one-shot | DLG | Gramps: Watches do that. Before weather. (`line_10.flac`) | +0 dB | line 10 (neutral) |
| 3 | 1:33.4 | one-shot | DLG | Mina: It's sunny, Otto. (`line_11.flac`) | +0 dB | line 11 (amused) |
| 3 | 1:35.8 | one-shot | DLG | Gramps: Before weather. (`line_12.flac`) | +0 dB | line 12 (tender) |
| 3.3 | 1:37.8 | one-shot | MEME | Record scratch on "Before... weather?" **[MEME]** (`meme_scratch.mp3`) | -15 dB; source: Freesound CC0 (musicvision31); one line to remove | Comic beat: everyone stops |
| 3.3 | 1:50.0 | one-shot | SFX | Pip drops toast crumbs (`bread_break.mp3`) | -21 dB | Breakfast chaos |
| 4.1 | 1:59.6 | 62 s | AMB | Morning street (`amb_street.mp3`) | -16 dB, fade in 0.4 s, fade out 2 s, loop | New location |
| 4.1 | 2:00.0 | 50 s | MUS | Light street groove (`street_day.mp3`) | -14 dB, fade in 2 s, fade out 4 s | The walk; momentum |
| 4.1 | 2:00.0 | 24 s | SFX | Two pairs of footsteps (adult + kid) (`steps_pavement.mp3`) | -21 dB, fade out 1 s | Footsteps on the right surface |
| 4.1 | 2:13.0 | one-shot | SFX | Brick's sofa clangs the lamppost (`metal_clang2.mp3`) | -11 dB | Runner gag 1 |
| 4.1 | 2:13.3 | one-shot | MEME | Cartoon bonk **[MEME]** (`meme_bonk.mp3`) | -15 dB; source: Freesound CC0 (box2228) | Comic beat: "Sorry. (to the lamppost) Sorry." |
| 4 | 2:13.6 | one-shot | DLG | Brick: Sorry. Sorry. (`line_13.flac`) | +0 dB | line 13 (neutral) |
| 4.2 | 2:25.0 | one-shot | SFX | Dot jogs in, notebook pages (`pages_flip.mp3`) | -19 dB | Dot enters |
| 4 | 2:27.0 | one-shot | DLG | Dot: Power cut on Bell Street at 6:04. Bakery ovens died. And this. It's pointing at the clock tower. All of them are. (`line_14.flac`) | +0 dB | line 14 (determined) |
| 4.2 | 2:30.0 | 4 s | SFX | Compass needle spinning (fast ticks) (`clock_tick.mp3`) | -19 dB | The case starts with a concrete clue |
| 4 | 2:35.8 | one-shot | DLG | Pip: A case! A real case! (`line_15.flac`) | +0 dB | line 15 (excited) |
| 4 | 2:38.8 | one-shot | DLG | Fine: A school day. A real school day. (`line_16.flac`) | +0 dB | line 16 (amused) |
| 4 | 2:42.1 | one-shot | DLG | Pip: You always say the job is to help people. (`line_17.flac`) | +0 dB | line 17 (sad) |
| 4.3 | 2:50.0 | 24 s | MUS | Family theme, soft, solo (`family_theme.mp3`) | -14 dB, fade in 2 s, fade out 4 s | Emotional turn: "The job is to come home." |
| 4 | 2:51.0 | one-shot | DLG | Fine: The job is to come home. Every day. That's the whole job. (`line_18.flac`) | +0 dB | line 18 (tender) |
| 4.4 | 3:02.0 | one-shot | SFX | School bell (`school_bell.mp3`) | -17 dB | Location + Pip has to go in |
| 4.4 | 3:02.0 | 12 s | AMB | Children in the schoolyard (`amb_playground.mp3`) | -20 dB, fade in 1 s, fade out 1.5 s | Pip alone among the noise |
| 5.1 | 3:13.6 | 26.4 s | AMB | Noon square, pigeons (`amb_street.mp3`) | -16 dB, fade out 3 s, loop | New location |
| 5.1 | 3:14.0 | 22 s | MUS | Light comic motif for the Clerk (`pip_cute.mp3`) | -16 dB, fade in 1 s, fade out 3 s | Comedy before awe |
| 5 | 3:17.0 | one-shot | DLG | Clerk: The clock stopped at twelve. Then the pigeons flew. Backwards. (`line_19.flac`) | +0 dB | line 19 (scared) |
| 5 | 3:23.0 | one-shot | DLG | Mina: Backwards how? (`line_20.flac`) | +0 dB | line 20 (surprised) |
| 5.1 | 3:24.0 | one-shot | SFX | The Clerk's backwards-pigeon flap (`pigeons.mp3`) | -15 dB | The gag's sound |
| 5 | 3:26.4 | one-shot | DLG | Clerk: ...Wrong. (`line_21.flac`) | +0 dB | line 21 (tired) |
| 5.2 | 3:40.0 | 3 s | SFX | Tower clock ticks to 12:00... and no chime (`clock_tick.mp3`) | -13 dB, fade out 0.3 s; everything else drops out for 1.0 s after the last tick | Silence before the big moment |
| 5.2 | 3:44.0 | 10 s | ANIME | "Menacing" rumble sting as the sky splits **[ANIME]** (`anime_menace.mp3`) | -9 dB, fade in 0.2 s, fade out 3 s; source: Freesound CC0 (mmasonghi); one line to remove | Homage: the JoJo-style "menacing" aura cue (original recording, no copied audio) |
| 5.2 | 3:44.0 | one-shot | SFX | The sky cracks like glass (`ice_crack.mp3`) | -9 dB | Inciting event |
| 5.2 | 3:44.0 | 50 s | AMB | Wind rises over the square (`amb_wind.mp3`) | -22 dB, fade in 4 s, fade out 3 s | Weather changes with the threat |
| 5.2 | 3:45.2 | one-shot | SFX | Light stairs fold down, step tones (`k_bell.wav`) | -21 dB | Otherworldly, precise |
| 5.3 | 3:54.0 | 40 s | MUS | Krell's theme (dark, tense) (`krell_theme.mp3`) | -10 dB, fade in 2 s, fade out 4 s | The villain's theme, first statement |
| 5.3 | 3:54.0 | 14 s | SFX | Gauntlet and visor hum as he descends (`krell_hum.mp3`) | -21 dB, fade in 2 s, fade out 2 s | His signature sound |
| 5 | 3:58.5 | one-shot | DLG | Krell: Citizens. Do not be afraid. I have come to save you. (`line_22.flac`) | +0 dB | line 22 (cold) |
| 5.3 | 4:03.2 | one-shot | SFX | Gauntlet bolt into the clockmaker upper floor (`electric_zap2.mp3`) | -13 dB | He shows what "save you" means |
| 5.3 | 4:03.3 | one-shot | SFX | The wall breaks: clockmaker upper floor (`stone_crumble.mp3`) | -11 dB | The city broken before the fight |
| 5.3 | 4:04.4 | one-shot | SFX | Gauntlet bolt into the clockmaker shop window (`electric_zap2.mp3`) | -13 dB | He shows what "save you" means |
| 5.3 | 4:04.5 | one-shot | SFX | The wall breaks: clockmaker shop window (`glass_smash2.mp3`) | -11 dB | The city broken before the fight |
| 5.3 | 4:04.6 | 9 s | SFX | Fires take hold in the broken shops (`fire.wav`) | -19 dB, fade in 1.5 s, fade out 3 s | The street burning from here on |
| 5.3 | 4:05.0 | 8 s | AMB | Screams across the square (`crowd_scream.mp3`) | -16 dB, fade in 0.5 s, fade out 3 s | Panic, under Krell |
| 5.3 | 4:05.8 | one-shot | SFX | Gauntlet bolt into the Fine Print upper floor (`electric_zap2.mp3`) | -13 dB | He shows what "save you" means |
| 5.3 | 4:05.9 | one-shot | SFX | The wall breaks: Fine Print upper floor (`stone_crumble.mp3`) | -11 dB | The city broken before the fight |
| 5.3 | 4:06.9 | one-shot | SFX | Last bolt into the cobbles (`electric_zap.mp3`) | -13 dB | At their feet |
| 5.3 | 4:07.0 | one-shot | SFX | Crater in the cobbles (`boom.mp3`) | -11 dB | Weight |
| 5 | 4:11.0 | one-shot | DLG | Guard: Sir, any gathering over twelve people needs a perm— (`line_23.flac`) | +0 dB | line 23 (angry) |
| 5.4 | 4:12.0 | 3 s | SFX | Gravity core: the Guard floats up (`pw_hum.wav`) | -22 dB, fade out 0.5 s | Power shown without cruelty |
| 5.4 | 4:16.0 | one-shot | SFX | Guard settles on the lamppost (soft) (`metal_clang.mp3`) | -19 dB | Starts the lamppost runner |
| 5 | 4:17.5 | one-shot | DLG | Guard: ...I'll come back to that. (`line_24.flac`) | +0 dB | line 24 (tired) |
| 5.5 | 4:27.0 | one-shot | SFX | Visor scan locks: ping (`k_ping.wav`) | -13 dB | Act-out: "An anomaly." |
| 5 | 4:28.0 | one-shot | DLG | Krell: Interesting. An anomaly. (`line_25.flac`) | +0 dB | line 25 (cold) |
| 6.1 | 4:34.0 | 10 s | AMB | Crowd screaming, running (`crowd_scream.mp3`) | -16 dB, fade out 4 s | Panic |
| 6.1 | 4:34.0 | 50 s | MUS | Dark war braams over the ruins (`war_braams.mp3`) | -12 dB, fade in 1 s, fade out 3 s | Invasion: deep and menacing |
| 6.1 | 4:36.0 | 30 s | SFX | Keepers' heavy mechanical march (`keeper_march.mp3`) | -17 dB, fade out 2 s, loop | Keepers advancing |
| 6 | 4:37.0 | one-shot | DLG | Brick: Everybody out! Out! Sorry! Sorry! ...Not sorry. (`line_26.flac`) | +0 dB | line 26 (shout) |
| 6.1 | 4:40.0 | one-shot | SFX | Iron gate strains under Brick (`gate_creak.mp3`) | -13 dB | Brick holding the gate |
| 6 | 4:46.0 | one-shot | DLG | Dot: Forty-one, forty-two. Brick, eight more! (`line_27.flac`) | +0 dB | line 27 (determined) |
| 6.1 | 4:52.0 | one-shot | SFX | Keeper hits the gate bars (`metal_clang2.mp3`) | -11 dB | Brick takes it |
| 6.1 | 4:53.4 | one-shot | SFX | Second blow on the gate (`metal_clang.mp3`) | -12 dB | Brick holds |
| 6.1 | 4:54.6 | one-shot | SFX | Brick punches back through the bars (`hit2.wav`) | -14 dB | He answers |
| 6.1 | 4:54.6 | one-shot | SFX | Brass rings under the blow (`metal_clang.mp3`) | -18 dB | Keepers are metal |
| 6 | 4:55.0 | one-shot | DLG | Brick: I can do... eight more... (`line_28.flac`) | +0 dB | line 28 (sad) |
| 6.2 | 5:10.0 | one-shot | SFX | Mina's camera shutter (`k_shutter.wav`) | -13 dB | Clue plant: she records the tell |
| 6.2 | 5:12.0 | 2 s | SFX | Gauntlet swap whine (2 s white tell) (`pw_charge.wav`) | -17 dB, fade out 0.3 s | The tell must be audible too |
| 7.1 | 5:24.0 | 50 s | AMB | Wind in the square (`amb_wind.mp3`) | -26 dB, fade in 0.5 s, fade out 2 s | Continuity |
| 7.1 | 5:26.0 | one-shot | SFX | Badge flips up (brass glint) (`coin_flip.mp3`) | -21 dB | Human comedy: "Unlicensed universe entry" |
| 7 | 5:27.0 | one-shot | DLG | Fine: Sovereign whoever-you-are. You're under arrest. (`line_29.flac`) | +0 dB | line 29 (determined) |
| 7 | 5:32.0 | one-shot | DLG | Krell: On what charge? (`line_30.flac`) | +0 dB | line 30 (cold) |
| 7 | 5:34.2 | one-shot | DLG | Fine: Unlicensed... universe entry. (`line_31.flac`) | +0 dB | line 31 (neutral) |
| 7 | 5:37.6 | one-shot | DLG | Krell: You have a law for that? (`line_32.flac`) | +0 dB | line 32 (amused) |
| 7 | 5:40.2 | one-shot | DLG | Fine: I'm writing it now. (`line_33.flac`) | +0 dB | line 33 (amused) |
| F1 | 5:44.0 | 20 s | MUS | Boss battle loop (`boss_battle.mp3`) | -10 dB, fade in 0.3 s, fade out 1.5 s | Round one |
| F1 | 5:44.6 | one-shot | SFX | Fine's dash (`whoosh.mp3`) | -13 dB | First strike |
| 07 | 5:45.2 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| 07 | 5:45.6 | one-shot | SFX | Blocked (`hit1.wav`) | -19 dB | Guard takes it |
| F1 | 5:46.8 | one-shot | SFX | Krell catches the fist (grip) (`bodyhit1.mp3`) | -15 dB | Punch catch |
| 07 | 5:47.3 | one-shot | SFX | Hit (vil on ins, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| 07 | 5:48.2 | one-shot | SFX | Hit (vil on ins, grade 3) (`bodyhit2.mp3`) | -11 dB | Every blow is heard |
| F1 | 5:50.0 | 3 s | SFX | Fire cone roars (`fire_whoosh.mp3`) | -11 dB, fade out 0.6 s | The hero loses honestly |
| F1 | 5:50.4 | one-shot | SFX | Heavy hit (hit-stop + bass on resume) (`hit4.wav`) | -9 dB | Every hit felt |
| F1 | 5:52.0 | one-shot | SFX | Fine rolls across the cobbles (`bodyfall.mp3`) | -11 dB | The fall |
| 7.3 | 6:04.0 | 4 s | SFX | Smoke off the coat (`sizzle.mp3`) | -21 dB, fade out 2 s | Aftermath; quiet |
| 7 | 6:06.0 | one-shot | DLG | Krell: Rest, Inspector. I'll fix your world for you. (`line_34.flac`) | +0 dB | line 34 (cold) |
| 8.1 | 6:14.0 | 40 s | AMB | Smoke and low wind over the cobbles (`amb_wind.mp3`) | -28 dB, fade in 0.5 s, fade out 1 s | Ambience holds through the whole scene (memory beat included, filtered in pass B) |
| 8.1 | 6:14.0 | 12 s | MUS | Sad piano, distant (`sad_piano.mp3`) | -14 dB, fade in 2 s, fade out 1 s | The decision, at ground level |
| 8.2 | 6:26.0 | 5.5 s | MUS | Family theme, warm, filtered (memory) (`family_theme.mp3`) | -12 dB, fade in 0.4 s, fade out 0.8 s; memory vignette: low-pass 2.5 kHz in pass B | The promise: "Only when there's no other way." |
| 8.2 | 6:26.0 | 5 s | SFX | A slower, older tick under the memory (`clock_tick.mp3`) | -23 dB | Ties the watch to Gramps |
| 8 | 6:26.8 | one-shot | DLG | Young Gramps: Only when there's no other way. (`line_35.flac`) | +0 dB | line 35 (tender) |
| 8.3 | 6:31.0 | one-shot | SFX | CLICK (`w_click.wav`) | -7 dB | The power reveal |
| 8.3 | 6:31.2 | 4 s | ANIME | Power-up rising whoosh into the gold ring **[ANIME]** (`anime_riser.mp3`) | -11 dB, fade out 0.5 s; source: Freesound CC BY (original_sound); one line to remove | Homage: the transformation power-up rise (original recording, no voice) |
| 8.3 | 6:33.0 | 4 s | SFX | Fire parts around him (he walks through) (`fire_whoosh.mp3`) | -13 dB, fade in 0.2 s, fade out 1 s | Untouched |
| 8 | 6:40.0 | one-shot | DLG | Brick: ...Since when can he do that? (`line_36.flac`) | +0 dB | line 36 (surprised) |
| 8.4 | 6:46.0 | 8 s | MUS | (near-silence under Mina's MCU) (`sad_piano.mp3`) | -22 dB, fade in 0.5 s, fade out 2 s | Trust crack; let the face carry it |
| F2 | 6:54.0 | one-shot | SFX | The scorched coat thumps down (`cloth.mp3`) | -11 dB | Stare-down in silence |
| F2 | 6:56.0 | 106 s | MUS | Heroic battle score (`boss_battle.mp3`) | -12 dB, fade in 2 s, fade out 4 s | Round two: he is learning |
| F2 | 6:56.0 | 108 s | AMB | Smoke and wind (`amb_wind.mp3`) | -28 dB, fade in 1 s, fade out 3 s, loop | Continuity |
| F2 | 7:00.0 | 3 s | SFX | Fire passes around him (`fire_whoosh.mp3`) | -13 dB, fade out 0.6 s | Adapted |
| F2 | 7:06.0 | one-shot | SFX | Block spark (`pw_shieldhit.wav`) | -11 dB | Flurry |
| F2 | 7:06.4 | one-shot | SFX | Block spark (`pw_shieldhit.wav`) | -11 dB | Flurry |
| F2 | 7:07.0 | one-shot | SFX | Body blow (`hit2.wav`) | -11 dB | Flurry |
| F2 | 7:07.6 | one-shot | SFX | HERO HIT: the hook turns Krell's helm (`hit4.wav`) | -8 dB | Flurry |
| 09 | 7:13.4 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| 09 | 7:13.9 | one-shot | SFX | Hit (ins on vil, grade 2) (`bodyhit1.mp3`) | -14 dB | Every blow is heard |
| F2 | 7:14.0 | 2 s | SFX | Swap tell (white, 2 s) to frost (`pw_charge.wav`) | -17 dB | The tell |
| F2 | 7:17.0 | one-shot | SFX | Frost locks his legs (`ice_crack.mp3`) | -10 dB | Ice crack |
| 09 | 7:17.1 | one-shot | SFX | Hit (vil on ins, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| F2 | 7:22.0 | one-shot | SFX | CLICK, then the ice shatters off (`w_click.wav`) | -8 dB | The rule shown again |
| F2 | 7:22.3 | one-shot | SFX | Ice shatter (`ice_crack.mp3`) | -11 dB | Freedom |
| 09 | 7:25.1 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| F2 | 7:25.2 | one-shot | SFX | Krell's cross misses: Fine weaves under it (`whoosh.mp3`) | -17 dB | Dodge |
| 09 | 7:26.4 | one-shot | SFX | Blocked (`hit1.wav`) | -19 dB | Guard takes it |
| F2 | 7:26.4 | one-shot | SFX | Forearm parry of the haymaker (`pw_shieldhit.wav`) | -13 dB | Block |
| 09 | 7:27.1 | one-shot | SFX | Hit (ins on vil, grade 1) (`hit2.wav`) | -18 dB | Every blow is heard |
| F2 | 7:27.1 | one-shot | SFX | Counter punch into the opening (`hit2.wav`) | -11 dB | Answer |
| F2 | 7:32.0 | one-shot | SFX | Fist vs gauntlet clash (`clash1.mp3`) | -9 dB | Exchange 3 |
| 09 | 7:35.1 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| 09 | 7:36.0 | one-shot | SFX | Hit (ins on vil, grade 2) (`bodyhit1.mp3`) | -14 dB | Every blow is heard |
| 09 | 7:36.5 | one-shot | SFX | Hit (vil on ins, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| F2 | 7:40.0 | one-shot | SFX | Lightning drops him to one knee (`electric_zap.mp3`) | -9 dB | Hero hit on Fine |
| F2 | 7:40.2 | one-shot | SFX | Thunder tail (`thunder_roll.mp3`) | -15 dB | Weight |
| 9 | 7:45.0 | one-shot | DLG | Mina: He has to get hit first. Every time. He has to get hurt first. (`line_37.flac`) | +0 dB | line 37 (crying) |
| F2 | 7:58.0 | one-shot | SFX | CLICK; he stands (`w_click.wav`) | -8 dB | Finisher of the round |
| 09 | 8:09.0 | one-shot | SFX | Blocked (`hit1.wav`) | -19 dB | Guard takes it |
| 09 | 8:10.0 | one-shot | SFX | Hit (ins on vil, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| F2 | 8:12.4 | one-shot | SFX | Fine catches Krell's cross (grip) (`bodyhit1.mp3`) | -15 dB | Punch catch |
| 09 | 8:13.3 | one-shot | SFX | Hit (ins on vil, grade 3) (`bodyhit2.mp3`) | -11 dB | Every blow is heard |
| F2 | 8:13.3 | one-shot | SFX | Haymaker: Krell flies into the clockmaker's wall (`hit4.wav`) | -10 dB | Toss |
| 09 | 8:13.9 | one-shot | SFX | Body hits the ground (`body_fall.mp3`) | -13 dB | Weight |
| F2 | 8:14.0 | one-shot | SFX | The shopfront breaks around him (`smash.wav`) | -11 dB | Environment destruction |
| F2 | 8:14.1 | one-shot | SFX | Masonry falls on him (`stone_crumble.mp3`) | -13 dB | Weight |
| F2 | 8:20.0 | 10 s | SFX | Visor begins to glow (`krell_hum.mp3`) | -21 dB, fade in 2 s, fade out 2 s | Into Scene 10 |
| 10.1 | 8:44.0 | 60 s | AMB | The wind drops; distant city (`amb_street.mp3`) | -20 dB, fade in 2 s, fade out 2 s, loop | Late afternoon, uneasy calm |
| 10.1 | 8:48.0 | one-shot | SFX | HUD scan over Fine (`scifi_scan.mp3`) | -19 dB | Krell studies him |
| 10.2 | 9:04.0 | 14 s | MUS | Threat drone swells (`threat_drone.mp3`) | -8 dB, fade in 3 s, fade out 2 s | "Then I will wound what you love." |
| 10 | 9:04.5 | one-shot | DLG | Krell: Adaptive response. Triggered by injury. You adapt to what wounds you. (`line_38.flac`) | +0 dB | line 38 (cold) |
| 10 | 9:13.0 | one-shot | DLG | Krell: Then I will wound what you love. (`line_39.flac`) | +0 dB | line 39 (cold) |
| 10.3 | 9:18.0 | 26 s | MUS | Krell's theme (second statement) (`krell_theme.mp3`) | -12 dB, fade in 1 s, fade out 3 s | Deadline set |
| 10 | 9:20.0 | one-shot | DLG | Mayor: Stop! Stop! The town hall is yours. Just... stop. (`line_40.flac`) | +0 dB | line 40 (scared) |
| 10 | 9:27.5 | one-shot | DLG | Krell: Wise. Bring me the watch by midnight, Inspector. Or I take your town one street at a time. (`line_41.flac`) | +0 dB | line 41 (cold) |
| 10.3 | 9:36.5 | one-shot | SFX | The tower clock restarts: one bell (`tower_bell.mp3`) | -11 dB | Ticking clock to midnight |
| 10.3 | 9:37.5 | 6 s | SFX | Clock ticking again (`clock_tick.mp3`) | -17 dB, fade out 1 s | Deadline |
| 10.3 | 9:40.0 | 8 s | SFX | Keepers march into the hall (`keeper_march.mp3`) | -19 dB, fade out 2 s, loop | Occupation |
| 11.1 | 9:43.6 | 70 s | AMB | Evening living room (`amb_living.mp3`) | -20 dB, fade in 0.4 s, fade out 2 s, loop | New location: home, but tense |
| 11.1 | 9:44.0 | 70 s | AMB | First rain on the windows (faint) (`amb_rain.mp3`) | -28 dB, fade in 10 s, fade out 2 s | Weather turning |
| 11 | 9:48.0 | one-shot | DLG | Mina: How long? (`line_42.flac`) | +0 dB | line 42 (quiet) |
| 11 | 9:50.0 | one-shot | DLG | Fine: Since I was Pip's age. (`line_43.flac`) | +0 dB | line 43 (sad) |
| 11 | 9:55.0 | one-shot | DLG | Mina: Twenty-five years. Our whole marriage. (`line_44.flac`) | +0 dB | line 44 (angry) |
| 11 | 9:59.5 | one-shot | DLG | Fine: Telling you made you a target. (`line_45.flac`) | +0 dB | line 45 (sad) |
| 11.1 | 10:00.0 | 50 s | MUS | Sad piano (enters only when Mina breaks) (`sad_piano_long.mp3`) | -16 dB, fade in 6 s, fade out 4 s; silent under the first half of the argument | The relationship conflict |
| 11 | 10:05.0 | one-shot | DLG | Mina: We were already a target. We're your family. That's what a target is. (`line_46.flac`) | +0 dB | line 46 (angry) |
| 11.2 | 10:44.0 | 2 s | SFX | Pip takes off the paper hat (paper rustle) (`cloth.mp3`) | -23 dB | Pip as witness |
| 12.1 | 10:53.6 | 70 s | AMB | Kitchen at night (`amb_kitchen.mp3`) | -18 dB, fade in 0.4 s, fade out 1.5 s, loop | The quiet scene |
| 12.1 | 10:54.0 | 70 s | AMB | Rain on the kitchen window (`amb_rain.mp3`) | -24 dB, fade in 2 s, fade out 2 s | Storm coming |
| 12.1 | 10:56.0 | 44 s | MUS | Family theme, warm (`family_theme.mp3`) | -16 dB, fade in 3 s, fade out 3 s | Relief |
| 12 | 10:57.0 | one-shot | DLG | Chef: Nobody plans on an empty stomach. (`line_47.flac`) | +0 dB | line 47 (happy) |
| 12.1 | 11:00.0 | 10 s | SFX | Soup ladled, spoons in bowls (`spoon_bowl.mp3`) | -19 dB, fade out 2 s | The table |
| 12.1 | 11:18.0 | 3 s | SFX | Brick's 4th bowl (`spoon_bowl.mp3`) | -17 dB | "Sorry. It's very good soup." |
| 12 | 11:18.5 | one-shot | DLG | Brick: Sorry. It's very good soup. (`line_48.flac`) | +0 dB | line 48 (happy) |
| 12 | 11:26.5 | one-shot | DLG | Dot: Mina's photo. Every core swap takes two seconds. White light. For two seconds he has nothing. (`line_49.flac`) | +0 dB | line 49 (determined) |
| 12.2 | 11:30.0 | one-shot | SFX | Salt shakers moved as the plan (`salt_clink.mp3`) | -19 dB | Object reveal |
| 12 | 11:35.5 | one-shot | DLG | Mina: And every attack he's never used is one you have to bleed for. (`line_50.flac`) | +0 dB | line 50 (sad) |
| 12 | 11:41.0 | one-shot | DLG | Dot: So we don't let him choose. Brick keeps the Keepers busy. I ring the tower bell: the sound wave should scramble his visor so he can't scan you. Mina blinds him on my signal. (`line_51.flac`) | +0 dB | line 51 (determined) |
| 12 | 11:52.3 | one-shot | DLG | Fine: No. I go alone. (`line_52.flac`) | +0 dB | line 52 (determined) |
| 12.4 | 11:54.0 | 10 s | MUS | Piano under Gramps (`sad_piano.mp3`) | -16 dB, fade in 1 s, fade out 2 s | "Standing with someone." |
| 12 | 11:55.5 | one-shot | DLG | Pip: Can I— (`line_53.flac`) | +0 dB | line 53 (excited) |
| 12 | 11:56.3 | one-shot | DLG | Fine: No. (`line_54.flac`) | +0 dB | line 54 (angry) |
| 12 | 11:57.1 | one-shot | DLG | Gramps: That watch was never meant to make you strong, son. It was meant to keep you standing. Standing with someone. (`line_55.flac`) | +0 dB | line 55 (tender) |
| 13.1 | 12:03.6 | 25 s | AMB | Rain on the bedroom window (`amb_rain.mp3`) | -16 dB, fade in 0.4 s, fade out 1 s | Night |
| 13.1 | 12:06.0 | 3 s | SFX | Hat on, slingshot into a pocket (`cloth.mp3`) | -21 dB | The silent choice |
| 13.1 | 12:20.0 | one-shot | SFX | Window slides open; rain gets louder (`window_open.mp3`) | -13 dB | He climbs out |
| 14.1 | 12:28.6 | 65 s | AMB | Steady rain on the plaza (`amb_rain.mp3`) | -12 dB, fade in 0.4 s, loop | Weather |
| 14.1 | 12:29.0 | 15 s | MUS | Krell's theme (third statement) (`krell_theme.mp3`) | -12 dB, fade in 1 s, fade out 2 s | "You came alone." |
| 14 | 12:34.0 | one-shot | DLG | Krell: You came alone. You people always do. (`line_56.flac`) | +0 dB | line 56 (cold) |
| F3 | 12:44.0 | 48 s | MUS | Battle score, faster section (`boss_battle.mp3`) | -11 dB, fade in 0.5 s, fade out 0.06 s; hard cut on "Look behind you." (13:32) | The fake victory |
| F3 | 12:47.0 | one-shot | SFX | Lightning passes around him (`electric_zap2.mp3`) | -13 dB | Adapted |
| F3 | 12:55.0 | one-shot | SFX | Frost: adapted (`ice_chip.mp3`) | -13 dB | Adapted |
| F3 | 13:02.0 | 3 s | SFX | Fire hisses off the puddles (`sizzle.mp3`) | -13 dB, fade out 1 s | Fire skipped off wet ground |
| F3 | 13:08.0 | one-shot | SFX | Flurry up the steps (`pw_shieldhit.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:08.5 | one-shot | SFX | Flurry up the steps (`pw_shieldhit.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:09.0 | one-shot | SFX | Flurry up the steps (`hit2.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:09.6 | one-shot | SFX | Flurry up the steps (`hit3.wav`) | -11 dB | 5-strike flurry |
| F3 | 13:10.3 | one-shot | SFX | Flurry up the steps (`hit1.wav`) | -11 dB | 5-strike flurry |
| 14 | 13:10.9 | one-shot | SFX | Blocked (`hit1.wav`) | -19 dB | Guard takes it |
| F3 | 13:10.9 | one-shot | SFX | Forearm parry of Krell's answer (`pw_shieldhit.wav`) | -13 dB | Block |
| 14 | 13:13.5 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| F3 | 13:20.0 | one-shot | SFX | HERO HIT: pinned to the pillar (`hit4.wav`) | -8 dB | The pin |
| F3 | 13:20.1 | one-shot | SFX | Stone dust from the pillar (`stone_crumble.mp3`) | -13 dB | Weight |
| 14 | 13:25.5 | one-shot | DLG | Fine: It's over. (`line_57.flac`) | +0 dB | line 57 (tired) |
| 14 | 13:29.0 | one-shot | DLG | Krell: Look behind you. (`line_58.flac`) | +0 dB | line 58 (amused) |
| 15.1 | 13:34.0 | 60 s | AMB | Rain (`amb_rain.mp3`) | -12 dB, loop | Continuity |
| 15.1 | 13:36.0 | 2 s | SFX | Keeper lantern beam hum (`krell_hum.mp3`) | -21 dB | Pip is seen |
| 15.1 | 13:38.0 | 1.2 s | SFX | Pip slips on the wet roof (`steps_stone.mp3`) | -15 dB | The slip |
| 15.1 | 13:40.2 | 3.2 s | SFX | Gravity blast at Pip (slowed: slow motion) (`pw_hum.wav`) | -11 dB | The threat aimed at the child |
| 15.1 | 13:40.3 | one-shot | SFX | Fine dives in, slowed (`pw_whoosh.wav`) | -15 dB | Slow motion |
| 15.1 | 13:44.2 | one-shot | SFX | Fine smashed into the fountain (`fountain_splash.mp3`) | -8 dB | He takes it for Pip |
| 15.1 | 13:44.3 | one-shot | SFX | Fountain cracks (`stone_crumble.mp3`) | -11 dB | Weight |
| 15.1 | 13:45.2 | one-shot | SFX | Pip falls off the roof (`body_fall.mp3`) | -9 dB | The dark moment |
| 15.2 | 14:05.0 | 17 s | MUS | Sad piano enters late, very soft (`sad_piano.mp3`) | -18 dB, fade in 4 s, fade out 4 s; music out for the first 11 s of 15.2 (rain only) | "Sorry. I wanted to help." |
| 15 | 14:05.0 | one-shot | DLG | Fine: Pip. Pip. Look at me. (`line_59.flac`) | +0 dB | line 59 (crying) |
| 15 | 14:10.5 | one-shot | DLG | Pip: Sorry. I wanted to help. (`line_60.flac`) | +0 dB | line 60 (crying) |
| 15.3 | 14:22.0 | 12 s | MUS | Krell's theme, low, as he leaves (`krell_theme.mp3`) | -18 dB, fade in 1.5 s, fade out 3 s | "Midnight, Inspector." |
| 15.3 | 14:22.0 | 6 s | SFX | Krell walks away (heavy, slow) (`keeper_march.mp3`) | -21 dB, fade out 2 s | "Midnight, Inspector." |
| 15 | 14:24.0 | one-shot | DLG | Krell: Midnight, Inspector. You know where. (`line_61.flac`) | +0 dB | line 61 (cold) |
| 16.1 | 14:34.0 | 30 s | AMB | Rain (`amb_rain.mp3`) | -14 dB, fade out 1 s | Continuity |
| 16.1 | 14:34.0 | 4 s | SFX | The family running in (`steps_stone.mp3`) | -17 dB | They come |
| 16.1 | 14:40.0 | 24 s | MUS | Family theme returns (`family_theme.mp3`) | -14 dB, fade in 4 s, fade out 2 s | Fine lets them in |
| 16 | 14:40.0 | one-shot | DLG | Fine: I can't do this alone. (`line_62.flac`) | +0 dB | line 62 (crying) |
| 16 | 14:45.4 | one-shot | DLG | Mina: You never had to. (`line_63.flac`) | +0 dB | line 63 (tender) |
| 16.2 | 14:56.0 | one-shot | SFX | Watch ticks under both their hands (`w_tick.wav`) | -17 dB | "Then don't." |
| 16 | 14:56.5 | one-shot | DLG | Gramps: Then don't. (`line_64.flac`) | +0 dB | line 64 (tender) |
| F4 | 15:04.0 | 50 s | AMB | Storm at midnight (`amb_storm.mp3`) | -14 dB, loop | Climax weather |
| F4 | 15:04.0 | 48 s | MUS | Battle score, full (`boss_battle.mp3`) | -10 dB, fade in 1 s, fade out 2 s | Every family member gets a beat |
| F4 | 15:06.0 | one-shot | SFX | Thunder (not under the line) (`thunder_roll.mp3`) | -13 dB | Storm |
| 16 | 15:06.0 | one-shot | DLG | Dot: Two seconds. Brick, make him need them. (`line_65.flac`) | +0 dB | line 65 (determined) |
| 16 | 15:10.5 | one-shot | DLG | Brick: Sorry in advance. (`line_66.flac`) | +0 dB | line 66 (amused) |
| 17 | 15:14.1 | one-shot | SFX | Hit (bri on kp1, grade 3) (`hit3.wav`) | -11 dB | Every blow is heard |
| 17 | 15:14.1 | one-shot | SFX | Brass rings under the blow (`metal_clang.mp3`) | -15 dB | Keepers are metal |
| 17 | 15:14.9 | one-shot | SFX | Blocked (`hit1.wav`) | -19 dB | Guard takes it |
| 17 | 15:15.3 | one-shot | SFX | Hit (bri on kp2, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| 17 | 15:15.3 | one-shot | SFX | Brass rings under the blow (`metal_clang.mp3`) | -18 dB | Keepers are metal |
| 17 | 15:15.7 | one-shot | SFX | Hit (bri on kp2, grade 3) (`bodyhit2.mp3`) | -11 dB | Every blow is heard |
| 17 | 15:15.7 | one-shot | SFX | Brass rings under the blow (`metal_clang2.mp3`) | -15 dB | Keepers are metal |
| 17 | 15:16.0 | one-shot | DLG | Brick: Sorry! Sorry! ...Not sorry. (`line_67.flac`) | +0 dB | line 67 (shout) |
| 17 | 15:16.9 | one-shot | SFX | Keeper breaks apart (`smash.wav`) | -12 dB | Scrap |
| 17 | 15:17.5 | one-shot | SFX | Keeper breaks apart (`smash.wav`) | -12 dB | Scrap |
| 17 | 15:18.6 | one-shot | SFX | Hit (kp3 on bri, grade 1) (`hit1.wav`) | -18 dB | Every blow is heard |
| 17 | 15:20.3 | one-shot | SFX | Hit (bri on kp3, grade 3) (`bodyhit2.mp3`) | -11 dB | Every blow is heard |
| 17 | 15:20.3 | one-shot | SFX | Brass rings under the blow (`metal_clang2.mp3`) | -15 dB | Keepers are metal |
| 17 | 15:21.6 | one-shot | SFX | Keeper breaks apart (`smash.wav`) | -12 dB | Scrap |
| F4 | 15:22.0 | one-shot | SFX | Dot hauls the bell: BONG (`tower_bell.mp3`) | -5 dB | The plan works |
| F4 | 15:22.1 | 2 s | SFX | Krell's HUD fills with static (`scifi_scan.mp3`) | -17 dB | His sight is jammed |
| 17 | 15:25.2 | one-shot | SFX | Swing misses (`whoosh.mp3`) | -21 dB | Near miss |
| 17 | 15:26.1 | one-shot | SFX | Hit (gra on kp4, grade 2) (`hit2.wav`) | -14 dB | Every blow is heard |
| 17 | 15:26.1 | one-shot | SFX | Brass rings under the blow (`metal_clang.mp3`) | -18 dB | Keepers are metal |
| 17 | 15:26.7 | one-shot | SFX | Hit (gra on kp4, grade 2) (`bodyhit1.mp3`) | -14 dB | Every blow is heard |
| 17 | 15:26.7 | one-shot | SFX | Brass rings under the blow (`metal_clang2.mp3`) | -18 dB | Keepers are metal |
| 17 | 15:27.6 | one-shot | DLG | Gramps: Mind the step. (`line_68.flac`) | +0 dB | line 68 (amused) |
| 17 | 15:28.4 | one-shot | SFX | Hit (gra on kp4, grade 3) (`hit3.wav`) | -11 dB | Every blow is heard |
| 17 | 15:28.4 | one-shot | SFX | Brass rings under the blow (`metal_clang.mp3`) | -15 dB | Keepers are metal |
| 17 | 15:29.6 | one-shot | SFX | Keeper breaks apart (`smash.wav`) | -12 dB | Scrap |
| F4 | 15:33.0 | one-shot | SFX | Mina's FLASH hits the visor (`camera_flash.mp3`) | -8 dB | Mina's beat |
| F4 | 15:44.0 | one-shot | SFX | Fused fire+gravity blast (`pw_blast.wav`) | -8 dB | Krell cornered |
| F4 | 15:45.0 | one-shot | SFX | Fine drops into the puddle (`fountain_splash.mp3`) | -11 dB | Into 18.1 |
| 18.1 | 15:54.0 | 40 s | AMB | Storm (same as the cold open) (`amb_storm.mp3`) | -14 dB, fade out 3 s, loop | The promise paid off: it rhymes |
| 18.1 | 15:54.0 | 14 s | MUS | Threat drone (as in 1.1) (`threat_drone.mp3`) | -16 dB, fade out 2 s | Rhyme with the opening |
| 18 | 15:59.0 | one-shot | DLG | Fine: One turn is all I need. (`line_69.flac`) | +0 dB | line 69 (determined) |
| 18.2 | 16:08.0 | one-shot | SFX | CLICK (now ticking forward) (`w_click.wav`) | -7 dB | Mirror of 1.2 |
| 18.2 | 16:08.2 | 5 s | SFX | Forward tick (`clock_tick.mp3`) | -13 dB, fade out 1 s | The payoff |
| F5 | 16:10.0 | 19.9 s | MUS | Climax anthem (`climax_anthem.mp3`) | -11 dB, fade in 0.5 s, fade out 0.06 s; drops 60 ms before the hit (16:30.0) | Finisher: family-earned opening |
| F5 | 16:14.0 | 6 s | SFX | Fused beam roars and bends around him (`pw_laser.wav`) | -13 dB, fade out 1 s | Adapted |
| F5 | 16:24.0 | 2 s | SFX | White tell: he's switching (`pw_charge.wav`) | -15 dB | Pip's line |
| 18 | 16:24.5 | one-shot | DLG | Pip: Dad! The white light! He's switching! (`line_70.flac`) | +0 dB | line 70 (shout) |
| F5 | 16:30.1 | one-shot | SFX | HERO HIT: the gauntlet shatters (`glass_smash.mp3`) | -5 dB | Finisher |
| F5 | 16:30.1 | one-shot | SFX | Shockwave sub boom, delayed tail (`boom.mp3`) | -9 dB | Weight |
| F5 | 16:30.5 | one-shot | SFX | Gems and shards tinkle on the cobbles (`glass_tinkle.mp3`) | -15 dB | The cores scatter; one into the gutter |
| 19.1 | 16:34.0 | 40 s | AMB | Rain easing (`amb_rain.mp3`) | -16 dB, fade out 10 s | Rain easing |
| 19.1 | 16:36.0 | 10 s | SFX | Cracked visor projection flickers (`krell_hum.mp3`) | -23 dB, fade in 1 s, fade out 2 s | His dying world |
| 19.2 | 16:46.0 | 28 s | MUS | Sad piano for Krell (`sad_piano_long.mp3`) | -16 dB, fade in 2 s, fade out 3 s | "Thirty days..." |
| 19 | 16:47.0 | one-shot | DLG | Krell: Thirty days. My world has thirty days. I conquered it to keep it alive. It wasn't enough. (`line_71.flac`) | +0 dB | line 71 (tired) |
| 19 | 17:00.3 | one-shot | DLG | Fine: Then stop fighting us. Let us help. (`line_72.flac`) | +0 dB | line 72 (tender) |
| 19 | 17:04.2 | one-shot | DLG | Krell: Help? You couldn't even protect one boy without falling into a fountain. (`line_73.flac`) | +0 dB | line 73 (angry) |
| 19.3 | 17:06.0 | one-shot | SFX | Light stairs, step tones as he climbs (`k_bell.wav`) | -23 dB | He is gone |
| 19 | 17:10.4 | one-shot | DLG | Krell: This was never about your town, Inspector. (`line_74.flac`) | +0 dB | line 74 (cold) |
| 20.1 | 17:14.0 | 35 s | AMB | Birds after rain, drying puddles (`amb_birds_after_rain.mp3`) | -16 dB, fade out 2 s, loop | Relief |
| 20.1 | 17:14.0 | 6 s | SFX | Townsfolk sweeping (`broom_sweep.mp3`) | -21 dB, fade out 2 s, loop | The town rebuilds |
| 20.1 | 17:17.0 | 30 s | MUS | Family theme, full (`family_theme.mp3`) | -14 dB, fade in 2 s, fade out 4 s | Relief, home |
| 20 | 17:17.5 | one-shot | DLG | Guard: Can someone get me down? It's been twelve hours. (`line_75.flac`) | +0 dB | line 75 (tired) |
| 20.1 | 17:23.0 | one-shot | MEME | Sad trombone on "It's been twelve hours." **[MEME]** (`meme_trombone.mp3`) | -17 dB; source: Freesound CC0 (kirbydx); one line to remove | Runner payoff: the Guard still on the lamppost |
| 20 | 17:26.0 | one-shot | DLG | Brick: Sorry. (`line_76.flac`) | +0 dB | line 76 (amused) |
| 20 | 17:32.0 | one-shot | DLG | Pip: So... partners? (`line_77.flac`) | +0 dB | line 77 (quiet) |
| 20.2 | 17:33.0 | one-shot | SFX | Magnifying glass catches the light (`k_bell.wav`) | -23 dB | "Partners." |
| 20 | 17:36.5 | one-shot | DLG | Fine: Partners. (`line_78.flac`) | +0 dB | line 78 (tender) |
| 20.3 | 17:43.0 | one-shot | SFX | The second hand ticks backwards once (`w_tick.wav`) | -11 dB; music ducks -12 dB 17:42-17:46 | Re-plants the mystery |
| 21.1 | 17:49.0 | 14 s | AMB | Birds thin out as the hum grows (`amb_birds_after_rain.mp3`) | -18 dB, fade out 10 s | Continuity into the cliffhanger |
| 21.1 | 17:49.0 | 12 s | SFX | The scar hums (`krell_hum.mp3`) | -19 dB, fade in 3 s | Cliffhanger begins |
| 21.1 | 17:52.0 | one-shot | SFX | The scar splits into two lights (`ice_crack.mp3`) | -17 dB | Cell-like split |
| 21.2 | 17:55.0 | 24 s | MUS | Airy choir as the sky fills with lights (`sky_choir.mp3`) | -10 dB, fade in 6 s, fade out 0.06 s; hard cut at 18:19 | The strongest final image |
| 21.2 | 17:58.0 | 21 s | MUS | Threat drone rising under the choir (`threat_drone.mp3`) | -12 dB, fade in 8 s, fade out 0.06 s | "All of them." |
| 21 | 18:05.0 | one-shot | DLG | Dot: How many people are in his world? (`line_79.flac`) | +0 dB | line 79 (quiet) |
| 21 | 18:09.5 | one-shot | DLG | Gramps: All of them. (`line_80.flac`) | +0 dB | line 80 (sad) |
| title | 18:19.0 | one-shot | SFX | One bell on the title card (`tower_bell.mp3`) | -11 dB | Part 2: The Other Sky |
