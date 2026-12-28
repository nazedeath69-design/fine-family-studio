# A thousand years later: the same giant, and all he has is a broom. A seal burns, and the broom is a sword.  python3 opening.py still T out.png (shots sweep, seal, turn, slash, knock)
from staging import *
import fight2 as F2
from fight import spark
from circles import circle
from lens import TOP, hold, shake, pulse
Q, pose = F2.Q, F2.pose
SEVEN = held(Wp.legend, 12, .68); GX = 170.; CUT = .50; HOLD = .13; NIGHT = np.array((255, 214, 130), float)
def night(cx, s, T, blur=0): return F2.court(cx, s, T + 40, (), None, blur=blur)
def dain(L, cx, s, x, p, d=1, seals=7, li=1.):
    p = dict(P(), over=scarf, dress=DRESS['kaen'], cuff=1, seals=seals, **p); return fig(L, 240 + (x - cx) * s, GY, s, 'kaen', p, d, li)
def golem(L, cx, s, li, **k): s = float(s); return giant(L, 240 + (GX - cx) * s, GY + 2, s, li=li, **k)
def ember(img, pts, T, r=1.): 
    for x, y, a in pts: 0 < x < W - 2 and 0 < y < H - 2 and img.__setitem__((slice(int(y), int(y) + 2), slice(int(x), int(x) + 2)), (255, 236, 170) if a > .6 else (240, 150, 60) if a > .25 else (150, 60, 40))
    return img
def cold_dust(img, *a): o = dust(img, *a, left=True); m = (o != img).any(2); g = o[m].mean(1, keepdims=True); o[m] = np.clip(g * np.array((.60, .78, .88)), 0, 255).astype(np.uint8); return o   # the same dust, by moonlight
def text(img, lines_, mid=240):
    TOP.append(lambda k: letters(k, lines_, mid)); return img   # letters stand still, the camera does not
def letters(img, lines_, mid):
    im = Image.fromarray(img); g = ImageDraw.Draw(im); g.fontmode = '1'
    for t, f, y, c in lines_: g.text((mid - round(g.textlength(t, f, features=['-liga']) / 2), y), t, fill=c, font=f, features=['-liga'], stroke_width=2, stroke_fill=(5, 6, 12))
    return np.array(im)
dith = lambda v, pal: pal[np.clip(np.floor(v * (len(pal) - 1) + BAYER * .999), 0, len(pal) - 1).astype(int)].astype(np.uint8); hexr = lambda t: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in t.split()])
F8, F16, FS = fnt(16, font='PressStart2P-Regular.ttf'), fnt(24, font='PressStart2P-Regular.ttf'), fnt(16, font='PixelifySans.ttf')
def sweeping(q, T, stop=9.):   # the broom end stays on the ground; the hips do the work
    k = 1 - ease((q - stop) / .25); w = np.sin(min(q, stop + .2) * 5.6) * k; a = -58 + 13 * w; nh = (15 + 5 * w, 55 * np.sin(np.radians(-a)) + 1.5); return dict(hip=(2 * w, 44.5 - abs(w)), lean=9 + 4 * w - 6 * (1 - k), nh=nh, fh=tuple(np.array(nh) - A(a) * 15), ang=a, prop='broom', nf=(-13, 0), ff=(13, 0), wind=.25 + .3 * w)
