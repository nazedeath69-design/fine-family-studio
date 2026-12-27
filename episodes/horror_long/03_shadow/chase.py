# Scene 8, "On all fours", outside: the tall back folds down, the chase, the cart, the roofs, the white door.
from street3 import *
from whistler import Pen, hat, _bend, _tex
from shadow import A
_streaks0 = streaks
@lru_cache(16)
def streaks(*a, **k): return _streaks0(*a, **k)   # the same wood every frame
def fhat(p, c, eye=1., tilt=0., droop=1.):   # his hat from the front: a wide torn plate of straw, darkness under it, two wet points
    c = np.array(c, float); L = p.L; q = lambda x, y: c + (x * np.cos(np.radians(tilt)) - y * np.sin(np.radians(tilt)), x * np.sin(np.radians(tilt)) + y * np.cos(np.radians(tilt)))
    p.paint(p.limb([q(0, 0), q(1, -20), q(0, -40)], (17, 15, 5)), 'void', .30, 5, .2)
    if eye: [L.put(p.mask((), [(q(x, -13), 2.)]), 'white', .8 * eye, .8 * eye) for x in (-6.5, 6.5)]
    g = _tex(L, 5, .10, 1); p.paint(p.mask([[q(x, y) for x, y in ((-25, 4), (-22, 26), (-10, 34), (0, 29), (12, 35), (22, 25), (25, 4))]]), 'paper', .44, 9, .3, g); f = lambda x: -(abs(x) / 64) ** 2 * 17 * droop
    b = p.mask([[q(x, 9 + f(x)) for x in (-68, -50, -30, 0, 30, 50, 66)] + [q(x, y + f(x)) for x, y in ((66, -1), (59, -10), (52, -4), (43, -13), (34, -6), (14, -9), (-14, -9), (-32, -6), (-40, -15), (-49, -4), (-57, -12), (-68, -2))]]); p.paint(b, 'paper', .56, 5, .24, g); [L.put(p.limb([q(x, f(x)), q(x * 1.12, f(x) - l)], (1., .4)), 'paper', .5 * p.li) for x, l in ((-62, 12), (-44, 10), (47, 13), (62, 16))]
def frontbeast(L, x, y, s, k, li=1., eye=1., low=0., still=0., tilt=0.):
    """the Whistler on all fours, coming straight at us; k = rounds of the gallop"""
    p = Pen(L, x, y, s, 1, (-.3, -.9), li); w = 2 * np.pi * k; g = 1 - still; tr = _tex(L, 11, .05); b = 9 * np.sin(w) * g; J = lambda sd, ph: max(0., np.sin(w + ph)) * g
    for sd, ph in ((-1, 2.6), (1, 3.4)):   # hind legs, far behind: the knees stand highest
        l = J(sd, ph); f = np.array((sd * (62 - 10 * l), 30 + 30 * l)); t = np.array((sd * (66 + 10 * l), 176 + b + 12 * l)); j = np.array((sd * (92 - 8 * l), 100 + 14 * l)); p.paint(p.limb([(sd * 20, 112 + b), t, j], (11, 8, 5)), 'coat', .30, 6, .24, tr); p.paint(p.limb([j, f], (4.4, 3.4)), 'pale', .30, 3); p.hand(f, -96 + sd * 8, .1, .7, 26, .34)
    p.paint(p.mask([[(-36, 104 + b), (-31, 142 + b), (-10, 160 + b), (12, 159 + b), (31, 141 + b), (36, 104 + b), (26, 74 + b), (13, 52), (5, 72), (-6, 48), (-16, 70), (-28, 56)]]), 'coat', .44, 14, .3, _tex(L, 21, .08))
    for i in range(6): p.L.add(p.limb([(-26 + i, 142 + b - 9 * i), (0, 149 + b - 9 * i), (26 - i, 142 + b - 9 * i)], (.8, 1.2, .8)), .07)
    for sd, ph in ((-1, 0.), (1, .9)):   # forelegs reach round the head
        l = J(sd, ph); f = np.array((sd * (54 - 20 * l), 18 + 46 * l)); t = np.array((sd * (70 - 6 * l), 150 + b - 10 * low + 10 * l)); j = np.array((sd * (84 - 26 * l), 78 + 22 * l)); p.paint(p.limb([(sd * 27, 122 + b), t, j], (13, 9, 6)), 'coat', .50, 6, .26, tr); p.paint(p.limb([t + (j - t) * .8, j, f], (5.4, 4.6, 4)), 'pale', .52, 3); p.hand(f, -90 + sd * 6 - sd * 20 * l, .15 if l < .1 else 0., 1.1, 48, .58)
    fhat(p, (2 * np.sin(w * .5) * g, 104 + b * .5 - 14 * low), eye, tilt + 4 * np.sin(w * .5) * g); return L
