# The sound of team.py: every cue sits on its own drawing (o.when(shot, fight time)). Same tools and library as score.py.
from score import *
import json
def best_start(f, a, b, L, hits):   # which part of the piece has its beats where our blows are
    import librosa; y = load(f'{LIB}/music/{f}.mp3').mean(1); h = 480; e = librosa.onset.onset_strength(y=y, sr=R, hop_length=h); e = e / e.max(); l = np.array([np.sqrt((y[i * h:(i + 100) * h] ** 2).mean()) for i in range(len(e))]); c = np.arange(a, min(b, len(y) / R - L - 1), .01)
    return float(max(c, key=lambda s: sum(k * e[max(0, int((s + t) * R / h) - 1):int((s + t) * R / h) + 3].max() for t, k in hits) * (.4 + l[int(s * R / h):int((s + L) * R / h)].mean() / l.max())))
def mix(wav, o):
    n = round(o.LEN * R); bed, m, v = (np.zeros((n, 2), np.float32) for _ in range(3)); w = o.when; at = o.at_
    def go(t, a, db, k=1., cut=None, out=.3, lp=None, p=0., room=PASS, peak=True, run=False):
        a = H_(a) if isinstance(a, str) else a; a = pitch(a, k) if k != 1 else a; a = a if run or not peak else snap(a); a = a[:S_(cut)] if cut else a; a = fade(a, .002, min(out, len(a) / R * .8)); a = side(low(a, lp) if lp else a, p); put(m, t, a, db, peak); i = int(np.abs(a).max(1).argmax()) / R if peak else 0; room and put(m, t - i, echo(a, *room), db, False)
    slam, boom, crack, tick = load('slam'), load('boom'), load('crack'), load('plank'); fw = pitch(low(H_('fire_wind'), 700), .9); i = int(np.abs(fw).max(1).argmax()); rush = lambda t, db, l=.4, p=0., k=1.: go(t - .02, fw[max(0, i - S_(l)):i + S_(.03)], db, k, out=.02, run=True, p=p, room=None)
    whip = lambda t, db=-9, k=.8, p=0.: go(t, f'swish{1 + int(t * 7) % 4}', db, k, run=True, p=p, room=None); step = lambda t, db=-15, k=.9, p=0.: go(t, 'boot_step', db, k, p=p, room=None); bow = lambda t, p=-.4, db=-8: (go(t - .22, 'leather_creak', db - 9, .8, cut=.2, p=p, room=None), go(t, 'bow_shot', db, cut=.4, lp=6000, p=p), whip(t + .04, db - 6, 1.4, p + .2))
    fire = lambda t, db=-7, p=.4: (go(t, 'fire_hit', db, 1.05, cut=1., out=.6, p=p), go(t, 'explosion', db - 5, 1.1, cut=.7, out=.4, p=p)); cast_ = lambda t, db=-11, p=-.4: go(t, 'fire_short', db, 1.15, cut=.5, p=p)
    def ground(t, db, k=1.): go(t, 'impact_deep', db, .9 * k, cut=1.2, out=.9); go(t, slam, db - 4, .75 * k, cut=.9, out=.6); go(t, 'wood_smash1', db - 2, .8 * k, cut=.9, out=.6); go(t + .05, 'rocks_long', db - 9, .9, cut=1.1, out=.7, peak=False); [go(t + q, 'rock_hit', db - 13 - 3 * j, 1.2 + .3 * j, cut=.4, p=.6 * (-1) ** j) for j, q in enumerate((.22, .37, .55))]
    def blow(t, db, k=1., p=.3): go(t, 'rock_hit', db, .75 * k, cut=1., out=.6, p=p); go(t, 'impact_deep', db - 2, k, cut=.9, out=.6); go(t, slam, db - 6, .85 * k, cut=.6, out=.4, p=p); go(t + .03, crack, db - 11, .9 * k, cut=.4, p=p)
    sword = lambda t, db=-14, k=.8: go(t, 'clash_a', db, k, cut=.8, lp=6000, p=.2)
    # who strikes when
    fist, stomp, stop, sun, swat, h1, h2, h3, h4, h5, h6, fall = (w(*q) for q in (('slam', .26), ('stomp', .33), ('stomp', .50), ('launch', 1.09), ('swat', .20), ('rush', .30), ('rush', .60), ('rush', .942), ('rush', 1.24), ('rush', 1.56), ('rush', 1.90), ('kneel', .35)))
    HITS = [(fist, 1.), (w('sweep', .42), .5), (stomp, .9), (w('volley', .72), .7), (sun, 1.), (swat, .9), (h1, .8), (h2, .6), (h3, .8), (h4, .7), (h5, .8), (h6, 1.), (fall, 1.)]
    s0 = best_start('fight_commodus', 30, 110, o.LEN, HITS); x = load(f'{LIB}/music/fight_commodus.mp3')[S_(s0):S_(s0 + o.LEN)]; put(bed, 0, fade(x / np.sqrt((x ** 2).mean()) * .1, .01, .5), 2, False); print('music from', round(s0, 2))
    # 1 the run: five pairs of boots, metal, the air
    for j, (p, db, k) in enumerate(((.3, -15, .8), (.1, -12, .72), (-.5, -16, .95), (-.2, -19, 1.), (-.6, -20, 1.1))): [step(q, db, k + .03 * (int(q * 9) % 2), p) for q in np.arange(.03 + .045 * j, at('slam'), .22)]
    [go(q, 'clash_b', -31, .6, cut=.2, lp=3000, room=None) for q in np.arange(.1, at('slam'), .22)]; rush(at('slam') + .05, -14, .9)
    # 2 the fist, and five ways out of its way
    go(at('slam'), 'rocks_grind', -10, .7, cut=.24, out=.05, peak=False, p=.4); rush(fist, -7, .3, .3); ground(fist, -1); [whip(fist + q, -12 - j, .7 + .12 * j, p) for j, (q, p) in enumerate(((.06, 0), (.12, -.4), (.18, .3), (.24, -.6), (.32, -.7)))]; [step(w('slam', q), db, .75 + .08 * j, p) for j, (q, db, p) in enumerate(((.62, -14, -.5), (.68, -10, -.2), (.72, -13, .3), (.74, -13, -.7), (.76, -15, -.8)))]; go(w('slam', .68), 'rocks_grind', -17, 1.6, cut=.3, peak=False, p=-.2)
    # 3 the arm comes round: under it, over it, behind it
    go(at('sweep'), 'rocks_grind', -9, .8, cut=.3, out=.1, peak=False, p=.4); a = w('sweep', .36); rush(a, -5, .5, .1, .8); whip(a, -5, .38); go(w('sweep', .20), 'rocks_grind', -13, 1.7, cut=.6, out=.3, peak=False, p=.1); whip(w('sweep', .34), -9, .6, .1); sword(w('sweep', .46), -22, 1.2); whip(w('sweep', .56), -10, .9, -.3); step(w('sweep', .66), -8, .7); go(w('sweep', .66), 'impact_deep', -13, 1.2, cut=.4)
    go(w('sweep', .20), 'fire_wind', -20, 1.2, cut=.9, out=.3, peak=False, p=-.5, room=None); bow(w('sweep', .86)); blow(w('sweep', .98), -11, 1.5, .5)
    # 4 the foot, one shield for two
    rush(stomp, -8, .25, .4, .8); ground(stomp, -2, .95); go(stop, 'wood_smash3', -5, .8, cut=.6); go(stop, 'clash_b', -11, .6, cut=.5, lp=4000); go(stop + .05, fw[max(0, i - S_(.1)):i + S_(.5)], -9, 1.2, run=True, out=.4, room=None); go(stop, 'rocks_grind', -10, 1.3, cut=.55, out=.25, peak=False); whip(w('stomp', .6), -11, .7, -.5); whip(w('stomp', .74), -12, .9, -.6); step(w('stomp', .92), -11, .85, -.2); bow(w('stomp', .985), -.5); blow(w('stomp', 1.11), -11, 1.5, .5)
    # 5 three arrows, three fires: he covers up
    go(at('volley'), 'rocks_grind', -11, 1.7, cut=.35, out=.15, peak=False, p=-.4)
    for q, t in ((.17, .37), (.31, .51), (.45, .65)): bow(w('volley', q), -.3, -7); blow(w('volley', t), -10, 1.4, .45)
    whip(w('volley', .30), -8, .55, -.3); [cast_(w('volley', q), -9 - j, -.2) for j, q in enumerate((.47, .54, .61))]; [fire(w('volley', q), db) for q, db in ((.72, -8), (.79, -7), (.86, -3))]; go(w('volley', .9), 'roar_deep', -9, .7, cut=.8, out=.4, lp=2200, p=.4, room=PIT)
    # 6 a step on the shield, and down with the sun
    [step(w('launch', q), -9, k) for q, k in ((.04, .72), (.14, .76), (.24, .74))]; go(w('launch', .43), 'wood_smash3', -8, .75, cut=.4); step(w('launch', .43), -6, .6); a = w('launch', .52); whip(a, -4, .42); go(a, 'impact_deep', -7, 1.2, cut=.6); rush(a + .1, -8, .3, 0, 1.2); go(w('launch', .74), 'sword_draw', -13, .8, cut=.7, lp=5500); rush(sun - .02, -5, .6, .1); whip(sun - .04, -3, .7)
    blow(sun, 1, .85, .1); sword(sun, -10, .7); go(sun, 'explosion', -4, .8, cut=1.2, out=.8); go(sun, 'boom_trailer', -4, cut=1.4, out=1.)
    # 7 the back of his hand, a friend's circle
    rush(swat, -6, .3, .3, .8); go(swat, 'wood_smash2', -2, .95, cut=.7, out=.4); go(swat, 'clash_b', -9, .55, cut=.6, lp=3500); go(swat, 'impact_deep', -3, 1.1, cut=.8); whip(swat + .08, -7, .5, -.2); c = w('swat', .56); go(c - .12, load('ring1'), -15, .6, cut=1., out=.6, p=-.5, room=HALL); go(c, 'fire_wind', -12, 1.4, cut=.5, out=.3, peak=False, p=-.5, room=None); go(c, 'impact_deep', -10, 1.4, cut=.5, p=-.5); step(w('swat', .92), -5, .65, -.2); go(w('swat', .92), 'clash_b', -16, .6, cut=.4, lp=3000, p=-.2); go(w('swat', .92), 'rocks_grind', -13, 1.4, cut=.35, out=.2, peak=False)
    cast_(w('swat', .86)); bow(w('swat', .985), -.5); fire(w('swat', 1.06), -9); blow(w('swat', 1.12), -13, 1.5, .5)
    # 8 all of them on one point
    r0 = at('rush'); [step(r0 + q, -9, .8) for q in (.03, .13, .22)]; whip(h1 - .05, -7, .6); go(h1, 'wood_smash3', -1, .7, cut=.6); blow(h1, -1, .95); whip(w('rush', .42), -10, .8, .1); bow(h2, .2, -4); blow(h2 + .03, -6, 1.35); whip(w('rush', .82), -5, .55); whip(h3 - .05, -4, .7); sword(h3, -9, .85); blow(h3, 0, .8)
    [cast_(w('rush', q), -8, -.3) for q in (1.12, 1.18, 1.24)]; [fire(w('rush', q), db) for q, db in ((1.22, -5), (1.28, -6), (1.34, -3))]; whip(w('rush', 1.36), -8, .75); whip(h5 - .04, -5, .9); go(h5, load('ring1'), -11, .7, cut=1.1, out=.7, room=HALL); blow(h5, -1, 1.05); go(h5 + .1, 'roar_deep', -10, .75, cut=.6, out=.3, lp=2200, p=.3, room=PIT)
    rush(h6 - .02, -3, .7); sword(h6, -8, .65); blow(h6, 3, .75, 0); go(h6, 'explosion', 0, .75, cut=1.5, out=1.); go(h6, 'boom_trailer', 0, .9, cut=1.6, out=1.1); go(h6, slam, -1, .7, cut=1., out=.7); go(h6 + .15, 'cave_in', -8, .9, cut=1.2, out=.6, peak=False, p=.3)
    # 9 he goes down on one hand; they land where they started; and his eyes come back
    [step(w('kneel', q), db, k, p) for q, db, k, p in ((.22, -11, .8, 0), (.26, -9, .65, -.2), (.24, -13, 1., -.6), (.30, -14, .95, -.4), (.34, -15, 1.1, -.7))]; ground(fall, 0, .85); go(fall + .5, 'rocks_long', -15, .8, cut=.9, out=.5, peak=False, p=.4); e = w('kneel', 1.36); go(e, 'fire_big', -9, .6, cut=.5, out=.4, p=.3); go(e, 'roar_deep', -4, .62, cut=.55, out=.2, lp=2400, p=.3, room=PIT)
    # under it: a click for small speakers, a low push, and a held breath before each blow
    x = np.arange(n) / R; j = int(np.abs(tick).max(1).argmax()); tick = fade(tick[j:j + S_(.05)], .0005, .04); tick /= np.abs(tick).max(); sub = fade(snap(low(boom, 110))[:S_(.5)], .001, .35); sub /= np.abs(sub).max(); g, hold = np.ones(n), np.ones(n)
    for t, k in HITS: put(m, t, tick, -13 + 4 * k); put(m, t + .012, sub, -22 + 11 * k); g = np.minimum(g, 1 - (.40 + .30 * k) * np.interp(x, [t - .10, t - .05, t + .03, t + .22], [0, 1, 1, 0])); hold = np.minimum(hold, 1 - .7 * np.interp(x, [t - .08, t - .055, t - .010, t - .005], [0, 1, 1, 0]))
    m = (m * hold[:, None]).astype(np.float32) + (bed * g[:, None]).astype(np.float32); m -= .35 * low(m, 90)
    from opening import VO
    for t, q in o.spoken(): put(v, t, fade(load(f'{VO}/{q:02d}.wav'), .005, .03), -2, False)
    env = np.convolve(np.abs(v).max(1)[::480], np.ones(24) / 24, 'same'); g = np.interp(np.arange(n), np.arange(len(env)) * 480, 1 - .5 * np.clip(env / .06, 0, 1)); master(m * g[:, None].astype(np.float32) + v, wav)
