import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../08_umbrella', '../07_quiet', '../06_pole_41', '../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]
from engine.px import *
# All shots of Whistler Part 3: a dry road, empty cars, headlights, a town with black windows. The Whistler is only ever a shadow on the road.
import road as R, face as F, shadow as S, wall as A, woods as G
from functools import lru_cache
from face import go, breath
from road import Cam, C0
FO = R.FO
# shares of T
ON = .10                   # lights: the headlights go on
BELT = .52                 # inside: the belt pulls tight around nobody
WAIT = .45                 # waiting: the hat, at the far end of his shadow
TOUCH = .42                # switch: the long fingers are on it
OFF = .28                  # off: everything goes dark
BRUSH = .55                # town: the last window is painted over
BACK = .62                 # know: two lights in the black glass
# ---------------------------------------------------------------- light and cars
def beams(cam, cars):   # headlights that shine towards us: cars = [(x, z, strength)]
    X, Z = R.ground(*cam.key()); o = np.zeros((H, W), np.float32)
    for x, z, a in cars:
        for sd in (-.55, .55): d = z - Z; w = .30 + .30 * np.maximum(d, 0); o = np.maximum(o, a * np.where(d > 0, np.clip(1.25 - (np.abs(X - x - sd) / w) ** 2, 0, 1) / (1 + .10 * np.maximum(d, 0)), 0))
    return o
def road(t, cam=C0, light=None, shade=None, back=0., far=None):   # light: how bright each point of the road is; back: headlights behind us shine down the road
    X, Z = R.ground(*cam.key()); lit = np.zeros((H, W), np.float32) if light is None else light.copy()
    if back: lit = np.maximum(lit, back * np.clip(1.3 - (np.abs(X) / (1.5 + .16 * Z)) ** 2, 0, 1) / (1 + .035 * Z))
    o, _ = R.base(*cam.key()); g = YY > cam.hor + 1; L = np.where(shade, .06, lit) if shade is not None else lit; L = np.floor(np.clip(L, 0, 1) * 9 + (BAYER - .5) * .9) / 9
    q = o * (.13 + 1.12 * L)[..., None] * np.array((1.06, 1.0, .84)) + np.array((5, 9, 17)); h = np.exp(-np.maximum(Z - 14, 0) / 16)[..., None]; q = q * h + np.array((20, 34, 50)) * (1 - h) * .8
    img = R._sky(int(t * 6), cam.hor).astype(np.float32); img *= .62 + .5 * back * np.clip(1.15 - np.abs(YY - cam.hor) / 170, 0, 1)[..., None] * np.clip(1.2 - np.abs(XX - 135) / 150, .2, 1)[..., None]; img[g] = q[g]; return np.clip(img, 0, 255).astype(np.uint8)
PAINT = [((16, 24, 34), (30, 50, 60), (44, 78, 88), (74, 116, 120)), ((24, 18, 28), (52, 34, 44), (84, 50, 56), (124, 82, 78)), ((20, 22, 26), (42, 46, 54), (66, 74, 84), (104, 114, 122)), ((28, 24, 20), (58, 50, 36), (92, 82, 56), (134, 122, 86))]
@lru_cache(300)
def _car(s, kind):   # an old saloon from the front, s px a metre -> picture, mask; its ground point is at the bottom, in the middle
    w, h = max(8, int(1.9 * s)), max(6, int(1.5 * s)); k = max(1, int(np.ceil(120 / s))); u = s * k / 100; im = Image.new('RGBA', (w * k, h * k)); d = ImageDraw.Draw(im); X = lambda v: w * k / 2 + v * u; Y = lambda v: h * k - v * u; P = lambda c, *p: d.polygon([(X(a), Y(b)) for a, b in p], fill=c + (255,)); B = lambda c, a, b, e, f: d.rectangle([X(a), Y(f), X(e), Y(b)], fill=c + (255,)); a0, a1, a2, a3 = PAINT[kind]
    for q in (-1, 1): B((8, 10, 14), min(q * 74, q * 52), 0, max(q * 74, q * 52), 30)
    P(a2, (-56, 88), (56, 88), (48, 138), (-48, 138)); P((14, 22, 32), (-50, 90), (50, 90), (43, 132), (-43, 132)); P((24, 38, 52), (-20, 90), (4, 90), (14, 132), (-6, 132)); B(a3, -46, 136, 46, 139)
    P(a1, (-84, 28), (84, 28), (84, 78), (70, 91), (-70, 91), (-84, 78)); P(a2, (-76, 80), (76, 80), (66, 91), (-66, 91)); B(a3, -66, 89, 66, 91); P(a0, (-84, 28), (84, 28), (84, 40), (-84, 40)); B((18, 20, 26), -38, 50, 38, 72)
    for i in range(5): B((92, 100, 108), -37, 52 + 4 * i, 37, 53 + 4 * i)
    B((136, 144, 150), -88, 32, 88, 41); B((84, 92, 100), -88, 32, 88, 34); B((196, 190, 164), -20, 24, 20, 33)
    for q in (-1, 1): d.ellipse([X(q * 58 - 14), Y(76), X(q * 58 + 14), Y(48)], fill=(128, 136, 142, 255)); d.ellipse([X(q * 58 - 11), Y(73), X(q * 58 + 11), Y(51)], fill=(58, 68, 78, 255))
    q = np.array(im.resize((w, h), Image.BOX)); return q[..., :3], q[..., 3] > 120
