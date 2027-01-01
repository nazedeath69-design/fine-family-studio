# "She stood in front", section 8 of SCRIPT_3.md, the people's half: ri_ the thing rises and RUNA stands, ho_ he holds her, me_ he mends her. Between ho_ and me_ comes stars.py (po_).
#   f(c, u, q, T), SHOTS_, SAY_, CUES_ as everywhere. Lengths come from the voices. bare8 = DAIN without his scarf (it lies on RUNA from ho_scarf on).   python3 stands.py = self-check
from jubilee import *
from mender import run_, dainp
import mender as ME
AN.MOOD.update(numb=(1.02, -1.0, .9, 'frown'), numb_t=(1.02, -.95, .9, 'small'), numb_w=(1.0, -1.15, 1.0, 'wave', 'tear'), faint=(.52, -.55, .5, 'smile'), faint_t=(.52, -.55, .5, 'small'), gone=(0, -.25, .3, 'line'), wake=(.50, -.35, .5, 'smile'), wake_t=(.50, -.35, .5, 'small'), plead=(.95, -1.1, 1.1, 'small', 'tear'), brave=(.74, .75, -.5, 'line'), brave_t=(.74, .75, -.5, 'small'), happy=(0, -.9, .9, 'grin', 'tear'))
AT8 = lambda n: sys.modules['part8_anime' if 'part8_anime' in sys.modules else '__main__'].st8(n)
SNOW8 = tuple(hx(z) for z in '26305e 6a7cb4 a4b6e0 dfe9ff'.split()); COLD8 = tuple(hx(z) for z in '1a1a38 4a4a72 8a84a4 d8cfd8'.split()); RED8 = (255, 92, 60)
# ---- the place: the same square, now under snow
def white_(c, V, T, k=1.):   # snow lies on the stones, more of it near us
    with big(c) as p: y0, y1 = V.at((0, 0), 104)[1], 300.; y1 = max(y1, y0 + 20); c.drawRect(skia.Rect.MakeLTRB(-60, float(y0), 540, 400), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(y0)), (0, float(y1))], [C4((120, 136, 196), 0), C4((116, 132, 196), .62 * k), C4((92, 106, 170), .86 * k)], [0, .28, 1.]))); [p.fill(p.path([V.at((x + w * a, 0), z + 5 * b) for a, b in ((-1, 0), (-.4, .8), (.3, 1), (1, .1), (.4, -.5), (-.4, -.6))], 1), (190, 206, 246), .30 * k) for x, z, w in R_(8).uniform((-260, -40, 14), (260, 80, 46), (26, 3))]
def sq8(c, V, T, blur=0, mood='scared', li=0., do=None, show=0, **k):   # show = the crowd near and in colour; li = how red it burns out of the ground behind them
    def f(): sq7(c, V, T, do=do or HUSH7, mood=mood, **k); white_(c, V, T)
    def far():   # only snow: the people are far away and dark, the lanterns hardly burn
        with greyed(c, .55): sq7(c, V, T, do=HUSH7, mood='still', gap=(-999, 999))
        with big(c) as p: h0, h1 = V.at((0, 130), 300)[1], V.at((0, 0), 110)[1]; c.drawColor(C4((12, 16, 54), .46)); c.drawRect(skia.Rect.MakeLTRB(-60, -60, 540, 400), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(h0)), (0, float(max(h1, h0 + 9)))], [C4((96, 112, 176), 0), C4((96, 112, 176), .40)])))
        white_(c, V, T)
    f = f if show else far
    if blur:
        with soft(c, blur): f()
    else: f()
    if li > 0:
        with big(c) as p: p.glow(*V.at((150, 0), 90), 190 * V.s, RED8, .55 * li)
