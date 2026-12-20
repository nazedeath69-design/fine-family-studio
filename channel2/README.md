# Channel 2: The Muddles

A second channel, deliberately unlike Fine Family: bold bean characters, flat bright colours, thick outlines, real voices,
big captions. Built on the same studio tools behind the scenes, with its own cast, voices, music and look.

- `engine/bean.html`: the bean-character engine (Mom Dana, Dad Rob, Zoe, Milo; kitchen set; day/night; captions).
- `engine/cap.js`: frame capture (Playwright). `tools/vo2.py`: the Muddles' Voice Bible on the studio voice tool
  (shares no voice with Fine Family). `tools/music.py`: original music, synthesized.
- `the_last_slice/`: first Short. `lines.json` -> voices (`vo2.py`) -> `voice.json`; then `./render.sh`.

Credits: fonts Luckiest Guy and Baloo 2 (SIL Open Font License 1.1, via Fontsource). Sound effects are the studio's
licensed set (`skills/fine-family-studio/assets/sfx/CREDITS.md`, `assets/music/CREDITS.md` for amb_kitchen). Music is original.
