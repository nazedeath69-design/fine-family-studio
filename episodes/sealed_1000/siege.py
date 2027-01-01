# "The fight", 14:40 of SCRIPT_3.md: ALDRIC has the strength of a city. DAIN could end it, and every time he has to choose the people instead. Four seals, then three, then two. Cut between: RUNA under the ground.
#   f(c, u, q, T) as everywhere, shots in the order they play. fg_ = the square, be_ = below. 120 beats a minute: one beat B7 = .5 s, every blow lies on a half beat and has a name, the sound uses the names.
#   The square, world x: the crowd everywhere behind, Dain about 0, Aldric comes from the right.   python3 siege.py = self-check
from feast import *
from square7 import *
from arrows import SEALP, flame_
from dance import dark
import rubble as RB, king as KI
B7 = .5
def cell(*a, **k):   # part 2 asks its own clock what is on the wall already; here everything is
    import part2_anime as P2; old, P2.T0_ = P2.T0_, np.full(99, -1.)
    try: P2.cell(*a, **k)
    finally: P2.T0_ = old
AN.MOOD.update(heave=(.62, 1.15, -.5, 'clench', 'sweat'), dry7=(.60, .25, -.2, 'line', 'sweat'), dry7_t=(.60, .25, -.2, 'small', 'sweat'), dusty=(1., -.4, .4, 'line'), blast=(.35, -1., .5, 'clench'), stub=(.78, 1., -.4, 'line'), stub_t=(.78, 1., -.4, 'clench'), yell7=(1.1, 1.3, -.8, 'roar'))
# ---- below. The cell of a thousand years (part2_anime.cell): the table at TX, his place at DX, the old king's at KX. She comes with a small light
DARK7 = (((255, 196, 110), .16), ((40, 34, 84), .34), ((6, 6, 28), .66)); PL.RIM[DARK7] = (255, 190, 100); GOLD7 = (((255, 226, 130), .30), ((190, 90, 40), .20), ((40, 14, 40), .58)); PL.RIM[GOLD7] = (255, 232, 150)
SOOT = on_(lambda p, w, t: [p.fill(p.path([(x, y), (x + 3, y + .8), (x + 3.4, y - .5), (x + .6, y - 1.1)], 1), (26, 20, 34), .55) for x, y in ((3., -4.4), (-1.8, 3.4), (6.4, 2.))])   # black with dust
def runa7(c, V, x, d, p, T, tone=DARK7, hold=None, **k): who(c, V, 'runa', x, d, {**P(), 'prop': None, 'blink': blink(T, 6), 'wind': .05, **p}, T, 0, tone, .4, hold=all_(SOOT, *([hold] if hold else [])), **k)
def light7(p, x, y, T, k=1.):   # a stub of candle in a little dish
    f = 1 + .1 * np.sin(T * 15) + .06 * np.sin(T * 29); p.part(p.path([(x - 4, y), (x + 4, y), (x + 3, y - 1.8), (x - 3, y - 1.8)], 0), 'gold', .8, .4); p.part(p.path([(x - 1.3, y), (x + 1.3, y), (x + 1.1, y + 4), (x - 1.1, y + 4)], 0), 'milk', .6, .3); p.glow(x, y + 7, 46 * f * k, (255, 170, 80), .8); p.fill(p.path([(x - 1.2, y + 5), (x, y + 10.5 * f), (x + 1.2, y + 5), (x, y + 4)], 1), (255, 160, 60)); p.fill(p.path([(x - .6, y + 5), (x, y + 8 * f), (x + .6, y + 5)], 1), (255, 246, 200))
KNM = ((-20, 8), (-14, 8), (-8, 22))   # short, short, long: three strokes beside the table, older than all the others
def old_(c, V, T, lamp, li=0.):   # what is left: marks, a table, two cushions, the ring where a cup stood
    cell(c, V, T, .9, 5200, lamp=V.at(lamp), names=(1, 1, 1))
    with world(c, V) as p:
        for x in (DX - 4, KX - 30): p.part(p.path([(x - 17, 0), (x - 19, 4), (x - 10, 7), (x + 11, 7), (x + 18, 4), (x + 16, 0)], 1), ((36, 12, 24), (86, 30, 46), (134, 54, 66), (196, 110, 104)), 2, .8); p.stroke([(x - 9, 5.4), (x, 4.2), (x + 9, 5.2)], .6, (50, 16, 30))
        for dx, l in KNM: P_ = [(TX + dx, 52), (TX + dx + .6, 52 - l * .5), (TX + dx - .2, 52 - l)]; p.stroke(P_, 2.6, (5, 5, 14), 1, 0); p.stroke([v2(*a) + (.5, .4) for a in P_], 1.2, tuple(int(lerp(a, b, li)) for a, b in zip((150, 158, 200), (255, 214, 130))), 1, 0); li > .05 and FX.plus(p, p.tube(P_, (1.4, 1.4, 1.2)), (255, 170, 60), .5 * li, 2)
        KI.table(p, TX); p.c.drawOval(skia.Rect.MakeLTRB(TX - 17, 16.4, TX - 8, 18.6), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=.9, Color=C4((170, 120, 90))))   # where the cup stood
CRAWL = dict(hip=(0, 21), lean=72, bend=-8, head=-52, yaw=0)
def crawl(s, f):   # on hands and knees: hand and the other knee together. s = how far, f = the hand with the light never goes down
    a = 2 * np.pi * s / 26.; w, v = np.sin(a), max(0., np.cos(a)); return dict(CRAWL, hip=(0, 21 + .7 * np.sin(2 * a)), nf=(-17 + 6 * w, 1 + 2.5 * v), ff=(-15 - 6 * w, 1 + 2.5 * max(0., -np.cos(a))), nh=(25 - 7 * w, 3 + 4 * max(0., -np.cos(a))), fh=f)
def be_crawl(c, u, q, T):   # a thousand years of marks go by. Short, short, long: she stops, and puts her hand on it
    s = lerp(0, 104, ease(q / 3.6)); x = -128 + s; up_ = sm_(3.5, 4.3, q); V = aim(lerp(-96, -6, ease(q / 4.)), 40, lerp(1.95, 2.7, sm_(3.2, 5.2, q)), 150)
    p = crawl(s, (38, 24)); K = dict(hip=(-2, 20), lean=10, bend=2, head=-4, nf=(-17, 1), ff=(-13, 1), nh=(27, 42), fh=(13, 30)); p = {k: (tuple(lerp(v2(*p[k]), v2(*K[k]), up_)) if isinstance(K[k], tuple) else lerp(p.get(k, 0), K[k], up_)) for k in K}; lp = v2(x, 0) + v2(*p['fh']) * .9 + (5, 4); old_(c, V, T, lp, up_ * sm_(4.2, 4.8, q))
    runa7(c, V, x, 1, dict(p, mood='dusty' if q < 4.5 else 'worry', look=(.8, .2) if q < 2.6 else (.7, .7)), T)
    with world(c, V) as w: light7(w, *lp, T)
    with big(c) as w: bokeh(w, T, 0, (255, 190, 110), 20, .5)
# the crack in the last lock of the world: as wide as a door
CX7 = 176.; EDGE = [(-13, 0), (-17, 13), (-11, 22), (-19, 40), (-8, 53), (-13, 71), (-4, 84), (-9, 101), (4, 128), (4, 106), (1, 90), (11, 76), (5, 61), (17, 45), (11, 29), (20, 12), (15, 0)]; THROWN7 = 2.0
def gap7(c, V, T, a=1., gold=0., wide=1.):   # gold roars out of it. gold = how much of its left edge she has painted
    with big(c) as p: X, Y = V.at((CX7, 46)); p.glow(X, Y, 250 * V.s * .6, (255, 150, 50), .55 * a); p.glow(X, Y, 130 * V.s * .6, (255, 210, 110), .7 * a)
    with world(c, V) as p:
        E = [(CX7 + e * wide, y) for e, y in EDGE]; p.fill(p.path([(CX7 + (e + np.sign(e) * (3 + 2 * (i % 2))) * wide, y + (3 if y > 120 else 0)) for i, (e, y) in enumerate(EDGE)], 0), (8, 6, 18))
        for k, col in ((1., (210, 96, 30)), (.80, (255, 172, 56)), (.55, (255, 226, 130)), (.28, (255, 252, 226))): p.fill(p.path([(m_ + (e - m_) * k, y * (.45 + .55 * k)) for e, y in E for m_ in [CX7 + .02 * y + 2.5 * np.sin(y * .11)]], 0), col)
        for i, (g, b, k) in enumerate(R_(12).uniform(0, 1, (30, 3))):   # it does not glow, it pours: threads of gold, outward and up
            v = (T * (.9 + .7 * k) + g) % 1; y0 = 6 + 88 * b; d = -1 if i % 3 else 1; z = lambda s: (CX7 + d * (4 + 150 * s * (.5 + k)), y0 + 34 * s * (b - .2) + 5 * np.sin(7 * s + 9 * g + T * 3)); p.fill(p.tube([z(max(0, v - .16)), z(max(0, v - .08)), z(v)], (.2, 1.5 * (1 - v) * a + .05, .7 * (1 - v) * a + .05)), (255, 214, 110) if i % 2 else (255, 244, 200))
        if gold > 0: L = E[:9]; n = gold * 8; i = min(7, int(n)); P_ = [v2(*z) for z in L[:i + 1]] + [v2(*L[i]) + (v2(*L[i + 1]) - v2(*L[i])) * (n - i)]; p.stroke(P_, 5.4, (90, 50, 10), 1, 0); p.stroke(P_, 3.8, (255, 204, 80), 1, 0); p.stroke([a + (-.7, .5) for a in P_], 1., (255, 248, 210), 1, 0); return P_[-1]
def cave(c, V, T, a=1.): cell(c, V, T, 1., 0, lamp=V.at((CX7, 50)), names=(0, 0, 0))
def be_crack(c, u, q, T):   # she finds it, and it throws her back. Her light goes out; nobody needs it here
    f = q - THROWN7; k = ease(f / .55) if f > 0 else 0.; V = aim(lerp(132, 104, k), 46, 1.95, 146); shake(1.2 + 7 * np.exp(-max(0, f) * 5) * (f > 0)); cave(c, V, T); gap7(c, V, T, 1. + .8 * np.exp(-abs(f) * 4))
    x = 84 + 22 * ease(q / 1.5) - 88 * k
    if f < 0: w = walk((x - 84) / 30, 'runa'); p = dict(w, lean=lerp(10, 20, ease(q / 1.8)), nh=(27, 64 + 1.2 * np.sin(T * 21)), fh=(17, 62), mood='blast' if q > .5 else 'dusty', look=(.9, .1), wind=.7 + .3 * np.sin(T * 9))   # she holds a sleeve against it
    else: p = sq([(0, dict(hip=(-4, 40), lean=-24, nf=(6, 4), ff=(16, 7), nh=(24, 62), fh=(22, 50), head=8, mood='blast', look=(.8, 0), wind=1.3)), (.28, dict(hip=(-6, 30), lean=-44, nf=(20, 17), ff=(28, 12), nh=(-26, 40), fh=(18, 62))), (.55, dict(hip=(0, 9), lean=-26, bend=6, nf=(36, 2), ff=(31, 4), nh=(-21, 4), fh=(-16, 8), head=14), 1), (.75, dict(hip=(0, 9.5), lean=-20)), (1.5, dict(hip=(0, 9), lean=-4, head=2, mood='stub', wind=.6)), (9, {})], f)
    runa7(c, V, x, 1, p, T, GOLD7)
    with big(c) as p_:
        0 <= f < .34 and FX.star(p_, *V.at((CX7 - 8, 48)), 34 * V.s, f / .34, FX.STAR, 6, 9); f > .5 and FX.puffs(p_, *V.at((x - 4, 3)), 30 * V.s, (f - .5) / .7, 8, 3, -.3, .25, COLD7, flat=.3)
