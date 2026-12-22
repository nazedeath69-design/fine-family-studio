# The Passenger: build contract
Pixel-horror long video, 1920x1080 (480x270 art pixels shown x4), 30 fps, about 14 minutes. Approved script: `SCRIPT.md`; read ALL of it first. `film.py` holds the timeline: `python3 film.py plan`, `python3 film.py times <shot>` (which line is spoken when), `strip <shot> out.png 8`, `still <shot> <sec> out.png`.
Look, cast and rules come from the Shorts: read `../../horror_shorts/01_never_wait_alone/CONTRACT.md` ("Cast", "Rules"), `../../horror_shorts/cast/WREN.md`, and `../engine/wpx.py` + `../../horror_shorts/engine/px.py` (the tools).

## How a shot works
A module (one file, one owner) has one function per shot, named like the shot: `def c4_door(t, T, c): -> uint8 array (270, 480, 3)`. `t` seconds since the shot began, `T` its length, `c` a helper: `c.on(i)` / `c.off(i)` = when line i starts / ends, `c.word(i, n)` = when word n of line i starts (all in seconds of this shot), `c.mouth(i, t)` = lips 0 shut / 1 half / 2 open for whoever says line i on screen. NEVER hard-code seconds that belong to a line: the recorded voices will change the lengths (T can change by 30%). Anything timed uses `c` or a fraction of T.
Start each file: `import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]` / `from engine.wpx import *`.
Shorts art: `wren = tall('wren')` gives the module; its functions return TALL layers (270x480 canvas). `lift(layer)` puts them on our canvas so that everything of the Shorts' bus stop lines up (default offset STOP = (105, -112): roof ridge y 0, bench seat y 214, pavement edge y 251). Other offsets are allowed (whole pixels). A layer lifted from the Shorts is never resized. The Shorts' finished pictures are 270 wide: do not paste them with side bars; build a wide picture and lift the characters into it.
Painted layers are expensive: build once (module dict or `@cached`), then only `compose()` per frame. Budget: at most 80 ms per frame after the first, at most 25 s to build all layers of a module.

## Files and owners (write ONLY your own; import from the others)
| file | exports for everyone (write these FIRST, within your first steps, simple but right in size; then improve) |
|---|---|
| `stop.py` | `scene(t, on=1., parts=(), before=(), weather='', snow=False, era='now', push=0., light=None)` -> picture of the wide bus stop at the STOP offset with the sky, misty woods, road and grass filling all 480 px; `parts` = [(Layer, dx, dy)] in front of the bench, `before` = things between road and camera (the bus), lit by the lamp; `on` 0..1 lamp; weather 'rain' / 'snow' / 'fog' / ''; snow = lying snow; era 'then' (68 years ago: fresh green roof, clean boards, no rule board, no tally marks) or 'now'; light 'dawn' / 'grey' / 'summer' / None = night. Also `CLOSE(t, on)` = a softer, bigger background for people seen from the waist up on the bench (back boards of the shelter, one post, blue woods) and `flakes(img, t)`, `rain(img, t)` |
| `tobias.py` | `seated(pose, age)`, `standing(pose, age)` small full-body sprites that fit `scene` (4 heads tall, feet on the pavement at y 251 after placement; same scale as `wren.seated`); `bust(mood, age, mouth=0, eyes=(0, 0))` = big waist-up portrait layer on our canvas. age: 'driver' (cap, uniform, about 35, kind tired face), 'coat' (first nights: thinner, black coat, no hat or cap, her suitcase), 'long' (many years later: hat, paler, too tall: the Passenger of the Shorts, `tall('passenger')`) |
| `people.py` | `elsie(pose)` small full-body sprite for `scene` (`stand`, `wave`, `seated`); `elsie_bust(mood, mouth=0, look=(0, 0))` big; `suitcase()` small and `suitcase_big()`; `guitar_boy(pose)`; Elsie is 9: yellow raincoat and hood, dark bob with a red hair slide, big grey eyes, brown suitcase with many tags |
| `bus.py` (owner also draws `bus_out.py`) | `outside(era)` = side of Bus 13 as a layer wider than the screen, `front(era, size)` = the bus seen from the front with headlights; era 'then' (clean, shining red and cream, warm light) / 'dead' (rust, nobody at the wheel). Same bus as the Shorts' `bus` module |
| `bus_in.py` | `inside(era, people=True, seat=True)` = interior layers looking down the aisle, `mirror(what)` = the driver's mirror; same eras |
| `counter_w.py` | `seated(turn, marks, tilt, snow)` = the Counter on the bench as (body, head) for `scene`, `standing(marks)` for the tree line, `face(marks, glow, tilt)` = close-up plate, all from the Shorts' `counter`, `counter_wide`, `counter_close` |
| `reading.py` | `hands_book(page, ...)` = Wren's gloveless hands holding the open notebook, close, with pencil writing that looks real |
| `sound.py` | `mix(TMP)` writes `TMP/mix.wav` for the whole film |

