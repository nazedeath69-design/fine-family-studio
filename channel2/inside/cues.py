# Sound cues for "Inside". Retime here, then:
#   python3 cues.py             -> cues.json (paths are relative to this folder)
#   episode_mix.py cues.json mix.wav
#   python3 cues.py mix.wav     -> trims mix.wav in place to exactly 30 s that loops. Needed: the mixer's limiters start with ~14 ms of
#                                  silence, so the cue list runs LATENCY longer and this cuts that silence off the front
import json, os, sys
# ---- times (s), from T in core.js ----
IMPACT = 0.45                                   # candy hits the tooth
ZOOM = 1.4
TEASER = 2.4
TINKLES = [3.85, 4.4, 5.05]
BUBBLES = 6.5
ACID_DRIPS = [7.48, 8.27, 9.09, 9.88, 11.42, 12.73]
CRUMBLES = [10.2, 11.7, 13.4, 14.7]
NERVE = [15.6, 16.15, 16.6, 16.97, 17.27, 17.52, 17.73]   # gaps shrink: faster and faster
DRILL = 18.5
FILLS = [21.3, 22.4, 23.2]
CURES = [22.0, 22.8, 23.6]                      # the blue light flashes in actors.js
POLISH = 24.62
SPARKLE = 25.4
BUMP = 25.8
RETURN = 29.0
LABELS = [3.9, 7.0, 8.3, 10.2, 13.2, 16.2, 18.8, 21.4, 22.6]
LENGTH = 30.0
LATENCY = 0.05

if len(sys.argv) > 1:
    import numpy as np, soundfile as sf
    x, sr = sf.read(sys.argv[1]); n = int(LENGTH * sr); i = int(np.argmax(np.abs(x) > 1e-4))
    if len(x) == n: print('already trimmed'); sys.exit()
    assert 0 < i < LATENCY * sr and len(x) >= i + n, (i, len(x))
    sf.write(sys.argv[1], x[i:i + n], sr); print(f'trimmed {i / sr * 1000:.1f} ms'); sys.exit()

cues = [{'t': 0, 'layer': 'MUS', 'snd': './music/inside_theme_mix.wav', 'g': -22, 'd': LENGTH + LATENCY, 'desc': 'theme'}]
def sfx(t, name, g, desc, **k): cues.append({'t': round(t, 3), 'layer': 'SFX', 'snd': f'./sfx/{name}.wav', 'g': g, 'desc': desc, **k})
sfx(IMPACT - .4, 'candy_hit', -2, 'candy whoosh and crunch')         # the crunch is 0.4 s into the file
sfx(ZOOM, 'zoom_whoosh', -16, 'zoom into the tooth')
sfx(TEASER, 'thump_zap', -7, 'teaser thump and small zap')
for i, t in enumerate(TINKLES): sfx(t, 'sugar_tinkle', -17, 'sugar crystals land', rate=[1, .92, 1.06][i])
sfx(BUBBLES, 'bubbling', -17, 'bacteria bubbling', fi=.2, fo=.5)
for i, t in enumerate(ACID_DRIPS): sfx(t, 'acid_fizz', -15, 'acid drip and fizz', rate=[1, .92, 1.04, .88][i % 4])
for i, t in enumerate(CRUMBLES): sfx(t, 'crumble', -15, 'soft crumble', rate=[1, .9, .95, .85][i % 4])
for i, t in enumerate(NERVE): sfx(t, 'nerve_pulse', -14 + .3 * i, 'nerve pulse')
sfx(DRILL, 'drill_soft', -25, 'muffled drill with water')
for i, t in enumerate(FILLS):
    sfx(t, 'fill_squish', -13, f'filling layer {i + 1}')
    sfx(CURES[i], 'cure_beep', -19, 'curing light', rate=[1, 1.122, 1.26][i])   # a step higher per layer
sfx(POLISH, 'polish', -18, 'polishing brush')
sfx(SPARKLE, 'sparkle', -14, 'sparkle chime')
sfx(BUMP, 'boing', -11, 'little bump')
sfx(RETURN, 'candy_return', -17, 'candy comes back', d=LENGTH - RETURN, fo=.12)
for t in LABELS: sfx(t, 'label_pop', -20, 'label pop')

here = os.path.dirname(os.path.abspath(__file__))
for c in cues: assert 0 <= c['t'] < LENGTH and os.path.exists(os.path.join(here, c['snd'])), c
cues.sort(key=lambda c: c['t'])
json.dump({'length': LENGTH + LATENCY, 'lufs': -14, 'bus_ratio': 1.5, 'cues': cues}, open(os.path.join(here, 'cues.json'), 'w'), indent=1); print(len(cues), 'cues')