COLD7 = tuple(hx(z) for z in '1a1a38 4a4a72 8a84a4 d8cfd8'.split())
S95 = 2.1
def be_sleeve(c, u, q, T):   # she ties up her sleeves with her teeth. I've had worse teapots. And she begins
    br = S95 + d_(95); k = sm_(br, br + .9, q); V = aim(lerp(118, 138, k), lerp(54, 48, k), lerp(2.5, 2.05, k), 142); shake(1.1); cave(c, V, T); g = sm_(br + .9, br + 3.2, q) * .55; tip = gap7(c, V, T, 1., g) if g > 0 else gap7(c, V, T); x = lerp(104, 134, sm_(br - .1, br + .8, q)); w = walk((x - 104) / 30, 'runa')
    if q < br: p = sq([(0, dict(hip=(0, 43), lean=6, nh=(16, 52), fh=(15, 48), nf=(-10, 0), ff=(10, 0), mood='stub', look=(.5, -.6), head=6)), (.5, dict(nh=(12, 62), fh=(21, 47), head=10)), (.9, dict(nh=(3, 66), fh=(24, 44), head=-4), 1), (1.3, dict(nh=(21, 47), fh=(12, 60), head=9)), (1.7, dict(nh=(25, 45), fh=(4, 65), head=-3), 1), (2.05, dict(nh=(9, 40), fh=(13, 42), head=0, look=(.9, .2))), (9, {})], q)
    else: h = ((tip[0] - x) / .84 - 13, tip[1] / .84 - 2) if g > 0 else (24, 40); p = dict({a: w[a] for a in ('hip', 'nf', 'ff')} if k < 1 else dict(hip=(0, 41), nf=(-12, 0), ff=(11, 0)), lean=14 + 2 * np.sin(T * 5), fh=(6, 44), nh=tuple(lerp(v2(9, 40), v2(*h), sm_(br + .2, br + .9, q))), look=(.8, -.5 + g), mood='focus')
    runa7(c, V, x, 1, dict(p, wind=.75 + .2 * np.sin(T * 8), **(dict(mood='stub_t') if talk_(95, T) else {})), T, GOLD7)
    if q > br:
        with world(c, V, x) as w_: h = v2(*p['nh']) * .84; w_.part(w_.tube([h - (5, 2), h + (7, 1)], (.7, .7)), 'red', .7, .4); w_.part(w_.path([h + (7, 2.4), h + (12.5, 1.2), h + (7, -.2)], 1), 'gold', .6, .3)
    if g > 0:
        with big(c) as p_: FX.sparks(p_, *V.at(tip), 26, (q * 1.6) % 1, 7, int(q * 1.6), cols=FX.STAR)
# ---- above. What both of them need
import square7 as S7
SQ7 = (20, 22, 62), (52, 50, 104), (88, 84, 142), (176, 172, 222)   # the floor of the square, broken
GOLDF = ((150, 70, 20), (236, 150, 40), (255, 214, 100), (255, 250, 214)); AIR7 = ((50, 66, 130), (110, 136, 200), (176, 200, 240), (240, 248, 255)); CLOUD7 = ((34, 32, 82), (84, 80, 138), (134, 130, 182), (206, 204, 236))
HOLES = []   # (x, size, seed, z): every blow leaves its hole, and the hole stays for the rest of the night
def place7(c, V, T, n=0, soft_=0, tow=1, **k):   # the square while Aldric has all its strength. n = how many holes there are. tow 1: where it always stood, 0: only the stump, 2: where Dain put it down
    old, S7.rivers7, S7.folk7 = (S7.rivers7, S7.folk7), lambda *a: None, lambda c, V, t_, *a, f=S7.folk7, **q: f(c, V, ((0, 2, 4, 2)[int(t_ * 3.9) % 4] + .01) / 7.7778, *a, **q); k = {**dict(lit=1, grey=1, tower=tow == 1), **k}   # the crowd in three pictures each, and the same crowd in every shot: drawn once
    def f(c): square(c, V, T, **k); tow == 2 and tower7(c, V, T, *SET_, 0, 40)
    try:
        if soft_:   # out of focus: half the size is enough, 30 units of edge for the blur
            s = skia.Surface(1080, 660); q = s.getCanvas(); q.translate(60, 60); q.scale(.5, .5)
            with soft(q, soft_): f(q)
            c.drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeLTRB(-120, -120, 2040, 1200), skia.SamplingOptions(skia.FilterMode.kLinear))
        else: f(c)
    finally: S7.rivers7, S7.folk7 = old
    with big(c) as p: [RB.crater(p, V, x, 9, r, sd, z, 0, .8, SQ7) for x, r, sd, z in HOLES[:n]]
def dn(c, V, x, d, p, T, seals, z=0., tone=NIGHT7, **k): p = dict(p); p.pop('d', 0); up(p); da(c, V, x, d, {'mood': 'calm', 'wind': .15, **p}, T, z, hat_=0, lan=0, seals=seals, tone=tone, **k)
def al(c, V, x, d, p, T, z=0., **k):
    p = dict(p); up(p)
    if p.get('prop', 1) is None:   # both hands empty: the sword hangs on his back, hilt over the shoulder
        U = A(90 - p.get('lean', 0) * 1.12); o = v2(*p['hip']) + U * 57 - v2(U[1], -U[0]) * 19
        with world(c, V, x, z) as q: c.scale(float(d), 1); c.translate(*map(float, o)); c.rotate(float(np.degrees(np.arctan2(-U[1], -U[0]))) + 14); AN.weapon(AN.Pen(c, -d, .5), 'aldric')
    aldric7(c, V, x, d, {'mood': 'yell7', 'prop': 1, 'wind': .6, **p}, T, z=z, **{**dict(age=.45, gold=.75), **k})
def up(p):   # 'h' in the keys: everything that much higher, he is in the air
    h = p.pop('h', 0)
    for n in ('hip', 'nf', 'ff', 'nh', 'fh') if h else (): p[n] = (p[n][0], p[n][1] + h)
def blade(K, q, x0=None):   # where his blade is: near end and point, in the world
    p = sq(K, q); u = A(p['ang']); h = v2(*p['nh']) * 1.04 + (0, p.get('h', 0)); d = p.get('dir', -1); g = lambda w: (p['x'] + d * w[0], w[1]); return g(h + u * 22), g(h + u * 64)
def swing(c, V, K, q, back=.09, cols=GOLDF, n=9):   # the path of the blade through the last moment; gone when it stands still
    L = [blade(K, max(0, q - back * (1 - i / (n - 1)))) for i in range(n)]; a = [V.at(z[1]) for z in L]; l = np.hypot(*(v2(*a[-1]) - a[0]))
    if l > 26 * V.s:
        with big(c) as p: FX.smear(p, a, [V.at(z[0]) for z in L], cols, min(1, l / (60 * V.s)))
def dust(p, V, x, r, a, seed=1, dx=0., z=0., n=9): FX.puffs(p, *V.at((x, 2), z), r * V.s * kz(z), a, n, seed, dx, .3, CLOUD7, flat=.35)
bump = lambda q, t0, a, fall=7.: a * np.exp(-max(0, q - t0) * fall) * (q >= t0)
SET_ = (-232., 0.)   # where the tower stands afterwards
RUN7 = lambda s: {a: b for a, b in walk(s / 50, 'kaen', 1.).items() if a in ('hip', 'nf', 'ff')}
WAIT7 = dict(hip=(0, 45), lean=0, nf=(-7, 0), ff=(8, 0), nh=(9, 44), fh=(-4, 42), head=0, mood='calm', twist=0., yaw=0)
# ---- 1: he comes down from his stage like a falling house. Dain is one step further on
LEAP7 = 1.5
def fg_leap(c, u, q, T):
    HA = dict(hip=(0, 42), lean=4, nf=(-13, 0), ff=(15, 0), nh=(10, 74), fh=(4, 70), ang=118, h=30, mood='yell7')
    KA = [(0, dict(HA, x=238)), (.45, dict(hip=(-3, 29), lean=24, nh=(-8, 52), fh=(-14, 48), ang=160)), (.62, dict(hip=(4, 47), lean=12, nf=(-16, -2), nh=(6, 92), fh=(0, 88), ang=140), 1), (1.05, dict(x=122, h=118, hip=(0, 46), lean=-16, nf=(-22, 16), ff=(10, 22), nh=(-2, 100), fh=(-6, 95), ang=168)), (1.4, dict(x=66, h=40, lean=2, nh=(6, 99), fh=(0, 94), ang=128)), (LEAP7, dict(x=54, h=0, hip=(0, 26), lean=44, nf=(-17, 0), ff=(19, 0), nh=(33, 27), fh=(27, 30), ang=-22), 1), (2.1, dict(hip=(-1, 27), lean=40)), (2.5, dict(hip=(0, 36), lean=22, head=-14, mood='hate', nh=(28, 32), ang=-28)), (9, {})]
    KD = [(0, dict(WAIT7, x=0, look=(.6, -.3))), (1.2, {}), (1.3, dict(hip=(-3, 41), lean=-4)), (LEAP7, dict(x=-42, hip=(-5, 42), lean=-12, nf=(5, 0), ff=(-15, 2), nh=(16, 44), fh=(-12, 44), yaw=0, mood='still', look=(.9, .6)), 1), (1.9, dict(hip=(0, 44), lean=-2, nf=(9, 0), ff=(-8, 0), nh=(8, 43))), (9, {})]
    f = q - LEAP7; k = sm_(.5, 1.45, q); V = aim(lerp(128, 14, k) - 6 * bump(q, LEAP7, 1, 3), lerp(74, 66, k), lerp(1.1, 1.34, k), 138); shake(11 * bump(q, LEAP7, 1, 5)); place7(c, V, T, 0); a, d = sq(KA, q), sq(KD, q)
    with big(c) as p: f >= 0 and RB.crater(p, V, *HOLES[0][:1], f, HOLES[0][1], HOLES[0][2], 0, 0, .8, SQ7); 0 < f - .03 < .8 and dust(p, V, HOLES[0][0], 84, (f - .03) / .8, 2, n=12)
    dn(c, V, d.pop('x'), 1, dict(d, wind=.15 + bump(q, LEAP7, 1.2, 2.5)), T, 4, -4); x = a.pop('x'); al(c, V, x, -1, a, T, lerp(50, 0, sm_(.6, 1.3, q))); swing(c, V, KA, q)
    with big(c) as p:
        s = HOLES[0][0]; 0 < q - .62 < .5 and dust(p, V, 238, 40, (q - .62) / .5, 5, z=50)
        if f >= 0: FX.chunks(p, V, s, 2, f, 15, 3, 1.15, 5., SQ7[:3], 50.); f < .30 and FX.star(p, *V.at((s + 4, 6)), 60 * V.s, f / .30, GOLDF, 4, 9)
    big_hit('focus', f, *V.at((s, 10)), .7)