## Story facts that must stay the same everywhere
- 68 years ago (era 'then'): bus red and cream, polished. Tobias Marsh: cap, dark-blue uniform with brass buttons, pocket watch on a chain, a ticket punch; brown hair, kind tired eyes with small bags, slight stubble. Later the same man gets a black coat, then the wide hat with the number 13 ticket in its red band. His eyes stay the same, so people recognise him.
- 23 passengers: hats and wet coats, all looking away, no faces shown. ONE empty purple seat in the middle of the bus.
- The Counter = Elsie. Seated, it copies exactly how she sits: knees together, hands in lap, back straight. It never attacks. Marks on its plate: none before one line glows (`c6_face` 1, `c6_two` 2, all of Wren's nights 2).
- Wren: LOCKED design, only through the Shorts' `wren` module (`seated('calm'|'scared'|'look'|'up')`, `standing_wide`, `head`, f_* front face parts, q_* turned face parts, `sheet_faces()`, `bag()`, `back()`, `hand_bench()`). Never redraw, recolour or change him. He sits on the left of the bench, the Counter on the right.
- The notebook: small, brown cloth cover, oilcloth wrap, yellowed pages, neat blue-black pencil handwriting; the last pages are messy and stained by thaw. The inside cover has a glued ticket: 13, ONE WAY.
- Snow lies on roof and ground in every 'now' scene except chapter 1's dark close-ups; chapter 10 is starry with frost.

## Shots
| shot | picture |
|---|---|
| **reading.py** | |
| c1_book | black; at 0.6 s a match flares (soft, once), Wren's hands hold the old notebook, last page; warm lamp comes up and sways. As lines 0 and 1 are spoken the readable words "a red coat" and "laughed at the sign" are touched by the light. His face must be on screen within the first 8 s (the book lowers or the picture is wide enough to show him behind it, lit from below) |
| c1_wren | Wren's face, front, eyes lift from the page to us |
| c1_dark | the page again; the words "one seat left"; the lamp fades to black at the end |
| c2_ticket | the notebook opens: inside cover with the glued ticket 13. In his lap, snowflakes falling |
| c2_page | first page, handwriting appears where the light goes: "My name is Tobias Marsh. I used to drive the bus." At the end the page dissolves into warm evening colour |
| c3_look | Wren's face, turned a little to the right, he realises it leans in; the edge of the pale plate enters the frame |
| c5_bench | Wren on the bench, waist up, stopped reading, breath in the cold, snow; the open book in his hands |
| c9_frozen | he breathes on the frozen pages, holds them under the lamp: ice crystals between two pages |
| c9_close | he closes the book slowly |
| c10_finger | from the right, very slowly, one impossibly long bark finger with a glowing coal tip; stops above the frozen page (line 67), rests on it; ice melts in a growing ring, drops run, steam, the pages come apart; the finger withdraws and folds away (line 68). The key image of the film |
| c10_page | the last two pages: messy handwriting, blots |
| c10_turn | Wren lowers the book and turns his head very slowly to the right |
| c10_elsie | his face, turned, lips say "Elsie?" |
| c11_page | he turns the page; the hands tremble by one pixel now and then |
| c11_truth, c11_left | the page ends in the middle; then his face, he does not move; line 83 the light in his eyes changes |
| c11_end | Wren looks straight at us, front; line 90 "Who gets on?"; the lamp goes out after the line |
| **stop.py** | |
| c2_wide | the bus stop, wide, night, snow; slow drift. Wren seated left; the right side of the bench is still in shadow |
| c2_rule | nearer view of the rule board NEVER WAIT ALONE above Wren |
| c2_wind, c2_hole | wind; the board swings down on one nail (settles with small swings); behind it a gap in the boards; in the gap a bundle in oilcloth; Wren stands and reaches for it |
| c4_lights | rain, 'then'. Headlights sweep in from the left and find the stop: one lamp, one small yellow raincoat, one hand up |
| c4_away | seen from the leaving bus: the stop gets smaller (drawn at 3 to 4 sizes, cross-faded, never scaled), the small hand still waving |
| c5_morning | grey morning, stop empty, brown suitcase stands under the bench |
| c6_walk | night, Tobias ('coat') walks up the road with her suitcase, whole-pixel steps, a real walk cycle |
| c6_dark | 3:13, the lamp goes out for a while; when it returns something thin stands at the tree line, far right |
| c6_run | he runs off to the right, comes in again from the left at the same stop; again; the lamp the same. Side view, dark woods sliding |
| c6_gone | lamp dips; the place where it stood is empty |
| c7_seasons | the bench never moves; around it: leaves, snow, spring green, summer; car shapes pass (three eras); the board's paint begins to peel; Tobias 'coat' slowly becomes 'long' |
| c10_night | starry, clear, frost on everything; Wren reading, the Counter beside him |
| c10_count | the Counter alone on the bench seen from behind the trees; at line 72 its head lifts to look up the road; then goes down |
| c11_three | Wren stands under the lamp in the middle, the newcomer (Shorts' `newcomer`) at the RIGHT end of the shelter looking at her phone, the Counter seated between them looking up at him; the light of the open bus door falls on them from the front |
| **tobias.py** | |
| c2_memory | memory in cold tones: the Passenger's face from Part 1, half in shadow, tipping his hat |
| c3_watch | Tobias 'driver' opens his pocket watch and smiles |
| c3_buttons | he sits at the wheel, looks at his coat buttons, laughs softly |
| c3_ticket | he hands down a ticket and stamps it with great importance |
| c4_face | close on Tobias: he cannot look at her; line 26 "Full up." with lips |
| c5_table | a kitchen table, one lamp, a tin box of letters; cap in his hands; long silence |
| c6_sit | he sits on the bench beside the empty place |
| c6_near | he grips the suitcase, does not look up, says line 42 with lips; behind him, out of focus, a pale plate comes nearer |
| c6_paint | on a stepladder in the rain, red paint, the board letter by letter: NEVER WAIT ALONE |
| c8_step | 'long' with one foot on the bus step, golden light on his face from the bus |
| c8_fade | the light goes out of his face, one shade at a time |
| c10_watch | in the trees, his hand goes to his mouth |
| c11_tired, c11_boy | in the dark by the trees, watching; in the far light a small red coat at the stop (Wren) |
| c11_hide | he closes the notebook, wraps it, slides it behind the board, straightens his hat |
| **people.py** | |
| c3_elsie | Elsie climbs the bus step with her suitcase, big smile, tags swinging |
| c3_count | Elsie in the first seat behind the driver, legs not touching the floor, says line 16 (lips), counting on her fingers |
| c4_nod | her face: looks at the seat, then at him; she nods. The saddest picture of the film: quiet, no tears |
| c5_case | close: the suitcase, neat, rain drops on it, one new tag |
| c5_search | men with lanterns between the trees, day to night to day (soft) |
| c7_people | one after another beside Tobias 'long' on the bench: a soldier, a nurse, the guitar case (dissolves) |
| c7_bye | a young woman smiles through a lit bus window; he lifts his hat; the bus slides away |
| c8_boy, c8_boyclose, c8_play | summer night, warm rain; the boy (17, soaked curls, denim jacket, guitar) sits down, talks, plays; behind them at the tree line the Counter sways in time |
| c8_ask | the boy's face: he looks past us at the trees, says line 58 (lips) |
| c8_dawn | dawn; an ordinary blue bus drives off, he holds up his guitar in the back window |
| c10_girl | the key picture: the Counter on the bench; for three seconds Elsie sits there in exactly the same pose; the lamp sways, and there is the Counter again |
| c11_laugh | the newcomer (Shorts' `newcomer`) lit by her phone reads the sign and laughs |
| **bus_in.py** (shots marked in) and **bus_out.py** (shots marked out) | |
| c3_road | out: warm evening, the clean bus drives along the forest road, wheels turning, trees sliding in parallax |
| c3_driver | in: Tobias at the wheel from the side, evening light |
| c3_steps | in: from the driver's seat down the open door: small steps, Elsie's yellow hood coming up |
| c4_rain | out: rain, night, windows glowing |
| c4_wheel | in: his hands on the wheel, wipers, the watch on the dashboard |
| c4_crowd | in: down the aisle, hats and wet coats, all looking away, lamps swaying |
| c4_door | in: the door folds open, rain blows in, Elsie looks up (her line 23 with lips) |
| c4_mirror, c4_seat | in: the mirror: 23 hats looking away; then slowly nearer: the one empty seat |
| c4_tell | in: over his shoulder, small Elsie at the bottom step, holding her suitcase |
| c4_nobody | in: the aisle, the bell cord hanging still, nobody lifts a hand; the empty seat |
| c7_bus | out: fog, headlights, the rust-red bus rolls in with nobody at the wheel |
| c7_windows | out: the windows pass one by one, figures in wide hats facing forward |
| c7_door | in: the door folds halfway, stops against his hand, closes |
| c8_bus | out: the bus stands there in golden light, door open |
| c8_mirror | in: the mirror: the boy getting smaller under the lamp |
| c8_off | out: the foot comes off the step, doors fold shut, the bus leaves |
| c11_bus | out: headlights up the road, rust red and cream, 13, it stops |
| c11_seat | in: the door opens all the way; one warm light, the empty seat, his hat on it |
| **counter_w.py** | |
| c2_two | the bench, Wren left, the Counter folded up right, hands on its knees; on "that" its face turns slowly to us, then politely away; snow |
| c3_read | Wren reads by the lamp; the Counter leans in over the page, a few pixels |
| c3_still | same picture; at line 18 all its small movements stop dead; the snow keeps falling |
| c6_face | the tree line: blank pale plate, one mark glowing |
| c6_two | close: it stops, the head tilts, a second mark slowly draws itself at line 43 |
| c6_wren | Wren and the Counter; he looks at it, it looks at its own knees |
| c7_marks | close: a long finger scratches a mark into the bench plank, then another, the plank fills |
| c9_snow | deep snow, snow on its antlers; Wren reaches over and brushes some off; it holds still |
| c10_sits | the pale face, close, sitting exactly as she sat |
| c10_glow | it goes still, the plate tilts like a bird, every mark glows at once, warm |
| c10_it | Wren and the Counter side by side, wide, quiet |
| c11_one | beside him it lifts its head and turns to the right |

## Rules
1. Beautiful first: hue-shifted light, dark 1 px contours, layered clothes, clear silhouettes, strong faces. No flat boxes, no noise, no scaled or blurred pixels, no letters that nobody can read except as handwriting texture. Compare every picture with the Shorts' (`never_wait_alone.mp4`, `now_there_are_two.mp4`).
2. Calm camera: a slow drift of at most 12 px per shot (parallax by whole pixels). No shake, no fast zoom, no tilt. Under 3 light changes a second, no full-screen white.
3. Something is always alive: breath, blinking, lamp sway, rain, snow, a moth, hands. Shots are long: give each one a small action that develops until its end, never a frozen picture and never a 1-second loop that shows.
4. Main things stay out of the bottom right corner (the watermark sits at x 340 to 480, y 252 to 270). No subtitles in the picture.
5. No blood, no gore, no crying child, no attack. Sad and tender.
6. Look and fix at least 3 rounds: make strips, OPEN them with Read, write down what is weak, fix it. Check hands, faces, feet on the ground, jumps between neighbouring frames.
7. The computer is shared: ONE process at a time, no full render, no command over about a minute, no git, no pip install, no network (sound agent excepted), no paid tools. Temporary pictures go to `/tmp/claude-0/s/391580751063/scratchpad/long/<your name>/`, never into the repo.
8. If another module you need is not there yet, draw your characters and close-ups first and come back; fall back to a plain background while testing. Never edit someone else's file; report problems at the end.
