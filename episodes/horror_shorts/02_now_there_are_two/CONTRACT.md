# Now There Are Two (Never Wait Alone, Part 2): build contract
Pixel horror Short, 1080x1920, 30 fps, 45 to 60 s (director's order). Look, cast and engine are those of Part 1: read `../01_never_wait_alone/CONTRACT.md` (its "Cast" and "Rules" apply here word for word), `../cast/WREN.md`, `../engine/px.py`, then the Part 1 files you reuse (`wide.py`, `counter.py`, `passenger.py`, `bus.py`). See how Part 1 ended: `../01_never_wait_alone/never_wait_alone.mp4` from 31 s.

## Story
Part 1 ended with Wren (he) alone at the stop at 3:13 AM and the Counter in the trees saying "One." Now it comes closer every time the lamp goes out. The bench is full of marks, one for everyone who waited alone. It reaches for him, and he uses the stranger's own line on it: "Good. Now there are two of us." It stops. "Two." It SITS DOWN beside him and waits with him, for forty-one nights. "It doesn't talk much." Then a newcomer (she) laughs at the sign, and Wren understands the stranger was not kind: he was trading places. Bus 13 comes back for Wren, with one seat left. "If I get on, she waits with it." "Would you get on?"
Tone: dread, then one dry, absurd laugh (the monster sitting politely on a bus-stop bench), then guilt. No gore, no blood, no attack.

## Shots (`python3 make.py plan` prints the real lengths; words in `voice/words.json`)
| shot | function | picture |
|---|---|---|
| hook | `counter_close.shot_behind` | FRAME 1 MUST STOP THE THUMB. Wren from the chest up under the lamp, facing us, stiff, eyes sliding back; behind him in the blue dark the Counter's pale plate, far too big and too near, one fresh ember stroke burning beside the old dull tallies. The rule board's red letters NEVER WAIT ALONE are readable somewhere in the frame |
| closer | `counter_wide.wide_closer` | the bus stop, wide. Wren alone. The lamp goes out three times; each time it returns the Counter stands nearer: tree line, then just outside the shelter's right post, then bent under the roof right behind the bench. Wren goes from standing to sitting frozen during a dark moment. Blackouts at least 0.35 s, soft two-step dips, under 3 changes a second |
| marks | `marks.shot_marks` | close on the lamp-lit bench plank: hundreds of old tally marks scratched into the wood, groups of five, some with a small initial; his hand slides along and stops at the last, fresh one, still smoking a little |
| reach | `counter_close.shot_reach` | Wren's face, front, big; from the right one impossibly long bark finger with an ember at the tip comes to a stop a hand's breadth from his cheek; its glow lights that cheek, his eyes follow it, he swallows, then his look changes: an idea |
| say | `wren.shot_say` | Wren, turned to the right and looking UP at it, says "Good. Now there are two of us." Shaky, trying to be polite. Mouth on the words |
| two | `counter_close.shot_two` | the Counter's plate, big. The finger hangs in the air. Long pause. A second ember stroke slowly draws itself beside the first. It says "Two." (no mouth: the plate tilts, like a curious bird) |
| sit | `counter_wide.wide_sit` | wide, lamp on: the Counter folds itself down onto the bench beside Wren, much too big for it: knees up near its chest, antlers bent against the roof beam, hands politely on its knees. The bench dips a pixel, Wren hops a pixel. They sit side by side facing us. Hold it: this is the picture people will share |
| nights | `counter_wide.wide_nights` | the same two on the same bench while nights go by in 4-5 slow cross-dissolves by ordered dither: moon phases, rain, fallen leaves, first snow on the roof and on both of their heads. In the last one Wren has dozed against its arm, or shares his scarf end with it |
| laugh | `newcomer.shot_laugh` | the newcomer, close, under the rule board, laughing at it, lit by the phone in one hand. Behind them, out of focus, long bark fingers slowly curl round the shelter post |
| unseen | `counter_wide.wide_three` | wide: the newcomer sits at the right end of the bench (`newcomer.seated`), busy with her phone; Wren sits left, staring; the Counter now stands behind the bench between them, bent under the roof, its plate hanging right over her shoulder. She has no idea |
| know | `wren.shot_know` | Wren's face: he looks at the newcomer (right), then down, then straight at us. He has understood |
| trade | lead | the Passenger's smile from Part 1 as a memory |
| bus | lead, with `newcomer.seated` and `bus.wide_arrive` | Bus 13 rolls in |
| seat | `seat.shot_seat` | the doors fold open: every seat inside is taken by dark figures in wide hats, all facing forward, except ONE in the middle, lit, with the Passenger's hat lying on it. The hat's ticket reads 13. In the last second every hat turns a little toward us |
| end | lead | black: GET ON OR STAY? |

## Rules on top of Part 1's
- Wren is LOCKED. Draw him only by calling `../cast/wren.py`. Only the Wren owner edits that file: add new functions, never change an existing one (`python3 ../cast/lock.py` must print that every pose still matches). Others call it. Edit a temp copy and move it into place so other agents' imports never break.
- Nobody edits `px.py`, `short.py`, `make.py`, or anything in `01_never_wait_alone/`. No git. Own files only, all in this folder.
- Imports at the top of your file: `import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('..', '../cast', '../01_never_wait_alone')]`
- `@cached` keys only on `px.py`, your own source file and the arguments: never cache a painter that calls ANOTHER module's sprites; keep those in a module dict instead.
- `wide.parts()` is shared state and the render runs in 4 processes that start mid-film: set `P['me']`, `P['him']`, `P['bag']` explicitly at the start of every frame that uses them, and put back what you change.
- Shots are `name(t, T) -> 480x270x3 uint8`, no captions, no HUD. Captions come later at y 296..330 in close-ups and y 364..388 in wide shots, 200 px wide in the middle: keep that band calm and never put a mouth, an eye or the point of the picture there. HUD: top left, y 12..34, x 12..95.
- 4 CPU cores for everyone: one process at a time, no full video renders, no checks longer than about a minute.
- Save a first working version of every function within your first steps, then improve it in at least 3 honest look-and-fix rounds (render, Read the PNG at x3, compare with Part 1's frames, redo what is flat, blocky, floating or unclear). Finish within about 15 minutes. Scratch: `/tmp/claude-0/s/087405508710/scratchpad/p2/<your file name>/`.
- Self-check under `if __name__ == '__main__'`: every shot at t = 0, T/2, T - 1/30 has the right shape and type, is repeatable, and takes under 0.15 s after the build.
- Report in under 200 words: what works, what is still weak, anything the lead must do.
