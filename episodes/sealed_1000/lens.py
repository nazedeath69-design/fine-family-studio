# The camera, at the full 1920x1080 and not in blocks of 4: a slow move glides, a push in never crawls over the drawing, and the ground can shake and tilt the picture.
#   hold(cx, cy, s, s0): draw the shot at the steady size s0 on whole pixels, and keep the rest for the lens.   shake(a): a = how hard, in drawing pixels.   TOP: what stays still in front of the picture (letters, the gold frame)
#   shoot(img, T) -> 1080p.   FPS = 60: twice as many pictures, so a move is a line and not a row of steps
import numpy as np, subprocess
from PIL import Image
from sets import W, H, GY
FPS, K = 60, 4; CAM = {}; TOP = []; KEY = np.array((255, 0, 255), np.uint8)
def reset(): CAM.clear(); CAM.update(x=0., y=0., z=1., a=0., float_=1., split=0.); TOP.clear()
def hold(cx, cy, s, s0=None):
    s0 = float(s0 or s); X, Y = round(cx * s0) / s0, round(cy * s0) / s0; CAM.update(x=(cx - X) * s0, y=(cy - Y) * s0, z=float(s) / s0); return X, Y, s0
def shake(a): CAM['a'] = max(CAM['a'], float(a))
def pulse(q, t0, a, fall=5., rise=.04): return 0. if q < t0 - rise else a * (q - t0 + rise) / rise if q < t0 else a * float(np.exp(-(q - t0) * fall))   # one blow
def shoot(img, T):
    big = np.repeat(np.repeat(img, K, 0), K, 1); a, f = CAM['a'], CAM['float_']
    if f or a or CAM['z'] != 1 or CAM['x'] or CAM['y']:
        w = lambda *q: sum(k * np.sin(T * v + o) for k, v, o in q); r = f * .0011 * np.sin(T * .8) + a * .0021 * w((.7, 61, 1.), (.5, 39, 0)); dx = f * .9 * np.sin(T * .9 + .5) + a * w((.62, 71, 0), (.42, 47, 2.)); dy = f * .55 * np.sin(T * 1.25) + a * w((.70, 58, 1.), (.40, 83, .5))   # a hand that breathes, and the ground that does not hold still
        z = 1.011 * (1 + a * .0115); c, s = np.cos(r), np.sin(r); g = GY; Z = CAM['z']   # z: just enough closer that no edge ever shows
        # drawing point p -> Z about (240, GY) after the leftover shift -> z, turn and shake about the middle
        ix = lambda X, Y: (((X / K - 240 - dx) * c + (Y / K - 135 - dy) * s) / z + 240, (-(X / K - 240 - dx) * s + (Y / K - 135 - dy) * c) / z + 135)
        jx = lambda X, Y: (lambda x, y: (((x - 240) / Z + 240 + CAM['x']) * K, ((y - g) / Z + g - CAM['y']) * K))(*ix(X, Y)); o, u, v = (np.array(jx(*q)) for q in ((0, 0), (1, 0), (0, 1))); M = (u[0] - o[0], v[0] - o[0], o[0], u[1] - o[1], v[1] - o[1], o[1]); big = np.asarray(Image.fromarray(big).transform((W * K, H * K), Image.AFFINE, M, Image.BILINEAR))
    if CAM['split'] > .5: n = int(CAM['split']); big = big.copy(); big[..., 0] = np.roll(big[..., 0], n, 1); big[..., 2] = np.roll(big[..., 2], -n, 1)
    if TOP:
        g = np.empty((H, W, 3), np.uint8); g[:] = KEY
        for fn in TOP: g = fn(g)
        g = np.repeat(np.repeat(g, K, 0), K, 1); big = np.where((g != KEY).any(2)[..., None], g, big)
    return big
def part(length, final, k, fn, n=4, prev=None):
    N = round(length * FPS); p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W * K}x{H * K}', '-r', str(FPS), '-i', 'pipe:0', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-threads', '1', '-preset', 'veryfast', '-crf', '17', '-g', '120', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', fn], stdin=subprocess.PIPE)
    for i in range(N * k // n, N * (k + 1) // n): p.stdin.write(final(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
