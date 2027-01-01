# The last blow. The sword's light lasts for one cut, so he ends it with his hand: plant the foot, load the hips, close the fist, one look, up, and through.
#   Body: the force starts in the back foot; hips, chest, shoulder and fist follow one after the other, and the other hand is pulled back against it.   python3 opening.py still T out.png (shots stance, clench, gaze, drive, lens, core, burst)
from reveal import *
from circles import flash
HIT_ = 1.94; C0 = (149., 146.)   # when and where the fist arrives (world units)
#         t    x  hip lean  back foot  front foot  near hand  far hand
FIN = [Q(0, 8, 45, 2, -10, 20, (17, 50), (6, 46)), Q(.20, 3, 43, -7, -13, (24, 24), (2, 54), (22, 68)), Q(.34, 3, 34, 5, -24, 34, (-6, 47), (29, 66), snap=1), Q(.74, -4, 31, -8, -24, 34, (-18, 42), (30, 73)), Q(1.18, -6, 29, -12, -24, 34, (-20, 41), (31, 75)),
       Q(1.38, 0, 26, 10, -24, 34, (-21, 40), (30, 62)), Q(1.52, 24, 52, 20, (-2, 10), (38, 20), (-20, 66), (30, 84)), Q(1.64, 57, 86, 8, (30, 54), (62, 60), (-22, 104), (32, 118)), Q(1.82, 84, 113, -4, (54, 92), (97, 95), (-22, 128), (32, 140)), Q(HIT_, 103, 121, 22, (58, 107), (113, 93), (43, 147), (-13, 124), snap=1), Q(2.40, 105, 121, 23, (60, 106), (115, 93), (43, 147), (-13, 123)),
       Q(2.78, 92, 70, 10, (74, 42), (106, 36), (20, 86), (-10, 84)), Q(3.0, 86, 24, 24, 66, 110, (20, 26), (-20, 40), snap=1), Q(3.45, 86, 26, 22, 66, 110, (20, 28), (-18, 40)), Q(4.3, 86, 45, 2, 76, 98, (14, 46), (-4, 44)), Q(9, 86, 45, 2, 76, 98, (14, 46), (-4, 44))]
def foe(t):   # one arm gone, his chest open; he lifts the other fist and never gets to use it
    k = ease((t - .3) / 1.3); d = ease((t - HIT_) / .16) * (t > HIT_); return dict(near=(-50 - 8 * k, 74 + 50 * k + 2 * np.sin(t * 17) * k), far=(66 - 46 * k, 70 + 156 * k), lean=-10 + 16 * k - 20 * d, broken=1, heart=1, eye=1. + .5 * k)
def planted(img, X, Y, s, li):   # the sword waits, point down in the snow
    L = Layer(); n = Pen(L, X, Y, s, 1, (-.5, -.8)); at = n.at; n.at = lambda q: at((-q[0] + .10 * q[1] - 10, 104 - q[1])); Wp.legend(n, 1); outline(L); L.m[L.yy > Y + 1] = 0; return put(img, L, li)
def gather(img, x, y, T, a, r0=130, col=((255, 240, 190), (150, 200, 255), (255, 206, 110)), seed=3, k=1.):   # light runs in from everywhere, faster the closer it gets
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for i, (p, w, z) in enumerate(np.random.default_rng(seed).uniform(0, 1, (int(46 * a), 3))):
        u = (T * (1.1 + .8 * z) + p) % 1; r = r0 * (1 - u) ** .8 * (.5 + z); r2 = r + 5 + 20 * u; an = w * 6.283 + 1.1 * (1 - u); c = np.array((np.cos(an), np.sin(an))); d.line([(x + c[0] * r * 1.3, y + c[1] * r), (x + c[0] * r2 * 1.3, y + c[1] * r2)], fill=col[i % 3], width=1 + (u > .7))
    return bloom(np.array(im), x, y, 20 + 46 * a * k, col[0], .75 * a)
fist_at = lambda t: (lambda x, d, p: (x + F2.grip(p)[0], F2.grip(p)[1]))(*pose(FIN, t))
def yard(t, cx, s, T, li=1.):
    img, lf = night(cx, s, T); G = Layer(); golem(G, cx, s, .95, **foe(t)); return put(img, G, .78, [(240 + (GX - cx) * s, GY + 2, 58 * s)]), lf
