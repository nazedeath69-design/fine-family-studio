# Writes UPLOAD.md: the upload text with chapter times taken from the film's own timeline, so they stay right after every change.
import film
CH = [('c1_book', 'The last page'), ('c2_wide', 'Behind the sign'), ('c3_road', 'The driver'), ('c4_rain', 'Full up'), ('c5_morning', 'The suitcase'), ('c6_walk', 'The promise'), ('c7_seasons', 'Twenty-four thousand nights'),
      ('c8_boy', 'The boy with the guitar'), ('c9_snow', 'The frozen pages'), ('c10_night', 'Night forty-one'), ('c11_page', 'The last page, again')]
t = [int(film.S[k]) for k, _ in CH]; assert t[0] == 0 and min(b - a for a, b in zip(t, t[1:])) >= 10   # YouTube: starts at 0:00, at least 10 s each
credit = open('sfx/CREDITS.md').read().split('## Copy into the video description (CC BY needs it)\n')[1].strip()
desc = f"""A stranger left me a notebook. The last page is about me.

If you're new here, this is my bus stop. It has one rule: never wait alone. I broke it. On the nineteenth night the wind got under the sign, and behind it I found the notebook of the man in the hat. It tells who he was, why he sat down beside me, and what the thing on the bench is really counting.

This is the long story behind the Shorts. It works on its own, too.

There's one seat left. There are three of us. Who gets on? Tell me in the comments.

{chr(10).join(f'{x // 60}:{x % 60:02d} {n}' for x, (_, n) in zip(t, CH))}

An original pixel horror story by LifeOfTravelerOG. The voices are computer-made.

{credit}
Everything else is CC0, with thanks to its recordists on Freesound.

#horror #pixelart #scarystories"""
assert len(desc) < 5000 and 'Elsie' not in desc and '<' not in desc
open('UPLOAD.md', 'w').write(f"""# Upload text: The Passenger (planned by the director on 23 Dec 2026, posted through vidIQ: Unlisted at 1 AM Philippine time on 24 Dec, Public at 3 AM)

**Title:** Never Wait Alone: I Found the Stranger's Notebook

**Description:**

{desc}

**Pinned comment:** One seat. Three of us. Who gets on?

**Tags:** pixel horror, horror story, scary story, never wait alone, bus stop horror, pixel art animation, creepy story, horror animation, animated horror story, ghost bus

**Thumbnail:** `thumb.png` (made by `thumb.py`). **Video:** `the_passenger_subtitled.mp4`, with the subtitles in the picture (`HL_SUBS=1 python3 film.py all`). `the_passenger.srt` is only for the version without them; adding it to this one would show the words twice.
""")
