# "Seasons" of SCRIPT_3.md, 8:15: one year at the temple, music only. Snow: his hands are too strong. Blossom: he learns to laugh. Summer rain: a tree, two fingers. First snow: three bowls of soup.
# f(c, u, q, T) as everywhere; the cuts lie on a beat of .75 s. CUES_ = what can be heard, and when.
from temple import *
from temple import _yard, _day
RE = OA.RE; R_ = lambda s: np.random.default_rng(s)
M.update({k: tuple(hx(z) for z in v.split()) for k, v in dict(bloom='7c2c50 e07ca4 ffbcd2 ffeaf2', leaf='0c2a1c 1f5c38 3f9450 9cd878', bark='1c1014 4a3034 7c5850 b8907c', plast='3c3648 b4a8a8 e8dccc fffaf0', stone_='1c2036 4a5478 7c8ab0 b8c8e4').items()})
AN.MOOD.update(soft=(0, -.4, .6, 'smile'), unsure=(1., -.75, .9, 'wave', 'flush'), half=(.9, -.5, .8, 'smirk', 'flush'), blank=(1.12, -.2, 1.2, 'line'), oops=(1.0, -.9, 1., 'small'), brow_=(.72, .1, 13., 'smirk'), roll=(.8, -.4, 1.1, 'small'))
YARD.update(autumn=_yard(_day("('3c2c64', '8c4a7c', 'e88468', 'ffd09a')", ('(255, 186, 140)', '(196, 110, 120)'), ("'6c4668'", "'4a3054'"), "('a48478', 'cba68c', 'a07c74', '6a4c58')", '7c3420 c86430 f0a050 ffd890', '(140, 104, 100)', 5, 0, '(255, 226, 170)', 1)))
RAIN_ = (((120, 160, 230), .16), ((30, 44, 110), .30), ((8, 14, 50), .52)); SPRING_ = (((255, 246, 230), .10), ((255, 190, 210), .05), ((80, 50, 120), .20)); MORN_ = (((255, 246, 210), .14), ((255, 230, 180), .04), ((50, 60, 110), .22)); EVE_ = (((255, 196, 130), .20), ((190, 90, 110), .10), ((50, 26, 90), .30))
__import__("places").RIM[RAIN_] = (150, 182, 236)
up = lambda V, h: View(V.cx, V.cy - h, V.s)   # the same camera for somebody who stands h higher
def D(c, V, x, d, p, T, tone, z=0., sh=.36, **k): man(c, V, 'kaen', x, d, {**dict(P(), prop=None, cuff=1, wind=.10, blink=blink(T, 1)), **p}, T, z, tone, sh, **k)
@contextmanager
def lit(c, tone, y0, y1): c.saveLayer(None, None); yield; AN.wash(c, tone, (0, float(y0) * 4), (0, float(y1) * 4)); c.restore()
# ---- bowls: whole ones, halves, and in somebody's hands
ZIG = [(0, 14), (-1.6, 9), (1.4, 6.6), (-1.8, 4), (.6, 1.4), (-.4, -4)]
def half(p, x, y, k, col, s, rot=0.):   # one half of a bowl; s = which
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); c.scale(k, k); c.save(); c.clipPath(p.path(ZIG + [(s * 20, -4), (s * 20, 14)], 0), True); bowl(p, 0, 0, 1., col, 0); c.restore(); p.stroke(ZIG[1:-1], 1.1, M[col][0], 1, 0); p.stroke([(a + s * .9, b) for a, b in ZIG[1:-1]], .8, M['milk'][2], 1, 0); c.restore()
def inhand(at, k=.62, col='jade', brk=0., **b):   # between two hands. brk = how far the halves have come apart
    return lambda p, *a: [half(p, at[0] + s * (1 + 6 * brk), at[1] - 5 * k + (1 if s < 0 else -1) * brk, k, col, s, -s * 26 * brk) for s in (1, -1)] if brk else bowl(p, at[0], at[1] - 5 * k, k, col, 0, **b)
def shards(p, x, y, a, seed=3, n=9):   # small pieces that jump away and fall
    for q, u, v in R_(seed).uniform(0, 1, (n, 3)) if 0 < a < .8 else (): X, Y = x + (2 * q - 1) * 34 * a, y + (30 + 34 * u) * a - 190 * a * a; Y > 0 and p.fill(p.path([v2(X, Y) + A(400 * a * (u - .5) + w) * (.5 + .7 * v) for w in (0, 130, 230)]), M['milk'][2])
# ---- petals
def petal(p, x, y, r, a, i=0): u = A(a); n = v2(-u[1], u[0]) * .55; o = v2(x, y); p.fill(p.path([o - u * r, o + n * r, o + u * r, o - n * r], 1), M['bloom'][(2, 3, 2, 1)[i % 4]])
def petals(c, T, n=46, wind=10., seed=5, gust=0.):   # they fall as if they had all day
    with big(c) as p: [petal(p, (a * 560 - T * wind * (.6 + k) - gust * (120 + 160 * k) + 9 * np.sin(T * (1 + f) + 9 * f)) % 560 - 40, (b * 310 + T * 17 * (.6 + k)) % 310 - 20, 1.5 + 2.1 * k, 60 * np.sin(T * 1.3 + 9 * f) + 90 * f, i) for i, (a, b, k, f) in enumerate(R_(seed).uniform(0, 1, (n, 4)))]
