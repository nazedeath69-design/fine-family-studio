# Display quality: phone, computer, TV (apply to the page and to every rendered video)

Native canvas is 480x270 (world 240x135 at 2x). Only integer multiples stay crisp:
| Target | Multiple | Output size | Use |
|---|---|---|---|
| Phone / web preview | 2x-3x | 960x540 or 1440x810 | quick review |
| YouTube HD (default master) | 4x | 1920x1080 | standard upload |
| TV / 4K | 8x | 3840x2160 | 4K upload, big screens |
Always scale with nearest-neighbor (ffmpeg: `-vf scale=1920:1080:flags=neighbor`), never bicubic or bilinear. Render frames at 480x270 and upscale at the end. Export 30 fps (24 for a filmic look), H.264 yuv420p, high bitrate (1080p about 16 Mbps, 4K about 45 Mbps), loudness about -14 LUFS.

Phone viewers (most YouTube traffic)
- Keep faces and action in the center 70% of the frame; nothing important at the edges.
- Subtitles: burned in, at least 5% of frame height, high contrast outline, max 2 lines, placed in the lower safe zone. Many watch muted.
- Wide shots must stay readable on a small screen: avoid more than 4 characters in a shot unless it is an establishing shot.
- Optional vertical cut for Shorts: crop 9:16 from the center on a hero shot; make teasers, not the full episode.

TV viewers
- Title-safe margin 5% on every side. Use 4K (8x) when possible. Avoid fast flicker and large flashes (flash max 2 frames and no more than 3 per second).
- Keep loudness steady; do not let music and effects overpower dialogue on TV speakers.

Page (interactive viewer)
- Canvas scales in whole steps when it fills at least 75% of the width, otherwise fills the width; pixel-perfect on TV and 4K.
- "Fullscreen / TV" button: black background, largest whole-number scale that fits the screen.
- Touch devices: buttons at least 44 px tall; no horizontal scroll; tap targets spaced.
- Verified sizes: 390x844 (phone), 1440x900, 1920x1080, 3840x2160.