def car(img, x, z, cam=C0, on=0., kind=0, dim=.5, t=0.):   # facing us
    s = FO / z; c, m = _car(round(s), kind); sx, sy = cam.at(x, z); h, w = m.shape; x0, y0 = int(sx - w / 2), int(sy - h); img = img.copy(); yy, xx = np.nonzero(m); k = (yy + y0 >= 0) & (yy + y0 < H) & (xx + x0 >= 0) & (xx + x0 < W); yy, xx = yy[k], xx[k]; img[yy + y0, xx + x0] = np.clip(c[yy, xx] * (dim + .25 * on), 0, 255).astype(np.uint8)
    if on > .02:
        for q in (-.58, .58):
            lx, ly = sx + q * s, sy - .62 * s; r = .12 * s; e = np.hypot(XX - lx, YY - ly) < max(1., r); img[e] = (img[e] * (1 - on) + np.array((255, 250, 226)) * on).astype(np.uint8); img = bloom(img, int(lx), int(ly), int(.95 * s + 14), (255, 232, 170), min(.95, .85 * on)); ray = np.exp(-((YY - ly) / max(1., .035 * s)) ** 2) * np.clip(1 - np.abs(XX - lx) / (1.5 * s + 20), 0, 1) * on; img = np.clip(img + (np.floor(ray * 5 + BAYER * .8) / 5 * .55)[..., None] * np.array((255, 226, 160)), 0, 255).astype(np.uint8)
    return img
def flare(u, a, d=.05): k = np.clip((u - a) / d, 0, 1); return float(k * (.55 + .45 * np.clip((u - a - d) / d, 0, 1)))   # a cold lamp catches, then is full on
def leaf(img, t, n=9, seed=4, a=1.):   # dry leaves over the road
    r = np.random.default_rng(seed); img = img.copy()
    for i in range(n): z = r.uniform(2.2, 9); v = r.uniform(.5, 1.3); x = ((r.uniform(0, 8) + v * t) % 8) - 4; q = abs(np.sin(t * 2.2 * v + i)) * .35; sx, sy = C0.at(x, z, q); w = max(1, int(9 / z)); y, x = int(sy), int(sx); img[max(0, y):max(0, y + max(1, w // 2)), max(0, x):max(0, x + w)] = np.array((168, 96, 44)) * a * (.6 + .4 * r.random())
    return img
def back_(img, t, z=1.3, x=196, dim=.8, drop=0, rim=1.): out, m = R.self_(img, 0., z, x, dim, drop + breath(t)); k = m & ~sh(m, 0, 1); out[k] = (np.array((60, 50, 40)) + np.array((180, 150, 100)) * rim * .8).astype(np.uint8); return np.where(m[..., None], out, img)   # self_ adds rain drops: not here
if __name__ == '__main__':   # python3 car.py <out.png> name,name,...  one row a shot
    import time, shots as Q; o = []
    for s in sys.argv[2].split(','): a = time.time(); o.append(np.hstack([getattr(Q, s)(q * 3, 3.) for q in (.02, .3, .5, .65, .8, .97)])); print(s, round((time.time() - a) / 6 * 1000), 'ms')
    Image.fromarray(np.vstack(o)).save(sys.argv[1])