def sweep(u, q, T):
    shake(2.4 * np.sin(np.pi * np.clip((q - .5) / 1.2, 0, 1)) + pulse(q, 1.45, 3.)); cx, _, s = hold(66 - 4 * u, 0, .93 + .05 * u, .93); img, lf = night(cx, s, T); a = ease((q - .55) / .9); up_ = ease((q - 1.5) / .7); G = Layer()
    golem(G, cx, s, .30 + .60 * a, near=(-86 + 20 * up_, 80 + 146 * up_), far=(66, 66), lean=2 - 9 * up_, eye=1. * (q > 1.0)); m = seen(G) & ((BAYER < a * 1.1) | (q > 1.4)); g = put(img, G, .75); img = np.where(m[..., None], g, img)
    if q > 1.: X, Y = 240 + (GX - 22 - cx) * s, GY - 208 * s; img = bloom(img, X, Y, 40, (255, 80, 44), .5)
    L = Layer(); back_ = q > 1.75; p = sweeping(q, T, 1.45); p.update(mood='calm' if q < 1.5 else 'cold', look=(.4, -.6) if q < 1.45 else (-1, .3), blink=blink(T, 1) or 1.9 < q < 2.05); dain(L, cx, s, 14, p, -1); img = put(img, L, lf, [(240 + (14 - cx) * s, GY + 1, 22 * s)])
    img = F2.snow(img, T + 40, cx * s)
    return text(img, [('1,000 YEARS LATER', F8, 26, (246, 240, 222))], 172) if .15 < q < 1.5 else img
def seal(u, q, T):   # close: one paper seal burns
    img, lf = night(20, 2.2, T, 3.); img = (img * .62).astype(np.uint8); b = np.clip((q - .25) / .55, 0, 1); L = Layer(); sk = 0; shake(1.6 * (q > .8)); n = Pen(L, 232 + sk, 290, 2.9, 1, (-.5, -.8)); n_at = n.at; r_ = np.radians(-7); n.at = lambda v: n_at((np.cos(r_) * v[0] - np.sin(r_) * v[1], np.sin(r_) * v[0] + np.cos(r_) * v[1]))
    Wp.broom(n, 7 if b < .8 else 6)
    n.paint(n.limb([(34, 2), (17, 21), (3, 29)], (10, 7.6, 5.6)), 'jean', .50, 5, .3); n.paint(n.limb([(8, 25.6), (4.4, 28)], (5.8, 5.6)), 'wood', .5, 2); [n.paint(n.limb([(3.4, 26 + 3.3 * i), (-2.6, 26.6 + 3.3 * i)], (1.9, 1.7)), 'skin', .70 - .05 * i, 2) for i in range(4)]; n.paint(n.limb([(4.4, 36.6), (0, 38)], (1.9, 1.6)), 'skin', .74, 2)
    outline(L); img = rim(put(img, L, 1.02), seen(L), .5); y = 40 + 6 * 6.2 + 3; c = n.at((-4.6, y - 5)); X, Y = c[0], c[1]
    if .02 < b < 1: fl = 9 + 26 * np.sin(np.pi * b); d = np.hypot((XX - X) / .62, YY - Y + fl * .35 + 5 * np.sin(XX * .5 + T * 22)); img = bloom(img, X, Y, 90, (255, 170, 70), .9); img[d < fl] = (232, 110, 44); img[d < fl * .68] = (255, 196, 84); img[d < fl * .36] = (255, 250, 214)
    r = np.random.default_rng(5); img = ember(img, [(X + 60 * (a - .5) + 20 * np.sin(T * 5 + 9 * a), Y - (q - .3 - .5 * c_) * 150 * (.5 + e), 1 - (q - .3 - .5 * c_) * 1.3) for a, c_, e in r.uniform(0, 1, (40, 3)) if q > .3 + .5 * c_], T)
    if q > .75: k = ease((q - .75) / .4); t_ = n.at((0, 96)); img = bloom(img, *t_, 60 + 120 * k, NIGHT, .9 * k)   # and the straw begins to shine
    return img
