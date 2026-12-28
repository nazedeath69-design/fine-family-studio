# The sound of opening.py. Every cue is placed from the picture's own clock (o.st, o.real), left/right where it happens, with the echo of the place it is in.
#   music: one piece per situation, never two at once, each starts on a cut and has its own big beat on the blow it belongs to
from scipy.signal import fftconvolve, butter, sosfilt
from mixdown import load, put, fade, low, snap, pitch, master, R, LIB, HL, np, functools
P1 = f'{LIB}/sfx/p1/'; S_ = lambda t: int(t * R); H_ = lambda n: load(f'{LIB}/sfx/hero/{n}.mp3')
@functools.lru_cache(4)
def space(secs, dull): r = np.random.default_rng(3); n = S_(secs); x = r.normal(0, 1, (n, 2)) * np.exp(-6.2 * np.arange(n) / n)[:, None]; x[:S_(.018)] = 0; x = low(x.astype(np.float32), dull); return x / np.sqrt((x ** 2).sum())
def echo(a, secs, dull, db): return np.stack([fftconvolve(a[:, c], space(secs, dull)[:, c]) for c in (0, 1)], 1).astype(np.float32) * 10 ** (db / 20)
HALL, PASS, PIT = (1.6, 2600, -9), (1.3, 1700, -14), (2.4, 1500, -7)   # the king's hall, the mountain pass, under the lid
def side(a, p): return a * np.array((np.sqrt(max(0, 1 - p)), np.sqrt(max(0, 1 + p))), np.float32)   # p -1 left .. 1 right
def mix(wav, o):
    n = round(o.LEN * R); bed, amb, m, v = (np.zeros((n, 2), np.float32) for _ in range(4)); st, TR, SG = o.st, o.TRUE, o.SONG; tr = lambda j, t: st(f't{j}') + o.real(TR[j], t); so = lambda j, t: st(f's{j}') + o.real(SG[j], t)
    def go(t, a, db, k=1., cut=None, out=.3, lp=None, p=0., room=PASS, peak=True, run=False):   # run: keep the recording's own run-up to its loudest point
        a = H_(a) if isinstance(a, str) else a; a = pitch(a, k) if k != 1 else a; a = a if run or not peak else snap(a); a = fade(a[:S_(cut)] if cut else a, .002, min(out, len(a[:S_(cut)] if cut else a) / R * .8)); a = side(low(a, lp) if lp else a, p); put(m, t, a, db, peak); i = int(np.abs(a).max(1).argmax()) / R if peak else 0; room and put(m, t - i, echo(a, *room), db, False)
    def tune(a, b, f, at, db, i=.01, q=.08, big=None):   # the piece's second `at` falls on time a; or its second `at` falls on `big`
        x = load(f'{LIB}/music/{f}.mp3'); s0 = at - ((big - a) if big else 0); x = x[S_(s0):S_(s0 + b - a)]; put(bed, a, fade(x / np.sqrt((x ** 2).mean()) * .1, i, q), db, False)
    shut, lift_, drop, rise, fist, cut_, foot, fire, loose, gl, eye, fall = st('closing') + 1.5, st('lid') + .72, st('lid') + 3.05, st('boss') + o.RISE, st('fist') + o.HIT, tr(1, 1.17), tr(2, 2.85), tr(2, 3.18), tr(3, 4.76), st('arrow') + o.GL, st('arrow') + o.END, tr(4, 6.05)
    born, slash = st('turn') + .80, st('slash') + .50
    # ---- music, one mood at a time
    dr = load(f'{LIB}/music/threat_drone.mp3'); put(bed, 0, fade(dr[S_(4):S_(4 + shut)], .05, .1), -9, False); put(bed, st('eyes'), fade(dr[S_(20):S_(20 + st('title') - st('eyes'))], 1.2, .3), -18, False)
    put(bed, st('title'), fade(H_('braam')[:S_(1.45)], .004, .6), -5, False)
    tune(st('travel'), st('boss') + .05, 'adventure_woodland', 48.08, 1.5, .01, .10); tune(st('boss') + .1, st('s0'), 'boss_descent', 15.70, 3, .35, .06, big=rise)
    tune(st('s0'), st('back'), 'heroic_arcana', 85.37, 3, .01, .02); x = load(f'{LIB}/music/heroic_arcana.mp3')[S_(91.5):S_(93.2)]; put(bed, st('back'), fade(pitch(x[::-1], 1.7)[:S_(.95)], .01, .2), -9, False)
    tune(st('t0'), fall - .16, 'fight_commodus', 36.78, 3, .02, .05, big=fist); tune(st('cheer') + .1, st('dead') + .02, 'heroic_arcana', 85.37 + 5.33, -7, .1, .03); put(bed, st('turns') + .3, fade(dr[S_(30):S_(31.2)], .5, .3), -14, False)
    nc = load(f'{LIB}/music/night_calm.mp3'); put(bed, st('sweep') + .05, fade(nc[S_(2):S_(3.7)], .25, .25), -13, False); put(bed, st('sweep') + 1.2, fade(dr[S_(12):S_(12 + st('turn') - st('sweep') - 1.2)], .6, .25), -10, False)
    tune(st('turn') + .1, slash - .16, 'sky_choir', 1.60, 2, .05, .08, big=born); x = load(f'{LIB}/music/war_braams.mp3')[S_(40.5):S_(42.6)]; put(bed, slash, fade(x, .004, 1.1), 0, False)   # the choir when the sword is born, one war horn on the cut, then only snow
    # ---- the air of each place
    wd = low(load(f'{LIB}/music/amb_wind.mp3'), 900); [put(amb, a, fade(wd[S_(3 + a % 7):S_(3 + a % 7 + b - a)], .06, .06), db, False) for a, b, db in ((st('travel'), st('boss'), -20), (st('boss'), st('s0'), -17), (st('t0'), st('t4'), -23), (st('t4'), st('sweep'), -17), (st('sweep'), o.LEN, -21))]; put(amb, st('eyes'), fade(low(wd, 260)[S_(1):S_(1 + lift_ - st('eyes'))], .4, .2), -20, False)
    # ---- where the music steps aside
    HITS = [(born, .8), (slash, 1.), (.13, .8), (shut, 1.), (drop, .8), (rise, .8), (so(0, 1.17), .7), (so(2, 3.18), .6), (so(4, 5.07), .5), (fist, 1.), (cut_, .9), (foot, .9), (fire, .7), (gl, .5), (eye, .7)]; x = np.arange(n) / R; g = np.ones(n)
    for t, k in HITS: g = np.minimum(g, 1 - (.45 + .35 * k) * np.interp(x, [t - .13, t - .07, t + .03, t + .26], [0, 1, 1, 0]))
    m += (bed * g[:, None]).astype(np.float32) + amb; tick = load('plank'); i = int(np.abs(tick).max(1).argmax()); tick = fade(tick[i:i + S_(.05)], .0005, .04); tick /= np.abs(tick).max(); sub = fade(snap(low(load('boom'), 110))[:S_(.5)], .001, .35); sub /= np.abs(sub).max(); stone, slam, boom, ring, crack = load(P1 + 'stone_crumble.mp3'), load('slam'), load('boom'), load('ring1'), load('crack')
    for t, k in HITS + [(fall, 1.)]: put(m, t, tick, -12 + 4 * k); put(m, t + .012, sub, -22 + 11 * k)
    # ---- the betrayal
    go(.13, ring, -9, cut=.9, room=HALL); go(.13, 'impact_deep', -9, cut=.8, room=HALL); go(.05, 'swish2', -15, .8, run=True, room=None); go(.2, low(load('deep'), 700), -15, cut=1.2, peak=False, room=None); go(.35, 'leather_creak', -20, .8, p=.3, room=HALL)
    go(st('closing') + .1, 'rocks_grind', -7, .8, cut=1.4, peak=False, room=HALL); go(st('closing') + .15, 'leather_creak', -19, .9, room=None); go(shut, load(P1 + 'door_slam.mp3'), -5, cut=1.1, room=PIT); go(shut, 'boom_trailer', -8, cut=1.1, out=.8, room=None)
    # ---- under the lid
    go(lift_, 'rocks_grind', -10, .62, cut=1.1, peak=False, room=PIT); go(lift_ + .2, load(f'{HL}/01_the_passenger/sfx/wind.mp3'), -13, cut=drop - lift_ - .2, out=.06, peak=False, room=None); [go(lift_ + .35 + .4 * i, 'rock_hit', -25 - i, 1.6 + .2 * i, cut=.2, p=-.5 + .2 * i, room=PIT) for i in range(4)]
    go(drop, load(P1 + 'door_slam.mp3'), -6, cut=1., room=PIT); go(drop + .08, stone, -15, cut=1.0, peak=False, room=PIT); go(st('lid') + 3.80, 'roar_deep', -13, .5, cut=.95, lp=420, p=.4, run=True, room=PIT)
    # ---- the road: five pairs of boots, each where it walks
    for i, (f, p, db) in enumerate(((0, .45, -19), (.37, .2, -22), (.61, 0, -25), (.22, -.25, -20), (.8, -.6, -16))):
        for h in range(1, 8): t = (h * .5 - f % .5) / 1.15; 0 <= t < 2.55 and go(st('travel') + t, 'boot_step', db, .86 + .05 * i + .05 * (h % 2), p=p, room=None)
    [go(st('travel') + t, 'clash_b', -36, .55, cut=.25, lp=3000, p=-.65, room=None) for t in (.32, 1.19, 2.06)]; [go(st('travel') + t, 'leather_creak', -26, 1.1, p=-.6, room=None) for t in (.7, 1.6)]
    # ---- the boss
    b = st('boss'); go(b, 'boom_trailer', -7, .8, cut=1.4, out=.8, room=None); go(b + .05, 'cave_in', -9, .75, cut=2.2, out=.9, peak=False); go(b + .45, 'rocks_long', -8, .8, cut=1.2, out=.4, peak=False, p=-.2); [go(b + t, 'rock_hit', db, k, cut=.6, p=p) for t, db, k, p in ((.4, -14, .9, -.5), (.72, -13, .7, .45), (1.02, -15, 1.1, -.2), (1.25, -14, .8, .6))]
    go(rise, 'impact_deep', -2, .85, cut=1.2, out=.9); go(rise, slam, -8, .7, cut=.9, out=.6); go(rise + .34, 'roar_deep', -5, .72, cut=1.5, out=.7, lp=2600, room=PIT); go(rise + .42, 'wood_smash1', -14, .6, cut=.4)
    # ---- the song (bigger room: this is how it is told)
    go(so(0, .72), 'swish4', -9, .45, run=True, p=.4, room=HALL); go(so(0, 1.12), 'swish1', -9, .7, run=True, room=HALL); go(so(0, 1.17), 'clash_a', -13, .8, cut=.8, lp=6000, room=HALL); go(so(0, 1.17), 'rock_hit', -5, .8, cut=1.3, out=.7, p=.2, room=HALL)
    go(so(1, 2.80), 'fire_short', -8, cut=.6, room=HALL); go(so(2, 3.18), 'fire_hit', -5, cut=1.4, out=.8, p=.3, room=HALL); go(so(3, 4.45), 'leather_creak', -14, .8, p=-.1, room=None); go(so(3, 4.76), 'bow_shot', -9, cut=.5, lp=5000, room=HALL); go(so(4, 5.07), 'explosion', -9, 1.2, cut=.8, out=.5, p=.4, room=HALL); go(so(4, 5.07), crack, -11, cut=.4, p=.4, room=HALL)
    # ---- the truth
    a = st('t0'); go(a + .05, 'rocks_grind', -10, .7, cut=.95, peak=False, p=.5); [go(a + t, 'boot_step', -13, 1.05, p=-.15, room=None) for t in (.16, .36, .55, .74, .9)]; go(a + .3, 'sword_draw', -22, .8, cut=.6, lp=5000, p=-.3)
    w = pitch(low(H_('fire_wind'), 700), .9); i = int(np.abs(w).max(1).argmax()); go(fist - .03, w[max(0, i - S_(.75)):i + S_(.03)], -7, out=.02, run=True, p=.35, room=None); go(fist - .06, 'swish3', -8, .38, run=True, p=.2, room=None); go(st('fist') + .43, 'leather_creak', -15, 1.2, cut=.2, room=None)
    go(fist, 'wood_smash1', 1, .92, cut=1.1, out=.7); go(fist, 'impact_deep', -1, cut=1.4, out=1.); go(fist, slam, -7, .8, cut=.8, out=.5); [go(fist + t, 'rock_hit', -19, k, cut=.3, p=p) for t, k, p in ((.12, 1.7, -.6), (.2, 1.4, .6), (.27, 2., -.2))]
    go(st('t1') + .03, 'rocks_grind', -7, 1.25, cut=.62, out=.25, peak=False, p=-.1); go(st('t1') + .1, 'leather_creak', -14, .7, cut=.6, out=.2, room=None); go(tr(1, 1.0), crack, -11, .8, cut=.5, p=.1)                # he gives ground; the stone cracks first
    go(cut_ - .05, 'swish1', -7, .75, run=True, p=-.1, room=None); go(cut_, 'clash_a', -12, .8, cut=.9, lp=6000); go(cut_, 'rock_hit', -2, .7, cut=1.4, out=.8, p=.15); go(cut_ + .05, 'rocks_long', -10, .9, cut=1.1, out=.7, peak=False, p=.1); go(cut_, 'explosion', -11, .8, cut=.6, out=.4)
    go(foot - .05, 'swish2', -7, .36, run=True, p=.4, room=None); go(foot, 'wood_smash2', -1, .95, cut=.9, out=.6, p=.1); go(foot, 'impact_deep', -5, .9, cut=1.); go(foot + .02, 'rock_hit', -11, .8, cut=.6, p=.3)
    go(tr(2, 2.80), 'fire_short', -10, 1.1, cut=.7, p=-.6); go(tr(2, 3.10), 'leather_creak', -15, .9, room=None); go(fire, 'fire_hit', -3, .95, cut=1.5, out=1., p=.35); go(fire, 'explosion', -7, .85, cut=1., out=.7, p=.35); go(fire + .1, 'rocks_long', -15, 1., cut=.7, peak=False, p=.4)
    go(tr(3, 4.46), 'leather_creak', -9, .75, p=-.1, room=None); go(loose, 'bow_shot', -5, .95, cut=.5, lp=6000, p=.1); go(loose, 'swish3', -11, 1.3, run=True, p=.2, room=None)
    a = st('arrow'); gu = load('gust'); go(a, gu, -13, 1.5, cut=.36, out=.05, peak=False, room=None); go(gl, 'clash_b', -9, .85, cut=.7, lp=6500, p=-.35); go(gl, 'wood_smash3', -9, 1.3, cut=.4, p=-.4); go(eye - .02, w[max(0, i - S_(.36)):i + S_(.02)], -8, 1.2, out=.02, run=True, room=None)
    go(eye, crack, -6, cut=.5); go(eye, 'explosion', -5, 1.15, cut=1., out=.7); go(eye, 'impact_deep', -7, 1.1, cut=.8); go(eye + .32, 'roar_deep', -7, .6, cut=1.0, out=.5, lp=1800, p=.35, room=PIT); go(fall - .30, 'rocks_grind', -10, .6, cut=.28, out=.05, p=.4, peak=False, room=None)
    go(fall, 'boom_trailer', 2, .95, cut=2.4, out=1.6); go(fall, slam, -3, .75, cut=1.2, out=.8, p=.2); go(fall, 'wood_smash2', -7, .55, cut=1., p=.2); go(fall + .06, 'rocks_long', -6, .85, cut=2.2, out=1.4, peak=False, p=.15); go(tr(4, 6.27), 'impact_deep', -9, .8, cut=.7, p=.35); [go(fall + t, 'rock_hit', db, k, cut=.5, p=p) for t, db, k, p in ((.35, -13, 1.2, .5), (.62, -16, 1.6, -.3), (.95, -19, 1.9, .2))]
    # ---- after
    [go(st('cheer') + t, 'boot_step', -20, .95, p=p, room=None) for t, p in ((.12, -.3), (.5, .2))]; go(st('cheer') + .3, 'sword_draw', -24, .8, cut=.5, lp=5000, p=-.2); go(st('turns') + .72, 'boom_trailer', -10, .75, cut=.78, out=.4, lp=260, room=None)
    # ---- a thousand years later: a broom in the snow
    a = st('sweep'); br = load(f'{LIB}/sfx/sweep.wav'); [go(a + t, br, db, k, cut=.5, p=-.25, peak=False, room=HALL) for t, db, k in ((.02, -13, 1.), (.55, -15, .92), (1.10, -14, 1.05))]; go(a + .75, 'rocks_grind', -12, .6, cut=1.0, out=.4, peak=False, p=.45); go(a + 1.0, 'roar_deep', -11, .6, cut=1.2, out=.5, lp=900, p=.5, room=PIT); go(a + 1.6, 'rocks_long', -14, .8, cut=.8, out=.4, peak=False, p=.5); go(a + 1.75, 'leather_creak', -19, 1., p=-.2, room=None)
    a = st('seal'); go(a + .28, 'fire_short', -9, 1.15, cut=.7, out=.3, peak=False, room=HALL); go(a + .8, 'fire_wind', -14, 1.2, cut=.45, out=.2, peak=False, room=None)
    go(st('turn') + .2, 'rocks_grind', -26, 2.2, cut=.5, peak=False, room=None); go(born, 'sword_draw', -5, .72, cut=1.2, out=.6, lp=6500, room=HALL); go(born, ring, -13, .8, cut=1.2, out=.8, room=HALL); go(born, 'impact_deep', -5, 1., cut=1.2, out=.8); go(born - .02, 'fire_big', -11, 1.1, cut=.8, out=.5)
    a = st('slash'); go(a + .05, 'leather_creak', -15, .85, cut=.3, room=None); go(slash - .16, w[max(0, i - S_(.3)):i + S_(.02)], -10, .95, out=.02, run=True, p=.3, room=None); go(slash - .05, 'swish1', -5, .8, run=True, room=None)
    go(slash, 'clash_a', -9, .62, cut=1.4, out=.9, lp=6500, room=HALL); go(slash, 'rock_hit', 1, .7, cut=1.2, out=.7, p=.2); go(slash, slam, -1, .8, cut=1., out=.6); go(slash, 'explosion', -4, .85, cut=1.3, out=.9, p=.35); go(slash + .25, 'roar_deep', -10, .5, cut=.9, out=.5, lp=1500, p=.4, room=PIT); go(slash + .42, 'cave_in', -7, .9, cut=1.4, out=.7, peak=False, p=.35)
    a = st('knock'); go(a + .12, 'fire_short', -20, 1.4, cut=.35, peak=False, room=None); [go(a + t, br, db, k, cut=.5, p=.1, peak=False, room=HALL) for t, db, k in ((.55, -13, 1.02), (1.05, -14, .95))]
    from reveal import KN; [go(a + t, 'impact_deep', db, .62, cut=c, out=c * .7, lp=700, room=PIT) or go(a + t, 'rock_hit', db - 5, .55, cut=.35, lp=900, room=PIT) for t, db, c in zip(KN, (-5, -5, -1), (.22, .22, .64))]   # short, short, long
    hold = np.ones(n)   # a held breath of near silence, 80 ms, right before every blow: that is what makes it hit
    for t, k in HITS + [(fall, 1.)]: hold = np.minimum(hold, 1 - .78 * np.interp(x, [t - .115, t - .08, t - .012, t - .006], [0, 1, 1, 0]))
    m = (m * hold[:, None]).astype(np.float32); m -= .35 * low(m, 90)   # a little less rumble: phones cannot play it, it only eats the loudness
    for t, i in o.SAY: put(v, t, fade(load(f'{o.SW}/voice3/{i:02d}.wav'), .005, .03), -6 if i == 8 else -3, False)
    env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .55 * np.clip(env / .06, 0, 1)); master(m * g[:, None].astype(np.float32) + v, wav)
