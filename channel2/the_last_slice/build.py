# "The Last Slice" (channel 2, the Muddles): builds timeline.json (picture) and cues.json (sound) on the clock of the
# recorded voice takes (voice.json from ../tools/vo2.py), so every mouth, caption and sound lands on the real line.
#   python3 build.py   then   ./render.sh
import json, os, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
LINES = json.load(open(os.path.join(HERE, 'lines.json'))); VO = json.load(open(os.path.join(HERE, 'voice.json')))
WORDS = json.load(open(os.path.join(HERE, 'words.json')))   # ../tools/words.py: Whisper word timings per line
SFX = 'sfx/p1/'; MY = os.path.join(HERE, '..', 'assets', 'sfx') + '/'   # channel 2's own sounds (earshot, free to use)

def env(path):   # mouth openness per frame from the take's loudness
    a, sr = sf.read(path); a = a if a.ndim == 1 else a.mean(1); hop = sr // FPS
    r = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
    r = np.clip(r / (r.max() * .6 + 1e-9), 0, 1); r[r < .12] = 0
    return [round(float(v), 2) for v in r]

lines, cues, caps = [], [], []
def say(i, t0, text=None, hot=()):   # place line i at t0; returns its end time
    d = VO[i]['dur']; lines.append(dict(who=LINES[i]['who'], t0=round(t0, 3), t1=round(t0 + d, 3), env=env(VO[i]['file'])))
    cues.append(dict(t=round(t0, 3), layer='DLG', snd=VO[i]['file'], desc=f"{LINES[i]['who']}: {LINES[i]['text']}"))
    text = text or LINES[i]['text'].replace('... ', '')
    ws = [round(t0 + w[1], 3) for w in WORDS[i]] if len(WORDS[i]) == len(text.split()) else None   # word-by-word reveal
    caps.append(dict(t0=round(t0, 3), t1=round(t0 + max(d, .9) + .25, 3), text=text, hot=list(hot), ws=ws))
    return t0 + d
def sfx(t, snd, g, **k): cues.append(dict(t=round(t, 3), layer=k.pop('layer', 'SFX'), snd=snd, g=g, desc=k.pop('desc', os.path.basename(snd)), **k))

A = {i: [] for i in ('zoe', 'milo', 'rob', 'dana')}
def key(who, t, **k): A[who].append(dict(t=round(t, 3), **k))

# ---- shot 1: day, the pact ----
key('zoe', 0, x=250, dir=1, emo='sly', look=[.6, .35], arms='down')
key('milo', 0, x=830, dir=-1, emo='angry', look=[-.7, 0], arms='fists')
e1 = say(0, .15, 'Okay. Nobody touches the LAST SLICE.', ('last', 'slice'))
key('zoe', e1 + .1, x=250, dir=1, emo='smug', look=[.6, 0], arms='down')
e2 = say(1, e1 + .35, 'Obviously.')
key('milo', e2 + .1, x=830, dir=-1, emo='sly', look=[-.7, 0], arms='fists')
key('zoe', e2 + .1, x=250, dir=1, emo='sly', look=[.7, 0], arms='down')
w0 = e2 + .4; w1 = w0 + 1.2                                     # Dad walks in humming, sees the standoff
key('rob', 0, x=1320, dir=-1, emo='happy', look=[-.3, 0], hide=True)
key('rob', w0, x=1320, dir=-1, emo='happy', look=[-.3, 0])
key('rob', w1, x=940, dir=-1, emo='happy', look=[-.9, 0])                # double take: kids, slice, KIDS
key('rob', w1 + .3, x=940, dir=-1, emo='neutral', look=[-.5, .55])
dt = w1 + .6
key('rob', dt, x=940, dir=-1, emo='shock', look=[-.9, 0])
key('rob', dt + .7, x=940, dir=-1, emo='shock', look=[-.6, .5])
key('zoe', dt, x=250, dir=1, emo='sly', look=[1, 0], arms='down')       # both kids glare at him
key('milo', dt, x=830, dir=1, emo='angry', look=[1, 0], arms='fists')
e3 = say(2, dt + .9, '...Nope.')
key('rob', e3 + .15, x=940, dir=-1, emo='scared', look=[-.8, 0], act='back')
key('rob', e3 + 1.45, x=1380, dir=-1, emo='scared', look=[-.8, 0], act='back', lin=1)
key('rob', e3 + 1.5, x=1380, dir=-1, hide=True)
for k in A['rob']: k['z'] = -1   # Dad stands in the doorway behind Milo
S1 = e3 + 1.5
key('zoe', S1, x=250, hide=True); key('milo', S1, x=830, hide=True)
sfx(0, 'music/amb_kitchen.mp3', -30, layer='AMB', d=S1, fo=.3)
sfx(0, os.path.join(HERE, 'music', 'day_theme.wav'), -23, layer='MUS', d=dt + .05, fi=.6, fo=.15)
sfx(w0, MY + 'steps_wood.wav', -27, d=1.3, fo=.1, desc='Dad walks in on the wooden floor')
sfx(dt, SFX + 'meme_scratch.mp3', -17, desc='record scratch: the double take')
sfx(dt, MY + 'pop.wav', -21, desc='pop: Dad\'s "!"')
sfx(e3 + .15, MY + 'steps_wood.wav', -28, d=1.4, fo=.2, rate=.9, desc='Dad backs out')

