# Scenes 1 and 2: the last piece, the rewind, the shadow that was longer than he is.
from floor import *
from floor import _head
HITS = dict(c1_last=[('peel', 0.), ('claw', .1)], c1_near=[('peel', .02), ('cloth', .3)], c1_fade=[('peel', .10), ('close', .35)], c1_rewind=[('rewind', 0.), ('rewind', .52)], c2_bite=[('bite', .52)], c2_hand=[('drop', .16)])
def last_view(t, u, horn=0., grab=0., lift_=0., look=7, f=1., brimx=0., talk=None, bright=1., clawy=0., tight=0., fade=0.):   # THE picture of the film: his face, the head of his shadow, the hat's shadow over it, the fingers. grab 0..1 = the hand comes down and closes
    V.begin(); sx, sy = 356, 236 - 8 * lift_; p = last_piece(sx, sy, .92, lift_, t * 2., horn); b = V.soft(brim(sx + 40 - brimx, 64, 2.1, reach=None), 2.) * .62
    img = floor(246, 58, t, li=1.15 * bright, reach=260, shade=np.maximum(V.soft(p, 1.), b)); img = handlamp(img, 246, 58, bright, t); L = fear(t, look, f, talk, x=-134, y=2); q = seen(L); img = darken(img, sh(q, 8, 5) & ~q, .55, 3.); me = lay(img, L, lit(250, 30, 420, .55, 1.12) * bright)
    if fade: e = q & ~(sh(q, 2, 0) & sh(q, -2, 0) & sh(q, 0, 2)); k = np.where(e, max(.0, fade - .35), fade)[..., None]; me = np.where(q[..., None], me * (1 - k) + img * k + e[..., None] * fade * np.array((26, 40, 52)), me).clip(0, 255).astype(np.uint8)   # without his shadow nobody can see him: he goes with it
    img = me
    if grab > 0: g = ease(grab); C = claw(sx + 66 - 14 * g + 2 * np.sin(t * 1.7), -46 + 92 * g - 40 * lift_ + clawy, 1.9, 214 + 6 * np.sin(t * .9), .10 + .42 * np.clip(grab * 2 - 1, 0, 1) + .3 * tight, 1.1 - .3 * tight, arm=(sx + 120, -190), light=(-.7, .1)); q = seen(C); img = darken(img, sh(q, -7, 10) & ~q, .5, 2.); img = lay(img, C, 1.02 * bright)
    return V.grade(img)
def pulled(t, T): return .30 + .55 * go(t, 0, .7 * T) + .07 * abs(np.sin(t * 9)) * np.exp(-((t * 1.6) % 1) * 3)   # it comes off the stones in jerks
def c1_last(t, T, c): l = pulled(t, T); return last_view(t + .6, 0, grab=1., look=7, f=1., brimx=34, tight=1., lift_=l, clawy=-26 * l + 10)   # the very first picture: the hand has it already, and it is coming off the ground
def c1_near(t, T, c): from last import piece; return V.grade(piece(t + 1, 0., 1.6, .72, x=226, y=292, hatty=-34 + 104 * go(t, 0, .8 * T), eye=float(np.clip((t / T - .30) / .2, 0, 1))))   # what holds it
def c1_fade(t, T, c):   # and he goes with it
    l = .92 + .06 * np.sin(t * 7); f = .78 * go(t, .15 * T, .85 * T) * (1 - .35 * max(0., np.sin(t * 13)) * (t < .8 * T)); return last_view(t + 2, 0, grab=1., look=0 if t > .4 * T else 7, f=1., brimx=34, tight=1., lift_=l, clawy=-26 * l - 20 * go(t, .5 * T, T), fade=f)
def tear(img, t, k=1.):   # a tape running backwards: rows slip sideways, two bright bands
    o = img.copy(); r = np.random.default_rng(int(t * 30)); y = (t * 900) % 330 - 30; d = np.where(np.abs(YY[:, 0] - y) < 16, 26, 0) + np.where(np.abs(YY[:, 0] - (y + 150) % 330) < 7, -18, 0) + r.integers(-1, 2, H)
    for i in np.flatnonzero(d): o[i] = np.roll(o[i], int(d[i] * k), 0)
    b = (np.abs(YY - y) < 3) | (np.abs(YY - (y + 150) % 330) < 1.5); o[b & (BAYER < .6)] = (196, 206, 214); return o
