# Part 3, second half: the boy and the ball, the parade, one grey hair, the fist that opens. Shots for part3_anime.py.
import inspect
from part2_anime import *
import fame
from fame import SUNNY
if not hasattr(AN, 'HOOD'):   # the bodies of anime.py, also for people who are none of the five: q['over'] = what lies over them last, q['hood'] = Dain's long tail is under a hood
    AN.HOOD = [0]
    for f_, R_ in ((AN.head, (("if who == 'dain':   # the long", "if who == 'dain' and not HOOD[0]:   # the long"), ("if who == 'dain':\n        for s_", "if who == 'dain' and not HOOD[0]:\n        for s_"))), (AN.figure, (("aldric='steel')[who]", "aldric='steel').get(who, W_.get('col', 'wrap'))"), ("else: p.part(p.path([wr - n * 5.2", "elif who == 'aldric': p.part(p.path([wr - n * 5.2"), ("    if not tint: wash(", "    q.get('over') and q['over'](p, nk, U, sd, hc_, hu, hs, hip, w, t, bHd)\n    if not tint: wash("), ("    # near arm, with what it holds under the fingers", "    q.get('under') and q['under'](p, nk, U, sd, hc_, hu, hs, hip, w, t, bHd, nh)")))):
        s_ = inspect.getsource(f_)
        for a_, b_ in R_: assert a_ in s_, a_; s_ = s_.replace(a_, b_)
        exec(s_, AN.__dict__)
# ---- the people of the town
M.update({k: tuple(hx(z) for z in v.split()) for k, v in dict(rag='20130f 4a3226 7a5640 b0845e', teal='0e2a33 1f5a66 3c94a0 8cd6d6', rose='431426 9a3a56 d8708a ffb6bc', cream='54422e c4a67c f0dcb4 fff8e2', must='4a2c0c a86e1c e0a83a ffdc88', brick='3c140e 8e3a24 c8623c f29c68', olive='22260e 58602a 8c9446 c4cc7c', lilac='2c1e48 6c5496 a48ccc d8c6f0', dark='140e14 2c222c 463844 6e5a68', auburn='2c100c 6a2a1a 9c4a2a d08050', sand='4a3018 9a7040 cca066 eecb94', grey='30303c 74768a a8acbc dcdfe8', straw='54380c b08430 e4bc5c fff0a8', snowy='464c66 b2b8cc f0f0f4 ffffff', bay='220e0a 5c2a1a 8c4a2a c07c4c', smoke='14141e 34364a 565a74 8a90ae').items()})
SKINS = tuple(tuple(hx(z) for z in v.split()) for v in ('5a2a2c d98a72 fbd3b0 ffeedb', '4a221c b8704c e6ac7e ffd6ac', '2c120e 70402c a0664a cc9470'))
SHORT = [((-2, 4), (-10, 1), 3.2, 1.2, .5), ((-2, 7), (-9.6, 8), 3., 1., .5), ((0, 8), (-5, 13), 3., .8, .4)]; FRINGE = [((-3, 8.4), (-7, -2), 2.4, 1., .5), ((0, 8), (-3.6, 12.6), 2.8, 1., .3), ((3, 8), (3.4, 12.4), 2.6, -.8, .3), ((-1, 9), (-3, 2.4), 2.5, 1., .3), ((1.6, 9.4), (1.2, 3.), 2.5, .8, .3), ((3.4, 9.4), (5.2, 2.6), 2.4, -.8, .3), ((5, 8.6), (9, 2.4), 1.8, -1.2, .3)]
MESS = [((-1, 8), (-7.6, 12), 2.6, -1, .5), ((2, 8), (-1, 14), 2.6, -1, .5), ((3, 8), (6, 13), 2.4, 1, .4), ((-2, 9), (-6.4, -1), 2.4, 1., .5), ((0, 9.4), (-2, 1.6), 2.5, 1.2, .3), ((2.6, 9.4), (2.6, 1.8), 2.4, .8, .3), ((4.4, 9), (8.4, 1.4), 2.2, -1.2, .4)]
def person(n, hair, back, front, iris, build, wear, skin=0, bag=0, hat=None): AN.HAIR[n], AN.BACK[n], AN.FRONT[n], AN.IRIS[n], AN.BUILD[n], AN.WEAR[n], AN.BAG[n] = hair, back, front, iris, build, dict(dict(hem='wrap', legs='brown', boot='leather', cuff='wrap', ln=15), **wear), bag; WHO3[n] = (SKINS[skin], hat)
WHO3 = {}; BL_ = ('16304a', '4478b0', 'b0dcff')
person('pip', 'sand', SHORT, MESS, BL_, (.54, .80, .84, .96, .92, .86, 1.0, 1.10, 0), dict(top='must', skirt='must', sl='cream', legs='trousers', col='red'), 0, 1); person('jory', 'sand', SHORT, FRINGE, BL_, (.74, .88, .86, .86, .88, .84, .94, .92, 0), dict(top='teal', skirt='teal', sl='cream', legs='brown', col='cream'), 0, 1)
def one_(c, V, who, x, d, p, T, z=0., tone=AN.DAY, sh=.36, **k): old = M['skin']; M['skin'] = WHO3[who][0]; man(c, V, who, x, d, dict(P(), wind=.12, blink=blink(T, abs(x) + z), **{**dict(prop=None), **p}) if 'hip' not in p else dict(p, blink=p.get('blink', blink(T, abs(x)))), T, z, tone, sh, **k); M['skin'] = old
LONGB = [((-4, 2), (-11, -16), 4., 2.2, 2), ((-3, 0), (-7, -19), 4., 1.2, 2), ((-2, 5), (-10.4, 0), 3., 1.6, 1)]; PART_ = [((1, 10), (-6.4, -6), 2.6, 1.8, .6), ((1.6, 10), (-2.6, 3), 2.4, 1.8, .3), ((2, 10), (6, 4), 2.4, -1.4, .3), ((3, 10), (9.6, -4), 2.2, -2., .6)]; TAILS = [((-5, 0), (-15, -5), 2.8, 2., 3), ((-5, 1), (-14, -10), 2.6, 2., 3)] + SHORT[:2]
BR_, GN_, G_ = ('2c1408', '7a4a24', 'd09a5c'), ('143020', '3c8058', 'a8e0a8'), dict(ln=31, wide=1)
def on_(f):   # what somebody wears on his head: drawn in the head's own units
    def g(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh):
        if AN.NOHEAD[0]: return
        c = p.c; c.save(); c.translate(*map(float, hc)); c.scale(k, k); c.rotate(-float(np.degrees(np.arctan2(hu[0], hu[1])))); f(AN.Pen(c, p.lx, p.w), w, t); c.restore()
    return g
def all_(*F): return lambda *a: [f(*a) for f in F]
def beard(col): return on_(lambda p, w, t: (p.part(p.path([(-5.6, 1.6), (-4.2, -4), (-.6, -7.6), (3.6, -8.6), (7.8, -7.2), (8.4, -11), (5.6, -16.4), (1, -18), (-3.8, -13.6), (-7, -6)], 1), col, 1.6, .5), p.part(p.path([(1.4, -4.7), (5., -3.3), (9., -4.5), (7.2, -4.9), (5., -4.4), (3, -5.1)], 1), col, .3, .2, .7)))
def nape(who): return on_(lambda p, w, t: (p.part(p.path([(-9.6, 4), (-7, 11), (0, 13.6), (7, 11), (9.6, 4), (9, -4), (6, -7.6), (3, -6), (0, -8.6), (-3, -6), (-6.4, -8), (-9, -4)], 1), 'rose' if who == 'gran' else AN.HAIR[who], 3, .9), [p.stroke([(x * .4, 11), (x, 3), (x * .8, -5)], .7, M['rose' if who == 'gran' else AN.HAIR[who]][1]) for x in (-6, -1, 4)], who == 'weaver' and AN.locks(p, [((x, 0), (x * 1.1, -17 - abs(x) % 3), 4., 1, 1) for x in (-6, -2, 2, 6)], AN.HAIR[who], lambda k, z=0.: .3 * k * np.sin(t * 3 + z))))
cap_ = on_(lambda p, w, t: (p.part(p.path([(-9.4, 9), (-14, 16), (-9, 22.6), (0, 21.4), (7, 23.4), (13, 17), (8.6, 9.6)], 1), 'white', 3, .8), p.part(p.path([(-9.8, 5.4), (-9.8, 10.4), (0, 12.6), (9, 10.6), (9.2, 6.4), (0, 8.6)], 1), 'white', 1.2, .5)))
def scarf_(col): return on_(lambda p, w, t: (p.part(p.path([(9., 6), (7, 11.4), (0, 14.6), (-8, 12), (-12, 4), (-11.6, -5), (-6, -11.4), (1, -11.8), (3.4, -9.6), (-2.4, -6), (-5, 0), (-2, 6), (3, 8.6)], 1), col, 2.8, .8), p.part(p.path([(-1, -10), (3.6, -9), (4, -13.6), (6, -18), (1.6, -15.4), (-2.4, -17.6)], 0), col, 1, .4), [p.dot(a, b, .8, M['cream'][2]) for a, b in ((-8, 6), (-3, 11.6), (-9, -2), (3, 11.6), (-6.4, -7))]))
straw_ = on_(lambda p, w, t: (p.part(p.path([(-19, 6.4), (-8, 9.8), (8, 9.8), (17, 6.8), (8, 6.4), (-8, 6.2)], 1), 'hay', 1.2, .5), p.part(p.path([(-8.6, 9), (-6.4, 17), (6, 17), (8.4, 9)], 0), 'hay', 2.2, .7), p.stroke([(-8, 10.2), (8, 10.2)], 1.6, M['red'][2])))
braids = on_(lambda p, w, t: [(p.part(p.tube([(x, -2), (x - 1.5 - w, -10), (x - .5 - 3 * w, -19)], (2.6, 3, 1.8)), 'straw', 1.2, .5, dk=0), [p.stroke([(x - 3.4 - w * i * .4, -4 - 3 * i), (x - .4 - w * i * .4, -6 - 3 * i), (x + 1.4 - w * i * .4, -3.6 - 3 * i)], .5, M['straw'][0]) for i in range(5)], p.part(p.path([(x - .5 - 3 * w, -18), (x - 5 - 3 * w, -16), (x - 5 - 3 * w, -21), (x - .5 - 3 * w, -19), (x + 3.4 - 3 * w, -21), (x + 3.4 - 3 * w, -16)], 0), 'red', .7, .3)) for x in (-7.4,)])
def apron_(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh): g = lambda a, b: hip + sd * a + U * b; q = p.path([g(-1, 24), g(6.6, 24), g(8.6, 6), g(11, -16), g(1, -17.6), g(-2.6, 6)], 0); p.part(q, 'white', 1.8, .7); p.stroke([g(-6, 7), g(-2, 6), g(8.6, 6.6)], 1.1, M['white'][1]); p.dot(*g(5, -8), 1.8, M['cream'][2], .9)
def child_(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh):   # on her arm, one hand on her shoulder; wide awake
    o = hip + sd * 13.5 + U * 14.5 + (0, .5 * np.sin(t * 2.4)); p.part(p.tube([o + (0, -6), o + (1, -14), o + (3.6, -20)], (3.4, 2.8, 2.2)), 'cream', 1, .4); p.part(p.path([o + z for z in ((-5, -9), (-4.6, 3), (0, 6), (4.6, 3), (6, -9), (1, -11))], 1), 'must', 2.2, .7); p.part(p.tube([o + (1, 2), o + (-4, 5), o + (-7.4, 9)], (2, 1.9, 1.6)), 'must', .8, .4); c = p.c; c.save(); c.translate(*map(float, o + (.8, 13.4))); c.scale(-.74, .74); c.rotate(float(5 * np.sin(t * 1.4))); AN.head(AN.Pen(c, p.lx, p.w), 'lad', 'joy' if t % 5 < 3 else 'calm', blink(t, 8), (.3, .2), t, .1); c.restore()
