# The ladder: who stands between number 64 and number 1. Each of them is stronger than the last, fights in their own way, and teaches Tobin one thing he needs later.
# 50 the Ram (let it pass) . 32 the Magpies (two at once) . 16 the Tower (climb it) . 8 Dame Ember (the kink holds a chain) . 2 Sir Garrick (fast)        python3 enemies.py out.png = the sheet
from part3 import *
def spiral(s, r=8.): return [(s * (7 + 5 + r * (1 - i / 15.) * np.cos(2.6 - i * .46)), 7 + r * (1 - i / 15.) * np.sin(2.6 - i * .46)) for i in range(13)]
def ramhelm(p, w, t):   # an iron pot with two horns as thick as an arm
    HO = ((62, 40, 30), (150, 112, 76), (214, 178, 128), (250, 228, 184)); L = spiral(-1, 9.5); p.part(p.tube([(-2, 11)] + L[1:], tuple(np.linspace(4.4, .8, len(L)))), HO, 1.6, .8)
    q = p.path([(-9.8, -6), (-10.6, 6), (-7, 14), (1, 16.4), (8, 13.6), (11, 6), (11.4, -4), (6, -12.4), (-4, -12)], 1); p.part(q, 'iron', 3., 1.1); p.fill(p.path([(0, 1.8), (11, 3.2), (11, .4), (0, -.8)], 1), (14, 8, 22)); [p.dot(x, 1.4, .9, (255, 214, 120)) for x in (4, 8.6)]; p.part(p.path([(-3, 15), (6, 15.4), (5, 10.6), (-2, 10)], 1), 'iron', 1, .6); [p.stroke([(x, -4), (x + .6, -9)], .9, (14, 8, 22)) for x in (3, 5.6, 8.2)]
    L = [(a + 6, b - 1) for a, b in spiral(-1, 10.5)]; p.part(p.tube([(3, 12)] + L[1:], tuple(np.linspace(4.8, .9, len(L)))), HO, 1.8, .9); [p.stroke([(a - 2, b - 2), (a + 2, b + 2)], .5, HO[0], .7) for a, b in L[2:8]]
def wool(p, nk, U, sd, hc, hu, hs, hip, w, t, k, *_): [p.part(p.path([nk - U * (2 + 2 * abs(i) * .6) + sd * 5.2 * i + A(a) * 5.2 for a in range(0, 360, 45)], 1), 'cream', 1.6, .8) for i in (-2, 2, -1, 1, 0)]
def maskhelm(p, w, t):   # half white, half black, and a long thin beak
    AN.locks(p, [((-5, 7), (-22 - 4 * w, 4), 2.6, -2, 2.4), ((-5, 4), (-24 - 4 * w, -5), 2.6, -1.6, 2.6), ((-4, 10), (-17 - 3 * w, 12), 2.4, -1.4, 2)], 'raven', lambda k, z=0.: -w * k + .2 * k * np.sin(t * 3 + z))
    q = p.path([(-9.8, -4), (-10, 7), (-4, 14), (4, 13.6), (9.6, 7), (9.6, -4), (4, -11.8), (-4, -11)], 1); p.part(q, 'white', 3, 1.); p.clip(q); p.fill(p.path([(-14, 20), (16, 20), (16, 4), (4, 6.4), (-3, 1), (-14, -2)], 1), M['raven'][2]); p.c.restore(); p.stroke(q, .5, M['raven'][0]); p.part(p.path([(7, 2), (14, .4), (20, -4.6), (11, -4), (7, -5)], 0), 'must', 1, .5); p.fill(p.path([(3, 2.4), (8, 3), (7.6, -.4), (3.4, -1)], 1), (16, 10, 26)); p.dot(5.8, 1.2, .9, (160, 240, 255))
def hook9(p, t=0., w=0.):   # a wing of steel: the back is cut like feathers, one half black as the mask
    forged(p, [(4, 2), (16, 4.4), (25, 7.6), (33, 13), (39, 19.6), (43, 27)], [(4, -2.4), (16, -2.2), (27, .4), (36, 6.4), (41.4, 14.6), (43, 27)], 'steel', 'hook', 1., 0)
    [p.part(p.path([(x - 1.6, y), (x - 4.4, y + 5.4), (x + 1.6, y + 4.4), (x + 5, y + 2.8)], 0), 'raven', .6, .4, .8) for x, y in ((11.4, 2.2), (18, 3.8), (24.2, 6.), (29.6, 9.2))]
    wrap9(p, -8, 4, 1.5, 'raven', 'grey'); p.part(p.path([(3, 4.8), (6, 4.2), (6.4, 0), (6, -4.2), (1, -7.4), (-5.4, -6.6), (-8, -2.4), (-6.6, -2.2), (-4.6, -5), (.6, -5.4), (3, -3.4)], 1), 'gold', .7, .4); p.dot(-9.4, 0, 1.9, M['gold'][1]); p.dot(-9.4, 0, 1.2, M['sky'][2])