def fl8(c, V, T, wind=5.): snow(c, V, T, wind)
# ---- RUNA lies. The crack runs from her shoulder to her heart, as a bowl cracks
def crack8(light=1., gold=0., T=0.):   # light 0..1 = what still shines out of it, gold 0..1 = how much of it is painted
    def f(p, nk, U, sd, hc, hu, hs, hip, w, t, *z):
        a, b = nk - sd * 3.6 - U * 2.2, hip + U * 14.5 + sd * 3.4; g = lambda u, e: a + (b - a) * u + v2(U[1], -U[0]) * 0 + unit(v2(-(b - a)[1], (b - a)[0])) * e
        L = [g(0, 0), g(.2, 1.3), g(.38, -1.0), g(.60, 1.2), g(.78, -.7), g(1, .2)]; B = ([L[1], g(.30, 3.4)], [L[2], g(.44, -3.6), g(.56, -4.4)], [L[3], g(.72, 3.6)]); fl = .9 + .1 * np.sin(t * 7) * np.sin(t * 4.3)
        gold < 1 and p.stroke(L, 7., (70, 46, 104), .30 + .25 * light, 0)
        for l in (L, *B):
            m = .7 if l is not L else 1.; p.stroke(l, 2.5 * m, (44, 18, 36), 1., 0); light > .01 and p.stroke(l, 1.5 * m, mix_((120, 62, 52), (255, 186, 84), min(1, light * 1.5)), 1, 0); light > .05 and p.stroke(l, .8 * m, mix_((190, 110, 70), (255, 252, 226), min(1, light * fl * 1.3)), 1, 0)
        if gold > 0:
            for l, t0, t1 in ((B[0], .2, .4), (B[1], .38, .62), (B[2], .6, .8), (L, 0., 1.)):
                n = len(l) - 1; s = np.clip((gold - t0) / (t1 - t0), 0, 1) * n; i = min(int(s), n - 1); q = l[:i + 1] + [l[i] + (l[i + 1] - l[i]) * (s - i)]; s > 0 and [p.stroke(q, w_, k_, 1, 0) for w_, k_ in ((1.7, (84, 34, 16)), (1.2, (246, 180, 62)), (.5, (255, 246, 190)))]
    return f
def soot8(c, f, a=.20): c.saveLayer(None, None); f(); c.drawColor(C4((34, 28, 44), a), skia.BlendMode.kSrcATop); c.restore()
def laid(h, r, x, y): a = np.radians(r); return (float(x * np.cos(a) - y * np.sin(a)), float(h + x * np.sin(a) + y * np.cos(a)))   # a place in the world, seen from her hip, in the numbers of a pose that stands
def lie(c, V, T, x=0., h=7.5, r=-88., light=1., gold=0., z=0., tone=NIGHT7, sh=.3, **p):   # on her back, head to the left. Numbers of the pose as if she stood
    q = {**dict(hip=(0, h), nf=(-5, h - 44), ff=(6, h - 43), nh=(5, h - 5), fh=(12, h + 3), lean=0, bend=0, head=0, mood='gone', look=(.3, .2), blink=0, wind=.02, roll=r), **p}
    soot8(c, lambda: ru7(c, V, x, 1, dict(q, over=crack8(light, gold, T)), T, z, tone, sh=sh), .14); a = np.radians(r); g = max(light, .22 * (gold > 0))
    with big(c) as p: p.glow(*V.at((x + .84 * 22 * np.sin(a), .84 * (h + 22 * np.cos(a)) + 3), z), 34 * V.s, (255, 190, 100), .75 * g * (.92 + .08 * np.sin(T * 7)))
def shawl(c, V, T, x0, x1, k=1., h=14., dy=0.):   # his red scarf, spread over her
    with world(c, V, x0) as p:
        w = (x1 - x0) * k; n = 9; top = [(w * i / (n - 1), dy + h * (1 - .32 * (i / (n - 1)) ** 2) + 1.1 * np.sin(i * 1.9)) for i in range(n)]; low = [(w * i / (n - 1) + 1.2 * np.sin(i * 2.3), dy + 1.6 + 1.2 * np.sin(i * 1.3 + 1) + .2 * np.sin(T * 2 + i)) for i in range(n)][::-1]; q = p.path(top + low, 1); p.part(q, 'red', 2.6, 1.); p.folds(q, [[(w * a, dy + h * .95), (w * (a + .05), dy + h * .5), (w * (a + .02), dy + 2)] for a in (.14, .34, .55, .76)], 'red', 1.8); [p.stroke([v2(*z), v2(*z) + (.3, -2.2)], .8, M['red'][i % 2 + 1]) for i, z in enumerate(low)]
@contextmanager
def bare8():   # DAIN without his scarf: an open collar, nothing in the wind
    old, M['red'], D = M['red'], M['blue'], AN.CLOTH.drape; AN.CLOTH.drape = lambda who_, t, S, *a: [[v2(*z) for _ in P] for z, P in zip(S['roots'], D(who_, t, S, *a))] if who_[1] == 'scarf' else D(who_, t, S, *a)
    try: yield
    finally: M['red'] = old; AN.CLOTH.drape = D
def dk(c, V, x, d, p, T, z=0., scarf=1, **k):   # DAIN here: nothing on his back, both hands free
    f = lambda: man(c, V, 'kaen', x, d, dict(P(), **{**dict(prop=None, cuff=1, wind=.10, blink=blink(T, 4), mood='numb'), **p}), T, z, NIGHT7, **k)
    if scarf: f()
    else:
        with bare8(): f()