def basket(col): return lambda p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh: (lambda o: (p.stroke([o + (-8, -8), o + (-6, 0), o + (0, 2), o + (6, 0), o + (8, -8)], 1.7, M['wood'][0]), p.stroke([o + (-8, -8), o + (-6, 0), o + (0, 2), o + (6, 0), o + (8, -8)], .9, M['straw'][2]), [p.dot(o[0] - 6 + 3 * i, o[1] - 7 + 1.4 * (i % 2), 2.7, M[m][2 - (i % 2)]) for i, m in enumerate(col)], p.part(p.path([o + (-9.4, -8), o + (9.4, -8), o + (7, -17), o + (-7, -17)], 0), 'straw', 1.8, .6), [p.stroke([o + (-8.6 + y * .22, -10.4 - y), o + (8.6 - y * .22, -10.4 - y)], .5, M['straw'][1]) for y in (0, 2.4, 4.8)]))(v2(*nh) + (0, 0))
def stick_(p, nk, U, sd, hc, hu, hs, hip, w, t, k, nh): h = v2(*nh); p.stroke([h + (.6, 7), (h[0] + 2.4, 1)], 2.6, M['wood'][0]); p.stroke([h + (.6, 7), (h[0] + 2.4, 1)], 1.5, M['wood'][2])
person('clerk', 'must', SHORT, FRINGE, GN_, (1.13, .84, .82, .80, .84, .76, .82, .73, 0), dict(top='olive', skirt='olive', sl='cream', col='olive'), 0, 0, straw_); person('mason', 'dark', SHORT, MESS, BR_, (1.03, 1.16, 1.2, 1.3, 1.14, .98, 1.0, .80, 0), dict(top='brick', skirt='brick', sl='brick', col='wrap'), 1, 1, beard('dark')); person('gran', 'grey', SHORT[:1], PART_, BL_, (.84, .84, .92, 1.04, 1.12, .76, .9, .88, .4), dict(top='lilac', skirt='lilac', sl='lilac', hem='cream', col='cream', **G_), 0, 0, scarf_('rose'))
person('baker', 'dark', SHORT, FRINGE, BR_, (.98, 1.04, 1.12, 1.34, 1.2, .94, 1., .80, 0), dict(top='cream', skirt='cream', sl='cream', col='cream'), 2, 1, all_(apron_, cap_)); person('dyer', 'dark', TAILS, FRINGE, BR_, (.97, .82, .82, .76, 1.04, .74, .9, .77, .5), dict(top='teal', skirt='teal', sl='teal', hem='must', col='must', **G_), 2, 0, child_); person('weaver', 'auburn', LONGB, PART_, GN_, (1., .82, .80, .72, 1., .72, .88, .75, .5), dict(top='rose', skirt='rose', sl='rose', hem='wrap', col='white', **G_)); person('miller', 'grey', SHORT, FRINGE, BL_, (1., .98, 1.02, 1.12, 1., .86, .94, .78, 0), dict(top='plum', skirt='plum', sl='cream', col='wrap'), 1, 1, beard('grey'))
person('lass', 'straw', SHORT[:2], FRINGE, GN_, (.68, .80, .78, .80, .92, .74, .9, .96, 0), dict(top='brick', skirt='brick', sl='cream', hem='cream', col='cream', ln=26), 0, 0, braids); person('lad', 'dark', SHORT, MESS, BR_, (.64, .84, .84, .90, .90, .84, 1., .98, 0), dict(top='olive', skirt='olive', sl='olive', col='red'), 2, 1); person('girl', 'auburn', LONGB, FRINGE, BL_, (.62, .8, .78, .82, .92, .74, .9, 1., 0), dict(top='lilac', skirt='lilac', sl='white', hem='white', col='white', ln=25), 1)
FOLK = ('mason', 'weaver', 'lad', 'clerk', 'gran', 'baker', 'lass', 'dyer', 'miller', 'girl'); LEGS = (dict(nf=(-7, 0), ff=(6, 0)), dict(nf=(-3, 0), ff=(9, 0), hip=(-1, 45)), dict(nf=(-9, 0), ff=(3, 0), hip=(-3, 45)))
SIDE_ = dict(nh=(1, 39), fh=(3, 40))
DO = dict(   # what people do on a holiday. t runs on for each of them by himself
    talk=lambda t: dict(SIDE_, nh=(17 + 4 * np.sin(t * 2.3), 57 + 6 * np.sin(t * 3.1)), head=3 * np.sin(t * 2.3), mood='laugh' if t % 7 > 6 else 'talk' if t * 5 % 2 < 1 else 'smile', lean=3 + np.sin(t * 1.1)),
    hear=lambda t: dict(SIDE_, fh=(-4, 38), head=-4 + 2.5 * np.sin(t * 2.), mood='joy' if t % 6 > 4.4 else 'smile', lean=-3 + np.sin(t)),
    point=lambda t: dict(SIDE_, fh=(44, 84 + 2 * np.sin(t * 4)), head=-7, mood='joy', look=(.8, .7), lean=2), carry=lambda t: dict(SIDE_, nh=(9, 45 + .6 * np.sin(t * 3)), fh=(-3, 39), mood='calm', head=1, lean=-2),
    clap=lambda t: (lambda a: dict(nh=(17 - a, 62 + a), fh=(17 + a, 64 + a), mood='joy', head=-4, lean=1))(3. * abs(np.sin(t * 9))), lean_=lambda t: dict(SIDE_, hip=(-6, 43), lean=-9, nf=(7, 0), ff=(12, 0), nh=(3, 44), fh=(-9, 39), head=9, mood='smile', look=(.6, 0)),
    stick=lambda t: dict(nh=(17, 46), fh=(1, 40), lean=17, hip=(-4, 43), head=-12 + 2 * np.sin(t * 1.7), mood='smile' if t % 5 < 3.6 else 'talk'), hold=lambda t: dict(nh=(16, 54), fh=(20, 58), lean=-5 + np.sin(t * 1.6), head=2 + 3 * np.sin(t * 1.1), mood='smile', look=(.6, .1)),
    up=lambda t: dict(nh=(6 + 5 * np.sin(t * 7), 103), fh=(16 + 5 * np.sin(t * 7 + 2), 101), mood='joy' if t % 3 < 2 else 'laugh', head=-9, lean=0), wave=lambda t: dict(SIDE_, fh=(18 + 8 * np.sin(t * 8), 102), mood='joy', head=-7, lean=1), hats=lambda t: dict(SIDE_, nh=(13 + 7 * np.sin(t * 6), 101), fh=(-3, 39), mood='laugh' if t % 2 < 1 else 'joy', head=-8, lean=-2))
unit_ = AN.unit
def body(c, V, T, who, x, z, d, do, tone=SUNNY, sh=.3, hold=None, yaw=0, i=0, **k):   # one of them, busy
    do = {'gran': 'stick', 'dyer': 'hold'}.get(who, do); F = [f for f in (WHO3[who][1] if callable(WHO3[who][1]) and not yaw else None, stick_ if who == 'gran' else None, hold) if f]
    q = {**LEGS[i % 3], **DO[do](T + 1.7 * i), **k}; hn = [q[n] for n in ('fh', 'nh') if q[n][1] > (60 if do == 'clap' else 95)]; ov = (lambda p, *a: [fame.palm(p, v2(*h) + (0, 1.4), unit_(v2(.10 * (h[0] - 12), 5)), 1.7, 'skin') for h in hn]) if hn else None
    if yaw: ov = (lambda p, *a, o=ov: [o and o(p), q['fh'][1] < 60 and fame.palm(p, v2(*q['fh']) - (0, .6), v2(0, -1), 1.7, 'skin', 1)]); h_ = WHO3[who][1]; F = [nape(who)] + [f for f in (h_ if who in ('clerk', 'lass') else cap_ if who == 'baker' else None, stick_ if who == 'gran' else None) if f]
    if abs(V.at((x, 0), z)[0] - 240) < 262 + 22 * V.s: one_(c, V, who, x, d, dict(P(), wind=.10 + .05 * np.sin(T * 1.3 + i), blink=blink(T, i + x), yaw=yaw, **q, over=ov, under=all_(*F) if F else None), T, z, tone, sh)
FRUIT = ('red', 'must', 'green', 'red', 'must'); LOAF = ('bay', 'must', 'bay', 'must', 'bay')
def corner(c, V, T, far):   # one side street, every shot the same people: they have their own talk, and nobody looks our way
    H = fame.HAZY; W = lambda who, x, z, d, i, **k: body(c, V, T, who, x, z, d, 'carry', H if far else SUNNY, i=i, **{**{a: b for a, b in walk((x - 0) * d / STRIDE + 40, who).items() if a in ('hip', 'nf', 'ff')}, **k})
    if far: [body(c, V, T, *a, H, i=i, **k) for i, (a, k) in enumerate(((('weaver', -52, 560, 1, 'talk'), {}), (('miller', -22, 560, -1, 'hear'), {}), (('girl', 44, 520, -1, 'clap'), {}), (('lad', 18, 500, 1, 'up'), {}), (('miller', -88, 430, 1, 'carry'), dict(hold=basket(LOAF))), (('clerk', 86, 400, -1, 'point'), {}), (('weaver', 52, 390, 1, 'hear'), {}), (('dyer', -66, 300, 1, 'hold'), {}), (('gran', -28, 296, -1, 'stick'), {}), (('miller', 84, 262, -1, 'talk'), {}), (('lass', 54, 256, 1, 'point'), {}), (('mason', -84, 214, 1, 'talk'), {}), (('baker', -40, 212, -1, 'hear'), {})))]
    else: W('weaver', -190 + 26 * ((T - 33) % 22), 146, 1, 1, hold=basket(FRUIT))
