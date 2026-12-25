# Writes UPLOAD.md: the upload text with chapter times taken from the film's own timeline, so they stay right after every change.
import film
CH = [('c1_ear', 'Thirteen minutes past three'), ('c2_road', 'Two of me'), ('c3_coin', 'Something only I would know'), ('c4_walk', 'The cord'), ('c5_ivy', 'The exchange'), ('c6_desk', 'The night desk'), ('c7_rain', 'One line'),
      ('c8_man', 'Four minutes'), ('c9_cord', 'Two ends'), ('c10_amber', 'The cord goes tight'), ('c11_clues', 'You first')]
t = [int(film.S[k]) for k, _ in CH]; assert t[0] == 0 and min(b - a for a, b in zip(t, t[1:])) >= 10   # YouTube: starts at 0:00, at least 10 s each
credit = open('sfx/CREDITS.md').read().split('## Copy into the video description (CC BY needs it)\n')[1].strip()
desc = f"""You pick up a ringing phone, and the voice on it is yours.

There's a red phone box on a road where nothing drives anymore. It rings every night at 3:13, and it has one rule: never hang up first. I answered it. Now there are two of me on the line, and one of us already hung up. So I followed the cord into the woods, to find out who is still putting the calls through.

Something out there is following it too. It doesn't look for you. It listens. And the phone won't stop talking.

This story works on its own. If you've waited at the bus stop with me, you'll know one of the voices.

There's a mystery in this one, and every clue is on screen. Hang up, or hold on? Tell me in the comments.

{chr(10).join(f'{x // 60}:{x % 60:02d} {n}' for x, (_, n) in zip(t, CH))}

An original pixel horror story by LifeOfTravelerOG. The voices are computer-made.

{credit}

#horror #pixelart #scarystories"""
assert len(desc) < 5000 and not any(x in desc for x in ('Elsie', 'Edith', '<'))
open('UPLOAD.md', 'w').write(f"""# Upload text: The Operator (public since 25 Dec 2026)

**Link:** https://www.youtube.com/watch?v=E0QPMo_RBo0

**Title:** The Phone Rings at 3:13. The Caller Is Me.

**Description:**

{desc}

**Pinned comment:** HANG UP or HOLD ON? And did anyone else look at her feet?

**Tags:** pixel horror, horror story, scary story, phone horror story, phone box, pixel art animation, creepy story, horror animation, animated horror story, 3am story

**Thumbnail:** `thumb.png` (made by `thumb.py`). **Video:** `the_operator.mp4`, with the subtitles in the picture (`python3 film.py all`). Don't add `the_operator.srt` to it; that would show the words twice.
""")