def turn(u, q, T):   # the straw goes up in light from the hand to the tip; what is left is a sword
    d = np.hypot((XX - 240) / 1.3, YY - 110); an = np.arctan2(YY - 110, XX - 240); k = ease((q - .18) / .62); f = np.exp(-max(0, q - .80) * 5) * (q > .80); img = dith(np.clip(.10 + .34 * np.exp(-d / 85) * (.35 + k) + .10 * k * (np.sin(an * 11 + T * .6) > .55) * np.exp(-d / 150) + .4 * f, 0, 1), hexr('05060c 0c1226 18244a 2a3f78 4a69a8 86a6cf d8dcc0 fff4d0'))
    img = circle(img, 'stars', 240, 112, 100, T, .15 + .85 * k, power=.55 + .35 * k + .4 * f, lit=int(q > .95), glow=.7)   # one star for the one seal
    s = 1.86 + .05 * u; oy = 232; shake(6 * f); B, S_ = Layer(), Layer(); Wp.broom(Pen(B, 240, oy, s, 1, (-.5, -.8)), 6); Wp.legend(Pen(S_, 240, oy, s, 1, (-.5, -.8)), 1 if q > .95 else 0); yl = oy + 26 - 246 * k
    for L in (B, S_): outline(L)
    B.m[B.yy > yl] = 0; S_.m[S_.yy <= yl] = 0
    for L in (S_, B): img = put(img, L, 1.06)
    n = Layer(); g = Pen(n, 240, oy, s, 1, (-.5, -.8)); g.paint(g.limb([(40, -22), (20, 0), (4, 9)], (13, 9.5, 7)), 'jean', .5, 5, .3); g.paint(g.limb([(9, 5.6), (5.4, 8)], (7, 6.6)), 'wood', .5, 2); [g.paint(g.limb([(4, 6 + 3.5 * i), (-3, 6.4 + 3.5 * i)], (2., 1.8)), 'skin', .72 - .05 * i, 2) for i in range(4)]; outline(n); img = put(img, n, 1.)
    r = np.random.default_rng(6)
    if 0 < k < 1: img = bloom(img, 240, yl, 80, NIGHT, .9); h = (np.abs(YY - yl) < 1.6) & (np.abs(XX - 240) < 46 * (1 - .4 * k)); img[h] = (255, 252, 226)
    im = Image.fromarray(img); g_ = ImageDraw.Draw(im)   # straw flying off, each piece alight
    for a, b, c, e in r.uniform(0, 1, (46, 4)):
        t = q - .18 - .62 * (.55 + .45 * b)
        if 0 < t < .8: sd_ = 1 if a > .5 else -1; x, y = 240 + sd_ * (6 + (60 + 190 * c) * t), oy - (84 + 24 * b) * s - 60 * e * t + 150 * t * t; w = 6 * a + 9 * t * sd_; v = np.array((np.cos(w), np.sin(w))) * (4 + 5 * e); g_.line([tuple(np.array((x, y)) - v), tuple(np.array((x, y)) + v)], fill=(255, 226, 140) if t < .3 else (226, 130, 56) if t < .55 else (120, 60, 50), width=2)
    img = np.array(im)
    if q > .80: z = ease((q - .80) / .35); X, Y = 240, oy - (30 + 84 * z) * s; img = bloom(img, X, Y, 26, (255, 255, 235), 1. * (z < 1)); sx, sy = 240, oy - 36 * s; q > .95 and (img := bloom(img, sx, sy, 22, NIGHT, .7))
    if q > 1.05: img = text(img, [('SEVENFOLD', F16, 212, (255, 214, 120)), ('one seal burned, one star lit', FS, 242, (206, 214, 224))])
    return img