KN8 = dict(hip=(0, 17), nf=(-15, 1), ff=(-11, 1)); EDGE8 = (190, 212, 255)
def pim8(c, V, T, x, d, mood='cry', z=6., **p): who(c, V, 'pim', x, d, dict(P(), **{**dict(prop=None, hip=(0, 15), nf=(-12, 1), ff=(-9, 1), lean=10, head=10, nh=(15, 22), fh=(17, 21), mood=mood, look=(.6, -.7), wind=.06, blink=0), **p}), T, z, NIGHT7, .3)
def brush8(p, x, y, a, k=1.):   # the thin one: a red handle, a tip that is gold. (x, y) = the tip, a = where the handle points
    p.c.save(); p.c.translate(float(x), float(y)); p.c.rotate(float(a)); p.c.scale(k, k); p.part(p.tube([(5.4, 0), (15, 0), (27, 0)], (.9, 1., .7)), 'red', .5, .3, .7); p.part(p.tube([(4, 0), (6, 0)], (1.1, 1.)), 'iron', .4, .3, .6); p.part(p.path([(0, 0), (2.4, 1.1), (4.6, .9), (4.6, -.9), (2.4, -1.1)], 1), 'gold', .5, .3, .7); p.c.restore()
# ---- ho_
HX = -25.   # where he kneels; she lies in his arm, her head at his chest
def hold8(c, V, T, dp={}, rp={}, light=1., tr=0.):   # the two of them
    dk(c, V, HX, 1, dict(KN8, **{**dict(lean=15, head=20, nh=(31 + tr, 30), fh=(13, 22), look=(.5, -1), mood='numb'), **dp}), T); lie(c, V, T, 8, 8, -60, light, **{**dict(nf=laid(8, -60, 40, -6), ff=laid(8, -60, 37, -6), nh=(17, 27), fh=(3, 10), head=-4, mood='faint', look=(-.1, .7), sh=.0), **rp})
def ho_there(c, u, q, T):   # he is there. Only snow. RUNA: Look at that. I was a dain.
    t = talk_(101, T); V = aim(4, 34, 2.45 + .2 * ease(u), 142); sq8(c, V, T, 5); pim8(c, V, T, 62, -1, 'hurt' if q < 1 else 'cry'); hold8(c, V, T, dict(mood='numb' if q < 2.2 else 'numb_w'), dict(mood='faint_t' if t else 'faint', blink=blink(T, 9)), 1.); fl8(c, V, T)
def cold_(c, V, T, n=10): sq8(c, V, T, n)
def ho_mend(c, u, q, T):   # DAIN: Don't talk. I can mend it. You showed me. I can...
    t = talk_(102, T); w = P102 + part_(102, 1); cold_(c, View(40, 0, 2.2), T); sh = .5 * np.sin(q * 41) * ease(q / 2.)
    face(c, 'dain', 3 + sh, 4 + 4 * u, 1.05 + .07 * ease(u), DIM(.14, .32, (10, 14, 56)), EDGE8, mend=1., lid=.95 if q < w else .8, look=-3 if q < w * .5 else 0 if q < w else -4, mouth=(7 if t else 0), brow=1.2 if q < w else 1.4); ME.tear(c, 5, 1.08, (q - w - .2) / 1.8, 1); fl8(c, View(0, 0, 1), T)
def ho_break(c, u, q, T):   # RUNA: You always break them. You hold them too tight.
    t = talk_(103, T); b = P103 + part_(103, 1); V = aim(-10, 38, 3.65 + .12 * ease(u), 138); sq8(c, V, T, 12); hold8(c, V, T, dict(head=22), dict(mood='faint_t' if t else 'faint', look=(-.3, .9) if q < b + 2. else (.2, .5), blink=blink(T, 9)), .85 - .2 * u); fl8(c, V, T)
def big_hand(p, o, u, sk, sl, k=1., flip=1, curl=0.):   # a large hand that comes from o - u*..: wrist, back, four fingers, thumb. u = where the fingers point
    u = unit(v2(*u)); n = v2(-u[1], u[0]) * flip; o = v2(*o); F = lambda P_, r, m=sk: p.part(p.tube([o + (u * a + n * b) * k for a, b in P_], [z * k for z in r]), m, 3, 1.); F([(-420, -14), (-240, -7), (-120, -4), (-62, 0)], (44, 38, 30, 23), sl); F([(-64, 0), (-34, 2), (-8, 3)], (18, 21, 21)); [F([(-8, 15 - 10 * j), (14 - 5 * curl, 16 - 11 * j), (36 - 3 * abs(j - 1.3) - 17 * curl, 13 - 9 * j - 13 * curl)], (7.6, 7.2, 5.8)) for j in range(4)]; F([(-26, 17), (-4, 28), (16, 27)], (9, 8, 6.4))
