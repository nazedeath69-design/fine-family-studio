# "Stay?" of SCRIPT_3.md, 11:20: his first bowl. It is crooked. Spring again, a year later. f(c, u, q, T) as everywhere.   python3 stay.py = self-check
from seasons import *
import fame, mender as ME, anime as AN
from arrows import talk_
unit = AN.unit
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
AT6 = lambda i, n: AT[i] - sys.modules['part6_anime' if 'part6_anime' in sys.modules else '__main__'].st6(n)
WONK = [(-9.4, 8.2), (-7.4, 3.8), (-4.4, .9), (3.4, .7), (8.6, 3.8), (8.9, 10.2)]   # no potter would sign it
WCR = [[(-6, 8.6), (-3.6, 6.2), (-4.4, 3.4), (-1.6, 1.)], [(-3.6, 6.2), (.8, 5.2), (3., 2.2)], [(.8, 5.2), (4.6, 6.8), (6.6, 9.6)]]
def crook(p, x, y, k=1., rot=0., soup=0., drip=None):   # the crooked bowl; drip = seconds, one drop after the other
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); c.scale(k, k); p.part(p.path([(-3.8, -.8), (3.2, -.2), (3.8, 1.6), (-4.4, 1.6)]), 'clay_', .8, .3, .7); q = p.path(WONK, 0); p.part(q, 'clay_', 2.4, .9)
    c.save(); c.translate(0, 9.2); c.rotate(6.4); c.drawOval(skia.Rect.MakeLTRB(-9.3, -1.6, 9.3, 1.6), skia.Paint(AntiAlias=True, Color=C4(M['clay_'][0]))); c.drawOval(skia.Rect.MakeLTRB(-8.4, -1.2, 8.4, 1.2), skia.Paint(AntiAlias=True, Color=C4((214, 120, 50) if soup else M['clay_'][1]))); c.restore()
    for L in WCR: p.stroke(L, 1.5, (96, 54, 12), 1, 0); p.stroke(L, .95, (255, 206, 84), 1, 0)
    c.restore()
    if drip is not None:
        for i in range(2): t = (drip * 1.1 + .5 * i) % 1; p.fill(p.tube([(x - 2 * k, y - 60 * t * t), (x - 2 * k, y - 60 * t * t + 2.6)], (.9 * k, .2)), (226, 140, 60), 1)
WORD_ = [[(-48, 12), (-58, 18), (-68, 12), (-62, 2), (-50, -4), (-48, -16), (-60, -22), (-72, -15)], [(-30, 14), (-31, -12), (-26, -20), (-19, -16)], [(-41, 3), (-19, 5)], [(8, 0), (-2, 4), (-10, -6), (-6, -18), (4, -16), (9, -2), (9, -14), (15, -20)], [(23, 3), (25, -12), (33, -16), (40, 3)], [(41, 4), (38, -22), (28, -36), (19, -31)], [(54, 9), (60, 19), (70, 13), (66, 3), (60, -3), (60, -9)], [(60, -19), (60.6, -20)]]   # Stay?
def word_(p, k, z=1.):   # written stroke by stroke, a little shaky; returns where the brush is
    n = k * len(WORD_); o = WORD_[0][0]
    for i, L in enumerate(WORD_):
        g = np.clip(n - i, 0, 1)
        if g <= 0: break
        P_ = np.array(smooth_(L)); m = max(2, int(np.ceil(len(P_) * g))); P_ = P_[:m] * z; o = tuple(P_[-1]); [p.stroke(p.path([tuple(a) for a in P_], 0, False), w * z, col, 1, 0) for w, col in ((8.4, (96, 54, 12)), (5.8, (255, 206, 84)))]
    return o