def c1_rewind(t, T, c):
    if t / T < .52: return tear(c.glimpse(t / T / .52), t)   # back through the worst of the night
    u = (t / T - .52) / .48; V.begin()
    if u < .62:   # the pieces fly back: head -> whole, faster and faster
        v = 4 - 4.2 * (u / .62) ** 1.25; st = int(np.clip(np.ceil(v), 0, 4)); bite = float(np.clip(v - (st - 1), 0, 1)) if v > 0 else 0; img = floor(250, 120, t, li=1.2, shade=V.soft(onground(front(st, 62, 58, 14, z=1.5, bite=bite), 372, 62, 180), 1.)); r = np.random.default_rng(int(t * 30))
        for i in range(12):   # scraps of shadow on their way home
            a, d = r.uniform(0, 6.28), 260 * (1 - (u / .62 * 2.5 + i / 12) % 1); x, y = 270 + d * np.cos(a), 70 + d * .6 * np.sin(a); img = darken(img, np.hypot((XX - x) * np.cos(a) + (YY - y) * np.sin(a), 3 * ((YY - y) * np.cos(a) - (XX - x) * np.sin(a))) < 11, .85, .7)
        L = lying(250, 172); q = seen(L); img = lay(darken(img, sh(q, 0, 5) & ~q, .6, 2.), L, lit(250, 120, 320, .6, 1.05)); return tear(V.grade(img), t)
    v = (u - .62) / .38; n = int(30 * v); on = {-1: {k + 1000 * j: 1. for j in (0, 1) for k in range(66) if (k * 7 + j * 31) % 30 >= n}, 1: {k + 1000 * j: 1. for j in (0, 1) for k in range(66) if (k * 11 + j * 13) % 30 >= n}}   # every window in the street goes dark
    return tear(V.grade(AV.view((0, 1.9, 14 - 14 * ease(v), 150, 270.), t, [], on)), t)
# ---- scene 2: the lamp stands low behind him, so his shadow runs down the whole street
FEET, LONG, WIDE_ = 4.8, 21., 2.6
LAMP = (0., 1.25, 1.6, 2.4)
def himshade(stage=0, la=52, bite=1.): return AV.flat(front(stage, la, 40, z=3., bite=bite, side=1), 0., FEET, LONG, WIDE_, .055)
def ghost(img, cam, X, Z, z, a, s=1.15, t=0., d=-1, **k):   # a shadow that stands upright and belongs to nobody: you see the street through it
    x, y, p = AV.proj(cam, X, 0, Z); m = S.stamp(np.zeros((H, W), bool), S.whistler(round(s * p / 160, 2), still=1., lean=round(k.pop('lean', 40)), **k), x, y, d < 0); e = V.soft(m, 1.1) * a * np.clip(.86 + .08 * np.sin(YY * .11 + t * 2.3), 0, 1); return (img * (1 - e[..., None]) + np.array((5, 8, 17)) * e[..., None]).astype(np.uint8)
def c2_town(t, T, c):   # he walks towards it, slowly, because it whistles so far away
    stop = c.word(2, 6) / T; u = t / T; w = 1.35 * T * min(u, stop) * .42; f = 2 * np.pi * w / 1.3; mv = float(np.clip((stop - u) * 8, 0, 1)); cam = (1.0 - .25 * u, 3.2, w - .3 - .3 * u, 74, 300.); lz = w; V.begin()
    img = AV.view(cam, t, [(LAMP[0], LAMP[1], LAMP[2] + lz, LAMP[3])], shade=lambda X, Z: himshade()(X + .05 * np.sin(f / 2) * mv, Z - w)); x, y, p = AV.proj(cam, 0, 0, FEET + w)
    st = lambda q: (round(3 * np.sin(q)), max(0, round(4 * np.cos(q))) * mv, max(0, np.cos(q)) * .5 * mv); L = _behind(1.15, st(f), st(f + np.pi), round(np.sin(f), 1) * mv, x, y); q = seen(L); return V.grade(lay(img, L, np.clip(.50 + .55 * np.clip((XX - x + 40) / 80, 0, 1) * (YY < 400), 0, 1.05)))
def _behind(s, a, b, sw, x, y):   # his back, soles at (x, y)
    L = wren.back_walk(s, tuple(a), tuple(b), sw); m = L.m > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); return lift(L, round(x - (xs[0] + xs[-1]) / 2 + PAD), round(y - ys[-1] + PAD))