def snowbed(c, T, y=196.):   # close to the ground: snow, and night behind it
    with big(c) as p: p.fill(p.path([(-20, y + 8), (90, y - 3), (220, y + 6), (350, y - 2), (500, y + 7), (500, 300), (-20, 300)], 1), SNOW8[1]); p.fill(p.path([(-20, y + 26), (120, y + 16), (270, y + 28), (400, y + 18), (500, y + 28), (500, 300), (-20, 300)], 1), SNOW8[0], .35); p.stroke(p.path([(-20, y + 8), (90, y - 3), (220, y + 6), (350, y - 2), (500, y + 7)], 1, False), 1.6, SNOW8[3], .8); [p.dot(480 * a, y + 12 + 70 * b, .7 + k, SNOW8[3], .7) for a, b, k in R_(4).uniform(0, 1, (60, 3))]
def ho_hand(c, u, q, T):   # her hand slides out of his, the brush falls in the snow
    V = aim(20, 26, 3.2, 150); sq8(c, V, T, 14); snowbed(c, T, 200); k = ease((q - .5) / 1.3) ** 1.5; f = np.clip((q - 1.05) / .42, 0, 1) ** 2; l = 1. if f >= 1 else 0; sk = SR.WHO3['runa'][0]
    c.save(); c.scale(4, 4); c.translate(240, 128); c.scale(1, -1); p = AN.Pen(c, -1, .8); tr = .7 * np.sin(q * 37)
    big_hand(p, (-16 + tr, -2), (1, -.10), 'skin', 'wrap', 1.05, 1, .15)   # his, below
    if f < 1: brush8(p, lerp(60, 74, f), lerp(16, -116, f), lerp(208, 168, f), 3.4)
    big_hand(p, (22 + 96 * k, 16 - 84 * k * k), (-1, -.22 + .9 * k), sk, 'milk', .82, -1, .1 + .35 * (1 - k)); [p.dot(*(v2(22 + 96 * k, 16 - 84 * k * k) + unit(v2(-1, -.22 + .9 * k)) * 26 + (0, 4 - 7 * j)), 2.6, (255, 206, 84), .9) for j in (0, 1)]
    F = lambda P_, r: p.part(p.tube([v2(-16 + tr, -2) + v2(*a) for a in P_], r), 'skin', 3, 1.); F([(-30, 22), (-4, 32), (20 + 6 * k, 26 + 5 * k)], (10, 9, 7)); c.restore()   # his thumb stays where her hand was
    if l:
        with big(c) as p: brush8(AN.Pen(c, 1, .8), 166 + 148, 246, -12 + 180, 3.4); g = (q - 1.47) / .5; 0 < g < 1 and FX.puffs(p, 286, 246, 44, g, 8, 2, 0, .3, SNOW8, size=.2, flat=.4)
    fl8(c, View(0, 0, 1), T)
def ho_dim(c, u, q, T):   # the light in the crack grows weak
    V = aim(-3, 17, 6.3, 138); sq8(c, V, T, 14); g = 1 - .82 * ease(q / 1.3); hold8(c, V, T, dict(nh=(20, 30)), dict(mood='gone', nh=(9, 6), head=-8), max(.14, g)); fl8(c, V, T)
def roar8(c, V, T, a):   # behind him. He does not turn his head
    with big(c) as p: X, Y = V.at((70, 0), 110); p.glow(X, Y, 250 * V.s, RED8, .75 * a); [p.fill(p.path([(X + 330 * V.s * np.cos(z - .03), Y - 260 * V.s * np.sin(z - .03)), (X + 330 * V.s * np.cos(z + .03), Y - 260 * V.s * np.sin(z + .03)), (X, Y)], 0), (255, 120, 70), .0) for z in ()]
def ho_scarf(c, u, q, T):   # he lays his red scarf over her and stands up
    a = ease((q - .2) / .8); b = ease((q - 1.5) / 1.0); r = sm_(2.3, 2.7, q); V = aim(0, lerp(38, 52, b), lerp(2.3, 1.95, b), 148); shake(5 * r * np.exp(-.9 * max(0, q - 2.4)) + .8 * r); sq8(c, V, T, 4, li=.35 + .65 * r); roar8(c, V, T, r)
    pim8(c, V, T, 60, -1, 'cry' if q < 2.4 else 'scared', look=(.6, -.7) if q < 2.4 else (-.3, .8)); lay = q > .55; p0 = dict(KN8, lean=26, head=10, nh=(lerp(18, 40, a), lerp(44, 20, a)), fh=(lerp(14, 34, a), lerp(44, 18, a)), look=(.6, -1), mood='numb_w'); p1 = dict(hip=(0, 45), nf=(-7, 0), ff=(7, 0), lean=2, head=3, nh=(9, 41), fh=(-3, 41))
    dp = {n: (tuple(lerp(v2(*p0[n]), v2(*p1[n]), b)) if isinstance(p1[n], tuple) else lerp(p0[n], p1[n], b)) for n in p1}; dk(c, V, -40, 1, dict(dp, mood='numb_w' if b < .3 else 'gone' if q < 2.9 else 'stern', look=(.5, -1) if q < 2.9 else (.9, .0), wind=.1 + .5 * r), T, 0, 0); lie(c, V, T, 10, light=.14); shawl(c, V, T, -14, 34, max(.12, a) if lay else .12, 13.5) if lay else None
    if not lay:
        with world(c, V, -40) as p: h = v2(*dp['nh']); p.part(p.path([h + (2, 2), h + (8, -4), h + (9, -17), h + (2, -20), h + (-4, -16), h + (-3, -4)], 1), 'red', 2, .8)
    fl8(c, V, T, 5 + 30 * r)
