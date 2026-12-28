# Film 1, version 2, the first half minute: the betrayal, the lid, and one fight seen twice.
# The song and the truth are the SAME fight (one set of keyframes). In the songs the camera is simply never where Dain is.
#   python3 opening.py check | still T out.png | part 0..3 out.mp4 (four at once, then join) | mix out.wav        (voices: speak.py, lines.json)
from staging import *
import fight2 as F2, json, wave
Q, pose, wind, spark = F2.Q, F2.pose, F2.wind, F2.F1.spark; SW = os.path.join(D, '..', 'sweeper'); MARK = 'SEALED FOR 1,000 YEARS'
hexr = lambda t: np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in t.split()], np.uint8)
from circles import circle
from lens import CAM, TOP, reset, hold, shake, pulse, shoot, part
DUSK, WARM, DEEP = hexr('2a1a3a 4a2848 7a3a50 a8504c d0704a eca05a f8c878 fff0b8'), hexr('1c1430 32223f 523852 7c5262 a6766e cc9c80 e8c49a fae6c0'), hexr('05060c 0b0e18 131826 1e2536 2c3446 414a56 6a6a62 a89a70')
def dith(v, ramp, k=.9): return ramp[np.clip(np.floor(v * 7 + BAYER * k), 0, 7).astype(int)]
# ---- the places
@lru_cache(2)
def ridge(seed): r = blobs((1, 1400), seed, 90, 4)[0]; return r - r.min()
def field(cx, cy, s, T):   # a mountain pass at sunset
    hz = HZ + cy * s; v = .16 + .80 * np.clip(1 - (hz - YY) / 330, 0, 1) ** 1.6; sx, sy = 96 - cx * s * .06, hz - 52; d = np.hypot(XX - sx, YY - sy); v = v + .30 * np.clip(1 - d / 190, 0, 1) + .05 * np.sin(YY * .23 + 2 * np.sin(XX * .011 + YY * .05 + T * .02)); img = dith(v, DUSK); img[d < 25] = (255, 244, 206)
    for j, (sd, a, b, sh_) in enumerate(((31, 62, .10, 2), (47, 40, .2, 1))): top = hz - 12 - a * ridge(sd)[np.clip((np.arange(W) + cx * s * b + 420).astype(int), 0, 1399)]; k = YY > top[None]; img[k] = dith(np.broadcast_to((sh_ + .5 + .9 * (YY - top[None] < 3 + 6 * (j == 0))) / 7, (H, W)), DUSK)[k]
    g = snowground(cx, s); y0 = int(round(hz)); n = min(H - max(0, y0), H - HZ)
    if n > 0: G = np.zeros((H, W)); a = max(0, y0); G[a:a + n] = g[a - y0:a - y0 + n] if a - y0 + n <= H - HZ else np.pad(g[a - y0:], ((0, n), (0, 0)), 'edge')[:n]; G[a + n:] = G[a + n - 1]; k = YY >= a; img[k] = dith(np.clip(G * .92 + .16 * np.clip(1 - np.abs(XX - sx) / 260, 0, 1) - .04, 0, 1), WARM, .8)[k]
    return img
LITE = lambda s=1.: np.clip(1.10 - .22 * (XX / W), .8, 1.1) * s
def seal_floor(img, x, y, rx, ry, a, T, lock=0.):   # the seal, alight, flat on the floor
    d = np.hypot((XX - x) / rx, (YY - y) / ry); w = np.clip(1.15 - d, 0, 1) * .4 * a; w = np.floor(w * 6 + BAYER * .9) / 6; img = np.clip(img + (np.array((255, 190, 84)) - img * .3) * w[..., None] * (YY > HZ - 4)[..., None], 0, 255).astype(np.uint8)
    return circle(img, 'lock', x, y, rx, T, min(1, a * 1.1), ry / rx, power=.95 + .35 * a, lock=lock, mask=YY > HZ - 6)
def hall_(cx, s, T, a):   # the Demon King's hall: pillars going up into the dark
    v = .10 + .10 * np.clip((YY - 60) / 120, 0, 1); f = YY > HZ; v = np.where(f, .16 + .14 * np.clip((YY - HZ) / 94, 0, 1) + .03 * (np.sin((XX - 240 + cx * s) * 60 / np.maximum(YY - HZ + 40., 1)) > .9), v)
    for i in range(-5, 6): x = 240 + (i * 95 - cx * .6) * s * .8; w = 15 * s; k = (np.abs(XX - x) < w + 5 * (YY > HZ - 12)) & (YY <= HZ + 3); v = np.where(k, .16 + .16 * np.clip((YY - 20) / 160, 0, 1) * (1.3 - np.abs(XX - x + w * .3) / w) + .12 * a * np.clip((YY - 60) / 120, 0, 1), v)
    return dith(np.clip(v, 0, 1), DEEP)
# ---- the betrayal
def actor(L, who, x, d, p, cx, s, T, cy=0, dz=0, k=1., li=1., seed=0): q = dict(P(), **{**KIT[who], **p}); q.setdefault('wind', 0); q['wind'] = q['wind'] or .22 * np.sin(T * 2.3 + seed); return fig(L, 240 + (x - cx) * s, GY + (cy - dz) * s, s * k, who, q, d, li)
CLICK = 1.15   # the rings of the seal come home, and hold
def pinned(u, q, T):
    hit = np.exp(-max(0, q - .13) * 7) * (q >= .13); shake(5 * hit); cx, _, s = hold(-6, 0, 1.55 + .20 * ease(q / 1.7), 1.55); img = hall_(cx, s, T, .8); a = .35 + .6 * ease((q - .1) / .5); img = seal_floor(img, 240 + (4 - cx) * s, GY + 4, 104 * s, 25 * s, a, T, ease((q - .2) / (CLICK - .2))); lf = np.clip(.62 + .5 * np.exp(-((XX - 240) / 190) ** 2) * np.clip((YY - 40) / 160, .2, 1), 0, 1.1)
    B = Layer(); actor(B, 'voss', -92, -1, dict(nh=(12, 46), head=16, prop=None, mood='cold'), cx, s, T, dz=12, k=.92, seed=1); actor(B, 'seris', 76, -1, dict(nh=(22, 58), ang=86, fh=(12, 40), mood='cold'), cx, s, T, dz=12, k=.92, seed=2); e = ease((q - .3) / .6); actor(B, 'mirelle', 122 - 16 * e, -1, dict(nh=(12 + 20 * e, 48 + 24 * e), fh=(8 + 20 * e, 50 + 16 * e), lean=6 + 14 * e, prop=None, mood='fear'), cx, s, T, dz=8, k=.95, seed=3); img = put(img, B, lf * .8)
    down = 34 * (1 - ease((q - .02) / .11)); L = Layer(); s = float(s); g = Pen(L, 240 + (44 - cx) * s, GY + 1, s, 1)
    actor(L, 'kaen', 44, -1, dict(prop=None, hip=(0, 23 - 2 * hit), lean=20 + 5 * hit, nf=(-17, 0), ff=(11, 0), nh=(27, 5), fh=(26, 58), head=-22, mood='pain' if q > .1 else 'fear', look=(.6, .8), wind=.5 * hit), cx, s, T); g.paint(g.mask([[(4, 44), (-4, 34), (-20, 9), (-40, 3), (-46, -2), (-20, -4), (0, -3), (10, 20)]]), 'jean', .40, 6, .3); actor(L, 'aldric', -26, 1, dict(hip=(0, 42 - 3 * hit), lean=12, nf=(-14, 0), ff=(12, 0), nh=(24, 62 + down), fh=(20, 68 + down), ang=-66, mood='angry' if q < .5 else 'cold', look=(.5, -.6), wind=.7 * hit), cx, s, T); img = put(img, L, lf, [(240 + (20 - cx) * s, GY + 1, 24 * s), (240 + (-26 - cx) * s, GY + 1, 20 * s)])
    if q >= .13 and q < .3: X = 240 + (-26 + 24 + 25 - cx) * s; img = spark(img, X, GY - 2, T, 12)
    return snow(img, T, cx * s, wind=2, lift_=.5)
def smile(u, q, T):
    img = np.asarray(Image.fromarray(hall_(20, 2.2, T, 1.)).filter(ImageFilter.GaussianBlur(2.4))).copy(); img = bloom(img, 240, 300, 230, (255, 190, 84), .55); return snow(put(img, aldric_face(lid=.45 if q < .75 else .3, look=0, mouth=0 if q < .45 else 3, brow=-.1, x=0, y=10 - 6 * u), np.clip(.45 + .62 * (YY / H), 0, 1.05)), T, wind=2, lift_=.7)
