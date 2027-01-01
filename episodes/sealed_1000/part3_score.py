# The sound of part3_anime.py: every cue sits on the picture's own clock (o.st3, o.AT, o.WORD). Same tools, library and rooms as score.py.
from score import *
STREET = (.7, 2400, -17); ROOM = (.5, 3000, -16)
def mix(wav, o):
    n = round(o.LEN3 * R); bed, amb, m, v = (np.zeros((n, 2), np.float32) for _ in range(4)); st, AT = o.st3, o.AT; end = lambda k: st(k) + o.n3(k); X = np.arange(n) / R; rms = lambda x: x / (np.sqrt((x ** 2).mean()) + 1e-6) * .1
    def go(t, a, db, k=1., cut=None, out=.3, lp=None, p=0., room=STREET, peak=True, run=False):
        a = H_(a) if isinstance(a, str) else a; a = pitch(a, k) if k != 1 else a; a = a if run or not peak else snap(a); a = a[:S_(cut)] if cut else a; a = fade(a, .002, min(out, len(a) / R * .8)); a = side(low(a, lp) if lp else a, p); put(m, t, a, db, peak); i = int(np.abs(a).max(1).argmax()) / R if peak else 0; room and put(m, t - i, echo(a, *room), db, False)
    def tune(a, b, f, at, db, i=.01, q=.3, lp=None): x = load(f'{LIB}/music/{f}.mp3')[S_(at):S_(at + b - a)]; put(bed, a, fade(rms(low(x, lp) if lp else x), i, q), db, False)
    def air(bus, a, b, f, at, db, i=.3, q=.3, lp=None, k=1.):   # a place or a crowd, as long as it is needed
        x = load(f) if '/' in f else H_(f); x = pitch(x, k) if k != 1 else x; x = x[S_(at):]; x = np.tile(x, (1 + S_(b - a) // len(x), 1))[:S_(b - a)]; put(bus, a, fade(rms(low(x, lp) if lp else x), i, q), db, False)
    wind, birds, market, drone_ = (f'{LIB}/music/{f}.mp3' for f in ('amb_wind', 'amb_birds_after_rain', 'amb_market', 'threat_drone')); step = lambda t, db=-15, k=.9, p=0.: go(t, 'boot_step', db, k, p=p); cloth = lambda t, db=-18, k=.9, p=0.: go(t, 'leather_creak', db, k, cut=.4, p=p, room=None); star = load(P1 + 'glass_tinkle.mp3')
    def below(t, db, l=.3): go(t, 'impact_deep', db, .62, cut=l, out=l * .7, lp=700, room=PIT); go(t, 'rock_hit', db - 5, .55, cut=.35, lp=900, room=PIT)
    # ---- air: a thousand years without it, then a town that never stops talking
    air(amb, 0, st('coins') + .1, wind, 6, -23, 1.2); air(amb, .8, st('coins') + .1, birds, 3, -25, 1.5); air(amb, st('arrows') - .1, st('word'), market, 4, -20, .15); air(amb, st('word'), st('parade') + .1, market, 30, -29, .1, lp=900); air(amb, st('parade'), end('wave') + 1.9, market, 40, -22)
    # ---- the sky
    a = st('sky'); go(a + .5, 'rocks_grind', -21, 1.3, cut=.8, peak=False, p=-.2); [cloth(a + t, d, 1., -.1) for t, d in ((.3, -17), (.9, -15), (1.4, -17))]; step(a + 1.3, -13); step(a + 2.65, -16); tune(a + .6, end('arrows') - .12, 'live_ireland', 0., -5, 1.2, .1)   # one live orchestra from the first sky to the arrows
    # ---- the statue: their music, much too big. It runs through everything he is printed on
    a = st('city'); go(a + 1.5, 'fire_wind', -13, .8, cut=1.4, out=.5, run=True); go(a + 1.52, 'impact_deep', -8, .9, cut=1.2, out=.9); go(a + 3.55, 'sword_draw', -13, .9, cut=.9, lp=6000, p=.3)
    a = st('coins'); [go(a + .12 * i, 'coin_bag', -15 - 3 * (i % 3), 1.1 + .09 * (i % 5), cut=.35, p=-.5 + .25 * (i % 5), room=None) for i in range(17)]; go(a + .42, 'coin_bag', -8, .7, cut=.9, lp=6000, room=ROOM); go(a + .42, load('ring1'), -20, 1.3, cut=.8, lp=5000, room=ROOM); go(a + 1.45, star, -23, 1.2, cut=.5)
    a = st('soap'); w = low(load(f'{LIB}/sfx/sweep.wav'), 3500); [go(a + .12 + .34 * i, w, -15, 1.3 + .2 * (i % 2), cut=.3, out=.12, p=.2, room=ROOM) for i in range(5)]; dp = load(f'{HL}/02_the_operator/sfx/plop.mp3'); [go(a + 1.75 + t, dp, -13 - 2 * i, 1.6 + .25 * i, cut=.15, p=-.3 + .2 * i, room=ROOM) for i, t in enumerate((0, .13, .3, .42))]
    a = st('candles'); [go(a + .16 + .2 * i, 'fire_short', -19 + 1.2 * i, 1.7 - .08 * i, cut=.35, p=-.6 + .17 * i, room=ROOM) for i in range(8)]
    a = st('arrows'); hits = (.34, 1., 1.42); [(go(a + t, 'bow_shot', -9, 1.1, cut=.5, p=-.2), go(a + t, load('plank'), -9, 1.3, cut=.3, p=.4)) for t in hits]; go(a + .4, load(P1 + 'cloth.mp3'), -12, 1.2, cut=.3, p=-.2)
    # ---- the puppets
    a, b = st('puppets'), end('shout'); tune(a, b - .5, 'fair_theme', .06, -13, .01, .12); [go(a + t, load('wood2'), -9, 1.5 + .1 * i, cut=.2, p=-.2) for i, t in enumerate((.2, .45, .7, .95))]; go(a + 1.2, load('wood1'), -10, 1.1, cut=.4, p=-.1)
    air(m, a + .1, st('shout') + .1, 'kids_cheer', 8, -21, .2); air(m, st('shout') - .75, b, 'kids_cheer', 14, -15, .25, .35)
    # ---- the bun: all of it goes quiet round him
    a = st('bun'); go(a + 2.46, load(P1 + 'bread_break.mp3'), -9, 1.1, cut=.45, room=None); [go(a + t, load(P1 + 'bread_break.mp3'), -20, .8, cut=.2, lp=2200, room=None) for t in (3.4, 3.8, 4.2, 4.55)]; go(a + 2.92, load(P1 + 'bread_break.mp3'), -11, .95, cut=.4, room=None)
    a = st('ball'); go(a + .02, low(H_('rocks_grind'), 900), -25, 1.8, cut=1.9, peak=False, p=.3, room=None); [go(a + t, load(f'{LIB}/sfx/bounce.wav'), d, 1., cut=.3, p=p) for t, d, p in ((.35, -17, .4), (.7, -20, .3))]; go(a + 1.6, load(f'{LIB}/sfx/skid.wav'), -24, 1.1, cut=.35, p=.4); [step(a + t, -22, 1.5, .4) for t in (.9, 1.1, 1.3, 1.5)]; go(a + 3.0, 'dog_yawn', -15, .72, p=-.2)
    # ---- his name
    a = st('word'); tune(a, st('parade') - .02, 'live_brother', 0., -8, .1, .25); go(a + .15 + o.WORD[47] + 1.8, load(f'{LIB}/sfx/bounce.wav'), -26, 1., cut=.2, room=None)
    # ---- the real ones ride by, to the same tune. It dies with one hair
    a, pl = st('parade'), st('grey') + 1.95; tune(a, pl, 'royal_fanfare', .3, -5, .02, .04); air(m, a, st('grey') + .5, 'crowd_cheer', 1.5, -12, .2, .5); air(m, a, st('grey') + .5, 'kids_cheer', 6, -22, .2, .5)
    for i, (k, p, d) in enumerate(((1.0, -.3, -16), (.93, 0., -18), (1.07, .3, -19))): air(m, a + .1 * i, st('grey') + .3, 'hooves', .31 * i, d, .1, .3, k=k)
    air(m, st('grey') + .3, pl, 'crowd_cheer', 9, -20, .3, .1, lp=800); go(pl, load('wood3'), -20, 3., cut=.06, room=None); go(pl, star, -19, .9, cut=.7, room=PIT); air(bed, pl + .1, end('low'), drone_, 8, -13, .8, .1); air(m, pl + .4, end('low'), 'crowd_cheer', 4, -27, 1.4, .2, lp=600); air(m, st('low'), end('low'), 'hooves', 0, -27, .2, .2, lp=1500, k=.8)
    # ---- one step, one punch
    a, b = st('one'), st('knock'); air(bed, a, b + .22, drone_, 40, -6, .5, .03); air(m, a, b + .1, 'crowd_cheer', 12, -26, .1, .1, lp=500); x = low(H_('fire_wind'), 1500); x = np.tile(x, (4, 1))[:S_(b + .2 - a - 1.7)]; put(m, a + 1.7, fade(rms(x) * np.linspace(.05, 1.3, len(x))[:, None].astype(np.float32), .2, .03), -9, False); cloth(a + 1.8, -9, .7); cloth(a + 2.6, -8, .62)
    [below(b + t, d, l) for t, d, l in ((.22, -4, .3), (.46, -4, .3), (.72, 0, .9))]; [go(b + 2.2 + .07 * i, 'rock_hit', -24 - i % 3, 2.4 + .2 * (i % 3), cut=.12, p=-.3 + .15 * i, room=None) for i in range(5)]; air(m, b + 1.6, st('lid') + 2.4, 'crowd_cheer', 16, -23, .8, 1., lp=2500)
    # ---- what they are standing on
    a = st('lid'); tune(a - .4, o.LEN3, 'live_brother', 44., -9, .5, 1.2); air(bed, a + 1.2, o.LEN3, drone_, 55, -8, 1.8, 1.); [below(a + t, -5, .8) for t in np.arange(1.2, o.n3('lid'), 2.2)]
    # ---- voices; the music steps aside for them
    for t, i in o.SAY3: a = fade(load(f'{o.D_}/voice/{i:02d}.wav'), .005, .03); e = np.sqrt((a ** 2).mean(1)); a = a * float(np.clip(.13 / np.sqrt((e[e > .02] ** 2).mean()), .7, 1.8)); put(v, t, a, -3, False); o.LINE[i]['who'] != 'nar' and put(m, t, echo(a, *STREET), -9, False)
    c = pitch(load(f'{o.D_}/voice/45.wav'), 1); c = c * .13 / np.sqrt((c ** 2).mean()) * .8; [put(v, t + d, side(fade(pitch(c, k), .01, .05), p), db, False) for t, i in o.SAY3 if i == 45 for k, d, p, db in ((1.09, .05, -.5, -7), (.93, .02, .5, -7), (1.16, .09, .2, -10))]   # one child is not a crowd: the same shout, higher, lower and a little late
    g = 1 - .7 * np.interp(X, [st('city') + 1.36, st('city') + 1.42, st('city') + 1.5, st('city') + 1.6], [0, 1, 1, 0]); bed, m = louder((bed * g[:, None]).astype(np.float32), m, v); m = m + bed + amb; m -= .35 * low(m, 90); env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .74 * np.clip(env / .05, 0, 1)); f = np.interp(X, [o.LEN3 - .8, o.LEN3], [1, 0]); master((m * g[:, None].astype(np.float32) + v) * f[:, None].astype(np.float32), wav)