# ---- shot 2: 3 AM, the hallway: Zoe sneaks out, then Milo, each sure they're the only one up ----
H0 = S1; doorL, doorR = H0 + .15, H0 + 2.2
key('zoe', H0 + .55, x=230, dir=1, emo='sly', look=[-1, 0], arms='sneak')      # steps out, checks left...
key('zoe', H0 + .95, x=230, dir=1, emo='sly', look=[1, 0], arms='sneak')       # ...and right
key('zoe', H0 + 1.25, x=230, dir=1, emo='sly', look=[1, 0], arms='sneak', act='tiptoe', lin=1)
key('zoe', H0 + 2.75, x=1300, dir=1, emo='sly', look=[1, 0], arms='sneak', act='tiptoe')
key('zoe', H0 + 2.8, x=1300, hide=True)
key('milo', H0 + 2.6, x=850, dir=-1, emo='sly', look=[1, 0], arms='sneak')     # looks the way she just went: nothing
key('milo', H0 + 3.0, x=850, dir=-1, emo='sly', look=[-1, 0], arms='sneak')
key('milo', H0 + 3.3, x=850, dir=-1, emo='sly', look=[-1, 0], arms='sneak', act='tiptoe', lin=1)
key('milo', H0 + 4.6, x=-200, dir=-1, emo='sly', look=[-1, 0], arms='sneak', act='tiptoe')
key('milo', H0 + 4.65, x=-200, hide=True)
HE = H0 + 4.7
sfx(doorL - .1, MY + 'door_creak.wav', -21, desc='Zoe\'s door creaks open')
sfx(doorR - .1, MY + 'door_creak.wav', -22, rate=1.06, desc='Milo\'s door creaks open')
sfx(H0 + 1.25, MY + 'tiptoe_wood.wav', -25, d=1.5, fo=.2, desc='Zoe tiptoes')
sfx(H0 + .6, MY + 'floor_creak.wav', -27, d=2.1, fi=.3, fo=.4, desc='floorboard creaks as she passes Milo\'s door')
sfx(H0 + 3.3, MY + 'tiptoe_wood.wav', -25, d=1.3, fo=.2, rate=1.1, desc='Milo tiptoes')