def ho_king(c, u, q, T):   # the old king, his warm room, the cup: Loudly, if you can.
    t = talk_(104, T); e = ease(u); V = aim(lerp(34, 42, e), lerp(96, 112, e), lerp(1.62, 1.95, e), 132); SI.cell(c, V, T, .9)
    with world(c, V) as p: set_(p)
    kg(c, V, T, near=(-28, 28), far=(-50, 24), lid=.70, look=(-.9, -.2), brow=1.2, talk=t * .8, smile=1.1, tilt=4 + 2 * np.sin(T * .8), tone=WARM, sh=.2)
    with world(c, V) as p: table(p, TX); candle(p, TX + 18, 17, T, .9); cup(p, TX - 13, 17, 1.05, 1, 1); steam(p, TX - 13, 26, T, .5)
    with big(c) as p: bokeh(p, T, 0, (255, 190, 110), 26, .6); w = np.exp(-q * 6); w > .02 and c.drawColor(C4((255, 236, 200), float(w)))
# ---- me_
def sleeping8(c, V, T, light=.10, gold=0., x=6, pim=1, **k):   # she under his scarf, PIM beside her
    pim and pim8(c, V, T, x + 50, -1, k.pop('pm', 'hurt'), 8); lie(c, V, T, x, light=light, gold=gold, **k); shawl(c, V, T, x - 13, x + 32, 1., 13.)
def me_run(c, u, q, T):   # he runs, he falls
    f = q - 1.5; x = -250 + 118 * min(q, 1.5) + 30 * ease(max(0, f) / .5); V = aim(lerp(-190, -96, ease(u)), 52, 1.55, 150); shake(5 * np.exp(-5 * abs(f - .36)) * (f > .3)); sq8(c, V, T, 2, mood='still'); sleeping8(c, V, T, .10)
    if f < 0: p = dict(run_(q * 2.9), mood='plead', look=(.9, -.1), wind=.9)
    else: p = sq([(0, dict(hip=(0, 42), lean=32, nf=(-22, 8), ff=(6, 0), nh=(26, 48), fh=(20, 44), head=-16)), (.36, dict(hip=(0, 10), lean=66, nf=(-34, 3), ff=(-29, 1), nh=(33, 4), fh=(29, 3), head=-34)), (.7, dict(hip=(0, 9), lean=70, head=-10)), (9, {})], f); p.update(mood='pain' if f < .7 else 'plead', look=(.9, .1), wind=.3)
    dk(c, V, x, 1, p, T, 0, 0)
    with big(c) as p: [FX.puffs(p, *V.at((x - 10, 1)), 16 * V.s, g, 5, i, -.3, .3, SNOW8, size=.22, flat=.4) for i in range(5) for g in [(q - .28 * i - .1) / .45] if 0 < g < 1 and f < 0]; 0 < f - .3 < .7 and FX.puffs(p, *V.at((x + 20, 1)), 40 * V.s, (f - .3) / .7, 12, 3, .2, .3, SNOW8, size=.2, flat=.35)
    fl8(c, V, T, 8)
def me_crawl(c, u, q, T):   # and crawls the last steps
    s = 54 * ease(q / 2.3); V = aim(lerp(-52, -24, ease(u)), 32, 2.15 + .2 * ease(u), 152); sq8(c, V, T, 5, mood='still'); sleeping8(c, V, T, .09 + .03 * np.sin(T * 3)); g = crawl8(s); x = -106 + s
    with big(c) as p: [p.fill(p.path([(a + 7 * V.s * np.cos(z), b + 1.6 * V.s * np.sin(z)) for z in np.linspace(0, 6.28, 13)[:-1]], 1), SNOW8[0], .5) for w in np.arange(-190, x - 12, 13) for a, b in [V.at((w, 0), 3 * (int(w) % 2))]]
    dk(c, V, x, 1, dict(g, mood='plead' if q > .8 else 'pain', look=(.9, .05), wind=.08), T, 0, 0); fl8(c, V, T)
