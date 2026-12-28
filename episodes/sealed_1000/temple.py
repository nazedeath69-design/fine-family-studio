# The temple and who lives there: Runa, Pim, Gao and his three friends, the yard by day and in every season, the broom in a hand, the bowls. Shared by the shots of part 4 (part4_anime.py).
#   python3 temple.py cast out.png | yards out.png
import inspect, sys
import places as PL
from part2_anime import *
import street as SR
from street import person, one_, on_, all_, SHORT, FRINGE, MESS, LONGB, PART_, BL_, BR_, GN_, G_, SUNNY, WHO3
import king as KI
M.update({k: tuple(hx(z) for z in v.split()) for k, v in dict(ink_='0c0e1c 1c2238 343e60 6474a4', clay_='3a1410 8c3c28 c86a44 f0a878', ochre='46280a a86a1c e6a63c ffdc8c', milk='4a3c34 b8a490 ece0cc fffaf0', jade='0c2a22 1c5c48 34946c 86d8a8', wasp='3a2c04 b8900c f8d02c fff29c', sky2='14304e 2c6c9c 5cacd8 b4e4fa',).items()})
AMB = ('4a2408', 'c07818', 'ffd880')
# ---- Runa: a knot of black hair held by two brushes, gold on her fingers and on her cheek, an apron full of pockets
def brushes(p, w, t):
    [(p.stroke([(-14.5, y0), (-1, y1)], 1.5, M['wood'][0]), p.stroke([(-14.5, y0), (-1, y1)], .9, M[m][2]), p.part(p.path([v2(-14.5, y0) + z for z in ((0, 1.1), (-4.4, .4 * s), (0, -1.1))], 1), 'gold', .6, .3)) for y0, y1, m, s in ((15.5, 8.4, 'red', 1), (4.4, 11, 'jade', -1))]
    p.part(p.path([v2(-8.6, 9.6) + A(a) * (5.2, 4.8) for a in range(0, 360, 40)], 1), 'ink_', 2.2, .8); p.folds(p.path([v2(-8.6, 9.6) + A(a) * (5.2, 4.8) for a in range(0, 360, 40)], 1), [[(-12, 11), (-9, 7), (-5, 8)], [(-11, 13), (-8, 11), (-5, 11.6)]], 'ink_', .7); [p.fill(p.path([(2.9 + e, -4.4), (3.7 + e, -3.9), (3.5 + e, -5.2)]), M['gold'][2]) for e in (-1.6, -.4)]
def apron(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh=None):
    g = lambda a, b: hip + sd * a + U * b
    if hip[1] < 34:   # she sits: the skirt lies over her knees and falls to her boots, the apron on her lap
        h = hip; q = p.path([h + z for z in ((-9, 3), (-3, 7), (8, 7.4), (18, 7), (24, 3.4), (26, -6), (25.4, -13), (17, -14.4), (13.6, -7), (9, -4.6), (-7, -5.6), (-10.6, -2))], 1); p.part(q, 'clay_', 2.6, .9); p.folds(q, [[h + (2, 5), h + (12, 2), h + (20, -1)], [h + (18, 3), h + (20, -5), h + (18.6, -12)], [h + (23, 0), h + (23.4, -6), h + (22.4, -12)]], 'clay_', 1.2); p.stroke([h + (17, -13.8), h + (21, -14.2), h + (25.2, -12.4)], 1.5, M['gold'][2])
        q = p.path([g(-2.4, 23), g(6.4, 23.6), g(8., 9), h + (19, 7), h + (22.6, 4), h + (23.4, -3), h + (14, -1), h + (3, 1.4), g(-3.6, 6)], 0); p.part(q, 'ochre', 2, .8); p.folds(q, [[h + (5, 6), h + (12, 4), h + (18, 1)]], 'ochre', 1.); p.stroke([g(-7, 7.6), g(-2, 6.4), g(8.8, 8)], 1.7, M['clay_'][0]); p.stroke([g(-7, 7.6), g(-2, 6.4), g(8.8, 8)], 1., M['clay_'][2]); return
    q = p.path([g(-2.4, 23), g(6.4, 23.6), g(8.6, 7), g(12, -15), g(9, -21.6), g(1.4, -22.4), g(-3.6, 5)], 0); p.part(q, 'ochre', 2, .8); p.folds(q, [[g(7, 4), g(6.4, -6), g(8, -14)], [g(.6, 5), g(2, -8), g(1.6, -18)]], 'ochre', 1.); p.stroke([g(-7, 7.6), g(-2, 6.4), g(8.8, 7)], 1.7, M['clay_'][0]); p.stroke([g(-7, 7.6), g(-2, 6.4), g(8.8, 7)], 1., M['clay_'][2])
    r = p.path([g(2, -3), g(9, -3), g(9.8, -11), g(2.4, -11.6)], 0); p.part(r, 'ochre', .9, .5, .8); [p.stroke([g(a, -4), g(a - .6, 2.6 + b)], .9, M['wood'][2 if b else 1]) or p.fill(p.path([g(a - 1.2, 2.4 + b), g(a - .7, 5.6 + b), g(a + .1, 2.4 + b)]), M['gold'][2]) for a, b in ((4, 0), (6, 1.2), (7.8, .2))]; [p.stroke([g(*a), g(*b)], .5, M['gold'][2]) for a, b in (((4.4, 16), (6, 13.4)), ((9.4, -16.4), (7.4, -18.4)), ((3, -14.6), (4.6, -16)))]