# ---- 2: across, back, through. Under it, away from it, beside it: the hands stay down the whole time
SW1, SW2, SW3, TURN7 = 1., 1.5, 2., 3.
def fg_sweep(c, u, q, T):
    KA = [(0, dict(x=70, hip=(0, 39), lean=10, nf=(-14, 0), ff=(16, 0), nh=(6, 62), fh=(0, 58), ang=100, twist=.2)), (.6, dict(hip=(-7, 38), lean=-8, nh=(-17, 70), fh=(-10, 64), ang=172, twist=-.9)), (.82, dict(hip=(-8, 37), ang=178)), (SW1, dict(x=62, hip=(7, 37), lean=18, nh=(32, 72), fh=(22, 62), ang=2, twist=.9), 1), (1.14, dict(nh=(18, 74), fh=(12, 66), ang=-52, twist=1.1)), (1.34, dict(hip=(0, 39), nh=(6, 72), ang=-76)), (SW2, dict(x=52, hip=(8, 37), lean=4, nh=(31, 79), fh=(0, 48), ang=38, twist=-.5), 1), (1.62, dict(nh=(16, 92), ang=112)), (1.84, dict(hip=(-8, 37), lean=-4, nh=(-16, 62), fh=(8, 56), ang=4, twist=-1.)), (SW3, dict(x=40, hip=(12, 27), lean=36, nh=(44, 31), fh=(-14, 44), ang=-3, nf=(-22, 0), ff=(22, 0), twist=1.), 1), (2.2, dict(hip=(11, 28))), (2.62, dict(x=46, hip=(-4, 40), lean=-8, nh=(2, 98), fh=(-4, 92), ang=134, nf=(-14, 0), ff=(15, 0), twist=0.)), (2.84, dict(hip=(-5, 41), ang=142)), (TURN7, dict(hip=(8, 28), lean=42, nh=(34, 30), fh=(28, 34), ang=-40), 1), (3.3, dict(nh=(33, 29), ang=-42)), (9, {})]
    KD = [(0, dict(WAIT7, x=-22, look=(.9, .2))), (.82, dict(hip=(0, 44), lean=2, mood='still')), (SW1, dict(hip=(-3, 20), lean=34, head=-22, nf=(-15, 1), ff=(15, 0), nh=(16, 20), fh=(-16, 28)), 1), (1.3, dict(hip=(-2, 24), lean=24)), (SW2, dict(x=-32, hip=(7, 38), lean=-44, head=14, nf=(15, 0), ff=(-10, 0), nh=(-14, 40), fh=(-22, 36)), 1), (1.72, dict(hip=(0, 30), lean=12, nf=(-7, 0), ff=(8, 0), head=-6)), (SW3, dict(x=-30, h=27, hip=(0, 46), lean=10, head=-6, nf=(-8, 15), ff=(9, 19), nh=(18, 62), fh=(-22, 62), look=(.7, .7)), 1), (2.2, dict(h=31)), (2.44, dict(h=0, hip=(0, 34), lean=14, nf=(-9, 0), ff=(9, 0), nh=(12, 42), fh=(-12, 46)), 1), (2.8, dict(x=-32, hip=(-4, 42), nf=(-13, 0), ff=(12, 0), nh=(12, 66), fh=(-4, 46), lean=-2)), (TURN7, dict(hip=(5, 40), lean=8, nh=(27, 52), twist=.7, mood='still', look=(.8, -.5)), 1), (3.3, dict(nh=(25, 48))), (9, {})]
    b = [bump(q, z, 1, 6) for z in (SW1, SW2, SW3, TURN7)]; V = aim(14 - 9 * b[0] + 9 * b[1] - 12 * b[2], 58 - 5 * b[3], 1.72 + .05 * q, 140); shake(1.5 * sum(b[:3]) + 7 * b[3]); place7(c, V, T, 1, 2.2); a, d = sq(KA, q), sq(KD, q); f = q - TURN7; xh = HOLES[1][0]
    with big(c) as p: f >= 0 and RB.crater(p, V, xh, f, HOLES[1][1], HOLES[1][2], HOLES[1][3], 0, .5, SQ7)
    al(c, V, a.pop('x'), -1, a, T, 6); swing(c, V, KA, q); dn(c, V, d.pop('x'), 1, dict(d, wind=.2 + .9 * sum(b)), T, 4, -4)
    with big(c) as p:
        for t_, h, s_ in ((SW1, 82, -1), (SW2, 92, -1), (SW3, 27, -1)):   # air only: what the blade pushes before it
            g = q - t_; 0 < g < .4 and [p.fill(p.tube([V.at((-34 + s_ * (30 + 190 * (g + .02 * e)), h + 9 * e)), V.at((-34 + s_ * (64 + 250 * (g + .02 * e)), h + 10 * e))], (.2, 2.6 * (1 - g / .4))), AIR7[2], .8) for e in (-1, 0, 1)]
        0 < q - 2.44 < .4 and dust(p, V, -31, 22, (q - 2.44) / .4, 3)
        if f >= 0: a_ = V.at((d['nh'][0] - 28, 52)); f < .2 and FX.star(p, *a_, 20 * V.s, f / .2, AIR7, 3, 7); FX.sparks(p, *V.at((xh, 3)), 70 * V.s, f / .5, 14, 2, 90, 60, cols=GOLDF); FX.chunks(p, V, xh, 2, f, 7, 8, .7, 3.4, SQ7[:3], 24.); 0 < f < .6 and dust(p, V, xh, 34, f / .6, 7)
# ---- 3: no more room: people right behind him. So he takes the wrist, and the blow goes round him to where nobody is
STAB7, TAKE7, AWAY7 = (.5, .75, 1.), 1.75, 2.25
def fg_wrist(c, u, q, T):
    KA = [(0, dict(x=92, hip=(-3, 39), lean=6, nf=(-14, 0), ff=(15, 0), nh=(2, 58), fh=(-8, 52), ang=0, twist=-.6))]
    for i, z in enumerate(STAB7): KA += [(z - .07, dict(x=92 - 18 * i, hip=(-5, 38), lean=2, nh=(0, 58), twist=-.8, ang=2)), (z, dict(x=74 - 18 * i, hip=(9, 37), lean=22, nh=(42, 62 - 6 * (i % 2)), twist=.9, ang=0, nf=(-20, 0), ff=(20, 0)), 1)]
    KA += [(1.45, dict(x=-36, hip=(-7, 40), lean=-10, nh=(-6, 96), fh=(-10, 90), ang=140, twist=-.5, nf=(-14, 0), ff=(15, 0))), (TAKE7, dict(x=-44, hip=(8, 37), lean=20, nh=(32, 74), fh=(20, 66), ang=40, twist=.5), 1), (1.9, dict(nh=(30, 62), lean=26, ang=10))]
    KD = [(0, dict(WAIT7, x=-38, look=(.9, .1), mood='still'))] + [y for i, z in enumerate(STAB7) for y in ((z - .05, {}), (z, dict(x=-60 - 18 * i, lean=(-12, 8, -10)[i], hip=((-4, 42), (-3, 36), (-5, 42))[i], head=(4, -8, 4)[i], nf=(7, 0), ff=(-11, 3 * (i % 2)), nh=(6, 44), fh=(-10, 44)), 1))] + [(1.3, dict(look=(-1, .1), hip=(0, 44), lean=0, nf=(-6, 0), ff=(8, 0), mood='worry', head=0)), (1.5, dict(look=(.9, .4), mood='grim')), (TAKE7, dict(x=-96, hip=(4, 38), lean=6, nh=(19, 71), fh=(27, 64), nf=(-10, 0), ff=(15, 0)), 1), (1.9, dict(nh=(20, 60), fh=(26, 54), hip=(0, 37)))]
    f = q - TAKE7; g = q - AWAY7; V = aim(lerp(8, -64, sm_(.4, 1.5, q)) - 62 * sm_(1.85, 2.25, q), 62, 1.6 - .22 * sm_(1.85, 2.3, q), 140); shake(1.2 * sum(bump(q, z, 1, 9) for z in STAB7) + 3 * bump(q, TAKE7, 1) + 9 * bump(q, AWAY7, 1, 5)); place7(c, V, T, 2, 1.6)
    w = float(np.clip((q - 1.9) / (AWAY7 - 1.9), 0, 1)); th = np.pi * ease(w)   # round him as round a post: right, behind him, left
    d = sq(KD + [(9, {})], q) if q < 1.9 else dict(WAIT7, x=-96, hip=(-2, 38), nf=(-13, 0), ff=(12, 0), yaw=180 * ease(w) if w < 1 else 0, nh=(22, 58), fh=(25, 52), lean=6, mood='grim', look=(.9, 0)); dr = 1 if w < 1 else -1
    if w >= 1: d = sq([(0, dict(d, lean=14, nh=(33, 50), fh=(20, 50))), (.5, dict(WAIT7, x=-96, look=(.9, 0), mood='calm')), (9, {})], g)
    a = sq(KA + [(9, {})], q) if q < 1.9 else sq([(0, dict(x=-96 + 52 * np.cos(th), hip=(0, 36), lean=30, nf=(-16, 4 * np.sin(th)), ff=(17, 6 * np.sin(th)), nh=(30, 58), fh=(20, 58), ang=10 + 20 * np.sin(th), yaw=180 * ease(w), mood='shock')), (9, {})], q) if w < 1 else sq([(0, dict(x=-172, hip=(6, 25), lean=46, nf=(-20, 0), ff=(20, 0), nh=(32, 24), fh=(26, 28), ang=-26, mood='shock')), (.5, dict(x=-178)), (.9, dict(hip=(0, 34), lean=24, mood='hate', nh=(26, 34))), (9, {})], g)
    A_ = lambda: al(c, V, a.pop('x'), -1, a, T, 10 * (w > 0)); xh = HOLES[2][0]
    with big(c) as p: g >= 0 and RB.crater(p, V, xh, g, HOLES[2][1], HOLES[2][2], 0, 0, 1., SQ7)
    w and A_(); dn(c, V, d.pop('x'), dr, dict(d, wind=.2 + 1.2 * bump(q, 1.95, 1, 2.5)), T, 4); w or (A_(), swing(c, V, KA + [(9, {})], q))
    with big(c) as p:

        0 <= f < .22 and FX.star(p, *V.at((-74, 72)), 22 * V.s, f / .22, AIR7, 5, 6)
        0 < w < 1 and [p.fill(p.tube([V.at((-96 + 66 * np.cos(z), 40 + 12 * e), 22 * np.sin(z)) for z in np.linspace(max(0, th - 1.3), th, 9)], np.linspace(.2, 3.4, 9) * V.s * .6), AIR7[2], .75) for e in range(3)]
        if g >= 0: FX.chunks(p, V, xh, 2, g, 18, 21, 1.25, 5.4, SQ7[:3], 60.); g < .28 and FX.star(p, *V.at((xh, 8)), 60 * V.s, g / .28, FX.FIRE, 8, 11); 0 < g - .03 < .8 and dust(p, V, xh, 84, (g - .03) / .8, 9, n=12)