def crawl8(s): p = SI.crawl(s, (22, 3)); w = 2 * np.pi * s / 26.; p['fh'] = (19 + 7 * np.sin(w), 3 + 4 * max(0., np.cos(w))); return {**p, 'head': -22}
def me_brush(c, u, q, T):   # her brush in the snow. His hand shakes, and then it does not
    V = aim(20, 20, 3.2, 150); sq8(c, V, T, 14, mood='still'); snowbed(c, T, 168); g = ease(q / .7); up = ease((q - .85) / .6); k = 1 - sm_(1.9, 2.25, q); tr = k * 4.2 * v2(np.sin(q * 43), .8 * np.cos(q * 51)) * (q > .5); o = v2(lerp(470, 252, g), lerp(300, 222, g) - 74 * up) + tr
    with big(c) as p: p.dot(222, 232, 40 * (1 - .5 * up), SNOW8[0], .45, 5); 
    c.save(); c.scale(4, 4); c.scale(1, -1); p = AN.Pen(c, -1, .8); z = v2(o[0] - 44, -o[1] + lerp(0, -10, up)) if up > 0 or q > .8 else v2(190, -228)
    F = lambda P_, r, m='skin': p.part(p.tube([v2(o[0], -o[1]) + v2(*a) for a in P_], r), m, 3, 1.); F([(250, -130), (130, -52), (62, -8)], (46, 36, 25), 'wrap'); F([(60, -6), (34, 6), (14, 10)], (19, 21, 18)); [F([(16, 20 - 11 * j), (-6, 19 - 11 * j), (-22, 10 - 9 * j)], (8.4, 7.8, 6.2)) for j in (3, 2, 1)]; brush8(p, *(z + (0, 0)), lerp(-4, 24, up), 3.6); F([(16, 21), (-6, 22), (-24, 12)], (8.6, 8, 6.4)); F([(22, -6), (4, -10), (-14, 1)], (9, 8.4, 6.4))
    [p.stroke([v2(o[0], -o[1]) + v2(*a) for a in l], w_, k_, 1, 0) for l in ([(78, -14), (52, 0), (40, 12), (22, 12)], [(52, 0), (36, -6)]) for w_, k_ in ((3.6, (84, 34, 16)), (2.4, (246, 180, 62)), (.9, (255, 246, 190)))]; c.restore()
    with big(c) as p: up > .1 and p.glow(*(z * (1, -1)), 30, (255, 206, 100), .5 * up)
    fl8(c, View(0, 0, 1), T)
LS8 = [(-84, 62), (-52, 34), (-34, 40), (-6, 6), (14, 14), (34, -22), (60, -30), (76, -56)]; BS8 = [[(-52, 34), (-58, 12), (-50, 2)], [(-6, 6), (8, -12), (2, -28)], [(34, -22), (50, -6), (64, -8)]]   # the crack, large
def cut8(L, a, b=1.):   # the part of a line between a and b
    L = [v2(*z) for z in L]; n = len(L) - 1; g = lambda s: L[min(int(s), n - 1)] + (L[min(int(s), n - 1) + 1] - L[min(int(s), n - 1)]) * (s - min(int(s), n - 1)); a, b = np.clip((a, b), 0, 1) * n; return [g(a)] + [L[i] for i in range(n + 1) if a < i < b] + [g(b)]
G8 = ((3.4, (84, 34, 16)), (2.3, (246, 180, 62)), (.9, (255, 246, 190)))
def me_paint(c, u, q, T):   # he paints: gold into the crack, from the shoulder to the heart
    V = aim(-16, 16, 5., 140); sq8(c, V, T, 14, mood='still'); k = ease(q / 2.5) * .97 + .03; z = 1. + .08 * u
    c.save(); c.scale(4, 4); c.translate(236, 142); c.scale(z, -z); p = AN.Pen(c, -1, .8); q_ = p.path([(-330, 60), (-196, 116), (-96, 104), (10, 84), (140, 74), (330, 60), (330, -190), (-330, -190)], 1); p.part(q_, 'milk', 12, 1.6); p.folds(q_, [[(-170, 104), (-130, 40), (-120, -30)], [(-96, 100), (-70, 78), (-20, 70)], [(180, 66), (150, 10), (160, -60)], [(-60, -130), (20, -90), (110, -100)]], 'milk', 7.)
    p.part(p.path([(60, 84), (96, 82), (176, -40), (230, -190), (150, -190), (120, -50)], 1), 'clay_', 7, 1.4)   # the strap of her apron
    p.part(p.path([(-330, 130), (-210, 126), (-176, 96), (-188, 60), (-220, 30), (-330, 24)], 1), 'ink_', 7, 1.4)   # her hair
    for l in (LS8, *BS8): p.stroke(l, 4.6, (60, 30, 40), .95, 0); p.stroke(l, 2.8, (176, 130, 96), 1, 0); p.stroke(l, 1., (255, 236, 196), .35 + .15 * np.sin(T * 5), 0)
    for l, a, b in ((BS8[0], .14, .34), (BS8[1], .42, .62), (BS8[2], .70, .88), (LS8, 0, 1)): s = np.clip((k - a) / (b - a), 0, 1); s > 0 and [p.stroke(cut8(l, 0, s), w_ * 1.9, k_, 1, 0) for w_, k_ in G8]
    t = cut8(LS8, 0, k)[-1]; brush8(p, *t, 46 + 3 * np.sin(q * 5), 4.); h = t + A(46) * 72; F = lambda P_, r, m='skin': p.part(p.tube([h + v2(*a) for a in P_], r), m, 3, 1.); F([(300, -60), (150, -6), (62, 8)], (50, 38, 26), 'wrap'); F([(62, 6), (36, 10), (16, 8)], (20, 22, 18)); [F([(20, 18 - 12 * j), (0, 18 - 12 * j), (-14, 8 - 10 * j)], (8.8, 8.2, 6.6)) for j in (3, 2, 1, 0)]; F([(26, 24), (8, 26), (-8, 16)], (9.4, 8.6, 6.6))
    R = [(250, -34), (176, -12), (120, 10), (76, 2), (40, 14), (8, 8)]; [p.stroke([h + v2(*a) for a in R], w_ * 1.3, k_, 1, 0) for w_, k_ in G8]; m = [cut8([h + v2(*a) for a in R], ((q * 1.1 + i / 4) % 1))[0] for i in range(4)]; [p.glow(*a, 22, (255, 216, 120), .7) for a in m]; p.glow(*t, 48, (255, 206, 100), .8); c.restore()
    with big(c) as p: FX.sparks(p, 236 + t[0], 142 - t[1], 34, (q * 1.3) % 1, 6, int(q * 1.3), cols=FX.STAR)
    fl8(c, View(0, 0, 1), T)