def fold(L, x, y, s, k, head=0., li=.5, eye=0., light=(.5, -.85)):   # from his full height down to all fours: 0 upright .. 1 = Wh.crawl(still=1). Bones only move, nothing is stretched
    p = Pen(L, x, y, s, 1, light, li); tr = _tex(L, 11, .05); G = lambda a, b: go(k, a, b); bend = G(0, .52); drop = G(.50, 1.); hip = np.array((-104 + 26 * drop, 158 - 66 * drop)); a = 86 - 84 * bend; S_ = hip + A(a) * (104 + 36 * G(.3, .9)); S_[1] = max(S_[1], 96 + 58 * (1 - drop) * bend); mix_ = lambda u, v, q: np.array(u, float) * (1 - q) + np.array(v, float) * q
    def arm(hx, down, up_, b0, off):   # it hangs, comes down flat, and then the elbow climbs above his back
        q = G(*down); e = G(*up_); hang = S_ + (12 + off, -118); f = mix_(hang, (hx, 19), q) + (0, 24 * np.sin(np.pi * q)); f[1] = max(19, f[1]); j0, f = _bend(S_, f, 68, 66, 1 if q < .3 else -1) if e == 0 else (_bend(S_, f, 68, 66, -1)[0], f); D = S_ + (34, 62 * .82); r = np.hypot(*(f - D)); D = f + (D - f) * min(1, 120 / r); jc, _ = _bend(D, f, 62, 60, -1); t = mix_((S_ + j0) / 2, D, e); j = mix_(j0, jc, e)
        p.paint(p.limb([S_, t, j], (12, 8, 5.5)), 'coat', b0, 6, .26, tr); p.paint(p.limb([t + (j - t) * .8, j, f], (5, 4.2, 3.6)), 'pale', b0 + .02, 3); p.hand(f, np.degrees(np.arctan2(*(f - j)[::-1])) * (1 - q) - 8 * q, .15, .8, 44, b0 + .1, up=q > .95)
    def leg(fx0, fx1, b0):
        f = np.array((fx0 + (fx1 - fx0) * G(.3, .55), 12 + 7 * drop + 10 * np.sin(np.pi * G(.3, .55)))); e = G(.55, 1.); kn, f = _bend(hip, f, 80, 80, 1); D = hip + (-34, 51); r = np.hypot(*(f - D)); D = f + (D - f) * min(1, 120 / r); jc, _ = _bend(D, f, 62, 60, 1); t = mix_((hip + kn) / 2, D, e); j = mix_(kn, jc, e)
        p.paint(p.limb([hip, t, j], (12, 8.5, 6)), 'coat', b0, 6, .26, tr); p.paint(p.limb([t + (j - t) * (.95 - .15 * e), j, f], (5.6, 4.6, 3.8)), 'coat' if e < .3 else 'pale', b0, 3); p.hand(f, -10, .15, .8, 34, b0 + .1, up=e > .5) if e > .2 else p.paint(p.limb([f - (5, 4), f + (24, -5)], (4.6, 2.6)), 'pale', b0 + .1, 3)
    arm(128, (.34, .52), (.62, .92), .36, 8); leg(-96, -128, .34)
    n = np.array((-(S_ - hip)[1], (S_ - hip)[0])); n = n / np.hypot(*n); M_ = (hip + S_) / 2 + n * (6 + 14 * bend); u = np.linspace(0, 1, 15); q = np.array([(1 - t) ** 2 * hip + 2 * t * (1 - t) * M_ + t * t * S_ for t in u]); th = 11 + 8 * np.sin(u * np.pi * .9 + .9)
    rag = [q[i] - n * (th[i] + (14 if i % 2 else 3) * bend) + (0, -(1 - bend) * max(0, 40 - i * 22) * (1 if i % 2 else .6)) for i in range(15)]; K_ = p.mask([[*(q[i] + n * th[i] for i in range(15)), *rag[::-1]]], [(hip, 14), (S_, 16)]); p.paint(K_, 'coat', .50, 12, .34, _tex(L, 21, .08))
    for i in range(1, 14): k_ = p.mask((), [(q[i] + n * (th[i] - 1.5), 1.9 + .8 * (i % 2))]); L.put(k_, 'coat', .66 * li + .1 * bend)
    leg(-112, -96, .44); a2 = mix_(66, -8, G(.25, .75)) + head; nk = S_ + (6, 4); c = nk + A(a2) * (42 + 20 * drop) + A(76) * 10 * (1 - bend); p.paint(p.limb([nk, c], (9.5, 6)), 'pale', .36, 5); hat(p, c + (6, 2), 14 + 6 * bend * (1 - drop) - head * .5, eye); arm(96, (.16, .36), (.56, .86), .50, 0); return L