# ---- shot 3: the kitchen ----
t = HE; key('zoe', t, x=-140, dir=1, emo='sly', look=[.6, 0], arms='sneak', act='tiptoe')
key('milo', t, x=1230, dir=-1, emo='sly', look=[-.6, 0], arms='sneak', act='tiptoe')
arr = t + 2.8
key('zoe', arr, x=330, dir=1, emo='sly', look=[.8, .5], arms='sneak', act='tiptoe')
key('milo', arr, x=750, dir=-1, emo='sly', look=[-.8, .5], arms='sneak', act='tiptoe')
key('zoe', arr + .3, x=330, dir=1, emo='neutral', look=[1, 0], arms='sneak')            # they see each other
key('milo', arr + .3, x=750, dir=-1, emo='neutral', look=[-1, 0], arms='sneak')
sc = arr + .75
key('zoe', sc, x=330, dir=1, emo='shock', look=[1, 0], arms='up', jumpAt=sc)
key('milo', sc, x=750, dir=-1, emo='shock', look=[-1, 0], arms='up', jumpAt=sc)
e4 = say(4, say(3, sc, 'WHOA!') + .05, 'ZOE?!')
key('zoe', e4 + .1, x=330, dir=1, emo='angry', look=[1, 0], arms='point')
e6 = say(5, e4 + .3, 'What are YOU doing here?!', ('you',))
key('milo', e6 + .1, x=750, dir=-1, emo='sly', look=[.4, -.7], arms='down')
e7 = say(6, e6 + .35, '...Getting water.', ('water',))
for n, tt in enumerate(np.arange(e6 + .55, e7, .28)):   # shifty eyes while he lies
    key('milo', tt, x=750, dir=-1, emo='sly', look=[(-.75, .75)[n % 2], -.25], arms='down')
key('zoe', e7 + .3, x=330, dir=1, emo='deadpan', look=[1, 0], arms='down')
g0 = e7 + 1.1                                                       # both look at the box: empty
key('zoe', g0, x=330, dir=1, emo='shock', look=[.8, .7], arms='up')
key('milo', g0, x=750, dir=-1, emo='shock', look=[-.8, .7], arms='up')
ch = g0 + 1.7                                                       # chewing in the dark corner, eyes open
key('dana', 0, x=1010, y=1140, dir=-1, sit=1, emo='chew', look=[-1, 0], arms='hold', hide=True)
key('dana', ch, x=1010, y=1140, dir=-1, sit=1, emo='chew', look=[-1, 0], arms='hold')
key('zoe', ch + .5, x=330, dir=1, emo='scared', look=[1, 0], arms='down')
key('milo', ch + .9, x=750, dir=1, emo='scared', look=[1, 0], arms='down')
lo = ch + 2.0                                                       # light switch: Mom, chewing the last slice
key('zoe', lo, x=330, dir=1, emo='shock', look=[1, 0], arms='up')
key('milo', lo, x=750, dir=1, emo='shock', look=[1, 0], arms='up')
cu = lo + .5
key('dana', cu + .3, x=1010, y=1140, dir=-1, sit=1, emo='deadpan', look=[-1, 0], arms='hold')
e8 = say(7, cu + .55, '...Was that a RULE?', ('rule',))
key('dana', cu + .55 + (e8 - cu - .55) * .45, x=1010, y=1140, dir=-1, sit=1, emo='deadpan', look=[-1, -.2], arms='shrug')   # shrugs on "rule?"
key('dana', e8 + .1, x=1010, y=1140, dir=-1, sit=1, emo='chew', look=[-1, 0], arms='hold')
for k in A['dana']: k['crust'] = 1
END = e8 + 2.2
sfx(e8 + .25, os.path.join(HERE, 'music', 'day_theme.wav'), -25, layer='MUS', d=END - e8 - .25, fi=.8, fo=.6, desc='warm theme returns softly')
sfx(H0, os.path.join(HERE, 'music', 'sneak_theme.wav'), -22, layer='MUS', d=sc - H0 + .1, fi=.8, fo=.25)
sfx(t + .1, MY + 'tiptoe_wood.wav', -26, d=2.7, fo=.3, desc='both tiptoe in')
for tp in (sc, g0, lo): sfx(tp, MY + 'pop.wav', -21, desc='pop: "!"')
sfx(g0 + .45, SFX + 'meme_trombone.mp3', -17, desc='sad trombone: the box is empty')
for k in range(4): sfx(ch + k * .42, SFX + 'bread_break.mp3', -11, d=.35, fo=.08, desc='crunch in the dark')
sfx(lo - .21, MY + 'light_switch.wav', -14, desc='light switch')
for k in range(2): sfx(e8 + .2 + k * .45, SFX + 'bread_break.mp3', -11, d=.35, fo=.08, desc='one more bite')

