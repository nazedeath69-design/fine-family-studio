# The Operator: build contract
Pixel-horror long video, 1920x1080 (480x270 art pixels shown x4), 30 fps, about 12 minutes. The director approved `SCRIPT.md`: read ALL of it first. It says what each picture shows; this file says who draws it. `film.py` holds the timeline: `python3 film.py plan`, `times <shot>` (which line is spoken when), `strip <shot> out.png 8`, `still <shot> <sec> out.png`. Line numbers are the index in `lines.json`.
Look and tools: `../engine/wpx.py`, `../../horror_shorts/engine/px.py`, `../../horror_shorts/cast/WREN.md`. The finished film to match or beat: `../01_the_passenger/` (`the_passenger.mp4`; code in `stop.py`, `people.py`, `reading.py`, `bus_in.py`, `tobias.py`).

## How a shot works
A module (one file, one owner) has one function per shot, named like the shot: `def c1_box(t, T, c): -> uint8 array (270, 480, 3)`. `t` seconds since the shot began, `T` its length, `c`: `c.on(i)` / `c.off(i)` = line i starts / ends, `c.word(i, n)` = word n of line i starts (seconds of this shot), `c.mouth(i, t)` = lips 0 shut / 1 half / 2 open. NEVER hard-code seconds that belong to a line: the recorded voices will change the lengths by up to 30%. Anything timed uses `c` or a fraction of T.
Start each file: `import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]` / `from engine.wpx import *`. To use art of The Passenger: `sys.path.append(os.path.join(D, '..', '01_the_passenger'))` AFTER that, then `import people`, `import stop`... (never `import film`, `sound` or `upload` from there).
`wren = tall('wren')` gives Wren's module: tall layers, brought over with `lift(layer, dx, dy)`. Layers are never resized. Painted layers are expensive: build once (`@cached` or a module dict), then only `compose()` per frame. At most 80 ms a frame after the first, at most 25 s to build all layers of a module.

## Files and owners (write ONLY your own; import from the others)
| file | exports for everyone (write these FIRST, simple but right in size, then improve) |
|---|---|
| `../../horror_shorts/cast/wren.py` (owner: acts_a; only ADD at the end, nothing above changes, `python3 ../../horror_shorts/cast/lock.py` must keep passing) and `acts_a.py` | In cast/wren.py: `phone_front(lid, dx, dy, brows, mouth, ear=2)` = big front face with the black receiver at his ear on screen LEFT, his hand and sleeve; `ear=2` also has the operator's headset on the other ear; `phone_turn(...)` the same turned (q_* parts); small full body in the scale of `standing_wide`, feet on one line: `phone_stand(pose)` with 'ear', 'look' (head turned), 'down', 'reach'; `phone_walk(k)` 8 frames, `phone_stumble(k)` 6 frames (both arms forward on a tight cord), `phone_fallen()`, `phone_back()` from behind, waist up; `hand_hook()` = his free hand above, big. All from his existing pieces, so he is pixel-true. Each docstring says where the receiver's cord leaves (x, y). In acts_a.py: `BOX(t, on=1., fog=0)` = big, soft background for faces INSIDE the phone box (dark glass panes, red frame, fog outside, one lamp above) and `EXCH(t)` = the same for faces in the dusty exchange |
| `acts_b.py` | none (his acting close-ups of chapters 7 to 11, on the poses above) |
| `pbox.py` | `outside(era, open=0, on=1.)` = small red phone box as a layer on our canvas, 150 px tall, standing on the road line y 236, x middle 240, so it can be moved by (dx, dy); era 'now' (faded, peeling, one cracked pane) / 'then' (new, shining); `inside(era, off=0, swing=0, mist=0., print_=1)` = layers of the inside, medium view: the black wall phone with dial, hook, coin slot, small clock, torn card, cord, glass, small handprint low on the glass; `receiver(turn)` 4 drawn angles, big; `small_receiver(turn)` for the woods; `clock_face()`; `cardtop()` = the torn strip NEVER HANG UP FIRST |
| `pwoods.py` | `road(t, on, dx)` = night road in fog with the box as a small red light; `woods_bg(t, dx)` = misty trees with old telephone poles in parallax |
| `exch_now.py` | `ROOM` = the floor plan both exchange modules use: board on the back wall x 60 to 420, y 40 to 170, desk edge y 178, chair middle x 240, door on the left, two windows on the right; `room(t, light, parts=())` = dusty room now; `chair_back(turn=0, cables=2)` = high-backed chair from behind (big, waist-high view), turned 0 to 3 steps, black cables growing over it; `RULES` card layer |
| `exch_then.py` | `room(t, lamps, rain=0, parts=())` = the SAME room 68 years ago, warm lamplight, polished brass, rows of small lamps (lamps = set or function that says which glow); `board_close(lamps, plugs)`; `hands(k)` = Edith's two hands with plugs, 4 held positions |
| `edith.py` | `bust(mood, mouth=0, look=(0, 0))` = Edith waist up at her desk, headset, neat dark bun, pencil behind her ear, grey dress with a white collar and a small brooch, about 30, kind clever eyes; `seated()` small for the room; `behind(stage)` 0 to 3 = from behind, the bun coming loose and turning into shiny black cables; `pell()` in the doorway, wet hat, lantern, face in shadow |
| `dialop.py` | `big(dial=0, glow=0)` = the Operator from the chest up: grey dress, the same white collar and brooch as Edith, an old phone dial for a face (10 round holes, each at least 7 px wide, a little dark in each), black cables for hair; `sitting()`, `standing()` full body, very tall; `sil()` = still silhouette for the woods; `hand_glass()` = long grey hand flat on glass. The dial turns in drawn steps (positions of the holes computed), never by rotating pixels |
| `callers.py` | none. Uses `people.elsie*` of The Passenger unchanged |
| `sound.py`, `sfx/` | `mix(TMP)` writes `TMP/mix.wav` for the whole film |
| `voice/`, rows `edi` and `pel` in `skills/fine-family-studio/tools/vo.py` | `voice/words.json` |