def bg(c, V, T, li=1., cam=0.):   # the street of fame.py with our own people in it
    old, done = (fame.someone, fame.stall), []
    def one__(c_, V_, T_, x, z=0., d=1, sh_=.3, tone=SUNNY, **o):
        if z > 170: done or (done.append(1), corner(c, V, T, 1))
        else: j = int(abs(x) // 60); body(c, V, T, FOLK[(3 * j + (x > 0) * 2) % 10], x, z, -1 if x > 0 else 1, ('talk', 'point', 'carry')[j % 3], tone, i=j)
    def stall_(*a): len(done) < 2 and (done.append(1), corner(c, V, T, 0)); old[1](*a)
    fame.someone, fame.stall = one__, stall_
    try: fame.street_bg(c, V, T, li, cam)
    finally: fame.someone, fame.stall = old
def ragged(p, nk, U, sd, hc, hu, hs, hip, w, t, k):   # an old brown cloak with a hood; the hem has seen everything
    m = M['rag']; c = p.c; c.save(); c.translate(*map(float, hc)); c.scale(k, k); a = float(np.degrees(np.arctan2(hu[0], hu[1]))); c.rotate(-a)
    I_ = [(9.4, 9.4), (6.4, 13), (1, 14.2), (-4.4, 11.4), (-7.2, 5), (-7.2, -3), (-5.2, -9.4), (-1, -13)]; O_ = [(-3, -19), (-13, -16), (-16.6 - 1.4 * w, -6), (-18 - 2 * w, 5), (-14, 14.6), (-5, 20), (4, 18.6), (10.4, 12.4)]
    p.c.save(); p.c.clipPath(p.path([(9.6, 14), (9.6, -6), (4, -12), (-8, -10), (-8, 14)], 1), True); p.fill(p.path([(-9, 15), (11, 15), (10, 6.4), (2, 6.6), (-3, 2), (-3.6, -8), (-9, -12)], 1), (24, 10, 22), .45); p.c.restore()
    q = p.path(I_ + O_, 1); p.part(q, 'rag', 2.6, .7, 1.2); p.clip(q); [p.stroke(z, .8, m[1]) for z in ([(-6, 17), (-11, 6), (-11, -8)], [(3, 16.6), (-6, 13), (-9, 6)], [(-14, 12), (-15, 0), (-12, -12)])]; p.c.restore(); p.stroke(I_, .8, m[3], .7); c.restore()
    g = lambda a, b: nk + sd * a + U * b; e = [g(9.5, -4), g(12.4, -10), g(12, -17), g(9.4, -15), g(7, -21), g(3.4, -17.6), g(0, -23), g(-3.6, -19), g(-7, -24), g(-10, -18.6), g(-13, -21.6), g(-15.6, -13), g(-14, -4)]; e = [v2(a[0] - .8 * w * i * (i > 4) * .4, a[1]) for i, a in enumerate(e)]
    q = p.path([g(-7, 1.6), g(0, 1), g(5, -1.4)] + e); p.part(q, 'rag', 3, .7); p.folds(q, [[g(9, -16), g(7, -6), g(3, 1)], [g(1, -22), g(1, -10), g(0, 0)], [g(-7, -23), g(-6, -12), g(-3, 0)], [g(-13, -19), g(-11, -9), g(-6, 1)]], 'rag', 1.3)
    r = p.path([g(3.4, -9), g(8, -9.6), g(8.2, -14), g(3.8, -13.6)]); p.part(r, 'sand', .8, .3, .7); [p.stroke([g(3.4 + a, -8.4 if b else -13.2), g(3.6 + a, -9.8 if b else -14.8)], .3, m[0]) for a in (.8, 2.4, 4.) for b in (0, 1)]
CL_ = ('rag', 'sand', 50, 14)
def rag(c, V, x, d, p, T, z=0., tone=AN.DAY, sh=.4, **k):   # Dain among the people
    old = AN.CLOAK['dain']; AN.CLOAK['dain'] = CL_; AN.HOOD[0] = 1; man(c, V, 'kaen', x, d, dict(dict(P(), prop=None, wind=.08, cuff=1, blink=blink(T, 4)), **p, over=ragged), T, z, tone, sh, **k); AN.CLOAK['dain'] = old; AN.HOOD[0] = 0
# ---- the animals
STEP_ = 44 / .62   # ground a horse covers in one round of its four feet
GALLOP = [0]; GSTEP = 44 / .34   # 1 = galloping: hind feet nearly together, then the front ones, long in the air
def hoof(ph):   # where one hoof is: flat and still on the ground for .62 of the round, then folded, lifted and brought forward
    ph %= 1
    if GALLOP[0]:
        if ph < .34: return 22 - 44 * ph / .34, 0., 0.
        u = (ph - .34) / .66; return -22 + 44 * ease(u) + 12 * np.sin(2 * np.pi * u) * (-1), 19 * np.sin(np.pi * u ** .9), -70 * np.sin(np.pi * u ** .62)
    if ph < .62: return 22 - 44 * ph / .62, 0., 0.
    u = (ph - .62) / .38; return -22 + 44 * ease(u), 10.5 * np.sin(np.pi * u ** .85), -62 * np.sin(np.pi * u ** .62)
def horse(c, V, x, T, ph, z=0., coat='snowy', mane='snowy', cloth='red', trim='gold', d=1, rein=None, tone=AN.DAY, look=0., ear=0.):   # facing right; ph = rounds walked; near hind, near fore, far hind, far fore, a quarter apart
    X, Y = V.at((x, 0), z); s = V.s * kz(z); FX.shadow(AN.Pen(c), (X + 6 * s) * 4, Y * 4, 66 * s * 4, .42); c.saveLayer(None, None)
    with world(c, V, x, z) as p:
        p.c.scale(d, 1); bob = 1.1 * np.cos(4 * np.pi * (ph + .06)); nod = 3.2 * np.sin(4 * np.pi * (ph + .10)) + look; sw = lambda k, f=0.: .5 * k * np.sin(T * 3 + f) - .3 * k; C_ = M[coat]
        def leg(q, hind, dk):
            hx_, hy, a = hoof(q); hx_ += -41 if hind else 34; r = np.radians(a); R = lambda v: v2(hx_ + v[0] * np.cos(r) - v[1] * np.sin(r), hy + v[0] * np.sin(r) + v[1] * np.cos(r)); f = R((-4.6, 10.6)); o = (hx_ + 41 if hind else hx_ - 34) * .34
            if hind: a0, l1, l2, s_ = v2(-32 + o, 61 + bob), 30, 28, -1
            else: a0, l1, l2, s_ = v2(30 + o, 58 + bob), 29, 23, 1
            k = np.hypot(*(f - a0)) / (.996 * (l1 + l2)); w = 1 - min(1, hy / 5); k = w * (np.clip(k, .5, 1.1) if not hind else np.clip(k + .03, .5, 1.1)) + 1 - w; j, f = AN.bend_(a0, f, l1 * k, l2 * k, s_); top = v2(-35, 76 + bob) if hind else v2(27, 72 + bob); b = R((0, 4.6))
            L = p.tube([top, a0, (a0 + j) / 2 + ((2.2, 0) if hind else (0, 0)), j, (j + f) / 2, f], (14, 11.6, 7.4, 4.7, 3.1, 3.5) if hind else (10, 8, 6., 4.6, 3.2, 3.5)); pa = p.tube([f, (f + b) / 2, b], (3.3, 2.5, 3.)); H = p.path([R(v) for v in ((-3.4, 0), (7.4, 0), (3.8, 6.2), (-3., 5.4))])
            L = skia.Op(L, pa, skia.PathOp.kUnion_PathOp); p.part(H, 'dark', 1.2, .5, dk=dk); return L
        for q, h in ((ph + .88, 1), (ph + .42, 0)) if GALLOP[0] else ((ph + .5, 1), (ph + .75, 0)): p.part(leg(q, h, 1), coat, 2, .6, dk=1)
        AN.locks(p, [((-47, 82 + bob), (-62 - i * 1.5, 34 + 7 * i), 5.4, 5 - 2 * i, 7) for i in range(4)], mane, sw)
        G_ = [leg(q, h, 0) for q, h in ((ph, 1), (ph + (.54 if GALLOP[0] else .25), 0))]; u = np.radians(nod); N = lambda a, b: v2(30 + (a - 30) * np.cos(u) - (b - 82) * np.sin(u), 82 + bob + (a - 30) * np.sin(u) + (b - 82) * np.cos(u)); B = lambda a, b: v2(a, b + bob)
        body = p.path([B(20, 95), B(2, 89), B(-18, 91), B(-35, 92.5), B(-48, 83), B(-51, 70), B(-44, 60), B(-28, 57), B(-8, 51.6), B(16, 50), B(34, 55), B(44, 68), B(42, 84)], 1); neck = p.path([B(6, 90), B(20, 96), N(32, 114), N(50, 130), N(60, 124), N(60, 112), N(52, 98), B(46, 80), B(44, 66), B(24, 66)], 1); hd = p.path([N(50, 131), N(57, 132), N(65, 125), N(75, 110), N(83, 99), N(84.5, 93), N(80, 89.4), N(75, 91), N(71, 96), N(64, 102), N(57, 108), N(51, 116)], 1)
        [p.part(p.path([N(a, 129), N(a - 1.5 + ear, 141), N(a + 5, 131)], 0), coat, 1.2, .4, dk=k) for a, k in ((55, 1),)]; o = skia.OpBuilder(); [o.add(q, skia.PathOp.kUnion_PathOp) for q in (body, neck, hd, *G_)]; q = o.resolve(); p.part(q, coat, 4.4, 1.); p.clip(q)
        p.fill(p.path([B(-44, 63), B(-24, 62), B(0, 57), B(26, 58), B(40, 62), B(40, 46), B(-44, 46)], 1), C_[1], .75); [p.stroke([B(*a) for a in l_], .9, C_[1], .9) for l_ in (((-24, 84), (-22, 72), (-27, 62)), ((22, 88), (30, 78), (35, 66)), ((18, 64), (24, 60)), ((-44, 72), (-41, 64)))]; [p.stroke([N(*a) for a in l_], .8, C_[1], .9) for l_ in (((56, 111), (61, 113), (65, 120)), ((73, 98), (78, 101)), ((50, 104), (44, 92), (43, 80)))]; p.c.restore()
        p.part(p.path([N(50, 129), N(49.4 + ear, 142.4), N(55.6, 131.4)], 0), coat, 1.2, .5); e = N(63.6, 118.4); p.dot(*e, 2.3, (20, 12, 20), 1, 1.9); p.dot(e[0] + .6, e[1] + .7, .6, (255, 255, 255)); p.stroke([e + (-2.8, 1.2), e + (0, 2.6), e + (2.4, 1)], .7, C_[0]); p.dot(*N(80.6, 97), 1.1, C_[0], 1, 1.5); p.stroke([N(82, 92.4), N(77.6, 93.6)], .6, C_[0])
        AN.locks(p, [(N(33 + 5.6 * i, 108 + 6.6 * i), N(25 + 5.4 * i, 92 + 6 * i), 3.6, -2.2, 3.4) for i in range(5)] + [(N(54, 132), N(66, 122), 2., -2.4, .8)], mane, sw)
        # cloth, saddle, straps
        q = p.path([B(17, 95), B(19, 62), B(8, 58), B(-6, 62), B(-19, 60), B(-21, 91), B(0, 89.6)], 0); p.part(q, cloth, 2.4, .8); p.stroke([B(18, 65), B(8, 61), B(-6, 65), B(-19.6, 63)], 1.3, M[trim][2], 1, 0); [p.fill(p.path([B(-13, 74) + A(i * 45) * (4 if i % 2 else 1.7) for i in range(8)]), M[trim][2])]
        p.part(p.path([B(15, 98.6), B(11, 93), B(0, 91), B(-12, 94), B(-17, 99.6), B(-18, 91), B(0, 87), B(14, 91)], 1), 'leather', 1.6, .6); p.stroke([B(6, 60), B(5, 51)], 2., M['leather'][1]); p.stroke([B(18, 80), B(34, 73), B(43.6, 71)], 1.7, M[cloth][0]); p.stroke([B(18, 80), B(34, 73), B(43.6, 71)], 1., M[trim][2]); p.stroke([B(-20, 82), B(-36, 79), B(-49, 74)], 1.7, M[cloth][0]); p.stroke([B(-20, 82), B(-36, 79), B(-49, 74)], 1., M[trim][2])
        for l_ in (((52, 125), (56, 118), (57, 108)), ((58, 131), (56, 118)), ((56, 113), (66, 107), (76, 108)), ((66, 107), (74, 96))): p.stroke([N(*a) for a in l_], 1.9, M['leather'][0]); p.stroke([N(*a) for a in l_], 1.1, M[cloth][2])
        p.dot(*N(74, 96), 1.6, M[trim][2])
        if rein is not None: b = N(74, 96); h = v2(*rein); m_ = (b + h) / 2 - (0, 5); p.stroke([b, m_, h], 1.5, M['leather'][0]); p.stroke([b, m_, h], .8, M['leather'][2])
    AN.wash(c, tone, (0, (Y - 130 * s) * 4), (0, Y * 4)); c.restore()
STEED = dict(aldric=('snowy', 'snowy', 'red'), seris=('bay', 'dark', 'plum'), voss=('smoke', 'dark', 'green'))
def open_(h, u=(.1, 1), k=2.): return lambda p, *a: fame.palm(p, v2(*h), unit_(v2(*u)), k, 'leather')   # a hand that waves is open
def rider(c, V, who, x, T, ph, z=0., tone=AN.DAY, hl=0., **p):   # he sits IN the saddle, a leg on each side: the far one is behind the horse
    bob = 1.1 * np.cos(4 * np.pi * (ph + .06)); HT = AN.BUILD[who][0]; F0 = 48 + .4 * bob; h = (95.4 + bob - F0) / HT; nh = p.pop('nh', (17, h + 15)); co, ma, cl = STEED[who]
    horse(c, V, x, T, ph, z, co, ma, cl, rein=(-2 + HT * (nh[0] if nh[1] < h + 26 else 16), F0 + HT * (nh[1] if nh[1] < h + 26 else h + 14)), tone=tone, look=hl); s_ = np.sin(4 * np.pi * (ph + .1))
    q = dict(P(), hip=(0, F0 + h), nf=(5.5, F0), ff=(6.5, F0 + .6), nh=(nh[0], F0 + nh[1]), fh=(15, F0 + h + 13), lean=2 + .9 * s_, wind=.22 + .08 * np.sin(T * 2 + x), blink=blink(T, abs(z) + 3), prop=None); fh = p.pop('fh', None); fh and q.update(fh=(fh[0], F0 + fh[1]), over=open_((fh[0] + .6, F0 + fh[1] + 1.6), (.12 + .05 * (fh[0] - 25), 1)) if fh[1] > 80 else None); man(c, V, who, x - 2, 1, dict(q, **p), T, z, tone, 0)
FUR_ = tuple(hx(z) for z in '3a2010 b07a3c e8ba72 fff0c8'.split())
def shag(p, P_, n=3, a=1.6, seed=1):   # an outline with tufts
    P_ = np.array(P_, float); m = np.roll(P_, -1, 0); r = np.random.default_rng(seed); o = P_.mean(0); Q = []
    for u, v in zip(P_, m): Q += [q for k in range(n) for q in (u + (v - u) * k / n, u + (v - u) * (k + .62) / n + unit_((u + v) / 2 - o) * a * r.uniform(.5, 1.2) + (0, -.5 * a))]
    return p.path(Q, 0)
unit_ = AN.unit
def dog(c, V, x, T, z=0., yawn=0., eye=0., wag=0., tone=SUNNY, k=.86):   # big, shaggy, half asleep, lying across his own bit of sun; faces right
    X, Y = V.at((x, 0), z); s = V.s * kz(z); FX.shadow(AN.Pen(c), X * 4, Y * 4, 44 * s * 4, .42); c.saveLayer(None, None); br = .8 * np.sin(T * 1.7)
    with world(c, V, x, z) as p:
        p.c.scale(k, k); t_ = 7 * wag * abs(np.sin(T * 9)); p.part(shag(p, [(-34, 2), (-46, 1), (-58, 4 + .4 * t_), (-66, 13 + t_), (-58, 14 + t_), (-46, 11), (-36, 13)], 2, 2.), FUR_, 2, .7)
        q = shag(p, [(-44, 1), (-46, 10), (-39, 22), (-24, 28 + br), (-4, 29 + br), (14, 27), (28, 17), (32, 3)], 4, 1.8, 3); p.part(q, FUR_, 4.4, 1.); p.clip(q); p.fill(shag(p, [(-28, 32), (2, 32), (0, 21), (-14, 15), (-28, 21)], 3, 1.6), (150, 88, 44), .9); [p.stroke([(a, b), (a - 3, b - 3), (a - 7, b - 3.4)], .7, FUR_[1]) for a, b in ((-34, 18), (-18, 12), (-4, 15), (8, 21), (12, 12), (-26, 9), (2, 8))]; p.fill(p.path([(-50, 4), (40, 4), (40, -2), (-50, -2)]), FUR_[1], .6); p.c.restore()
        q = shag(p, [(-44, 0), (-45, 8), (-36, 16), (-23, 13), (-16, 5), (-9, 4), (-8, 0)], 2, 1.2, 4); p.part(q, FUR_, 2.4, .8); [p.part(p.tube([(16, 8 - e), (30, 4.6 - e * .4), (43 + 4 * e, 3.4)], (6.4, 5, 4.2)), FUR_, 1.6, .7, dk=e) for e in (1, 0)]; [p.stroke([(43.4 + a, 5.6), (46 + a * .5, 2.4)], .6, FUR_[0]) for a in (0, 1.6)]
        c.save(); c.translate(26, float(19 + 6 * yawn + .3 * br)); c.scale(1.12, 1.12); c.rotate(float(24 * yawn - 9 * (1 - yawn))); o = np.radians(-42 * yawn); R = lambda a, b: v2(4 + (a - 4) * np.cos(o) - (b + 1) * np.sin(o), -1 + (a - 4) * np.sin(o) + (b + 1) * np.cos(o))   # R turns the lower jaw
        if yawn > .05: q = p.path([(4, 1), (22, 3), R(20, -3), R(6, -3)], 0); p.fill(q, (96, 26, 40)); p.part(p.tube([R(7, -1.6), R(14, -.6), R(22, 1 + 2 * yawn)], (2., 2.6, 1.9)), 'rose', 1, .4, .7)
        p.part(shag(p, [R(-9, -2), R(4, -1.4), R(14, -1.8), R(20, -1.6), R(20.6, -4), R(12, -7), R(2, -9), R(-7, -8)], 2, .9, 6), FUR_, 1.6, .6); yawn > .3 and p.fill(p.path([R(17, -2), R(18.2, 1), R(19.4, -2)]), (255, 250, 236))
        q = shag(p, [(-11, -4), (-11, 8), (-5, 16), (4, 17.4), (11, 13), (15, 9.4), (23, 8.4), (25, 4), (23, -1.2), (12, -1.6), (2, -2)], 2, 1.1, 8); p.part(q, FUR_, 2.8, .8); yawn > .3 and p.fill(p.path([(19.4, -.8), (20.4, -4), (21.8, -.8)]), (255, 250, 236)); p.clip(q); p.dot(20, 1.6, 6.4, FUR_[3], .8, 4); p.c.restore()
        p.part(p.path([(20.6, 9.2), (24.6, 9.4), (26, 6), (22.6, 4.8)], 1), 'dark', .8, .5); p.stroke([(22.6, 4.8), (21.6, 1.8), (16, 1)], .6, FUR_[0]); e_ = eye * (yawn < .3)
        if e_ > .1: p.dot(11, 9.4, 1.8, (40, 20, 14), 1, 1.8 * e_); p.dot(11.5, 10, .5, (255, 255, 255)); p.stroke([(8.4, 9.4 + e_), (10.8, 10.4 + e_), (13.6, 9.2 + e_)], .9, FUR_[0])
        else: p.stroke([(8.6, 9.6), (11, 8.2), (13.4, 9)], .95, FUR_[0])
        p.part(shag(p, [(-3, 15.4), (-10, 13), (-14, 3), (-12, -8), (-6, -9.6), (-1, 0), (1, 9)], 2, .8, 9), ((40, 20, 14), (110, 62, 34), (156, 92, 48), (206, 140, 84)), 2, .7); c.restore()
    AN.wash(c, tone, (0, (Y - 40 * s) * 4), (0, Y * 4)); c.restore()
def orb(p, x, y, r, a):   # leather, four colours, rolled a hundred times
    q = p.path([v2(x, y) + A(i) * r for i in range(0, 360, 20)], 1); p.part(q, 'red', 0, 0); p.clip(q); [p.fill(p.path([v2(x, y), v2(x, y) + A(a + i * 60) * r * 1.4, v2(x, y) + A(a + i * 60 + 30) * r * 1.6, v2(x, y) + A(a + i * 60 + 60) * r * 1.4]), M[k][2]) for i, k in enumerate(('red', 'cream', 'teal', 'cream', 'must', 'cream'))]; [p.stroke([v2(x, y), v2(x, y) + A(a + i * 60) * r], .12 * r, M['dark'][0], .8) for i in range(6)]; p.dot(x, y, .2 * r, M['cream'][2]); p.c.save(); p.c.clipPath(AN.moved(q, -.3 * r, .32 * r), skia.ClipOp.kDifference, True); p.c.drawColor(C4((50, 16, 60), .38)); p.c.restore(); p.c.restore(); p.stroke(q, .12 * r, M['dark'][0])
# ---- the shots.  Light: the same afternoon as in fame.py
SHADE = (((60, 60, 120), .22), ((40, 34, 90), .30), ((24, 16, 60), .46)); AN.MOOD.update(laugh=(0, -.3, 1.2, 'open', 'flush'), glad=(1., -.4, .9, 'smile', 'flush'), mask=(1.12, -.75, .8, 'smile', 'sweat'), mask2=(1.12, -.75, .8, 'small', 'sweat'), still=(.62, -.35, .1, 'line'))
def crowd(c, V, T, z=62, x0=-460, x1=700, step=25, seed=0, focus=None, back=0, tone=SUNNY, joy=1.):   # they have waited since morning. focus = what they look at
    R = np.random.default_rng(seed + 7).uniform(0, 1, (120, 4))
    for i, x in enumerate(np.arange(x0, x1, step)):
        a, b, k, f = R[i % 120]; who = FOLK[(i * 3 + seed) % 10]; x += 9 * (k - .5); hop = 3 * max(0, np.sin(T * 6 + 9 * f)) * (k > .5) * (who not in ('gran', 'dyer')); d = 1 if (focus or 0) > x else -1
        body(c, View(V.cx, V.cy + hop * kz(z), V.s) if hop else V, T * joy, who, x, z + 8 * (f - .5), d if not back else 1, ('up', 'wave', 'clap', 'hats', 'wave' if back else 'point')[int(b * 4.99)], tone, .28, yaw=180 if back else 0, i=i, **({'mood': 'smile'} if joy < .5 else {}))
def heads(c, T, at, soft_=5, dx=0.):   # backs and hands close to the lens
    with soft(c, soft_), big(c) as p:
        for i, (x, y, k) in enumerate(at): p.c.save(); p.c.translate(float(x + dx), float(y)); p.c.scale(k, -k); fame.person(AN.Pen(p.c, -1, .5), T + i, back=1, **{**fame.CROWD[(i * 3) % 8], 'H': 96, 'hl': (-17, 111 + 4 * np.sin(T * 9 + i)) if i % 2 else (-10, 41), 'hr': (17, 112 + 4 * np.sin(T * 9 + i + 2))}); AN.wash(p.c, SHADE, (0, 110.), (0, 0)); p.c.restore()
def sunblur(c, V, T, r=9, f=None):
    with soft(c, r): bg(c, V, T); f and f()
    with big(c) as p: p.glow(120, 20, 260, (255, 226, 150), .35)
BX = lambda q: 3 + 169 * (1 - min(1, q / 2.1)) ** 2   # the ball slows down and stops against the dog's paw
def boys(c, V, T, px, pip, jx=None, jory=None):
    jory and one_(c, V, 'jory', jx, -1, jory, T, 6, SUNNY); one_(c, V, 'pip', px, -1, pip, T, 0, SUNNY)
def play(c, V, T, q, yawn=0., eye=0., wag=0., b=1):   # the corner where it happens: the dog, the ball
    dog(c, V, -48, T, 0, yawn, eye, wag)
    if b: X, Y = V.at((BX(q), 0), -6); FX.shadow(AN.Pen(c), X * 4, Y * 4, 6.5 * V.s * 4, .4)
    if b:
        with world(c, V, 0, -6) as p: orb(p, BX(q), 6.2 + 5 * abs(np.sin(q * 9)) * max(0, 1 - q / .9), 6.2, np.degrees(BX(q) / 6.2) * -1)
def ball(c, u, q, T):   # the ball rolls off, the boy after it, and the boy stops dead. The dog only yawns
    e = ease((q - .3) / 1.8); V = View(lerp(24, 4, e), 6, 1.40 + .14 * e); bg(c, V, T); y = pulse_(q, 2.7, 3.9); rag(c, V, -110, 1, dict(mood='calm', look=(.8, -.5), nh=(9, 42)), T, 26, SHADE)
    s = ease(min(1, q / 1.75)); px = lerp(236, 66, min(1, q / 1.75) * .72 + .28 * s); stop = ease((q - 1.55) / .18); k = max(0, q - 1.7)
    r = dict(walk(q * 3.3, 'pip'), lean=15, nh=(18 + 8 * np.sin(q * 20), 48), fh=(10 - 8 * np.sin(q * 20), 50)); f = dict(P(), hip=(-5, 42), lean=-13 + 4 * ease(k / .8), nf=(-14, 0), ff=(13, 0), nh=(14, 58), fh=(19, 62), head=4)
    pip = dict(r, mood='glad', look=(.6, -.5)) if stop < .5 else dict(f, mood='fear' if k < 1.4 else 'worry', look=(.8, -.6), nh=(13 + .6 * np.sin(T * 30), 57), wind=.6 * np.exp(-3 * k)); 0 < k < .5 and dust(c, V, px - 8, k / .5)
    play(c, V, T, q, y, 1. if 2.05 < q < 2.6 else 0., .3 * (q > 2.2)); boys(c, V, T, px, pip); motes(c, V, T)
def pulse_(q, a, b): return float(np.clip(min((q - a) / .35, (b - q) / .35), 0, 1) ** .7) if a < q < b else 0.
def dust(c, V, x, a):
    with big(c) as p: FX.puffs(p, *V.at((x, 1), -4), 20 * V.s, a, 7, 3, -.6, .2, ((150, 104, 96), (214, 170, 140), (244, 212, 176), (255, 238, 210)), size=.2, flat=.25)
def motes(c, V, T, n=16):
    with big(c) as p: p.glow(110, -10, 240, (255, 232, 170), .30); fame.confetti(p, T, n)
def dont(c, u, q, T):   # BROTHER: Don't be such a dain!
    t = lev(46, T); V = aim(24 + 4 * u, 48, 2.02 + .08 * u, 128); bg(c, V, T); lau = q > AT[46] - st_('dont') + d_(46); h = 2.2 * abs(np.sin(T * 9)) * (lau or t > .1); on = ease((q - .25) / .25); F_ = (lerp(10, 29, on), lerp(42, 61, on) + h)   # one hand points at the small one, the other holds his belly
    play(c, V, T, 9, 0, .5 if q < 1 else 0, .4)
    boys(c, V, T, 62, dict(P(), mood='worry' if q < .5 else 'sad', head=10 * ease((q - .5) / .4), look=(.5, -1), nh=(12, 47), fh=(8, 46), lean=4, nf=(-5, 0), ff=(6, 0)), 104, dict(P(), hip=(-2, 45 - .5 * h), lean=-5 - 1.5 * h + 11 * (t > .1), mood='laugh' if t > .25 or lau and int(T * 5) % 3 else 'joy', nh=(5, 46 + h), fh=F_, over=lambda p, *a: on > .3 and p.part(p.tube([v2(*F_) + (1, .4), v2(*F_) + (1 + 5.4 * on, .4 - on)], (1.15, .8)), "skin", .8, .3), nf=(-10, 0), ff=(8, 0), look=(.6, -.5), head=-3 - 2 * h))
    motes(c, V, T)
st_ = lambda n: sys.modules['part3_anime' if 'part3_anime' in sys.modules else '__main__'].st3(n); nn = lambda n: sys.modules['part3_anime' if 'part3_anime' in sys.modules else '__main__'].n3(n)
def hood(c, x, y, z, part, T, tint=(255, 255, 255), a=0.):   # the hood of the big face: part 0 behind it, part 1 round it
    m = M['rag']; w = 2 * np.sin(T * 1.3)
    with big(c) as p:
        p.c.translate(240 + x, 150 + y); p.c.scale(z, z); p.c.translate(-240, -150); out = p.path([(240, -14), (180, 0), (138, 52), (122, 128), (122, 196), (96, 238), (30, 268), (-20, 330), (500, 330), (450, 268), (384, 238), (358, 196), (358, 128), (342, 52), (300, 0)], 1); hole = p.path([(238, 34), (196, 48), (170, 92), (163, 150), (170, 206), (196, 250), (240, 272), (284, 250), (310, 206), (317, 150), (310, 92), (282, 48)], 1)
        if not part: p.fill(out, tuple(.5 * v for v in m[0])); return
        sh_ = p.path([(150, 30), (330, 30), (330, 112), (296, 88), (240, 78), (186, 92), (176, 160), (190, 240), (150, 240)], 1); p.clip(hole); p.fill(sh_, (24, 12, 40), .40); p.c.restore()
        q = skia.Op(out, hole, skia.PathOp.kDifference_PathOp); p.part(q, 'rag', 11, 2.2, 2.6); p.clip(q)
        for L in ([(214, 4), (166, 50), (146, 130), (150, 200)], [(262, 6), (316, 54), (334, 130), (330, 200)], [(190, 14), (150, 70), (134, 150)], [(150, 214), (120, 262), (70, 300)], [(330, 214), (366, 262), (410, 300)], [(196, 262), (180, 300)], [(284, 262), (306, 300)]): p.fill(p.tube([L[0], L[len(L) // 2], L[-1]], (.4, 3.4, .3)), m[1]); p.stroke([v2(*o) + (3, 0) for o in L], .7, m[3], .5)
        for i in range(9): o = v2(364 + 5 * i, 226 + 2.6 * i + 30 * (i % 2)); i % 2 == 0 and p.stroke([o, o + (3, 7)], 1.2, M['sand'][2], .8)
        p.c.restore(); p.stroke(hole, 1.6, m[0])
        a > 0 and p.c.drawPath(q, skia.Paint(AntiAlias=True, Color=C4(tint, a)))
def under(c, x, y, z, T, tone, rim_, tint=(20, 10, 50), a=.28, **k): hood(c, x, y, z, 0, T); face(c, 'dain', x, y, z, tone, rim_, 1., mend=1., **k); hood(c, x, y, z, 1, T, tint, a)
def word(c, u, q, T):   # DAIN (telling): They hadn't forgotten me. He gives the ball back all the same, and gently
    n = AT[47] - st_('word') + WORD[47] - .55
    if q < n:   # it goes in, and nothing in his face moves but the eyes
        sunblur(c, View(-90, 0, 2.), T); k = q / n; under(c, 0, 6 - 4 * k, .98 + .06 * k, T, DIM(.36, .12, (20, 12, 50)), None, lid=.7 if q < .35 else 0. if q < .47 else .5, look=5 if q < .9 else 0 if q < n - .9 else -3, brow=.6 if q < .5 else .3, mouth=0); motes(c, None, T, 10); return
    k = q - n; V = aim(8 + 3 * u, 42, 2.2 + .06 * u, 128); bg(c, V, T); g = ease(k / .9); r = ease((k - .9) / .6); got = ease((k - 1.6) / .5); px = lerp(66, 49, ease((k - .7) / .7)); dog(c, V, -92, T, 34, 0, .8 if k > 1.8 else 0, .8 * (k > 1.6)); bx, by = lerp(lerp(13, 26, g), 34, got), lerp(lerp(10, 23, g), 26, got); w_ = walk((k - .7) * 1.7, 'pip'); st = .7 < k < 1.4
    one_(c, V, 'jory', 104, -1, dict(P(), mood='worry' if k > .9 else 'calm', nh=(8, 40), look=(.8, -.4), head=6), T, 20, SUNNY)
    rag(c, V, -10, 1, dict(KNEEL, nh=(lerp(18, 32, g) - 4 * got * (k > 2.2), lerp(16, 16.5, g)), fh=(14, 24), lean=9, head=7, mood='still', look=(.8, -.1)), T, 0, SUNNY)
    with world(c, V) as p: orb(p, bx, by, 6.2, 40 - 60 * g)
    hx_ = (px - bx - 4) / .54; one_(c, V, 'pip', px, -1, dict(w_ if st else P(), nh=(lerp(9, hx_ - 6, r), lerp(44, by / .54 - 4, r)), fh=(lerp(4, hx_ - 6, r), lerp(44, by / .54 + 7, r)), lean=6 * r, mood='worry' if k < 1.2 else 'calm' if k < 2. else 'glad', look=(.7, .5 if k > .9 else -.4), head=-4), T, 0, SUNNY); motes(c, V, T)
def parade(c, u, q, T):   # the real heroes. Young, shining, and every window shouts their names
    v = STEP_ * .92; x = v * q; V = View(2 + 30 * q, 7, 1.04); bg(c, V, T, 1., -3400); a = x - 112; crowd(c, V, T, 88, -300, 420, 27, 3, a + 60); crowd(c, V, T, 60, -300, 420, 31, 0, a + 60); road(c, V, T)
    flowers(c, V, T, q, far=1)
    for who, dx, z, f, k in (('seris', -262, 4, .62, dict(mood='smile', look=(.2, .1), nh=(17, 55))), ('voss', -130, 14, .37, dict(mood='focus', look=(.3, 0))), ('aldric', 0, -4, 0, dict(mood='smile', nh=(15, 54), fh=(25 + 6 * np.sin(T * 7), 93), head=-4, look=(.6, .1)))): rider(c, V, who, a + dx, T, .92 * q + f, z, SUNNY, **k)
    flowers(c, V, T, q); heads(c, T, ((-4, 352, 1.5), (60, 372, 1.6), (430, 366, 1.6), (492, 350, 1.55)), 4, -5 * q + 12)
    with big(c) as p: p.glow(100, -10, 260, (255, 232, 170), .30); fame.confetti(p, T * 1.2, 70)
def road(c, V, T):   # what has already been thrown
    with big(c) as p:
        for a, b, k, f in np.random.default_rng(15).uniform(0, 1, (170, 4)): X, Y = V.at((-300 + 800 * a, 0), -46 + 92 * b); r = (1. + 1.2 * k) * V.s; -5 < X < 485 and p.dot(X, Y, r, ((236, 90, 90), (255, 214, 110), (255, 244, 236), (246, 150, 176))[int(f * 3.99)], .95, r * .42)
def flowers(c, V, T, q, n=14, far=0):   # thrown out of the crowd, they turn over once and fall in front of the horses
    with big(c) as p:
        for i, (a, b, k, f) in enumerate(np.random.default_rng(6).uniform(0, 1, (n, 4))):
            t = (q * .8 + a) % 1.35
            if t > 1 or (56 - 84 * t > 0) != bool(far): continue
            X, Y = V.at((V.cx - 230 + 460 * b + 50 * t * (k - .5) * 2, 74 + 150 * t * (1 - t) * (.6 + k) - 74 * t), 56 - 84 * t); r = 2.7 * V.s; g = 400 * t * (f - .5) + 90 * f; p.stroke([v2(X, Y), v2(X, Y) + A(g) * 3.4 * r], .55 * r, (60, 120, 60)); [p.dot(*(v2(X, Y) + A(g + w) * .72 * r), .62 * r, ((236, 80, 84), (255, 250, 240), (250, 160, 186))[i % 3]) for w in range(0, 360, 72)]; p.dot(X, Y, .5 * r, (255, 210, 90))
def wave(c, u, q, T):   # ALDRIC, a little from below. A hero's smile
    v = STEP_ * .8; x = v * q; V = aim(x + 20, 146 - 3 * u, 1.92 + .10 * u, 122); bg(c, V, T, 1., 1700); crowd(c, V, T, 78, x - 160, x + 260, 27, 5, x + 40)
    flowers(c, V, T, q, 9, 1); rider(c, V, 'aldric', x, T, .8 * q, 0, SUNNY, mood='smile' if q < 1.5 or q > 2.7 else 'grin', nh=(15, 54), fh=(27 + 7 * np.sin(q * 7.2), 92 + 2 * np.cos(q * 14.4)), head=-5 + 2 * np.sin(q * 1.8)); flowers(c, V, T, q, 9)
    with big(c) as p: p.glow(130, -10, 260, (255, 236, 180), .45); fame.confetti(p, T * 1.2, 50, seed=9)
GH = ((244, 38), (260, 41), (275, 54), (286, 72), (292.5, 94), (293.5, 114), (291.5, 132), (294, 146), (300, 152))   # the one grey hair: from the parting down the temple with all the others, and only its tip stands off
def hair_(p, P_, k=1.): P_ = [v2(*a) for a in P_]; n = len(P_); w = np.interp(np.arange(n), (0, 2, n - 3, n - 1), (.5, 1, 1, .15)) * k; p.fill(p.tube(P_, w * 1.9 + .25 * k), (74, 66, 96)); p.fill(p.tube(P_, w * 1.25), (186, 196, 220)); p.fill(p.tube([a + (.35 * k, -.35 * k) for a in P_], w * .5), (255, 255, 255))
def gauntlet(p, x, y, k=1., rot=0., pinch=1.):   # his hand in leather and steel; (x, y) = where finger and thumb meet. y down
    c = p.c; c.save(); c.translate(float(x), float(y)); c.scale(k, k); c.rotate(float(rot)); g = 5 * (1 - pinch); f_ = lambda P_, r, dk=0: p.part(p.tube(P_, r), 'leather', 2, .8, 1.6, dk=dk)   # the brown glove he waves with
    p.part(p.path([(74, 56), (96, 34), (170, 92), (420, 330), (330, 420), (118, 144)], 0), 'steel', 8, 2, 2.4); [p.stroke([(70 + d, 66 + 1.04 * d), (106 + d * 1.05, 38 + .82 * d)], 1.6, M['steel'][0], .7) for d in (16, 34, 54, 78, 104)]; p.stroke([(72, 60), (99, 31)], 7, M['gold'][0]); p.stroke([(72, 60), (99, 31)], 4.6, M['gold'][2]); [f_([(70 + 3 * i, 22 + 3 * i), (56 + 8 * i, -4 + 2 * i), (34 + 13 * i, -22 + 3 * i), (22 + 16 * i, -26 + 5 * i)], (8.4, 7.6, 6.6, 5), i > 1) for i in (2, 1, 0)]
    f_([(66, 52), (46, 40 + g), (22, 22 + g), (2, 3 + g)], (10, 8.6, 7.2, 5.4)); f_([(62, 26), (40, 6 - g), (18, -5 - g), (0, -2 - g)], (9, 8, 7, 5.2)); q = p.path([(50, 20), (72, 8), (98, 24), (100, 48), (80, 66), (56, 54)], 1); p.part(q, 'steel', 5, 1.6, 2.2); p.stroke([(56, 22), (74, 14), (94, 27)], 1.8, M['gold'][2]); c.restore(); return q
def grey(c, u, q, T):   # one grey hair in the gold. He pulls it out, and he is frightened
    see, up_, pull = .75, 1.25, 1.95; sunblur(c, View(20 * q, 20, 2.1), T, 10); h = max(0, q - pull); z = 1.12 + .05 * u + .05 * ease(h / 1.2); x, y = -10, 15; J = lambda a, b: v2(240 + x + (a - 240) * z, 150 + y + (b - 150) * z); jerk = 3 * np.exp(-9 * h) * (h > 0); y -= jerk
    f = dict(lid=.6, mouth=3, brow=.1, look=0) if q < .5 else dict(lid=.62, mouth=3, brow=.1, look=6) if q < see + .1 else dict(lid=.95, mouth=0, brow=1.1, look=6) if q < pull - .12 else dict(lid=.0 if h < .14 else .4, mouth=7, brow=.9, look=6) if h < .3 else dict(lid=1., mouth=0 if h < .8 else 7, brow=1.2, look=6)
    face(c, 'aldric', x, y, z, DIM(.0, .16, (60, 20, 60)), (255, 236, 170), **f); on = ease((q - .30) / .35); mv = ease((q - up_) / .45); dn = ease((h - .1) / .5)
    hold = J(*GH[5]) + (1, 0); a0, a1 = v2(320, 300), v2(338, 170); g = a0 * (1 - on) + a1 * on; g = g * (1 - mv) + hold * mv; g = g + (v2(336, 118) - g) * dn; tr = .7 * np.sin(T * 41) * (h > .5); g = g + (tr, 0); pin = ease((q - pull + .32) / .2)
    with big(c) as p:
        if h <= 0: tug = 2.2 * pin * ease((q - pull + .1) / .1); hair_(p, [J(*a) + (tug * max(0, 1 - abs(i - 5) / 3) + (i > 6) * .8 * np.sin(T * 3 + i), 0) for i, a in enumerate(GH)], .92); p.glow(*J(*GH[3]), 30, (226, 238, 255), .9 * max(0, 1 - abs(q - .32) / .28))
        else: s_ = 12 * np.cos(h * 6) * np.exp(-1.2 * h); hair_(p, [g + (-3 * dn, -9 * dn), g] + [g + (s_ * (i / 8) ** 1.5 - 7 * np.sin(i * .42), 15 * i) for i in range(1, 9)], .92)
        R_ = 14 * (1 - mv) - 8 * dn; gauntlet(p, g[0], g[1], .92, R_, pin)
    if on > .3 and mv < .7:   # in the steel on the back of his hand: himself, very small, and the hair
        c.save(); m = skia.Matrix(); m.setTranslate(float(4 * g[0]), float(4 * g[1])); m.preRotate(R_); m.preScale(4 * .92, 4 * .92)
        q_ = AN.Pen(c).path([(53, 21), (72, 11), (95, 26), (97, 47), (80, 62), (58, 52)], 1); q_.transform(m); c.clipPath(q_, True)
        ct = m.mapXY(77, 34); k = .27; c.saveLayer(None, skia.Paint(Alphaf=float(min(1, 2 * (on - .3)) * .80))); face(c, 'aldric', ct.x() / 4 - 240, ct.y() / 4 - 150 + 8, k, DIM(.10, .30, (90, 100, 150)), **f)
        with big(c) as p: J2 = lambda a: v2(ct.x() / 4 + (a[0] - 240) * k, ct.y() / 4 + 8 + (a[1] - 150) * k); hair_(p, [J2(a) for a in GH], .55)
        c.restore(); c.restore()
    motes(c, None, T, 14)
def low(c, u, q, T):   # ALDRIC (low): The gold has stopped. The smile stays on for the crowd
    t = lev(48, T); n = AT[48] - st_('low') + WORD[48] - 1.15; x = STEP_ * .62 * q; b = ease((q - .05) / .6)
    if q < n:
        V = aim(x + 56, 134, 1.96 + .08 * u, 124); bg(c, V, T, 1., 2500); crowd(c, V, T, 96, x - 130, x + 240, 27, 9, x + 40)
        up_ = 44 * (1 - ease(q / 1.5)); rider(c, V, 'voss', x + 88 - up_, T, .62 * q + .4 - up_ / STEP_, 26, SUNNY, hl=-6, mood='calm' if q < 1.1 else 'worry' if q > n - .8 else 'focus', look=(-.9, -.1), lean=0, head=-3 * b)
        rider(c, V, 'aldric', x - 8, T, .62 * q, -4, SUNNY, hl=-24, mood='mask' if t < .12 else 'mask2', lean=4 + 19 * b, bend=12 * b, head=-9 * b, look=(1., .1), nh=(20, 54), fh=(26, 46), blink=0); flowers(c, V, T, q, 6); motes(c, V, T, 26); return
    k = q - n; sunblur(c, View(x, 24, 2.2), T, 10, lambda: crowd(c, View(x, 24, 2.2), T, 40, x - 120, x + 130, 30, 9)); face(c, 'aldric', -6, 9 - 4 * k / 3, 1.10 + .03 * k, DIM(.06, .30, (50, 16, 60)), (255, 236, 170), lid=.9 if (k * .8) % 1 < .93 else .0, brow=.9, look=6 if k < 1.5 else 3, mouth=1 if t > .22 else 3); motes(c, None, T, 14)
BLUE = ((170, 214, 255), .30), ((60, 90, 200), .22), ((14, 16, 60), .46)
def lifted(p, T, a, n=46, seed=4, y0=276, h=210, x0=0, w=480, gap=0):   # petals and pebbles leave the ground as long as he can't let go. a = how far, gap = room left free for a face
    for i, (x, b, k, f) in enumerate(np.random.default_rng(seed).uniform(0, 1, (n, 4))):
        l = max(0, a * (1.15 + .5 * f) - .5 * f); X = x0 + w * x + gap * (2 * (x > .5) - 2 * x) + 2.4 * np.sin(T * 2 + 9 * f) * l; Y = y0 - 10 * b - h * (.25 + .75 * k) * l; r = 1.6 + 3.2 * k * f; g = 60 * T * (f - .5) * l + 360 * f
        if i % 3: p.part(p.path([v2(X, Y) + A(g + w_) * r * m for w_, m in zip(range(0, 360, 60), (1, .8, 1.1, .85, 1, .9))]), ((24, 20, 52), (70, 66, 116), (124, 122, 168), (190, 220, 255)), r * .5, r * .3, .9)
        else: p.fill(p.tube([v2(X, Y) - A(g) * r * 1.5, v2(X, Y), v2(X, Y) + A(g) * r * 1.5], (.1, r * .8, .1)), ((240, 110, 130), (255, 214, 120), (250, 240, 246))[i % 9 // 3])
def blaze(p, X, Y, T, a, k=1.):   # his strength round the whole fist and up the wrist: flat tongues of blue, one shape inside the other, always rising. (X, Y) = the middle of the fist
    if a <= .03: return
    for w, col, al in ((1.20, (40, 76, 206), .75), (.80, (82, 146, 255), .85), (.40, (196, 230, 255), .9)):
        O = skia.OpBuilder()
        for i, o in enumerate(np.linspace(-1, 1, 11)):
            f = .5 + .5 * np.sin(T * (6.5 + i % 3) + 2.4 * i); L = (62 + 56 * (i % 2) + 34 * f) * (1.1 - .35 * o * o) * (.35 + .65 * a) * (.55 + .45 * w); b = v2(X + 30 * o, Y + 26 - 24 * o * o); m = v2(X + (42 + 10 * a + 7 * (i % 2)) * o, Y - 8 - 22 * (i % 2)); O.add(p.tube([b, m, m + (3 * np.sin(T * 5 + i), -L * .55), m + ((16 if i % 2 else 5) * o + 5 * np.sin(T * 5 + i - 1), -L)], np.array((19, 17, 8, .2)) * w * (.5 + .5 * a) * k), skia.PathOp.kUnion_PathOp)
        p.fill(O.resolve(), col, al * min(1, 1.5 * a))
    for i, (b, d, e) in enumerate(np.random.default_rng(6).uniform(0, 1, (14, 3))): v = (T * (.8 + e) + b) % 1; x = X + (d - .5) * 170 * k; y = Y + 20 - 190 * v * a; l = 15 * (1 - v) * (.5 + e); p.fill(p.tube([(x, y + l), (x + 2 * np.sin(T * 6 + i), y), (x, y - l)], (.2, 3.4 * (1 - v) + .2, .1)), ((110, 170, 255), (220, 240, 255))[i % 2], .8 * a)
def fist(c, u, q, T, f, a, sh=0.):   # the hand he is telling to stay where it is
    k = [float(np.clip(.22 + 5. * f - 1. * i, .22, 1)) for i in range(4)] + [float(np.clip(5. * f - 3.2, 0, 1))]; V = View(-60, 0, 2.6); sunblur(c, V, T, 11, lambda: crowd(c, V, T, 44, -170, 90, 27, 12, 60, 1)); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4(tuple(lerp(230, v, .35 + .65 * a) for v in (96, 100, 176)))))
    with big(c) as p: p.glow(240, 160, 200, (70, 120, 255), .75 * a); lifted(p, T, a, 34, 5, 262, 250); blaze(p, 240, 154, T, a)
    c.save(); c.translate(0, 128); c.rotate(180, 960, 540); hand(c, FI.grasp, 240 + sh * np.sin(T * 80), 180 + 2 * np.sin(T * 1.3), 1.36, k, tone=(((190, 220, 255), .08 + .22 * a), ((60, 80, 180), .10 + .08 * a), ((10, 14, 50), .42)))
    with big(c) as p:   # the sleeve of the cloak falls round his wrist
        w_ = p.path([(211, 201), (206, 212), (205, 230), (203, 264), (277, 264), (275, 230), (274, 212), (269, 201), (254, 196), (226, 196)], 1); p.part(w_, 'wrap', 6, 1.6, 1.8); p.clip(w_); [(p.stroke([(200, y), (240, y + 5), (280, y - 3)], 1.1, M['wrap'][0], .85), p.stroke([(200, y + 1.6), (240, y + 6.6), (280, y - 1.4)], 1.3, M['wrap'][3], .8)) for y in range(196, 266, 9)]
        for l in ([(233, 188), (238, 204), (229, 216), (238, 232), (231, 250), (236, 266)], [(229, 216), (219, 222), (216, 234)], [(238, 232), (250, 238), (254, 250)]): e = p.path(l, 0, False); FX.plus(p, p.tube(l, [2.2] * len(l)), (255, 170, 50), .35, 2.); p.stroke(e, 3., (84, 34, 16), 1, 0); p.stroke(e, 2.1, (246, 180, 62), 1, 0); p.stroke(e, .8, (255, 246, 190), 1, 0)   # the mended cracks
        p.c.drawColor(C4((20, 20, 80), .18)); p.c.restore()
        q_ = p.path([(192, 238), (240, 247), (290, 236), (310, 270), (330, 370), (150, 370), (172, 270)], 1); p.part(q_, 'rag', 6, 1.6, 1.8); p.clip(q_); [p.fill(p.tube([(a_, 244), (a_ + b_, 266), (a_ + 2 * b_, 300)], (.4, 3, .5)), M['rag'][1]) for a_, b_ in ((214, -10), (240, 1), (266, 11))]; p.c.drawColor(C4((20, 20, 80), .30)); p.c.restore()
    c.restore()
    with big(c) as p: lifted(p, T, a, 16, 8, 290, 280)
def one(c, u, q, T):   # DAIN (telling): I could have ended it right there. Nobody looks round
    L = nn('one'); a, b = .34 * L, .66 * L; k = ease(q / (.8 * L)); shake(.3 + 1.1 * k)
    if q < a:
        V = View(-32 + 10 * q, 2, 1.62 + .04 * q); bg(c, V, T, 1., -1500); x = STEP_ * .5 * q; rider(c, V, 'aldric', x - 6, T, .5 * q, 66, SUNNY, mood='smile', fh=(25 + 6 * np.sin(T * 7), 92), nh=(15, 54)); crowd(c, V, T, 34, -64, 170, 25, 2, x, 1)
        with big(c) as p: c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeLinear([(40, 0), (330, 0)], [C4((70, 66, 130)), C4((255, 250, 240))]))); X, Y = V.at((-96, 0)); p.glow(X, Y - 40, 110, (70, 120, 255), .5 * k); lifted(p, T, .55 * k, 22, 3, Y + 6, 90, X - 70, 150)
        rag(c, V, -96, 1, dict(P(), nh=(6, 37), fh=(-2, 40), lean=3, head=5, mood='cold' if q < .7 else 'grim', look=(.9, .4), wind=.1 + .2 * k), T, -8, SHADE); motes(c, V, T, 20)
    elif q < b: v = (q - a) / (b - a); fist(c, u, q, T, ease(v / .8), .30 + .6 * v, .5 * v)
    else:
        v = (q - b) / (L - b); V = View(-20, 0, 2.2); sunblur(c, V, T, 10, lambda: crowd(c, V, T, 44, -140, 120, 27, 12, 60, 1)); c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4((104, 106, 184))))
        with big(c) as p: p.glow(240, 170, 260, (60, 110, 255), .6 + .3 * v); lifted(p, T, .9 + .1 * v, 30, 6)
        under(c, 0, 8 - 5 * v, 1.12 + .08 * v, T, DIM(.34, .30, (8, 8, 40)), None, (20, 24, 90), .36, lid=.62 if v < .3 else .5, brow=-1.2, look=0, mouth=0 if v < .62 else 4, power=round(.3 + .7 * v, 1))
        with big(c) as p: beam(p, [(120, 290), (360, 290), (420, 60), (60, 60)], (80, 140, 255), .20, 26); lifted(p, T, .9 + .1 * v, 18, 9, 300, 300, gap=88)
KN = (.22, .46, .72)   # short, short, long
def knock(c, u, q, T):   # from under the street, very soft. And the hand opens
    if q < 1.32:
        b = sum(np.exp(-max(0, q - t) * f) * (q >= t) * a for t, f, a in zip(KN, (13, 13, 5), (.7, .7, 1.))); j = b * np.sin(T * 88); shake(.2 + 1.5 * b); V = View(-150, -34, 3.1); bg(c, V, T)
        X, Y = 214, 200
        with big(c) as p:
            pd = lambda k: p.path([(X + k * 96 * np.cos(w) * (1 + .13 * np.sin(3 * w + 1)), Y + k * 23 * np.sin(w) * (1 + .1 * np.sin(5 * w))) for w in np.linspace(0, 6.283, 30)[:-1]], 1); p.fill(pd(1.05), (96, 62, 96)); p.fill(pd(1.), (92, 140, 196)); p.clip(pd(1.)); grad(c, (100, Y - 24, 330, Y + 24), ('f4dcc0', '9cc8ea', '4c8ccc')); p.fill(p.path([(150, Y - 24), (176, Y - 24), (180 + 9 * j, Y + 12), (152 + 9 * j, Y + 12)]), (222, 150, 120), .7); p.fill(p.path([(236, Y - 24), (276, Y - 24), (272 - 9 * j, Y + 6), (240 - 9 * j, Y + 6)]), (236, 196, 140), .7)
            for t, k in zip(KN, (.7, .7, 1.)):
                for d in (0, .10, .20):
                    r = (q - t - d) / .75
                    if 0 < r < 1: o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(X - 100 * r, Y - 24 * r, X + 100 * r, Y + 24 * r)); p.stroke(o, 2.2 * k * (1 - r) + .3, (255, 255, 255), .9 * (1 - r))
            p.c.restore()
            for i, (a, d, k, f) in enumerate(np.random.default_rng(8).uniform(0, 1, (34, 4))):   # loose stones and petals hop, each a hair late
                h = max([0] + [e * (46 * (q - t - .03 * f) - 210 * (q - t - .03 * f) ** 2) for t, e in zip(KN, (.7, .7, 1.2)) if q > t + .03 * f]) * (.5 + k); x, y = 480 * a, 186 + 78 * d; r = 1.5 + 2.6 * d * (.4 + f)
                if (x - X) ** 2 / 104 ** 2 + (y - Y) ** 2 / 27 ** 2 < 1: continue
                p.dot(x, y + r * .4, r * 1.1, (70, 30, 70), .4, r * .35); p.part(p.path([v2(x, y - h) + A(w + 60 * f) * r * (1, .75) for w in range(0, 360, 60)]), ((70, 36, 60), (150, 100, 110), (214, 170, 150), (255, 226, 190)) if i % 3 else 'rose', r * .4, r * .2, .9)
            for x, l, s_ in ((52, 60, 1), (398, 46, 2)):   # baskets of flowers on their chains
                w = 2.6 * np.sin(T * 1.6 + s_) + 9 * b * np.sin(T * 34 + s_); o = v2(x + w, l); p.stroke([(x, -10), o + (-20, 0)], 1., (80, 50, 60)); p.stroke([(x, -10), o + (20, 0)], 1., (80, 50, 60)); p.part(p.path([o + (-24, 0), o + (24, 0), o + (17, 19), o + (0, 25), o + (-17, 19)], 1), 'wood', 5, 1.4, 1.6)
                for i, (a, d, k) in enumerate(np.random.default_rng(20 + s_).uniform(0, 1, (30, 3))): e = o + (-29 + 58 * a, 4 - 22 * d * (1 - (2 * a - 1) ** 2) + 9 * (k > .8)); r = 3.6 + 3 * k; j2 = 1.6 * b * np.sin(T * 60 + i); p.part(p.path([e + (j2, 0) + A(72 * m) * r for m in range(5)], 1), ('green', 'rose', 'red', 'green', 'cream')[i % 5], 1.4, .6, .9); i % 5 in (1, 2, 4) and p.dot(*(e + (j2, 0)), r * .32, (255, 220, 110))
                for i, (a, k) in enumerate(np.random.default_rng(30 + s_).uniform(0, 1, (7, 2))): t = q - KN[2] - .3 * k; t > 0 and p.dot(x - 24 + 48 * a + 6 * np.sin(9 * t + i), l + 22 + 70 * t * t + 24 * t, 2., (246, 130, 160), 1, 1.2)
        motes(c, V, T, 8); return
    k = q - 1.32; v = ease(k / .75); fist(c, u, q, T, 1 - v, .9 * (1 - min(1, k / .95) ** 1.7), .3 * (1 - v))
