"""Film 2's thumbnail: python3 thumb_hero.py key_tobin.png out.jpg   The key picture is anime (Animagine XL 4.0, OpenRAIL++); the lamps on his helmet go, our own Black Knight, sparks and the words come from our own drawing"""
import sys, cv2
KEY, OUT = sys.argv[1:3]; sys.argv = ['x', 'none']
from thumb9 import *
def sparks(o, seed, n, col, keep):   # keep = (x0, y0, x1, y1): the face stays free
    r = np.random.default_rng(seed); g = np.zeros((H, W), np.uint8)
    for x, y, l, a, t in r.uniform(0, 1, (n, 5)):
        x, y = x * W, y * H; l = 5 + 30 * l ** 3; a = -.9 + .5 * a
        if keep[0] < x < keep[2] and keep[1] < y < keep[3]: continue
        cv2.line(g, (int(x), int(y)), (int(x + l * np.cos(a)), int(y + l * np.sin(a))), 255, 2 + int(4 * t ** 3), cv2.LINE_AA)
    g = g[..., None].astype(np.float32) / 255; h = cv2.GaussianBlur(g, (0, 0), 10)[..., None]; return np.clip(o + h * np.array(col) * 1.6, 0, 255) * (1 - g) + np.array((255, 240, 200.)) * g
if __name__ == '__main__':
    k = cv2.imread(KEY)[6:762]; m = np.zeros(k.shape[:2], np.uint8); [cv2.circle(m, c, 47, 255, -1) for c in ((580, 234), (691, 222))]
    f = cv2.inpaint(k, m, 9, cv2.INPAINT_TELEA); s = cv2.GaussianBlur(f, (0, 0), 7); w = cv2.GaussianBlur(m, (0, 0), 3)[..., None] / 255.; k = f * (1 - w) + s * w
    o = cv2.resize(k.astype(np.uint8), (W, H), interpolation=cv2.INTER_LANCZOS4)[..., ::-1].astype(np.float32)
    LIT[0] = 0; a = layer(lambda c: act(c, aim(-146, 0, 1.06, 171), 'corvin', 18, -1, 1., 0, AN.DAY, 0, nh=(6, 60), fh=(12, 56), ang=-90, wind=.7)).astype(np.float32); al = a[..., 3:] / 255
    sh = cv2.GaussianBlur(cv2.ellipse(np.zeros((H, W), np.float32), (1655, 682), (150, 13), 0, 0, 360, 1., -1), (0, 0), 9)[..., None]; o *= 1 - .6 * sh   # he stands on the ground
    al = cv2.GaussianBlur(al[..., 0], (0, 0), .9)[..., None]; o = o * (1 - al) + (a[..., :3] * .5 + np.array((66, 12, 36.)) * .5) * al; o = np.clip(o + glow(1622, 191, 46, (255, 120, 30), (0, 0, 0)) * al, 0, 255)
    o = sparks(o, 4, 90, (255, 110, 30), (760, 420, 1130, 680)); o = words(o, ('TRY 999', 270, 430, 1030, GOLDEN))
    cv2.imwrite(OUT, cv2.resize(np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 95])
