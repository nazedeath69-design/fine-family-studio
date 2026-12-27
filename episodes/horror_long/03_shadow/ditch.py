# Scene 7: under the little bridge he asks the only question that ever helped, and nobody is in there to answer.
from floor import *
from last import bench, nc, her
import street3 as ST
HITS = dict(c7_ditch=[('cloth', .10), ('cloth', .22), ('pull', .33)], c7_brim=[('fingers on wood', .03), ('fingers on wood', .10), ('creak', .34)], c7_sack=[('sack', .04), ('sack', .34), ('sack', .62)], c7_nobody=[('cloth', .05), ('sack', .20)], c7_drop=[('thud', .30), ('cloth', .50), ('fingers on wood', .62), ('fingers on wood', .74)])
@cached
def _bridge():   # 620 x 340: a stone arch over a dry ditch, seen from the bottom of it; the opening shows the sky
    L = Layer(620, 340); x, y = L.xx, L.yy; big, fine = blobs(L.m.shape, 5, 40, 3), blobs(L.m.shape, 6, 5, 2); L.put(L.m == 0, 'near', .10)
    arch = np.hypot((x - 330) / 200, (y - 262) / 178) < 1; wall = (y > 34 + 4 * np.sin(x * .02)) & (y < 262) & ~arch; row = np.floor(y / 17); u = (x + (row % 2) * 17 + 5 * np.sin(row * 7)) % 34; L.put(wall, 'white', np.clip(.40 + .10 * big + .06 * fine - .20 * ((u < 2) | (y % 17 < 2)), 0, 1))
    r = np.hypot((x - 330) / 200, (y - 262) / 178); ring = (r >= 1) & (r < 1.13) & (y < 262); a = np.arctan2(262 - y, (x - 330) * .89); L.put(ring, 'white', np.clip(.52 + .08 * fine - .28 * ((a * 9.2) % 1 < .07), 0, 1)); L.put((r >= .985) & (r < 1) & (y < 262), 'near', .1)
    top = (y > 22 + 4 * np.sin(x * .02)) & (y <= 36 + 4 * np.sin(x * .02)); L.put(top, 'white', .58 + .06 * fine); L.add(top & ~sh(top, 0, 2), .14); L.put(y <= 22 + 4 * np.sin(x * .02), 'void', .0); L.m[(y <= 22 + 4 * np.sin(x * .02))] = 0; L.m[arch] = 0
    g = y > 236 + 14 * ((x - 330) / 200) ** 2 * (x < 330) + 5 * np.sin(x * .05) + 3 * big; L.put(g, 'road', np.clip(.34 + .10 * big + .07 * fine, 0, 1)); L.add(g & ~sh(g, 0, 3), .12)
    return L
@lru_cache(1)
def br(): return _bridge()
def sky(t, hide=None, n=130, gone=0.):   # stars; hide = mask of what stands in front of them
    q = np.clip(YY / 230, 0, 1)[..., None]; img = (np.array((9, 16, 36)) * (1 - q) + np.array((40, 66, 96)) * q).astype(np.uint8); r = np.random.default_rng(12); sx, sy, b = r.integers(0, W, n), r.integers(0, 220, n), r.uniform(.35, 1, n); v = b * (.75 + .25 * np.sin(t * 2.2 + np.arange(n) * 1.7)); img[sy, sx] = np.maximum(img[sy, sx], (v[:, None] * np.array((214, 226, 255))).astype(np.uint8))
    for i in range(6): x, y = int(sx[i]), int(sy[i]); img[max(0, y - 1):y + 2, x] = (190, 208, 245); img[y, max(0, x - 1):x + 2] = (190, 208, 245)
    if hide is not None: img = np.where(hide[..., None], np.array((5, 7, 14), np.uint8), img)
    return img
def under(t, cx=0, cy=0, li=.72, hide=None):   # what you see from the ditch
    img = sky(t, hide); return lay(img, lift(br(), -cx, -cy) if (cx or cy) else br(), li)
