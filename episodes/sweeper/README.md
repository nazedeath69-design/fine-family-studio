# The Sweeper: fight test for the new long-form channel
Not part of Wren's story, no Wren in it. Made 27 Dec 2026, not posted.
- `cast.py` Kaen (hero) and Young Master Gao, `sets.py` the temple in the snow, `fight.py` the 30 s fight on keyframes (`check` = planted feet, leg length, contacts), `moves.py` Kaen's 12 moves for later films (6 from the fight, 6 new), `pilot.py` the 46 s film, `mixdown.py` the sound, `speak.py` the voices (Kokoro, free, local).
- **`fight2.py` "One straw" (28 Dec 2026)**, 33 s, 2D: the hero is secretly overpowered. `check`, `still T out.png`, `mix out.wav`, `all out.mp4`; lines in `lines2.json`, voices with `speak.py 2`. `weapons.py` = six weapons, colour and black. **`RULES.md` = what the research says about bodies, pixels, fights and sound, with sources.**
- `three/` (dropped 28 Dec: the director chose 2D) the same fight in 3D (three.js, cel-shaded, no Blender): `export.py` turns the keyframes into joints per frame, `scene.js` builds and films the 3D scene, `make.sh` renders it.
- Nothing may pass through anything: `fight.py check` measures weapons against bodies in 2D, `node three/render.mjs check 0 1` does it in 3D. Both must list nothing (the pass at 1.25 to 2.0 s is not judged in 2D). Cloth, hair and hands are checked by eye on stills.
- Everything is free and local. Videos stay out of git.

## Credits for the description when posted
"Fox Hunting (Action Drums)" by NightWolfCFM (CC BY 4.0, freesound.org/s/439379) | "Viking.wav" by Lost_Dream (CC BY 4.0, freesound.org/s/576581), trimmed | "Melee Combat Whoosh" by EminYILDIRIM (CC BY 4.0, freesound.org/s/539172) | "object falls (5).wav" by FreqMan (CC BY 4.0, freesound.org/s/43603) | "thunder 1.wav" by infopablo (CC BY 3.0, freesound.org/s/21887) | Voices: Kokoro TTS (Apache-2.0). Other sounds: see `skills/fine-family-studio/assets/sfx/CREDITS.md`, `episodes/horror_long/*/sfx/CREDITS.md`.

"One straw" also needs: "Lighting Match (last strike)" by Poyekhali (CC BY 3.0, freesound.org/s/241290), trimmed; its other new sounds (wood hits, glass, ice, wind, drone) are CC0.