def c2_along(t, T, c):   # down the whole length of it, low over the stones, out to the hand; something stands on it
    u = t / T; g = ease(np.clip(u / .80, 0, 1)); z = -.6 + 8.6 * g; X = .9 + .5 * g; cam = (X, 3.1 - .5 * g, z, 78 + 8 * g, 300.); V.begin(); img = AV.view(cam, t, [(0., 1.25, 1.6 + .55 * max(0, z), 2.6)], shade=himshade(), amb=.22); hz = FEET + LONG * .455
    return V.grade(ghost(img, cam, 2.75, hz + .4, 1., 1.0 * ease(np.clip((u - .28) / .2, 0, 1)), t=t, d=-1, lean=36 + 30 * ease(np.clip((u - .72) / .28, 0, 1)), sack=round(3 * np.sin(t * 1.3)), s=1.45))
def c2_bite(t, T, c):   # from above: his hand on the stones; the brim tips over it; it is gone
    u = t / T; b = float(np.clip((u - .50) / .10, 0, 1)); V.begin(); m = S.stamp(np.zeros((H, W), bool), front(1 if b > 0 else 0, 78, 40, z=5.4, bite=b), -34, 540); g = ease(np.clip(u / .42, 0, 1)); d = go(t, .46 * T, .52 * T) - .8 * go(t, .60 * T, .85 * T)
    br = hatshade(400 - 60 * g - 74 * d - .3 * g, 38 + 6 * g + 74 * d, 1.0, .12 - .34 * d, (190, -150)); img = floor(-60, 210, t, zoom=1.0, reach=420, li=1.25, shade=np.maximum(V.soft(m, 1.), V.soft(br, 1.4) * .97)); r = np.random.default_rng(2)
    for i in range(16):   # the scraps fly up into the hat
        q = (u - .50 - i * .012) / .26
        if 0 < q < 1: x, y = 214 + r.uniform(-30, 30) + 100 * q, 160 + r.uniform(-22, 22) - 70 * q; img = darken(img, np.abs(XX - x) + np.abs(YY - y) * 1.6 < 9 * (1 - q), .9, 0)
    return V.grade(img)
STAGE_X = 1712   # where he stands in the side street picture
def c2_hand(t, T, c):   # his own hand falls. He lifts the dead arm into the light: on the wall the arm ends at the wrist
    u = t / T; a = go(t, .10 * T, .17 * T); r = go(t, .42 * T, .58 * T); j = .04 * np.sin(t * 31) * a * (1 - r); p = B.mix(B.P(0, 0, 3, 0, 0, fh=(6, 20), nh=(-3, 24)), B.P(-3, 5, 14, 2, 4, (-9, 0, 0), (8, 0, 0), nh=(9, 16), fh=(1, 26), shrug=2), a); p = B.mix(p, B.P(-1, 1, -3, 1, -2, nh=(12, 0), fh=(15, -9), shrug=1), r); p = B.add(p, hx=j * 20)
    F = figures((176, LINE + 3, 1, p, 'look' if u < .1 else 'scared', 1.2)); la = 30 * (1 - a) + 8 * a + 112 * r; m = lampshadow(front(1, round(la), 34, z=1.0), 306, KERB + 14, 1.36); cam = STAGE_X + 10 * u; return street(cam, t, None, F, m, li=1.15, on=lambda n: 1.25, night=.16)
def c2_face(t, T, c):   # who he is, while a hat grows on the wall behind him
    u = t / T; V.begin(); d = c.on(7); k = go(t, .1 * T, d); m = hatshade(352, 262 - 176 * k, 1.12, .05 * np.sin(t * .8), (150, 240)); s = street(STAGE_X + 40 + 6 * u, t, None, None, m, li=1.05, night=.18, on=lambda n: 1.2); img = np.asarray(Image.fromarray(s).filter(ImageFilter.GaussianBlur(1.6))).copy(); V.begin()
    say = next((i for i in (5, 6, 7) if c.on(i) - .1 <= t <= c.off(i)), None); L = fear(t, -4 if t < c.on(6) else 3 if t < d - .2 else 8, .62 if t < d else .9, None, turn=-3 if t < c.on(6) else 5 * go(t, d - .4, d), x=-70, shut=c.on(6) - .3); return V.grade(lay(img, L, lit(120, 20, 420, .5, 1.08)))
def c2_run(t, T, c):   # out of the light
    v = 175 * max(0, t - .25); k = v / 11.5 / 1.1 % 8; p = B.COIL if t < .25 else dead(B.run(k, 19), 1, 1, sway=4 * np.sin(k)); x = 170 + 60 * t; F = figures((x, LINE + 3, 1, p, 'alone', 1.1), li=1.35); return street(STAGE_X + v * .8, t, None, F, lampshadow(front(1, 60, 50, z=1.), x + 40, KERB + 30, 1.35), on=lambda n: 1. if n <= 5 else 0., li=1.05, night=.30)
