# Awkward-pause scan (Round 13)

Tool: `cut-silences` from the herk-edit-kit (nateherkai/herk-edit-kit), run in plan-only mode, so nothing in the film was cut.
Its transcriber uses ElevenLabs, which this project does not use. The word transcript comes from our own voice files instead
(`skills/fine-family-studio/tools/dialogue_transcript.py`: ffmpeg silence detection per line, words spread over the speech).
Re-run:
```
python3 skills/fine-family-studio/tools/dialogue_transcript.py episodes/one_turn /tmp/part1.json
node ~/.agents/skills/cut-silences/scripts/cut-silences.mjs /tmp/part1.json --out-dir /tmp   # plan only
```
The tool's own total ("632 s of silence") counts every action scene as dead air, because it is built for talking heads.
So the results are sorted by hand into the two kinds that are really awkward in a cartoon. Times are on the finished film.

## A. Pauses inside one spoken line, where the text has no comma or full stop (voice hitches)
| time | pause | line |
|---|---|---|
| 5:16.0 | 0.72 s | Young Gramps: "Only when there's no other way." |
| 8:03.4 | 0.62 s | Fine: "Telling you made you a target." |
| 11:50.5 | 0.62 s | Fine: "I can't do this alone." |
| 0:10.1 | 0.61 s | Fine: "One turn is all I need." |
| 2:18.7 | 0.57 s | Pip: "You always say the job is to help people." |
| 9:07.2 | 0.56 s | Mina: "And every attack he's never used is one you have to bleed for." |
| 7:11.3 | 0.45-0.56 s x3 | Krell: "Adaptive response. Triggered by injury. ..." (has full stops, but three long breaths) |
Smaller ones (0.45-0.5 s, may be a soft consonant, not a pause): 0:49.5, 1:09.3, 7:19.6, 10:47.4, 12:58.7, 14:27.8, 14:55.4, 15:00.3.
Fix: shorten each gap to about 0.2 s in the voice file, then redo that scene's lip sync.

## B. Gaps between lines in a conversation, with no sound effect in the gap
| time | gap | between |
|---|---|---|
| 8:50.4 | 5.05 s | Brick "It's very good soup." -> Dot "Mina's photo..." |
| 13:50.5 | 3.49 s | Krell "...It wasn't enough." -> Fine "Then stop fighting us." |
| 14:20.4 | 3.46 s | Brick "Sorry." -> Pip "So... partners?" |
| 7:20.8 | 3.17 s | Krell "Then I will wound what you love." -> Mayor "Stop! Stop!" |
| 14:16.6 | 3.11 s | Guard "It's been twelve hours." -> Brick "Sorry." (the sad trombone sits here) |
| 3:52.0 | 2.95 s | Brick "...Not sorry." -> Dot "Forty-one, forty-two." |
| 8:04.9 | 2.65 s | Fine "Telling you made you a target." -> Mina "We were already a target." |
| 7:55.2 | 2.39 s | Fine "Since I was Pip's age." -> Mina "Twenty-five years." |
| 10:45.0 | 2.17 s | Fine "It's over." -> Krell "Look behind you." (dramatic beat, probably keep) |
| 14:56.8 | 2.13 s | Dot "How many people are in his world?" -> Gramps "All of them." (dramatic beat, probably keep) |
Gaps of 1.2-2 s (normal conversation rhythm, probably keep): 0:42.5, 1:13.6, 1:17.9, 1:20.9, 2:20.8, 4:36.2, 7:17.0, 7:51.1,
11:22.1, 11:52.4, 13:56.3, 14:02.8, 14:25.4.
Fix: close each gap to about 0.8-1.2 s by moving the next line (and the acting) earlier in the scene file, then re-render that scene.

## Round 15: done
- **A (hitches):** the 7 lines in table A were trimmed in their voice files: each pause inside the line is now 0.2 s
  (0.3 s between Krell's three sentences), with a 10 ms crossfade. Lip sync redone with Rhubarb for each of them.
  Lines 01, 17, 35, 38, 45, 50, 62 are 0.4-0.7 s shorter.
- **B (gaps):** closed to about 1.2-1.9 s, the dramatic beats kept:
  - sc10: Krell's "wound what you love" a little earlier; the Mayor shouts "Stop! Stop!" while he runs in (558.3); Krell's "Wise." follows at once.
  - sc11: Mina's "Twenty-five years", Fine's "target" and Mina's answer each come about 1 s sooner.
  - sc12 (soup): the family's smiles come right after "very good soup", then a cut (683.1-686.4) brings Dot in.
  - sc19 (Krell -> Fine) and sc20 (Brick "Sorry." -> Pip "partners?"): cuts in the silent hold (`scenes/cutplan.js`, R15 list).
  - Kept: sc06 Brick -> Dot and sc20 Guard -> Brick (action and the trombone fill them); "It's over" -> "Look behind you"; "All of them".

## Round 16: overlaps and the last long gaps
- **Overlaps fixed:** Gramps "That watch was never meant..." ran 0.49 s into Pip's "Everyone gets to help... but me" (Pip now
  starts 0.4 s after him); Brick's "Sorry in advance." ran 0.42 s into Krell's "Keepers. Bring me the watch." (Krell now 0.4 s
  after); Fine's "...Every day." and "See you after school, partner." ran together (0.04 s, now 0.34 s).
- **Kept on purpose:** the 0.3 s turn-taking in quick exchanges, and the "Can I—" / "No." interruption (0.2 s).
- **Long gaps:** Gramps starts "You haven't touched your soup" while the Chef is still walking out (sc12, the family's faces follow
  3.2 s sooner); Mina "You never had to." -> Gramps "Then don't." now holds about 2.6 s instead of 5.2 s (the watch close-up
  starts sooner, plus a cut in the silent hold). Kept: Dot -> Brick at the gate (the gate fight fills it).