## Facts that stay the same everywhere
- **Wren:** locked design, only from `cast/wren.py`; never redraw, recolour or flip him (his pin and knee patch would swap sides; reflections in glass are the only exception). No watch. In chapters 1 to 4 and 11 the receiver is ALWAYS at his ear or in his hand, held on screen LEFT, never put down. From `c5_set` to `c8_us` he also has the headset on the other ear.
- **The receiver:** black, heavy, old. Its cord is a plain black cord, 2 px in close-ups, 1 px wide view with a lit edge. It leaves the box through a hole low in the glass.
- **The box:** faded red, small panes, one warm lamp in the roof. The clock on the phone says 3:13 and never moves. Low on the inside of the glass: a small handprint, a child's. In the slot: an old stuck coin.
- **The torn card:** the top half (exchange) says RULES FOR OPERATORS / AN OPERATOR MUST, the bottom half (box) says NEVER HANG UP FIRST. The torn edges fit.
- **Edith = the Operator:** same grey dress, white collar, brooch, folded hands. Edith is warm and sweet; the Operator is still and polite. She never attacks and never hurries. She waits.
- **Elsie:** 9, yellow raincoat, dark bob with a red slide, exactly as in The Passenger. In this story she has no suitcase (it stands at the bench). Never crying, never harmed, polite.
- **Mr Pell and the callers:** faces in shadow or simple, kind drawings, no real people.
- **People who hung up lost their voice:** their lips move, nothing comes. Shown quietly.
- Colours: now = cold blue-green night, fog, one red box, amber lamps. Then = honey lamplight, brass, dark wood; the flood night adds blue rain at the windows.