ST_ = [90 + 45 * i for i in range(8)]   # eight streets run out from his statue
@lru_cache(1)
def _city():   # half a million, on one round plate. Houses and people, painted from the far side to the near one
    r = skia.PictureRecorder(); c = r.beginRecording(skia.Rect.MakeLTRB(-60, -60, 540, 340)); p = AN.Pen(c, -1, .16); j = np.random.default_rng(12); I_ = []
    for k in np.arange(.20, .80, .060):
        n = int(6.283 * k * 215 / 14)
        for i in range(n):
            a = 360 * (i + .5 * (int(k * 100) % 2)) / n
            if min(abs((a - s + 180) % 360 - 180) for s in ST_) * k > 4.6: x, y = 240 + 212 * k * np.cos(np.radians(a)), 150 + 212 * k * .36 * np.sin(np.radians(a)); I_.append((y, 0, x, j.uniform(4.6, 6.6), j.uniform(8, 15) * (1.7 if j.uniform() > .95 else 1), int(j.integers(0, 60))))
    for m in range(1500):
        s = ST_[int(j.integers(0, 8))]; k = .06 + .76 * j.uniform(0, 1) ** .7; a = s + j.normal(0, 1.6) / k if k > .16 else j.uniform(0, 360); x, y = 240 + 212 * k * np.cos(np.radians(a)), 150 + 212 * k * .36 * np.sin(np.radians(a)); abs(x - 240) < 5 and abs(y - 199) < 5 or I_.append((y, 1, x, 0, 0, int(j.integers(0, 60))))
    I_.append((150, 2, 240, 0, 0, 0))
    for y, t, x, w, h, s in sorted(I_):
        if t == 0:
            W, R_ = fame.WALL3[s % 5], fame.ROOF3[s % 3]; p.fill(p.path([(x - w, y), (x + w, y), (x + w + 5, y + 1.6), (x - w + 4, y + 1.6)]), (60, 30, 80), .35); p.part(p.path([(x - w, y), (x + w, y), (x + w, y - h), (x - w, y - h)]), W, 1.6, .3, 1.2); p.part(p.path([(x - w - .8, y - h + .4), (x + w + .8, y - h + .4), (x + w * .55, y - h - 4.6), (x - w * .55, y - h - 4.6)]), R_, 1.4, .3, 1.2)
            [p.fill(p.path([(x + a, y - b), (x + a + 1.5, y - b), (x + a + 1.5, y - b - 2.2), (x + a, y - b - 2.2)]), (255, 214, 120) if (s + i) % 3 == 0 else (72, 80, 130)) for i, (a, b) in enumerate((a, b) for a in (-3.4, -.8, 1.8) for b in np.arange(3.2, h - 2, 3.8))]; p.fill(p.path([(x - .9, y), (x + .9, y), (x + .9, y - 2.4), (x - .9, y - 2.4)]), W[0])
            if s % 7 == 0: p.stroke([(x, y - h - 4.6), (x, y - h - 10)], .3, (80, 40, 50)); p.fill(p.path([(x, y - h - 10), (x + 4.4, y - h - 8.8), (x, y - h - 7.4)]), ((226, 60, 56), (255, 206, 84))[s % 2])
        if t == 1: C_ = ((214, 70, 64), (90, 130, 200), (250, 226, 170), (110, 160, 90), (170, 110, 180), (236, 160, 70))[s % 6]; tiny(p, x, y, C_, ((90, 50, 30), (240, 200, 110), (40, 30, 44))[s % 3])
        if t == 2: p.part(p.path([(x - 9, y + 2), (x + 9, y + 2), (x + 6, y - 8), (x - 6, y - 8)]), 'white', 2, .4); fame.statue(c, x, y - 8, .40)
    return r.finishRecordingAsPicture()