# ---------------------------------------------------------------- the bridge
@cached
def _bridge():
    L = Layer(); st = lambda k, b, seed: (L.put(k, 'metal', np.clip(b + .10 * blobs(L.m.shape, seed, 12, 3) - .16 * ((L.yy.astype(int) % 13 == 0) | ((L.xx.astype(int) + (L.yy // 13).astype(int) % 2 * 13) % 27 == 0)), 0, 1)))
    st(L.yy >= 196, .42, 3); k = L.rect(-PAD, 190, 540, 9); st(k, .56, 4); L.rim(k, 0, -1, .3, -.2); L.put((((L.xx - 240) / 120) ** 2 + ((L.yy - 292) / 74) ** 2 < 1), 'void', .3); r = np.abs(np.hypot((L.xx - 240) / 120, (L.yy - 292) / 74) - 1.05) < .055; L.add(r & (L.yy > 200), .10)
    tufts(L, -PAD, 130, lambda x: 276, 'grass', 5, 12, 40, .34); tufts(L, 350, 505, lambda x: 276, 'grass', 6, 12, 44, .34); return L
@lru_cache(1)
def nightsky():
    f = np.clip(YY / 200, 0, 1)[..., None] ** 1.2; i = np.array((14, 26, 50)) * (1 - f) + np.array((74, 112, 138)) * f; i = i * (1 + .20 * np.floor(blobs((H, W), 29, 80, 3) * 5 + BAYER) / 5)[..., None]; r = np.random.default_rng(6)
    for _ in range(90): x, y = int(r.integers(0, W)), int(r.integers(0, 150)); i[y, x] = np.array((170, 195, 215)) * r.uniform(.5, 1)
    return np.clip(i, 0, 255).astype(np.uint8)
HITS = {}
HITS['c8_fold'] = [('bones', .16), ('hand', .30), ('hand', .43), ('bones', .52), ('bones', .62), ('rush', .86)]
def c8_fold(t, T, c):   # without the sack he straightens; then he folds down, hand by hand, and starts
    u = t / T; st = .86; V.begin(); img = nightsky().copy(); L = _bridge_(); k = np.clip((u - .10) / .60, 0, 1); k = .12 * go(k, 0, .2) + .88 * k if k < 1 else 1.; F = Layer(); S0 = Layer(); p = Pen(S0, 96, 192, .56, 1, (.5, -.85), .5); P_ = [(np.cos(a) * 62 * (1 + .06 * np.sin(3 * a)), max(0, 34 + np.sin(a) * 44 * (1 + .05 * np.sin(5 * a)))) for a in np.linspace(0, 6.28, 40)]; p.paint(p.mask([P_]), 'wood2', .5, 18, .34, _tex(S0, 8, .07)); p.paint(p.limb([(38, 60), (66, 52), (80, 40)], (16, 7, 10)), 'wood2', .46, 6)
    img = lay(img, S0, .9); s = .54; hd = 10 * go(u, .02, .08) - 16 * go(u, .09, .14) + 14 * np.sin(max(0, u - .72) * 40) * (u > .72) * (u < .80) + 18 * go(u, .80, .83)
    if u < st:
        co = go(u, .80, .855); fold(F, 270 - 9 * co, 192, s, k, hd, .62, .9 * go(u, .70, .74)); F = affine(F, 0, 1 + .02 * co, 1 - .10 * co, 270, 192) if co else F; img = lay(img, F, 1.); e = seen(F); r = e & ~sh(e, -1, 1); img[r] = np.clip(img[r] * .5 + np.array((86, 122, 146)) * .55, 0, 255); img = lay(img, L, .74)
    else:   # over the edge, at us
        q = (u - st) / (1 - st); z = s + 2.9 * q ** 2.1; img = lay(img, L, .74); frontbeast(F, 268 - 28 * q, 192 + 330 * q ** 1.7 - 70 * np.sin(np.pi * min(1, q * 1.5)), z, .18 + .25 * q, .66, 1., still=0.); img = lay(img, F, 1.); e = seen(F); r = e & ~sh(e, -1, 1); img[r] = np.clip(img[r] * .5 + np.array((86, 122, 146)) * .5, 0, 255)
    return V.grade(motes(img, t, .4))
@lru_cache(1)
def _bridge_(): return _bridge()
HITS['c8_run'] = [('step', .06 + .085 * i) for i in range(11)] + [('gallop', x) for x in (.30, .42, .54, .65, .75, .84, .92)]
def c8_run(t, T, c):   # his face, and behind him, in the middle of the street, something long and low that gets bigger
    V.begin(); u = t / T; w = t * 2 * np.pi * 2.9; cz = 30 - 3.6 * t + .13 * np.sin(w); z = 24 * (1 - u) ** 1.1 + 4.4; bob = 7 * abs(np.sin(w / 2)); lp = [((m * 9.5 - cz % 9.5) + 1.2, (-2.7, 2.7)[int(m + cz // 9.5) % 2], 3.3, .95) for m in range(4)]; img, l = lane(cz, None, lp, .36, t=t, cx=-.5 + .1 * np.sin(w / 2), pitch=-round(bob * .5))
    x, y, _ = at(.55, z, -.5, -round(bob * .5)); B_ = frontbeast(Layer(), x, y, 2.69 / z, t * 2.1, 1.1); near_ = max(a * np.clip(1.2 - abs(z - q) / 5, 0, 1) for q, _, _, a in lp); img = V.contact(img, x, y + 1, 250 / z, 30 / z); img = near(lay(img, B_, .62 + .42 * near_), .5 + .5 * (1 - u)); lk = 8 * (go(u, .34, .38) - go(u, .54, .58)) + 8 * go(u, .78, .82)
    L = fear(t, lk, 1., turn=lk * 1.3, x=-104 + 6 * np.sin(w / 2), y=14 - round(bob * 1.6), shut=.62 * T); f = max(a * np.clip(1.1 - abs(q - 1.) / 3.2, 0, 1) for q, _, _, a in lp + [(lp[0][0] - 9.5, 0, 0, .95)]); return V.grade(motes(lay(img, L, np.clip(.66 + .36 * f - (XX - 240) / 1500, .5, 1.05)), t, .4))
# ---------------------------------------------------------------- the street from the side, with lamps that swing
@lru_cache(1)
def alley(): o = lane(4., None, night=.44)[0]; o = np.roll(o, 349 - 240, 1); return o
def strada(cam, t, layers, shade=None, on=lambda n: 1., sway=lambda n: 0., night=.24, li=1., hole=None):
    """town.street, but the lamps hang free (sway(n) = px) and layers = [(Layer, light 0..1 or None = from the lamps)] back to front"""
    V.begin(); m, s, nx, ny = (q[:, int(cam) % P:int(cam) % P + W] for q in houses()); img = np.zeros((H, W, 3), np.uint8); f = lambda n: float(on(n)) * (1 - .05 * (np.sin(t * 23 + n * 4) > .93)); LP = [(n, x, x + sway(n), f(n)) for n, x in lampx(cam)]; l = np.zeros((H, W), np.float32)
    for n, _, x, a in LP: l += a * np.clip(1.12 - np.hypot((XX - x) / 175, (YY - 70) / 150), 0, 1) ** 1.2 * V.facing((nx, ny), x, 60)
    dark = V.soft(shade, 1.6) if shade is not None else 0.; k = YY < KERB; ao = 1 - .45 * np.clip((YY - KERB + 16) / 16, 0, 1); q = np.clip(np.floor(s * (night * 2 + 1.05 * np.minimum(l * (1 - .88 * dark), 1.25)) * li * ao * 8 + (BAYER - .5) * .3), 0, 7).astype(np.uint8); img[k] = RAMP[m, q][k]
    g, wet, e = ground(cam); lg = np.zeros((H - KERB, W), np.float32); st = np.zeros_like(lg); y = np.arange(KERB, H)[:, None]; X = np.arange(W)[None]
    for n, _, x, a in LP: px = 240 + (x - 240) * 1.12; lg += a * np.clip(1.15 - np.hypot((X - px) / 190, (y - 222) / 62), 0, 1) ** 1.1 * np.clip(1 + e * .5 * np.sign(px - X), .5, 1.4); st += a * np.exp(-np.abs(X - px - 2 * np.sin(y * .9 + 3 * np.sin(y * .23))) / (7 + .1 * (y - KERB))) * np.exp(-(y - KERB) / 60.)
    for L, _ in layers: K_ = seen(L); b = K_[LINE - 16:LINE + 6].any(0); lg *= 1 - .6 * np.convolve(b, np.ones(9) / 9, 'same')[None] * np.exp(-((y - LINE - 1) / 6.) ** 2)
    v = g * (night * 1.7 + 1.35 * np.minimum(lg, 1.2)) * li; img[KERB:] = RAMP[MATS['road'], np.clip(np.floor(v * 8 + (BAYER[KERB:] - .5) * .3), 0, 7).astype(np.uint8)]; img = V.mirror(img, KERB + 3, np.vstack([np.zeros((KERB, W), np.float32), wet.astype(np.float32)]), 1.3, .42); a = np.zeros((H, W), np.float32); a[KERB:] = st * (.10 + .5 * wet) * li; img = V.air(img, a)
    if hole:   # a side street opens between the houses, and whoever is already in it
        img = np.where(hole[0][..., None], hole[1], img); e = hole[0] & ~sh(hole[0], 2, 0); img[e] = (92, 96, 100); img = lay(img, hole[2], .74) if hole[2] is not None else img
    for n, x0, x, a in LP:   # the arm stays, the lamp swings under it
        if -90 < x < W + 90:
            G = Layer(); G.put(G.rect(x0 - 18, 24, 3, 26) | G.rect(x0 - 16, 32, 20, 3), 'void', .6); h = (x, 47 - abs(x - x0) * .22); G.put(G.line([(x0 + 1, 34), h], 1), 'void', .6); d = np.radians((x - x0) * 2.4); r = lambda p, q: (h[0] + p * np.cos(d) + q * np.sin(d), h[1] - p * np.sin(d) + q * np.cos(d)); G.put(G.poly([r(-8, 1), r(8, 1), r(5, -4), r(-5, -4)]), 'metal', .4); G.put(G.poly([r(-6, 1), r(6, 1), r(4, 11), r(-4, 11)]), 'glow' if a > .1 else 'pale', .8 if a > .1 else .3, .9 * (a > .1)); img = lay(img, G, .6); img = V.lamp(img, int(h[0]), int(h[1]) + 6, 60, .55 * a * li, 4, t, cone=0, h=8); img = V.air(img, V.beam(h[0], h[1], .10 * a * li, t, end=LINE + 10))
    for L, w in layers: lm = w if w is not None else np.clip(night * 1.9 + .95 * sum(a * np.clip(1.1 - np.hypot((XX - x) / 210, (YY - 60) / 230), 0, 1) for _, _, x, a in LP), 0, 1.12) * li; img = lay(img, L, lm)
    return img
def barrel(L, x, y, r=17, h=44, i=0):
    u = lambda: (L.xx - x) / (r * (1 + .16 * np.clip(1 - ((L.yy - y + h / 2) / (h / 2)) ** 2, 0, 1))); k = (np.abs(u()) <= 1) & (L.yy <= y) & (L.yy > y - h) | L.ell(x, y - h, r, 4.5) | L.ell(x, y, r, 3.5); L.put(k, 'wood2' if i % 2 else 'wood', np.clip(.52 - .22 * u() + .05 * streaks(L.m.shape, 5 + i, axis=0) - .14 * (np.abs(u() * 3.2 % 1) < .12), 0, 1)); L.put(L.ell(x, y - h, r - 2, 3.4), 'void', .5)
    for f in (.16, .5, .84): b = k & (np.abs(L.yy - y + h * f) < 2); L.put(b, 'metal', np.clip(.52 - .24 * u(), .1, .9))
SP = 1980.   # px of street in c8_chase
CAM0 = 420
BX = 420 + SP * .245 + 205   # where the barrels stand
def path8(u):   # the Whistler in c8_chase: x on the screen, how high his ground is, how far he is turned, 1 = on the wall
    x = np.interp(u, (0, .12, .24, .34, .46, .60, .74, .82, .90, 1), (-120, 60, 128, 150, 132, 172, 262, 236, 176, 196)); hop = 76 * np.sin(np.pi * np.clip((u - .235) / .105, 0, 1)); w = go(u, .40, .49) - go(u, .755, .83); a = 34 * np.sin(np.pi * np.clip((u - .385) / .13, 0, 1)) - 30 * np.sin(np.pi * np.clip((u - .745) / .11, 0, 1)) + 12 * np.sin(np.pi * np.clip((u - .235) / .105, 0, 1)) * np.cos(np.pi * np.clip((u - .235) / .105, 0, 1)); return x, max(hop, 98 * w), a, w
@lru_cache(1)
def _swings(): U = np.linspace(0, 1, 800); X = [CAM0 + SP * u + path8(u)[0] + 58 for u in U]; return {n: next((u for u, x in zip(U, X) if x >= 150 + 330 * n), 9.) for n in range(-2, 12)}
def swing8(n, u, T): d = (u - _swings().get(n, 9.)) * T; a = 1. if path8(min(1, max(0, _swings().get(n, 9.))))[3] > .5 else .45; return 0. if d < 0 else 24 * a * np.exp(-d * .7) * np.sin(d * 7.5)
HITS['c8_chase'] = [('gallop', round(.03 + .0385 * i, 4)) for i in range(25)] + [('leap', .235), ('barrels', .31), ('wall', .45), ('shutter', .56), ('shutter', .66), ('land', .82)] + [('step', round(.01 + .0415 * i, 4)) for i in range(24)]
def c8_chase(t, T, c):   # over the barrels, up the wall, across it, over his head and down again
    u = t / T; cam = CAM0 + SP * u; gx, up_, a, w = path8(u); wx = 344 + 8 * np.sin(u * 14) + 30 * go(u, .84, .95); k = SP * u / 11.5 / ZW % 8; pan = np.exp(-max(0, u - .82) * 18) if u > .82 else 0; dk = go(u, .60, .68) - go(u, .78, .84)
    p = dead(B.add(B.run(k, 19 + 7 * dk), hy=5 * dk + 3 * pan, nod=2 * dk), 1, 2, True); F = put_wren(Layer(), wx, LINE + 3, B.key(1, p), 'scared' if int(t * 10) % 14 < 6 or dk > .3 else 'look'); G = Layer(); y = LINE - 5 + (-3) * w; Wh.crawl(G, gx, y, .66, SP * u / (Wh.STRIDE * .66), look=-10 - 14 * w * (u > .55), light=(-.2, -.95), li=1.06, reach=(176, 34 + 30 * np.sin(u * 60)) if u > .86 else None); outline(G)
    if w > .62: G = Layer(); wy = 88 + 5 * np.sin(u * 40); r_ = go(u, .635, .665) - go(u, .70, .73); hx_, hy_ = wx - 8, LINE - 92; Wh.cling(G, gx + 6, wy, .68, cam + gx, (1, .0), 1.04, look=10 + 14 * r_, reach=(hx_, wy + (hy_ - wy) * r_) if r_ > .02 else None); outline(G)   # flat on the wall: every hand holds one spot of it
    else:
        if abs(a) > .5: G = affine(G, a, 1, 1, gx, y - 60)
        if up_ > .5: G = mv(G, 0, -up_)
    Q = Layer(); bx = BX - cam; g = (u - .31) * T   # the barrels: he kicks one over as he lands
    if -260 < bx < W + 60:
        [barrel(Q, bx + q * 40, LINE - 24 - 4 * (q % 2), 17, 44, q) for q in (0, 1)]; barrel(Q, bx + 20, LINE - 66, 16, 38, 3) if g < 0 else None
        if g >= 0: R = Layer(); barrel(R, bx + 20, LINE - 66, 16, 38, 3); q = min(1, g / .42); Q = merge(Q, affine(mv(R, 66 * g if g < 1 else 66, 58 * q * q - 14 * np.sin(np.pi * q)), -210 * min(1, g / .6), 1, 1, bx + 20 + 66 * min(g, 1), LINE - 85 + 58 * q * q - 14 * np.sin(np.pi * q)))
    M = np.zeros((H, W), bool); S.stamp(M, sil(B.key(1, p), 2, 1.1), wx + 26, LINE - 22); K_ = seen(G); M |= wallshadow([(K_, 66 - 44 * w, -34 + 20 * w, 1.62 - .5 * w)]) if w < .98 else sh(K_, 16, 14); img = strada(cam, t, ([(G, None), (Q, None), (F, None)] if w > .3 else [(Q, None), (G, None), (F, None)]) if u > .3 else [(Q, None), (G, None), (F, None)], M, sway=lambda n: swing8(n, u, T), night=.25)
    if w > .5:   # plaster comes off where his hands were
        r = np.random.default_rng(4)
        for i in range(16): b = r.uniform(.44, .78); d = (u - b) * T; X = CAM0 + SP * b + path8(b)[0] + r.uniform(-60, 80) - cam; 0 < d < .7 and cv(img, X + r.uniform(-20, 20) * d, 140 + 190 * d * d + r.uniform(-6, 6), r.integers(1, 4), (120, 118, 110))
    for b, X in ((.32, 120), (.82, 200)): img = dust(img, t, X - SP * (u - b) * .9, LINE, (u - b) * T * 1.6, 60, 18, int(b * 100), (96, 104, 116), .45)
    return V.grade(img)
def cv(img, x, y, r, col): x, y = int(x), int(y); img[max(0, y):max(0, y + r), max(0, x):max(0, x + r)] = col
# ---------------------------------------------------------------- the cart
def cart(L, x, y, tilt=0., li=1., wheel=0., s=1.):   # a two-wheeled handcart; (x, y) = ground under its axle; tilt = degrees its left end is up
    a = np.radians(tilt); q = lambda u, v: (x + s * (u * np.cos(a) + v * np.sin(a)), y - 25 * s - s * (-u * np.sin(a) * 1. + v * np.cos(a)) + 0.); p_ = lambda *p: L.poly([q(*b) for b in p])
    L.put(p_((-64, 2), (60, 2), (60, 8), (-64, 8)), 'wood2', .5); [L.put(p_((u, 6), (u + 5, 6), (u + 5, 40), (u, 40)), 'wood', .46) for u in (-62, -32, -2, 28, 55)]
    for v in (12, 22, 32): k = p_((-64, v), (60, v), (60, v + 7), (-64, v + 7)); L.put(k, 'wood', .56 + .06 * streaks(L.m.shape, 30 + v)); L.rim(k, 0, -1, .2, -.24)
    k = p_((58, 3), (112, 9), (112, 13), (58, 8)); L.put(k, 'wood2', .6); L.rim(k, 0, -1, .16, -.2); L.put(p_((106, 6), (111, 6), (111, 18), (106, 18)), 'wood2', .5); c_ = q(0, 0); r = np.hypot(L.xx - c_[0], L.yy - c_[1]); k = np.abs(r - 23 * s) < 2.8 * s; L.put(k, 'metal', .5); L.add(k & (L.yy < c_[1]), .14); L.put(np.abs(r - 20 * s) < 1.4 * s, 'wood', .5)
    for i in range(4): e = np.radians(wheel + i * 45); L.put(L.line([(c_[0] - 19 * s * np.cos(e), c_[1] - 19 * s * np.sin(e)), (c_[0] + 19 * s * np.cos(e), c_[1] + 19 * s * np.sin(e))], 3), 'wood', .52)
    L.put(r < 4 * s, 'metal', .66)
HITS['c8_cart'] = [('step', .03), ('step', .09), ('step', .15), ('grab', .20), ('wood', .27), ('crash', .40), ('crates', .43), ('gallop', .46), ('gallop', .53), ('slide', .57), ('gallop', .70), ('gallop', .77), ('wood', .74)]
CX = 760   # where the cart stands
def c8_cart(t, T, c):   # he throws it over behind him. The other one goes through under it, flat, without slowing down
    u = t / T; cam = CX - 330 + 100 * go(u, 0, .30) + 60 * go(u, .30, .62) + 520 * max(0, (u - .58) / .42) ** 1.6; x = CX - 232 + 312 * u / .20 if u < .20 else CX + 80 + 16 * go(u, .20, .26) + 14 * go(u, .30, .40) if u < .40 else CX + 110 + 480 * (u - .40) + 1060 * (u - .40) ** 2; k = (x - CX) / 11.5 / ZW % 8; h = np.clip((u - .20) / .20, 0, 1)
    p = B.run(k, 19); heave = B.mix(B.P(-9, 12, 12, 1, 2, (-14, 0, 0), (9, 0, 0), (4, 10), (18, 12), 2), B.P(4, 4, -16, -2, 0, (-13, 0, 20), (10, 0, 0), (-6, -14), (12, -12), 2), go(h, .25, .8)); p = B.mix(B.mix(p, heave, go(u, .185, .215)), B.run(k, 20), go(u, .39, .43)); p = dead(p, 1, 2, True); F = put_wren(Layer(), x - cam, LINE + 3, B.key(1, p), 'look' if u < .2 else 'scared')
    f = go(h, .15, 1.) ** 1.6; tl = -64 * f + 5 * np.exp(-max(0, u - .40) * 30) * np.sin((u - .4) * 90) * (u > .40); C_ = Layer(); cx = CX + 58 - 30 * f; cart(C_, cx - cam, LINE - 3 - 46 * f, tl, wheel=u * 300 if u > .2 else 0)   # it stands on its shafts, the box in the air
    r = np.random.default_rng(3)
    for i in range(4):   # the crates that were on it
        g = max(0, u - .27 - .02 * i) * T; X = CX + 20 + 26 * (i % 2) - 22 + (r.uniform(-150, -40)) * min(g, .62); y0 = LINE - 66 - 15 * (i // 2); Y = min(LINE - 2 + 4 * (i % 2), y0 - 90 * g + 420 * g * g) if g else y0; b = 15; R = Layer(); q = R.rect(X - cam - b / 2, Y - b, b, b); R.put(q, 'wood', .56); R.rim(q, -1, -1, .2, -.24); R.put(R.line([(X - cam - b / 2, Y - b), (X - cam + b / 2, Y)], 2) & q, 'wood', .36); C_ = merge(C_, affine(R, -300 * min(g, .55) * (1 if i % 2 else -1), 1, 1, X - cam, Y - b / 2) if g else R)
    G = Layer(); v = np.clip((u - .40) / .60, 0, 1); gx = CX - 420 + 1060 * v; y = LINE - 4; low = go(gx, CX - 160, CX - 70) - go(gx, CX + 95, CX + 190); lay_ = [(C_, None), (F, None)]
    if u > .36:
        Wh.crawl(G, gx - cam, y, .66, 1060 * v / (Wh.STRIDE * .66), low=low, look=-10 * (1 - low), head=-10 * low, light=(-.2, -.95), li=1.06); outline(G)
        if low > .02: G = affine(G, 0, 1 + .16 * low, 1 - .42 * low, gx - cam, y)
        lay_ = [(G, None), (C_, None), (F, None)]
    M = np.zeros((H, W), bool); S.stamp(M, sil(B.key(1, p), 2, 1.1), x - cam + 26, LINE - 22); M |= wallshadow([(seen(G), 60, -34, 1.45)]) if u > .36 else False; hitn = lambda n: 0.; img = strada(cam, t, lay_, M, sway=lambda n: 13 * np.sin((u - .6) * T * 7) * np.exp(-(u - .6) * T * .8) * (u > .6), night=.26)
    img = dust(img, t, CX - cam + 10, LINE + 2, (u - .40) * T * 1.2, 74, 26, 5, (110, 108, 108), .5); return V.grade(img)
# ---------------------------------------------------------------- the corner and the roofs
@cached
def _roofs():
    L = Layer(1100, H); r = np.random.default_rng(5); x = -PAD; i = 0
    while x < 1120:
        w = int(r.integers(150, 230)); y = 178 + int(r.integers(-10, 12)); k = L.poly([(x, y + 34), (x + 26, y), (x + w - 26, y), (x + w, y + 34), (x + w, 300), (x, 300)]); rows = ((L.yy - y) // 7).astype(int); L.put(k, ('plum', 'roof', 'wood')[i % 3], np.clip(.42 + .06 * (((L.xx + rows % 2 * 5) // 10).astype(int) * 7919 % 5 - 2) / 2 - .16 * ((L.yy - y).astype(int) % 7 == 6) - .10 * ((L.xx + rows % 2 * 5).astype(int) % 10 == 0), 0, 1)); q = k & ~sh(k, 0, 2); L.put(q, 'metal', .72)
        c = x + int(r.integers(46, w - 60)); k = L.rect(c, y - 40, 24, 48); L.put(k, 'wood', np.where(L.yy.astype(int) % 6 == 0, .2, .46)); L.rim(k, -1, 0, .2, -.2); k = L.rect(c - 3, y - 44, 30, 6); L.put(k, 'white', .5); L.rim(k, 0, -1, .2, -.2); [L.put(L.rect(c + a, y - 53, 7, 10), 'wood', .5) for a in (2, 14)]; x += w; i += 1
    return L
@lru_cache(1)
def roofs(): return _roofs()
CR = (.33, .64)
HITS['c8_roof'] = [('step', .02), ('step', .055), ('step', .09), ('skid', .125), ('step', .18), ('gallop', .13), ('gallop', .165), ('wall', .215), ('wall', .245)] + [('tiles', x) for x in (.36, .42, .48, .54, .60)] + [('tile falls', .72), ('smash', .775), ('fingers on wood', .70), ('creak', .74)] + [('fingers on wood', x) for x in (.80, .84, .88, .92)]
def c8_roof(t, T, c):   # he takes the corner; it takes the roof
    u = t / T
    if u < CR[0]:
        q = u / CR[0]; cam = 1500 + 60 * go(q, 0, .4); off = round(1560 - cam); gap = 318 + off; x = 40 + 302 * min(1, q / .36) if q < .36 else 342 + 20 * go(q, .36, .5); k = (40 + 302 * min(1, q / .36)) / 11.5 % 8; sk = go(q, .33, .37) - go(q, .48, .54); inn = go(q, .52, 1.); p = B.mix(B.run(k if q < .5 else (q * 40) % 8, 18), B.P(-14, 13, -20, 2, 2, (2, 0, -8), (14, 0, -14), (-14, 10), (20, 4), 2), sk); p = dead(p, 1, 2, True); z = 1. - .55 * inn; F = put_wren(Layer(), x - 11 * inn, LINE + 3 - 70 * inn, B.key(1, p), 'look' if q < .4 else 'scared', round(z, 2))
        g = np.clip((q - .10) / .80, 0, 1); G = Layer(); X = min(-190 + 640 * g, 150); cl = np.clip((g - .53) / .47, 0, 1); a = 84 * go(cl, 0, .32); Wh.crawl(G, X, LINE - 5, .62, (640 * g) / (Wh.STRIDE * .62), look=-14, light=(-.2, -.95), li=1.06); outline(G); G = mv(affine(G, a, 1, 1, X - 50, LINE - 40), 96 * go(cl, 0, .32), -30 * go(cl, 0, .32)) if cl > 0 else G
        if cl > .24: d = 560 * (cl - .24); G = Layer(); Wh.cling(G, 236, 128 - d, .66, d, (0, -1), 1.06, look=-6); outline(G)   # straight up, hand over hand
        ga = (XX >= gap - 18) & (XX < gap + 80) & (YY < KERB + 2)
        M = np.zeros((H, W), bool); S.stamp(M, sil(B.key(1, p), 2, 1.1), x + 26, LINE - 22) if inn < .1 else None; M |= (wallshadow([(seen(G), 40, -30, 1.35)]) if cl == 0 else sh(seen(G), 14, 10)) & (XX < gap - 18); img = strada(cam, t, [(G, None)] if inn > .3 else [(G, None), (F, None)], M, sway=lambda n: 16 * np.sin((q - .7) * 24) * np.exp(-(q - .7) * 3) * (q > .7), night=.27, hole=(ga, np.roll(alley(), off, 1), F if inn > .3 else None)); img = dust(img, t, 336, LINE, (q - .36) * T * .33 * 1.6, 36, 12, 3, (96, 104, 116), .4); return V.grade(img)
    if u < CR[1]:   # up there, against the sky: long, low, and faster than anybody runs
        q = (u - CR[0]) / (CR[1] - CR[0]); V.begin(); cam = 60 + 420 * q; img = nightsky().copy(); gx = -150 + 620 * q ** .9; G = Layer(); R = roofs(); y = 181 - 40 * np.sin(np.pi * np.clip((q - .30) / .18, 0, 1)) - 34 * np.sin(np.pi * np.clip((q - .70) / .16, 0, 1)); w = gx + cam; Wh.crawl(G, gx, y, .72, (gx + cam) / (Wh.STRIDE * .72), look=-6, light=(.4, -.9), li=.66); outline(G); far_ = Layer(); far_.put(far_.yy > 150 + 14 * np.abs(((far_.xx + cam * .3) % 90) / 45 - 1), 'fog2', .5); img = lay(img, far_, .9); img = lay(img, G, .95); e = seen(G); r = e & ~sh(e, 0, 1); img[r] = np.clip(img[r] * .6 + np.array((90, 126, 150)) * .55, 0, 255); c_ = int(cam); RL = Layer(); [setattr(RL, n, getattr(R, n)[:, c_:c_ + RL.m.shape[1]]) for n in 'mse']; img = lay(img, RL, .86); rr = np.random.default_rng(9)
        for i in range(22):   # tiles slide off behind him
            b = rr.uniform(.05, .95); d = (q - b) * (CR[1] - CR[0]) * T
            if 0 < d < 1.3: X = -150 + 620 * b ** .9 + 60 * b + 420 * b - cam + rr.uniform(-70, 90) + rr.uniform(-50, 20) * d; Y = 182 + 26 * d + 170 * d * d; L = Layer(); a = d * rr.uniform(-7, 7); L.put(L.poly([(X + 5 * np.cos(a + j) * (1.3 if j % 2 else 1), Y + 4 * np.sin(a + j)) for j in (0, 1.2, 3.14, 4.34)]), 'plum', .7); img = lay(img, L, .9)
        return V.grade(motes(img, t, .4))
    q = (u - CR[1]) / (1 - CR[1]); V.begin(); d = 250 * go(q, .10, .92); by = -120 + d; img = overwren().copy(); G = Layer(); Wh.cling(G, 350, by, .84, d + 40, (0, 1), 1., look=-4 + 10 * go(q, .6, .8), eye=go(q, .5, .62)); outline(G); e = seen(G)   # his back against the houses, not a step further. And down the wall, hand under hand, comes the hat
    img = darken(img, sh(e, -12, 16) & ~e, .55, 5.); img = lay(img, G, np.clip(.98 - (YY - 60) / 700, .7, 1.)); lk = 8 * go(q, .40, .46); L = fear(t, lk, .6 if q < .42 else 1., turn=9 * go(q, .44, .56), x=-96, y=18 + round(1.2 * np.sin(t * 9)), shut=T * .70); img = lay(img, L, np.clip(.80 - (XX - 240) / 1500, .55, 1.)); fall = (q - .22) / .16
    if 0 < fall < 1: X, Y = 268 + 14 * fall, -20 + 320 * fall * fall; G = Layer(); a = fall * 9; G.put(G.poly([(X + 15 * np.cos(a + j) * (1.3 if j % 2 else 1), Y + 11 * np.sin(a + j)) for j in (0, 1.2, 3.14, 4.34)]), 'plum', .8); img = lay(img, outline(G), .9)
    return V.grade(motes(img, t, .4))
@lru_cache(1)
def overwren(): V.begin(); m, s_, nx, ny = (a[14:14 + H // 2, 1180:1180 + W // 2].repeat(2, 0).repeat(2, 1) for a in houses()); l = .30 + .75 * np.clip(1.1 - np.hypot((XX - 470) / 330, (YY - 40) / 230), 0, 1); return near(RAMP[m, np.clip(np.floor(s_ * l * 1.5 * 8 + (BAYER - .5) * .4), 0, 7).astype(int)], 1.5)   # the wall right behind him, large; the lamp hangs on the right
# ---------------------------------------------------------------- the white door
@cached
def _front():
    L = Layer(); e = (L.yy.astype(int) % 14 == 0) | (L.xx.astype(int) % 21 == 0); b, f = blobs(L.m.shape, 51, 40, 3), blobs(L.m.shape, 52, 6); L.put(L.yy < 230, 'metal', np.clip(.50 + .10 * b + .04 * f - .14 * e, 0, 1)); L.put(L.yy >= 230, 'white', np.clip(.40 + .06 * f, 0, 1)); L.add(L.rect(-PAD, 230, 600, 2), -.2)
    k = L.rect(222, 26, 140, 204); L.put(k, 'metal', .66); L.rim(k, -1, -1, .2, -.2); L.put(L.rect(236, 40, 112, 190), 'void', .3); return L
@lru_cache(1)
def front_(): return flat(_front())
def whitedoor(L, x, y, w, h, o=0., hinge=1):   # thick insulated door with a long lever; o = how far it stands open; hinge 1 = on the right
    v = max(10, w * (1 - .84 * o)); x0 = x + w - v if hinge > 0 else x; ed = 13 * o; k = L.rect(x0, y - h, v, h); L.put(k, 'white', np.clip(.80 - .16 * o + .04 * blobs(L.m.shape, 33, 14, 3), 0, 1)); L.rim(k, -1, -1, .1, -.24); u = v / w
    if ed > 1: k = L.rect(x0 - ed if hinge > 0 else x0 + v, y - h, ed, h); L.put(k, 'pale', .56); L.rim(k, -1, 0, .2, -.2)
    q = L.rect(x0 + 9 * u, y - h + 10, v - 18 * u, h - 20); L.add(q & ~sh(q, 1, 1), -.2); L.add(q & ~sh(q, -1, -1), .1); [L.put(L.rect(x0 + (v - 6 * u if hinge > 0 else 0), y - h * f, 8 * u, 16), 'metal', .5) for f in (.86, .2)]
    lx = x0 + (14 * u if hinge > 0 else v - 14 * u); k = L.rect(lx - 6 * u, y - h * .56, 12 * u, 22) | L.line([(lx, y - h * .5), (lx + (46 if hinge > 0 else -46) * u, y - h * .5 - 2)], 7); L.put(k, 'metal', .76); L.rim(k, 0, -1, .2, -.3); return x0
CS = (.31, .52)
HITS['c8_store'] = [('step', .02), ('step', .05), ('step', .08), ('lever', .12), ('door open', .135), ('lamp', .135), ('gallop', .17), ('gallop', .195), ('door shut', .235), ('lamp off', .235), ('slap', .262), ('lamp', .33), ('door shut', .405), ('lamp off', .405), ('cloth', lambda T, c: c.word(38, 9)), ('hand', lambda T, c: c.word(38, 11))]
def c8_store(t, T, c):   # in, and shut. The lamp up there burns only while the door is open
    u = t / T; so = c.word(38, 9) - .25
    if u < CS[0]:
        V.begin(); o = go(u, .12, .15) - np.clip((u - .205) / .03, 0, 1) ** 2; x = 50 + 172 * min(1, u / .105); k = (x + 40) / 11.5 % 8; inn = go(u, .155, .195); p = B.mix(B.run(k, 18), B.P(-6, 5, -14, 0, 0, (-10, 0, 0), (9, 0, 0), (17, 2), (18, 12), 2), go(u, .10, .115) - go(u, .15, .165)); p = B.mix(p, B.run((u * 260) % 8, 16), go(u, .155, .165)); p = dead(p, 1, 2, True); F = put_wren(Layer(), x + 62 * inn, 252 - 17 * inn, B.key(1, p), 'look' if u < .11 else 'scared', 1.)
        with cold():
            img, l = lit(front_(), [(290, 130, 40 + 260 * o, 260, .7 * o), (60, -40, 420, 330, .55)], .34); g = YY - 230; fan = np.clip((XX - 236 + g * 1.6) / 12, 0, 1) * np.clip((348 - 112 * (1 - o) * 0 + g * .5 - XX) / 12, 0, 1) * (g >= 0) * o; img = V.air(img, .5 * fan); k_ = (XX >= 236) & (XX < 348) & (YY >= 40) & (YY < 230); fr = tint(RAMP[MATS['white'], np.clip(np.floor((.30 + .55 * o) * (1.1 - np.abs(YY - 90) / 400 + .10 * blobs((H, W), 71, 24, 3)) * 8 + (BAYER - .5) * .5), 0, 7).astype(int)], (.62, .92, 1.12)); img = np.where((k_ & (o > .02))[..., None], fr, img)
            if inn > 0: F.m[(F.xx > 348)] = 0
            if inn >= .5 and .15 < u < .232: img = lay(img, F, .8)
            D_ = Layer(); whitedoor(D_, 236, 230, 112, 190, o); img = lay(img, D_, .60 + .22 * o, .5 * (o > .1))
            if inn < .5: img = lay(V.contact(img, x, 253, 24, 5), F, .72 + .24 * o)
            g = np.clip((u - .15) / .112, 0, 1); G = Layer()
            if u > .15:   # he is there the moment it shuts
                sl = go(u, .262, .31); Wh.crawl(G, -170 + 290 * g, 246, .74, 290 * g / (Wh.STRIDE * .74) + .3, still=go(u, .25, .29), look=-14, light=(.2, -.95), li=1.04, reach=(170, 150 - 6 * sl) if u > .235 else None); outline(G); img = lay(img, G, .80)
            img = dust(img, t, 290, 230, (u - .235) * T, 60, 18, 4, (150, 170, 186), .5); return V.grade(motes(img, t, .4))
    import cold as C
    if t < so:   # the lamp by itself: on, then the thud of the door, off
        on = .335 < u < .405; a = min(1., (u - .335) * T * 9) if on else 0.; return C.lampshot(t, a, max(0, u - .405) * T if u > .405 else 9.)
    return C.holding(t, go(t, so, so + .5), .0, 0., face_='scared')
