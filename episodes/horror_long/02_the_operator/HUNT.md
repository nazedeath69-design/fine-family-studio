# The hunt: second version (director, 23 Dec 2026)
The director wants more of the monster (stalking, chasing, hints) and a Wren who DOES things (follows a trail, looks for clues, fixes things), not only talk. Read SCRIPT.md, CONTRACT.md (how a shot works, speed, look: all still valid) and this file. Where they differ, this file wins. `film.py plan` has the new timeline; the new voices are being recorded, so timing only through `c`. Lines keep their number; new ones are 93 to 113; 25 lines are cut (`"cut": 1` in lines.json) because the film talked too much: about 40% talk now. Shots that are no longer in `film.py plan` are not drawn (leave old functions alone).

## The new thread
Something very tall follows Wren along the cord. He runs, reaches the exchange and jams the door. Then he puts the headset on, and likes the kind voice he hears. All the while, behind his back, it comes in without a sound and sits down in the chair. In chapter 9 the chair turns: what he ran from is Edith. In chapter 10 the second hunt: she isn't after him, they are only going the same way.

## The rule that ties it together: she moves by SOUND
She doesn't look for him, she listens: for a child's voice on the line. The receiver is the danger: he can't hang up, and he can't let it talk. Every time the voice in it speaks (lines 110, 96, 111, 112, all the same short "Hold on."), her head turns to it, slowly and exactly, about half a second later. He learns it (line 109, line 113) and starts to smother the receiver: against his chest, in his sleeve, under his jacket. In chapter 9 we understand it: she was listening for Elsie.

## The mystery (the film asks it, the Shorts solve it)
Edith believes she never left her desk. In truth she went out that same night, along the line, to fetch the girl, and never got there. She lies at pole 41, and doesn't know it. **The film never says this;** it shows clues and ends on "So where is she now?"
- **One shoe, one bare foot.** Everywhere: the prints in the woods, the feet under the door, the hem in the dust, the prints to the chair, her feet in c10. The left foot has a neat old strap shoe with a small brass buckle, wet; the right one is bare, long, grey, clean, no wound.
- **Pole 41 is missing.** Small tin number plates on the poles: 39, 40, then a flooded hollow with roots and black water, the fallen pole lying across it, then 42. In c4_below something small shines like brass deep down. In c10_fall he falls exactly there, at the edge of the hollow: she stops, and when they have gone on, a small brass buckle glints between the roots at the waterline. He doesn't notice. Nobody says it.
- **The empty coat hook** marked CRANE. **The torn-out page** after 3:13 in the log.
Never show a body or bones, not even as a hint.

## The monster
- **Before c9_turn never show the dial or its holes.** Only: a very tall narrow dark shape (`dialop.sil`), pale collar, folded or hanging long hands, wet neat shoes, a grey hem, black cables. The viewer sees her before Wren does.
- She never runs. She walks with enormous slow steps (one for ten of his) and is still nearer in every picture. Her walk needs a real heavy gait: hip, knee under the skirt, head level, hands still. She never touches or hurts anybody; no jump scare, no shaking picture, no teeth, no blood, no scream, no gasp.
- In the hunts the picture itself moves: fast parallax, trunks across the lens, low angles, short shots. That is allowed now (drift limit lifted for shots marked HUNT). No flashes.

## Wren
Active, clever, scared but thinking. Poses only from `cast/wren.py`, locked design; new poses are added at the END of that file by wren-poses only. The receiver stays at his ear or in his left-of-screen hand all the time (that is the rule of the story), so he does everything with his other hand, or clamps the receiver between ear and shoulder when he needs both.

## New and changed shots
(The module column can be old: `film.py plan` says which file a shot belongs to.)

