"""The thumbnails of the film: python3 thumb.py out/thumb_a.jpg out/thumb_b.jpg   (A the sealing and his face, B day 1 and day 365,000)"""
import sys, numpy as np, skia, cv2
ARGS = sys.argv[1:]; sys.argv = ['x', 'none']
import opening_anime as OP, part2_anime as P2, places as PL, brand as BR
W, H = 1920, 1080; GOLDEN = ((255, 250, 210), (255, 176, 40)); ICE = ((255, 255, 255), (150, 200, 255))
def layer(draw):   # drawn alone, printed like the film, with its own outline left free
    S = skia.Surface(W, H); S.getCanvas().clear(0); draw(S.getCanvas()); a = np.asarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); al = a[..., 3:] / 255; return BR.print_(a[..., :3].astype(np.uint8)).astype(np.float32), al
def lay(o, draw, clip=1., glow=None):
    f, al = layer(draw); al = al * clip
    if glow: g = cv2.GaussianBlur(al[..., 0], (0, 0), 34)[..., None] * clip; o = o + (np.array(glow) - o) * g * .75
    return o * (1 - al) + f * al
def words(o, *L): return lay_plain(o, lambda c: [PL.text(c, s, 'Bangers-Regular.ttf', size, x, y, lw=size * .17, line=(12, 8, 26), grad_=g, track=3) for s, size, x, y, g in L])
def lay_plain(o, draw): S = skia.Surface(W, H); S.getCanvas().clear(0); draw(S.getCanvas()); a = np.asarray(S.toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); return o * (1 - a[..., 3:] / 255) + a[..., :3]   # alpha is already in the colours
BEFORE = dict(lid=.9, mouth=7, brow=1.2); AFTER = dict(lid=.55, mouth=4, brow=-1., power=1., mend=1.)
def a():
    OP.SAY = []; o = OP.final(1.25).astype(np.float32); o = cv2.warpAffine(o, np.float32([[1.06, 0, -640], [0, 1.06, -20]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    x = np.linspace(0, 1, W)[None, :, None]; o = np.clip(o * 1.15, 0, 255) * (1 - .82 * np.clip((x - .55) / .2, 0, 1)); y = np.linspace(0, 1, H)[:, None, None]; o *= 1 - .6 * np.clip((y - .72) / .2, 0, 1)
    o = lay(o, lambda c: PL.face(c, 'dain', 132, 6, 1.62, PL.DIM(.0, .18, (20, 14, 60)), (255, 200, 90), **AFTER), glow=(255, 150, 40)); return words(o, ('DAY 365,000', 232, 590, 1020, GOLDEN))
def b():
    X = np.arange(W)[None, :, None]; left = np.clip(W / 2 - X, 0, 1).astype(np.float32); d = np.hypot(X - 960, np.arange(H)[:, None, None] - 480) / 1100
    o = np.array((70, 110, 190)) * np.clip(1.05 - d, .12, 1) * left + np.array((255, 130, 30)) * np.clip(1.1 - d, .12, 1) * (1 - left)
    o = lay(o, lambda c: (PL.face(c, 'dain', 0, 6, 1.5, PL.DIM(.10, .28, (20, 40, 120)), (190, 220, 255), **BEFORE), P2.tear(c, 6, 1.5, .8, -1)), left)
    o = lay(o, lambda c: (c.translate(W, 0), c.scale(-1, 1), PL.face(c, 'dain', 0, 6, 1.5, PL.DIM(.0, .16, (60, 14, 20)), (255, 210, 110), **AFTER)), 1 - left)   # mirrored: the gold in his face is on this side
    o[:, 955:965] = (255, 236, 170); return words(o, ('DAY', 210, 265, 520, ICE), ('1', 330, 265, 820, ICE), ('DAY', 190, 1640, 510, GOLDEN), ('365,000', 150, 1642, 670, GOLDEN))
for fn, k in zip(ARGS, (a, b)): cv2.imwrite(fn, cv2.resize(np.clip(k(), 0, 255).astype(np.uint8)[..., ::-1], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 94])
