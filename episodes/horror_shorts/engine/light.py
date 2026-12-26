# Light for a finished scene, at 270x480 like everything else: normal maps, soft shadows, ambient occlusion, beams, bloom from things that shine, ACES tone mapping.
# An episode's frame() calls begin(), paints the shot, then grade(img); text comes after. Without begin() lamp() is the old painted halo.
from engine.px import *
from PIL import ImageFilter
from functools import lru_cache
_glow = _emit = None   # light in the air and light sources of this frame, linear, may be brighter than white
WARM = np.array((1., .60, .24), np.float32)
def begin(): global _glow, _emit; _glow, _emit = (np.zeros((H, W, 3), np.float32) for _ in 'ab')

def soft(m, r):   # mask or 0..1 array -> 0..1 with a blurred edge
    return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
def shadow(m, foot, span=230, r=1.5):   # sharp where the caster stands, softer the farther up the wall it falls
    if not m.any(): return np.zeros((H, W), np.float32)
    k = np.clip((foot - YY) / span, 0, 1); return soft(m, .5) * (1 - k) + soft(m, r) * k
def normals(h, k): gy, gx = np.gradient(h.astype(np.float32)); return -gx * k, -gy * k   # height -> how far the surface leans to the right and down
def facing(n, lx, ly, far=150., lo=.62, hi=1.4):   # how much more or less light than a flat surface, from a lamp in front of it at (lx, ly)
    a, b = n; x, y = (lx - XX) / far, (ly - YY) / far; return np.clip((1 + a * x + b * y) / np.sqrt(1 + a * a + b * b), lo, hi)