def sitting(L, x, y, li=1., look='scared', nod=0): return lift(tall('wren').seated(look), x - 135, y - 363)
def me_low(t, look=0, f=.4, talk=None, x=0, li=.62, up_=0, shut=-9): return fear(t, look, f, talk, x=x, y=0, shut=shut), li
def c7_ditch(t, T, c):   # his back against the stone; he ties the dead arm to his chest with the end of his scarf
    a = min(.50 * T, c.on(27) + .2)
    if t < a:
        u = t / a; V.begin(); img = under(t, 70 + round(16 * u), 34); L = figures((250, 238, 1, B.mix(dead(B.COWER, 1, 2), dead(B.PANT, 1, 2, tied=True), go(t, .55 * a, .85 * a)), 'scared', 1.25)); return V.grade(lay(img, L, .74, .4))
    V.begin(); u = (t - a) / (T - a); img = np.asarray(Image.fromarray(under(t, 120, 30, .62)).filter(ImageFilter.GaussianBlur(2))).copy(); L = fear(t, 3 if u < .5 else -5, .45, None, x=-20, shut=a + .55 * (T - a)); return V.grade(lay(img, L, np.clip(.62 + (XX - 200) / 1500, .5, .78)))
def c7_elsie(t, T, c): return bench(t, T)
def rimmed(img, L, k=.5, dx=-1, dy=2, col=(120, 156, 210)):   # starlight on the upper edge of something black
    q = seen(L); e = q & ~sh(q, dx, dy); img = np.where(q[..., None], np.array((6, 8, 15), np.uint8), img); e = e & (blobs((H, W), 4, 5, 1) > -.35); return (img + (np.array(col) - img.astype(float)) * (k * e)[..., None]).clip(0, 255).astype(np.uint8)
def up_view(t, come, tilt=0., sack=0., eye=0.):   # from his place straight up: the edge of the bridge against the stars, and what rises behind it and leans over
    V.begin(); y = 318 - 212 * come; x = 214 + 5 * np.sin(t * .5); b = 1 + .04 * np.sin(t * 1.3); X, Y = XX - x, YY - y; a = .06 - .34 * tilt + .02 * np.sin(t * .8); k = ((X - 168) / (104 * b + 3 * np.sin(t * 7) * sack)) ** 2 + ((Y - 40) / (92 + 4 * np.sin(t * 9 + 1) * sack)) ** 2 < 1
    for i in range(6): q = t * 5 + i * 2.4; k |= ((X - 92 - 30 * i) / 22) ** 2 + ((Y + 34 - 7 * abs(i - 2.5) + 7 * sack * np.sin(q)) / (18 + 10 * sack * max(0, np.sin(q)))) ** 2 < 1   # what is in the sack is never quite still
    h = hatshade(x, y, 1.15, a, (70, 190)); h |= ((X - 40) / 62) ** 2 + ((Y - 84) / 44) ** 2 < 1; img = sky(t, None, 170); L = Layer(); c_ = np.s_[PAD:PAD + H, PAD:PAD + W]; L.m[c_][k] = 1; img = rimmed(img, L, .35); L = Layer(); L.m[c_][h] = 1; img = rimmed(img, L, .85)
    if eye:
        for o in (-8, 9): ex, ey = x + o * np.cos(a) - 17 * np.sin(a), y + 17 * np.cos(a) + o * np.sin(a); img = np.where((np.hypot(XX - ex, YY - ey) < 1.9)[..., None], (np.array((222, 232, 244)) * eye), img).astype(np.uint8)
    e = Layer(); k = e.yy > 196 + 7 * np.sin(e.xx * .014 + 1) + 2 * np.sin(e.xx * .13); row = np.floor((e.yy - 196) / 26); u = (e.xx + row % 2 * 31) % 62; e.put(k, 'white', np.clip(.40 + .08 * blobs(e.m.shape, 7, 20, 2) - .18 * ((u < 3) | ((e.yy - 196) % 26 < 3)), 0, 1)); e.add(k & ~sh(k, 0, 3), .24); return lay(darken(img, sh(seen(e), 0, -6), .4, 4.), e, .55)
