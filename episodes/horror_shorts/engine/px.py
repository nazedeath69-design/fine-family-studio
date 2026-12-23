# Pixel-art engine for the horror Shorts: 270x480 logical pixels, shown x4 (1080x1920).
# A Layer stores WHAT a pixel is (material m) and how light it is painted (s 0..1), never a colour. compose() lights the layers,
# dithers and looks the colour up in the material's hand-picked 8-step ramp (night blue -> lamp warm), so a lamp going out is a relight.
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
W, H, K, FPS = 270, 480, 4, 30
PAD = 24   # layers are drawn wider than the screen by PAD on every side, so they can slide (parallax) by whole pixels
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '01_never_wait_alone', 'fonts')
_r = {  # darkest -> brightest, hue-shifted: shadows go blue, lights go warm
 'sky':   '0a1226 0e1a33 132542 193252 214262 2c5573 3d6d86 5b8c9c',
 'fog1':  '1b3a55 1f4460 244f6b 2a5a76 316680 3b738b 4a8397 6399a8',   # farthest trees
 'fog2':  '10263c 132d45 17354e 1b3e58 204863 27546f 31627b 427488',
 'fog3':  '091727 0b1c2e 0e2236 11293f 153149 1a3a53 21455e 2d566d',
 'near':  '04080f 060b14 080f1a 0a1420 0d1a28 122230 192d3c 24404c',
 'wood':  '07070f 130f19 231722 3a2028 5a2f2c 854a30 b9713a efb35c',
 'wood2': '06080f 0e121b 181b26 262630 3b3438 5b4840 8a6a4c c49a66',   # grey weathered boards
 'roof':  '050910 0a141c 10212a 183239 23474a 375f58 5d7c62 a29d6c',
 'metal': '060a12 0d1720 15262f 1f3841 2f5057 4b6d6d 7d8f7c cfc08a',
 'road':  '05070e 090d18 0e1524 151e30 212a3b 3f3b40 7a5c48 c99258',
 'grass': '04090f 08131a 0c2024 12302e 1f4538 3f6038 7e8238 cdb04c',
 'leaf':  '040a10 071319 0a1f24 0f302f 194439 35603c 6f8240 b9ad50',
 'plum':  '08070f 120d1a 1f1428 331c35 4e2742 74344a a24b50 d9785a',
 'red':   '0c0710 1d0d17 35121d 561a22 802627 b03a2c d8603a f79a58',
 'jean':  '060912 0c1220 131c31 1c2a45 293c5c 3f5470 6b7480 a89b88',
 'skin':  '100a12 26151d 45242a 6d3c37 9c5f48 c98a5f e8b67f fde0ac',
 'pale':  '0a0c14 161b26 26303c 3b4a55 586b70 81928c b3b8a0 ece4bd',   # the stranger
 'coat':  '030409 06080f 090c16 0e121f 161a29 242636 403a42 6f5c50',
 'paper': '100d14 251d22 423333 665045 8f7256 b99a6b dfc48a fdeebb',
 'white': '0c1018 1b222c 313b45 4d5a61 717d7e 9ca296 cfc9a8 fff6d4',
 'bus':   '07080f 0f1420 182033 232f45 5a2a2e 8c3a30 c2653a f2aa5a',
 'glow':  '3a2418 6b3d1e a4642a d8953c f6c25a ffe08a fff2bc fffbe8',
 'void':  '010204 020307 03050a 04070e 060a13 090f1a 0d1522 14202e',   # the thing in the trees
 'eye':   '1a0c0c 4a1410 8a2614 c84a1c f08030 ffb85a ffe0a0 fffbe8',
}
MATS = {k: i + 1 for i, k in enumerate(_r)}
RAMP = np.zeros((len(_r) + 1, 8, 3), np.uint8)
for k, v in _r.items(): RAMP[MATS[k]] = [[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in v.split()]
_b = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
BAYER = np.tile(_b, (H // 4 + 1, W // 4 + 1))[:H, :W].astype(np.float32)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

class Layer:
    """Drawing surface. All coordinates are SCREEN coordinates (0..W, 0..H); drawing may run PAD past every edge."""
    def __init__(s, w=W, h=H):
        s.m = np.zeros((h + 2 * PAD, w + 2 * PAD), np.uint8); s.s = np.zeros(s.m.shape, np.float32); s.e = np.zeros(s.m.shape, np.float32)
        s.yy, s.xx = np.mgrid[-PAD:h + PAD, -PAD:w + PAD].astype(np.float32)
    def mask(s, draw):   # draw(ImageDraw, offset) -> bool mask
        im = Image.new('L', s.m.shape[::-1]); draw(ImageDraw.Draw(im)); return np.array(im) > 0
    def poly(s, pts): return s.mask(lambda d: d.polygon([(round(x + PAD), round(y + PAD)) for x, y in pts], fill=255))
    def ell(s, cx, cy, rx, ry): return ((s.xx - cx) / rx) ** 2 + ((s.yy - cy) / ry) ** 2 <= 1
    def rect(s, x, y, w, h): return (s.xx >= x) & (s.xx < x + w) & (s.yy >= y) & (s.yy < y + h)
    def line(s, pts, w=1): return s.mask(lambda d: d.line([(round(x + PAD), round(y + PAD)) for x, y in pts], fill=255, width=w))
    def put(s, mask, mat, shade, glow=0):   # shade: number or array the size of the layer; glow>0 = lights itself (ignores the lamps)
        s.m[mask] = MATS[mat]; s.s[mask] = shade[mask] if isinstance(shade, np.ndarray) else shade
        s.e[mask] = glow[mask] if isinstance(glow, np.ndarray) else glow
    def add(s, mask, d): s.s[mask] = np.clip(s.s[mask] + (d[mask] if isinstance(d, np.ndarray) else d), 0, 1)
    def rim(s, mask, dx, dy, hi=.25, lo=-.2):   # pixel-art edge light: the edge facing (dx,dy) is lighter, the opposite edge darker
        s.add(mask & ~sh(mask, -dx, -dy), hi); s.add(mask & ~sh(mask, dx, dy), lo)
    def text(s, x, y, t, mat, shade, size=8, bold=False, font=None, glow=0):   # crisp pixel text (Silkscreen: sizes 8, 16, 24)
        im = Image.new('L', s.m.shape[::-1]); d = ImageDraw.Draw(im); d.fontmode = '1'
        d.text((x + PAD, y + PAD), t, fill=255, font=fnt(size, bold, font)); s.put(np.array(im) > 127, mat, shade, glow)
    def copy(s):
        o = Layer.__new__(Layer); o.__dict__ = dict(s.__dict__); o.m, o.s, o.e = s.m.copy(), s.s.copy(), s.e.copy(); return o

def fnt(size=8, bold=False, font=None): return ImageFont.truetype(os.path.join(FONTS, font or ('Silkscreen-Bold.ttf' if bold else 'Silkscreen-Regular.ttf')), size)
def sh(a, dx, dy):   # shift an array by whole pixels, empty where it came from outside
    o = np.zeros_like(a); h, w = a.shape[:2]
    o[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = a[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]; return o

# ---- textures: arrays of -1..1 the size of a layer; built from pixel CLUSTERS (short runs), never from single-pixel noise
def streaks(shape, seed, lo=4, hi=18, axis=1, keep=.55):   # run-length strokes: wood grain (axis 1), bark or rain marks (axis 0)
    r = np.random.default_rng(seed); h, w = shape if axis == 1 else shape[::-1]; o = np.zeros((h, w), np.float32)
    for y in range(h):
        x = -int(r.integers(0, hi))
        while x < w:
            n = int(r.integers(lo, hi)); v = 0 if r.random() < keep else r.choice([-1, -.5, .5, 1])
            o[y, max(0, x):max(0, x + n)] = v; x += n
    return o if axis == 1 else o.T
def blobs(shape, seed, size=5, oct=2):   # soft lumpy noise -1..1, for clouds, stains, moss
    r = np.random.default_rng(seed); o = np.zeros(shape, np.float32); a = 1; t = 0
    for i in range(oct):
        n = max(2, size >> i); g = Image.fromarray(r.random((shape[0] // n + 3, shape[1] // n + 3)).astype(np.float32))
        o += a * np.array(g.resize((g.width * n, g.height * n), Image.BICUBIC))[:shape[0], :shape[1]]; t += a; a *= .5
    o /= t; return np.clip((o - .5) * 3.2, -1, 1)

# ---- things
def plank(L, x, y, w, h, mat, base, seed, vert=False):   # one weathered board: grain, light top edge, dark bottom edge, end nails, a crack
    r = np.random.default_rng(seed); k = L.rect(x, y, w, h)
    g = streaks(L.m.shape, seed, axis=0 if vert else 1); L.put(k, mat, np.clip(base + .07 * g, 0, 1))
    if vert: L.add(L.rect(x, y, 1, h), .13); L.add(L.rect(x + w - 1, y, 1, h), -.22)
    else: L.add(L.rect(x, y, w, 1), .16); L.add(L.rect(x, y + h - 1, w, 1), -.24)
    for _ in range(max(1, (h if vert else w) // 45)):
        a, n = r.random(), int(r.integers(5, 14))
        L.add(L.rect(x + w // 2, y + a * (h - n), 1, n) if vert else L.rect(x + a * (w - n), y + h // 2, n, 1), -.3)
    for a in ((x + 1, y + 2), (x + w - 2, y + h - 3)): L.add(L.rect(a[0], a[1], 1, 1), -.4)
LEAF = [[(0, 0), (1, 0), (2, 1), (1, 1)], [(0, 1), (1, 0), (2, 0), (1, 1), (0, 0)], [(0, 0), (1, 1), (2, 1), (0, 1), (3, 0)], [(0, 0), (0, 1), (1, 1), (-1, 0)]]
def foliage(L, balls, mat, seed, light=(-.4, -1), base=.32, amp=.4, dens=.5):   # balls: [(cx,cy,rx,ry)] back to front; leaf clusters shaded as round clumps
    r = np.random.default_rng(seed); h, w = L.m.shape; q = np.hypot(*light)
    for cx, cy, rx, ry in balls:
        n = int(rx * ry * dens); a = r.random(n) * 6.283; d = np.sqrt(r.random(n)) * 1.05
        ux, uy = np.cos(a) * d, np.sin(a) * d
        for i in np.argsort(-(ux * light[0] + uy * light[1]) * -1):   # shadow side first, lit leaves on top
            v = base + amp * (ux[i] * light[0] + uy[i] * light[1]) / q * .8 + r.normal(0, .06); f = LEAF[r.integers(4)]; sx = r.choice([-1, 1])
            for px, py in f:
                X, Y = int(cx + ux[i] * rx + px * sx) + PAD, int(cy + uy[i] * ry + py) + PAD
                if 0 <= X < w and 0 <= Y < h: L.m[Y, X] = MATS[mat]; L.s[Y, X] = np.clip(v, .02, 1); L.e[Y, X] = 0
def conifer(L, x, base_y, h, w, mat, seed, shade=.3):   # drooping spruce with ragged branch tips
    r = np.random.default_rng(seed); y0 = base_y - h
    L.put(L.rect(x - max(1, w // 22), y0 + 4, max(2, w // 11), h), mat, shade - .12)
    y = 0.
    while y < h * .93:
        half = 1 + (w / 2) * (y / h) ** .85 * r.uniform(.65, 1.1); drop = half * .33
        for sd in (-1, 1):
            hw = half * r.uniform(.75, 1.1)
            for i in range(int(hw) + 1):
                yy = y0 + y + drop * (i / max(hw, 1)) ** 1.5; th = 1 + (1 - i / max(hw, 1)) * 2.6 + (r.random() < .4) * 2
                L.put(L.rect(round(x + sd * i), round(yy), 1, round(th) + 1), mat, float(np.clip(shade + .1 * (i / max(hw, 1)) + r.normal(0, .03), 0, 1)))
        y += max(2, h / 34) * r.uniform(.8, 1.4)
def trunk(L, x, y0, y1, w, mat, seed, shade=.3, light=-1, lean=0, roots=True):   # bark column lit from one side (light -1 left / 1 right)
    r = np.random.default_rng(seed); g = streaks(L.m.shape, seed, 3, 14, axis=0, keep=.35)
    for Y in range(int(y0), int(y1)):
        f = (Y - y0) / max(1, y1 - y0); ww = w * (1 + (.9 * max(0, f - .86) / .14 if roots else 0)) + (r.random() < .25)
        c = x + lean * (1 - f); k = L.rect(round(c - ww / 2), Y, round(ww), 1); u = (L.xx - c) / (ww / 2 + .01)
        L.put(k, mat, np.clip(shade + light * u * .16 + .07 * g, 0, 1))
def branch(L, x, y, ang, ln, w, mat, seed, shade=.25, depth=5):   # bare crooked branch, recursive; ang in degrees, 90 = up
    r = np.random.default_rng(seed)
    def go(x, y, a, ln, w, d):
        n = max(2, int(ln / 6))
        for _ in range(n):
            a += r.normal(0, 9); X, Y = x + ln / n * np.cos(np.radians(a)), y - ln / n * np.sin(np.radians(a))
            k = L.line([(x, y), (X, Y)], max(1, round(w))); L.put(k, mat, shade)
            if w >= 3: L.add(k & ~sh(k, 1, 1), .13)
            x, y = X, Y; w = max(1, w * .93)
            if d and r.random() < .42: go(x, y, a + r.choice([-1, 1]) * r.uniform(28, 62), ln * r.uniform(.35, .6), w * .55, d - 1)
        if d: go(x, y, a + r.uniform(12, 30), ln * .6, w * .7, d - 1); go(x, y, a - r.uniform(12, 30), ln * .55, w * .6, d - 1)
    go(x, y, ang, ln, w, depth)
def tufts(L, x0, x1, y, mat, seed, hmin=3, hmax=9, shade=.3, step=2):   # grass blades; y a number or f(x)
    r = np.random.default_rng(seed)
    for x in range(int(x0), int(x1), step):
        yy = y(x) if callable(y) else y; n = int(r.integers(hmin, hmax)); b = r.integers(-2, 3); v = shade + r.normal(0, .07)
        for i in range(n): L.put(L.rect(round(x + b * (i / n) ** 2 * 1.5), yy - i, 1, 1), mat, float(np.clip(v + .18 * i / n, .02, 1)))

def outline(L, mat='void', shade=.45):   # 1 px dark contour round a finished sprite (character-sheet look)
    k = L.m > 0; o = (sh(k, 1, 0) | sh(k, -1, 0) | sh(k, 0, 1) | sh(k, 0, -1)) & ~k; L.put(o, mat, shade); return L
def cached(fn):   # painted layers are slow to build and never change: keep them on disk, keyed by the source that draws them
    import inspect, hashlib, pickle
    def run(*a):
        src = open(__file__).read() + open(inspect.getsourcefile(fn)).read() + fn.__name__ + repr(a)
        f = os.path.expanduser('~/.cache/ff_px/') + hashlib.sha1(src.encode()).hexdigest()
        if os.path.exists(f): return pickle.load(open(f, 'rb'))
        o = fn(*a); os.makedirs(os.path.dirname(f), exist_ok=True); t = f'{f}.{os.getpid()}'; pickle.dump(o, open(t, 'wb')); os.replace(t, f); return o
    return run

# ---- light and output
def lamp(cx, cy, r, power=1, sx=1, sy=1, floor_y=None):   # round pool of light on the screen, 0..power
    d = np.hypot((XX - cx) / sx, (YY - cy) / sy) / r; return power * np.clip(1 - d, 0, 1) ** 1.25
def compose(parts, dither=.3, mirror=None):
    """parts: [(Layer, dx, dy, light)] back to front; light = number or HxW array multiplying the painted shade (1 = as painted).
    mirror=(y_line, y_end, mask_layer_shade, strength): wet ground, rows below y_line reflect the picture above it.  -> HxWx3 uint8"""
    m = np.zeros((H, W), np.uint8); v = np.zeros((H, W), np.float32)
    for L, dx, dy, li in parts:
        dx, dy = int(round(dx)), int(round(dy)); a = slice(PAD - dy, PAD - dy + H), slice(PAD - dx, PAD - dx + W)
        if abs(dx) >= W + PAD or abs(dy) >= H + PAD: continue   # fully off screen
        if max(abs(dx), abs(dy)) > PAD: a = slice(PAD, PAD + H), slice(PAD, PAD + W); lm, ls, le = (sh(q, dx, dy)[a] for q in (L.m, L.s, L.e))   # moved further than the spare border: a slice would run off the layer
        else: lm, ls, le = L.m[a], L.s[a], L.e[a]
        k = lm > 0
        m[k] = lm[k]; v[k] = np.maximum(ls * li, le)[k]
    if mirror:
        y0, y1, wet, st = mirror; ys = np.arange(y0, y1); src = np.clip(2 * y0 - ys - 1 - ((ys - y0) * .35).astype(int), 0, H - 1)
        rv = v[src] * st; k = (wet[y0:y1] > 0) & (rv > v[ys] + .03); m[y0:y1][k] = m[src][k]; v[y0:y1][k] = rv[k]
    i = np.clip(np.floor(v * 8 + (BAYER - .5) * dither), 0, 7).astype(np.uint8)
    return RAMP[m, i]
def bloom(img, cx, cy, r, col=(255, 200, 110), a=.5, steps=5):   # stepped halo round a light, in hard bands like hand-made pixel art
    d = np.clip(1 - np.hypot(XX - cx, YY - cy) / r, 0, 1) ** 1.6; d = np.floor(d * steps + BAYER * .9) / steps * a
    return np.clip(img + (np.array(col) - img * .4) * d[..., None], 0, 255).astype(np.uint8)
def label(img, x, y, t, col=(233, 240, 236), size=8, bold=False, n=None, shadow=(4, 10, 16)):   # HUD text drawn on the finished frame; n = characters typed so far
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = fnt(size, bold); t = t if n is None else t[:max(0, int(n))]
    for ox, oy in ((1, 0), (0, 1), (1, 1)): d.text((x + ox, y + oy), t, fill=shadow, font=f)
    d.text((x, y), t, fill=col, font=f); return np.array(im)
def up(img, k=K): return img.repeat(k, 0).repeat(k, 1)
def save(img, fn, k=2): Image.fromarray(up(img, k)).save(fn)
