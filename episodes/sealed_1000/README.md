# Film 1: sealed for 1,000 years
`SCRIPT.md` = version 1 (approved), `SCRIPT_2.md` = version 2 (secretly overpowered, proposal). Not posted.
- **`opening.py`** (28 Dec 2026, fourth version: new bodies and golem): a sample of version 2, 50 s: the betrayal, the lid pushed open with one finger, the road, the boss, one fight seen twice, and 1,000 years later the broom that hides a sword (`reveal.py`; in the film this comes much later). `check`, `still T out.png`, `mix out.wav`, `all out/opening_sample.mp4`. The song and the truth run on one set of keyframes; in the song the camera is never where Dain is (`check` measures that, the contacts and the leg lengths).
- `staging.py`: depth, sunset light and shadows, the walk, dust, the giant from the front, Dain's own hands (POV). `python3 staging.py out.png` = sheet. `score.py`: the whole soundtrack.
- **The look (28 Dec 2026, from the director's reference sheets; our own designs, the references are not in git):**
  - `hero.py`: the bodies. Same joints and poses as `../sweeper/cast.py`, so every fight pose works. `CLOCK[0]` is the film's time and moves the cloth.
  - `party.py`: the five friends' weapons, and **the big faces for close-ups: the front view of sample 3, which the director chose. Do not replace them.**
  - `folk.py`: the old sweeper, the smith, the keyguard, the last soldier. A new person = one entry in `WHO` (colours) plus small functions for what only they wear.
  - `golem.py`: the Gatekeeper and the tools for stone, moss, ferns, vines and the sign. `monsters.py`: Bellback, the Hollow Stag, Frostmane, the Hush, the Dregs.
  - `python3 sheets.py cast|folk|monsters out.png`, `python3 sheets.py living out.mp4` (all of them moving, 18 s).
- Lines `../sweeper/lines3.json`, voices `python3 speak.py 3` in `../sweeper`. Everything is free and local; videos and voices stay out of git.

## Credits for the description when posted
Music: "Woodland Fantasy", "Dark Descent - Extended Cut", "The Fall of Arcana", "Defying Commodus" by Matthew Pablo (CC BY 3.0, opengameart.org), trimmed, one part played backwards. The new last ten seconds also use `sky_choir`, `war_braams` and `night_calm`: their credit lines are in the music library's CREDITS.md.
Sounds: Gregor Quendel "Free Cinematic Sound Effects" (CC BY 4.0), copyc4t "Archers shooting" (CC BY 3.0), Michel Baradari "2 High Quality Explosions" (CC BY 3.0), hykenfreak "Movie Trailer Boom" (CC BY 4.0, freesound.org/s/207755), MeijstroAudio "Deep Cinematic Impact" (CC BY 4.0, freesound.org/s/377303) | plus the first credits line of `../sweeper/README.md`. Everything else is CC0; links in the library's CREDITS files.
