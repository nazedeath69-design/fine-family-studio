
## Round 6: real fights, on the beat

- Fight theme: "Boss Battle Loop #3" by Sirkoto51 (CC BY 4.0), the director's pick, on all four fight cues. Credited in assets/music/CREDITS.md and the video description.
- On the beat: scenes/lib.js `sc.beats` and `sc.on()` time a strike so its contact lands on the nearest beat. Fight cue offsets were then tuned to the rendered hits (F1 3 -> 6, F2 3 -> 12, F3 1 -> 7 hits on a beat, weighted by grade; F4 already 18).
- A sound on every blow: render.sh keeps each render's hit list (scenes/events/); part1_audio_cues.py places a real recorded impact per hit, block, miss, fall and break (brass clang on Keepers). 13 of 14 samples checked real with earshot; clank.wav (uncertain) is not used.
- Any two characters can fight: strike, laser and blast take `to:`. Contact offsets now blend in over 0.2 s instead of jumping.
- sc17: Brick tackles Keeper 1, blocks Keeper 2 and drops it with a hook and uppercut, takes Keeper 3's laser, grabs a scrap pipe (new prop) and smashes it. Gramps ducks, cracks a Keeper with his cane, sweeps it ("Mind the step") and finishes it on the ground. Lantern sweeps on the walk in. Keepers only break after visible blows.
- Fine vs Krell: sc07 jab slipped, low kick checked, cross caught, knee, fire; sc09 Krell's cross slipped + body kick, spinning kick ducked, uppercut, elbow back; sc14 flurry of jab, low kick, uppercut, cross, elbow, and Krell's high kick ducked. sc18 unchanged.
- sc15: slow motion (0.35x) from Fine seeing Pip in the lantern to the blast, push-in on Fine, rain dipped, sounds moved and slowed.
- sc06: Dot steps clear, a two-shot on Brick and the Keeper (16.6-26.8 s); the Keeper pounds the gate bars twice (plain moves, so the contact solver no longer pulls it behind Brick), Brick braces, then punches back through the bars and it staggers off.
- Light hits: no freeze. Wind 8 dB lower.
- Checks: every changed scene viewed as stills; jump flags down to 7-8 px quick steps (Fine's dash in sc07 is meant to be fast). Mix -14.9 LUFS, peak -2.2, LRA 6.3; limiter catches 1.9% of samples (fight peaks). Only the finisher at 16:30 sits near the voices (intended). Assemble OK, 1103.00 / 1103.04 s.
