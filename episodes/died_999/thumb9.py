"""The thumbnails of film 2: python3 thumb9.py out/thumb_a.jpg out/thumb_b.jpg   (A the Knight over the boy, B try 1 and try 999)"""
import sys, cv2
ARGS = sys.argv[1:]; sys.argv = ['x', 'none']
from part4 import *
import gore9
W, H = 1920, 1080; GOLDEN = ((255, 250, 210), (255, 176, 40)); ICE = ((255, 255, 255), (150, 200, 255)); DUSKY = (((255, 150, 70), .10), ((60, 14, 40), .20), ((20, 8, 40), .45))
def layer(draw): s = skia.Surface(W, H); s.getCanvas().clear(0); draw(s.getCanvas()); return s.toarray(colorType=skia.kRGBA_8888_ColorType)
def lay(o, draw, rim=None, clip=1.):   # a figure, printed like the film, and round it a rim of light so that it stands free on a phone
    a = layer(draw); al = a[..., 3:].astype(np.float32) / 255 * clip; f = brand.print_(a[..., :3].copy()).astype(np.float32)
    if rim: g = cv2.dilate(al[..., 0], np.ones((11, 11)))[..., None]; o = o * (1 - g) + np.array(rim) * g
    return o * (1 - al) + f * al
def words(o, *L): a = layer(lambda c: [PL.text(c, s, 'Bangers-Regular.ttf', z, x, y, lw=z * .17, line=(12, 8, 26), grad_=g, track=3) for s, z, x, y, g in L]).astype(np.float32); return o * (1 - a[..., 3:] / 255) + a[..., :3] * (a[..., 3:] / 255)
def glow(x, y, r, a, b): d = np.clip(np.hypot(np.arange(W)[None, :] - x, np.arange(H)[:, None] - y) / r, 0, 1)[..., None]; return (np.array(a) * (1 - d) + np.array(b) * d).astype(np.float32)
def a():
    o = glow(1020, 470, 1150, (255, 170, 60), (70, 8, 40)); LIT[0] = 3
    o = lay(o, lambda c: act(c, aim(0, 112, 6.6, 118), 'corvin', 30, -1, 1., 0, DUSKY, 0, head=14, lean=10, nh=(20, 40), fh=(12, 36), wind=.3), (255, 214, 120)); o = np.minimum(255, o + glow(1292, 486, 170, (230, 90, 20), (0, 0, 0)))   # the slit burns
    o = lay(o, lambda c: act(c, aim(0, 90, 6.2, 160), 'tobin', -24, 1, 1., 0, AN.DAY, 0, mood='oops_', look=(.9, .9), head=12, nh=(14, 52), fh=(8, 50)), (255, 250, 220))
    return words(o, ('WHY ME?', 270, 500, 262, GOLDEN))
def b():
    X = np.arange(W)[None, :, None]; Y = np.arange(H)[:, None, None]; cut = 960 + (540 - Y) * .16 - X; left = np.clip(cut, 0, 1).astype(np.float32)
    o = glow(480, 440, 950, (130, 180, 245), (14, 20, 60)) * left + glow(1440, 440, 950, (255, 180, 60), (100, 14, 30)) * (1 - left)
    o = lay(o, lambda c: act(c, aim(0, 92, 5.4, 100), 'tobin', -24, 1, 1., 0, AN.DAY, 0, mood='oops_', look=(.6, .9), head=6, nh=(14, 50), fh=(8, 50)), (190, 220, 255), left); gore9.NOW.update({gore9.wear('tobin'): .3})
    o = lay(o, lambda c: act(c, aim(0, 92, 5.4, 100), 'tobin', 29, -1, 1., 0, DUSKY, 0, mood='fight', look=(.9, .2), head=-2, nh=(21, 62), fh=(13, 58), ang=74), (255, 214, 120), 1 - left); gore9.NOW.clear()
    return words(np.where(np.abs(cut) < 7, np.array((255, 244, 214.)), o), ('TRY 1', 210, 400, 1050, ICE), ('TRY 999', 210, 1440, 1050, GOLDEN))
if __name__ == '__main__':
    for fn, k in zip(ARGS, (a, b)): cv2.imwrite(fn, cv2.resize(np.clip(k(), 0, 255).astype(np.uint8)[..., ::-1], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 94])