def me(img, t, cx, s, lf, li=0.):
    x, d, p = pose(FIN, t); L = Layer(); p.update(mood='cold' if t < 1.2 else 'angry' if t < 2.7 else 'calm', wind=F2.wind(FIN, t) + .3 * (t < 1.4), look=(.5, .7 if t < 2.7 else 0), blink=3.7 < t < 3.85); dain(L, cx, s, x, p, 1); img = put(img, L, lf, [(240 + (x - cx) * s, GY + 1, 26 * s * np.clip(1.3 - p['hip'][1] / 100, .2, 1))]); return rim(img, seen(L), .25 + li)
def stance(u, q, T):   # the foot comes down, the hips turn away from him, everything goes back into the hand
    t = q; st_ = pulse(q, .34, 6., 6.); k = ease((q - .45) / .6); shake(st_ + 1.8 * k); cx, _, s = hold(34 - 8 * u, 0, 1.30 + .22 * ease(u), 1.30); img, lf = yard(t, cx, s, T); X, Y = 240 + (6 - cx) * s, GY + 4
    img = circle(img, 'stars', X, Y, 74 * s, T, ease((q - .34) / .7), .22, power=.9 + .4 * k, lit=1, mask=YY > HZ); img = planted(img, 240 + (-46 - cx) * s, GY + 3, s, lf)
    img = me(img, t, cx, s, lf, .3 * k); fx, fy = fist_at(t); img = gather(img, 240 + (fx - cx) * s, GY - fy * s, T, k) if k > .02 else img
    if .34 < q < 1.0: V_ = View(cx, 0, s); img = cold_dust(img, V_, T, 34, (q - .34) / .6, 9, 12, 60, 14)
    return F2.snow(img, T + 40, cx * s, lift_=1.6 * k)
def grasp(L, x, y, k, c, spread=0.):   # his open hand, palm to us; c = how far each finger is closed, the thumb last
    n = Pen(L, x, y, float(k), 1, (-.4, -.9)); p = lambda *q: np.array(q, float); up_ = p(0, 1.)
    n.paint(n.limb([p(10, -120), p(5, -62), p(1, -20)], (33, 25, 18)), 'jean', .50, 12, .3); [n.paint(n.limb([p(-17, -30 + 9 * i), p(18, -26 + 9 * i)], (4.4, 4.4)), 'wood2', .60 - .05 * (i % 2), 3) for i in range(3)]
    n.paint(n.limb([p(0, -6), p(0, 14)], (19, 21)), 'skin', .60, 12, .26); n.paint(n.limb([p(14, -4), p(17, 10)], (8.5, 7.5)), 'skin', .66, 6, .3)
    for i in (0, 3, 1, 2):
        z = float(np.clip(c[i], 0, 1)); l = (43, 51, 50, 40)[i]; b = p(-17 + 11.4 * i, 28 - (i in (0, 3)) * 3); v = A(90 + (6 - 4 * i) * (1 - z)); K_ = b + v * l * (.50 - .20 * z); tip = K_ + v * l * (.52 - 1.02 * z); r = 5.7 + .7 * z
        n.paint(n.limb([b, K_], (r, r)), 'skin', .60 - .10 * z, 5, .28); n.paint(n.limb([K_, tip], (r, r - .9)), 'skin', .68, 5, .30); L.put(n.limb([tip - v * 1.5 * (1 - 2 * z), tip], (1.9, 1.7)), 'skin', .86 - .3 * z)
    z = float(np.clip(c[4], 0, 1)); m = lambda a, b: p(*a) * (1 - z) + p(*b) * z; n.paint(n.limb([p(17, 4), m((31, 18), (21, 17)), m((38, 34), (4, 21)), m((41, 45), (-6, 20))], (8.5, 7.4, 6.4, 5.2)), 'skin', .72, 6, .30); outline(L)
def clench(u, q, T):   # finger by finger
    c = [ease((q - .12 - .13 * i) / .16) for i in range(4)] + [ease((q - .66) / .16)]; g = sum(c) / 5; sq = pulse(q, .82, 4.5, 5.); shake(1. * g + sq); _, _, s = hold(0, 0, 1. + .10 * u, 1.); d = np.hypot((XX - 240) / 1.3, YY - 124); an = np.arctan2(YY - 124, XX - 240)
    img = dith(np.clip(.08 + .30 * np.exp(-d / 90) * (.3 + g) + .12 * g * (np.sin(an * 11 - T * 1.2) > .5) * np.clip(d / 160, 0, 1), 0, 1), NAVY); img = circle(img, 'stars', 240, 122, 112, T, .35 + .65 * g, power=.6 + .5 * g, lit=1, spin=1 + 5 * g); img = gather(img, 240, 128, T, g, 190)
    L = Layer(); grasp(L, 240 + (q > .82) * .8 * np.sin(T * 90), 176, 1.62 - .10 * pulse(q, .82, 1., 8.), c); img = rim(put(img, L, .74 + .34 * g), seen(L), .35 + .4 * g)
    if q > .80: img = bloom(img, 240, 128, 110, NIGHT, .5 * np.exp(-(q - .82) * 3))
    return img
