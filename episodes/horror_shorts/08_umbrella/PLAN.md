# The Whistler, Part 2: the umbrella
Series plan and rules of the three parts: `../07_quiet/PLAN.md`. Second version, by the rule book (director, 26 Dec 2026: "Remake Part 2 the same way"): 28.9 s, 75 words, 12 shots.
```
Story in one sentence: the umbrella that chases Wren is carried by people whose shadow the Whistler took; they are warning him.
Big question: WHO IS HOLDING IT?     Answer, as a picture: the first picture again. At first she seems to point AT him, a threat; at the end the same finger means the one behind him, a warning.
Frame 1: his frightened face, big; beside him a figure of rain under a yellow umbrella, pointing.   Sound at 0:00.0: rain on the cloth, a low boom
Second 0: somebody made of rain points at him; half a second later there is only the umbrella (diagnosis, 26 Dec: the frightening thing at 0:00, not a hint of it)
Hidden in the first 3 s: the hat over his head, under the question; nobody is whistling (quiet = here)
Progress sign: seven notes; one goes out each time it is nearer
Event by 5 s: the rain shows a head, a shoulder, an arm; he runs
Turn by 8 s: it isn't behind him any more, it stands in front of him
Turns after that: it points, but behind him / the huge shadow reaches over him and takes the UMBRELLA's shadow, no words / the umbrella is gone / she fades when the rain thins, and he bends over Wren / a whole crowd, all pointing
Last shot: ends exactly on frame 1, about 0.4 seconds after the last word
Second question, halfway (14.0 s): WHERE IS HE?   The letters go on a beat and he is there; answered at 16.3 s, when he takes the umbrella's shadow
Music and beat (director, 27 Dec): a creepy music box ("Nyctophobia") and his six suspense effects, every cut and reveal on the beat (`engine/beat.py`). The music stops with the whistle and comes back on the grab
Left open for Part 3 and the film: he is right behind him, and Wren still has his shadow
Title: Nobody Was Holding the Umbrella   Searched word: umbrella, #horror
Tests: colour (one yellow thing in a blue night) as the danger in frame 1
```
- `side.py`: the wet road from the side, the lamps BEHIND him, so his shadow falls towards us; `ahead` = the same road along its length; all shots. The Whistler is a shadow on the lit mist between the trees (`air=`). The people of rain use Wren's skeleton (`person`) and have no shadow; what they carry has one, until he takes it.
- `road.py`: umbrella, rain, outlines, road along its length. Part 1 and Part 3 use it too.
- Movement: startled, sinks back, pushes off (`dash`); braking step, leans back over it (`front`); cowers, hops back from the arm (`quiet`). `python3 joints.py` checks all poses and planted feet.
- His own shadow stays whole (it is needed for the film).
