# It's Eating My Shadow: the whole soundtrack. Real recordings (sfx/CREDITS.md and the folders of the earlier films), the whistle (tune/), the film's own voices. Times come from film.py, noises from the HITS of the picture modules.
#   python3 film.py mix            -> TMP/mix.wav       python3 sound.py TMP stems -> also bed / fx / mu / vo .f32
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')   # many threads on small jobs only get in each other's way
import sys, os, importlib.util, functools
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); L_ = os.path.dirname(D)
_p = sys.path[:]; _s = importlib.util.spec_from_file_location('op_sound', f'{L_}/02_the_operator/sound.py'); O = importlib.util.module_from_spec(_s); _s.loader.exec_module(O); sys.path[:] = [D, L_] + [p for p in _p if p not in (D, L_)]   # its mixing desk: load, rms, put, loop, mix
SR, put, loop, rms = O.SR, O.put, O.loop, O.rms; HS = f'{L_}/../horror_shorts/'; P1 = f'{L_}/../../skills/fine-family-studio/assets/sfx/p1/'
DIRS = [f'{D}/sfx/', f'{L_}/02_the_operator/sfx/', f'{L_}/01_the_passenger/sfx/', *(f'{HS}{q}/sfx/' for q in ('01_never_wait_alone', '02_now_there_are_two', '03_stay', '07_quiet')), P1, O.MU]
@functools.lru_cache(None)
def X(n, ss=0, d=None, af='anull'): f = next((q + n + '.mp3' for q in DIRS if os.path.exists(q + n + '.mp3')), None); assert f, n; return O.load(f, ss, d, af)
@functools.lru_cache(None)
def hit(f, ss, d, af, fi):   # a blow starts exactly on its loudest edge: many recordings have a little silence first
    if fi > .02: return X(f, ss, d, af)
    x = X(f, ss, d + 1., af); a = np.abs(x).max(1); m = a[:int(.9 * SR)].max(); o = max(0, int(np.argmax(a > .25 * m)) - int(.012 * SR)); return x[o:o + int(d * 1.25 * SR)]
lp = lambda f: f'lowpass=f={f}'; slow = lambda k, f=20000: f'aresample=48000,asetrate=48000*{k},aresample=48000,{lp(f)}'; hp = lambda f: f'highpass=f={f}'
sys.path.insert(0, L_); import engine; engine.__path__.append(HS + 'engine'); import engine.beat as BT; DIRECTOR = os.path.exists(BT.MUSIC) and os.path.exists(BT.SFX)   # his files are not in this public repo
ROOM = 'aecho=0.85:0.6:37|61|97:0.22|0.15|0.10'; HALL = 'apad=pad_dur=1.6,aecho=0.85:0.7:83|149|251|397:0.34|0.26|0.18|0.11'; NEXT = 'lowpass=f=700,aecho=0.8:0.4:43:0.15'
V = O.VOICE; CH = {**O.CH, 'old': (-17.5, V + 'equalizer=f=240:t=q:w=1:g=1.5,' + ROOM, .08), 'wom': (-19, V + 'highpass=f=130,equalizer=f=3000:t=q:w=1.2:g=2', .55), 'gir': (-17.5, V + 'highpass=f=110,equalizer=f=3200:t=q:w=1.2:g=1.5', .1),
      'sack': (-18.5, V + 'highpass=f=160,lowpass=f=2600,lowpass=f=2600,equalizer=f=1200:t=q:w=1:g=3', .05), 'far': (-20, V + 'highpass=f=200,lowpass=f=3600,' + HALL, .1), 'piece': (-18.5, V + 'highpass=f=150,aecho=0.9:0.6:29|53|89:0.24|0.17|0.10', .12)}
def voices(film, N):
    vo = np.zeros((N, 2), np.float32)
    for i, (l, v, t) in enumerate(zip(film.LINES, film.VO, film.T0)):
        if not v['file']: continue
        db, af, pan = CH[l.get('fx') or l['who']]; put(vo, rms(O.load(f"{D}/voice/{v['file']}", af=f"aresample=48000,{af},apad=pad_dur=0.25"), db + dict(quiet=-1.5, tender=-1.5, scared=1).get(l.get('emo'), 0)), t, None, .004, .02, pan)
    return vo