NAVY = hexr('05060c 0c1226 18244a 2a3f78 4a69a8 86a6cf d8dcc0 fff4d0')
def rays_(T, x, y, a, k=1.):   # a dark room full of speed
    d = np.hypot((XX - x) / 1.4, YY - y); an = np.arctan2(YY - y, XX - x); v = .10 + .12 * a + .22 * a * (np.sin(an * 23 + np.floor(T * 24) * 2.1) > .72) * np.clip(d / 120, 0, 1.2) + .16 * a * (np.sin(an * 41 + np.floor(T * 24) * 1.3) > .8) * np.clip(d / 90, 0, 1); return dith(np.clip(v * k, 0, 1), NAVY)
LOOKS = [0]
def gaze(u, q, T):   # one look. He says it quietly
    _, _, s = hold(0, 0, 1. + .16 * ease(u) + .05 * u, 1.); shake(.7 + .8 * u); img = rays_(T, 240, 130, .5 + .5 * u); o = sys.modules.get('opening') or sys.modules['__main__']; return F2.snow(put(img, dain_face(lid=.36, look=0, mouth=o.mouth(14, T), brow=-.45, power=.45 + .55 * u, x=0, y=6), np.clip(.62 + .3 * (YY / H) + .2 * u, 0, 1.05)), T, wind=30, lift_=1.4)
def arc_(img, t, cx, s):   # the way the fist came
    if not HIT_ - .12 < t < HIT_ + .05: return img
    P_ = [fist_at(max(HIT_ - .14, t - .012 * i)) for i in range(9)]; im = Image.fromarray(img); d = ImageDraw.Draw(im); [d.line([(240 + (a[0] - cx) * s, GY - a[1] * s), (240 + (b[0] - cx) * s, GY - b[1] * s)], fill=(255, 250, 226) if i < 4 else (150, 200, 255), width=max(1, round((9 - i) * 1.3 * s))) for i, (a, b) in enumerate(zip(P_, P_[1:]))]; return np.array(im)