def closing(u, q, T):   # from below: the floor closes over him like an eye
    c = 1 - ease(q / 1.55) ** 1.4; img = dith(np.clip(.55 + .4 * (1 - np.hypot((XX - 240) / 260, (YY - 120) / 150)), 0, 1), hexr('1a1020 3a2030 6a3a34 a8623e d8944e f2bc6a ffdf9a fff4d0')); L = Layer(); k = 2.15
    for who, x, lean, p in (('voss', -118, 26, dict(nh=(20, 60), head=20, mood='cold')), ('seris', 112, 30, dict(nh=(20, 60), ang=92, mood='cold')), ('aldric', -58, 26, dict(nh=(8, 50), ang=-86, head=8, mood='cold')), ('mirelle', 50, 40, dict(nh=(40, 26 + 10 * u), fh=(36, 34), prop=None, mood='shout'))): actor(L, who, x, 1 if x < 0 else -1, dict(lean=lean, **p), 0, k, T, cy=26, seed=x)
    img = put(img, L, .62); h = 118 * c; w = 236.; t = np.clip(1 - ((XX - 240) / w) ** 2, 0, 1); y1, y2 = 128 - h * t, 128 + h * .92 * t; out = (YY < y1) | (YY > y2); e = np.minimum(np.abs(YY - y1), np.abs(YY - y2)); r = blobs((H, W), 5, 6, 2); st = dith(np.clip(.17 + .06 * r + .30 * np.exp(-e / 12) * min(1, c * 2 + .1), 0, 1), DEEP); img = img.copy(); img[out] = st[out]; img = circle(img, 'lock', 240, 128, 112, T, .3 + .7 * ease(q / 1.3), power=.95 * (1 - .3 * c), lock=ease(q / 1.5), mask=out, glow=.8); img[(e < 1.6) & out] = (255, 214, 120); 
    L = Layer(); g = ease(q / 1.3); reach_(L, 268 - 14 * g + 1.6 * np.sin(T * 13), 236 - 46 * g, 1.02 + .10 * g, .55 + .45 * g, 5 - 4 * g); img = put(img, L, np.clip(.30 + .72 * min(1, c * 1.7) * np.clip(1.25 - np.abs(YY - 128) / 170, 0, 1), .2, 1.05)); img = rim(img, seen(L), .5 * min(1, c * 2))   # his own hand, one second too late
    if c < .02: f = np.clip(1 - (q - 1.5) / .3, 0, 1); img = (img * f).astype(np.uint8)
    return img
# ---- in the dark
def eyes(u, q, T):
    img = np.full((H, W, 3), (5, 6, 12), np.uint8); L = dain_face(lid=.0 if q < .30 or .78 < q < .86 else .55, look=0 if q < .8 else 2, power=.9, y=-6 - 3 * u); return put(img, L, .46 * ease((q - .2) / .3))
PIV = 330.; Y0 = 118.
def lid(u, q, T):   # one finger
    th = np.radians(5.6 * ease((q - .75) / .75) * (1 - ease((q - 2.75) / .30) ** 3)); op = float(th / np.radians(5.6)); s = 1.25; X = 200.; bang = np.exp(-max(0, q - 3.05) * 6) * (q > 3.05); shake(7 * bang + .8 * (.75 < q < 1.5)); r = blobs((H, W), 21, 9, 3)
    under = Y0 - (PIV - XX) * np.tan(th); hole = (XX > 36) & (XX < PIV); f = YY > GY - 6; v = .13 + .05 * r + .03 * op; wall = (XX < 26 + 6 * r) | (XX > 452 + 6 * r); v = np.where(f, .15 + .05 * r, v); v = np.where(wall, .07 + .04 * r, v); img = dith(np.clip(v, 0, 1), DEEP)
    beam = (YY > Y0 - 4) & (XX > 36 - (YY - Y0) * .05) & (XX < 36 + (200 * op) + (YY - Y0) * .85); bv = op * np.clip(1.05 - (XX - 36) / 330, 0, 1) * np.clip(1.15 - (YY - Y0) / 260, 0, 1) * .8; bv = np.floor(bv * 6 + BAYER * .9) / 6 * beam; img = np.clip(img + (np.array((206, 226, 232)) - img * .4) * bv[..., None], 0, 255).astype(np.uint8)
    ceil = YY < Y0; img[ceil] = dith(np.clip(.10 + .05 * r, 0, 1), DEEP)[ceil]; sky_ = ceil & hole & (YY > under); img[sky_] = (236, 244, 240); sl = hole & (YY <= under) & (YY > under - 58); n = np.sin((XX - 36) * .1) ; sv = .22 + .07 * r + .22 * op * (under - YY < 5) + .05 * ((XX - 36) % 49 < 2); img[sl] = dith(np.clip(sv, 0, 1), DEEP)[sl]
    gl = sl & ((np.abs(under - YY - 22) < 1.6) | (np.abs(under - YY - 40) < 1.2) | ((np.abs(under - YY - 31) < 7) & (((XX - 36) % 21) < 2.5))); img[gl & (BAYER < .75)] = (214, 160, 70)
    hy = (GY - (Y0 - (PIV - X - 7) * np.tan(th))) / s; reach = ease((q - .15) / .45) * (1 - ease((q - 3.1) / .4)); L = Layer(); hand = (6 * reach + 9 * (1 - reach), (hy - 7) * reach + 42 * (1 - reach)); pp = dict(prop=None, nh=hand, fh=(-4, 41), hip=(0, 47), lean=-2, head=-14 * reach * (q > .8), eye=1, mood='sad' if q > 2.4 else 'calm', look=(.3, .8 if .4 < q < 3 else 0), blink=2.3 < q < 2.42 or 3.5 < q < 3.6, wind=.8 * op + .01, behind=cape('jean', 38)); actor(L, 'kaen', 0, 1, pp, (240 - X) / s, s, T)
    pn = Pen(L, X, GY, s, 1, (-.5, -.8))
    if reach > .5: g = F2.grip(dict(P(), **{k: v_ for k, v_ in pp.items() if k in ('hip', 'lean', 'nh')})); pn.paint(pn.limb([g, (g[0] + .6, g[1] + 6.4)], (1.3, 1.)), 'skin', .72, 1)   # the finger
    img = put(img, L, np.clip(.60 + .55 * op * np.clip(1.2 - np.abs(XX - 150) / 160, 0, 1), 0, 1.1), [(X, GY + 1, 26)])
    if op > .1: rr = np.random.default_rng(3); [img.__setitem__((slice(y, y + 2), slice(x, x + 2)), (240, 246, 240)) for a_, b_, v_ in rr.uniform(0, 1, (46, 3)) for x, y in [(int(44 + 150 * a_ + 40 * b_ * q), int(Y0 + (b_ * 118 + (22 + 20 * v_) * q) % 116))] if beam[y, x]]
    if q > 3.05: rr = np.random.default_rng(8); [img.__setitem__((slice(y, y + 2), slice(x, x + 2)), (120, 124, 122)) for a_, b_, v_ in rr.uniform(0, 1, (70, 3)) for x, y in [(int(40 + 290 * a_), int(Y0 + 200 * (q - 3.05) ** 2 * (1 + v_) * 2 + 8 * b_))] if y < GY - 2]
    k = ease((q - 3.75) / .22) * (1 - (4.42 < q < 4.50))   # somebody is watching, and he is a lot bigger
    if k > .05:
        for dx in (-34, 34): X2, Y2 = 392 + dx + 0, 150; m = (np.abs(YY - Y2 - .22 * (XX - X2) * np.sign(dx)) < 7.5 * k * (1 - ((XX - X2) / 22) ** 2)) & (np.abs(XX - X2) < 22); img[m] = (232, 70, 44); img[m & (np.hypot(XX - X2 + 5, (YY - Y2)) < 5)] = (255, 214, 130); img = bloom(img, X2, Y2, 46, (220, 60, 40), .35 * k)
    return img
def title(u, q, T):
    CAM['float_'] = 0.
    img = np.full((H, W, 3), (5, 6, 12), np.uint8); a = ease(q / .15); img = circle(img, 'lock', 240, 128, 112, T, 1, power=.75 * a, mask=(YY < 84) | (YY > 184), glow=.6); im = Image.fromarray(img); g = ImageDraw.Draw(im); g.fontmode = '1'
    for t, f, y, c in (('SEALED FOR', fnt(16, font='PressStart2P-Regular.ttf'), 92, (246, 240, 222)), ('1,000 YEARS', fnt(32, font='PressStart2P-Regular.ttf'), 118, (255, 214, 120)), ('by his own hero party', fnt(16, font='PixelifySans.ttf'), 162, (200, 196, 184))): g.text((240 - round(g.textlength(t, f, features=['-liga']) / 2), y), t, fill=c, font=f, features=['-liga'], stroke_width=2, stroke_fill=(5, 6, 12))
    return np.array(im)
