# Channel 2: The Muddles

A second channel, deliberately unlike Fine Family: bold bean characters, flat bright colours, thick outlines, real voices,
big captions. Built on the same studio tools behind the scenes, with its own cast, voices, music and look.

- `engine/bean.html`: the bean-character engine (Mom Dana, Dad Rob, Zoe, Milo; kitchen set; day/night; captions).
- `engine/cap.js`: frame capture (Playwright). `tools/vo2.py`: the Muddles' Voice Bible on the studio voice tool
  (shares no voice with Fine Family). `tools/music.py`: original music, synthesized.
- `the_last_slice/`: first Short. `lines.json` -> voices (`vo2.py`) -> `voice.json`; then `./render.sh`.

Credits: fonts Luckiest Guy and Baloo 2 (SIL Open Font License 1.1, via Fontsource). Sound effects are the studio's
licensed set (`skills/fine-family-studio/assets/sfx/CREDITS.md`, `assets/music/CREDITS.md` for amb_kitchen). Music is original.

## Inside (pixel-art cutaway loops, `inside/`)
30 s, no narration: time stamps, pointer labels, seamless loop. `core.js` holds the clock and pixel helpers, `cap.js` captures frames (`PAGE=` picks the page).
- **Inside a cavity**: `inside/render.sh` (`outside.js` face shots, `tooth.js` cross-section, `actors.js` bacteria and tools, `phonk_theme.py`, `cues.py`).
- **The Forgotten Sandwich**: `inside/sandwich/render.sh`, first episode with **Nib**, the angry toast crumb in a hard hat. `sound.py` writes the phonk loop; `warp()` puts every day jump on a beat.
- **Inside the Keyboard**: `inside/keyboard/render.sh`. Nib lives under the H key; every kick drum in `beats.js` slams a key.
- **Inside the Washing Machine**: `inside/washer/render.sh`. Nib in a jeans pocket; the drum swings on the beat, the spin cycle is the drop.
- **Inside the Toaster**: `inside/toaster/render.sh`. The bread in the slot is Nib's mom; the pop is the drop, a hand takes her for breakfast.
- **How a Car Engine Works**: `inside/engine/render.sh`. Nib rides a piston through the four real strokes (intake, compression, power, exhaust); the bangs land on the kicks, the drop is all four cylinders firing 1-3-4-2, then he leaves by the tailpipe and comes back in through the air intake. Music is 160 BPM (20 bars = 30 s) instead of the kit's 128.
- **How a Speaker Works**: `inside/speaker/render.sh`. 160 BPM. The kicks drive current, coil, cone and air; Nib is thrown by the cone, surfs a wave up into an ear, hits the eardrum and falls back.
- `nib.js` is Nib (one design for all episodes), `tools/phonk.py` the shared phonk kit. Output is 2160x3840. `node inside/thumbs.js outdir` makes the thumbnails.
- Font: Silkscreen (OFL, licence in `inside/fonts/`). All art, music and effects are our own.