def towerhelm(p, w, t):   # a castle, with a door. Nobody has ever seen who lives there
    q = p.path([(-11, -12), (-11.4, 12), (-11.4, 18), (-6.6, 18), (-6.6, 14.6), (-2.4, 14.6), (-2.4, 18), (2.6, 18), (2.6, 14.6), (6.6, 14.6), (6.6, 18), (11.6, 18), (11.4, 12), (11, -12)], 0); p.part(q, 'tin', 4, 1.2); p.clip(q); [p.stroke([(-14, y), (14, y)], .5, M['tin'][0], .7, 0) for y in (9, 2, -5)]; p.fill(p.path([(0, 5.4), (11.6, 5.4), (11.6, 2.2), (0, 2.2)]), (14, 8, 22)); p.fill(p.path([(3, 4.6), (9.4, 4.6), (9.4, 3.2), (3, 3.2)]), (255, 190, 90)); [p.stroke([(x, -2), (x, -11)], .9, (14, 8, 22)) for x in (2, 5, 8)]; p.c.restore(); p.stroke([(-12, 11.4), (12, 11.4)], 1.3, M['gold'][1], 1, 0)
def slabs9(p, nk, U, sd, hc, hu, hs, hip, w, t, k, *_):   # its chest is a gate with bars
    g = lambda a, b: hip + sd * a + U * b; q = p.path([g(-9, 27), g(10, 27), g(10.6, 8), g(-8, 8)], 0); p.part(q, 'tin', 3.4, 1.2); p.clip(q); p.fill(p.path([g(-3, 24), g(7, 24), g(7, 8), g(-3, 8)], 0), (28, 24, 44)); [p.stroke([g(a, 25), g(a, 7)], .9, M['tin'][2], 1, 0) for a in (-1, 2, 5)]; [p.stroke([g(-4, b), g(8, b)], .8, M['tin'][2], 1, 0) for b in (20, 15, 11)]; p.c.restore(); p.stroke([g(-8.6, 6.6), g(0, 5.4), g(9.6, 6.6)], 2.2, M['leather'][0]); p.dot(*g(2, 6), 2.1, M['gold'][2])
def mace9(p, t=0., w=0.):
    p.part(p.tube([(-12, 0), (44, 0)], (1.5, 1.7)), 'wood', 1., .5); [p.part(p.path([v2(50, 0) + A(a - 12) * 9, v2(50, 0) + A(a) * 15, v2(50, 0) + A(a + 12) * 9], 0), 'tin', .6, .4) for a in range(0, 360, 45)]; p.part(p.path([v2(50, 0) + A(a) * 10.6 for a in range(0, 360, 30)], 1), 'tin', 3, 1.)
def lavaplate(p, nk, U, sd, hc, hu, hs, hip, w, t, k, *_):   # black plate with fire in its joints
    g = lambda a, b: hip + sd * a + U * b; q = p.path([g(-7.4, 25.6), g(4, 27), g(9.2, 21), g(7.6, 13), g(3, 8.4), g(-6, 9.6)], 1); p.part(q, 'night', 2.4, 1.1); p.clip(q); e = .7 + .3 * np.sin(t * 5); [p.stroke(z, .9, mx9((222, 70, 40), (255, 200, 90), e)) for z in ([g(-7, 20), g(-2, 18), g(1, 21), g(9, 17)], [g(-2, 18), g(0, 12), g(4, 9)])]; p.c.restore(); p.stroke([g(-6.4, 7.8), g(2, 6.4), g(7.8, 8)], 1.9, M['wine'][0]); p.dot(*g(3, 7), 1.7, M['ember'][2])
mx9 = lambda a, b, e: tuple(int(x + (y - x) * e) for x, y in zip(a, b))
def candle(p, w, t):   # a narrow ring of iron, and a small flame that has never gone out
    p.part(p.path([(-9.6, 5.4), (-9.8, 8.4), (-1, 11.4), (7, 10.6), (9.8, 7.4), (9.4, 5.4), (3, 8.4), (-4, 8)], 1), 'night', 1, .6); f = 1 + .14 * np.sin(t * 13); p.glow(4.4, 17, 9, (255, 150, 60), .5); p.part(p.path([(1.6, 10.6), (2.2, 16), (4.6 - w * 3, 21 * f), (6.4, 15.6), (7, 10.4)], 1), 'ember', .5, .4); p.dot(4.5, 13, 1.5, (255, 250, 220))