| shot | module | what we see |
|---|---|---|
| c1_ear | acts_a | now the FIRST picture of the film: close, mouth shut, while his own voice says line 1. During line 2, outside behind the glass, something tall and dark passes slowly from one side to the other. He doesn't see it |
| c1_box | pbox | second picture. Between the trees at the edge of the light one trunk is not a trunk; at the end of the shot it isn't there any more |
| c2_road | pwoods | far off on the road, on the edge of the fog, a tall thin shape stands for a moment, then fog |
| c3_ask, c3_said | acts_a | was one shot of 16 s: c3_ask ends after his question; c3_said has lines 18 and 19 |
| c3_wait | pbox | the pause: somebody looks at the box from between the trees. Branches and a few black cables at the edge of the picture move a little; the small Wren in his lit box doesn't know |
| c3_pull | pbox | he pulls, more cord comes; he stops. Then the other end pulls BACK, once, and draws his hand to the glass |
| c3_card | pbox | he peels the torn strip NEVER HANG UP FIRST off the wall, looks at the torn edge, line 101. From here on the strip is gone from the box NOW (also c11 pictures) |
| c4_walk | pwoods | short: he follows the cord, bent forward, eyes on the ground. Far behind, one trunk too many |
| c4_tracks | pwoods | close on the ground, from above: the cord, wet leaves, prints beside it in both directions, far apart: a long narrow shoe, a long bare foot, a shoe. His free hand goes down next to one: the print is almost twice as long. Water is still running into it. Line 99 |
| c4_poles | pwoods | he wipes moss off a tin plate: 39. Next pole 40. Then the wood drops into a flooded hollow: the pole there has fallen across the black water, and on the far side stands 42. The cord goes straight over. Line 102 |
| c4_cross | gap | ACTION, no words. He balances over the flooded hollow on the fallen pole, receiver at his ear, free arm out. It rolls a little; he drops to one knee; goes on. The cord hangs down into the water beside him |
| c4_below | gap | the black water from above: his reflection, the cord going down into it. The cord goes tight and pulls DOWN, twice. He holds the receiver with both hands, nearly goes in. Deep down something small shines like brass, and is gone. The cord comes free |
| c4_over | gap | he jumps the last bit, lands on the far bank beside pole 42 and looks back at the water. It's quite smooth |
| c4_behind, c4_pole | pwoods | c4_behind: "Who's that behind you?" he turns, nobody, goes on. c4_pole: he leaves the picture. The old telephone pole in the middle of the picture waits, then lowers its head and unfolds its hands |
| c4_quiet | pwoods | the hanging receivers. One after another they stop swinging. Line 93 |
| c4_tall | hunt | over his shoulder: fog, trunks, and she stands among them, quite far, hands folded, turned AWAY from us. He keeps quite still. Then the receiver says "Hold on." (line 110), and her head turns round to him |
| c4_look | acts_a | he looks at the receiver, then at her; he understands (line 109 "It heard the phone."); then he turns and runs out of the picture |
| c4_run | pwoods | HUNT. From the side: Wren runs, receiver at his ear, cord flying, trunks tearing past; behind him she walks, one step for ten of his, and doesn't fall behind. Line 94 |
| c4_feet | pwoods | HUNT. Low: his sneakers splash through and are gone. Quiet. Then one long neat shoe comes down, then a long bare foot, and water runs into the prints |
| c4_near | hunt | HUNT. He runs towards us, she is much nearer behind him, her head out of the picture; the voice in the receiver again (line 96) |
| c5_ivy | exch_now | HUNT. The exchange: he runs in from the left, the door |
| c5_shut | clues | inside, dark. He throws himself against the door, it shuts; he jams a broom or a plank under the handle. Light under the door. Two feet come and stop there, one in a shoe, one bare. Three soft, polite knocks |
| c5_hush | hide | close: Wren with his back to the door, quite still. The receiver says "Hold on." (line 111). He pushes it into his jacket with both arms and shuts his eyes. Behind him the wood of the door bends inward by one pixel, slowly: somebody is leaning an ear against it |
| c5_away | clues | the strip of light under the door: the feet stand; wait; then go. Only wet prints. He slides down the door. Line 97 |
| c5_room | exch_now | as before, but the stripes of moonlight go dark one after the other as something passes the windows outside. The chair is EMPTY and stands with its back to us |
| c5_tea | exch_now | his fingertip touches the cup and pulls back: hot |
| c5_coat | clues | no words now: by the door four brass hooks with name cards; three old coats grey with dust, the fourth hook empty: CRANE. On the floor under it a small clean spot in the dust, the shape of a pair of shoes. His fingertip follows the names and stops at the empty one |
| c5_rule | exch_now | not in his mind any more: his hand holds the strip from the box against the torn card. It fits (on "somebody's job") |
| c5_log | exch_now | he turns pages back: the same line on every page. He wipes the last row: wet ink on his fingertip. Then he turns the leaf: the next page has been torn out, only a jagged strip is left at the spine with the beginning of one pencil word, "Gone". Line 104 |
| c5_back | power | the board is dead. The cord goes in behind it. He crawls on his stomach into the narrow dark space behind the switchboard, between cables and dust, receiver between ear and shoulder |
| c5_wire | clues | close: the cut wire, two copper ends. Line 100, his hands start twisting |
| c5_one | power | the first row of lamps comes on, weak and amber, and shines through the gaps of the board. Through a gap he sees the window: far off between the trees, she stands in the light. The lamps flicker out: dark |
| c5_join | clues | his hands at the next wire, faster; a small spark |
| c5_two | power | the light comes on. She stands at the window, both long hands flat on the glass, her head cut off by the frame. Out |
| c5_dark | power | nearly black: only his eyes, and the receiver's rim. Something soft walks on the other side of the board. He feels for the last wire without looking |
| c5_three | power | he joins it. All the lamps come on, warm, and stay. The window is empty; two wet hand marks on the glass run down slowly |
| c5_set | acts_a | he comes out; one lamp glows stronger than the rest, RIVER ROAD BOX; he takes the headset from the desk and puts it on the free ear. No words |
| c5_who | acts_a | headset on. "Who are you?" |
| c5_chair | exch_now | her voice; the chair is still empty; behind it a cable moves by itself |
| c6_door | clues | the door from inside: the broom slides away without a sound, the door opens a hand's width, long grey fingers lie down round its edge, one after the other. All while Edith's kind voice has just stopped |
| c6_dive | hide | HUNT. He sees it, and dives under the desk with receiver and headset. The picture is at floor level |
| c6_feet | hide | under the desk, his view: planks, table legs, dust. A grey hem comes in from the left. One wet shoe. One bare foot. Slow. It passes; it's nearly gone |
| c6_voice | hide | very close: Wren and the receiver. It says "Hold on." (line 112). His eyes. He smothers it in his sleeve |
| c6_bend | hide | the feet stop. They turn, exactly, towards the desk. A long hand comes down into the picture and lies flat on the floor, an arm's length from him. The hem sinks: she is bending down. Then on the board above a lamp clicks, and the hand goes slowly up again |
| c6_under | hide | he still sits under there, headset on, the feet beside him; line 113 as a whisper; and Edith's warm voice begins to tell about the flood in his ear, while the thing that listens stands next to him. (That it's the same person he doesn't know yet; a careful viewer sees the same shoe later) |
| c7_hand | acts_b | he is under the desk: his hand flat on the floorboards beside a wet print |
| c7_dust | exch_now | low, at the floor, from under the desk: his sneakers, pulled in; the hem, the shoe and the bare foot walk on, away from him, to the chair; prints in the dust |
| c8_count | acts_b | no words. He creeps out from under the desk, looks left, looks right: nobody. He breathes easier (mouth shut, only the shoulders). Behind him, out of focus in the dark, something very tall sinks slowly into the chair |
| c8_sits | acts_b | line 68 over Wren at the desk; behind him the back of the chair, a dark round head above it, and the cables climbing up to her by themselves. He feels it and does not turn |
| c9_cord, c9_turn, c9_face | exch_now, dialop | as before; wet shoe prints from the door to the chair. c9_face now also has line 98 |
| c9_hear, c9_lean | acts_b, dialop | c9_hear ends after line 73. c9_lean (lines 74, 75): both of them in one picture. She bends down to him, very slowly, until her dial is next to the receiver at his ear: two people listening to one phone. He keeps quite still |
| c10_door | dialop | HUNT. The cord drags him out through the door; behind him she has to bend almost double to get through it, one long hand on the frame, amber holes in the dark |
| c10_woods | pwoods | HUNT. Side view, faster than before: the tight cord pulls him, she walks beside and past the trees with huge steps, all receivers lean and swing |
| c10_run | dialop | HUNT, the big picture of the film: from in front, Wren stumbling towards us with the receiver in both hands, she right behind and above him, filling the sky, dial glowing amber in the fog. Line 95 |
| c10_fall, c10_in | pwoods, pbox | c10_fall: he falls at the gap of pole 41 (see The mystery).  c10_in: he pulls the door shut with his foot or shoulder at the last moment |
| c11_clues | exch_now | line 105, three calm pictures cut on the sentences: the desk and chair; the empty hook CRANE; the wet prints on the boards, shoe, bare foot, shoe |
| c11_ask | acts_b | in the box. He looks up at her through the glass. For the first time he doesn't sound frightened, he asks her. Line 106 |
| c11_shoe | dialop | outside, whole figure: the Operator doesn't move. Then, very slowly, the dial tips down. She looks at her own feet: one shoe, one bare foot. The hands come apart. No words. The most touching picture of the film |
| c11_where | acts_b | Wren looks past her into the woods, thinking. Line 108 |