FL8 = (((200, 108), (206, 114), (204, 121), (209, 128)), ((206, 114), (212, 111)), ((210, 150), (216, 158), (213, 168), (221, 179), (219, 191)), ((216, 158), (224, 160), (228, 167)), ((213, 168), (206, 173), (208, 181)))   # as in places.face
def me_gold(c, u, q, T):   # the gold runs out of the lines in his own face
    cold_(c, View(40, 0, 2.2), T); k = [ease((q - .35) / .9), ease((q - .35) / .5), ease((q - .9) / 1.1), ease((q - .9) / .6), ease((q - 1.) / .6)]; x, y, z = 3, 4, 1.05 + .05 * u; e = q > 2.3
    face(c, 'dain', x, y, z, DIM(.12, .28, (10, 14, 56)), EDGE8, mend=0., lid=.62 if not e else .8, look=-3, mouth=0, brow=.5 if q < 1.6 else 1.)
    c.save(); c.scale(4, 4); c.translate(240 + x, 150 + y); c.scale(z, z); c.translate(-240, -150); p = AN.Pen(c, -1, .3)
    for l, s in zip(FL8, k):
        if s < 1: m = cut8(l, s); p.glow(*m[0], 15, (255, 206, 100), .7 * (s > 0)); [p.stroke(m, w_, k_, 1, 0) for w_, k_ in ((2., (80, 30, 14)), (1.25, (246, 180, 62)), (.5, (255, 244, 180)))]
    for i, t0 in enumerate((1.1, 1.35, 1.6, 1.85)):   # drops of light, along the cheek and down the neck
        s = np.clip((q - t0) / .8, 0, 1); D = [(219, 190), (221, 202), (229, 214), (234, 236), (232, 268)]; 0 < s < 1 and (p.stroke(cut8(D, max(0, s - .22), s), 1.7, (255, 214, 110), 1, 1), p.glow(*cut8(D, 0, s)[-1], 15, (255, 200, 90), .8))
    c.restore(); ME.tear(c, 5, 1.07, (q - 2.1) / 1.4, 1); fl8(c, View(0, 0, 1), T)
BX8 = -48.
def bend8(c, V, T, **p): dk(c, V, BX8, 1, dict(KN8, **{**dict(lean=27, head=14, nh=(30, 19), fh=(26, 16), look=(.6, -1), mood='focus'), **p}), T, 0, 0)
def me_arm(c, u, q, T):   # down his arm, into her
    V = aim(-26, 27, 3.3 + .25 * ease(u), 142); sq8(c, V, T, 8, mood='still'); k = ease(q / 1.9); sleeping8(c, V, T, .1 + .5 * k, .55 + .45 * k, pim=0); bend8(c, V, T, mood='still'); w = 1 - sm_(1.7, 2.2, q)
    with world(c, V, BX8) as p:
        brush8(p, 31, 13, 72, .8); D = [(15, 46), (16, 42), (11, 32), (20, 24), (30, 19), (31, 13)]
        for i in range(5): s = (q * .9 + i / 5) % 1; z = cut8(D, 0, s)[-1]; p.glow(*z, 9, (255, 206, 100), .9 * w); p.stroke(cut8(D, max(0, s - .16), s), 1., (255, 222, 130), w)
    with big(c) as p: p.glow(*V.at((-19, 11)), 60 * V.s * k, (255, 200, 100), .45 * k * (.6 + .4 * w))
    fl8(c, V, T)