#      t   x   hip lean rear front  near hand  far hand  angle
KEYS = [Q(0, -30, 38, 14, -46, -14, (19, 44), (12, 42), -24, p=SEVEN), Q(.36, -26, 33, 18, -46, -8, (17, 42), (10, 40), -30, p=SEVEN), Q(CUT, 4, 42, 2, -22, 22, (16, 90), (10, 86), 104, p=SEVEN, snap=1), Q(.9, 8, 43, -2, -22, 24, (8, 96), (3, 91), 122, p=SEVEN), Q(1.5, 8, 45, 2, -10, 20, (17, 50), None, -26, p=SEVEN), Q(9, 8, 45, 2, -10, 20, (17, 50), None, -26, p=SEVEN)]
def slash(u, q, T):
    t = min(q, CUT) if q < CUT + HOLD else q - HOLD; af = max(t - CUT, 0.) if q >= CUT + HOLD else t - CUT; hit = np.exp(-max(0, af) * 6) * (q >= CUT); s = .90 + .10 * ease(q / CUT) - .10 * ease(max(0, af) / .5); shake(9 * hit); cx, _, s = hold(58, 0, s, .90); img, lf = night(cx, s, T); f = np.clip(t / (CUT + .02), 0, 1) ** 2.6
    if af > 0: lf = lf * .92 + .3 * hit
    fist = np.array((-66., 226.)) * (1 - f) + np.array((-146., 128.)) * f; G = Layer(); golem(G, cx, s, .95, near=tuple(fist), far=(66, 70), lean=-7 + 12 * f, eye=1., heart=0)
    c = np.array((240 + (GX - 146 - cx) * s, GY - 128 * s)); h_ = np.array((240 + (152 - cx) * s, GY - 150 * s)); v = (h_ - c) / np.hypot(*(h_ - c)); nrm = np.array((-v[1], v[0])); side_ = (G.xx - c[0]) * nrm[0] + (G.yy - c[1]) * nrm[1]
    if q < CUT + HOLD: img = put(img, G, .74, [(240 + (GX - cx) * s, GY + 2, 58 * s)])
    else:   # the arm is gone and his chest stands open: he staggers, he does not fall. One cut was all the light there was
        k = ease(af / .45); G = Layer(); golem(G, cx, s, .95, near=(-100 + 50 * k, 128 - 54 * k), far=(66, 70), lean=9 - 21 * k + 3 * np.sin(af * 9) * np.exp(-af * 3), eye=1.5 - .5 * k, broken=1, heart=1); img = put(img, G, .74, [(240 + (GX - cx) * s, GY + 2, 58 * s)]); im = Image.fromarray(img); d_ = ImageDraw.Draw(im)
        for a, b, r1, w_, e_ in np.random.default_rng(5).uniform(0, 1, (26, 5)): kk = min(af, .95); x, y = c[0] + (150 * (a - .62) * kk + 30 * (b - .5)) * s, c[1] + (30 * (e_ - .5) - 120 * b * kk + 330 * kk * kk) * s; y = min(y, GY + 6 * e_); z_ = (3 + 10 * r1) * s; d_.polygon([(x + z_ * np.cos(t_ + 9 * kk * (w_ - .5)), y + z_ * np.sin(t_ + 9 * kk * (w_ - .5))) for t_ in np.arange(0, 6.2, 1.1)], fill=(66, 70, 68) if r1 < .5 else (92, 96, 88), outline=(10, 12, 20))
        img = np.array(im)
    if q >= CUT:   # the cut itself: one long line of light, right through him
        w = 5.5 * np.exp(-max(0, af) * 9) + .3; a = (XX - c[0]) * v[0] + (YY - c[1]) * v[1]; e = np.abs((XX - c[0]) * nrm[0] + (YY - c[1]) * nrm[1]); L_ = 330 * ease((q - CUT + 1 / 30) / .10); wd = w * np.clip(1 - np.abs(a - L_ * .35) / max(1, L_), 0, 1) ** .5; k_ = (e < wd) & (a > -70) & (a < L_)
        if af < .3: img[k_] = (255, 214, 120); img[(e < wd * .55) & k_] = (255, 252, 232)
    V_ = View(cx, 0, s)
    if af > .1: img = cold_dust(img, V_, T, 60, (af - .1) / 1.1, 7, 20, 150, 40)
    x, d, p = pose(KEYS, t); L = Layer(); dain(L, cx, s, x, dict(p, mood='cold' if q < .3 else 'angry' if af < .35 else 'calm', look=(.5, .8 if af < .4 else 0), blink=.95 < af < 1.05, wind=.5 + 1.1 * hit), 1); img = put(img, L, lf, [(240 + (x - cx) * s, GY + 1, 26 * s)]); m_ = seen(L); img = rim(img, m_, .5 * hit + .1)
    if CUT - .10 < q < CUT + HOLD:   # the smear of the blade
        O, I_ = [], []
        for i in range(10): x, d, p = pose(KEYS, max(.36, t - .010 * (9 - i))); h = F2.grip(p); a = A(p['ang']); g = lambda r: (240 + (x + (h + a * r)[0] - cx) * s, GY - (h + a * r)[1] * s); O.append(g(72)); I_.append(g(72 - 38 * (i / 9) ** 1.2))
        k = Layer().poly(O + I_[::-1])[PAD:PAD + H, PAD:PAD + W]; img = img.copy(); img[k] = (img[k] * .2 + np.array((222, 236, 255)) * .8).astype(np.uint8)
    if 0 <= af < .5: e_ = np.exp(-af * 5); img = spark(bloom(img, *h_, 150, (255, 170, 90), e_), *h_, T, int(8 + 46 * e_))   # his heart goes out
    if q >= CUT: img = spark(bloom(img, *c, 120, NIGHT, .9 * hit), *c, T, 20) if hit > .35 else img
    if af > 0: r = np.random.default_rng(8); img = ember(img, [(240 + (30 + 260 * a - cx) * s + 26 * np.sin(T * 2 + 9 * b), GY - (40 + 190 * b) * s - 34 * af * (1 + e), 1.1 - af * .8) for a, b, e in r.uniform(0, 1, (70, 3)) if af > .3 * e], T)
    return F2.snow(img, T + 40, cx * s, wind=8 + 90 * hit)