# ---- 4: a pillar of his own temple. An open hand: it turns round its middle, and it stands. In the one place where nobody is
def pillar(p, k=1.):   # lies along x, middle at 0: 128 long
    q = p.part(p.tube([(-54, 0), (54, 0)], (12, 12)), 'stone_', 4, 1.4); [p.stroke([(-50, y), (50, y)], 1., M['stone_'][0], .7) for y in (-5, 1, 6)]
    for s_ in (-1, 1): p.part(p.path([(s_ * 52, -15), (s_ * 58, -17), (s_ * 64, -17), (s_ * 64, 17), (s_ * 58, 17), (s_ * 52, 15)], 0), 'gold', 2, .8); p.stroke([(s_ * 48, -13), (s_ * 48, 13)], 2, M['gold'][1])
HURL7, PALM7, LAND7 = 1., 1.5, 2.5; PX = -330.
def fg_pillar(c, u, q, T):
    KA = [(0, dict(x=150, hip=(2, 30), lean=18, nf=(-15, 0), ff=(16, 0), nh=(10, 92), fh=(-10, 92), prop=None, ang=0, mood='yell7', head=-10)), (.55, dict(hip=(0, 40), lean=-4, nh=(8, 103), fh=(-13, 103))), (.8, dict(hip=(-9, 36), lean=-20, nh=(-8, 100), fh=(-26, 94))), (HURL7, dict(hip=(11, 37), lean=32, nh=(40, 70), fh=(30, 66), nf=(-22, 0), ff=(20, 0)), 1), (1.3, dict(nh=(30, 44), fh=(22, 42))), (9, {})]
    KD = [(0, dict(WAIT7, x=-50, look=(.9, .4), nf=(-10, 0), ff=(11, 0))), (1.1, dict(hip=(-5, 40), lean=-6, nf=(-14, 0), ff=(14, 0), nh=(-6, 56), twist=-.5, mood='still')), (1.38, {}), (PALM7, dict(hip=(7, 39), lean=12, nh=(34, 74), fh=(-12, 46), twist=.9), 1), (1.62, dict(nh=(29, 77), hip=(4, 39))), (1.95, dict(nh=(5, 103), lean=-6, hip=(0, 43), head=-10, look=(-.2, 1))), (2.2, dict(nh=(-22, 84), lean=-10, twist=-.5)), (LAND7, dict(nh=(-26, 52), fh=(-6, 42), look=(-1, .1), head=0, lean=-2)), (3.1, dict(nh=(6, 44), look=(.9, .1), nf=(-7, 0), ff=(8, 0), hip=(0, 45))), (9, {})]
    k = sm_(1., 1.5, q); V = aim(lerp(78, -42, k) - 150 * sm_(1.55, 2.4, q), 74, 1.14 + .06 * ease(u), 140); shake(2 * bump(q, HURL7, 1) + 4 * bump(q, PALM7, 1) + 10 * bump(q, LAND7, 1, 5)); place7(c, V, T, 3); a, d = sq(KA, q), sq(KD, q); f, g = q - PALM7, q - LAND7
    if q < HURL7: m = (v2(-a['nh'][0], a['nh'][1]) + v2(-a['fh'][0], a['fh'][1])) * .5 * 1.06 + (a['x'], 13); rot = 4 + 10 * (q > .6) * sm_(.6, .8, q)
    elif f < 0: z = (q - HURL7) / (PALM7 - HURL7); m = v2(lerp(118, 58, z), lerp(86, 78, z)); rot = 0
    else: z = float(np.clip(f / (LAND7 - PALM7), 0, 1)); m = v2(lerp(58, PX, z ** .92), 78 * (1 - z) + 56 * z + 4 * 66 * z * (1 - z)); rot = 450 * (1 - (1 - z) ** 1.25) if z < 1 else 90 + 3.5 * np.exp(-4 * g) * np.sin(15 * g)
    def pil():
        X, Y = V.at(m); c.save(); c.scale(4, 4); c.translate(float(X), float(Y)); c.rotate(float(-rot)); c.scale(V.s, -V.s); pen = AN.Pen(c, -1, .6)
        0 < f < LAND7 - PALM7 and [pen.fill(pen.tube([A(e + 180 * s_ - z_ * 9) * 62 for z_ in range(7)][::-1], np.linspace(.2, 9, 7)), AIR7[2], .42) for s_ in (0, 1) for e in (-4,)]
        pillar(pen); c.restore()
    with big(c) as p: g >= 0 and RB.crater(p, V, PX, g, HOLES[3][1], HOLES[3][2], 0, 0, .5, SQ7)
    g >= 0 and pil(); al(c, V, a.pop('x'), -1, a, T, 4); g < 0 and pil(); dn(c, V, d.pop('x'), 1, dict(d, wind=.2 + bump(q, PALM7, 1.3, 2.)), T, 4)
    with big(c) as p:
        if 0 <= f < .4: X, Y = V.at((-14, 78)); f < .16 and FX.star(p, X, Y, 26 * V.s, f / .16, AIR7, 2, 8)
        if g >= 0: 0 < g < .9 and dust(p, V, PX, 70, g / .9, 4, n=11); FX.chunks(p, V, PX, 2, g, 10, 31, .8, 4.4, SQ7[:3], 30.)
HOLES += [(12., 74., 5, 0.), (-34., 40., 6, 10.), (-236., 92., 7, 0.), (PX, 56., 9, 0.)]
def pillar_(c, V):   # from now on it stands there
    X, Y = V.at((PX, 56)); c.save(); c.scale(4, 4); c.translate(float(X), float(Y)); c.rotate(-90.); c.scale(V.s, -V.s); pillar(AN.Pen(c, -1, .6)); c.restore()
# ---- 5: the bell tower. He tears it out of the ground and throws it at the people
RIP7, HEAVE7 = 1., 2.5
def fg_tower(c, u, q, T):
    x0, z0 = S7.TOW7; zt = lerp(z0 - 2, 40, sm_(HEAVE7, 3.5, q)); w = sm_(RIP7, 1.9, q); f = q - HEAVE7
    K = [(0, dict(hip=(0, 30), lean=4, nf=(16, 0), ff=(-16, 0), nh=(-30, 44), fh=(30, 42), yaw=180, mood='strain', prop=None)), (.9, dict(hip=(0, 26), lean=-2)), (RIP7, dict(hip=(0, 38), nh=(-30, 62), fh=(30, 60)), 1), (1.5, dict(hip=(0, 24), yaw=20, nh=(24, 88), fh=(-22, 88), mood='yell7')), (1.95, dict(hip=(0, 41), yaw=0, nh=(22, 104), fh=(-20, 104))), (2.25, dict(hip=(-7, 34), lean=-14, nh=(6, 102), fh=(-32, 100))), (HEAVE7, dict(hip=(10, 39), lean=26, nh=(44, 84), fh=(20, 86), nf=(-20, 0), ff=(20, 0)), 1), (2.9, dict(nh=(34, 50), fh=(24, 46))), (9, {})]
    V = aim(lerp(-236, -128, sm_(1.4, 3.3, q)), lerp(66, 140, sm_(.7, 1.9, q)), lerp(1.5, .74, sm_(.7, 1.9, q)), 138); shake(1.6 * (q < RIP7) + 7 * bump(q, RIP7, 1) + 5 * bump(q, HEAVE7, 1)); place7(c, V, T, 4, tow=1 if q < RIP7 else 0, ring=1.5 * np.sin(T * 31) * (q < RIP7)); pillar_(c, V); t_ = q - RIP7; r_ = 0
    A_ = lambda: al(c, V, x0 + 2, 1, sq(K, q), T, z0 - 8, gold=1.)
    if t_ < 0:
        A_()
        with big(c) as p: q > .3 and [p.fill(p.path([V.at((x0 + s_ * 40, 4), z0 - 3), V.at((x0 + s_ * (22 - 8 * k_), 16 + 5 * k_), z0 - 3), V.at((x0 + s_ * 38, 10), z0 - 3)], 0), (255, 200, 90)) for s_ in (-1, 1) for k_ in (0, 1)]
    else:
        y = 110 * w; x, rot = x0, 4 * np.sin(5 * t_) * (1 - w) + 3 * w + 7 * sm_(1.95, 2.3, q)
        if f > 0: x, y, rot = x0 + 30 * min(1, f / .2) + 96 * f, 110 + 190 * f - 70 * f * f, 10 - 84 * ease(f / 1.)
        tower7(c, V, T, x, y, rot, zt, ring=10 * np.sin(6 * q)); A_()
        with big(c) as p: FX.chunks(p, V, x0 * .8, 14, t_, 14, 41, 1., 5., SQ7[:3], 0.); t_ < .9 and [dust(p, V, x0 + 46 * s_, 34, t_ / .9, 5, .5 * s_, z=z0 - 6, n=6) for s_ in (-1, 1)]; 0 < f < .6 and dust(p, V, x0, 60, f / .6, 6, z=z0 - 20)
