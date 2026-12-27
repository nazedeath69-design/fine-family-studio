# The Whistler, Part 3: the headlights
Series plan and rules of the three parts: `../07_quiet/PLAN.md`. Second version, by the rule book (director, 26 Dec 2026: "remake Part 3 the same way"): 31.7 s, 83 words (three over the limit), 15 shots.
```
Story in one sentence: an empty car hunts Wren so that its light makes his shadow long enough for the Whistler to catch; he runs back at it and turns the light off.
What people are watching that it fits: the driverless car, an old and well known fear; no new search was done for this part
Different from Parts 1 and 2 in: the danger (a machine, from behind AND at the end of his shadow), what he does (he attacks), the ending (no loop)
Big question: WHO TURNED THEM ON?     Answer, as a picture: the first picture again, and now a man in a hat sits behind the wheel. HE DID.
Frame 1: his frightened face, big; beside him the car with its lights on and nobody in it.   Sound at 0:00.0: a switch, a deep boom, the engine
Hidden in the first 3 s: the belt is fastened around nobody
Progress sign: the seven notes; they go out as the car drives him towards the end of his own shadow. Lights off: all seven are back
Event by 5 s: it jerks towards him; the wheel turns by itself; it drives at him
Turn by 8 s: it isn't running him down, it makes his shadow longer
Turns after that: a hat stands where his shadow ends (10.6) / long fingers reach for the shadow of his head (12.2) / he turns round and runs AT the car (14.6) / fingers on the switch (17) / he sits in it (19) / two hands fight for the switch, no words (21.8) / dark, and he is gone (23.5)
Second question, halfway (15.3 s): WHY RUN AT IT?   Answered at 23 s: to turn the light off
Music and beat (director, 27 Dec): a creepy music box ("Nyctophobia") and his six suspense effects, every cut and reveal on the beat (`engine/beat.py`). The music dies with the light; the end is left to the whistle
Last shot: the town, every window painted black. A low lamp comes on behind him and his shadow runs into the town: the film starts on this picture
Left open for the film: they know about him. What do they know?
Title: This Car Is Empty. Its Lights Just Came On   Searched word: car, #horror
Tests: does an ending that leads into the long film bring anybody there (Related video)
```
- `car.py`: `along` = the road along its length, `view` = from the side, both without any lamp: only the car gives light. His body cuts its beam and throws a shadow over the asphalt. `front`, `side` = the car: paint, rust (brown, never red), chrome, glass.
- `shots.py`: movement: startled, sinks back, pushes off (`dash`); turns on the spot and runs at it (`back`); cowers, turns, runs (`away`). `python3 joints.py` checks all poses and planted feet.
- The Whistler is only a shadow, also behind the glass. His hands never close on Wren's shadow: it stays whole for the film.
- No light means no shadow: with the lights off nothing may be thrown on the road.