# ---- the whistle. Loud = far away, quiet = near
@functools.lru_cache(None)
def whistle(keep=(0, 1, 2, 3, 4, 5, 6), zone='far', stretch=1.55, back=False):   # keep = the notes that are left; far = wide and echoing, mid = half of it, near = dry, one side, no air round it
    sys.path.insert(0, f'{D}/tune'); cwd = os.getcwd(); import tune as T; os.chdir(cwd); sys.path.remove(f'{D}/tune'); y = T.tune('4_lullaby_heavy', tuple(sorted({*range(7)} - {*keep})), stretch)
    k = np.flatnonzero(np.abs(y) > .02 * np.abs(y).max()); y = y[k[0]:k[-1] + 1]
    if zone == 'far': y = T.air(T.filt(y, 90, 2600), .5, 5., 1)
    elif zone == 'wall': y = T.air(T.filt(y, 90, 900), .35, 2.4, 3)   # outside, through boards
    elif zone == 'mid': y = T.air(T.filt(y, 90, 4500), .25, 1.6, 2)
    else: y = T.filt(y, 90, 6000); y = np.stack([y * .4, y])
    n = int(y.shape[1] * SR / T.SR); q = np.linspace(0, y.shape[1] - 1, n); y = np.stack([np.interp(q, np.arange(y.shape[1]), c) for c in y], 1).astype(np.float32); return y[::-1].copy() if back else y
LEVEL = dict(far=-21, wall=-27, mid=-29, near=-33)
# ---- noises: name in HITS -> (file, start, length, filter, dB, fade in, fade out)
N_ = lambda *n: [(f'{f}', 0, .5, 'anull', -30, .003, .15) for f in n]
SND = {
 'claw': ('cloth', .3, .7, lp(2600), -36, .05, .3), 'close': ('cloth', .2, 1.0, slow(.7, 1800), -31, .08, .5), 'rewind': ('swirl', 0, 1.5, slow(1.6), -33, .1, .1), 'bite': ('rip', 1.0, .55, slow(.62, 3400), -24, .004, .25), 'drop': ('cloth', .5, .5, lp(1500), -30, .01, .3),
 'doorbang': ('irondoor', 0, 2.2, lp(4000), -21, .003, .9), 'fall': ('thud', 0, .7, lp(1500), -24, .003, .4), 'switch': ('toggle', 0, .5, 'anull', -21, .003, .2), 'wipe': ('squeak', 0, 1.0, slow(.8, 3000), -33, .08, .3), 'lampset': ('hook', 0, .5, lp(3500), -26, .003, .3),
 'fuse': ('lever', 0, .75, slow(.6, 3500), -18, .003, .4), 'lastlamp': ('click', 0, .4, 'anull', -26, .003, .2), 'chain': ('chain', 0, .75, slow(.8, 5000), -36, .02, .4), 'peel': ('rip', 1.6, .9, slow(.45, 2200), -27, .05, .4), 'grow': ('bark', .2, 1.2, slow(.7, 3000), -30, .08, .5),
 'cloth': ('cloth', .2, .6, lp(4200), -33, .04, .3), 'grip': ('cloth', .8, .5, lp(3000), -29, .02, .25), 'chime': ('glass', 0, 1.6, slow(.8, 4500), -30, .03, 1.0), 'drag': ('drag', 3.2, 1.0, lp(1800), -26, .06, .4), 'boot': ('shoe_wood', 0, .4, lp(1500), -27, .003, .2), 'lever': ('lever', 0, .75, slow(.6, 3500), -18, .003, .4), 'dark': ('click', 0, .4, 'anull', -26, .003, .2),
 'pull': ('rope', 0, .6, lp(3000), -30, .03, .3) if False else ('cloth', .6, .5, slow(.8, 2600), -28, .03, .3), 'creak': ('creak', 0, 1.2, lp(3000), -31, .05, .5), 'sack': ('cloth', .1, 1.2, slow(.5, 1100), -28, .1, .5), 'thud': ('thud', 0, 1.0, slow(.6, 900), -18, .003, .6),
}
ALIAS, SKIP = {}, set()
try: from hits import SND as _more, ALIAS as _al; SND.update(_more); ALIAS.update(_al)   # the names the other picture modules use
except ImportError: pass
def hits(film):   # every noise the pictures ask for: (second, name, shot)
    o = []
    for n, m, *_ in film.CUT:
        if m == 'film' or not os.path.exists(f'{D}/{m}.py'): continue
        T = film.LEN[n]; c = film.Ctx(film.S[n]) if hasattr(film, 'Ctx') else None
        for what, at in getattr(film.module(m), 'HITS', {}).get(n, []): o.append((film.S[n] + (at(T, c) if callable(at) else at * T), what, n))
    return o