def drive(u, q, T):   # down, and up: the ground breaks under the back foot, and the fist stays behind until the last moment
    t = 1.18 + q; up_ = ease((t - 1.42) / .45); shake(1.6 + pulse(t, 1.48, 8., 7.)); cx, _, s = hold(28 + 66 * up_, 0, 1.36 - .20 * up_, 1.16); img, lf = yard(t, cx, s, T)
    if t > 1.46: img = bloom(img, 240 + (0 - cx) * s, GY, 80, NIGHT, .8 * np.exp(-(t - 1.46) * 6)); img = circle(img, 'stars', 240 + (6 - cx) * s, GY + 4, 74 * s * (1 + 1.6 * (t - 1.46)), T, 1, .22, power=max(0, 1.3 - 2.4 * (t - 1.46)), lit=1, mask=YY > HZ); img = cold_dust(img, View(cx, 0, s), T, 0, (t - 1.46) / .8, 9, 24, 130, 26)
    fx, fy = fist_at(t); X, Y = 240 + (fx - cx) * s, GY - fy * s
    if t > 1.5:   # the trail of the star
        im = Image.fromarray(img); d = ImageDraw.Draw(im); P_ = [fist_at(max(1.46, t - .02 * i)) for i in range(16)]; [d.line([(240 + (a[0] - cx) * s, GY - a[1] * s), (240 + (b[0] - cx) * s, GY - b[1] * s)], fill=((255, 252, 230), (190, 220, 255), (110, 150, 226), (60, 84, 160))[i // 4], width=max(1, 9 - i // 2)) for i, (a, b) in enumerate(zip(P_, P_[1:]))]; img = np.array(im)
    img = me(img, t, cx, s, lf, .4); img = gather(img, X, Y, T, .4, 46); return F2.snow(img, T + 40, cx * s, wind=8 + 60 * up_, lift_=1.6)
def knuckles(L, x, y, k):   # a fist, from the front: this is what the Gatekeeper sees
    n = Pen(L, x, y, float(k), 1, (-.5, -.8)); p = lambda *q: np.array(q, float); n.paint(n.limb([p(0, 0), p(0, -6)], (30, 26)), 'skin', .40, 10)
    for i in range(4):
        a = -22.5 + 15 * i; r = 7.9 - .5 * abs(i - 1.3); h = 17 - 1.6 * abs(i - 1.2); n.paint(n.limb([p(a, h), p(a, 1)], (r, r)), 'skin', .70 - .03 * i, 6, .32); n.paint(n.limb([p(a, -3), p(a, -13)], (r - .4, r - 1.4)), 'skin', .54 - .03 * i, 5, .28); L.add(n.limb([p(a - 4, 13), p(a + 4, 13)], (.8, .8)), .05)
    n.paint(n.limb([p(-30, -4), p(-18, -19), p(4, -20), p(12, -15)], (7.5, 8, 7.4, 6)), 'skin', .64, 6, .32); outline(L)
def lens_(u, q, T):   # straight at us
    z = np.clip(q / .30, 0, 1) ** 2.4; shake(1.5 + 5 * z); img = rays_(T, 250, 118, 1., 1.15); L = dain_face(lid=.55, look=-4, mouth=2, brow=-.8, power=1., x=round(34 + 26 * z), y=round(2 + 6 * z)); img = put(img, L, .60); c = np.array((250., 300.)) * (1 - z) + np.array((226., 138.)) * z; k = 1.15 + 4.4 * z
    A_ = Layer(); n = Pen(A_, 0, 0, 1., 1, (-.5, -.8)); a, b = (330 + 26 * z, -300.), (c[0] + 8, -c[1] - 8 * k); n.paint(n.limb([a, b], (34, 20 * k)), 'jean', .46, 14, .3); n.paint(n.limb([(b[0] + 2, b[1] - 4), b], (20.5 * k, 21.5 * k)), 'wood2', .56, 8); outline(A_); img = put(img, A_, .9); L = Layer(); img = bloom(img, *c, 70 + 120 * z, (190, 220, 255), .7); knuckles(L, *c, k); img = rim(put(img, L, 1.02), seen(L), .6); return lines(img, *c, T, .8 + 1.2 * z, 60 + 120 * z, (214, 232, 255))
def core(u, q, T):   # contact, as near as we can get
    t = HIT_ - .05 + min(q, .05) + max(0, q - .22) * .35; h = q - .05; s = 2.9; k = max(0, h); shake(9 * np.exp(-k * 4) * (h > 0) + 2); cx, cy = C0[0] - 6, C0[1]; Yg = 132 + cy * s; img = rays_(T, 252, 130, 1. if h < 0 else 1.4, 1.2); G = Layer(); giant(G, 240 + (GX - cx) * s, Yg, s, li=.95, **foe(t)); img = put(img, G, .86)
    x, d, p = pose(FIN, t); L = Layer(); p.update(mood='angry', wind=1.1, look=(.6, .3)); fig(L, 240 + (x - cx) * s, Yg, s, 'kaen', dict(P(), over=scarf, dress=DRESS['kaen'], cuff=1, seals=6, **p), 1, 1.); img = rim(put(img, L, 1.02), seen(L), .7); fx, fy = fist_at(t); X, Y = 240 + (fx + 3 - cx) * s, Yg - fy * s
    if h >= 0:
        if h < .05: return strike(flash(img, X, Y, 170, 1.))
        if h < .10: return 255 - strike(flash(img, X, Y, 210, 1.))
        g = ease((h - .08) / .34); im = Image.fromarray(bloom(img, X, Y, 60 + 150 * g, (220, 236, 255), .5 + .4 * g)); d_ = ImageDraw.Draw(im); r = np.random.default_rng(12)
        for a in np.arange(0, 360, 24): p_ = [np.array((X, Y))]; [p_.append(p_[-1] + A(a + r.uniform(-38, 38)) * (1, -1) * (12 + 26 * g) * r.uniform(.6, 1.2)) for _ in range(5)]; m = max(2, int(1 + 5 * g)); d_.line([tuple(v) for v in p_[:m]], fill=(255, 255, 240), width=4); d_.line([tuple(v) for v in p_[:m]], fill=(170, 210, 255), width=1)   # light finds every crack
        img = flash(np.array(im), X, Y, 60 + 120 * g, .5 + .5 * g); w = np.clip((h - .42) / .13, 0, 1); img = np.clip(img + (255 - img) * w, 0, 255).astype(np.uint8)
    return img
def burst(u, q, T):   # it leaves through his back, and he is a thousand years older at once
    t = HIT_ + .12 + max(0, q - .10); b = q; shake(pulse(q, .0, 12., 2.6, .01) + pulse(q, FALL_, 5., 6.)); e = ease(q / 2.2); cx, _, s = hold(78 - 16 * e, 0, .84 + .16 * e, .84); img, lf = night(cx, s, T); w = np.exp(-q * 2.4); lf = lf * .92 + .35 * w; X, Y = 240 + (C0[0] - cx) * s, GY - C0[1] * s
    G = Layer(); golem(G, cx, s, .95, **dict(foe(HIT_ + .3), eye=0 if q > .3 else 1.4, heart=1 if q < .3 else 2)); gone = np.clip((q - .10) / 1.1, 0, 1); n = blobs(G.m.shape, 12, 10, 3); D = np.hypot(G.xx - X, G.yy - Y) / (230 * s); G.m[(n * .34 + D) < gone * 1.7 - .18] = 0; dx = int(16 * ease(q / .5) * s); m = seen(G); g = put(np.zeros_like(img), G, .78); g, m = np.roll(g, dx, 1), np.roll(m, dx, 1); m[:, :max(0, dx)] = False; img = np.where(m[..., None], g, img)
    ed = m & ~(sh(m, 2, 0) & sh(m, -2, 0) & sh(m, 0, 2) & sh(m, 0, -2)); img[ed & (BAYER < 1.2 * w)] = (200, 226, 255)
    for i, v in enumerate((330, 230)):   # two rings of air
        R = v * (1 - np.exp(-q * 3.2)) + 4; d = np.hypot((XX - X) / .55, YY - Y); z = (np.abs(d - R) < 3.4 - i) & (BAYER < 1.2 - q * 1.5); img[z] = (226, 240, 255) if i == 0 else (255, 214, 130)
    im = Image.fromarray(img); d_ = ImageDraw.Draw(im)
    for a, v, c, f in np.random.default_rng(17).uniform(0, 1, (70, 4)):   # stone, out through his back
        an = np.radians(-38 + 76 * a + 14); l = (120 + 420 * v) * (1 - np.exp(-q * 2.2)) * s; x, y = X + 20 * s + np.cos(an) * l, Y - np.sin(an) * l + 150 * q * q * s; r_ = (2 + 7 * c) * s * (1 - .3 * q); q < 1.9 and y < GY + 16 and d_.polygon([(x + r_ * np.cos(z + 8 * q * f), y + r_ * np.sin(z + 8 * q * f)) for z in np.arange(0, 6.2, 1.25)], fill=((96, 92, 80), (132, 126, 104), (66, 66, 66))[int(c * 2.99)], outline=(10, 12, 20))
    img = np.array(im); V_ = View(cx, 0, s); img = cold_dust(img, V_, T, 200, q / 1.7, 7, 40, 330, 90); img = cold_dust(img, V_, T, 150, (q - .35) / 1.6, 8, 24, 340, 40)
    img = bloom(img, X, Y, 170, (210, 230, 255), .9 * w) if w > .05 else img; img = flash(img, X, Y, 260, .9 * np.exp(-q * 7)) if q < .4 else img
    img = planted(img, 240 + (-46 - cx) * s, GY + 3, s, lf); img = me(img, t, cx, s, lf, .5 * w)
    if q > FALL_: img = cold_dust(img, V_, T, 86, (q - FALL_) / .7, 9, 14, 80, 16)
    r = np.random.default_rng(8); img = ember(img, [(240 + (40 + 270 * a - cx) * s + 26 * np.sin(T * 2 + 9 * b_), GY - (30 + 200 * b_) * s - 30 * q * (1 + e_), 1.2 - q * .45) for a, b_, e_ in r.uniform(0, 1, (80, 3)) if q > .3 * e_], T); return F2.snow(img, T + 40, cx * s, wind=8 + 110 * w)
FALL_ = 3.0 - HIT_ - .12 + .10
FINALE = [('stance', 1.18, stance), ('clench', 1.08, clench), ('gaze', 1.25, gaze), ('drive', HIT_ - 1.18 - .03, drive), ('lens', .32, lens_), ('core', .60, core), ('burst', 2.5, burst)]