def c7_brim(t, T, c):   # first only fingers, one after another over the edge; then what they belong to
    img = up_view(t, ease(np.clip((t / T - .22) / .58, 0, 1))); L = Layer(); p = Wh.Pen(L, 0, 0, 1., 1, (-.2, -.9), 1.1)
    for i, (x, n) in enumerate(((322, 27), (339, 35), (357, 37), (375, 33))):
        g = go(t, .10 + .17 * i, .30 + .17 * i) * (1 - .12 * max(0., np.sin(t * 3.1 - i * .8)) * (t > 1.)); y = 199 + 7 * np.sin(x * .014 + 1); g > .02 and p.paint(p.limb([(x, -y + 5 * g), (x - 1, -y + 9 * g - 3), (x + 1, -y - n * .55 * g), (x + 3, -y - n * g)], (4.2, 4.6, 3.6, 1.2)), 'pale', .56, 3)
    return V.grade(lay(darken(img, sh(seen(L), 3, 4) & ~seen(L), .5, 2.), outline(L), .8))
def c7_ask(t, T, c):   # he asks him, too. Only a whisper
    V.begin(); talk = c.mouth(30, t) if c.on(30) <= t <= c.off(30) else None; img = np.asarray(Image.fromarray(under(t, 120, 30, .60)).filter(ImageFilter.GaussianBlur(2))).copy(); k = V.soft(hatshade(330, -10 + 3 * np.sin(t), 1.4, .1, (150, -60)), 5.); img = (img * (1 - .6 * k[..., None])).astype(np.uint8)
    L = face('wide', 5, -2, .72, 'uneasy' if t < c.on(30) - .4 else 'terrified', ('press', 'half', 'open')[talk] if talk is not None else 'uneasy', 2, -20, round(.8 * np.sin(t * 1.8))); return V.grade(lay(img, L, np.clip(.68 + (XX - 200) / 1500, .5, .8)))
def c7_sack(t, T, c):   # the sack answers, with one mouth after another pushed out against the cloth
    V.begin(); L = Layer(); x, y = L.xx, L.yy; big = blobs(L.m.shape, 31, 60, 3); fine = blobs(L.m.shape, 32, 4, 2); who = [(31, 170, 112), (32, 318, 168), (33, 232, 66)]; h_ = 60 * np.sqrt(np.clip(1.25 - ((x - 240) / 290) ** 2 - ((y - 150) / 190) ** 2, 0, 1)) + 10 * big + 3 * np.sin(x * .05 + y * .03 + t * 1.2)
    for i, X, Y in who:   # a face under the cloth: brow, nose, mouth that opens with the words
        on = float(np.clip((t - c.on(i) + .5) / .45, 0, 1) * np.clip((c.off(i) + .9 - t) / .6, 0, 1)); m = c.mouth(i, t) / 2 if c.on(i) <= t <= c.off(i) else 0.; k = .8 if i == 32 else 1.
        if on <= 0: continue
        X = X + 2 * np.sin(t * 3); u, v = (x - X) / k, (y - Y) / k; f = 26 * np.exp(-((u / 40) ** 4 + (v / 54) ** 4)) + 10 * np.exp(-((u / 6) ** 2 + ((v - 2) / 15) ** 2)) + 7 * np.exp(-((u / 30) ** 2 + ((v + 17) / 5) ** 2)); f -= 15 * (np.exp(-(((u - 14) / 9) ** 2 + ((v + 7) / 6) ** 2)) + np.exp(-(((u + 14) / 9) ** 2 + ((v + 7) / 6) ** 2))); f -= (9 + 16 * m) * np.exp(-((u / 14) ** 2 + ((v - 26) / (3.5 + 7 * m)) ** 2)); h_ = h_ + on * f
    gy, gx = np.gradient(h_); s_ = .50 - gx * .20 - gy * .26 + .05 * fine + .05 * ((x.astype(int) + y.astype(int)) % 4 < 2) - .04 * ((x.astype(int) - y.astype(int)) % 5 == 0); L.put(x > -999, 'wood2', np.clip(s_, .04, .92)); seam = np.abs(y - 214 - 6 * np.sin(x * .03)) < 1.4; L.put(seam, 'near', .2); L.put((np.abs(y - 214 - 6 * np.sin(x * .03)) < 6) & (x.astype(int) % 17 < 2), 'paper', .4)
    img = compose([(L, 0, 0, np.clip(1.15 - np.hypot((XX - 200) / 330, (YY - 90) / 210), .3, 1.15))]); return V.grade((img * np.array((1.25, 1.45, 1.75))).clip(0, 255).astype(np.uint8))