def cues(film, bed, fx, mu):
    S, LEN = film.S, film.LEN; E = lambda n: S[n] + LEN[n]; at = lambda n, k: S[n] + k * LEN[n]; s, e, w = film.s, film.e, film.w; r = np.random.default_rng(41); F = lambda *a, **k: put(fx, *a, **k)
    B = lambda x, a, b, db, *q: loop(bed, x, a, b, db, *q)
    for t, what, n in hits(film):   # never twice exactly the same
        f, ss, d, af, db, fi, fo = SND[ALIAS.get(what, what)]; x = hit(f, ss, d, af, fi); j = r.uniform(-.05, .05); q = np.arange(int(len(x) / (1 + j)) - 1) * (1 + j); i = q.astype(int); g = (q - i)[:, None].astype(np.float32); hall = n.startswith(('c9_', 'c4_')) and what not in ('hum',); y = x[i] * (1 - g) + x[i + 1] * g; F(y, t, db + r.uniform(-1.2, 1.2), fi, fo, r.uniform(-.15, .15))
        if n.startswith('c9_'): [F(y, t + dl, db - lv, fi, fo, pn) for dl, lv, pn in ((.13, 13, -.5), (.27, 17, .5), (.45, 22, -.2))]   # the empty gym answers
    tg = X('toggle', 0, .5); cl = X('click', 0, .4, slow(.8))
    for i in range(46): z = 4 + 90 * r.random(); u = .62 * (max(0, z - 9 + 4) / 95) ** (1 / 1.6); F(tg if i % 3 else cl, at('c10_town', u), -24 - .22 * z + r.uniform(-2, 2), .002, .2, r.uniform(-.7, .7))   # the whole street, switch by switch, away from us
    for i in range(40): z = 96 * r.random(); u = .80 * (1 - (z / 100) ** (1 / 1.5)); F(cl, at('c12_out', u), -20 - .16 * z + r.uniform(-2, 2), .002, .2, r.uniform(-.7, .7))    # and out again, towards us
    F(X('gymhum', .2, 3, lp(900)), S['c10_town'] + .2, -40, 1, 1.5); F(X('cloth', .1, 1.2, slow(.45, 900)), at('c11_brim', .18), -33, .3, .6); F(X('cloth', .1, 1.2, slow(.6, 1400)), at('c5_shades', .3), -36, .2, .5); F(X('cloth', .1, 1.2, slow(.6, 1400)), at('c5_shades', .68), -36, .2, .5)
    W_ = lambda t, keep=tuple(range(7)), zone='far', db=0, stretch=1.55, end=None, fi=.05, back=False: (lambda y: put(mu, y[:None if end is None else max(1, int((end - t) * SR))], t, LEVEL[zone] + db, fi, .25 if end else .1))(whistle(tuple(keep), zone, stretch, back))
    b = S['black']   # the end is only heard: one pair of boots, something heavy dragged after it, further and further off; then nothing; then one note, close
    for i in range(6): F(X('shoe', 0, .35, slow(.85, 1600)), b + .35 + i * .72, -27 - 1.8 * i, .004, .2, .1 * i); F(X('drag', 3.2, .9, slow(.7, 1300)), b + .60 + i * .72, -29 - 1.8 * i, .12, .4, .1 * i)
    # ---- beds: open night, rooms, and the holes of real silence
    night = X('wind_trees', 5, 24, hp(110) + ',' + lp(1500)); low = X('wind', 0, 12, hp(90) + ',' + lp(520)); room = X('wind', 2, 10, hp(90) + ',' + lp(260)); hum = X('hum', 1, 13, hp(110) + ',' + lp(1600)); buzz = O.load(f'{P1}../pw_hum.wav', 0, None, hp(200) + ',' + lp(1800))
    def out(a, b, db=-41, fi=1.5, fo=.8): B(night, a, b, db, fi, fo); B(low, a, b, db - 1, fi, fo)
    out(at('c2_town', 0), S['c2_bite'], -38, 1.2, .05); out(S['c2_hand'] + 1.2, S['c3_bulb'], -42); B(buzz, at('c3_bulb', .27), at('c3_unscrew', .64), -45, .02, .02); out(at('c3_unscrew', .66), at('c4_dark', .1), -42, .8, .05); out(at('c4_plug', .9), at('c4_past', .45), -47, 1, .3); out(at('c4_past', .75), E('c4_door'), -48)
    B(room, S['c5_room'], S['c5_hush'], -44, .3, 1.5); B(room, at('c5_hush', .7), S['c5_left'], -50, 1, .3); B(room, S['c6_back'], at('c6_hammer', .7), -47, 1, .05); B(buzz, at('c6_light', .2), at('c6_hammer', .62), -46, .02, .01); out(at('c6_out', .3), S['c7_sack'], -41, .3, 1); out(S['c7_nobody'], S['c8_store'], -42); B(hum, at('c8_store', .7), S['c9_hall'], -38, .1, .6)
    B(room, S['c9_hall'], at('c9_wait', .30), -45, .6, 2.5); B(room, at('c9_drop', .55), S['c10_out'], -46, .4, .1); out(at('c10_out', .05), S['c10_pick'], -41, .1, 1.5); B(buzz, at('c10_first', .1), E('c10_town'), -50, .02, 1); out(S['c12_feel'], S['c12_scrap'], -46, 2, .1); out(S['c12_end'] - .5, film.END, -40, 3, 2.5)
    B(X('snow_night', 0, 20, lp(2500)), S['c7_elsie'], E('c7_elsie'), -40, .2, .2); B(X('snow_night', 0, 20, lp(2500)), S['c11_bench'], E('c11_bench'), -40, .3, .3)
    # ---- the whistle
    W_(.25, (0,), 'near', 1); W_(S['c1_rewind'], range(7), 'far', 3, .22, E('c1_rewind'), .5, True)
    W_(S['c2_town'] + .3, range(7), 'far', 2); W_(at('c2_along', .34), (0, 2, 3, 5), 'mid', 0, 1.1, at('c2_along', .97)); W_(at('c2_bite', .05), (0,), 'near', 1)
    W_(S['c2_run'] + .4, range(7), 'far', 1, 1.55, at('c3_bulb', .1)); W_(at('c3_prints', .2), (0, 1, 3, 4, 6), 'mid', 1); W_(S['c4_keep'] + .4, (0, 1, 3, 5, 6), 'mid', 2, 1.4, S['c4_lamps'] + .2); W_(S['c4_lamps'] + .8, (0, 2), 'mid', -1, 1.4); W_(at('c4_wall', .3), (3,), 'near', 1); W_(at('c4_past', .45), (0,), 'near', 2)
    W_(at('c5_room', .3), range(7), 'wall', 0, 1.55, S['c5_wax']); W_(S['c5_hush'] + .3, (0, 1, 2), 'wall', 0, 1.2); W_(at('c5_hush', .56), (0, 1), 'mid', -3, 1.0); W_(at('c5_crack', .1), (0,), 'near', 0); W_(at('c7_ditch', .30), (0, 1, 3), 'mid', -2, 1.3); W_(at('c7_brim', .55), (3,), 'near', 1)
    W_(at('c8_shelf', .80), range(7), 'wall', 3, 1.4, at('c9_hall', .75)); W_(at('c9_net', .4), range(7), 'far', -2, 1.2); W_(at('c9_lamp', .35), (0, 1, 2, 4, 5), 'mid', 1, 1.0); W_(at('c9_wait', .06), (0, 1, 3), 'mid', -1, .9); W_(at('c9_wait', .74), (0,), 'near', 1); W_(at('c11_last', .05), (3,), 'near', 0); W_(at('black', .72), (0,), 'near', 1)
    if not DIRECTOR: return strings(film, mu)
    # ---- music: the same music box and six effects as the three Whistler Shorts (the director's, horror_shorts/music/CREDITS.md). Never over his whistle, never where the story goes silent
    def tune(a, b, *sect): m = np.zeros((round((b - a + 1) * SR), 2), np.float32); put(mu, BT.music(len(m), [(x[0] - a, *x[1:]) for x in sect], b - a), a, None, .01, .6)
    box = lambda a, b, db=-27: tune(a, b, (a, BT.BOX, db)); run = lambda a, b, db=-25: tune(a, b, (a, BT.DRUMS, db, True)); C = lambda *a: BT.cue(fx, *a)
    box(.9, S['c1_rewind'], -29); C('stab', .02, -25); C('riser', S['c2_town'] - .05, -25); C('swell', at('c2_bite', .1), -24)
    box(S['c2_hand'] + .8, S['c2_run'], -28); C('stab', at('c3_bulb', .27), -20); box(S['c3_feel'], S['c3_prints'], -29); C('swell', S['c3_feel'] + 2, -26); box(S['c3_doors'], S['c4_keep'], -28)
    C('timpani', at('c4_lamps', .75), -25); C('stab', at('c4_wall', .5), -21); C('stab', at('c4_machine', .5), -22); C('riser', at('c4_reach', .75), -25); C('creak', at('c4_past', .35), -26, .3)
    box(S['c5_board'], S['c5_hush'], -27); C('creak', at('c5_crack', .2), -27); C('swell', at('c5_shades', .1), -26); box(S['c5_left'], S['c6_back'] + 1.5, -29); C('stab', S['c6_back'] + 1.63, -20); C('riser', S['c6_light'], -24); C('stab', S['c6_light'] + .05, -19); run(at('c6_shoulder', .3), at('c6_hammer', .62), -26)
    box(S['c7_elsie'], S['c7_brim'], -28); C('swell', S['c7_brim'] + .3, -26); C('creak', S['c7_sack'] + .3, -27, .2); box(S['c7_outline'], S['c7_drop'], -28); C('stab', at('c7_drop', .30), -22)
    C('creak', at('c8_fold', .3), -25); C('timpani', S['c8_run'], -21); run(S['c8_run'], at('c8_store', .52), -24); C('riser', S['c8_flash'] + 3.1, -25); C('stab', S['c8_flash'] + 3.15, -21); C('timpani', S['c8_shelf'], -24); run(S['c8_shelf'], S['c9_hall'], -26)
    box(S['c9_tie'], S['c9_lamp'], -29); C('creak', S['c9_fingers'] + .3, -28, .3); C('timpani', at('c9_drop', .42), -23); C('swell', S['c9_only'] + 4, -26); C('riser', at('c9_up', .40), -23); C('tadam', at('c9_up', .40) + .05, -16)   # the biggest scare of the film: the rest of him
    C('stab', at('c10_first', .15), -25); C('swell', S['c10_seen'] + 4.27, -25); C('riser', S['c10_town'] + .3, -25); run(S['c10_town'] + .3, S['c10_pick'], -28); C('creak', S['c11_last'], -28)
    C('swell', at('c11_horns', .3), -24); box(S['c11_bench'], S['c11_found'], -26); C('riser', S['c12_girl'], -27); box(S['c12_girl'] + .3, S['c12_drag'], -28); C('timpani', S['c12_drag'], -26); C('stab', at('c12_out', .8), -24); box(S['c12_end'] + 1, film.END - .3, -29)