P107 = .5
def me_stay(c, u, q, T):   # DAIN: Stay? Nothing. Snow. One, two, three
    t = talk_(107, T); e = P107 + d_(107); V = aim(-14, 30, 2.5 + .22 * u, 148); sq8(c, V, T, 5, mood='still'); w = .28 * (1 - sm_(e, e + 1.2, q)); g = ease((q - e - 1.4) / .9); sleeping8(c, V, T, w, 1.); bend8(c, V, T, nh=(lerp(30, 28, g), lerp(19, 15, g)), lean=lerp(22, 30, g), head=lerp(6, 26, g), mood='numb_t' if t else 'numb' if q < e + 1. else 'numb_w' if g < .8 else 'gone', look=(.7, -.9)); fl8(c, V, T, 3)
P108 = 1.
def me_crooked(c, u, q, T):   # RUNA: ...It's crooked. First one eye, then the words
    t = talk_(108, T); V = aim(-24, 11, 5.6 + .2 * u, 146); sq8(c, V, T, 13, mood='still'); o = q > .45; sleeping8(c, V, T, 0, 1., pim=0, mood='wake_t' if t else 'gone' if not o else 'wake', look=(.1, -.5) if q < P108 + d_(108) * .6 else (-.2, .9), head=6 * sm_(.3, .9, q)); fl8(c, V, T, 3)
def me_pim(c, u, q, T):   # PIM is the first who cries
    V = aim(54, 27, 4.3, 142); sq8(c, V, T, 10, mood='still'); k = sm_(.5, .8, q); pim8(c, V, T, 56, -1, 'awe' if q < .35 else 'hurt' if q < .8 else 'cry', 0, look=(.7, -.3), head=-4 - 8 * k, lean=6 - 3 * k, nh=(13, 23 + 2 * k), hip=(0, 15 + .6 * np.sin(q * 17) * k)); fl8(c, V, T, 3)
def me_all(c, u, q, T):   # then half a million people
    V = aim(-10, lerp(44, 62, ease(u)), lerp(1.75, 1.12, ease(u)), 156); sq8(c, V, T, 0, show=1, mood=('happy', 'cry', 'relief', 'happy'), do=('hold', 'hear', 'hold', 'up') if q > .5 else HUSH7); k = ease((q - .2) / .5); pim8(c, V, T, lerp(56, 34, k), -1, 'cry' if q < 1 else 'happy', -4, lean=lerp(8, 24, k), nh=(lerp(15, 24, k), 20), fh=(lerp(17, 25, k), 18)); lie(c, V, T, 6, light=0, gold=1., mood='wake', look=(-.1, .9), head=8); shawl(c, V, T, -7, 38, 1., 13.); bend8(c, V, T, lean=20, head=12, mood='happy' if q > .7 else 'numb_w', nh=(27, 17)); fl8(c, V, T, 3)
# ---- the list
P101, P102, P103, P104 = .8, .3, .35, .75
SHOTS_ = [('ho_there', P101 + d_(101) + .7, ho_there), ('ho_mend', P102 + d_(102) + .3, ho_mend), ('ho_break', P103 + d_(103) + .4, ho_break), ('ho_hand', 2.5, ho_hand), ('ho_dim', 1.5, ho_dim), ('ho_scarf', 4., ho_scarf), ('ho_king', P104 + d_(104) + .6, ho_king),
          ('me_run', 2.5, me_run), ('me_crawl', 2.5, me_crawl), ('me_brush', 2.7, me_brush), ('me_paint', 2.7, me_paint), ('me_gold', 2.8, me_gold), ('me_arm', 2.3, me_arm), ('me_stay', P107 + d_(107) + 3.1, me_stay), ('me_crooked', P108 + d_(108) + .6, me_crooked), ('me_pim', 1.6, me_pim), ('me_all', 3., me_all)]
SAY_ = [('ho_there', P101, 101), ('ho_mend', P102, 102), ('ho_break', P103, 103), ('ho_king', P104, 104), ('me_stay', P107, 107), ('me_crooked', P108, 108)]
CUES_ = []
if __name__ == '__main__':
    n_ = {n: l for n, l, _ in SHOTS_}; assert all(t + d_(i) < n_[n] for n, t, i in SAY_), 'a line is longer than its shot'; assert all(0 <= t < n_[n] for n, t, _ in CUES_)
    for k in ('ri', 'ho', 'me'): print(k, round(sum(l for n, l in n_.items() if n[:2] == k), 2), 's')