# ---- the fight, once. t in seconds of the fight; positions in units, the giant stands at 170
SH, SWD, GX = SHIELD, SWORD, 170.
DAIN = [Q(0, -34, 45, 14, -48, -20, (14, 50), (0, 48), 90, p=SH), Q(.42, -10, 42, 16, -30, 8, (12, 54), (2, 50), 90, p=SH), Q(.74, 26, 40, 8, 2, 42, (9, 74), (7, 66), 90, p=SH, snap=1), Q(.82, 23, 33, 14, 0, 39, (9, 66), (7, 58), 90, p=SH), Q(1.04, 12, 34, 16, -14, 28, (9, 71), (7, 63), 90, p=SH), Q(1.08, 12, 35, 14, -14, 28, (9, 71), (7, 63), 90, p=SH), Q(1.18, 14, 43, 0, -14, 28, (10, 78), (8, 70), 90, p=SH, snap=1), Q(1.7, 20, 46, 2, 10, 28, (13, 46), None, 90, p=SH), Q(2.35, 28, 45, 12, 14, 40, (13, 48), None, 90, p=SH), Q(2.82, 88, 36, -2, 72, 104, (9, 70), (6, 62), 90, p=SH), Q(2.95, 88, 32, 2, 72, 104, (9, 65), (6, 57), 90, p=SH), Q(3.16, 90, 44, 4, 72, 106, (10, 80), (8, 72), 90, p=SH, snap=1), Q(3.6, 88, 46, 0, 80, 95, (13, 46), None, 90, p=SH),
 Q(4.3, 60, 46, 2, 52, 68, (13, 46), None, 90, p=SH), Q(4.80, 60, 46, 0, 52, 68, (13, 46), None, 90, p=SH), Q(4.92, 60, 45, -3, 52, 68, (-2, 80), None, 90, p=SH, snap=1), Q(5.1, 60, 45, -3, 52, 68, (-2, 81), None, 90, p=SH), Q(5.5, 60, 46, 2, 52, 68, (13, 44), None, 90, p=SH), Q(9, 60, 46, 2, 52, 68, (13, 44), None, 90, p=SH)]
ALD = [Q(0, -88, 45, 6, -98, -80, (14, 60), (-6, 48), 70, p=SWD), Q(.45, -66, 32, 22, -84, -52, (-6, 66), (-2, 60), 130, p=SWD), Q(.90, -40, 134, 4, (-52, 100), (-30, 112), (2, 190), (-2, 186), 125, p=SWD), Q(1.02, -34, 138, 2, (-46, 104), (-24, 114), (2, 196), (-2, 190), 128, p=SWD), Q(1.16, -28, 134, 26, (-48, 102), (-14, 104), (26, 152), (20, 154), -14, p=SWD, snap=1), Q(1.34, -22, 120, 34, (-40, 92), (-8, 86), (18, 116), (12, 120), -66, p=SWD), Q(1.72, -8, 33, 22, -26, 12, (18, 36), (-16, 52), -20, p=SWD), Q(2.1, 6, 46, -4, -6, 14, (16, 92), (-10, 46), 82, p=SWD), Q(2.6, 30, 46, -4, 38, 22, (16, 94), (-10, 46), 84, -1, p=SWD), Q(3.7, 30, 46, -5, 38, 22, (17, 95), (-10, 46), 86, -1, p=SWD), Q(4.3, 4, 46, -4, 12, -4, (15, 92), (-10, 46), 82, -1, p=SWD), Q(5.9, 4, 46, -4, 12, -4, (15, 92), (-10, 46), 82, -1, p=SWD), Q(6.3, 4, 45, -8, 14, -6, (12, 104), (16, 90), 96, -1, p=SWD), Q(9, 4, 45, -8, 14, -6, (12, 104), (16, 90), 96, -1, p=SWD)]
SER = [Q(0, -118, 46, 2, -126, -110, (24, 57), None, 90, p=STAFF), Q(2.2, -118, 46, 2, -126, -110, (24, 57), None, 90, p=STAFF), Q(2.55, -118, 42, -8, -132, -104, (6, 66), (24, 72), 112, p=STAFF), Q(2.80, -114, 40, 14, -132, -96, (30, 66), (20, 56), 62, p=STAFF, snap=1), Q(3.5, -114, 41, 10, -132, -96, (28, 64), (18, 54), 66, p=STAFF), Q(4.2, -118, 46, 0, -126, -110, (24, 57), None, 90, p=STAFF), Q(6.1, -118, 46, 0, -126, -110, (24, 57), None, 90, p=STAFF), Q(6.4, -118, 46, -6, -126, -110, (17, 88), (-8, 84), 92, p=STAFF), Q(9, -118, 46, -6, -126, -110, (17, 88), (-8, 84), 92, p=STAFF)]
VOS = [Q(0, -166, 46, 2, -174, -158, (23, 50), None, 90, p=BOW), Q(4.1, -166, 46, 2, -174, -158, (23, 50), None, 90, p=BOW), Q(4.45, -168, 42, -4, -186, -152, (30, 76), (0, 76), 90, p=BOW), Q(4.70, -168, 42, -6, -186, -152, (31, 76), (-6, 77), 90, p=BOW), Q(4.76, -166, 42, 0, -186, -152, (32, 76), (-24, 74), 86, p=BOW, snap=1), Q(5.6, -166, 46, 0, -176, -156, (24, 54), None, 90, p=BOW), Q(6.1, -166, 46, 0, -176, -156, (24, 54), None, 90, p=BOW), Q(6.4, -166, 46, -6, -176, -156, (14, 92), (-6, 82), 90, p=BOW), Q(9, -166, 46, -6, -176, -156, (14, 92), (-6, 82), 90, p=BOW)]
MIR = [Q(0, -206, 46, 2, -214, -198, (21, 56), None, 90, p=LAMP), Q(6.1, -206, 46, 2, -214, -198, (21, 56), None, 90, p=LAMP), Q(6.5, -206, 46, 6, -214, -198, (21, 57), (18, 66), 90, p=LAMP), Q(9, -206, 46, 6, -214, -198, (21, 57), (18, 66), 90, p=LAMP)]
#      t     near fist     far fist   lean foot        tilt broken eye
GIA = [(0, (-66, 226), (66, 66), -6, (-34, 0), 0, 0, 1), (.45, (-64, 230), (66, 66), -9, (-34, 0), 0, 0, 1), (.76, (-136, 119), (64, 74), 8, (-34, 0), 0, 0, 1), (.84, (-139, 111), (64, 74), 9, (-34, 0), 0, 0, 1), (1.04, (-150, 114), (64, 74), 11, (-34, 0), 0, 0, 1), (1.08, (-150, 116), (64, 74), 9, (-34, 0), 0, 0, 1), (1.17, (-149, 123), (64, 74), 8, (-34, 0), 0, 0, 1), (1.18, (-149, 123), (64, 74), 8, (-34, 0), 0, 1, 1), (1.6, (-78, 168), (70, 60), -8, (-34, 0), 4, 1, .7), (2.1, (-84, 80), (66, 66), 0, (-34, 0), 0, 1, 1), (2.45, (-56, 150), (66, 90), -4, (-52, 118), 0, 1, 1), (2.84, (-52, 156), (70, 80), 4, (-74, 90), 0, 1, 1), (2.95, (-52, 154), (70, 80), 5, (-74, 85), 0, 1, 1), (3.1, (-54, 154), (70, 82), 4, (-74, 87), 0, 1, 1), (3.18, (-58, 160), (76, 90), -4, (-72, 104), 4, 1, 1), (3.5, (-80, 170), (84, 130), -10, (-60, 90), 17, 1, .6), (4.0, (-84, 80), (60, 80), 4, (-34, 0), 0, 1, 1), (4.7, (-86, 84), (20, 226), -4, (-34, 0), 0, 1, 1), (5.02, (-86, 84), (6, 228), 0, (-34, 0), 0, 1, 1), (5.08, (-80, 96), (20, 226), -6, (-34, 0), 4, 1, 0), (5.45, (-60, 130), (60, 190), -8, (-34, 0), 16, 1, 0), (6.05, (-60, 150), (70, 170), -4, (-34, 0), 88, 1, 0), (6.16, (-66, 158), (74, 180), -4, (-34, 0), 83, 1, 0), (6.27, (-60, 148), (70, 168), -4, (-34, 0), 88, 1, 0), (9, (-60, 150), (70, 170), -4, (-34, 0), 88, 1, 0)]
GHARD = {j for j, z in enumerate(GIA) if z[0] in (.45, .76, 1.18, 2.84, 3.18, 5.08, 6.05)}
def gpose(t):
    i = max(0, min(len(GIA) - 2, next((j for j, k in enumerate(GIA) if k[0] > t), len(GIA)) - 1)); a, b = GIA[i], GIA[i + 1]; u = float(np.clip((t - a[0]) / (b[0] - a[0]), 0, 1)); e = u ** 2.4 if (b[0] in (.76, 6.05)) else ease(u); m = lambda q, w: q + (w - q) * e; fast = b[0] in (.76, 6.05); c = lambda n, k=0.: F2.flow([z[0] for z in GIA], [z[n] for z in GIA], i, e if fast else u - k * np.sin(np.pi * u) ** 2, GHARD) if not fast else np.array(a[n], float) * (1 - e) + np.array(b[n], float) * e; w = (0, 1.1 * np.sin(t * 2.2)) if t < 5 else (0, 0)   # stone breathes too
    return dict(near=tuple(c(1, .05)), far=tuple(c(2, .09) + w), lean=float(c(3, -.05)) + .5 * w[1], foot=tuple(c(4)), tilt=float(c(5)), broken=a[6], eye=m(a[7], b[7]) if b[7] else (a[7] if t < 5.08 else 0), heart=0 if t < 3.18 else 1 if t < 5.07 else 2)   # Seris's fire breaks the ribs open, Voss's arrow goes in
