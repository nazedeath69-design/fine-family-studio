# The sound of trailer_short.py, on the picture's clock. Same tools and library as score.py.
from score import *
def mix(wav, o):
    n = round(o.LEN * R); bed, m, v = (np.zeros((n, 2), np.float32) for _ in range(3)); at = o.at_; X = np.arange(n) / R; YARD = (.35, 5200, -20)
    def go(t, a, db, k=1., cut=None, out=.3, lp=None, p=0., room=None, peak=True, run=False):
        a = H_(a) if isinstance(a, str) else a; a = pitch(a, k) if k != 1 else a; a = a if run or not peak else snap(a); a = a[:S_(cut)] if cut else a; a = fade(a, .002, min(out, len(a) / R * .8)); a = side(low(a, lp) if lp else a, p); put(m, t, a, db, peak); i = int(np.abs(a).max(1).argmax()) / R if peak else 0; room and put(m, t - i, echo(a, *room), db, False)
    def tune(a, b, f, s, db, i=.01, q=.08, G=None):
        x = load(f'{LIB}/music/{f}.mp3')[S_(s):S_(s + b - a)]; x = fade(x / np.sqrt((x ** 2).mean()) * .1, i, q)
        if G: x = x * np.interp(a + np.arange(len(x)) / R, *zip(*G))[:, None].astype(np.float32)
        put(bed, a, x, db, False)
    slam, ring, crack = load('slam'), load('ring1'), load('crack'); door = load(P1 + 'door_slam.mp3'); gust = pitch(low(H_('fire_wind'), 700), .9); i_ = int(np.abs(gust).max(1).argmax())
    def suck(t, db, l=.8): go(t, gust[max(0, i_ - S_(l)):i_ + S_(.02)], db, out=.02, run=True)   # air drawn in, ends on t
    def hit(t, db): go(t, 'impact_deep', db, .85, cut=1.2, out=.9, room=PIT); go(t, slam, db - 5, .75, cut=.9, out=.6, room=PIT)
    # betrayed: one hit on the first picture, a drone, the lid shuts
    hit(0.02, -5); put(bed, .02, fade(H_('braam')[:S_(1.5)], .004, .9), -9, False); tune(0, at('kick0') + .02, 'threat_drone', 6., -1, .02, .05); a = at('closing'); go(a, 'rocks_grind', -13, .8, cut=1.6, out=.05, peak=False, room=PIT); hit(a + 1.68, -2); go(a + 1.68, door, -5, cut=1.1, room=PIT)
    a = at('m999'); L = at('lid') - a; [go(a + q, H_('chalk')[S_(.2 + .37 * (j % 9)):S_(.2 + .37 * (j % 9) + .16)], -15, 1. + .1 * (j % 3), peak=False, p=-.4 + .1 * (j % 8), out=.05) for j, q in enumerate(np.arange(.15, L - .05, .1))]
    a = at('lid'); go(a + .1, 'stone_door', -9, .8, cut=1.9, out=.2, peak=False, room=PIT)
    # the training and the fame: drums, a blow on every cut
    a, b = at('kick0'), at('sweep'); suck(a, -9); tune(a, b, 'fight_drums', .3947 * 17, 2, .005, .02); hit(a, -7); go(a + .33, 'swish2', -6, .7, run=True); a = at('duel')
    for j in range(2): t = a + .34 + .79 * j; go(t, f'swish{1 + j}', -8, .8, run=True, p=-.2); go(t, load('body1' if j else 'body2'), -4, .95, cut=.5)
    t = at('wrong') + max(.05, 4 * o.P2.BT - 1.1); go(t - .04, 'swish1', -6, .8, run=True); go(t, 'rock_hit', 0, .7, cut=1.2, out=.8, p=.3); hit(t, -3); go(t + .05, 'rocks_long', -11, .9, cut=1.2, out=.7, peak=False, p=.3)
    t = at('launch') + (1.09 - .55); suck(t, -10, .5); go(t, 'clash_a', -9, .8, cut=.9, lp=6000); hit(t, -3); go(t + .03, crack, -10, .8, cut=.6); go(t + .1, 'rocks_long', -13, .8, cut=1.2, out=.7, peak=False)
    # "I got a broom." No music at all: wind and straw
    a, b = at('sweep'), at('seal'); w = low(load(f'{LIB}/music/amb_wind.mp3'), 900); put(bed, a, fade(w[S_(4):S_(4 + b - a + .2)], .02, .2), -20, False); [go(a + .15 + .75 * j, load(f'{LIB}/sfx/sweep.wav'), -11, 1. + .06 * j, cut=.7, peak=False, room=YARD) for j in range(int((b - a) / .75))]
    # the seal burns, the broom is a sword, and the blow
    a, t = at('seal'), at('turn'); go(a + .2, 'fire_short', -9, 1.1, cut=.8, peak=False, room=YARD); suck(t + .25, -9); go(t + .45, 'sword_draw', -7, .9, cut=1.1, room=YARD); hit(t + .45, -7); go(t + .45, ring, -12, .9, cut=1., room=YARD)
    a, b, c = at('seal'), at('core'), at('knock'); tune(a, b - .10, 'fight_drums', .3947 * 25, 0, .02, .02, [(a, .35), (at('turn'), .7), (at('stance'), .9), (at('gaze'), .55), (at('drive'), 1.), (b, 1.)]); go(at('stance') + .1, 'boot_step', -6, .7); go(at('stance') + .12, 'impact_deep', -9, 1.1, cut=.6)
    t = at('drive'); go(t + .1, 'rock_hit', -5, .8, cut=.6); suck(b - .06, -5, .75); hit(b, 1); go(b, 'boom_trailer', -2, cut=1.8, out=1.2, room=PIT); go(b, crack, -7, .8, cut=.8); go(b + .06, 'rocks_long', -6, .85, cut=2., out=1.2, peak=False, room=YARD); put(bed, b, fade(H_('braam')[:S_(2.)], .004, 1.2), -5, False)
    # and he sweeps on
    put(bed, c, fade(w[S_(9):S_(9 + o.LEN - c)], .1, .1), -21, False); [go(c + (.1 + .8 * j) * o.KN / 2, load(f'{LIB}/sfx/sweep.wav'), -14, 1. + .05 * j, cut=.7, peak=False, room=YARD) for j in range(2)]; tune(c, o.LEN, 'threat_drone', 30., -5, .5, .05); suck(at('card'), -9); hit(at('card'), -5); go(at('card'), ring, -13, .8, cut=1.2, room=PIT)
    for t, i in o.SAY: put(v, t, fade(load(f'{o.D_}/voice/{i:02d}.wav'), .005, .03), -2 if i != 14 else 0, False)
    g = np.ones(n)
    for t in (at('closing') + 1.68, b, at('card')): g = np.minimum(g, 1 - .7 * np.interp(X, [t - .13, t - .07, t + .03, t + .3], [0, 1, 1, 0]))
    m = m + (bed * g[:, None]).astype(np.float32); m -= .35 * low(m, 90); env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .58 * np.clip(env / .06, 0, 1)); f = np.interp(X, [o.LEN - .06, o.LEN], [1, 0]); master((m * g[:, None].astype(np.float32) + v) * f[:, None].astype(np.float32), wav)