# ---- 6: he runs. The shadow is faster
def fg_run(c, u, q, T):
    x = 96 - 168 * (q / 1.5) ** .92; V = aim(x - 34, 60, 1.5, 140); k = ease(q / 1.5); sl = sm_(1.05, 1.2, q); shake(1.2 + 2 * k); place7(c, V, T, 4, 1.2, tow=0); dark(c, .30 * k)
    with big(c) as p: X, Y = V.at((-94, 0), 34); p.fill(p.path([(X + (60 + 130 * k) * V.s * np.cos(a), Y + (12 + 26 * k) * V.s * np.sin(a)) for a in np.linspace(0, 6.28, 25)[:-1]], 1), (8, 8, 34), .66)
    w = RUN7(-(x - 96) * .72); r = dict(w, lean=30, head=-14, nh=(22 * np.sin(q * 15) + 8, 52), fh=(-22 * np.sin(q * 15) + 4, 50), mood='shock' if q < .3 else 'grim', look=(.8, .8)); S_ = dict(hip=(-8, 24), lean=-14, nf=(26, 1), ff=(-12, 1), nh=(16, 86), fh=(-4, 88), mood='grim', look=(.3, 1), head=-14); p_ = {a: (tuple(lerp(v2(*r[a]), v2(*S_[a]), sl)) if isinstance(S_[a], tuple) else S_[a] if isinstance(S_[a], str) else lerp(r.get(a, 0), S_[a], sl)) for a in S_}
    dn(c, V, x, -1, dict(p_, wind=1.3), T, 4)
    with big(c) as p: [0 < (g := (q - t0) / .4) < 1 and dust(p, V, 96 - 168 * (t0 / 1.5) ** .92 + 10, 18 + 16 * (t0 > 1), g, i, .5, n=6) for i, t0 in enumerate((.1, .35, .6, .85, 1.1, 1.25))]; FX.streaks(p, T, 180, 9, AIR7[2], .35)
# ---- 7: he has it. Everything he stands on gives way, and the bell rings once
CATCH7, BELL7 = .5, 1.5
def under7(th, foot, h): a = np.radians(th); return foot[0] + 34 * np.cos(a) + (h - foot[1] + 34 * np.sin(a)) / max(.05, np.cos(a)) * np.sin(a)   # where the lower side of the leaning tower is h high
def bear7(x, hip, T=0., k=1.): return dict(hip=(0, hip), lean=5, head=-8, nf=(-15, 0), ff=(16, 0), nh=(25, hip + 55), fh=(-19, hip + 54), mood='heave', look=(.5, .9), wind=.15, blink=0)
def tow_(c, V, T, th, foot, ring=0.): tower7(c, V, T, *foot, -th, 0, ring)
HOLD7 = 70., (-232., 88.)
def fg_catch(c, u, q, T):
    f = q - CATCH7; a = min(1, max(0, q / CATCH7)) ** 1.6; th = lerp(56, 70, a) + 2.5 * bump(q, CATCH7, 1, 4) * np.cos(18 * f); hip = sq([(0, dict(hip=(0, 44))), (CATCH7, {}), (.72, dict(hip=(0, 24))), (.95, dict(hip=(0, 27))), (1.4, dict(hip=(0, 26))), (2.4, dict(hip=(0, 31))), (9, {})], q)['hip'][1]; foot = (-232 - 60 * (1 - a), 88 + (hip - 33) + 190 * (1 - a) if f < 0 else 88 + (hip - 33))
    V = aim(-98, 92 + 10 * (1 - a), .96 + .34 * ease((q - .8) / 2.), 140); shake(14 * bump(q, CATCH7, 1, 4) + 5 * bump(q, BELL7, 1, 4) + .5); place7(c, V, T, 4, tow=0); pillar_(c, V); x = under7(70, (-232, 88), 88.) ; b = q - BELL7
    with big(c) as p:
        X, Y = V.at((x - 40, 0), 24); p.fill(p.path([(X + 170 * V.s * np.cos(z), Y + 26 * V.s * np.sin(z)) for z in np.linspace(0, 6.28, 25)[:-1]], 1), (8, 8, 34), .55); f >= 0 and (RB.crater(p, V, x, f, HOLES[4][1], HOLES[4][2], 0, 0, .3, SQ7), f < 1 and dust(p, V, x, 92, f, 12, n=14))
    tow_(c, V, T, th, foot, 0 if b < 0 else 34 * np.exp(-1.1 * b) * np.cos(7.5 * b)); dn(c, V, x, -1, dict(bear7(x, hip), **({} if f > 0 else dict(mood='grim')), wind=.2 + 1.5 * bump(q, CATCH7, 1, 3)), T, 4)
    with big(c) as p:
        f >= 0 and FX.chunks(p, V, x, 2, f, 16, 51, .9, 4.6, SQ7[:3], 0.); 0 <= f < .25 and FX.star(p, *V.at((x, 92)), 60 * V.s, f / .25, AIR7, 7, 9); 0 <= f < 1.4 and [p.dot(*V.at((x - 120 + 210 * g, max(0, 84 + 60 * h - 200 * (f - .5 * e) ** 2 * (f > .5 * e))), -4), 1.2 * V.s, CLOUD7[2], .9 * (f > .5 * e) * (84 + 60 * h > 200 * (f - .5 * e) ** 2)) for g, h, e in R_(8).uniform(0, 1, (26, 3))]
    big_hit('echo', f, *V.at((x, 92)), .9)
# ---- 8: "Fight me!" "I'm busy."
S93 = .55; S94 = round(S93 + d_(93) + .35, 2); E94 = S94 + d_(94)   # the real voices set the times
def fg_busy(c, u, q, T):
    x = under7(70, (-232, 88), 88.); V = aim(x + 60, 72, 1.58 + .05 * u, 138); shake(.6); place7(c, V, T, 5, 2.4, tow=0); tr = .5 * np.sin(T * 23); xa = lerp(96, 30, sm_(0, .5, q)); w = {a: b for a, b in walk((96 - xa) / 50, 'aldric').items() if a in ('hip', 'nf', 'ff')} if q < .5 else dict(hip=(0, 41), nf=(-14, 0), ff=(15, 0))
    t = talk_(93, T); K = sq([(0, dict(nh=(18, 54), fh=(-10, 44), ang=60, lean=6)), (.5, dict(nh=(10, 50), ang=40)), (.7, dict(nh=(33, 68), fh=(16, 88), ang=18, lean=12, head=-4), 1), (S94, dict(nh=(30, 62), ang=10, fh=(8, 60))), (E94 - .1, {}), (E94 + .4, dict(nh=(19, 46), ang=-20, fh=(-8, 44), lean=2, head=4)), (9, {})], q)
    al(c, V, xa, -1, {**K, **w, **(dict(prop=None, nh=tuple(lerp(v2(10, 50), v2(-4, 88), ease(q / .2)))) if q < .2 else dict(nh=tuple(lerp(v2(-4, 88), v2(18, 84), ease((q - .2) / .25))), ang=150 - 110 * ease((q - .2) / .25)) if q < .45 else {}), 'mood': ('yell7' if t else 'hate') if q < E94 else 'unsure', 'look': (.9, .1) if q < E94 else (.7, .9)}, T, 6)
    tow_(c, V, T, 70 + .25 * np.sin(T * 9), (-232, 86 + tr), 3 * np.sin(T * 4)); busy = S94 - .25 < q; dn(c, V, x, 1, dict(bear7(x, 31 + tr), mood='heave' if not busy else 'dry7_t' if talk_(94, T) else 'dry7', look=(.4, .9) if not busy else (.9, .0), head=-8 if not busy else 3, yaw=0, blink=S94 - .32 < q < S94 - .2), T, 4)
    with big(c) as p: [p.dot(*V.at((x - 40 + 90 * g, 96 - 96 * ((T * .9 + h) % 1)), -4), 1.1 * V.s, CLOUD7[2], .8) for g, h in R_(4).uniform(0, 1, (9, 2))]
# ---- 9: he sets it down, softly. One hand stays on it until it stands; the rest of him has a fight to avoid
TOUCH7, CUTA, CUTB = 2., 2.5, 3.
def fg_set(c, u, q, T):
    a = sm_(.1, TOUCH7, q); foot = (-232., 86 * (1 - sm_(.1, 1.5, q))); th = 70 * (1 - a) + 2.2 * np.sin(5.5 * (q - TOUCH7)) * np.exp(-1.0 * max(0, q - TOUCH7)) * (q > TOUCH7); hy = lerp(88, 74, a); x = under7(th, foot, hy) + 24 * a; f = q - TOUCH7
    KA = [(0, dict(x=64, hip=(0, 41), lean=3, nf=(-14, 0), ff=(15, 0), nh=(18, 48), fh=(-8, 44), ang=-10, mood='unsure', look=(.7, .9))), (1.3, {}), (1.6, dict(x=10, mood='hate', look=(.9, 0), lean=12)), (2.15, dict(x=-82, nh=(-14, 74), fh=(-6, 66), ang=168, hip=(-6, 38), twist=-.9, mood='yell7')), (2.36, {}), (CUTA, dict(x=-94, hip=(8, 37), lean=18, nh=(31, 76), fh=(22, 66), ang=6, twist=.9), 1), (2.62, dict(nh=(10, 90), fh=(4, 84), ang=92)), (2.86, dict(x=-76, hip=(-7, 34), lean=8, nh=(-10, 34), fh=(-6, 38), ang=-4, twist=-.7)), (CUTB, dict(x=-88, hip=(9, 31), lean=30, nh=(38, 28), fh=(28, 30), ang=-4, twist=.8), 1), (3.18, dict(nh=(8, 44), fh=(0, 40), ang=-62)), (3.6, dict(hip=(0, 38), lean=10, mood='hate')), (9, {})]
    KD = [(0, dict(hip=(0, 31), lean=5, nf=(-15, 0), ff=(16, 0), head=-8, fh=(-12, 85), mood='heave', look=(.5, .9), twist=0., h=0)), (1., dict(hip=(0, 40), lean=8, fh=(-4, 88))), (TOUCH7, dict(hip=(-2, 42), lean=14, fh=(18, 64), mood='still', look=(.8, .3), head=0)), (2.3, dict(look=(.9, .6))), (2.38, dict(look=(-.9, .2), fh=(-8, 44), lean=4)), (CUTA, dict(hip=(4, 21), lean=16, nf=(-12, 1), ff=(17, 0), fh=(-16, 30), head=-12), 1), (2.74, {}), (CUTB - .02, dict(h=34, hip=(2, 43), lean=18, nf=(-9, 14), ff=(10, 18), fh=(-20, 60)), 1), (3.18, {}), (3.4, dict(h=0, hip=(0, 41), lean=6, nf=(-10, 0), ff=(12, 0), fh=(-6, 44), head=0)), (3.7, dict(look=(.8, .5), mood='calm')), (9, {})]
    V = aim(lerp(-96, -140, sm_(.4, 2., q)), lerp(88, 70, sm_(.8, 2.1, q)), lerp(1., 1.42, sm_(.8, 2.1, q)), 140); shake(.6 * (q < 2) + 1.6 * bump(q, TOUCH7, 1) + 1.5 * bump(q, CUTA, 1) + 1.5 * bump(q, CUTB, 1)); place7(c, V, T, 5, 1. * sm_(1.5, 2.1, q), tow=0); pillar_(c, V)
    d = sq(KD, q); d['nh'] = (x - under7(th, foot, hy) - 2 if q > .3 else 13, hy - d.get('h', 0)); aa = sq(KA, q)
    tow_(c, V, T, th, foot, 5 * np.sin(4 * q) * np.exp(-.5 * q))
    0 < q < 1.9 and d.update({b: z for b, z in RUN7(-(x + 94)).items() if b != 'hip'}); ax = aa.pop('x'); w = {b: z for b, z in walk((64 - ax) / 50, 'aldric').items() if b in ('hip', 'nf', 'ff')} if 1.3 < q < 2.15 else {}
    al(c, V, ax, -1, {**aa, **w}, T, 8); swing(c, V, KA, q); dn(c, V, x, -1, dict(d, wind=.15 + bump(q, CUTA, .9) + bump(q, CUTB, .9)), T, 4, -2)
    with big(c) as p: 0 < f < .7 and [dust(p, V, -232 + 44 * s_, 20, f / .7, 3, .4 * s_, n=5) for s_ in (-1, 1)]; 0 < q - 3.4 < .4 and dust(p, V, x, 16, (q - 3.4) / .4, 3, n=5)
