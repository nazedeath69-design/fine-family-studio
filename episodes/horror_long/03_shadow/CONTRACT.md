# It's Eating My Shadow: build contract
480x270 art pixels shown x4 (1920x1080), 30 fps. Read all of `SCRIPT.md` first (the director approved it), then `kit.py`, `town.py`, `whistler.py` (the tools), and look at `python3 kit.py x.png`, `python3 whistler.py x.png`, `python3 town.py folder 30`.
`film.py` holds the timeline: `python3 film.py plan`, `times <shot>` (who speaks when), `strip <shot> out.png 8`, `still <shot> <sec> out.png`, `clip <shot> out.mp4`.

## How a shot works
One file, one owner. One function per shot, named like the shot: `def c4_door(t, T, c): -> uint8 (270, 480, 3)`. `t` = seconds since the shot began, `T` its length, `c.on(i)` / `c.off(i)` = when line i starts / ends in seconds of this shot, `c.word(i, n)`, `c.mouth(i, t)` = lips 0 shut / 1 half / 2 open. Lengths will still change by up to 30% (voices are being recorded): use `c` or fractions of `T`, never fixed seconds of a line. Start a file with `from kit import *`.
For the sound, each module exports `HITS = {'shot': [('what', share of T or lambda T, c: second), ...]}` for everything that makes a noise: steps landing, clicks, doors, glass, blows, falls. The picture and HITS must use the same numbers.
Budget: 0.35 s a frame on average, 0.9 s at most (no machine but this one: 4 cores, two people working on it, so never more than 2 processes at once). Paint sets once (`@lru_cache`, `@cached`, a wide Layer you slide over), then only light them. Whistler.walk / crawl cost 0.2 to 0.4 s; draw him once a frame.

## Look
- As in `town.py`'s chase: painted materials with worn surfaces, lamps that really light them (`V.begin()` before, `V.grade()` after), warm light against blue night, wet cobbles, haze in the light. Dark, but never so dark that a phone shows nothing: whatever matters is bright against dark or dark against bright. One subject per picture.
- Close-ups and big shapes over small figures. A small figure only when the emptiness is the point.
- Every shot has something moving all the time (lamp flicker, dust, slow push-in, eyes), no still picture for more than a second. Slow for suspense, hard and quick for threat.
- Movement: Wren's full body only on his skeleton (`cast/body.py` via `kit.B`): anticipation, weight, planted feet (a foot on the ground does not slide), knees and elbows bend the right way (`B.check`). Startle: head, shoulders, knees. Nothing warps.
- Wren is locked: only from `kit.face / fear / put_wren / figures` and other pieces of `cast/wren.py`; never redraw or resize a finished close-up unevenly. The red patch on his knee and his skin never glow. Puddles never show him.
- Bottom 40 px carry subtitles, bottom right the name: nothing important there.
- No gore, blood, bodies, bones. A bitten shadow is torn like cloth. No breath clouds as a joke, no screams. No writing except what the script names.

## Facts that must hold in every picture
- **His shadow is the clock.** Stage (see `kit.front(stage)`, the readable front view; prefer it over `sil`): scenes 3 and 4 = 1 (left hand gone), 5 and first half of 6 = 1, from the arm's fall in `c6_shoulder` = 2, 7 and 8 until `c8_leg` = 2, after it and 9 = 3, 10 from 3 down to 4 in `c10_down`, 11 = 4. A lost part of the body still exists but hangs dead: `kit.dead(pose, d, stage, tied)`; from `c7_ditch` on his left arm is tied to his chest (`tied=True`), after `c8_leg` he limps (`kit.limp`).
- No light, no shadow: when no lamp burns, nothing may be thrown anywhere. A lamp behind him throws his shadow in front of him, longer the lower the lamp.
- **The Whistler.** Loud = far, quiet = near. Before `c5_sack` he is ONLY a shadow without an owner (`kit.S.whistler(...)` silhouettes, long fingers). `c5_sack`: first time in the flesh, from behind/side, bent under the sack (`Wh.walk`). `c8_fold` on: without the sack, all fours (`Wh.crawl`). `c9_up`: far bigger than we thought. Under the hat only darkness and two wet points; never a mouth or a face. He is unhurried except on all fours. He never touches Wren himself, only his shadow.
- People without a shadow can't be seen. The old man can (he has his granddaughter's shadow: child-sized, a ribbon in its hair; it copies his movements).
- Town: every window painted black, a dog's collar on every door handle, no dogs, nobody. Night. It has rained. No cars with lights, no umbrella.
- Old man: about 70, tall, stooped, warm knitted waistcoat (moss green) over a grey shirt with rolled sleeves, big careful hands, white moustache and thin white hair, kind tired eyes, slippers. Drawn in the same style as Wren (4 heads tall in full view, a detailed close-up).
- The girl (only traces before scene 12): chunky boots with yellow laces.

## Owners (write only your own file; import from the others)
| file | shots | owner |
|---|---|---|
| `road.py`, `ditch.py`, `windows.py`, `last.py`, `sound.py`, `film.py`, `kit.py`, `town.py`, `whistler.py` | 1, 2, 7, 10, 11, 12 | lead |
| `street3.py`, `petrol.py`, `chase.py`, `cold.py` | 3, 4, 8 | A |
| `kitchen.py`, `gym.py` | 5, 6, 9 | B |
Something wrong or missing in a shared file: say so in your report, or work round it in your own file.