## Shots with something special (all others: the script's picture)
| shot | note |
|---|---|
| c1_box | first picture of the film, must be beautiful: fog, empty road, red box, its lamp; Wren's small shape already inside. The bell trembles by one pixel |
| c1_ear | his face, mouth CLOSED while line 1 is spoken; on "That's me" his eyes come to us |
| c1_clock / c1_card | the second hand twitches and stays; the card, then a slow drift down to the hook |
| c2_two | two mirrored reflections in dark glass, left and right; the left one's lips move on line 9, the right one's on line 10 (`c.mouth`), Wren's never. The right one is a little softer and bluer |
| c3_refl | he takes the receiver from his ear; his reflection does not |
| c3_pull, c3_door | hands pull the cord in, more comes; then he pushes the door open and steps out |
| c4_behind | he turns; nobody; walks on at line 26 |
| c4_hang, c4_kept | 3 depths of hanging receivers; only 5 or 6 near ones turn (drawn angles), the others sway by whole pixels |
| c4_empty | the empty cord; he ducks; the cord sinks with him and stops at his ear |
| c5_room | the steaming tea is in the picture but not pointed at; c5_tea shows it close |
| c5_rule | on "somebody's job" the two halves of the card slide together |
| c5_log | rows "3:13. River Road box. Caller waiting." readable, the last one wet and shining |
| c5_lamp | one tiny amber lamp in the dead board, label RIVER ROAD BOX |
| c6_back, c7_dust | behind Wren the chair; in c7_dust it has turned a little and he has not noticed |
| c7_call | Elsie in the new box, line 46 and 47 with her lips; rain on the glass |
| c7_hand | his hand comes down flat on the desk; silent |
| c7_plug | Edith's hand on the plug, a very long pause; the plug comes out on "did" (line 59) and the amber lamp goes out |
| c8_rings | the new box in the rain, door open, receiver hanging and turning, the bell trembling; low on the glass the small handprint |
| c8_mute | he calls to somebody in the fog; lips move, nothing. The other person, small, waits |
| c9_turn, c9_face | the chair turns the rest of the way, no hurry; then the face. The scariest picture of the film: still, clear, symmetrical, long |
| c9_dial | the dial turns all the way round (wind up), ticks slowly back; then line 72 |
| c9_mist, c10_print | on the inside round the small handprint a patch of mist comes and goes |
| c10_amber | from the receiver to the dial: the holes light up amber one by one |
| c10_rise | low, still picture: knees, hands, collar pass the top edge; cables drop one by one |
| c10_woods, c10_fall | side view, trunks slide past the lens, the tight straight cord, Wren stumbling; she walks behind the trees, seen again a little nearer after each trunk; he falls; she stops, hands folded; he gets up; she walks on |
| c10_hand | the long hand comes out of the fog and lies down on the outside of the glass over the small print |
| c11_out | outside, wide: the box, Wren inside, the Operator bent low against the glass |
| c11_hook | his free hand rises and stops above the hook |
| c11_end | he looks straight at us; on "hold on" nothing moves; then the lamp buzzes and goes out |

## Rules
1. Beautiful first: hue-shifted light, dark 1 px contours, layered clothes, clear silhouettes, strong faces. No flat boxes, no noise, no scaled or blurred pixels, no unreadable pretend letters except as handwriting texture.
2. Calm camera: a slow drift of at most 12 px per shot, whole pixels. No shake, no fast zoom. Under 3 light changes a second, no full-screen white.
3. Something is always alive: fog, lamp sway, dust, rain, blinking, a cord turning. Long shots develop to their end; no frozen picture, no 1-second loop.
4. SUBTITLES are burned in: one or two lines between y 210 and 247, x 80 to 400. Keep faces, hands and clues above y 208. Watermark: x 340 to 480, y 252 to 270.
5. No blood, no gore, no crying child, no attack, no jump scare. Dread comes from stillness.
6. Look and fix at least 3 rounds: make strips, OPEN them with Read, write down what is weak, fix it. Check hands, faces, feet on the ground, jumps between neighbouring frames and jumps to the shot before and after.
7. The computer is shared: ONE process at a time, no full render, no command over about a minute, no git, no pip install, no network (sound owner excepted), no paid tools. Temporary pictures go to `/tmp/claude-0/s/391580751063/scratchpad/op/<your file name>/`, never into the repo. The disk is nearly full: delete what you no longer need.
8. If a module you need is not there yet, draw your own things first and come back; use a plain background while testing. Never edit someone else's file; report problems at the end.
9. Report at the end in under 200 words: which shots are done, what you looked at, what is weak or missing.
