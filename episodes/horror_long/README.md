# Pixel horror, long videos
Widescreen, 10 to 15 minutes each (director's order), same cast and rules as `../horror_shorts/` (read its README and `cast/WREN.md` first). One Claude chat works on the long videos, others on the Shorts.
- **Before planning a new story read `../horror_shorts/brand/CHANNEL.md`** (director, 23 Dec 2026): three Shorts first, then the long film (25 Dec 2026), no two stories on the same pattern, the About text.
- `01_the_passenger/`: who the stranger was. Finished 22 Dec 2026 (11:44), sent to the director, who uploads it by hand. `SCRIPT.md`, `CONTRACT.md` (build plan), `UPLOAD.md` (title, description, chapters). Rebuild: `film.py all` (about 7 minutes), `thumb.py`, `upload.py`. The video and the thumbnail stay out of git until it is on YouTube.
- `02_the_operator/`: the phone box (Never Hang Up First), long video 2. Fourth version, 12:51, public since 25 Dec 2026: https://www.youtube.com/watch?v=E0QPMo_RBo0 (`python3 film.py all` makes `the_operator.mp4`). Script `SCRIPT.md`, upload text `UPLOAD.md`. Do not rerun `align.py`: the word times in `voice/words.json` were corrected by hand. `SHORTS_OUTLINE.md` is the plan for the three Shorts around it (Part 1, Part 2 with the vote, then this video, then Part 3).

## Rule book for long films (from a guide the director brought, 26 Dec 2026, fitted to our own rules)
Its numbers have no source; they are targets until our own curves say otherwise.
1. **About 10 minutes** (director's range 10 to 15; the guide says 8 to 10, so aim for the short end and never stretch).
2. **First 5 seconds confirm the click:** the picture and first sentence show the mystery of the title. The opening meets the last picture of the last Short, never repeats the Short. No intro, no logo, no history before the danger.
3. **Shape:** 0:00 cold open and stakes · 0:45 he tests the rule and finds the hole in it · 3:00 clues he can touch, no lecture · **4:30 a real twist** · 6:00 the rule stops protecting him · about 8:30 the answer · then one clean new question.
4. **Every 60 to 90 seconds** one small question is answered and a worse one opens (at most 120). Chapters sit there.
5. **Cuts breathe:** 6 to 12 seconds for suspense, but always with something moving in them (rain, lamp, eyes, slow push-in); 1.5 to 3 seconds for threat. Never a whole film at Shorts speed.
6. **The progress sign changes over the whole film** and near the end does something it shouldn't.
7. **Three sound zones:** safe, wrong, danger. Silence before the reveal, no loud jump scare.
8. **Voice 135 to 150 words a minute,** 0.8 to 1.5 seconds of rest after a chilling line.
9. **End screen at once:** no fade, no thanks. The last 15 seconds carry the cards over a picture that still moves.
10. **Thumbnail:** one threat, at most 3 words. Related videos of the Shorts: Part 1 → Part 2 → Part 3 → the film (see CHANNEL.md).
**Not taken over:** a compilation of the Shorts, or "The Complete Rules of..." titles (no story is made of cut-up Shorts, and the rule pattern has been used twice); score or time displays on screen (our signs are in the world itself: a shadow, a lamp, a pole number).

## Reach first (from the diagnosis chat, 26 Dec 2026; numbers are private and stay out of this repo)
Look for the problem in this order, and fix the first one that is true: **not shown** (topic, title words) -> **shown but not clicked** (title, thumbnail) -> **clicked, gone within a minute** (opening) -> **drifts off** (story). For our long films it is most likely the first: hardly anybody has seen them, so their curves can't tell us anything about the story yet.
**Every long film passes this gate BEFORE its script is written:**
1. **Title and a rough thumbnail first.** A stranger who knows nothing about Wren sees both for two seconds and says what is going wrong in it, and wants to know more. If not, change the title or the opening, not the thumbnail text.
2. **Title = the frightening thing in plain words + what it is,** for example `It's Eating My Shadow | Animated Horror Story`. The first half within about 45 characters, no names, no part number first, nothing one can only understand after the Shorts.
3. **First line and first picture are the title and thumbnail** (within 5 seconds).
4. **The way in from the Shorts exists on upload day:** Related videos in a chain (Part 1 → Part 2 → Part 3 → this film; director, 26 Dec 2026), end screen on the older film, playlist in story order, link in the descriptions.
5. **After 7 days** the director sends impressions and click rate (Studio, Reach) and the curve. Below a few hundred impressions judge only reach, never pacing.
**Not taken over from the diagnosis:** a spoken "full story on my channel" (against the Shorts rule book), and judging the films by a single viewer's watch time.