KN = (1.62, 1.86, 2.10)   # short, short, long: his dead friend's knock
def knock(u, q, T):   # a broom again, six seals left. And from below ...
    j = max([np.exp(-(q - a) * 9) * b for a, b in zip(KN, (2, 2, 4)) if q >= a] + [0]); shake(1.7 * j); cx, _, s = hold(12, 0, 1.9 + .12 * u, 1.9); img, lf = night(cx, s, T, .8); k = np.clip((q - .12) / .32, 0, 1); p = sweeping(max(0, q - .5), T, .95); p['prop'] = SEVEN if k <= 0 else 'broom'
    if k < 1: p = dict(p, nh=(16, 49), fh=(4, 52), ang=-44)
    p.update(mood='calm' if q < .75 else 'talk' if q < 1.15 else 'calm' if q < KN[0] + .1 else 'fear', look=(.4, -.5) if q < KN[1] else (.2, -1), blink=.42 < q < .55 or 1.35 < q < 1.45); r = np.random.default_rng(3); im = Image.fromarray(img); g = ImageDraw.Draw(im)
    for a, b, c in r.uniform(0, 1, (34, 3)): X, Y = 240 + (30 + 130 * a - cx) * s, GY + 2 + 18 * b - 5 * j * c; z = 2 + 5 * c; g.polygon([(X + z * np.cos(w), Y + z * .7 * np.sin(w)) for w in np.arange(c, 6.2 + c, 1.2)], fill=(92, 96, 100) if b < .5 else (62, 68, 78), outline=(12, 18, 28))
    img = np.array(im)
    g = sum(.34 * ease((q - a) / .22) for a in KN)   # not his circle: each knock opens a third of it
    img = circle(img, 'below', 240 + (4 - cx) * s, GY + 4, 112 * s, T, g, .20, power=1.05 + .15 * j, mask=YY > HZ)
    L = Layer(); dain(L, cx, s, -4, p, 1, 6); img = put(img, L, lf, [(240 + (-4 - cx) * s, GY + 1, 24 * s)])
    if 0 < k < 1: h = L; y = GY - 60 * s * (1 - k); img = bloom(img, 240 + (30 - cx) * s, GY - 30 * s, 90, NIGHT, .9 * (1 - k)); img = ember(img, [(240 + (14 + 46 * a - cx) * s, GY - (6 + 50 * b) * s - 40 * k * c, 1 - k) for a, b, c in r.uniform(0, 1, (50, 3))], T)
    return F2.snow(img, T + 40, cx * s, lift_=.8 * min(1, j / 3))
REVEAL = [('sweep', 2.5, sweep), ('seal', 1.25, seal), ('turn', 1.9, turn), ('slash', 1.35, slash), ('knock', 2.75, knock)]
