# Pixel horror Shorts
One strange thing per Short, made by **`RULEBOOK.md`** (the final rules for every Short), 50 seconds or longer and fast. Vertical 1080x1920, 30 fps, 270x480 art pixels shown x4.
- **Before planning a new story read `brand/CHANNEL.md`** (director, 23 Dec 2026): three Shorts first, then the long film (25 Dec 2026), no two stories on the same pattern, the About text.
- `engine/px.py`: the pixel engine (materials with 8-step colour ramps, texture clusters, lamps, wet-road mirror, text).
- `cast/`: Wren, the main character of every Short (`WREN.md`, `wren_sheet.png`). `python3 cast/lock.py <episode>` fails if he drifted or is missing.
- `brand/`: `pfp.png`, `banner.png` (2560x1440, text inside the phone-safe middle), made by `brand.py`.
- `01_never_wait_alone/`: `wide.py` (bus stop), `passenger.py`, `bus.py`, `counter.py` (shots), `CONTRACT.md` (cast, rules, shot list), `cast_sheet.py`, `UPLOAD.md` (title and description; the director uploads by hand).
- `02_now_there_are_two/`: Part 2 (`make.py` timeline and mix, `counter_close.py`, `counter_wide.py`, `marks.py`, `newcomer.py`, `seat.py`, `CONTRACT.md`, `UPLOAD.md`).
- `03_stay/`: Part 3, Wren STAYS (the director's decision): `make.py`, `door.py`, `counter3.py`, `past.py`, `hats.py`, `reunion.py`, `leaving.py`, `CONTRACT.md`, `UPLOAD.md`. `film_art.py` brings characters of the long films (Elsie, Tobias) onto the tall canvas. Ends with the telephone that starts Never Hang Up First.
- `04_never_hang_up/`: Never Hang Up First, Part 1 of the phone-box Shorts (the story round the long film The Operator): `make.py`, `face.py`, `box.py`, `phone.py`, `glass.py`, `CONTRACT.md` (the list of hooks and of what must stay secret), `UPLOAD.md`. `film_art.py` draws the film's painted layers on a tall canvas. THE VOICE is Wren's own voice with `"fx": "phone"` in `lines.json`.
- `05_hold_on/`: Never Hang Up First, Part 2 (Hold On): `print.py` (the handprint, the counting), `two.py` (his two reflections), `hang.py` (the hand above the hook), `make.py`, `CONTRACT.md`, `UPLOAD.md`. Uses Part 1's art modules. Ends on the vote HANG UP / HOLD ON; Part 3 is written after counting the comments.
- `07_quiet/`: The Whistler, Part 1 (leads to long film `../horror_long/03_shadow`): `shadow.py` (his silhouette, for the long film too), `wall.py` (shots at the wall), `chase.py` (the street from the front, lamps going out; Part 3 uses it too), `whistle.py` (the seven notes, on screen and in the sound; shared by all parts), `make.py`, `PLAN.md`, `UPLOAD.md`.
- `08_umbrella/`: The Whistler, Part 2: `road.py` (wet road in depth, people made of rain, umbrella), `run.py` (he runs from it; the hand on his shadow), `make.py`, `PLAN.md`, `UPLOAD.md`.
- `09_headlights/`: The Whistler, Part 3: `car.py` (headlight road, cars, light), `shots.py`, `make.py`, `UPLOAD.md`; plan in `07_quiet/PLAN.md`.
- `engine/short.py`: the shared builder (cuts, captions, HUD, watermark `MARK`, mix, render) for Part 2 onwards. The director wants `LifeOfTravelerOG` on every video.
- `brand/thumbs.py`: the thumbnails, one per part (Wren left, the threat right, a short line, a red PART plate). Add one for every new part.
- Voices: `skills/fine-family-studio/tools/vo.py prep lines.json voice/prep.json` (characters `hor`, `str`; local Chatterbox), then `/opt/cbx/bin/python align.py` for word times.
- Build: `python3 make.py all` (about 2 min), `make.py plan` = timeline, `make.py still 12.5 out.png` = one frame. Check: `/opt/cbx/bin/python check_mix.py never_wait_alone_watermark.mp4`.
- Channel for these Shorts: LifeOfTravelerOG (@lifeoftravelerog), not The Fine Family. Upload only when the director asks for that video, after they choose who can watch.