# ---- a seal burns, and somebody knocks. Twice tonight
KNOCK71, KNOCK72 = 1.5, 1.
def seal7(c, T, q, n, kn, V, body, at, **k):
    b = np.clip((q - .1) / (kn - .22), 0, 1); f = q - kn; shake(3.5 * bump(q, kn, 1, 6)); place7(c, V, T, 0, 9, **k); dark(c, .25 + .2 * (f > 0) * np.exp(-max(0, f) * 3)); j = (0, 1.3 * np.exp(-max(0, f) * 9) * np.sin(max(0, f) * 60) * (f >= 0)); body(n if b < .8 else n - 1, j[1]); X, Y = V.at(at)
    with big(c) as p: .02 < b < 1 and flame_(p, X, Y, b, T); OA.ash(p, [(X + 60 * (a - .5) + 20 * np.sin(T * 5 + 9 * a), Y - (q - .2 - .5 * d) * 150 * (.5 + e), 1 - (q - .2 - .5 * d) * 1.1) for a, d, e in R_(5).uniform(0, 1, (40, 3)) if q > .2 + .5 * d])
def fg_seal1(c, u, q, T): V = aim(2, 69, 5.2 + .5 * u, 130); seal7(c, T, q, 4, KNOCK71, V, lambda n, j: dn(c, V, j * .4, 1, dict(P(), yaw=180, hip=(0, 45), nf=(9, 0), ff=(-9, 0), nh=(-15, 42), fh=(10, 42), wind=.1 + .6 * (q < KNOCK71)), T, n), SPOT7(3), tow=2)
SPOT7 = lambda i: (2 + .454 * (SEALP(i) - 50) * .7 + (3.2 if i % 2 else -3.2), 61 + .89 * (SEALP(i) - 50) * .7)
# ---- 9b: then with the shoulder, like a bull. Two furrows, and they end one hand before a child
RAM7, STOP7, LET7, FALL7 = 1., 2.5, 1., 1.5; GIRL = -142.
def slide7(q): return 30 - 120 * (1 - (1 - min(1, max(0, (q - RAM7) / (STOP7 - RAM7)))) ** 2)   # where Dain is while he is pushed
def brace7(k=1., T=0.): return dict(hip=(-3, 33 + .5 * np.sin(T * 25) * k), lean=25, head=-14, nf=(13, 0), ff=(-27, 0), nh=(30, 63), fh=(27, 52), mood='grim', look=(.9, .1), twist=0.)
def bull7(s, T): a = 2 * np.pi * s / 46; return dict(hip=(0, 33 + 1.5 * np.sin(2 * a)), lean=46, bend=6, head=-26, nf=(-8 + 21 * np.cos(a), max(0, 9 * np.sin(a))), ff=(-8 - 21 * np.cos(a), max(0, -9 * np.sin(a))), nh=(13, 40), fh=(-15, 47), mood='yell7', look=(.9, .1), prop=None)
def child7(c, V, T, x, g=.9, d=1, **k):
    with greyed(c, g): SR.body(c, V, T, 'girl', x, 4, d, 'hold', NIGHT7, i=2, **{'mood': 'scared', **k})
def furrow(p, V, x0, x1):   # his heels plough the floor
    if x0 - x1 < 4: return
    j = R_(5).uniform(0, 1, (24, 3))
    for z in (-7, 7):
        X = np.linspace(x0, x1, 12); p.fill(p.path([V.at((x, 0), z + 3.4 * min(1, (x0 - x) / 20)) for x in X] + [V.at((x, 0), z - 3.4 * min(1, (x0 - x) / 20)) for x in X[::-1]], 0), SQ7[0]); [p.part(p.path([V.at((x0 - 118 * a + e, h), z + 5 * s) for e, h in ((-4 - 3 * b, 0), (-2, 4 + 5 * w), (3 + 2 * b, 3 + 3 * w), (5, 0))], 0), SQ7, 1., .5) for i, (a, b, w) in enumerate(j) for s in [1 if i % 2 else -1] if x0 - 118 * a > x1 + 8 and (i % 4 < 2) == (z > 0)]
def fg_ram(c, u, q, T):
    x = slide7(q); f = q - RAM7; m = np.exp(-2.2 * max(0, f)) * (f >= 0); xa = lerp(190, 30 + 60, (q / RAM7) ** 1.3) if f < 0 else x + 60; V = aim(x + 18 - 16 * sm_(RAM7, STOP7, q), 62, 1.42, 140); shake(1 + 8 * bump(q, RAM7, 1, 5) + 3 * m); place7(c, V, T, 5, 1.4, tow=2)
    with big(c) as p: furrow(p, V, 16, x - 14)
    child7(c, V, T, GIRL, head=-4, look=(.8, .5)); w = dict(WAIT7, look=(.9, .1), mood='still'); d = sq([(0, w), (.6, {}), (.92, brace7()), (RAM7, {}), (1.08, dict(hip=(-9, 31), lean=8)), (1.4, brace7()), (9, {})], q)
    dn(c, V, x, 1, dict(d, hip=(d['hip'][0], d['hip'][1] + .5 * np.sin(T * 25) * (f > 0)), mood='grim' if q > .6 else 'still', wind=.2 + 1.3 * m), T, 3); al(c, V, xa, -1, bull7(190 - xa if f < 0 else 100 + 90 * f - 14 * f * f, T), T, 7)
    with big(c) as p:
        0 <= f < .26 and FX.star(p, *V.at((x + 32, 62)), 44 * V.s, f / .26, GOLDF, 6, 8); [0 < (g := (q - t0) / .45) < 1 and dust(p, V, slide7(t0) - 18, 15 + 16 * np.exp(-1.4 * (t0 - RAM7)), g, i, .6, n=6) for i, t0 in enumerate(np.arange(RAM7 + .05, STOP7, .16))]; 0 < f < 1.5 and FX.sparks(p, *V.at((x - 20, 2)), 40 * V.s, (f * 2.5) % 1, 7, int(f * 2.5), 150, 40, cols=CLOUD7)
    big_hit('focus', f, *V.at((x + 32, 62)), .5)
def fg_nose(c, u, q, T):   # he does not look at Aldric. He looks whether she can still get away
    x = slide7(9); tr = .6 * np.sin(T * 27); V = aim(-78, 76, 2.75 + .1 * ease(u), 132); shake(1.); place7(c, V, T, 5, 5, tow=2); back = sm_(.3, .5, q) * (1 - sm_(1.5, 1.7, q)); g = sm_(1.35, 2.3, q); child7(c, V, T, GIRL - 70 * g * g, .9, 1 if q < 1.35 else -1, head=-8 if q < 1.35 else 2, look=(.9, .6), mood='scared' if q < .9 else 'oh_')
    dn(c, V, x, 1, dict(brace7(1, T), head=-14 + 16 * back, look=(lerp(.9, -1, back), lerp(.1, -.1, back)), mood='heave' if q < .3 else 'worry' if q < 1.6 else 'grim', blink=.3 < q < .38 or 1.1 < q < 1.2 or 1.52 < q < 1.6), T, 3); al(c, V, x + 60 + tr * .4, -1, dict(bull7(20 * q, T), nh=(16, 36)), T, 7)
def fg_let(c, u, q, T):   # now there is nobody. So he simply is not there any more
    x = slide7(9); f, g = q - LET7, q - FALL7; V = aim(lerp(-84, -126, sm_(.9, 1.6, q)), 62, 1.45, 140); shake(.8 * (f < 0) + 8 * bump(q, FALL7, 1, 5)); place7(c, V, T, 5, 1.4, tow=2)
    with big(c) as p: furrow(p, V, 16, x - 14)
    d = sq([(0, brace7()), (.88, {}), (LET7, dict(hip=(0, 42), lean=-4, nf=(8, 0), ff=(-9, 0), nh=(6, 52), fh=(-12, 48), yaw=50, mood='still'), 1), (1.3, dict(yaw=180, nh=(12, 46))), (1.7, dict(yaw=180)), (1.9, {}), (9, {})], q); s = ease(f / .2) if f > 0 else 0.
    if f < 0: a, xa = bull7(20 * q, T), x + 60
    elif g < 0: z = f / (FALL7 - LET7); xa = lerp(x + 60, -168, z); a = dict(hip=(0, 33 - 15 * z * z), lean=46 + 34 * z, head=-20, nf=(-22, 10 * np.sin(np.pi * z)), ff=(-26 + 30 * np.sin(np.pi * z), 4), nh=(34, 50 - 30 * z), fh=(30, 60 - 34 * z), mood='shock', prop=None)
    else: xa = -168 - 26 * (1 - np.exp(-5 * g)); a = dict(hip=(0, 10), lean=86, bend=0, head=-30, nf=(-41, 4), ff=(-43, 2), nh=(36, 5), fh=(40, 6), mood='pain' if g < .5 else 'hate', prop=None)
    F = lambda: al(c, V, xa, -1, a, T, lerp(7, -6, s)); D_ = lambda: dn(c, V, x + 10 * s, 1, dict(d, wind=.2 + 1.3 * bump(q, LET7, 1, 2.5)), T, 3, 3 + 9 * s); D_(); F()
    with big(c) as p: 0 < g < .8 and dust(p, V, xa - 22, 54, g / .8, 15, -.3, n=10); g >= 0 and FX.chunks(p, V, -200, 2, g, 8, 71, .6, 3.6, SQ7[:3], 0.)
# ---- 10: he wants him to fight. Behind Dain there are two children. So the blow goes up, over them, and it finds his own statue
SLASH7, BEND7, CUT7 = 1., 1.25, 1.5; KIDS = (-15., -41.); ANK = (150., 44.)
def kids(c, V, T, K, tone=NIGHT7, z=6.):
    for i, (w, x) in enumerate(zip(('gao', 'pim'), KIDS)): who(c, V, w, x, 1, dict({**P(), 'prop': None, 'blink': blink(T, i + 3), 'wind': .1, **K[i]}), T, z + 2 * i, tone, .3)