def rapier(p, t=0., w=0.):   # a needle with a basket of gold round the hand, and a rose where it begins
    forged(p, [(6, 1.5), (30, 1.15), (58, .7), (67, 0)], [(6, -1.5), (30, -1.15), (58, -.7), (67, 0)], 'steel', 'rapier', .6, 0); p.stroke([(8, 0), (28, 0)], .5, M['gold'][1], 1, 0)
    wrap9(p, -8, 4, 1.35, 'blush', 'pearl'); G_ = M['gold']
    for L in ([(5, 7.6), (8.4, 3), (8.4, -3), (4, -7.4), (-3, -7.8), (-8.4, -1.6)], [(6.6, 5), (5.4, -2), (.6, -5.4), (-5, -4.8), (-8.4, -1)], [(2, 7.), (6.4, 6.4), (9.4, 0), (6, -6.8)]): p.stroke(L, 1.9, G_[0]); p.stroke(L, 1.15, G_[2]); p.stroke([(a, b + .25) for a, b in L], .35, G_[3])
    p.part(p.tube([(3.4, -9.4), (4.4, 0), (3.4, 9.6)], (.9, 1.2, .9)), 'gold', .6, .4); [p.dot(3.4, y, 1.4, G_[1]) for y in (-9.8, 10)]; rose9(p, v2(5., 0), 2.5); p.part(p.path([(-7.6, 1.4), (-9.4, 2.2), (-11.6, 0), (-9.4, -2.2), (-7.6, -1.4)], 1), 'gold', .7, .5)
def rose9(p, o, r): import knights; knights.rose(p, o, r)
P_ = SR.person; W_ = lambda **k: dict(AN.WEAR['k_mason'], **k)
P_('ram', 'dark', SR.SHORT, SR.FRINGE, SR.BR_, (.94, 1.62, 1.74, 1.7, 1.34, 1.6, 1.34, .84, 0), W_(top='brick', skirt='nut', sl='skin', hem='cream', legs='nut', boot='iron', col='cream', cuff='iron', hand='skin', ln=14), 0); KIT['ram'] = dict(over=both(wool, on2(ramhelm)))
for n_, h_ in (('mag1', 1.10), ('mag2', .98)): P_(n_, 'raven', SR.SHORT, SR.FRINGE, SR.BL_, (h_, .80, .74, .68, .80, .70, .76, .76, 0), W_(top='raven', skirt='raven', sl='white', hem='white', legs='raven', boot='white', col='white', cuff='raven', hand='raven', ln=19), 0); AN.CLOAK[n_] = ('raven', 'white', 34, 9); KIT[n_] = dict(over=on2(maskhelm), hold=hook9)
P_('tower', 'grey', SR.SHORT, SR.FRINGE, SR.BR_, (2.5, 1.72, 1.64, 1.46, 1.26, 1.60, 1.44, .52, 0), W_(top='tin', skirt='tin', sl='tin', hem='gold', legs='tin', boot='tin', col='tin', cuff='tin', hand='tin', ln=17), 0); KIT['tower'] = dict(under=slabs9, over=both(plate1('tin', 1.15, 'gold'), on2(towerhelm)), hold=mace9)
P_('ember8', 'rust', [((-3, 5), (-15, -12), 3.8, 3.4, 4), ((-4, 3), (-17, -22), 4., 3.4, 5), ((-3, 2), (-11, -27), 3.8, -2., 5), ((-1, 8), (-14, 6), 3., 2., 2)], [((3, 9), (-6, 4), 2.6, 2., .6), ((-1, 8), (-7.6, -9), 2.3, 2., 1.4), ((5, 8.4), (9.6, -2), 1.9, -2., .6)], ('5a1a10', 'd06a24', 'ffd070'), (1.14, .92, .88, .84, .96, .86, .94, .72, .62), W_(top='night', skirt='wine', sl='night', hem='ember', legs='night', boot='night', col='wine', cuff='night', hand='night', ln=25), 1); AN.CLOAK['ember8'] = ('wine', 'ember', 40, 11); KIT['ember8'] = dict(under=lavaplate, over=on2(candle))
KIT['garrick2'] = dict(KIT['garrick'], hold=rapier); KIT['garrick_2'] = KIT['garrick2']
for m_ in (AN, SR):   # the same man with a rapier in his hand
    for v_ in list(vars(m_).values()): isinstance(v_, dict) and 'garrick' in v_ and v_.setdefault('garrick_2', v_['garrick'])