def braid2(p, w, t): [(p.part(p.tube([(x, -1), (x - 5 - 2 * w, -3 + y), (x - 8 - 4 * w, 1 + y + np.sin(t * 5 + x))], (2.6, 2.8, .8)), 'ink_', 1.1, .5), p.part(p.path([v2(x - 4.4 - w, -3 + y) + A(a) * 1.9 for a in range(0, 360, 60)]), 'red', .7, .4)) for x, y in ((-6.4, 1.), (-5, 6.4))]
def band(col): return on_(lambda p, w, t: (p.part(p.path([(-8.8, 6), (0, 9.4), (9.2, 7.6), (9, 4.6), (0, 6.4), (-8.6, 3)], 1), col, 1., .4), p.part(p.tube([(-8, 4.6), (-13 - 3 * w, 3 + np.sin(t * 6)), (-19 - 3 * w, 5 + 2 * np.sin(t * 6 - 1))], (1.1, 1.7, 1.4)), col, .8, .4)))
bald_ = on_(lambda p, w, t: p.part(p.path([(-2, 13), (-1.4, 18.4), (.6, 19), (1.6, 13.6)], 1), 'ink_', 1., .4))
person('runa', 'ink_', [((-5, 3), (-9.6, -7), 2.6, 1.2, 1.2)], [((1, 10), (-5.6, -8.4), 2.4, 1.8, .7), ((1.4, 10), (-2.6, 4), 2.3, 1.6, .3), ((2, 10), (6.4, 4.6), 2.3, -1.5, .3), ((3, 10), (9.4, -5), 1.8, -2., .7)], AMB, (.97, .84, .82, .72, 1.06, .76, .94, .73, .8), dict(top='milk', skirt='clay_', sl='milk', hem='gold', col='jade', legs='trousers', boot='leather', ln=30, wide=1), 1, 0, all_(apron, on_(brushes)))
person('pim', 'ink_', SHORT[:1], FRINGE, BR_, (.60, .80, .80, .84, .94, .76, .92, 1.0, 0), dict(top='wasp', skirt='wasp', sl='wasp', hem='red', col='red', legs='red', ln=20), 0, 1, on_(braid2))
person('gao', 'ochre', [((-4, 2), (-14, -2), 3.4, 1.4, 2), ((-3, 6), (-13, 9), 3.4, -1.4, 2)] + SHORT, MESS, GN_, (1.07, 1.12, 1.08, .90, .92, 1.10, 1.06, .74, 0), dict(top='sky2', skirt='sky2', sl='cream', hem='gold', col='white', legs='trousers', boot='leather', ln=17), 0, 1, band('red'))
person('bo', 'dark', SHORT, FRINGE, BR_, (1.0, 1.24, 1.36, 1.62, 1.44, 1.12, 1.08, .84, 0), dict(top='olive', skirt='olive', sl='olive', col='wrap'), 1, 1, bald_)
person('tik', 'brick', SHORT, MESS, GN_, (.94, .80, .76, .70, .82, .72, .80, .82, 0), dict(top='plum', skirt='plum', sl='cream', col='must'), 0, 1, band('must')); person('tok', 'straw', SHORT, FRINGE, BL_, (1.18, .84, .78, .72, .80, .78, .78, .70, 0), dict(top='brick', skirt='brick', sl='cream', col='green'), 2, 0)
def who(c, V, w, x, d, p, T, z=0., tone=AN.DAY, sh=.36, hold=None, **k):   # one of them. hold = something in or on them: f(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh)
    F = [f for f in (WHO3[w][1], hold) if f]; one_(c, V, w, x, d, dict(p, under=all_(*F)) if F else p, T, z, tone, sh, **k)