TEAM = (('mirelle', MIR, 130), ('voss', VOS, 70)); NEAR = -46; FEAR = ((.77, 1.), (1.17, .5), (2.85, .9), (3.18, .6), (6.05, 1.)); FRONT = (('aldric', ALD), ('kaen', DAIN)); EYE = (167.3, 151.8)   # where the arrow ends: his core
def arrow(t):   # low, straight, and wrong, until it meets the rim of a shield
    a, b, c = np.array((-126., 85.)), np.array((56., 99.)), np.array(EYE)
    if 4.76 < t <= 4.95: k = (t - 4.76) / .19; return a + (b - a) * k, b - a
    if 4.95 < t < 5.07: k = (t - 4.95) / .12; return b + (c - b) * k, c - b
def ball(t):   # Seris's fire: a bit small, really
    if 2.80 < t < 3.18: k = (t - 2.80) / .38; return np.array((-72., 84.)) + np.array((196., 74.)) * k + np.array((0, 16 * np.sin(np.pi * k)))
DUST = np.abs(blobs((H, W), 33, 9, 3)); DUST = DUST / DUST.max(); RUB = np.random.default_rng(9).uniform(0, 1, (22, 6))
def rubble(img, t, px, s):
    im = Image.fromarray(img); d = ImageDraw.Draw(im); q = t - 1.17
    if q > 0:
        for a, b, c, e, f, g in RUB:
            x0, y0, vx, vy, r = 21 + 40 * (a - .5), 122 + 40 * (b - .5), 330 * (c - .55), 60 + 170 * e, 3 + 7 * f; en = (vy + np.sqrt(vy * vy + 640 * max(1, y0 - r * .6))) / 320; k = min(q, en); x, y = x0 + vx * k, max(r * .6, y0 + vy * k - 160 * k * k); w = np.radians(360 * g + (500 * (g - .5)) * k); P_ = [px((x + r * np.cos(w + z) * (1 - .25 * (j % 2)), y + r * np.sin(w + z) * (1 - .25 * (j % 2)))) for j, z in enumerate(np.arange(0, 6.2, 1.05))]; d.polygon(P_, fill=(132, 126, 104) if f < .5 else (96, 92, 80), outline=(10, 12, 20)); d.line(P_[1:4], fill=(196, 188, 156))
    return np.array(im)
PUFF = [(.42, -10, 5), (.78, 12, 14), (1.7, -6, 10), (2.86, 88, 12), (4.0, 136, 16), (4.92, 60, 3), (6.05, 240, 30), (6.05, 330, 30)]
def smear(img, t, px):   # Aldric's one cut
    if not 1.06 < t <= 1.30: return img
    O, I_ = [], []
    for i in range(9): x, d, p = pose(ALD, max(1.03, t - .010 * (8 - i))); h = F2.grip(p); v = A(p['ang']); f = lambda r: px((x + d * (h + v * r)[0], (h + v * r)[1])); O.append(f(60)); I_.append(f(60 - 30 * (i / 8) ** 1.3))
    m = Layer().poly(O + I_[::-1])[PAD:PAD + H, PAD:PAD + W]; img = img.copy(); img[m] = (img[m] * .22 + np.array((255, 246, 214)) * .78).astype(np.uint8); return img