H9 = lambda who: AN.BUILD[who.split('_')[0]][0]
def hand9(x, d, who, nh): h = H9(who); return x + d * nh[0] * h, nh[1] * h
def whip(p, L, T, k=1., hot=1., up=1):   # a chain that burns
    L = [v2(*z) for z in L]; S = np.concatenate([[0], np.cumsum([np.hypot(*(b - a)) for a, b in zip(L, L[1:])])]); n = max(2, int(S[-1] / (4.6 * k))); Q = [v2(np.interp(s, S, [z[0] for z in L]), np.interp(s, S, [z[1] for z in L])) for s in np.linspace(0, S[-1], n)]
    for i, z in enumerate(Q):
        f = hot * i / n
        if f > .08 and i % 2 == 0: r = np.random.default_rng(i * 31 + int(T * 14)).uniform(0, 1, 3); h = (5 + 11 * r[0]) * k * (.5 + f); p.fill(p.path([z + v2(-3.4 * k, -1.5 * up * k), z + v2(-1.6 * k, up * h * .5), z + v2((r[1] - .5) * 5 * k, up * h), z + v2(2 * k, up * h * .4), z + v2(3.4 * k, -1.5 * up * k)], 1), (236, 92, 40), .9); p.fill(p.path([z + v2(-2 * k, -up * k), z + v2((r[1] - .5) * 3 * k, up * h * .6), z + v2(2 * k, -up * k)], 1), (255, 208, 92))
    i = 0
    for a, b in zip(Q, Q[1:]): i += 1; p.stroke([a, b], (3.4 if i % 2 else 2.2) * k, (40, 20, 34)); p.stroke([a, b], (1.9 if i % 2 else 1.) * k, (255, 196, 110) if i > n * .25 else (150, 140, 160))
    e = Q[-1]; p.glow(*e, 24 * k, (255, 150, 60), .6 * hot); p.part(p.path([e + A(a) * (5.4 if a % 60 else 8.4) * k for a in range(0, 360, 30)], 0), 'night', 1.2 * k, .8)
if __name__ == '__main__':
    s, c = K9_ = (lambda s: (s, s.getCanvas()))(skia.Surface(1920, 1080)); c.clear(C4((234, 224, 206))); c.drawRect(skia.Rect.MakeLTRB(0, 880, 1920, 1080), skia.Paint(Color=C4((206, 188, 166)))); k = 3.3; p = AN.Pen(c); V = View(0, 0, 1)
    import knights
    for X, who, q, n, l in ((190, 'ram', dict(lean=12, nh=(20, 50), fh=(-14, 46)), 'THE RAM', 'No. 50'), (480, 'mag1', dict(ang=40, nh=(18, 56)), 'THE MAGPIES', 'No. 32'), (640, 'mag2', dict(ang=150, nh=(-14, 66), lean=8), '', ''), (1010, 'tower', dict(ang=70, nh=(19, 50)), 'THE TOWER', 'No. 16'), (1410, 'ember8', dict(nh=(18, 50), mood='sure'), 'DAME EMBER', 'No. 8'), (1720, 'garrick2', dict(ang=30, nh=(20, 56), mood='proud_', head=-4), 'SIR GARRICK', 'No. 2')):
        b = who.replace('garrick2', 'garrick'); o = {**STAND, **{a: f for a, f in KIT[who].items() if a != 'hold'}, **q}; o.update(prop=1, hold=KIT[who].get('hold')) if 'ang' in q and KIT[who].get('hold') else None; M_ = M['skin']; M['skin'] = SR.WHO3[b][0]; AN.HOOD[0] = 0; AN.TONE[0] = AN.DAY; AN.figure(c, X, 884, k * (.72 if who == 'tower' else 1.1), b, o, 1, .4); M['skin'] = M_
        who == 'ember8' and (lambda g: whip(g, [(X + 75, 690), (X + 130, 800), (X + 60, 870), (X + 150, 905), (X + 190, 850)], .4, 3., up=-1))(AN.Pen(c, -1, 1)); PL.text(c, n, 'Bangers-Regular.ttf', 46, X, 980, (58, 34, 40)); PL.text(c, l, 'AlegreyaSans-ExtraBold.ttf', 27, X, 1022, (120, 84, 74))
    save(s, sys.argv[1])