def c7_nobody(t, T, c):   # his good hand over his mouth; then the brim, tilting, and all of them at once
    a = c.on(34) - .55
    if t < a:
        V.begin(); img = np.asarray(Image.fromarray(under(t, 120, 30, .55)).filter(ImageFilter.GaussianBlur(2))).copy(); img = lay(img, face('wide', 5, -2, .62, 'terrified', 'press', 2, -20, 0), .66); g = go(t, .1, .5); hd = ST.hand(158, .74, ('flat', 'pinch', .5), ((-30, 10), (-70, 60), (-90, 190)), 1); return V.grade(lay(darken(img, sh(seen(ST.mv(hd, 30, 72 + 110 * (1 - g))), 0, 5), .4, 3.), ST.mv(hd, 30, 72 + 110 * (1 - g)), .70))
    return V.grade(up_view(t, 1., go(t, a, a + .9), 1.6 if c.on(34) <= t <= c.off(34) else .2, eye=float(np.clip((t - a - .9) / .5, 0, 1))))
def c7_outline(t, T, c):   # a star goes out behind the hat. On the bank opposite, for one moment, somebody sits: round glasses
    u = t / T; V.begin(); img = under(t, 40 + round(14 * u), 20, .60, hide=None); k = float(np.exp(-((u - .30) / .11) ** 2)); G = lift(N_seated(), 318 - 178, 214 - 345); q = seen(G); e = q & ~(sh(q, 1, 0) & sh(q, -1, 0) & sh(q, 0, 1) & sh(q, 0, -1)); gl = seen_glasses(G)
    img = (img + (np.array((176, 214, 246)) - img.astype(float)) * (k * (.75 * V.soft(e, .5) * 1.5 + .95 * gl).clip(0, 1))[..., None]).clip(0, 255).astype(np.uint8); L = figures((132, 246, 1, dead(B.PANT, 1, 2, tied=True), 'scared', 1.25)); L2 = Layer(); return V.grade(lay(img, L, .66, .4))
@lru_cache(1)
def N_seated(): return tall('newcomer').seated('look')
def seen_glasses(G): m = G.m[PAD:PAD + H, PAD:PAD + W]; s_ = G.s[PAD:PAD + H, PAD:PAD + W]; return (m == MATS['white']) & (s_ > .6)
def c7_drop(t, T, c):   # something heavy and soft is put down over his head: dust falls between the stones
    u = t / T; V.begin(); q = t - .30 * T; j = round(5 * np.exp(-q * 7) * np.sin(q * 50)) if q > 0 else 0; img = np.asarray(Image.fromarray(under(t, 120, 30 + j, .60)).filter(ImageFilter.GaussianBlur(1.6))).copy(); L = face('shut' if 0 < q < .15 else 'wide', round(1 + 7 * go(t, 3.0, 3.25)) if q > 0 else round(4 * np.sin(t * 2.6)), -4 if q > 0 else -2, .6, 'terrified', 'press' if q < 0 else 'wide', 0, -20, j + (5 if 0 < q < .3 else 0)); img = lay(img, L, .70); r = np.random.default_rng(5)
    if q > 0:
        for i in range(70):
            d = r.uniform(0, .8); x = 60 + r.uniform(0, 360); v = q - d
            if v > 0: y = 20 * v + 150 * v * v; X = x + 6 * np.sin(v * 5 + i); img = darken(img, (np.abs(XX - X) < 1) & (np.abs(YY - y) < 2.2), 0, 0) if y > H else np.where(((np.abs(XX - X) < 1.1) & (np.abs(YY - y) < 1.6 + v * 2))[..., None], (150, 156, 164), img).astype(np.uint8)
    g = go(t, 2.55, 3.5) - go(t, T - .55, T - .1)   # and then his empty hand comes down out of the dark, and feels for a face
    if g > 0: f = np.sin(t * 4.2); img = lay(darken(img, sh(seen(claw(372 + 3 * f, -40 + 112 * g, 1.25, -98 + 5 * f, .22 + .16 * np.sin(t * 5), 1., (396, -190 + 112 * g), li=1., light=(-.5, .6))), 7, 9), .4, 5.), claw(372 + 3 * f, -40 + 112 * g, 1.25, -98 + 5 * f, .22 + .16 * np.sin(t * 5), 1., (396, -190 + 112 * g), li=1., light=(-.5, .6)), .86)
    return V.grade(img)