def tiny(p, x, y, col, hair, k=1.): p.dot(x + .4, y + .1, 1. * k, (60, 30, 70), .4, .35 * k); p.fill(p.tube([(x, y - .5 * k), (x, y - 1.9 * k)], (.72 * k, .5 * k)), col); p.dot(x, y - 2.9 * k, .62 * k, (244, 200, 166)); p.dot(x, y - 3.15 * k, .62 * k, hair, 1, .42 * k)
def lid(c, u, q, T):   # DAIN (telling): But half a million people were standing on the lid. He is the one who walks away
    e = ease((q - .5) / 3.2); s = 4.8 * (1.0 / 4.8) ** e; g = ease((q - 1.0) / 2.0); hx_ = 229 + 1.1 * STRIDE * .058 * q; hy = 150 + 64.1 * (1 - ((hx_ - 240) / 178) ** 2) ** .5; fx, fy = lerp(hx_, 240, e), lerp(hy - 16, 156, e); b = beat3(q, 1.2, 2.2) * (q > 1.2); shake(.4 * b * g); c.clear(C4((6, 5, 16)))   # he follows the ring road, one stride of ground for one stride of his
    with big(c) as p:
        grad(c, (-60, -60, 540, 340), ('0a0c22', '0a0818', '1c0814', '4a1016'), [0, .45, .75, 1.]); p.glow(240, 290, 300, (230, 50, 26), .8 + .4 * b); [p.dot(480 * a, 300 - (300 * d + 24 * T * (1 + k)) % 300, .5 + 1.1 * k, (255, 150, 70), .8 * g) for a, d, k in np.random.default_rng(2).uniform(0, 1, (70, 3))]
        p.c.save(); p.c.translate(240, 135); p.c.scale(s, s); p.c.translate(-fx, -fy); E = lambda r, dy=0.: (lambda z: (z.addOval(skia.Rect.MakeLTRB(240 - r, 150 + dy - r * .36, 240 + r, 150 + dy + r * .36)), z)[1])(skia.Path())
        p.glow(240, 176, 290, (255, 110, 40), (.7 + .5 * b) * g); [p.fill(E(216, dy), col) for dy, col in ((15, (24, 12, 26)), (11, (58, 26, 38)), (6, (104, 50, 48)))]; p.fill(E(216), (30, 12, 26)); FX.mcircle(p, 'lock', 240, 150, 214, T * .06, 1., .36, (1.1 + 1.1 * b) * g)
        p.fill(E(214), (222, 170, 146), 1 - .80 * g); [p.fill(p.path([(240 + 26 * np.cos(np.radians(a - 9)), 150 + 9.4 * np.sin(np.radians(a - 9))), (240 + 213 * np.cos(np.radians(a - 2.6)), 150 + 76.6 * np.sin(np.radians(a - 2.6))), (240 + 213 * np.cos(np.radians(a + 2.6)), 150 + 76.6 * np.sin(np.radians(a + 2.6))), (240 + 26 * np.cos(np.radians(a + 9)), 150 + 9.4 * np.sin(np.radians(a + 9)))]), (250, 214, 176), .9 - .72 * g) for a in ST_]
        z = E(188); z.addPath(E(170)); z.setFillType(skia.PathFillType.kEvenOdd); p.fill(z, (250, 214, 176), .9 - .72 * g); c.drawPicture(_city()); p.glow(hx_, hy - 1.5, 5 + 5 * e, (150, 200, 255), .6 + .6 * e); p.dot(hx_ + .5, hy + .1, 1.2, (50, 26, 60), .5, .4)
        p.c.restore()
    k = .058 * s; X, Y = 240 + (hx_ - fx) * s, 135 + (hy - fy) * s; rag(c, View((240 - X) / k, (Y - GY) / k, k), 0, 1, dict(walk(1.1 * q, 'kaen'), nh=(9, 40), fh=(-3, 40), mood='sad', head=8, look=(.3, -.8)), T, 0, SUNNY)   # near enough to see who it is
    with big(c) as p: c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Color=C4(tuple(lerp(255, v, g) for v in (236, 206, 214))))); bokeh(p, T, 0, (255, 190, 110), 26, .5)
