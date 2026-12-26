# The Whistler: three Shorts before the first long film (hunted)
Director, 26 Dec 2026: two long films, three Shorts for each, "start with shorts of the first part". These are the three for film 1, made in order.
Same night as "Pole 41": the phone box is dark, somebody whistles. The road after it.
**He is only ever seen as a SHADOW in the Shorts** (torn wide brim, bent under a sack, very long fingers), never his body: the film shows him first. **Wren's shadow is whole at the end of every Short** (at the end of Part 1 he pulls at it and it stretches, but it holds on to Wren's feet), because the film starts with a whole one and he loses the pieces there.
Kept for the films: why he wants Wren's shadow, dogs, the sack emptied, the girl, blocking the light, how he is beaten, "no light, no shadow".

| | Title idea | Big question at 0 s | Answer at the end | Left open for the film |
|---|---|---|---|---|
| 1 `07_quiet` | I stopped walking. My shadow didn't. | WHOSE SHADOW IS THAT? | his. Loud is far away, quiet is close | why my shadow? |
| 2 `08_umbrella` | Nobody was holding the umbrella | WHO IS HOLDING IT? | people he has taken the shadow from: nobody can see them. They were warning him | he is right behind him |
| 3 `09_headlights` | An empty car turned its lights on | WHO TURNED THEM ON? | he did. He needs the light, not the dark | a town with every window painted black |

## Part 1
Place: a long old wall beside the road, a street lamp now and then on the other side of the road, so every walker's shadow stands big on the wall and overtakes him after each lamp. It has rained: puddles on the road, no rain in the air. Progress sign: the seven notes of the tune, small, top of the picture; each lights up when it is HEARD, missing ones stay dark.
The viewer takes the big shadow for Wren's own; when the picture returns we know that it isn't.
Second version (director, 26 Dec: "Part 1 looks boring, add more tense into it"): the stroll in the middle is a chase now. The lamp behind him goes out, he runs, the whistle gets quieter and he is relieved; then every note that stops takes a lamp with it, and a long shadow hand runs after his heels (`chase.py`, the street from the front). Under the last lamp: two shadows, one with a hat.
The whistle: loud with all seven, then two notes missing, two left, one, nothing.

## Part 2
Rain. The umbrella stands one lamp nearer each time. The viewer thinks the umbrella is the danger. He runs, and at each look back it is nearer; then it stands in front of him (`run.py`). The long fingers take the UMBRELLA's shadow and it is gone; at the end they close on his. The others are only seen as shapes the rain runs off, never filled in (being able to see them belongs to film 2). No rewind.

## Part 3
Dry again. A car stands in the road, empty. Its headlights go on: his shadow lies thirty metres long in front of him, and behind it stands a second one with a hat. He runs back and turns the lights off. Ends at the town.

## For the long-form chat (the director passes it on)
After Part 1 Wren knows that quiet means close, so the beat at 0:07 of film 1 ("the whistle fades, he slows down, relieved") needs a change, for example: he knows the rule, and this time it goes wrong all the same. The silhouette of the Whistler is in `07_quiet/shadow.py`, for both.

Third round, all three parts (director, 26 Dec): Wren is really frightened in the close-ups (`scared` in `wall.py`: wide eyes, open mouth, trembling, his head turns; locked pieces only). Beds and effects sink to near silence before the big scare of each part (`hush` in `engine/short.py`). Part 2 is 55.6 s instead of 61.2; the people of rain have a bright line and appear one after another; the umbrella turns to look at him in the opening. Part 3: the empty car rolls by itself, and a shadow crosses its empty seats.

## Part 1, fourth version: the rule book (director, 26 Dec: 25 to 35 seconds, no rewind; Part 1 first as a test, Parts 2 and 3 after the director's yes)
Told straight on, so the older notes above about the rewind, the tape and "felt" no longer hold.
```
Story in one sentence: the shadow beside Wren isn't his; its owner whistles far away and is silent when he is close.
Big question: WHOSE SHADOW IS THAT?     Answer, as a picture: the first picture again, "That was never my shadow."
Frame 1: his frightened face, big, the shadow with the hat beside him.   Sound at 0:00.0: his step and the wind
Hidden in the first 3 s: nobody is whistling (quiet = here)
Progress sign: seven notes; a lost note kills a lamp
Event by 5 s: a shadow in a hat, nearly as high as the wall (director, 26 Dec), steps into the light behind him and stops, its lamp goes out
Turn by 8 s: the whistle gets quieter, he thinks he is safe
Turns after that: two shadows, "That's not my hat" / silence, it bends down over him / it holds his shadow's hand and pulls
Last shot: it comes out from behind him to exactly where frame 1 has it
More danger, less telling (director, same day): it chases him along the wall; fingers behind him while he feels safe; a shot without words where the hand catches his shadow; the pull is a tug-of-war. "When he's loud, he's far away" is shown (second shot: he keeps his distance; the hand comes near only as notes go), not said
Left open for the film: why my shadow?
Title: The Whistle Went Quiet. My Shadow Kept Walking.   Searched word: whistle, #elsilbon
Tests: opening with face and danger; about 30 seconds
```

## Part 1, how he moves and what things are made of (director, 26 Dec)
Every full-body shot from the side uses his skeleton (`../cast/body.py`): pelvis, spine, shoulders, elbows, knees; feet stay where they are put, except while he is dragged; the step sounds are read from the frames in which a foot lands. Knees and elbows cannot bend the wrong way: `python3 joints.py` checks every frame of the film.
- loud: startled in order: head, shoulders and elbows, knees. - dash: sinks back over the rear foot, then pushes off, chest first. - losing: tired walk, shoulders against hips. - last: reaches for the braking step, leans back over it, swings on, hands on his knees. - bend: cowers. - grab: the arm is stopped, hips and legs run on under him, he swings round. - pull: chest jerked forward, then hips low behind his heels.
Light and materials (`engine/light.py`): normal maps, soft shadows, darkening in corners, light in the air, ACES, glow; roughness and shine per material; cracks, chipped bricks, damp, puddles. Puddles give back the wall, never him (a scrap of red coat looks like something else).
