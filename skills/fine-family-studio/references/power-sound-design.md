# Power and ability sound design (reference for sourcing and mixing)

Researched layering rules, turned into a sourcing list. Every layer is a real licensed recording (Openverse:
Freesound/Jamendo, CC0/CC BY/PD; earshot `realness` must say "real or pro-produced"); code only trims, pitches,
layers, fades and levels them.

## Principles
- **Charge then release.** A charge is the build-up (a rising whine as power gathers), the blast is the release (zap,
  bolt, shockwave). Pair them: the charge ends 30-250 ms before the release transient.
- **Stack 3-5 layers, each with a job:** transient (the "click" of the hit), body (tone/whine/hum), weight (sub boom,
  felt more than heard), air (whoosh/tail), texture (crackle, debris, shimmer). Retro spells use 3-8 layers.
- **Shields:** a bright electric thump with a warbling shimmer on impact; a low steady hum while raised.
- **Real-world texture under sci-fi:** electrical arcs, plasma-speaker crackle, transformer hum, tesla coil zaps
  make energy sounds believable.
- **Anime build-up:** a rising sound from inside the character, a moving pass-by, held tension, then a boom layered
  with a bright chime that ties back to the build.

## Per ability (current page abilities -> layers to source)
| ability (fight_audio kind) | transient | body | weight | air / tail | texture |
|---|---|---|---|---|---|
| energy charge (`charge`) | - | rising synth/turbine whine | sub swell | - | electric crackle |
| energy blast / laser eyes (`zap`) | sharp electric zap | laser tone | short sub thump | whoosh tail | sparks |
| force field / shield (`shield`) | electric thump | warbling shimmer, hum loop | - | - | glassy ring |
| teleport (`tp`) | pop | reverse swell | - | air puff | sparkle |
| ground pound (`pound`) | body hit / slam | - | big sub boom | dust whoosh | debris, rubble |
| flight / dash (`fly`) | - | - | - | wind rush, doppler pass | cloth flap |
| aura / power-up (`aura`) | - | low hum loop | - | - | crackle, fire roar |
| beam clash (`beamclash`) | two zaps | grinding tone | boom | - | sizzle |
| fire / ice breath | ignition whoosh / crystal crack | flame roar / frost hiss | - | - | crackle / tinkle |

## Mix
SFX above the music; music sidechain-ducked (a few dB is already audible; fight_audio uses up to 8 dB) and dropped
through hit-stops. One-shots peak-normalised before layering; beds by loudness. Master -14 LUFS, <= -1.5 dBTP.

## Sources
- Charge vs blast, shield hit, energy blast build: [sfxengine: electricity sound effects](https://sfxengine.com/blog/electricity-sounds-effects)
- Anime power build-up stages: [Boom Box Post: designing an anime super power build-up](https://boombox-post.squarespace.com/blog/2022/7/5/designing-an-anime-super-power-build-up)
- Layer counts for spells: [Game Developer: making of RPG Magic 2 sound pack](https://www.gamedeveloper.com/audio/making-of-rpg-magic-2-sound-pack)
- Real-world texture (plasma speakers) for energy weapons: [Krotos: sci-fi weaponry sounds](https://www.krotosaudio.com/?p=181916)
- Ducking depth: [Sound On Sound: Duck Tales](https://www.soundonsound.com/techniques/duck-tales), levels: [Unity Learn: audio mixing](https://learn.unity.com/tutorial/audio-mixing-1)

## What is in the mixer now (sourced Dec 2026, Freesound via Openverse, CC0 / CC BY; credits in assets/sfx/CREDITS.md)
| event | layers (gain) |
|---|---|
| charge | pw_charge (.22) + old riser (.14) + pw_hum aura (.05). The hum is a steady full-scale tone: keep it low or it masks the release |
| zap (laser, blast, beam) | pw_laser transient (.5) + old zap body (.25) + pw_blast low weight (.2 + .12 x g) |
| tp | pw_tp (.55) + old blink (.25) + pw_spell sparkle tail (.15) |
| whoosh (take-off, thrown crate) | pw_whoosh (.75) + old whoosh (.3) |
| swish | old whoosh and pw_whoosh alternate |
| fall 'slam' (ground pound, landing) | body fall + pw_slam (.7, pitched down) + pw_blast (.25) |
| block next to a zap | + pw_shieldhit (.4) |
Measured on the abilities demo: shots rise 4-7 dB over the moment before them, the music bed sits at about -18 dB.