def strings(film, mu):   # without the director's files: bowed cello and bass under what comes nearer, drums only when he runs
    S, LEN = film.S, film.LEN; E = lambda n: S[n] + LEN[n]; at = lambda n, k: S[n] + k * LEN[n]
    # ---- music: bowed cello and bass under what comes nearer; drums only when he runs
    cello = X('cello', 2, 23, 'aresample=48000,asetrate=48000*.94,aresample=48000,' + hp(120) + ',' + lp(1100)); bass = X('bass_bow', .4, 8.6, hp(90) + ',' + slow(.94, 900)); skin = X('bass_drum', 0, 1.6, hp(90)); tap = X('wood2', 0, .4, slow(.6, 1200)); roll = X('drum_roll', .4, 5, 'highpass=f=45,' + lp(700))
    def under(a, b, db=-38, fi=3, fo=.4, high=False): loop(mu, bass, a, b, db, fi, fo, 2.5); (loop(mu, cello, a, b, db - 1, fi, fo, 4) if high else None)
    def hunt(a, b, p0, p1, db=-27):   # p = seconds between two beats, from p0 to p1
        loop(mu, cello, a, b, db - 1, .3, .05, 4); loop(mu, bass, a, b, db - 2, .2, .05, 2.5); t = a; k = 0
        while t < b - .1: put(mu, skin, t, db + (4 if k % 4 == 0 else 1), .002, .5); put(mu, tap, t, db - 5, .002, .1); t += p0 + (p1 - p0) * (t - a) / (b - a); k += 1
    under(at('c2_along', .25), at('c2_bite', .5), -36, 4, .02, True); under(S['c4_lamps'], at('c4_dark', .1), -37, 3, .03, True); under(S['c4_reach'], at('c4_plug', .72), -36, 1, .03, True); under(at('c5_sack', .1), S['c5_left'], -41, 4, 2); under(at('c5_left', .3), E('c5_closes'), -37, 2, .1, True); under(at('c6_back', .15), S['c6_light'], -40, 3, 1.5); under(at('c6_shoulder', .1), at('c6_hammer', .62), -33, 2, .02, True)
    under(S['c7_nobody'], S['c7_outline'], -39, 2, 2); put(mu, roll, at('c8_fold', .55), -30, 2.5, .2); hunt(at('c8_fold', .84), at('c8_store', .52), .62, .40, -25); under(S['c8_flash'], at('c8_leg', .45), -35, 2, .03, True); under(S['c9_wait'], at('c9_wait', .5), -44, 3, 1.5); hunt(at('c9_drop', .45), at('c9_drop', .95), .5, .42, -29); under(S['c9_only'], at('c9_up', .72), -38, 5, .02, True); put(mu, roll, at('c9_up', .72) - 4.4, -30, 3, .05)
    under(at('c10_town', .1), at('c10_pick', .9), -36, 5, 1, True); under(S['c11_horns'], S['c11_bench'], -41, 2, 1); under(S['c11_found'], S['c12_feel'], -37, 1, 2, True)
    put(mu, X('sad_piano', 0, min(12., LEN['c11_bench'] + 1), lp(3500)), S['c11_bench'] - .2, -34, .8, 1.5)
O.cues, O.voices, O.DUCK = cues, voices, (2, 3, 8, 13, 14, 17, 18, 37, 38, 39, 41)   # lines under the whistle or the hunt: everything else goes down while he speaks
def mix(TMP, stems=False): return O.mix(TMP, stems)
if __name__ == '__main__': mix(sys.argv[1], 'stems' in sys.argv)