HUG = [dict(hip=(0, 22), lean=6, nf=(-9, 1), ff=(10, 0), nh=(-13, 34), fh=(-9, 28), head=-16, look=(.4, 1), mood='scared'), dict(hip=(0, 21), lean=14, nf=(-10, 1), ff=(8, 0), nh=(19, 34), fh=(17, 28), head=-20, look=(.6, 1), mood='scared')]
def wave7(p, V, m, ang, r, a=1.):   # a blow that flies on alone: a half moon of gold
    L = [(np.cos(e), np.sin(e)) for e in np.linspace(-1.25, 1.25, 13)]; R = A(ang); N = v2(-R[1], R[0]); o = [V.at(v2(*m) + (R * x + N * y) * r) for x, y in L]; i = [V.at(v2(*m) + (R * (x * .55 - .05) + N * y) * r) for x, y in L]; p.glow(*V.at(m), 2.2 * r * V.s, (255, 180, 70), .6 * a); p.fill(p.path(o + i[::-1], 1), GOLDF[1], a); i2 = [v2(*x) * .6 + v2(*y) * .4 for x, y in zip(o, i)]; p.fill(p.path(o + i2[::-1], 1), GOLDF[3], a)
def fg_wave(c, u, q, T):
    KA = [(0, dict(x=-196, hip=(-2, 41), lean=0, nf=(-14, 0), ff=(15, 0), nh=(-5, 88), fh=(8, 50), ang=160, twist=0., mood='hate')), (.5, dict(hip=(-9, 35), lean=-14, nh=(-18, 66), fh=(-12, 60), ang=186, twist=-1., mood='yell7')), (.84, dict(hip=(-10, 34))), (SLASH7, dict(x=-184, hip=(10, 35), lean=26, nh=(36, 62), fh=(26, 56), ang=-8, twist=1., nf=(-22, 0), ff=(20, 0)), 1), (1.2, dict(nh=(22, 52), ang=-44)), (1.9, dict(hip=(0, 41), lean=2, nh=(18, 50), fh=(-8, 44), ang=30, mood='sneer')), (9, {})]
    KD = [(0, dict(WAIT7, x=-74, hip=(0, 43), nf=(-11, 0), ff=(12, 0), mood='grim', look=(.9, .2))), (.5, dict(look=(-.8, -.3))), (.8, dict(look=(.9, .1), hip=(-4, 39), nh=(4, 40), fh=(-6, 44), twist=-.4)), (1.12, {}), (BEND7, dict(hip=(5, 38), lean=6, nh=(30, 72), fh=(20, 58), twist=.5), 1), (1.38, dict(nh=(6, 104), fh=(4, 92), lean=-12, hip=(0, 43), head=-10, look=(.2, 1))), (1.9, dict(nh=(-4, 96), fh=(-8, 70))), (2.1, dict(yaw=0, look=(-.9, .9), mood='shock', nh=(0, 74), fh=(-10, 56))), (9, {})]
    k = sm_(1.2, 1.7, q); V = aim(lerp(-92, -12, k), lerp(70, 92, k), lerp(1.24, 1.02, k), 140); shake(3 * bump(q, SLASH7, 1) + 4 * bump(q, BEND7, 1) + 7 * bump(q, CUT7, 1)); f = q - CUT7; place7(c, V, T, 5, tow=2, statue_=dict(x=150, y=34, rot=2.5 * sm_(CUT7 + .3, 2.5, q))); a, d = sq(KA, q), sq(KD, q)
    kids(c, V, T, HUG); al(c, V, a.pop('x'), 1, dict(a, **(dict(prop=None) if q < .15 else {})), T, 4); q > .3 and swing(c, V, [(t, {**p, 'dir': 1}, *r) for t, p, *r in KA], q, cols=GOLDF); dn(c, V, d.pop('x'), -1, dict(d, wind=.2 + 1.1 * bump(q, BEND7, 1, 3)), T, 3)
    with big(c) as p:
        if SLASH7 <= q < BEND7: z = (q - SLASH7) / .25; wave7(p, V, (lerp(-140, -112, z), 60), 0, 24 + 10 * z)
        elif BEND7 <= q < CUT7: z = (q - BEND7) / .25; wave7(p, V, (lerp(-106, 130, z), 70 + 4 * 62 * z * (1 - z) * 1. - 14 * z), 70 - 130 * z, 34 - 8 * z)
        0 <= q - BEND7 < .2 and FX.star(p, *V.at((-106, 72)), 34 * V.s, (q - BEND7) / .2, AIR7, 5, 8)
        if f >= 0: X, Y = V.at(ANK, 100); f < .3 and FX.star(p, X, Y, 52 * V.s, f / .3, GOLDF, 9, 10); FX.sparks(p, X, Y, 90 * V.s, f / .7, 20, 4, cols=GOLDF); p.fill(p.tube([(X - 26 * V.s, Y + 3 * V.s), (X, Y - 1), (X + 30 * V.s, Y - 5 * V.s)], (.3, 2.4 * V.s * (.7 + .3 * np.exp(-3 * f)), .3)), GOLDF[3]); p.glow(X, Y, 40 * V.s, (255, 170, 60), .7)
# ---- 11: gold falls very slowly, and then it does not
def stat_at(k): return lerp(150, 62, k), lerp(34, 101, k), lerp(104, 0, ease(min(1, k * 1.4)))   # k 0 standing .. 1 across his back
def fg_tip(c, u, q, T):
    k = ease(q / 2.) ** 2.1 * .74; x, y, z = stat_at(k); V = aim(lerp(22, 4, ease(u)), 74, 1.28, 146); shake(1 + 3 * u); place7(c, V, T, 5, 1., tow=2, statue_=None); dark(c, .25 * u)
    with big(c) as p: X, Y = V.at((-30, 0), 10); p.fill(p.path([(X + (40 + 130 * u) * V.s * np.cos(a), Y + (8 + 16 * u) * V.s * np.sin(a)) for a in np.linspace(0, 6.28, 25)[:-1]], 1), (8, 8, 34), .3 + .35 * u)
    statue7(c, V, T, x, y, 2.5 + 87 * k, z); K = [dict(HUG[0]), dict(HUG[1])]; kids(c, V, T, K)
    if q > 1.5: g = (q - 1.5) / .5; dn(c, V, lerp(150, 30, g), -1, dict(RUN7(120 * g * .8), lean=34, head=-16, nh=(20, 60), fh=(-18, 46), mood='grim', look=(.8, .8), wind=1.4), T, 3)
    with big(c) as p: [p.dot(*V.at((130 - 160 * g * k, 60 + 150 * k * g - 120 * ((T + h) % 1) ** 2), 40), 1.5 * V.s, GOLDF[2], .9) for g, h in R_(3).uniform(0, 1, (18, 2))]
# ---- 12: with his back
BACK7 = .5
def bow7(h): return dict(hip=(-4, h), lean=47, bend=12, head=-34, nf=(-17, 0), ff=(16, 0), nh=(33, h + 38), fh=(-13, h + 41), mood='heave', look=(.8, .2), blink=0)   # bent at x = 0, face to the right, both hands up on it
def lying(c, V, T, h, r=0.): statue7(c, V, T, 62 + 2 * r, h + 71, 90 + r, 0)
def straw7(c, V, T, x=27.):   # one straw stands up out of the broken floor
    with world(c, V, x, -8) as p: b = .8 * np.sin(T * 2.2); p.fill(p.tube([(0, -1), (.6, 7), (1.6 + b, 14)], (1.1, .9, .2)), (70, 44, 20)); p.fill(p.tube([(0, 0), (.6, 7), (1.5 + b, 13)], (.7, .6, .1)), (246, 206, 110))
def fg_back(c, u, q, T):
    f = q - BACK7; h = sq([(0, dict(hip=(0, 38))), (BACK7, {}), (.72, dict(hip=(0, 20))), (1., dict(hip=(0, 23))), (1.5, dict(hip=(0, 21))), (3., dict(hip=(0, 30))), (9, {})], q)['hip'][1]; V = aim(-16, 66, 1.3 + .22 * ease(max(0, q - .8) / 2.4), 138); shake(13 * bump(q, BACK7, 1, 4.5) + .7); place7(c, V, T, 5, 1.2 * sm_(.8, 1.6, q), tow=2, statue_=None)
    with big(c) as p: X, Y = V.at((-30, 0), 10); p.fill(p.path([(X + 180 * V.s * np.cos(a), Y + 24 * V.s * np.sin(a)) for a in np.linspace(0, 6.28, 25)[:-1]], 1), (8, 8, 34), .6); f >= 0 and (RB.crater(p, V, 0, f, HOLES[5][1], HOLES[5][2], 0, 0, .3, SQ7), f < .9 and dust(p, V, 0, 70, f / .9, 12, n=14))
    kids(c, V, T, HUG if q < 2 else [dict(HUG[0], mood='oh_'), dict(HUG[1], mood='oh_')]); dn(c, V, 0, 1, dict(bow7(h), wind=.15 + 1.2 * bump(q, BACK7, 1, 3)), T, 3)
    if f < 0: k = .74 + .26 * (q / BACK7) ** 1.5; x, y, z = stat_at(k); statue7(c, V, T, x, y + 30 * (1 - q / BACK7), 2.5 + 87.5 * k, 0)
    else: lying(c, V, T, h, 1.5 * np.exp(-5 * f) * np.sin(20 * f) + .3 * np.sin(T * 8))
    with big(c) as p: f >= 0 and FX.chunks(p, V, 4, 2, f, 12, 61, .8, 4.2, SQ7[:3], 0.); 0 <= f < .26 and FX.star(p, *V.at((4, 92)), 64 * V.s, f / .26, GOLDF, 12, 12); 0 <= f < 1.2 and FX.sparks(p, *V.at((0, 84)), 120 * V.s, f / 1.2, 22, 9, cols=GOLDF, g=.9)
    big_hit('ink', f, *V.at((0, 80)), .6)
def fg_seal2(c, u, q, T):   # so near that there is only his coat, the broom, and the gold over it
    K_ = 3.7 + .3 * u; r = np.radians(24); at = v2(4.5 * -1, SEALP(2) - 5); o = v2(240, 128) + K_ * v2(-(at[0] * np.cos(r) - at[1] * np.sin(r)), at[0] * np.sin(r) + at[1] * np.cos(r)); V = View(0, 0, 1)
    def body(n, j):
        with big(c) as p: p.part(p.path([(60, 300), (96, 120), (190, 40), (330, 34), (420, 130), (440, 300)], 1), 'coat', 16, 3); [p.stroke([(150 + 90 * i, 300), (165 + 74 * i, 190), (200 + 46 * i, 90)], 1.6, M['coat'][0], .7) for i in range(3)]; p.part(p.path([(-20, -20), (500, -20), (500, 26), (330, 46), (180, 40), (-20, 20)], 1), ((96, 50, 20), (196, 124, 40), (246, 190, 80), (255, 236, 160)), 9, 2); p.glow(240, 10, 200, (255, 180, 70), .35)
        OA.upright(c, *o, K_, broom, 24 + 1.5 * j, t=T, seals=n, w=.05)
    old, V.at = V.at, lambda p, z=0: p if p == (240, 128) else View.at(V, p, z); seal7(c, T, q, 3, KNOCK72, V, body, (240, 128), tow=2, statue_=None)