FEEL = dict(aldric=((0, 'angry'), (.45, 'shout'), (1.5, 'angry'), (2.1, 'smile'), (4.3, 'cold'), (6.3, 'smile')), kaen=((0, 'cold'), (.6, 'angry'), (1.25, 'calm'), (2.4, 'angry'), (3.3, 'calm'), (4.8, 'cold'), (5.1, 'calm')), seris=((0, 'cold'), (2.2, 'angry'), (2.7, 'shout'), (3.3, 'smile'), (4.2, 'calm'), (6.4, 'smile')), voss=((0, 'cold'), (4.1, 'aim'), (4.78, 'fear'), (5.2, 'smile')), mirelle=((0, 'fear'), (1.3, 'calm'), (2.5, 'fear'), (3.3, 'calm'), (6.4, 'smile')))
feel = lambda who, t: [m for a, m in FEEL[who] if a <= t][-1]
def battle(t, cx, cy, s, T, fg=True, hide=(), frame_=None, s0=None):   # frame_ = where the shot sits: rocks close to the lens at its two edges
    jolt = max([np.exp(-(t - a) * 8) * b for a, b in ((.77, 5), (1.17, 4), (2.85, 4), (3.18, 3), (5.07, 2), (6.05, 9)) if t >= a] + [0]) if fg else 0; shake(1.15 * jolt); cx, cy, s = hold(cx, cy, s, s0); V_ = View(cx, cy, s); px = V_.at; gp = gpose(t); lf = LITE()
    if t < 6.05: gp['lean'] += .8 * np.sin(T * 1.7)
    fear = max([b * np.clip((t - a) / .10, 0, 1) * np.exp(-max(0, t - a - .25) * 4) for a, b in FEAR if t > a] + [0]); img = boulders(field(cx, cy, s, T), V_)
    kit = lambda w_, k_, p: dict(p, **{k: v for k, v in KIT[w_].items() if k != 'prop'}, wind=wind(k_, t) + .35 + .15 * np.sin(T * 3.1), mood=feel(w_, t), look=(.35, .7 if t < 6 else -.3), blink=blink(T, len(w_)))
    for w_, k_, z in TEAM: x, d, p = pose(k_, t); img = stand(img, V_, w_, x, z, d, alive(kit(w_, k_, p), T, z, fear * (not (w_ == 'voss' and 4.1 < t < 5.6))), lf)
    G = Layer(); giant(G, *px((GX, 3)), s, **gp); gx = GX + (0 if gp['tilt'] < 40 else 90); img = lay(V.contact(img, *px((gx, 2)), (56 + gp['tilt']) * s, 5, .5), G, lf, px((0, 2))[1])
    if .765 < t < 1.7: X, Y = px((-14, 0)); X2 = px((min(28., 42 - 14 * ease((t - .765) / .27)), 0))[0]; k = (np.abs(YY - Y - 1) < 1.6 * s) & (XX > X) & (XX < X2 + 30 * s); img[k & (BAYER < .8)] = (92, 58, 76)   # the furrow his heels cut
    for w_, k_ in FRONT:
        x, d, p = pose(k_, t)
        if w_ in hide: continue
        if w_ == 'kaen' and .765 < t < 1.1: p['nf'], p['ff'] = ((q[0], 0.) for q in (p['nf'], p['ff']))
        p = kit(w_, k_, p); w_ == 'kaen' and p.update(behind=cape('jean', 36)); L = Layer(); X, Y = px((x, 0))
        if not -90 * s < X < W + 90 * s: continue
        fig(L, X, Y, s, w_, p, d); img = lay(img, L, lf, Y + 1)
    img = rubble(img, t, px, s)
    for t0, x, n in PUFF[:-2]: img = dust(img, V_, T, x, (t - t0) / .7, int(n), n, 22 + 2 * n, 6 + n) if t0 < t < t0 + .7 else img
    img = smear(img, t, px)
    if .78 < t < 1.17:   # the stone cracks here, before anybody cuts anything
        r = np.random.default_rng(2); c = np.array((GX + gp['near'][0], gp['near'][1])); im = Image.fromarray(img); d_ = ImageDraw.Draw(im); g = ease((t - .84) / .25)
        for a in (200, 235, 268, 300, 335): p_ = [c + (0, -24)]; [p_.append(p_[-1] + A(a - 180 + r.uniform(-45, 45)) * 11 * g) for _ in range(4)]; d_.line([px(z) for z in p_], fill=(255, 214, 120), width=max(1, round(s)))
        img = np.array(im)
    if .765 <= t < .86: X, Y = px((34, 90)); img = spark(img, X, Y, T, 14)
    if 1.165 <= t < 1.30: X, Y = px((24, 134)); img = bloom(img, X, Y, 60 * s, (255, 236, 180), .7); img = spark(img, X, Y, T, 18)
    if 2.55 < t < 3.1: k = ease((t - 2.55) / .2) * (1 - ease((t - 2.85) / .2)); X, Y = px((-72, 84), NEAR); img = circle(img, 'fire', X, Y, 40 * s, T, float(k), wide=.55, power=.9 + .5 * k, spin=3.); img = bloom(img, X, Y, 46 * s, (255, 120, 50), .5 * k)
    b = ball(t); pb = lambda q, t_: px(q, NEAR * (1 - (t_ - 2.80) / .38)); pa = lambda q: px(q, 70 * np.clip((56 - q[0]) / 182, 0, 1))
    if b is not None:
        for j in range(6, -1, -1): z = ball(t - .022 * j); z is None or (lambda X, Y, R: img.__setitem__((np.hypot(XX - X, YY - Y) < R * (.9 + .2 * BAYER)), ((180, 52, 38), (232, 96, 44), (255, 176, 74), (255, 244, 190))[min(3, (6 - j) // 2)]))(*pb(z, t - .022 * j), (9 - j) * 1.15 * s)
        X, Y = pb(b, t); img = bloom(img, X, Y, 50 * s, (255, 130, 50), .6)
    if 3.17 < t < 3.75:
        q = (t - 3.17) / .58; X, Y = px((124, 158)); r = np.random.default_rng(6); d_ = np.hypot(XX - X, YY - Y) / (s * (14 + 50 * ease(q * 1.6))); n = blobs((H, W), 12, 8, 2) * .22; m = d_ + n
        for th, c in ((1., (150, 44, 40)), (.8, (226, 88, 42)), (.58, (255, 170, 70)), (.34, (255, 240, 186))): img[(m < th * (1.15 - .9 * q)) & (BAYER < 1.5 - 1.3 * q)] = c
        img = bloom(img, X, Y, 90 * s, (255, 130, 50), .6 * (1 - q))
        for a, v, h in r.uniform(0, 1, (34, 3)): z = px((124 + 150 * (a - .5) * q * 1.6, 158 + (120 * v) * q - 90 * q * q * (h + .3))); x, y = map(int, z); 0 <= x < W - 2 and 0 <= y < H - 2 and img[y:y + 2, x:x + 2].__setitem__(slice(None), (255, 190, 90))
    z = arrow(t)
    if z: p_, v = z; v = v / np.hypot(*v); im = Image.fromarray(img); d_ = ImageDraw.Draw(im); d_.line([pa(p_ - v * 46), pa(p_ - v * 20)], fill=(255, 214, 130), width=max(1, round(s))); d_.line([pa(p_ - v * 24), pa(p_)], fill=(255, 252, 226), width=max(2, round(2.2 * s))); img = np.array(im); X, Y = pa(p_); img = bloom(img, X, Y, 22 * s, (255, 226, 150), .6)
    if 4.95 <= t < 5.02: X, Y = px((56, 99)); img = spark(img, X, Y, T, 12)
    if 5.065 <= t < 5.2: X, Y = px(EYE); img = bloom(img, X, Y, 44 * s, (255, 240, 200), .8); img = spark(img, X, Y, T, 16)
    if t > 6.05:   # he comes down
        q = (t - 6.05); r = np.random.default_rng(14)
        for a, b_, c in r.uniform(0, 1, (26, 3)): X, Y = px((150 + 230 * a + (a - .5) * 90 * ease(q), 2 + (10 + 46 * b_) * ease(q * 1.5))); R = (6 + 17 * c) * s * (.4 + .8 * ease(q * 2)); m = (np.hypot((XX - X) / 1.3, YY - Y) + 14 * s * DUST < R + 3) & (BAYER < .85 - .55 * q); img[m] = (216, 168, 146) if c > .5 else (172, 124, 118)
    if t > 6.05: img = dust(dust(img, V_, T, 250, (t - 6.05) / 1.5, 5, 30, 330, 60, left=True), V_, T, 250, (t - 6.12) / 1.6, 6, 18, 420, 30, -60, left=True)
    if 'seris' not in hide: x, d, p = pose(SER, t); img = stand(img, V_, 'seris', x, NEAR, d, alive(kit('seris', SER, p), T, 5, fear * (not 2.2 < t < 3.6)), lf)
    if frame_ is not None: img = near_rocks(img, V_, at=[frame_ + e * 236 / (s * 2.6) for e in (-1, 1)])
    return motes(img, T, cx * s)
SONG = [(2.2, [(0, .42), (.62, .80), (.95, 1.03), (1.12, 1.165), (1.24, 1.165), (2.2, 1.36)], (-14, -10), (129, 131), (1.62, 1.72)), (.95, [(0, 2.40), (.95, 2.92)], (-92, -84), (0, 0), (1.9, 2.05)), (1.05, [(0, 3.00), (.25, 3.18), (.33, 3.18), (1.05, 3.62)], (96, 100), (131, 133), (1.6, 1.66)), (.95, [(0, 4.40), (.7, 4.70), (.95, 4.86)], (-142, -132), (0, 0), (1.95, 2.1)), (1.05, [(0, 4.99), (.16, 5.07), (.28, 5.07), (1.05, 5.36)], (104, 112), (142, 142), (1.7, 1.75)), (1.65, [(0, 6.7), (1.65, 8.3)], (62, 62), (0, 0), (2.15, 2.3))]
TRUE = [(1.05, [(0, .02), (.35, .40), (1.05, .66)], (-22, 6), (12, 10), (.86, 1.04)), (1.95, [(0, .775), (.12, .775), (.75, 1.10), (.88, 1.17), (1.02, 1.17), (1.95, 1.95)], (14, 6), (6, 26), (1.75, 1.4)), (2.5, [(0, 2.26), (.9, 2.845), (1.02, 2.845), (1.55, 3.08), (1.67, 3.18), (1.78, 3.18), (2.5, 3.75)], (78, 64), (4, 14), (1.45, 1.12)), (.95, [(0, 4.30), (.76, 4.70), (.95, 4.79)], (-176, -168), (0, 2), (2.2, 2.35)), (2.3, [(0, 5.07), (.1, 5.07), (.75, 5.9), (.92, 6.05), (2.3, 7.2)], (108, 160), (27, 27), (.86, .76))]
def piece(R, hide=()):
    def f(u, q, T): _, tm, cx, cy, s = R; e = .7 * u + .3 * ease(u); return battle(float(np.interp(q, *zip(*tm))), *(float(k[0] + (k[1] - k[0]) * e) for k in (cx, cy, s)), T, hide=hide, frame_=(cx[0] + cx[1]) / 2 if max(s) < 1.3 else None, s0=min(s))
    return f
def song_look(fn):   # an old painting: warm, framed in gold
    def f(u, q, T): img = fn(u, q, T); img = np.clip(img * np.array((1.06, .98, .80)) + (14, 8, 0), 0, 255).astype(np.uint8); TOP.append(gilt); return img
    return f
def gilt(img):
    b = np.minimum(np.minimum(XX, W - 1 - XX), np.minimum(YY, H - 1 - YY)); img[b < 9] = (44, 22, 26); img[(b == 8) | (b == 5)] = (226, 168, 76); img[(b < 8) & (b > 5) & ((XX + YY) % 12 < 3)] = (226, 168, 76); return img
def back_(u, q, T):   # the same minute, backwards, and the camera steps back
    t = 6.6 * (1 - ease(u)) + .4 * ease(u); img = battle(t, 20, 0, 1.0, T, False); r = np.random.default_rng(int(T * 30)); [img.__setitem__(slice(y, y + h), np.roll(img[y:y + h], d, 1)) for y, h, d in zip(r.integers(0, H - 14, 7), r.integers(2, 12, 7), r.integers(-26, 26, 7))]; img[(YY % 3) == 0] = (img[(YY % 3) == 0] * .72).astype(np.uint8); return img
def cheer(u, q, T): return battle(6.6 + q, 22 - 6 * u, 0, 1.5 + .06 * u, T, s0=1.5)
def turns(u, q, T):   # he saw it
    img = np.asarray(Image.fromarray(field(-40, 0, 2.2, T)).filter(ImageFilter.GaussianBlur(2.4))).copy(); return motes(put(img, aldric_face(lid=.6 if q < .5 else .4, look=0 if q < .45 else 7, mouth=2 if q < .3 else 3 if q < .85 else 0, brow=.3 if q < .8 else -.5, x=-10, y=2), LITE(.96)), T)
def deadpan(u, q, T): img = np.asarray(Image.fromarray(field(60, 0, 2.2, T)).filter(ImageFilter.GaussianBlur(2.4))).copy(); return motes(put(img, dain_face(lid=.4, look=-6, mouth=0 if not .2 < q < 1.0 else mouth(8, T), x=8, y=2), LITE(.96)), T)
LOW = View(60, 14, 2.)   # his own eyes: the ground line lies low, everybody else is tall
WARN = ((1.62, .9), (2.02, 1.5), (2.38, 2.3))   # the ground speaks before anybody sees why
PEB = np.random.default_rng(23).uniform(0, 1, (64, 5))
def pebbles(img, q, beats, cam=0., y0=0):   # every loose stone jumps on every beat, each a hair later than the shock
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for a, b, c, e, f in PEB:
        y = HZ + 8 + y0 + (H - HZ - 14 - y0) * b; x = (a * 620 - cam * (.7 + .8 * b)) % 620 - 70; r = 1 + 2.6 * b * (.5 + c); up_ = 0.
        for t0, k in beats:
            t = q - t0 - .05 * e; v = (34 + 20 * k * (.5 + f)) * (.6 + .6 * b); up_ = max(up_, v * t - 190 * t * t if t > 0 else 0)
        r_ = max(1, round(r)); d.line([(x, y + 1), (x + r_, y + 1)], fill=(78, 48, 78)); d.rectangle([x, y - up_ - r_, x + r_, y - up_], fill=(66, 42, 66)); d.line([(x, y - up_ - r_), (x + r_, y - up_ - r_)], fill=(214, 150, 110))
    return np.array(im)
CRACK = [(a, np.random.default_rng(int(a * 9)).uniform(-1, 1, 9)) for a in (8, 34, 61, 88, 118, 146, 172, 200, 338)]
def cracks(img, x0, y0, k, hot):   # the pass splits open from where he stands
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    for a, j in CRACK:
        L_ = [(x0 + 24 * n * k * 1.25 * np.cos(np.radians(a + 22 * j[n - 1])) * (1 + .1 * n), y0 + max(-8, 24 * n * k * .34 * np.sin(np.radians(a + 22 * j[n - 1])))) for n in range(1, 9)]
        for n, (p_, q_) in enumerate(zip(L_, L_[1:])): d.line([p_, q_], fill=(40, 20, 40), width=max(1, 5 - n // 2)); hot > 0 and n < 6 * hot and d.line([p_, q_], fill=(255, 150, 60), width=max(1, 2 - n // 3))
    o = np.array(im); o[:HZ + 3] = img[:HZ + 3]; return o
def travel(u, q, T):   # five of us, the evening before
    fear = ease((q - 1.72) / .25); shake(.5 * fear + sum(pulse(q, a, b) for a, b in WARN)); V_ = View(*hold(-64 + STRIDE * 1.15 * q, 2 + 3 * u, 1.18 + .06 * u, 1.18)); cx = V_.cx; img = pebbles(boulders(field(cx, V_.cy, V_.s, T), V_), q, WARN, cx * V_.s); go_ = STRIDE * 1.15 * q
    for who, x, z, f in sorted((('aldric', 42, 0, 0), ('seris', -12, 60, .37), ('voss', -62, 110, .61), ('mirelle', -112, 0, .22), ('kaen', -166, -34, .8)), key=lambda a: -a[2]):
        p = dict(walk(1.15 * q + f, who), **KIT[who]); p.update(mood=dict(aldric='smile', mirelle='smile', kaen='calm').get(who, 'calm'), blink=blink(T, x), look=(-.6, 0) if who == 'mirelle' and .9 < q < 2 else (.35, 0)); who in ('seris', 'mirelle') and p.update(nh=(24, 57)); who == 'voss' and p.update(nh=(28, 50)); who == 'kaen' and p.update(behind=pack, lean=9); p['wind'] = .45 + .2 * np.sin(T * 3 + x); fear > .3 and p.update(mood='fear' if who != 'kaen' else 'cold', eye=2 if who != 'kaen' else 1, look=(.8, .7), blink=0, head=p['head'] - 7 * fear, lean=p['lean'] - 5 * fear); img = stand(img, V_, who, x + go_, z, 1, p, LITE())
    return motes(near_rocks(img, V_), T, cx)
RISE = 1.45; HEAVE = ((.22, 2.2, .09), (.56, 3., .15), (.90, 4., .23), (1.20, 5., .53))   # when he pushes, how hard the ground answers, how much of him comes free
def boss(u, q, T):   # and what stood in the pass; seen from where Dain stood
    e = sum(w * ease((q - a) / .25) for a, _, w in HEAVE); jx = jy = 0.; beats = [(a, b) for a, b, _ in HEAVE] + [(RISE, 8.)]; shake((1. + 1.6 * q) * (q < RISE) + sum(pulse(q, a, b) for a, b in beats[:-1]) * (q < RISE) + pulse(q, RISE, 12., 3.6) + pulse(q, RISE + .34, 3.2, 2.2, .15)); CAM['split'] = 16 * np.exp(-max(0, q - RISE) * 9) * (q > RISE); s = 1.0 + .07 * ease((q - RISE) / 1.1); V_ = View(60 + jx / 2, 14 + jy / 2, 2.); gy = HZ + 28 + jy + 22; k_ = ease(q / RISE); img = pebbles(cracks(boulders(field(V_.cx, V_.cy, 2., T), V_), 252, gy, .15 + .95 * k_, k_ * np.clip(2.2 - q * .7, 0, 1)), q, beats, 0, 14)
    L = Layer(); eye = 0 if q < RISE + .10 else (1.5 if q < RISE + .2 else 1.); X, Y = giant_front(L, 252 + jx, gy + 262 * s * (1 - e), .86 * s, eye, 0, ((-90, 60), (90, 60))); L.m[L.yy > gy] = 0; img = lay(img, L, LITE(.92), gy)
    if eye: img = bloom(img, X, Y, 60, (255, 90, 50), .5)
    r = np.random.default_rng(7)
    for a, b, c, f in r.uniform(0, 1, (34, 4)):   # the ground breaks and falls off him
        t0 = .1 + 1.2 * f; k = q - t0
        if 0 < k < 1.1: x, y = 252 + 230 * (a - .5) * (1 + .6 * k), gy - (60 + 150 * b) * k + 210 * k * k; rr = 3 + 7 * c; y < gy + 6 and (lambda im: (ImageDraw.Draw(im).polygon([(x + rr * np.cos(w_ + 9 * k), y + rr * np.sin(w_ + 9 * k)) for w_ in np.arange(0, 6.2, 1.25)], fill=(74, 48, 74), outline=(30, 16, 34)), img.__setitem__(slice(None), np.array(im))))(Image.fromarray(img))
    for i_, (a, b) in enumerate(((.05, 1.3), (.5, 1.5), (1.35, 1.2))): img = dust(img, View(0, 14, 1.), T, 12, (q - a) / b, 20 + i_, 22, 190, 34)
    for a, b, c, f in np.random.default_rng(31).uniform(0, 1, (9, 4)):   # and some of it flies right past us
        k = q - RISE - .08 * f; x, y, rr = 40 + 400 * a + (a - .5) * 700 * k, 286 - (330 + 260 * b) * k + 520 * k * k, (8 + 10 * c) * (1 + 1.2 * k)
        if 0 < k < .62 and y < 330: im = Image.fromarray(img); ImageDraw.Draw(im).polygon([(x + rr * np.cos(w_ + 7 * k) * (1 - .22 * (i_ % 2)), y + rr * np.sin(w_ + 7 * k)) for i_, w_ in enumerate(np.arange(0, 6.2, .9))], fill=(30, 16, 34)); img = np.array(im)
    q > RISE + .25 and TOP.append(lambda g_: nameplate(g_, q))
    return motes(img, T, 0)
def nameplate(img, q):   # his name
    k = ease((q - RISE - .25) / .16); im = Image.fromarray(img); g = ImageDraw.Draw(im); g.fontmode = '1'; w = 190 * k; g.rectangle([240 - w, 226, 240 + w, 264], fill=(14, 8, 18)); g.line([(240 - w, 226), (240 + w, 226)], fill=(214, 150, 60)); g.line([(240 - w, 264), (240 + w, 264)], fill=(214, 150, 60)); f_ = fnt(16, font='PressStart2P-Regular.ttf'); n_ = 'THE GATEKEEPER'
    if k > .95: g.text((240 - round(g.textlength(n_, f_) / 2), 232), n_, fill=(246, 226, 180), font=f_); g.rectangle([80, 254, 400, 259], fill=(60, 16, 24)); g.rectangle([80, 254, 80 + 320 * ease((q - RISE - .4) / .4), 259], fill=(214, 60, 44))
    return np.array(im)
HIT = 1.04; PULL = .52   # he pulls it back, holds it, and everything loose in the pass runs into it
def povfist(u, q, T):   # the same fist, from behind the shield
    hit = q - HIT; k = np.exp(-max(0, hit) * 7) * (hit >= 0); jx, jy = 0., 12 * k; g_ = ease(q / .7); shake(10 * k + 2.4 * g_ * (hit < 0)); push = 10 * ease(max(0, hit) / .3); V_ = View(60 + jx / 3, 16 + jy / 3, 2. - .012 * push); img = boulders(field(V_.cx, V_.cy, V_.s, T), V_); L = Layer(); s = .98 + .10 * ease(q / HIT); giant_front(L, 262 + jx, 240 + jy, s, 1., 10 * ease(q / HIT), ((-88, 60), (60, 60)), (1, 0)); img = lay(img, L, LITE(.95), 238)
    e = ease(q / PULL); w0 = PULL + .20; z = np.clip((q - w0) / (HIT - w0), 0, 1) ** 2.6; back_f = np.array((372 + 26 * e, 96 - 44 * e)) + (1.5 * g_ * np.sin(T * 60) * (z == 0), 0); p = back_f * (1 - z) + np.array((250., 128.)) * z + (jx, jy); fs = .92 + 4.5 * z; sh0 = np.array((262 + 70 * s + jx, 240 - 168 * s + jy))
    A_ = Layer(); n = Pen(A_, 0, 0, 1., 1, (-.5, -.8)); a, b = (sh0[0], -sh0[1]), (p[0], -p[1]); mid = ((a[0] + b[0]) / 2 + 26 * (1 - z), (a[1] + b[1]) / 2 - 18 * (1 - z)); n.paint(n.limb([a, mid, b], (13 * s, 13 + 6 * z, 17 + 40 * z)), 'h_stone', .44, 12, .26); fist_(Pen(A_, *p, float(fs), 1, (-.5, -.8)), .50); outline(A_); img = lay(img, A_, LITE(1.), None)
    if hit < 0: img = gather(img, *p, T, g_ * (1 - .6 * z), 170, ((255, 214, 130), (255, 140, 50), (150, 110, 96)), 4)
    if .1 < z < 1: img = lines(img, *p, T, .5 + z, 60 + 90 * z)
    r = ease((q - HIT + .22) / .16); w = .9 * np.sin(T * 40) * (hit > 0) * (1 - push / 14); L = Layer(); shield_in(L, 236 + jx * 1.3 + w, 150 + 250 * (1 - r) + 14 * k + 3 * np.sin(T * 2), 1.16 + .10 * k)
    if r > .01:
        if hit >= 0: img = bloom(img, 238, 140, 190, (255, 206, 130), .8 * k)
        img = rim(put(img, L, np.clip(.66 + .30 * k + .10 * (XX / W), .4, 1.1)), seen(L), .7)
    if hit >= 0:   # what gets past the rim: grit and dust, straight at us
        for a, b, c in np.random.default_rng(2).uniform(0, 1, (30, 3)): d_ = 140 + 330 * hit * (1 + b); x, y = 238 + d_ * np.cos(a * 6.283) * 1.1, 146 + d_ * np.sin(a * 6.283) + 160 * hit * hit; rr = 1.5 + 5 * c + 9 * hit * c; im = Image.fromarray(img); ImageDraw.Draw(im).polygon([(x + rr * np.cos(w_ + 11 * hit * b) * (1 - .3 * (i_ % 2)), y + rr * np.sin(w_ + 11 * hit * b)) for i_, w_ in enumerate(np.arange(0, 6.2, 1.25))], fill=(74, 58, 82) if c < .7 else (150, 104, 104), outline=(30, 16, 34)); img = np.array(im)
    return strike(img) if 0 <= hit < 1.5 / 30 else motes(img, T)
GL, END = .36, .74
def arrowcam(u, q, T):   # behind the arrow: it goes wrong, meets a shield, and is right
    a = np.clip(q / GL, 0, 1); b = np.clip((q - GL) / (END - GL), 0, 1); k = np.exp(-max(0, q - GL) * 9) * (q >= GL); shake(5 * k); w = 1.4 * np.sin(T * 47); gs = .40 + .22 * a + 3.4 * b ** 2.2; hx, hy = 250 * (1 - b) + 240 * b, (118 - 14 * a) * (1 - b) + 132 * b + 12 * k; gy = hy + 134 * gs
    img = field(20 + 10 * a, (gy - GY) / (1 + gs) * (1 - b) + 46 * b, 1 + gs, T); L = Layer(); giant_front(L, hx, gy, gs, 1. + .25 * b, 0, ((-92, 70), (92, 70)), heart=1); img = lay(img, L, LITE(.98), gy); img = bloom(img, hx, hy, 30 + 90 * b, (255, 90, 50), .5)
    ds = .62 + 1.75 * a ** 2 + 5 * b
    if b < .35: L = Layer(); x, d, p = pose(DAIN, 4.92); p = dict(p, eye=1, mood='cold', wind=.4, behind=cape('jean', 36)); fig(L, 232 - 18 * a - 420 * b, 206 + 74 * a + 300 * b, ds, 'kaen', p, 1); img = lay(img, L, LITE(), 206 + 74 * a + 300 * b)
    img = lines(img, hx, hy, T, .5 + .8 * b, 110)
    ang = np.array((44 - 60 * a, 118 - 6 * a)) if q < GL else np.array((6 + 26 * np.exp(-(q - GL) * 6) * np.cos((q - GL) * 60), 104.)); tip = np.array((hx * .55 + 118 - 14 * a, hy + 30 - 16 * b + w)); tail = tip + ang * 1.25; v = tip - tail; im = Image.fromarray(img); g = ImageDraw.Draw(im)   # the arrow: light, thick at our end
    n = np.array((-v[1], v[0])) / np.hypot(*v); P_ = lambda f_, o: tuple(tail + v * f_ + n * o); g.polygon([P_(0, -7), P_(.9, -2), P_(.9, 2), P_(0, 7)], fill=(255, 214, 130)); g.polygon([P_(0, -3), P_(.92, -1), P_(.92, 1), P_(0, 3)], fill=(255, 252, 226)); g.polygon([P_(1.06, 0), P_(.86, -7), P_(.90, 0), P_(.86, 7)], fill=(255, 252, 226))
    for o in (-1, 1): g.polygon([P_(.05, 5 * o), P_(-.02, 30 * o), P_(.24, 26 * o), P_(.42, 4 * o)], fill=(246, 226, 180), outline=(120, 74, 60))
    img = bloom(np.array(im), *tip, 34, (255, 226, 150), .6)
    if 0 <= q - GL < .12: img = spark(bloom(img, *tip, 110, (255, 240, 200), .7), *tip, T, 40)
    if q >= END: img = bloom(img, hx, hy, 260, (255, 236, 190), .9)
    return img
CUTS = [('pinned', 1.65, pinned), ('smile', 1.15, smile), ('closing', 1.75, closing), ('eyes', 1.1, eyes), ('lid', 4.75, lid), ('title', 1.35, title), ('travel', 2.6, travel), ('boss', 2.75, boss)] + [(f's{i}', r[0], song_look(piece(r, ('aldric',) if i in (2, 4) else ()))) for i, r in enumerate(SONG)] + [('back', 1.0, back_), ('t0', TRUE[0][0], piece(TRUE[0])), ('fist', 1.40, povfist), ('t1', TRUE[1][0], piece(TRUE[1])), ('t2', TRUE[2][0], piece(TRUE[2])), ('t3', TRUE[3][0], piece(TRUE[3], ('seris',))), ('arrow', .80, arrowcam), ('t4', TRUE[4][0], piece(TRUE[4])), ('cheer', 1.50, cheer), ('dead', 1.1, deadpan), ('turns', 1.5, turns)]
from reveal import REVEAL; from finish import FINALE, gather; CUTS += REVEAL[:-1] + FINALE + REVEAL[-1:]   # the broom, what it hides, and the hand that ends it
SHOTS = [c[1:] for c in CUTS]; NAME = {c[0]: i for i, c in enumerate(CUTS)}; _t = np.cumsum([0] + [q[0] for q in SHOTS]); LEN = float(_t[-1]); st = lambda n: float(_t[NAME[n]])
def real(R, t): return next(a[0] + (b[0] - a[0]) * (t - a[1]) / max(1e-6, b[1] - a[1]) for a, b in zip(R[1], R[1][1:]) if a[1] <= t <= b[1] and b[1] > a[1])   # when in the shot a moment of the fight is seen
real_ = lambda R, n, t: st(n) + real(R, t)
VO = os.path.dirname(os.path.abspath(__file__)) + '/voice'; LINE = json.load(open(f'{VO}/../lines.json')); DUR_, WORD = (json.load(open(f'{VO}/{n}.json')) for n in ('dur', 'word')); SAY = [(.35, 0), (st('eyes') + .75, 1), (st('travel') + .45, 9), (st('s0') + .35, 2), (st('s1') + .15, 3), (st('s3') + .15, 4), (st('s5') + .15, 5), (st('back') + .30, 6), (st('cheer') + .05, 7), (st('dead') + .20, 8), (st('knock') + .75, 10)]
CALLS = [(real_(TRUE[1], 't1', 1.17) - WORD[11], 11, (255, 224, 120), (150, 40, 24)), (real_(TRUE[2], 't2', 2.845) - WORD[12], 12, (255, 170, 90), (120, 20, 50)), (st('t3') + .04, 13, (190, 240, 170), (20, 60, 44)), (st('drive') - WORD[14], 14, (214, 232, 255), (30, 50, 120))]; SPOKEN = SAY + [c[:2] for c in CALLS]   # they call their blows by name: (when, line, colour, its shadow). The last word lands on the blow
def card(img, T):   # the name slams in, big, and stands
    for t, i, c, c2 in CALLS:
        q = T - t; hold_ = 1.0 if i != 14 else st('drive') - t
        if 0 <= q < hold_:
            f = fnt(32, font='PressStart2P-Regular.ttf'); s = LINE[i]['text']; k = 1 + 1.6 * max(0., 1 - q / .10); m = Image.new('L', (W, 48)); d = ImageDraw.Draw(m); d.fontmode = '1'; w = d.textlength(s, f, features=['-liga']); d.text(((W - w) / 2, 8), s, fill=255, font=f, features=['-liga']); a = np.asarray(m.resize((int(W * k), int(48 * k)), 0).crop((int(W * (k - 1) / 2), int(48 * (k - 1) / 2), int(W * (k - 1) / 2) + W, int(48 * (k - 1) / 2) + 48))) > 128
            y0 = 214; b = np.zeros((H, W), bool); b[y0:y0 + 48] = a; wide = b.copy()
            for x_, y_ in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)): wide |= np.roll(np.roll(b, x_, 1), y_, 0)
            low_ = np.roll(np.roll(wide, 3, 0), 3, 1); live = BAYER < (hold_ - q) / .18; bar = (np.abs(YY - (y0 + 24)) < 21 * min(1, q / .06)) & (XX > 240 - w / 2 - 34 + (YY - y0) * .5) & (XX < 240 + w / 2 + 18 + (YY - y0) * .5) & (BAYER < .72); img = img.copy()
            for g, col in ((bar, (8, 6, 16)), (low_, c2), (wide, (12, 8, 18)), (b, c), (b & (YY < y0 + 20), tuple(min(255, v + 40) for v in c))): img[g & live] = col
            sh_ = int(np.clip((q - .12) * 1500, -80, 700)); img[b & (np.abs(XX - YY * .6 - sh_) < 7) & live] = (255, 255, 255)
    return img
INKS = dict(F2.INKS, gao=(255, 226, 150), dain=(150, 200, 255), aldric=(255, 224, 120))
def mouth(i, T): w = wave.open(f'{VO}/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); sr = w.getframerate(); t = T - dict((b, a_) for a_, b in SPOKEN)[i]; q = a[max(0, int((t - .03) * sr)):max(1, int((t + .05) * sr))]; return 0 if t < 0 or not len(q) else int(q.mean() > .10 * a.max()) + int(q.mean() > .24 * a.max())
def frame(T): reset(); CLOCK[0] = T; i = min(len(SHOTS) - 1, int(np.searchsorted(_t, T + 1e-6, 'right') - 1)); q = T - _t[i]; return SHOTS[i][1](float(np.clip(q / SHOTS[i][0], 0, 1)), q, T)
F2.SAY, F2.LINE, F2.DUR_, F2.INKS, F2.LEN, F2.MARK = SAY, LINE, DUR_, INKS, 1e9, ''
def final(T):
    img = frame(T); TOP.append(lambda g: card(g, T)); TOP.append(lambda g: F2.words(g, T, 236 if st('s0') <= T < st('back') else 246)); k = np.clip((LEN - T) / .4, 0, 1); img = shoot(img, T); return img if k == 1 else (img * k).astype(np.uint8)   # inside the gold frame of the song
def check():
    bad = []; g = lambda t: gpose(t); sx = lambda t: (lambda x, d, p: np.array((x + d * F2.grip(p)[0], F2.grip(p)[1])))(*pose(DAIN, t))
    for t in (.80, .9, 1.0, 1.1): f = np.array((GX + g(t)['near'][0], g(t)['near'][1])); e = np.hypot(*(f - sx(t))) - 27 - 19; abs(e) > 9 and bad.append(('fist and shield', t, round(float(e), 1)))
    for t in (2.87, 2.95, 3.1): f = GX + g(t)['foot'][0], g(t)['foot'][1]; e = f[1] - sx(t)[1] - 19; (abs(e) > 7 or not f[0] - 26 < sx(t)[0] < f[0] + 22) and bad.append(('foot and shield', t, round(float(e), 1), f[0], sx(t)[0]))
    e = np.hypot(*(sx(4.95) - (56, 99))) - 19; abs(e) > 5 and bad.append(('arrow and shield', round(float(e), 1)))
    L = Layer(); e = np.array(giant(L, GX, GY, 1., **gpose(5.06))[2]); e = np.hypot(e[0] - EYE[0], GY - e[1] - EYE[1]); e > 8 and bad.append(('arrow and core', round(float(e), 1), ))
    for n, keys in (('aldric', ALD), ('dain', DAIN), ('seris', SER), ('voss', VOS)):
        for t in np.arange(0, 7, .04):
            x, d, p = pose(keys, t)
            for q in ('nf', 'ff'): r = np.hypot(p[q][0], p['hip'][1] - p[q][1] - 3.5); r > 51 and bad.append((n, 'leg too short', round(t, 2), q, round(float(r), 1)))
    for R, n in ((SONG[0], 'fist'), (SONG[2], 'fire'), (SONG[4], 'eye')):   # Dain must not be in the song
        for q in np.arange(0, R[0], .1): t = float(np.interp(q, *zip(*R[1]))); u = ease(q / R[0]); cy, s = (k[0] + (k[1] - k[0]) * u for k in (R[3], R[4])); top = max(sx(t)[1] + 19, pose(DAIN, t)[2]['hip'][1] + 66); GY - (top - cy) * s < H - 1 and bad.append(('Dain in the song', n, round(t, 2), round(float(GY - (top - cy) * s))))
    import finish as Z
    for t in np.arange(0, 4.4, .03):
        x, d, p = pose(Z.FIN, t)
        for q in ('nf', 'ff'): r = np.hypot(p[q][0], p['hip'][1] - p[q][1] - 3.5); r > 51 and bad.append(('finish', 'leg too short', round(t, 2), q, round(float(r), 1)))
    e = np.hypot(*(np.array(Z.fist_at(Z.HIT_)) - Z.C0)); e > 6 and bad.append(('last fist and core', round(float(e), 1)))
    print('ok' if not bad else 'FAULTS', round(LEN, 2), 's', *bad, sep='\n'); return bad
def mix(wav): import score; score.mix(wav, sys.modules[__name__])
if __name__ == '__main__':
    c, A_ = sys.argv[1], sys.argv[2:]
    if c == 'check': sys.exit(bool(check()))
    if c == 'still': Image.fromarray(final(float(A_[0]))).save(A_[1])
    if c == 'part': part(LEN, final, int(A_[0]), A_[1])
    if c == 'mix': mix(A_[0])