## Hand-over
`wren-poses` delivers first, at the end of `cast/wren.py`: `phone_run(k)` 8 frames side view with a proper run cycle, `phone_run_front(k)` 4 to 6 frames, `phone_crouch()`, `phone_push()` (against a door), and big hands: `hand_flat_ground()`, `hand_strip()` (holding a strip of card), `hand_page(k)`, `hand_point()` (one fingertip forward), `hands_wire(k)` 5 held steps of twisting two wire ends; `phone_crawl(k)` 4 frames on his stomach; `phone_balance(k)` 4 frames, free arm out; `phone_hide()` crouched small under a desk, knees up; `phone_smother()` big front face and shoulders, both arms round the receiver against his chest. `dialop` delivers first: `walk(k, h)` 8 frames side view, `walk_front(k)`, `hem_shoes(k)` (skirt hem with two shoes, large). Others: put a simple stand-in first and swap it when the real one is there.

New files: `hunt.py` = c4_quiet, c4_tall, c4_run, c4_feet, c4_near, c10_woods, c10_fall. `clues.py` = c5_shut, c5_away, c5_coat, c5_wire, c5_join, c6_door, c11_clues. `gap.py` = c4_cross, c4_below, c4_over. `power.py` = c5_back, c5_one, c5_two, c5_dark, c5_three. `hide.py` = c5_hush, c6_dive, c6_feet, c6_voice, c6_bend, c6_under. Everything else stays in the module of `film.py plan`.

## Working rules for everybody
- Read HUNT.md, SCRIPT.md, CONTRACT.md first. Write only your own files. No git, no installs, no paid tools, no full render; no command over a minute (longer: in the background). Test pictures only in `/tmp/claude-0/s/391580751063/scratchpad/op/<your name>/`.
- Look at every new shot as a strip of 8 or more (`film.py strip`), open it with Read, write down what is weak and fix it, at least three rounds. For walks and runs also look at 8 neighbouring frames in a row: feet don't slide, weight goes over the standing leg, head and hands follow late.
- At most 80 ms a frame. Subtitles y 210 to 247: keep clues above y 208. A shot develops until its end.
- Finish with a report under 150 words: done, looked at, weak or missing.
