# Overnight report: "One Turn", Part 1

The director asked (18 Dec, evening) to keep working overnight, resume after usage limits, gate every phase on a clean check
(errors, missing, wrong or out of place), and report everything in the morning. Newest entries at the bottom of each section.

## Status
| Step | State |
|---|---|
| Phase 3: voices re-recorded with the human-sounding engine | done, checked, committed (93664e9) |
| Phase 3 gate check | done: 5 problems found and fixed (below) |
| Phase 4: effects | started |
| Phase 5: alignment | not started |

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
- Loudness range is only 2.8 LU, so quiet and loud moments are close in level. I plan to widen it in alignment (Phase 5).
- The new voices carry Resemble AI's inaudible Perth watermark, which marks the speech as AI-made.

## Log
- **Scenes 1-4 rendered** (picture only, scenes/out/sc01-04.mp4, 22 + 10 + 88 + 74 s); the motion check is OK on all four and the contact sheets look right.
  - Fixed on the way: the scene helper's opening idle pose used each character's *final* x (Fine slid across the frame in scene 4), and a scene with no events crashed the renderer. Both are fixed in scenes/lib.js.
  - **Director's decision needed, scene 4.1:** the engine can't show a carried sofa (or any big carried prop), so Brick's lamppost/sofa gag currently plays as Brick alone looking embarrassed on "Sorry. Sorry." The options are adding a big-prop carry to the engine or rewriting the gag.