shots = [dict(t0=0, t1=round(S1, 3), cam=[560, 1030, 1.0, 570, 1040, 1.06], clock=[6, 40], punch=[round(dt, 3)]),
         dict(t0=round(H0, 3), t1=round(HE, 3), set='hall', cam=[560, 1110, 1.12, 560, 1120, 1.17], night=1, card='3:00 AM', doorL=round(doorL, 3), doorR=round(doorR, 3)),
         dict(t0=round(HE, 3), t1=round(cu, 3), cam=[560, 1130, .92, 560, 1140, .97], night=1, lightOn=round(lo, 3), clock=[3, 0], punch=[round(sc, 3), round(g0, 3), round(lo, 3)]),
         dict(t0=round(cu, 3), t1=round(END, 3), cam=[860, 1010, 1.4], night=1, lightOn=0, clock=[3, 0], capY=1560)]
# ---- cold open: the ending's glowing eyes and crunching come first, so second one asks the question (and the end loops to it)
OPEN = 1.8
def mv(x): return round(x + OPEN, 3)
for l in lines: l['t0'], l['t1'] = mv(l['t0']), mv(l['t1'])
for c in caps: c['t0'], c['t1'] = mv(c['t0']), mv(c['t1']); c['ws'] = c['ws'] and [mv(w) for w in c['ws']]
for c in cues: c['t'] = mv(c['t'])
for a in A.values():
    for k in a:
        k['t'] = mv(k['t'])
        if 'jumpAt' in k: k['jumpAt'] = mv(k['jumpAt'])
for sh in shots:
    sh['t0'], sh['t1'] = mv(sh['t0']), mv(sh['t1']); sh['punch'] = [mv(x) for x in sh.get('punch', [])]
    for f in ('lightOn', 'doorL', 'doorR'):
        if sh.get(f): sh[f] = mv(sh[f])
shots.insert(0, dict(t0=0, t1=OPEN, cam=[1010, 880, 1.9], night=1, clock=[3, 0]))
A['dana'].insert(0, dict(t=0, x=1010, y=1140, dir=-1, sit=1, emo='chew', look=[0, 0], arms='hold', crust=1))   # eyes only, looking at us
caps.insert(0, dict(t0=.12, t1=OPEN, text='WHO ATE THE LAST SLICE?', hot=['last', 'slice'], ws=None))
for k in range(4): sfx(.2 + k * .4, SFX + 'bread_break.mp3', -13, d=.35, fo=.08, desc='cold open: crunch in the dark')
S1 += OPEN; END += OPEN
for a in A.values(): a.sort(key=lambda k: k['t'])
tl = dict(fps=FPS, dur=round(END, 3), shots=shots, lines=lines, captions=caps,
          actors={k: dict(keys=v, glow=1 if k == 'dana' else 0) for k, v in A.items()},
          props=dict(slice=[dict(t=0, state='full'), dict(t=round(S1, 3), state='empty')]))
json.dump(tl, open(os.path.join(HERE, 'timeline.json'), 'w'))
json.dump(dict(length=round(END + .3, 3), lufs=-14, cues=sorted(cues, key=lambda c: c['t'])), open(os.path.join(HERE, 'cues.json'), 'w'), indent=1)
assert all(l['t1'] <= END for l in lines) and END < 40
print(f'{END:.1f} s, {len(lines)} lines, {len(cues)} cues; shots at', [s['t0'] for s in shots])