def body(m, r, lx, ly, a=.16):   # a painted figure seen as round: the side towards the lamp up to a brighter, the other a darker
    q = Image.fromarray(soft(m, r)).resize((W // 6, H // 6), Image.BOX).resize((W, H), Image.BICUBIC); n = normals(np.asarray(q), 2.2 * r)   # through a small copy: 256 steps of blur would leave scratches
    return 1 + (np.clip(facing(n, lx, ly, 150., 0, 2), 1 - a, 1 + a) - 1) * (m > 0)
# materials as in PBR: how rough (0 mirror .. 1 chalk), how much they give back at all, metal or not (metal tints its highlight with its own colour)
MAT = dict(metal=(.34, .60, 1), road=(.60, .10, 0), wood2=(.80, .06, 0), leaf=(.42, .10, 0), grass=(.6, .05, 0), red=(.46, .13, 0), skin=(.44, .10, 0), jean=(.88, .04, 0), white=(.82, .04, 0), paper=(.7, .05, 0), glow=(.25, .3, 1), roof=(.5, .2, 0), eye=(.2, .3, 0))
ROUGH, SPEC, METAL = np.full(len(MATS) + 1, .9, np.float32), np.full(len(MATS) + 1, .04, np.float32), np.zeros(len(MATS) + 1, np.float32)
for _k, (_a, _b, _c) in MAT.items(): ROUGH[MATS[_k]], SPEC[MATS[_k]], METAL[MATS[_k]] = _a, _b, _c
def shine(n, lx, ly, rough, spec, far=150.):   # GGX highlight of a lamp on a surface in front of us, 0..; n from normals()
    x, y = (lx - XX) / far, (ly - YY) / far; q = np.sqrt(x * x + y * y + 1); hx, hy, hz = x / q, y / q, 1 / q + 1; hl = np.sqrt(hx * hx + hy * hy + hz * hz); nl = np.sqrt(1 + n[0] ** 2 + n[1] ** 2)
    c = np.clip((n[0] * hx + n[1] * hy + hz) / (nl * hl), 0, 1); a2 = np.maximum(rough, .08) ** 4; d = a2 / (np.pi * (c * c * (a2 - 1) + 1) ** 2); f = spec + (1 - spec) * (1 - np.clip(hz / hl, 0, 1)) ** 5; return np.minimum(d * f * .25, 4.)
def gloss(m, s, r, lx, ly):   # extra painted light on a figure: a soft shine where cloth, skin, metal and leather face the lamp; stays inside his own colours
    q = Image.fromarray(soft(m > 0, r)).resize((W // 6, H // 6), Image.BOX).resize((W, H), Image.BICUBIC); a, b = normals(np.asarray(q), 2.6 * r); c, d = normals(s, .9); return np.clip(shine((a + c, b + d), lx, ly, ROUGH[m], SPEC[m]) * 1.6, 0, .14) * (m > 0)
def contact(img, x, y, rx, ry, a=.62):   # the dark where soles meet the ground, in dithered steps
    d = np.clip(1.25 - np.hypot((XX - x) / rx, (YY - y) / ry), 0, 1) ** .8; d = np.floor(d * 5 + BAYER * .9) / 5; return (img * (1 - a * np.minimum(d, 1))[..., None]).astype(np.uint8)

def beam(x, y, a, t=0., spread=.42, ln=210., block=None, end=350.):   # the cone of light under a lamp, down to the ground; dust drifts through it; block 0..1 = where a shadow cuts it
    d = np.maximum(YY - y, 0); w = 10 + spread * d; u = np.abs(XX - x) / w; k = (np.clip((1.08 - u) / .30, 0, 1) * .75 + .5 * np.exp(-(u * 1.6) ** 2)) * np.exp(-d / ln) * (YY >= y) * np.clip((end - YY) / 40, 0, 1)
    k = k * (.80 + .20 * np.sin(XX * .045 + YY * .02 - t * .5) * np.sin(YY * .05 + t * .35)); return k * a if block is None else k * a * (1 - .95 * block)
def mirror(img, y0, wet, squeeze=1.7, a=.55):   # puddles: rows below y0 give back the picture above, duller and squeezed; wet 0..1
    y = np.arange(H); src = np.clip(np.round(y0 - (y - y0) * squeeze), 0, H - 1).astype(int); k = (wet * a * (y[:, None] > y0))[..., None]; return to_srgb(to_lin(img) * (1 - .6 * k) + to_lin(img[src]) * k)
def steps(v, n=9): return np.floor(np.sqrt(np.maximum(v, 0)) * n + BAYER * .95) ** 2 / n ** 2   # light in the air comes in dithered bands, like the rest of the picture
HAZE = np.array((1., .74, .44), np.float32)   # the same light in cold air, or it looks brown before the blue trees
def air(img, v, col=HAZE): return to_srgb(to_lin(img) + steps(v)[..., None] * col)       # straight onto a picture somebody will stand in front of
def lamp(img, x, y, r, a, half=0, t=0., block=None, cone=.16, h=3, end=350.):   # a lamp in the picture: it shines (half = its half width), its beam hangs below it
    if _glow is None: return bloom(img, x, y, r, (255, 190, 96), a)
    if a > .01:
        x0, x1 = max(0, x - half), min(W, x + half); _emit[max(0, y - h // 2):max(0, y + h - h // 2), x0:max(x0, x1)] += WARM * 7 * a
        if cone: _glow[:] += steps(beam(x, y, cone * a, t, block=block, end=end))[..., None] * HAZE
    return img

_LIN = np.where(np.arange(256) / 255 <= .04045, np.arange(256) / 255 / 12.92, ((np.arange(256) / 255 + .055) / 1.055) ** 2.4).astype(np.float32)
def to_lin(img): return _LIN[img]
def to_srgb(x): x = np.clip(x, 0, 1); return (np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055) * 255 + .5).astype(np.uint8)
def aces(x): return x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14)   # Narkowicz' fit of the ACES film curve
EXPOSURE, TOE = 1.0, (.004, .055)   # TOE: below it the night keeps its painted colours, or the forest would go black on a phone
BLOOM = ((2.2, .10), (8, .22), (24, .55))   # (radius, how much of the light goes there)
@lru_cache(1)
def _kernel(): y, x = np.fft.fftfreq(2 * H, 1 / (2 * H))[:, None], np.fft.fftfreq(2 * W, 1 / (2 * W))[None]; return np.fft.rfft2(sum(w * np.exp(-(x * x + y * y) / (2 * r * r)) / (2 * np.pi * r * r) for r, w in BLOOM))
def grade(img):
    global _glow, _emit
    x = to_lin(img) + _glow
    if _emit.any():   # bloom: only what shines by itself, never a white scarf
        b = np.fft.irfft2(np.fft.rfft2(_emit[..., 0], (2 * H, 2 * W)) * _kernel(), (2 * H, 2 * W))[:H, :W]; x += _emit + steps(b)[..., None] * WARM
    _glow = _emit = None
    k = np.clip((x.max(2, keepdims=True) - TOE[0]) / (TOE[1] - TOE[0]), 0, 1); k = k * k * (3 - 2 * k); y = x @ np.array((.2126, .7152, .0722), np.float32); y = y[..., None] + 1e-6; e = x * EXPOSURE; keep = x * aces(y * EXPOSURE) / y; return to_srgb(x * (1 - k) + (.72 * keep + .28 * aces(e)) * k)   # mostly on brightness: channel by channel alone it turns his skin yellow

if __name__ == '__main__':   # python3 -m engine.light : what must stay true
    n = to_srgb(aces(np.linspace(0, 8, 500, dtype=np.float32))); assert (np.diff(n.astype(int)) >= 0).all() and n[-1] > 250
    g = np.stack([np.linspace(0, 255, W).astype(np.uint8)] * H)[..., None].repeat(3, 2); begin(); o = grade(g); assert (np.diff(o[0, :, 0].astype(int)) >= -1).all() and abs(int(o[0, 20, 0]) - int(g[0, 20, 0])) < 4, o[0, ::20, 0]; print('ok', g[0, ::27, 0], o[0, ::27, 0])