def blob(p, Z): O = skia.OpBuilder(); [O.add(p.path([v2(x, y) + A(a) * r * (1 + .09 * (-1) ** (a // 24)) for a in range(0, 360, 24)], 1), skia.PathOp.kUnion_PathOp) for x, y, r in Z]; return O.resolve()
def cherry(c, V, x, z, T, tone=SPRING_):   # an old one, leaning over the yard
    X, Y = V.at((x, 0), z); s = V.s * kz(z)
    with lit(c, tone, Y - 170 * s, Y), world(c, V, x, z) as p:
        w = lambda k: k * np.sin(T * .9 + k); p.dot(6, 0, 40, (60, 40, 70), .25, 5); F = [(-34, 128, 30), (-62, 108, 24), (4, 142, 32), (42, 128, 30), (72, 106, 24), (96, 90, 16), (-84, 92, 15), (20, 116, 28), (-20, 106, 24)]
        p.part(blob(p, [(a + w(1.4), b + 5, r) for a, b, r in F]), 'bloom', 9, 3); O = skia.OpBuilder(); [O.add(p.tube(P_, R0), skia.PathOp.kUnion_PathOp) for P_, R0 in (([(-2, 2), (-9, 34), (0, 66), (-6, 104)], (14, 9, 8, 4)), ([(-6, 14), (-15, 5), (-27, 1)], (8, 5, 1.4)), ([(2, 14), (13, 5), (25, 1)], (8, 5, 1.4)), ([(-3, 58), (24, 78), (44, 104)], (6.4, 4.6, 2)), ([(-4, 72), (-28, 88), (-46, 106)], (5.4, 4, 2)), ([(24, 78), (52, 84), (74, 96)], (3.6, 3, 1.4)))]; c.save(); c.clipRect(skia.Rect.MakeLTRB(-80, 0, 120, 200)); p.part(O.resolve(), 'bark', 4, 1.4); c.restore()
        [p.stroke([(a, b), (a + 2, b + 9), (a - .6, b + 18)], .8, M['bark'][0]) for a, b in ((-6, 12), (-10, 30), (1, 44), (-3, 20))]
        for i, (a, b, r) in enumerate(((-44, 122, 19), (-8, 138, 20), (34, 136, 19), (66, 108, 17), (-70, 100, 13), (12, 112, 13))): p.part(blob(p, [(a + w(2.), b, r), (a + r * .9 + w(2.), b - 5, r * .7), (a - r * .8 + w(2.), b - 6, r * .66)]), 'bloom', 5, 2.4, .6)
        [p.dot(a + w(2.), b, 1.1 + k, M['bloom'][3 if k > .4 else 1]) for a, b, k in ((ax + 24 * np.cos(6.3 * t_) * r_, by + 16 * np.sin(6.3 * t_) * r_, k) for (ax, by), (t_, r_, k) in zip([((-44, 120), (-8, 136), (34, 134), (66, 106), (-68, 100), (10, 112))[i % 6] for i in range(84)], R_(2).uniform(0, 1, (84, 3))))]
HAIRP = on_(lambda p, w, t: [petal(p, x, y, 1.9, a, i) for i, (x, y, a) in enumerate(((-6, 9, 20), (-1, 12.4, 100), (4.6, 10, 60), (-9.4, 3, 140), (-18, 4, 30), (-24, -5, 80)))])
# ---- 1 winter
def y_show(c, u, q, T):   # RUNA shows how a bowl wants to be held. DAIN does exactly the same. Crack
    V = aim(0, 40, 2.42 + .16 * u); YARD['day'](c, V, T); step(c, V, 0, 92); k = ease((q - .3) / .7) * (1 - ease((q - 1.2) / .5)); b = sm_(2.25, 2.4, q); g = ease((q - 1.3) / .7); tr = .5 * np.sin(q * 60) * g * (b == 0)
    who(c, V, 'runa', 34, -1, dict(SIT, nh=(15, 45 + 7 * k), fh=(24, 46 + 7 * k), lean=6 - 2 * k, mood='smile' if q < 2.3 else 'shock' if q < 2.95 else 'soft', look=(.6, -.6 if q < 1.2 else .1), head=3 - 5 * k if q < 2.3 else -4), T, 0, WINTER, hold=inhand((19.4, 47 + 7 * k), col='milk'))
    D(c, V, -34, 1, dict(SIT, hip=(0, 24), nh=(14.6 + tr - 4 * b, 45 + 3 * g - 2 * b), fh=(24.4 - tr + 4 * b, 46 + 3 * g - 2 * b), lean=6 + 5 * g, mood='calm' if q < 1.3 else 'focus' if q < 2.25 else 'shock' if q < 2.7 else 'oops', look=(.8, .1) if q < 1.3 or q > 3.1 else (.5, -.8), head=2 + 5 * g, under=inhand((19.4, 47 + 3 * g), brk=.9 * b)), T, WINTER)
    with world(c, V, -34) as p: shards(p, 19, 46, q - 2.25)
    snow_(c, T)
def snow_(c, T, w=6.):
    with big(c) as p: flakes(p, T + 60, 0, w)
HIT = (0., .75, 1.5, 2.25)
def y_four(c, u, q, T):   # one, two, three, four
    V = aim(14 + 3 * u, 37, 2.28 + .08 * u); YARD['day'](c, V, T); step(c, V, 26, 112); i = sum(h <= q for h in HIT) - 1; a = q - HIT[i]; COL = ('jade', 'sky2', 'milk', 'clay_', 'ochre'); n = i + (a > .3) if i else 1; first = i == 0
    with world(c, V) as p:
        for j in range(n): h = 0 if j < n - 1 or first else max(0, .16 - abs(a - .38)) * 40; x = -8 + 23 * j; p.dot(x, 19.4, 9, (40, 50, 90), .3, 1.6); [half(p, x + s * 1.7, 18.6 + h, .84, COL[j], s, -s * 11) for s in (1, -1)]
    b = 0 if first else sm_(0, .1, a); new = a > .3 or first; last = i == 3; tr = .5 * np.sin(q * 60) * (new and not last); H = None if new and last else inhand((19.4, 48), col=COL[i + 1]) if new else inhand((19.4, 48), col=COL[i], brk=.9 * b); o = 4 * b * (not new)
    D(c, V, -56, 1, dict(SIT, nh=(14.6 + tr - o, 46 - o * .4), fh=(24.4 - tr + o, 47 - o * .4), lean=10 + 4 * last * sm_(.3, .6, a), mood='shock' if not first and a < .28 else 'focus' if not last else 'guilt', look=(.5, -.8), head=6 + 6 * last * sm_(.3, .6, a), under=H), T, WINTER)
    j_ = 0 if first else np.sin(np.pi * np.clip(a / .3, 0, 1)); z = 7 * j_; who(c, V, 'pim', 92, -1, dict(P(), hip=(0, 46 + z), nf=(-6, z), ff=(7, z), nh=(15, 66 + 2 * np.sin(q * 20)) if last and a > .3 else (9 + 12 * j_, 44 + 40 * j_), fh=(12, 68) if last and a > .3 else (1 + 24 * j_, 42 + 42 * j_), mood='shock' if not first and a < .3 else 'laugh' if last else 'joy', look=(.8, 0), lean=2 + 5 * (last and a > .3)), T, 0, WINTER)
    with world(c, V, -56) as p: first or shards(p, 19, 46, a, 3 + i)
    snow_(c, T)
# ---- 2 spring
def drift(c, V, q, wind):   # the petals he sweeps: carpet, heap, and back again
    with big(c) as p:
        for i, (a, b, k, f, g) in enumerate(R_(9).uniform(0, 1, (150, 5))):
            x0, z0 = -150 + 230 * a, -46 + 90 * b; sw = x0 < 18; s1 = ease((q - .2 - 1.1 * (x0 + 150) / 170) / .35) if sw else 0; px, py = 24 + 26 * (f - .5) * (1.1 - g), 9 * g * (1 - abs(2 * f - 1)); x, y, z = lerp(x0, px, s1), lerp(0, py, s1) + 7 * np.sin(np.pi * s1), lerp(z0, -6 + 10 * (b - .5), s1); s2 = ease((q - wind - .45 * k) / .9)
            if sw and s2 > 0: x = lerp(x, -170 + 210 * f, s2); y = lerp(y, 0, s2) + (24 + 70 * g) * np.sin(np.pi * s2) ** .8; z = lerp(z, z0, s2)
            X, Y = V.at((x, y), z); petal(p, X, Y, (1.5 + .9 * k) * V.s * kz(z) * .95, 90 * f + (300 * s2 if 0 < s2 < 1 else 12 * (k - .5)), i)
def y_sweep(c, u, q, T):   # DAIN sweeps the yard clean. The wind has other plans. RUNA laughs, and the corners of his mouth do not know what to do
    W = 1.62; e = ease((q - 2.5) / 1.5); V = aim(lerp(4, 22, e), lerp(56, 62, e), lerp(1.22, 2.05, e)); YARD['spring'](c, V, T); cherry(c, V, -104, 70, T); gu = ease((q - W) / 1.2); step(c, V, 92, 30, 0, 19, 0)
    who(c, V, 'runa', 90, -1, dict(SIT, nh=(14, 40) if q < 2.2 else (13, 52), fh=(20, 41), lean=5 - 6 * (q > 2.3) + 2 * np.sin(q * 13) * (q > 2.3), mood='smile' if q < 1.7 else 'shock' if q < 2.15 else 'laugh' if q < 3.7 else 'glad', look=(.8, 0), head=-2, wind=.10 - .9 * gu * (1 - sm_(2.4, 3, q))), T, 0, SPRING_, hold=lambda p, *a: bowl(p, 22, 34, .6, 'jade'))
    p_ = RE.sweeping(q, T, 1.45); t2 = ease((q - 1.8) / .5); m = 'calm' if q < W else 'blank' if q < 2.7 else 'unsure' if q < 3.65 else 'half'
    D(c, V, -26, 1, OA.later(dict(P(), **p_), OA.BRM(6), T, mood=m, look=(.5, -.8) if q < W else (-.4, .9) if q < 2.2 else (.9, -.1), head=-6 * t2 + 3 * (q > 2.7), wind=.2 + 1.0 * np.sin(np.pi * np.clip((q - W) / 1.5, 0, 1)), blink=2.55 < q < 2.68 or 3.55 < q < 3.66 or q < 1.4 and blink(T, 1), under=HAIRP if q > 2.35 else None), T, SPRING_)
    drift(c, V, q, W); petals(c, T, 40, 10, 5, gu)
def hat_(p, w, t): bowl(p, 0, 17.4, 1.02, 'jade', 1, 1., 180); [petal(p, x, y, 1.7, a, i) for i, (x, y, a) in enumerate(((-8.6, 7, 20), (3, 8, 110), (8.4, 4, 60), (-14, 2, 130)))]
def y_crown(c, u, q, T):   # PIM has a bowl full of petals and an idea
    V = aim(6, 45, 2.02 + .16 * u); YARD['spring'](c, V, T); cherry(c, V, -92, 90, T); step(c, V, 0, 112, 0, 19, 0); C = 1.875; k = ease((q - 2.0) / .2); wx = -92 + 54 * min(1, q / 1.3) + 4 * sm_(1.55, 1.8, q); hop = np.sin(np.pi * np.clip((q - 1.55) / .62, 0, 1)); la = q > 2.6
    who(c, V, 'runa', 52, -1, dict(SIT, nh=(15 + 1.4 * np.sin(q * 5), 47) if q < 2.1 else (12, 54), fh=(22, 42), mood='calm' if q < 1.95 else 'shock' if q < 2.6 else 'laugh', look=(.3, -.8) if q < 1.95 else (.9, .2), head=6 if q < 1.95 else -3, lean=8 if q < 1.95 else 2 + 2.4 * np.sin(q * 14) * la), T, 0, SPRING_, hold=lambda p, *a: (bowl(p, 20, 37, .62, 'milk'), q < 2.1 and (p.stroke([(14, 50), (20, 43)], .9, M['wood'][2]), p.stroke([(19, 44), (20.6, 42.4)], 1.2, M['gold'][2]))))
    st = 0 if q > 1.3 else 1; w_ = walk((wx + 92) / 50 / .6, 'pim'); f = {a: w_[a] for a in ('hip', 'nf', 'ff')} if st else dict(hip=(0, 45 + 22 * hop), nf=(-6, 22 * hop), ff=(7, 22 * hop)); r = ease((q - 1.2) / .4); dn = ease((q - 2.2) / .3); h = (lerp(lerp(16, 31, r), 13, dn), lerp(lerp(58, 87, r), 64, dn) + 22 * hop)
    who(c, up(V, 19), 'pim', wx, 1, dict(P(), **f, nh=h, fh=(h[0] + 5, h[1] + 1), lean=6 * (1 - r), mood='smirk_' if q < 1.9 else 'laugh', look=(.9, .2), head=-6 * r * (1 - dn)), T, 0, SPRING_, .15, hold=lambda p, *a: q < C and bowl(p, h[0] + 4, h[1] - 2 + 6 * r, .95, 'jade', 1, 1., -150 * sm_(1.55, C, q)))
    sq = np.exp(-max(0, q - C) * 7) * (q > C) * np.cos((q - C) * 22); D(c, V, -14, 1, dict(SIT, hip=(0, 24 - 2.4 * sq), nh=(14, 41), fh=(20, 41), lean=6 + 3 * sq, head=3 + 4 * sq - 4 * sm_(2.4, 3, q), mood='calm' if q < C else 'blank' if q < 3.1 else 'unsure', look=(.7, -.5) if q < C else (.2, 1) if q < 3. else (.9, 0), blink=0 < q - C < .12 or 2.9 < q < 3.02 or 3.3 < q < 3.4, under=on_(hat_) if q >= C else None), T, SPRING_)
    with world(c, V, -10) as p:   # the petals that were in it
        for i, (a, b, k_, f_) in enumerate(R_(12).uniform(0, 1, (46, 4))): t = q - C + .12 - .10 * b; t > 0 and petal(p, (2 * a - 1) * (9 + 26 * out3_(t * 1.4)) + 2.5 * np.sin(6 * t + 9 * f_), max(29 + 2 * k_ if .5 < a < .66 and k_ > .4 else -2 - 9 * k_, 84 + 16 * k_ * np.sin(min(np.pi, 7 * t)) - 46 * t * (.7 + .6 * f_)), 1.7, 200 * t * (f_ - .5) + 90 * f_, i)
    petals(c, T, 26, 9)
out3_ = FX.out3; AN.MOOD['smirk_'] = (.9, .5, .2, 'smirk')
def y_laugh(c, u, q, T):   # DAIN laughs with his mouth open. A thousand years, and he had forgotten how it goes
    go = q > 1.5; b = abs(np.sin((q - 1.5) * 10.5)) * go * (1 - .55 * sm_(2.7, 3.7, q)); z = .92 + .05 * u; y = 15 - 5 * b
    with soft(c, 7): V = View(-24, 26, 2.7); YARD['spring'](c, V, T); cherry(c, V, -86, 60, T)
    petals(c, T, 16, 9, 8); face(c, 'dain', 0, y, z, SPRING_, (255, 236, 220), mend=1., **(dict(lid=.9, look=2, brow=.8, mouth=7) if q < .75 else dict(lid=0. if .75 <= q < .87 else .5, look=2, brow=.8, mouth=3) if q < 1.5 else dict(lid=0., brow=.6, mouth=6 if b > .22 else 2)))
    with big(c) as p:
        p.c.save(); p.c.translate(240, 150 + y); p.c.scale(z, z); p.c.rotate(2.2 * np.sin(q * 10.5) * go); p.c.translate(-240, -150); bowl(p, 241, 1 - 2 * b, 4.2, 'jade'); [petal(p, a, d, 4.4, e, i) for i, (a, d, e) in enumerate(((206, 62, 20), (262, 52, 120), (281, 84, 70), (189, 96, 150), (188, 208, 40)))]; p.c.restore()
        for i, (a, d, k, f_) in enumerate(R_(21).uniform(0, 1, (12, 4))): t = q - 1.5 - 1.2 * d; 0 < t and petal(p, 240 + (2 * a - 1) * (40 + 110 * min(1, t)), 40 + 90 * t + 60 * t * t * k, 4., 260 * t * (f_ - .5) + 90 * f_, i)   # what was still in the bowl
# ---- 3 summer: the gate of the yard, seen from inside
LOGN = (((40, 60, 150), .30), ((20, 30, 90), .38), ((8, 12, 50), .55)); NIGHTW = (((16, 26, 84), .46), ((16, 24, 80), .52), ((8, 12, 50), .62))
def under_(c, V, x, z, w, a, col=(10, 14, 44)):   # its shadow on the ground
    with big(c) as p, soft(c, 5): X, Y = V.at((x, 0), z); k = V.s * kz(z); p.dot(X, Y, w * k, col, a, w * .10 * k)
def gate(c, V, T, wet=1):
    S_, F_, G_, L_ = ((('0a1230', '14224c', '24386c', '34508a'), ('16264e', '101c3e', '0c1630'), ('2a4060', '22365a', '1a2a4a', '121e3a'), 0) if wet else (('4a9ce0', '86c6f4', 'c8e8f8', 'fff4d0'), ('88bca0', '5c9c78', '3c7a58'), ('b8cc90', '98b878', '80a468', '648c58'), 1)); hz = V.at((0, 0), 900)[1]; sh = lambda h: hx(h)
    with big(c) as p:
        grad(c, (-60, -60, 540, hz + 4), S_); L_ and (p.glow(150 - V.cx * .1, 40, 150, (255, 244, 190), .8), [p.fill(p.path([(X + a * w, 46 + 22 * k + b * w * .22) for a, b in ((-1, .5), (-.6, -.5), (-.1, -.2), (.3, -1), (.7, -.2), (1, .5))], 1), (255, 255, 255), .9) for X, w, k in ((60 - V.cx * .1, 40, 0), (330 - V.cx * .1, 54, 1), (440 - V.cx * .1, 30, .2))])
        for n, (par, h, w) in enumerate(((.12, 84, 60), (.22, 66, 46), (.36, 48, 34))): [p.fill(p.path([(x - (.10 + .11 * m) * w * 2, hz - h_ * (.62 - .2 * m) + 6), (x, hz - h_ * (1 - .2 * m)), (x + (.10 + .11 * m) * w * 2, hz - h_ * (.62 - .2 * m) + 6)]), sh(F_[n])) for i in range(-3, 16) for x, h_ in ((i * w * .62 - (V.cx * V.s * par) % (w * .62) - 20, h * V.s * (.8 + .4 * ((i * 7) % 5) / 5)),) for m in (2, 1, 0)]; p.fill(p.path([(-20, hz - 16 * V.s + 8 * n), (500, hz - 16 * V.s + 8 * n), (500, 300), (-20, 300)]), sh(F_[n]))
        grad(c, (-20, hz, 500, 300), G_, [0, .2, .6, 1.])
        a, b = V.at((-20, 0), 700), V.at((20, 0), 700); d, e = V.at((-46, 0), -30), V.at((46, 0), -30); f = (V.at((-46, 0), -200), V.at((46, 0), -200)); p.fill(p.path([a, b, e, f[1], f[0], d]), (58, 74, 110) if wet else (222, 206, 160))   # the way out
        for i, (x, z_, k) in enumerate(R_(4).uniform(0, 1, (46, 3))): X, Y = V.at((-44 + 88 * x, 0), -40 + 500 * z_ ** 1.6); k_ = V.s * kz(-40 + 500 * z_ ** 1.6); p.dot(X, Y, (3 + 4 * k) * k_, (44, 58, 92) if wet else (196, 176, 132), 1, (1 + 1.2 * k) * k_)
        for i, (x, z_, k) in enumerate(R_(6).uniform(0, 1, (70, 3))): X, Y = V.at((-420 + 900 * x, 0), -60 + 150 * z_); k_ = V.s * kz(-60 + 150 * z_); abs(-420 + 900 * x) > 52 and [p.stroke([(X + o * k_, Y), (X + (o * 1.6 + 1) * k_, Y - (4 + 4 * k) * k_)], .8 * k_, sh(G_[3]) if not wet else (52, 84, 108)) for o in (-2, 0, 2)]
    y0, y1 = V.at((0, 160), 60)[1], V.at((0, 0), 60)[1]
    with lit(c, NIGHTW if wet else MORN_, y0, y1), world(c, V, 0, 60) as p:
        for s in (-1, 1):   # the wall, white and tiled
            q = p.path([(s * 56, 0), (s * 620, 0), (s * 620, 66), (s * 56, 66)], 0); p.part(q, 'plast', 3, 0); p.part(p.path([(s * 56, 0), (s * 620, 0), (s * 620, 13), (s * 56, 13)], 0), 'stone_', 2, .8); [p.stroke([(s * (70 + 27 * i), 0), (s * (70 + 27 * i), 12)], .6, M['stone_'][0]) for i in range(20)]; t = p.path([(s * 56, 64), (s * 622, 64), (s * 616, 80), (s * 56, 80)], 0); p.part(t, 'teal' if 'teal' in M else 'jade', 3, 1); [p.stroke([(s * (60 + 9 * i), 64.6), (s * (60 + 9 * i), 79)], 1.4, (12, 40, 50), .8, 0) for i in range(62)]
        for s in (-1, 1): p.part(p.path([(s * 45, 0), (s * 57, 0), (s * 56, 124), (s * 46, 124)], 0), 'red', 3.4, 1); p.part(p.path([(s * 43, 0), (s * 59, 0), (s * 58, 9), (s * 44, 9)], 0), 'stone_', 2, .8); p.part(p.path([(s * 41, 100), (s * 61, 100), (s * 57, 108), (s * 45, 108)], 0), 'gold', 1.6, .6)
        p.part(p.path([(-72, 108), (72, 108), (72, 118), (-72, 118)], 0), 'red', 3, 1); [p.fill(p.path([(x - 3, 113), (x, 116), (x + 3, 113), (x, 110)]), M['gold'][2]) for x in range(-60, 61, 15)]; p.part(p.path([(-15, 102), (15, 102), (15, 124), (-15, 124)], 0), 'gold', 2, .8); p.part(p.path([(-12.4, 104.6), (12.4, 104.6), (12.4, 121.4), (-12.4, 121.4)], 0), 'night', 1, .4); p.fill(p.path([v2(0, 113) + A(18 + 36 * i) * (6 if i % 2 else 2.7) for i in range(10)]), M['gold'][2])
        ro = p.path([(-98, 126), (-90, 124), (90, 124), (98, 126), (78, 137), (62, 152), (-62, 152), (-78, 137)], 0); p.part(ro, 'jade', 5, 1.4); p.clip(ro); [p.stroke([(x * 1.25, 124), (x, 152)], 1.7, M['jade'][0], .8, 0) for x in range(-84, 85, 9)]; p.c.restore(); p.part(p.path([(-66, 150), (66, 150), (70, 158), (64, 156), (-64, 156), (-70, 158)], 0), 'jade', 2, .8)
        for s in (-1, 1): p.glow(s * 84, 92, 34, (255, 170, 80), .8 * wet); p.stroke([(s * 84, 125), (s * 84, 100)], .7, M['wood'][0]); p.part(p.path([v2(s * 84, 92) + A(a) * (7, 8) for a in range(0, 360, 40)], 1), 'red', 2, 1); wet and p.dot(s * 84, 92, 4, (255, 220, 130), .9, 5.4)
def log(c, V, x, y, T, tone, z=0., rot=0., wag=0.):   # the big one the storm threw down: roots left, crown right. (x, y) = the middle of the trunk
    X, Y = V.at((x, 0), z); s = V.s * kz(z)
    with lit(c, tone, Y - (y + 60) * s, Y), world(c, V, x, z) as p:
        p.c.translate(0, float(y)); p.c.rotate(float(rot)); w = lambda i: wag * np.sin(T * 13 + i) + .8 * np.sin(T * 2 + i)
        [p.part(p.tube([(62, 0), (84, b * .5), (106, b)], (6, 4, 2)), 'bark', 2, .7) for b in (22, -17, 4)]; [p.part(blob(p, [(a + w(i), b, r0), (a + r0 * .8 + w(i), b - r0 * .3, r0 * .7), (a - r0 * .5 + w(i), b + r0 * .5, r0 * .6)]), 'leaf', 5, 2) for i, (a, b, r0) in enumerate(((98, -12, 13), (92, 22, 16), (122, 4, 16), (112, 26, 12), (120, -13, 11)))]
        [p.stroke([(a + w(i % 5), b), (a + 4 + w(i % 5), b + 1.4)], 1.4, M['leaf'][3 if k > .5 else 0], .9) for i, (a, b, k) in enumerate(zip(*(lambda R: (84 + 48 * R[0], -18 + 48 * R[1], R[2]))(R_(8).uniform(0, 1, (3, 40)))))]
        [p.part(p.tube([(-74, a * .16), (-88, a * .7), (-94 - 3 * k + w(k) * .4, a)], (6, 3.4, .5)), 'bark', 1.6, .6) for k, a in enumerate((27, -28, 15, -15, 2))]; O = skia.OpBuilder(); [O.add(q_, skia.PathOp.kUnion_PathOp) for q_ in (p.tube([(-78, 0), (-66, 0), (0, 1), (74, 0)], (17, 14.5, 13, 9.5)), p.tube([(20, 6), (28, 24)], (4.4, 3.4)))]; q = O.resolve(); p.part(q, 'bark', 6, 1.6); p.clip(q)
        [p.stroke([(a, b), (a + 12 + 10 * k, b + 1.4 * (k - .5)), (a + 26 + 12 * k, b)], .8, M['bark'][0 if k > .4 else 3], .8) for a, b, k in zip(*(lambda R: (-80 + 140 * R[0], -11 + 22 * R[1], R[2]))(R_(3).uniform(0, 1, (3, 26))))]; p.fill(p.path([(-60, 20), (-52, 9), (-38, 11), (-26, 8), (-8, 12), (4, 20)], 1), M['leaf'][2]); p.fill(p.path([(-60, 20), (-50, 11.6), (-38, 13), (-26, 10.6), (-10, 14), (4, 20)], 1), M['leaf'][3]); p.c.restore(); p.part(p.path([v2(28, 24) + A(a) * (3.4, 1.7) for a in range(0, 360, 40)], 1), 'wrap', .8, .3)
def two(p, h, u, k=1., m='skin', spread=0.):   # two fingers out of a fist
    n = v2(-u[1], u[0]); [p.part(p.tube([h + u * .6 + n * e * 1.0, h + u * 6.4 * k + n * e * (1.05 + spread)], (1.15 * k, .9 * k)), m, .7, .3) for e in (-1, 1)]
def rain(c, V, T, back=0):   # thin lines, and rings where they land
    j = R_(31 + back)
    with big(c) as p:
        if back:
            for i, (x, z_, w) in enumerate(((-120, -36, 30), (74, -48, 36), (176, -20, 26), (-30, -66, 24), (268, -44, 34))): X, Y = V.at((x, 0), z_); k = V.s * kz(z_); p.dot(X, Y, w * k, (64, 92, 150), .9, w * .17 * k); p.dot(X + 2, Y - .5, w * .7 * k, (104, 140, 200), .5, w * .09 * k)
            for i, (a, b, f) in enumerate(j.uniform(0, 1, (46, 3))): t = (T * 1.7 + f) % 1; n = int(T * 1.7 + f); X = (a * 480 + 97 * n) % 480; Y = lerp(V.at((0, 0), 30)[1], 268, b); r = 1 + 7 * t; p.c.drawOval(skia.Rect.MakeLTRB(*map(float, (X - r, Y - r * .28, X + r, Y + r * .28))), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=.5, Color=C4((190, 216, 255), .7 * (1 - t))))
        for i, (a, b, k) in enumerate(j.uniform(0, 1, (80 if back else 90, 3))): l = (9 if back else 16) * (.7 + .6 * k); y = (b * 330 + T * (430 if back else 620) * (.8 + .4 * k)) % 330 - 30; x = (a * 560 - y * .16) % 560 - 40; p.stroke([(x, y), (x - l * .16, y + l)], .35 if back else .5, (190, 212, 255), .42 if back else .62, 0)
LX, LY = 4, 33   # where the tree lies, and how high its middle
def y_rain(c, u, q, T):   # a big tree lies across the gate. DAIN looks left. He looks right. Nobody
    V = aim(-28 + 6 * u, 62, 1.06 + .06 * u); gate(c, V, T); rain(c, V, T, 1); under_(c, V, LX, 0, 104, .55); log(c, V, LX, LY, T, LOGN)
    x = min(-94., -174 + 62 * q); wk = x < -94; w_ = walk((x + 174) / 50, 'kaen'); l_ = sm_(1.5, 1.68, q) * (1 - sm_(2.1, 2.25, q)); r_ = sm_(2.2, 2.4, q)
    D(c, V, x, 1, dict(P(), **({a: w_[a] for a in ('hip', 'nf', 'ff', 'nh', 'fh', 'lean')} if wk else dict(nh=(7, 41), fh=(0, 41), lean=2 - 6 * l_ + 9 * r_)), yaw=48 * l_, mood='calm' if q < 1.45 else 'aim', look=(-1, 0) if l_ > .4 else (1, .1) if r_ > .3 else (.7, .1), head=-7 * l_ + 3 * r_, wind=.02), T, RAIN_, -16, .4, scol=(8, 12, 40))
    rain(c, V, T)
def y_lift(c, u, q, T):   # two fingers. He sets it down as if it were a cup
    up_ = ease((q - .55) / .9); k = np.clip((q - 1.6) / 1.65, 0, 1); go = 150 * k; dn = ease((q - 3.3) / .55); hd = 3 * sm_(4.0, 4.2, q); V = aim(lerp(-8, 84, ease((q - 1.3) / 2.)), 66, 1.16); shake(2.2 * np.exp(-max(0, q - 3.85) * 6) * (q > 3.85)); gate(c, V, T); rain(c, V, T, 1)
    e = up_ * (1 - dn); ly = LY + 82 * e; lx = LX + go; under_(c, V, lx, 0, 104, .55 - .3 * e); log(c, V, lx, ly, T, LOGN, 0, 1.6 * np.sin(q * 3) * e, .5 + 1.5 * np.exp(-abs(q - .8) * 4) + 3 * np.exp(-abs(q - 3.95) * 7))
    with world(c, V, lx) as p: [p.stroke([(a, y), (a - .3, y - 5)], .7, (190, 216, 255), .8, 0) for a, b, f in R_(14).uniform(0, 1, (22, 3)) * (200, 1, 1) - (80, 0, 0) for t in ((q * 1.5 + f) % 1,) for y in (ly - 14 - 190 * t * t,) if .6 < q < 3.4 and y > 4]
    x = -26 + go; w_ = walk(go / 50, 'kaen'); st = 0 < k < 1; g = ease((q - .1) / .4); lo = g * (1 - e) * (q < 4.0 or 1 - sm_(4.0, 4.2, q)); hy = ly - 19.2; base = {a: w_[a] for a in ('hip', 'nf', 'ff')} if st else dict(hip=(0, 46 - 23 * lo), nf=(-10, 0), ff=(10, 0)); f_ = sm_(3.98, 4.2, q)
    hand_ = (lerp(8, 22, g), lerp(40, hy, g)); hand_ = (lerp(hand_[0], 14 + 3 * np.sin(q * 26), f_), lerp(hand_[1], 52, f_))
    D(c, V, x, 1, dict(P(), **base, nh=hand_, fh=(lerp(lerp(-6, 19, lo), 17 - 3 * np.sin(q * 26), f_), lerp(lerp(42, 27, lo), 53, f_)), lean=31 * lo - 3 * e, mood='calm' if q < 3.9 else 'smile', look=(.5, .9 * e - .4), head=-12 * e + 4 * lo, wind=.05 + .1 * st, over=(lambda p, *a: two(p, v2(*hand_), v2(.12, 1.))) if g > .8 and f_ < .3 else None), T, RAIN_, -16, .4, scol=(8, 12, 40))
    if q > 3.85:   # the puddles jump
        with world(c, V, lx, -20) as p: t = q - 3.85; [p.fill(p.tube([(x_, y_ + 2.4 * k_), (x_, y_)], (.2, .5 + .6 * k_)), (190, 216, 255), .9) for a, b, k_ in R_(15).uniform(0, 1, (34, 3)) for x_, y_ in ((-86 + 200 * a + 60 * (b - .5) * t, 3 + (60 + 70 * k_) * t - 260 * t * t),) if y_ > 0]
    rain(c, V, T)
def y_shrug(c, u, q, T):   # RUNA: that tree? DAIN has never seen a tree. RUNA believes every word. PIM knows better
    e_ = sm_(2.75, 3.3, q); V = aim(lerp(6 + 6 * u, 26, e_), lerp(53, 58, e_), 1.72 + .10 * u + .75 * e_); gate(c, V, T, 0); under_(c, V, 178, 40, 104, .4, (30, 50, 60)); log(c, V, 178, LY, T, MORN_, 40); a = sm_(.2, .6, q) * (1 - sm_(1.15, 1.45, q)); s_ = sm_(1.2, 1.45, q) * (1 - sm_(2.35, 2.65, q)); b = q > 2.5; n = 5 * abs(np.sin((q - 2.7) * 5)) * (2.7 < q < 3.6)
    who(c, V, 'runa', -52, 1, dict(P(), nh=(7, 42), fh=(lerp(4, 33, a), lerp(41, 72, a)), mood='talk' if a > .4 and int(q * 7) % 2 else 'smile' if q < 1.3 else 'calm' if not b else 'brow_', look=(.9, .3) if q < 1.4 else (.9, 0), head=n - 3 * b, lean=2 + 2 * a), T, 0, MORN_, hold=on_(brows_) if b else None)
    pl = lambda p, *a: [fame_palm(p, v2(*h) + (0, 1), SR.unit_(v2(o, 1.)), 1.5, 'skin') for h, o in ((nh_, -.7), (fh_, .7))]; nh_, fh_ = (lerp(5, -18, s_), lerp(40, 58 + 1.5 * np.sin(q * 6), s_)), (lerp(2, 26, s_), lerp(41, 60 + 1.5 * np.sin(q * 6), s_))
    D(c, V, 0, -1, dict(P(), nh=nh_, fh=fh_, mood='calm' if q < 1.15 else 'roll' if q < 2.4 else 'mask3', look=(.8, 0) if q < 1.2 else (-.8, .9) if q < 2.4 else (.3, .3), head=5 * s_, hip=(0, 46 + 1.2 * s_), over=pl if s_ > .6 else None), T, MORN_)
    k = sm_(2.9, 3.15, q); h = (lerp(6, 18, k), lerp(40, 82, k)); who(c, V, 'pim', 50, -1, dict(P(), nh=h, fh=(3, 41), mood='smile' if q < 2.9 else 'joy', look=(.9, .3) if q < 2.7 else (-.6, 0), head=-3 + 5 * k, blink=3.55 < q < 3.68 or 1.3 < q < 1.38), T, 0, MORN_, hold=lambda p, *a: k > .5 and two(p, v2(*h) + (0, 1.6), v2(-.1, 1.), 1.15, 'skin', 1.3))
fame_palm = SR.fame.palm; AN.MOOD['mask3'] = (1.05, -.5, .9, 'smile')
def brows_(p, w, t): [p.fill(p.tube(P_, R0), (26, 16, 34), .95) for P_, R0 in (([(-1.9, 2.2), (.6, 4.6), (3.0, 4.0)], (.14, .44, .36)), ([(5.1, .3), (6.6, .7), (8.0, .6)], (.32, .32, .12)))]
# ---- 4 the first snow
def first_(c, T, n, seed):   # the first snow: few, and in no hurry
    with big(c) as p: [p.dot((480 * a + 7 * np.sin(T * (.7 + f) + 9 * f) - 5 * T) % 480, (290 * b + T * 13 * (.7 + .6 * f)) % 290 - 10, .7 + 1.2 * f, (255, 248, 244), .9) for a, b, f in R_(seed).uniform(0, 1, (n, 3))]
def y_soup(c, u, q, T):   # three bowls of soup. He moves a little closer, and nobody says anything about it
    V = aim(4 - 2 * u, 41, 2.12 + .16 * u); YARD['autumn'](c, V, T); first_(c, T, 60, 40); step(c, V, 0, 118, 0, 19, 0); e = ease((q - 1.7) / .7); le = ease((q - 2.7) / .8); dk = sm_(.4, .8, q) * (1 - sm_(1.4, 1.8, q)); so = lambda at: lambda p, *a: (bowl(p, at[0], at[1] - 3, .62, 'jade', 1, 1., 0, 1), steam(p, at[0], at[1] + 4, T, .8, 14))
    ph = (17, 41 + 17 * dk); who(c, V, 'pim', -58, 1, dict(SIT, hip=(0, 33), nf=(19, 8), ff=(23, 8), nh=(15, ph[1]), fh=(22, ph[1] + 1), mood='shut' if dk > .3 else 'joy' if q < 2.9 else 'smile', look=(.8, .4), lean=4 - 5 * dk, head=-8 * dk), T, 0, EVE_, hold=lambda p, *a: bowl(p, 18.6, ph[1] - 3, .8, 'milk', 1, 1., 22 * dk, 1))
    D(c, V, -14 + 8.5 * e, 1, dict(SIT, hip=(0, 24 + 1.6 * np.sin(np.pi * e)), nh=(14.6, 42), fh=(24, 43), mood='calm' if q < 2.6 else 'half2', look=(.6, -.5) if q < 1.6 else (.9, .1), lean=6, head=4 - 4 * e, under=so((19.4, 43))), T, EVE_)
    who(c, V, 'runa', 31, 1, dict(SIT, nh=(14.6, 42), fh=(24, 43), mood='calm' if q < 1.9 else 'smile', blink=2.5 < q < 2.62 or q > 3.5, look=(.6, -.3), lean=6 - 5 * le, head=3 - 6 * le), T, -10, EVE_, hold=so((19.4, 43)))
    first_(c, T, 18, 41)
AN.MOOD['half2'] = (.78, -.35, .5, 'smile')
SHOTS_ = [('y_show', 3.75, y_show), ('y_four', 3.0, y_four), ('y_sweep', 4.5, y_sweep), ('y_crown', 4.5, y_crown), ('y_laugh', 3.75, y_laugh), ('y_rain', 3.0, y_rain), ('y_lift', 4.5, y_lift), ('y_shrug', 4.5, y_shrug), ('y_soup', 4.5, y_soup)]
SAY_ = []
CUES_ = [('y_show', 0., 'winter yard: thin wind, soft snow hush, very quiet, through y_four'), ('y_show', 2.25, 'the bowl cracks in two in his hands: dry, small and clear, middle'), ('y_show', 2.35, 'crumbs of clay on stone, quiet'),
         ('y_four', .30, 'whole bowl taken up, tiny touch, very quiet'), ('y_four', .75, 'crack, second bowl, middle'), ('y_four', 1.05, 'two halves set down on the step, quiet'), ('y_four', 1.5, 'crack, third bowl, middle, a little higher'), ('y_four', 1.8, 'two halves set down, quiet'), ('y_four', 2.25, 'crack, fourth bowl, middle, the driest'), ('y_four', 2.55, 'two halves set down, quiet; PIM giggles, quiet'),
         ('y_sweep', 0., 'spring yard: birds, light air, very quiet, through y_laugh'), ('y_sweep', .1, 'straw broom on the ground, one long stroke, quiet'), ('y_sweep', .85, 'second stroke, quiet'), ('y_sweep', 1.62, 'a gust of wind lifts all the petals: soft whoosh, middle, one second'), ('y_sweep', 2.15, 'RUNA laughs, warm, quiet to middle, one second'),
         ('y_crown', 0., 'small bare steps on stone, five, very quiet, until 1.3'), ('y_crown', 1.55, 'PIM jumps: little breath, cloth, quiet'), ('y_crown', 1.875, 'the bowl lands on his head: round clay clonk, middle, the joke of the shot'), ('y_crown', 1.95, 'petals burst out and fall: soft rustle, very quiet'), ('y_crown', 2.17, 'PIM lands on the step, two feet, quiet'), ('y_crown', 2.6, 'RUNA laughs out loud, PIM giggles with her, middle, to the cut'),
         ('y_laugh', 0., 'the others are nearly still; hold the breath, birds only'), ('y_laugh', .75, 'he breathes in through the nose, very quiet'), ('y_laugh', 1.5, 'DAIN laughs for the first time: low, rusty, then free, middle, loudest of the piece, about 2 s; the music opens here'), ('y_laugh', 2.2, 'RUNA and PIM laugh along behind, quiet'),
         ('y_rain', 0., 'summer night rain on tiles and puddles, steady, middle; no thunder; through y_lift'), ('y_rain', .35, 'wet steps, three (.35, .80, 1.20), quiet'), ('y_rain', 1.5, 'he looks left: cloth, tiny, very quiet'), ('y_rain', 2.2, 'he looks right: cloth, tiny, very quiet'),
         ('y_lift', .55, 'the trunk comes off the ground: deep wood creak, roots tear, middle, nine tenths of a second'), ('y_lift', .8, 'leaves shake, water pours off, quiet, until 1.6'), ('y_lift', 1.75, 'wet steps under the load, six, one every .27 s, quiet'), ('y_lift', 3.8, 'the tree is set down: deep soft thud, puddles splash, leaves shiver, middle, never loud'), ('y_lift', 4.05, 'he dusts his hands, two small claps, quiet'),
         ('y_shrug', 0., 'summer morning: birds, one cicada, drops from the roof, quiet'), ('y_shrug', .35, 'RUNA points: sleeve, very quiet'), ('y_shrug', 1.25, 'he shrugs: cloth and a clink of the chain, quiet'), ('y_shrug', 2.5, 'one eyebrow: a single plucked note in the music, if there is room, quiet'), ('y_shrug', 2.95, 'PIM shows two fingers: tiny pop or two quick plucks, quiet'),
         ('y_soup', 0., 'first snow, evening: hush, a fire behind the paper walls, very quiet'), ('y_soup', .8, 'PIM drinks soup: one small slurp, quiet'), ('y_soup', 1.7, 'cloth on stone: he moves closer, very quiet'), ('y_soup', 2.7, 'RUNA breathes out, content, very quiet; music rings out to the end')]