# ---- 13: and this time everybody sees it
def fg_eyes(c, u, q, T):
    V = aim(lerp(-6, 6, ease(u)), 86, 3.3, 126); place7(c, V, T, 0, 7, statue_=None, tow=2); dark(c, .35)
    for i, (w, x, z, t0) in enumerate((('weaver', -48, 22, .9), ('clerk', 48, 24, 1.1), ('gran', -18, 4, .2), ('mason', 20, 2, .5))):
        k = sm_(t0, t0 + .35, q)
        with greyed(c, .95 - .25 * k): SR.body(c, V, T, w, x, z, 1, 'hear', NIGHT7, i=i, head=lerp(14, -6, k), look=(lerp(.1, .9, k), lerp(-.9, .15, k)), mood='tired' if k < .5 else 'oh_')
    with big(c) as p: p.glow(440, 60, 200, (255, 190, 90), .35 * sm_(.2, 1.2, q)); bokeh(p, T, 0, (255, 200, 110), 24, .5)
# ---- 14: as jubilee.py takes it over
def fg_last(c, u, q, T):
    V = aim(14, 76, 1.40 + .05 * ease(u), 138); shake(.7); place7(c, V, T, 6, 1.4, tow=2, statue_=None); kids(c, V, T, HUG); straw7(c, V, T); dn(c, V, 0, 1, dict(bow7(30 + .5 * np.sin(T * 21))), T, 2); lying(c, V, T, 30 + .5 * np.sin(T * 21), .2 * np.sin(T * 8))
    K = [(0, dict(x=150, hip=(0, 41), lean=6, nh=(18, 50), fh=(-8, 44), ang=-58, mood='hate', nf=(-14, 0), ff=(15, 0))), (1., dict(x=90)), (1.6, dict(nh=(4, 84), fh=(0, 78), ang=116, lean=-4)), (2.2, dict(nh=(0, 98), fh=(-5, 92), ang=124, hip=(-4, 40), lean=-9, mood='yell7')), (9, {})]; a = sq(K, q); x = a.pop('x'); q < 1 and a.update({b: z for b, z in walk((150 - x) / 50, 'aldric').items() if b in ('hip', 'nf', 'ff')}); al(c, V, x, -1, a, T, -8)
HOLES += [(-94., 96., 11, 0.), (0., 90., 13, 0.)]
SHOTS_ = [('fg_leap', 2.5, fg_leap), ('fg_sweep', 3.5, fg_sweep), ('fg_wrist', 3.5, fg_wrist), ('fg_pillar', 3.5, fg_pillar), ('be_crawl', 6.5, be_crawl), ('fg_tower', 3.5, fg_tower), ('fg_run', 1.5, fg_run), ('fg_catch', 3.5, fg_catch), ('fg_busy', round(np.ceil((E94 + .7) / B7) * B7, 2), fg_busy), ('fg_set', 4., fg_set), ('fg_seal1', 2.5, fg_seal1), ('fg_ram', 3., fg_ram), ('fg_nose', 2.5, fg_nose), ('fg_let', 2.5, fg_let), ('be_crack', 5., be_crack), ('fg_wave', 2.5, fg_wave), ('fg_tip', 2., fg_tip), ('fg_back', 3.5, fg_back), ('fg_seal2', 2., fg_seal2), ('fg_eyes', 3., fg_eyes), ('be_sleeve', round(np.ceil((S95 + d_(95) + 3.4) / B7) * B7, 2), be_sleeve), ('fg_last', 3., fg_last)]
SAY_ = [('fg_busy', S93, 93), ('fg_busy', S94, 94), ('be_sleeve', S95, 95)]
def _c(n, *L): return [(n, round(a, 2), w) for a, w in L]
CUES_ = [*_c('fg_leap', (0., 'MUSIC: fight drums, 120 beats a minute, one beat .5 s, every blow lies on a beat or half beat; they stop only for the two knocks and while we are under the ground'), (.62, 'he jumps from wood: planks crack'), (LEAP7 - .08, 'all sound away'), (LEAP7, 'BLOW: a sword and a heavy man into stone, deep, wide, gravel after it')),
         *_c('fg_sweep', (SW1, 'blade across: long low whoosh, nothing is hit'), (SW2, 'blade back: higher, shorter whoosh'), (SW3, 'thrust: one hiss, cloth jumps over it'), (2.44, 'two boots land softly'), (TURN7, 'the back of a hand on flat steel: TING, clear; the sword goes into the floor: short crunch')),
         *_c('fg_wrist', *[(z, 'thrust into air, quick, each one a little higher') for z in STAB7], (1.35, 'nothing for a moment: people breathe behind him, grey cloth rustles'), (TAKE7, 'a hand closes round an iron glove: dry clap'), (1.95, 'both turn: cape and coat like two flags'), (AWAY7, 'BLOW: armour into the ground, like a cupboard full of pans, stones roll')),
         *_c('fg_pillar', (0., 'stone grinds on stone, he lifts'), (HURL7, 'the pillar flies, deep hum coming nearer'), (PALM7, 'one open hand on marble: round dry slap, and the hum begins to turn'), (1.9, 'it turns over us, whup whup whup, slower each time'), (LAND7, 'BLOW: it stands. One dull stamp, dust, then it rocks twice and is quiet')),
         *_c('be_crawl', (0., 'above goes dull: the fight only as thuds through rock; a candle, knees and one hand on stone, dust falls'), (4.2, 'her hand on the wall; very soft, as if remembered: knock, knock, knoock')),
         *_c('fg_tower', (.1, 'stone groans, mortar trickles, the bell trembles'), (RIP7, 'BLOW: a tower is torn out like a tooth'), (1.95, 'he has it over his head, the bell swings once without a tone'), (HEAVE7, 'he throws it: huge slow whoosh, going up')),
         *_c('fg_run', (0., 'quick boots, drums double'), (.3, 'from above a hum that gets deeper and deeper'), (1.1, 'he slides: gravel')),
         *_c('fg_catch', (CATCH7 - .08, 'all sound away'), (CATCH7, 'BLOW: a house falls into two hands. Very deep, dull, no ring; the floor breaks under him in three cracks'), (BELL7, 'THE BELL, once, big, right over his head; it rings on into the next shot'), (1.9, 'dust and small stones trickle')),
         *_c('fg_busy', (0., 'the bell dies away, stone creaks; iron boots come nearer'), (S93 + .15, 'a sword is pointed, small metal sound'), (E94 + .1, 'the sword sinks, he does not know what to do')),
         *_c('fg_set', (.2, 'stone slides slowly through two hands'), (TOUCH7, 'the tower stands: one soft thump, like a door closed at night'), (CUTA, 'whoosh over him'), (CUTB, 'whoosh under him'), (3.4, 'boots land; a hand pats the wall twice')),
         *_c('fg_seal1', (.1, 'everything outside as if behind a door; paper burns, dry'), (KNOCK71 - .15, 'all sound away'), (KNOCK71, 'ONE KNOCK on wood from the inside, very deep, nearer than last time')),
         *_c('fg_ram', (0., 'iron boots, faster and faster, drums with them'), (RAM7, 'BLOW: a shoulder against two hands, like a gate that is rammed'), (RAM7 + .1, 'heels plough stone: long rough scraping, slower and slower'), (STOP7, 'it stops. A pebble rolls on')),
         *_c('fg_nose', (0., 'iron creaks, everything else low'), (1.35, 'small shoes run away')),
         *_c('fg_let', (LET7, 'cloth: he is gone'), (FALL7, 'BLOW: armour slides on its belly over stone, scraping, a helmet-like clonk at the end')),
         *_c('be_crack', (0., 'gold roars out of the rock like wind out of a stove'), (THROWN7, 'it throws her back: a soft heavy push, no metal'), (THROWN7 + .55, 'she lands on dust'), (3.3, 'only the roaring, and she looks at it')),
         *_c('fg_wave', (.5, 'he draws back, the air is pulled along, rising tone'), (SLASH7, 'the blow leaves the blade: bright tearing whoosh'), (BEND7, 'two open hands bend it upwards: a tone that slides up'), (CUT7, 'BLOW: through gold, like a wire through clay, then one clear high ping'), (2., 'nothing. Then gold creaks')),
         *_c('fg_tip', (0., 'a long metal groan, getting deeper'), (1.5, 'boots, very fast'), (1.9, 'air is pressed away')),
         *_c('fg_back', (BACK7 - .08, 'all sound away'), (BACK7, 'BLOW: a gong that somebody holds tight: gold on a back, short, thick'), (.8, 'floor cracks, gold splinters fall like coins'), (2.2, 'he pushes up: gold creaks')),
         *_c('fg_seal2', (.1, 'paper burns'), (KNOCK72 - .15, 'all sound away'), (KNOCK72, 'ONE KNOCK, the same, and after it the wood goes on creaking')),
         *_c('fg_eyes', (.2, 'no drums. Cloth: one head comes up, then others'), (1.3, 'a murmur begins, forty people, still small')),
         *_c('be_sleeve', (0., 'the gold roars'), (.9, 'a knot pulled tight with the teeth'), (1.7, 'the second knot'), (S95 + d_(95) + .5, 'a brush out of leather'), (S95 + d_(95) + .9, 'the brush on hot rock: soft hiss, a warm tone that stays and slowly grows')),
         *_c('fg_last', (0., 'gold creaks over him, iron boots'), (1.6, 'a sword goes up, slow, rising tone'), (2.6, 'the tone holds: the next part begins on it'))]
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; on_ = lambda x: abs(x / (B7 / 2) - round(x / (B7 / 2))) < 1e-6
    assert all(0 <= a < n_[n] for n, a, _ in CUES_) and {n for n, *_ in CUES_} == set(n_)   # every shot has its sounds, inside the shot
    assert all(a + d_(i) <= n_[n] for n, a, i in SAY_), 'a line is longer than its shot'
    assert all(map(on_, [*n_.values(), LEAP7, SW1, SW2, SW3, TURN7, *STAB7, TAKE7, AWAY7, HURL7, PALM7, LAND7, RIP7, HEAVE7, CATCH7, BELL7, TOUCH7, CUTA, CUTB, KNOCK71, KNOCK72, THROWN7, RAM7, STOP7, LET7, FALL7, SLASH7, BEND7, CUT7, BACK7])), 'every cut and every blow on a beat or half beat'
    t_ = 0.
    for n, l, _ in SHOTS_: print(f'{t_:6.2f} {n} {l}'); t_ += l
    print('ok', round(t_, 2), 's, below', sum(l for n, l in n_.items() if n[:2] == 'be'), 's,', len(CUES_), 'sounds')