SIT = P(hip=(0, 24), lean=6, nf=(17, 0), ff=(21, 0), nh=(17, 40), fh=(21, 42), prop=None)   # on a step 15 units high, right behind the feet
def step(c, V, x, w=46, z=0., h=19, snow=1):   # the stone step people sit on; its top is h high. Draw it before the one who sits
    with world(c, V, x, z) as p:
        q = p.path([(-w, 0), (-w, h), (w, h), (w, 0)], 0); p.part(q, tuple(hx(k) for k in ('1c2036', '4a5478', '7c8ab0', 'b8c8e4')), 4, 1.2); [p.stroke([(a, 0), (a + 1, h * .5)], .5, (28, 32, 54)) for a in (-w * .5, w * .1, w * .6)]; p.stroke([(-w, h * .5), (w, h * .5)], .6, (28, 32, 54))
        snow and p.part(p.path([(-w - 1, h - 1), (-w + 2, h + 2.6), (-w * .5, h + 3.4), (-12, h + .6), (22, h + .6), (w * .7, h + 3.2), (w + 1, h + 1.6), (w + .6, h - 2.4), (w * .4, h - 1.4), (0, h - 2.6), (-w * .5, h - 1)], 1), PL.SNOW, 1.4, .6, .5)
# ---- a bowl. gold: how much of every crack is filled, 0..1; crack 0 = whole
CR_ = ([(-1, 9), (-2.4, 6.4), (-.6, 4.4), (-2, 1.6)], [(-2.4, 6.4), (-5.4, 5.4), (-7, 7.4)], [(-.6, 4.4), (3.4, 3.8), (4.6, 6.6), (7.2, 8.4)], [(3.4, 3.8), (3.8, 1.6)])
def bowl(p, x, y, k=1., col='jade', crack=1, gold=1., rot=0., soup=0):
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); c.scale(k, k); q = p.path([(-9, 9.4), (-8, 4.4), (-4, 1), (4, 1), (8, 4.4), (9, 9.4)], 0); p.part(p.path([(-3.8, -.6), (3.8, -.6), (4.2, 1.6), (-4.2, 1.6)]), col, .8, .3, .7); p.part(q, col, 2.4, .9); p.clip(q); [p.stroke([(-9, h), (9, h)], .5, M[col][3], .5) for h in (7.6,)]; p.c.restore(); c.drawOval(skia.Rect.MakeLTRB(-9, 7.9, 9, 10.9), skia.Paint(AntiAlias=True, Color=C4(M[col][0]))); c.drawOval(skia.Rect.MakeLTRB(-8.2, 8.2, 8.2, 10.5), skia.Paint(AntiAlias=True, Color=C4((214, 120, 50) if soup else M[col][1]))); soup and [p.dot(a, b, 1., m) for a, b, m in ((-4, 9.6, (240, 200, 90)), (2, 9.1, (120, 170, 70)), (5, 9.7, (240, 200, 90)))]
    if crack:
        for i, L in enumerate(CR_):
            p.stroke(L, .7, M[col][0], 1, 0); g = np.clip(gold * 4 - i, 0, 1)
            if g > 0: n = max(2, int(np.ceil(len(L) * g))); p.stroke(L[:n], 1.25, (96, 54, 12), 1, 0); p.stroke(L[:n], .8, (255, 206, 84), 1, 0)
    c.restore()
# ---- the yard at other times. The night one is places.yard; the same drawing with other colours
def _yard(rep):
    s = inspect.getsource(PL.yard)
    for a, b in rep: assert a in s, a; s = s.replace(a, b)
    e = PL.__dict__; e = dict(e); exec(s, e); return e['yard']