def smooth_(L):   # points close together on the same line
    L = np.array(L, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; s = np.linspace(0, d[-1], max(4, int(d[-1] / 1.2)));
    from scipy.interpolate import make_interp_spline
    return make_interp_spline(d, L, k=min(3, len(L) - 1))(s)
def inside_(c, y, z, soup=0.):   # the bowl from above, as big as the picture allows. y = how far down
    p = AN.Pen(c, -1, .8); O = lambda a, b, h=0: p.path([(a * np.cos(t) * (1 + .03 * np.sin(3 * t + 1)), h + b * np.sin(t) * (1 + .05 * np.cos(2 * t + .6))) for t in np.linspace(0, 2 * np.pi, 40)[:-1]], 1)
    c.save(); c.translate(240, y); c.scale(z, -z); p.part(O(134, 92, -13), 'clay_', 8, 2.4); p.part(O(134, 88), 'clay_', 5, 2.); q = O(121, 77, 1); p.fill(q, M['clay_'][0], 1); p.fill(O(118, 73, -2), M['clay_'][1], 1); p.fill(O(96, 55, -9), M['clay_'][2], .55); return p, O
def b_paint(c, u, q, T):   # he writes. He has not been this careful with any sword
    V = View(20, 0, 2.2)
    with soft(c, 30): YARD['spring'](c, V, T)
    c.save(); c.scale(4, 4); p, O = inside_(c, 170, 1.22 + .05 * u); k = .06 + .94 * np.clip((q - .1) / 2.5, 0, 1); b = v2(*word_(p, k)); c.restore(); c.restore()
    c.save(); c.scale(4, 4); c.translate(240, 170); z = 1.22 + .05 * u; c.scale(z, -z); p = AN.Pen(c, -1, .8); F = lambda P_, r, m='skin': p.part(p.tube([v2(*a) for a in P_], r), m, 3, 1.); lift = 12 * ease((q - 2.7) / .3); t = b + v2(.6, .8) * lift + (.8 * np.sin(q * 33), .7 * np.sin(q * 27)); D_ = unit(v2(.62, -.78)) * (1, -1); D_ = v2(.50, .86) if 0 else v2(.80, .60)
    p.part(p.tube([t + D_ * 20, t + D_ * 104], (3., 3.6)), 'red', 1.6, .6); p.part(p.path([t, t + D_ * 11 + (-3.6, 5), t + D_ * 24 + (-2, 2.6), t + D_ * 24 + (2, -2.6), t + D_ * 11 + (3.6, -5)], 1), 'gold', 2, .7)
    h = t + D_ * 62; F([h + (210, -96), h + (116, -44), h + (44, -8)], (42, 38, 27), 'coat'); F([h + (112, -42), h + (56, -14)], (31, 27), 'wrap'); F([h + (64, -18), h + (30, -4), h + (14, 2)], (24, 23, 17)); [F([h + (22, 13 - 11 * j), h + (4, 14 - 11 * j), h + (-8, 7 - 11 * j)], (8., 7.8, 6.4)) for j in range(3)]; F([h + (26, -16), h + (8, -17), h + (-4, -8)], (9, 8, 6.6)); c.restore()
    petals(c, T, 18)
def yard2(c, V, T): YARD['spring'](c, V, T); cherry(c, V, 128, 70, T)
RUN_, BXY = 34, (18, 39)
def mine(c, V):   # what she was mending, put down beside her
    with world(c, V) as p: bowl(p, 68, 19, .6, 'jade', 1, .7)
def duo(c, V, T, rp, dp, hold=None, dh=None, dx=-34, pot=1): step(c, V, 0, 92, snow=0); mine(c, V); who(c, V, 'runa', RUN_, -1, dict(SIT, **{**dict(wind=.05), **rp}), T, 0, SPRING_, .3, hold=hold); D(c, V, dx, 1, dict(SIT, **{**dict(wind=.05, under=dh), **dp}), T, SPRING_); pot and (stove(c, V, T), pot_(c, V))
def b_put(c, u, q, T):   # he puts it in front of her, and can't get a word out
    V = aim(0, 46, 2.05 + .3 * ease(u), 150); yard2(c, V, T); g = ease((q - .5) / .7); r = ease((q - 1.45) / .4); m = [1.9, 2.35, 2.95]; op = any(0 < q - t < .22 for t in m); at = v2(lerp(18, 31, g), lerp(39, 43, g))
    duo(c, V, T, dict(nh=(17, 40), fh=(21, 40), mood='focus' if q < .9 else 'unsure' if q < 1.2 else 'smile', look=(.5, -1) if q < .8 else (.7, -.7) if q < 1.9 else (.8, .3), head=9 if q < .8 else 4 if q < 1.9 else 0),
        dict(nh=(lerp(at[0] - 1.5, 8, r), lerp(at[1] - 1, 62, r) if r else at[1] - 1), fh=tuple(at + (4 * (1 - r) - 6, -1)), lean=6 + 7 * g - 4 * r, mood='talk' if op else 'guilt' if q > 1.2 else 'worry', look=(.7, -.9) if q < 1.7 else (.8, .1) if op else (-.3, -.8), head=6 - 4 * r), hold=None)
    X = -34 + at[0]; w = q > .85
    with world(c, V) as p: crook(p, X, at[1] - 3 if not r else at[1] - 3, .72)
    petals(c, T, 26)
def b_word(c, u, q, T):   # inside, in gold
    V = View(20, 0, 2.2)
    with soft(c, 30): YARD['spring'](c, V, T)
    c.save(); c.scale(4, 4); p, O = inside_(c, 166, 1.24 + .06 * ease(u)); word_(p, 1.); sk = SR.WHO3['runa'][0]; c.restore(); c.restore()
    with big(c) as p: a = np.exp(-((q - .7) / .4) ** 2); p.glow(240, 166, 130, (255, 214, 110), .35 * a)
    c.save(); c.scale(4, 4); c.translate(240, 166); c.scale(1.24 + .06 * ease(u), -1.24 - .06 * ease(u)); p = AN.Pen(c, -1, .8)
    for s in (-1, 1): p.part(p.tube([(s * 230, -120), (s * 176, -74)], (44, 34)), 'milk', 4, 1.2); p.part(p.tube([(s * 186, -84), (s * 154, -48), (s * 138, -26)], (27, 26, 20)), sk, 3, 1.); [p.part(p.tube([(s * 146, -4 - 15 * j), (s * 136, 8 - 15 * j), (s * 124, 6 - 14 * j)], (8.6, 8.4, 6.8)), sk, 3, 1.) for j in (2, 1, 0)]
    c.restore(); petals(c, T, 18)
POT = -3.
def stove(c, V, T, f=1.):   # the soup, on a little stove in front of the step
    with world(c, V, POT, -20) as p:
        p.dot(0, 0, 17, (70, 70, 90), .35, 3); p.part(p.path([(-13, 0), (-11.6, 12), (11.6, 12), (13, 0)], 0), 'clay_', 1.8, .7); p.fill(p.path([(-6, 1.4), (-4.6, 7.6), (4.6, 7.6), (6, 1.4)], 1), (60, 20, 24)); [p.fill(p.path([(x - 1.7, 1.6), (x + .5 * np.sin(T * 9 + x), 6.4 + .8 * np.sin(T * 13 + x)), (x + 1.7, 1.6)], 1), (255, 170, 70)) for x in (-2.6, .4, 3.)]
        p.fill(p.path([(-12.4 * np.cos(z), 26.4 + 2.2 * np.sin(z)) for z in np.linspace(0, 6.28, 25)[:-1]], 1), (34, 30, 48)); p.fill(p.path([(-11 * np.cos(z), 25.8 + 1.5 * np.sin(z)) for z in np.linspace(0, 6.28, 25)[:-1]], 1), (206, 116, 52))
def pot_(c, V):   # its near side: it hides what hangs in the soup
    with world(c, V, POT, -20) as p: L = [(-12.4 * np.cos(z), 26.4 - 2.2 * np.sin(z)) for z in np.linspace(0, np.pi, 13)]; p.part(p.path(L + [(13.4, 20), (10.6, 13), (5, 11.4), (-5, 11.4), (-10.6, 13), (-13.4, 20)], 0), 'stone_', 2.6, .9); p.stroke(L, 1.3, M['stone_'][3], 1, 0)
def ladle(tip, full):   # in her fist, the handle runs along x; the spoon hangs level until she tips it
    def f(p, t=0., w=0.):
        c = p.c; p.part(p.tube([(-5, 0), (8, .4), (19, 0)], (1., 1.1, 1.)), 'wood', .6, .3); c.save(); c.translate(21, 0); c.rotate(float(-tip[1] + tip[0])); q = p.path([(-4.6, 1.6), (-4, -1.8), (0, -3.6), (4, -1.8), (4.6, 1.6)], 0); p.part(q, 'wood', 1, .4); full and p.fill(p.path([(-4.2, 1.5), (0, 2.1), (4.2, 1.5), (0, .9)], 1), (206, 116, 52)); c.restore()
    return f
def b_soup(c, u, q, T):   # she doesn't answer. She takes the ladle
    V = aim(13, 48, 2.85 + .12 * u, 150); yard2(c, V, T); k = sm_(.45, .95, q) * (1 - sm_(1.95, 2.45, q)); tip = 48 * sm_(1.05, 1.3, q) * (1 - sm_(1.75, 1.95, q)); f = sm_(1.2, 1.8, q); an = lerp(-41, -5, k); hd = lerp(v2(37, 24.6), v2(28.6, 44.4), k) + (0, 1.4 * np.sin(q * 5) * (1 - k)); h = hd - 21 * A(an)
    duo(c, V, T, dict(prop=1, hold=ladle((tip, an), .5 < q < 1.6), ang=an, nh=tuple(h), fh=(21, 30.4), mood='calm' if q < 2. else 'smile', look=(.6, -.8) if q < 2. else (.8, .2), head=6 if q < 2. else 0), dict(nh=(17, 39), fh=(20, 39), mood='worry' if q < 1.4 else 'shock' if q < 2.1 else 'unsure', look=(.8, .1) if q < .6 else (.8, -.3), blink=2.2 < q < 2.28), pot=0); stove(c, V, T)
    if k < .3:   # the handle stands in the soup, not behind the pot
        with world(c, V) as p: o = v2(RUN_, 0) + hd * (-.97, .97); e = o + A(180 - an) * (-.97 * 13) ; p.part(p.tube([o + (e - o) * .1, e], (1., 1.05)), 'wood', .6, .3)
    pot_(c, V)
    with world(c, V) as p:
        X, Y = RUN_ - 21, 29.4; crook(p, X, Y, .72, soup=f > .3); 1.15 < q < 1.8 and p.part(p.tube([(RUN_ - 24, 43.6), (X - .8, 41), (X - .4, Y + 6.6)], (1., .9, .7)), ((110, 50, 20), (170, 88, 36), (214, 124, 56), (250, 180, 100)), .5, .3);
    with big(c) as p: f > .3 and steam(p, *V.at((RUN_ - 20, 41)), T, V.s * .8)
    petals(c, T, 26)
steam = ME.steam
def b_yes(c, u, q, T):   # RUNA: Yes. ... It leaks.
    a = .9; w = a + (WORD[77] or d_(77) * .5); V = aim(2, 50, 2.3 + .12 * ease(u), 145); yard2(c, V, T); eat = ease((q - .1) / .3) * (1 - ease((q - .65) / .25)); y = q > a + .2; L = q > w + .5
    duo(c, V, T, dict(nh=(15 - 2 * eat, 40 + 15 * eat), fh=(20 - 2 * eat, 39 + 14 * eat), mood='talk' if talk_(77, T) else 'calm' if q < a else 'joy' if L else 'smile', look=(.6, -.6) if q < .7 or w - .3 < q < w + .4 else (.8, .2), head=4 - 12 * eat, blink=.3 < q < .7), dict(nh=(17, 39), fh=(20, 39), mood='unsure' if q < a + .15 else 'shock' if q < w - .1 else 'laugh' if L else 'relief', look=(.8, .1), head=-3 * y), hold=lambda p, *z: crook(p, 18 - 3 * eat, 38 + 12 * eat, .72, rot=24 * eat, soup=1, drip=q if q > .9 else None))
    with big(c) as p: steam(p, *V.at((RUN_ - 18, 50 + 10 * eat)), T, V.s * .8)
    petals(c, T, 26 + int(30 * ease((q - w) / 1.)), gust=2 * ease((q - w) / 1.6))
SHOTS_ = [('b_paint', 3.2, b_paint), ('b_put', 3.5, b_put), ('b_word', 1.9, b_word), ('b_soup', 2.7, b_soup), ('b_yes', .9 + d_(77) + 1.9, b_yes)]
SAY_ = [('b_yes', .9, 77)]
if __name__ == '__main__': n_ = {n: l for n, l, _ in SHOTS_}; assert all(t + d_(i) < n_[n] for n, t, i in SAY_); print('ok', round(sum(n_.values()), 2), 's')
