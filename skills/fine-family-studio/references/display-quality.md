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

## Audio master (improvement pass)
`tools/fight_audio.py` masters the soundtrack itself: gain to -14 LUFS integrated, true-peak limiter, re-measure and
trim (up to 5 passes), landing within +-0.5 LU and <= -1.5 dBTP. Mux with plain AAC (no volume or limiter filter):
`ffmpeg -framerate 30 -i f%05d.jpg -f f32le -ar 48000 -ac 1 -i fight.f32 -vf scale=1920:1080:flags=neighbor -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out.mp4`
then check the MP4: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` (I about -14.5, Peak <= -1.5).
Buses: sfx (overlap control: the same sound restarted within 60 ms -6 dB, more than 4 one-shots in 250 ms pulled down,
repeats varied +-1.5 dB / +-3 % pitch), ambience (rain beds), music (real tracks named by the demo's `MUSIC`,
crossfaded loops, sidechain-ducked up to 8 dB under the sfx bus and dropped through hit-stops).

### Music and ambience (assets/music, credits in assets/music/CREDITS.md)
Demos name their beds: `MUSIC:[[t,'street_day'|'night_calm'|'fight_drums'|'suspense',gain dB],...]` and `AMBI:['amb_street',gain dB]`.
Each music track is set to RMS .056 (about 5 dB under the effects), ducked hard through hit-stops and up to 10 dB by the sidechain. The ambience goes on its own bus and is never ducked.
Picks were chosen by measurement (tempo, level range, brightness): street_day 123 BPM with an even level, night_calm 60 BPM, fight_drums 152 BPM and dark (leaves room for hits), suspense steady and dark.
Listening check (earshot realness, Dec 2026): street_day .96, night_calm .81, fight_drums .90, suspense ("Scary & Suspense") .97, amb_street .93 - all "real or pro-produced". The first suspense loop scored .40 ("likely synthesized") and was replaced. Sci-fi power one-shots (laser, charge, teleport) read "uncertain", which is normal for designed sci-fi sounds; they are always layered.