_day = lambda sky, cloud, firs, ground, snow, spot, roof=34, ice=90, sun='(255, 250, 226)', lit=0: [("('060a24', '0e1c4c', '24427c', '4a74a8')", sky), (".35 + .7 * k, (255, 255, 255), .35 + .6", ".01, (255, 255, 255), .0 * .6"), ("p.glow(mx, my, 120, (120, 160, 255), .5); p.dot(mx, my, 20, (250, 250, 236)); [p.dot(mx + x, my + y, r, (214, 220, 226), .8)", f"{sun} and (p.glow(mx, my, 120, (255, 244, 200), .6), p.dot(mx, my, 17, {sun})); [p.dot(mx + x, my + y, r, (214, 220, 226), .0)"), ("p.fill(q, (70, 96, 160), .5)", f"p.fill(q, {cloud[0]}, .95)"), ("(34, 52, 108), .55", f"{cloud[1]}, .9"), ("'1a3060'", firs[0]), ("'122450'", firs[1]),
    ("('5f86c0', '86aede', '5c80bc', '2c4680')", ground), ("(255, 170, 90), .20 * fl(i)", "(255, 255, 230), .0"), ("(64, 96, 160), .75 if", f"{spot}, .75 if"), ("p.dot(X, Y, 4 * k_, (52, 82, 146), .8", f"p.dot(X, Y, 4 * k_, {spot}, .7"), ("uniform(0, 1, (34, 3)): X = X_(U0", f"uniform(0, 1, ({roof}, 3)): X = X_(U0"), ("j.uniform(0, 1, 90), j.uniform(0, 1, 90)", f"j.uniform(0, 1, {ice}), j.uniform(0, 1, {ice})")] + [z for z in (("((255, 226, 140), (250, 160, 64), (196, 84, 40))", "((252, 246, 230), (240, 226, 200), (208, 188, 164))"), ("(255, 150, 60), .24 * f", "(255, 240, 200), .06"), ("(255, 120, 50), .5 * fl(i)", "(255, 120, 50), .05"), ("((70, 14, 20), (200, 50, 36), (255, 130, 60), (255, 226, 150))", "((70, 14, 20), (170, 36, 34), (220, 70, 50), (255, 160, 110))")) if not lit] + [("SNOW", "SNOW_"), ("U0 + (U1 - U0) * j", "U0 + (U1 - U0) * j")] + [("def yard(c, V, T, li=1.):", f"def yard(c, V, T, li=1.):\n    SNOW_ = tuple(hx(q) for q in '{snow}'.split())")]
YARD = dict(night=PL.yard,
    day=_yard(_day("('3f86d8', '6cb0ee', 'a6d6f6', 'e2f2fa')", ('(255, 255, 255)', '(200, 220, 242)'), ("'5c8cb4'", "'3c6c94'"), "('c8dcf2', 'eef6fd', 'd4e4f6', 'a4c0e2')", '4a6a9c a4c0e4 e6f0fb ffffff', '(168, 196, 230)')),
    dusk=_yard(_day("('2a2a68', '6a4488', 'd8787c', 'ffc890')", ('(250, 170, 150)', '(170, 96, 130)'), ("'54487c'", "'3a3464'"), "('a893c4', 'd4b8d8', 'a48cc4', '5c4c8c')", '3a3468 9484bc e2cce4 fff0f0', '(134, 112, 176)', sun='(255, 226, 170)', lit=1)),
    spring=_yard(_day("('58a4e4', '8cc8f4', 'c4e6fa', 'f4f8f4')", ('(255, 255, 255)', '(214, 226, 246)'), ("'78a88c'", "'4c8468'"), "('a8b490', 'cfd2ae', 'b4bc94', '849470')", '84405c e08cac ffc8d8 fff0f4', '(150, 160, 120)', 20, 0)),
    summer=_yard(_day("('44606c', '6c8c94', '9cb4b0', 'c4d0c0')", ('(150, 172, 176)', '(106, 130, 140)'), ("'3c6c58'", "'28503f'"), "('6c8a74', '8caa88', '6c8c74', '44644f')", '20443c 3c7460 74b08c b4dcb0', '(76, 108, 92)', 0, 0, None)))
WINTER = (((255, 250, 236), .10), ((150, 180, 230), .04), ((40, 60, 130), .22)); DUSK_ = (((255, 190, 140), .16), ((150, 80, 130), .08), ((40, 30, 100), .30))
if __name__ == '__main__':
    k, out = sys.argv[1:3]; S = AN.surface(); c = S.getCanvas()
    if k == 'cast':
        V = View(0, 0, 1.5); YARD['day'](c, V, 1.)
        for i, (w, x) in enumerate((('runa', -130), ('kaen', -92), ('pim', -58), ('gao', -20), ('bo', 28), ('tik', 74), ('tok', 116))): who(c, V, w, x, 1, dict(P(), mood=('smile', 'calm', 'joy', 'smug', 'grim', 'laugh', 'smile')[i], look=(.5, 0)), 1., 0, WINTER) if w != 'kaen' else man(c, V, w, x, 1, dict(P(), prop=None, mood='calm'), 1., 0, WINTER)
        with big(c) as p: [bowl(p, 60 + 60 * i, 285, 2, m, 1, g) for i, (m, g) in enumerate((('jade', 1), ('sky2', .5), ('milk', 0), ('clay_', 1)))]
        Image.fromarray(np.asarray(S.toarray())[..., 2::-1].copy()).save(out)
    if k == 'yards':
        o = Image.new('RGB', (1920, 1080))
        for i, n in enumerate(('day', 'dusk', 'spring', 'summer')): c.clear(0); YARD[n](c, View(0, 0, 1.), 1.); o.paste(Image.fromarray(np.asarray(S.toarray())[..., 2::-1].copy()).resize((960, 540)), (960 * (i % 2), 540 * (i // 2)))
        o.save(out)
