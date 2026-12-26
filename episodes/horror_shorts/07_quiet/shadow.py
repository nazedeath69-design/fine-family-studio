# The Whistler as a SHADOW, and nothing else: for all three Shorts and for the film. Silhouette only, no body.
# whistler(s, k, ...) -> (mask, x0, y0): place it with its ground point at (0, 0). He walks to the RIGHT, bent under his sack. 1 unit = s pixels; upright he would be 330 units tall.
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw
A = lambda d: np.array((np.cos(np.radians(d)), np.sin(np.radians(d))))   # degrees, 90 = up
def _limb(d, P, w):   # tapered limb with round, knobby joints
    for (p, q), a, b in zip(zip(P, P[1:]), w, w[1:]):
        p, q = np.array(p, float), np.array(q, float); v = q - p; n = np.array((-v[1], v[0])) / max(1e-6, np.hypot(*v)); d.polygon([tuple(p + n * a), tuple(q + n * b), tuple(q - n * b), tuple(p - n * a)], fill=255)
        for c, r in ((p, a), (q, b)): d.ellipse([*(c - r), *(c + r)], fill=255)
def _bend(p, q, a, b, side):   # two bones from p to q -> the joint between them
    p, q = np.array(p, float), np.array(q, float); v = q - p; D = min(np.hypot(*v), a + b - .5); e = v / max(1e-6, np.hypot(*v)); t = (a * a - b * b + D * D) / (2 * D); return p + e * t + np.array((-e[1], e[0])) * side * np.sqrt(max(0, a * a - t * t)), p + e * D
def _hand(d, w, ang, curl=0., spread=1., n=46):   # very long thin fingers. ang = where they point; curl 0 open .. 1 closed
    w = np.array(w, float); _limb(d, [w, w + A(ang) * 11], (4.6, 6)); r = w + A(ang) * 10
    for i, (o, l) in enumerate(((-52, .62), (-17, .95), (-5, 1.08), (7, 1.), (20, .82))):
        a = ang + o * spread; p = [r + A(ang + o * .7) * 3]
        for j, f in enumerate((.42, .33, .3)): p.append(p[-1] + A(a) * n * l * f); a -= curl * (62 if i else 40) * (1 if i else -1)
        _limb(d, p, (2.5, 2.3, 1.7, .5))
@lru_cache(4000)
def whistler(s, k=0., lean=34., reach=None, head=0., curl=0., still=0., sack=0., open_=1.):
    """k = stride 0..8 (one round = 150 units of way); still 0..1 brings his feet together; lean = how far his back is bent (34 walking, 100 = bent right down);
    head = degrees he lifts his face; reach = (x, y) units where his free hand is, None = hangs and swings; curl 0..1 closes that hand; sack = sway in degrees"""
    q = 3; X0, Y0, w, h = 300, 420, 640, 440; im = Image.new('L', (round(w * s * q), round(h * s * q))); d0 = ImageDraw.Draw(im)
    class D:   # units with y up -> pixels
        def _p(_, P): return [((X0 + x) * s * q, (Y0 - y) * s * q) for x, y in P]
        def polygon(_, P, fill): d0.polygon(_._p(P), fill=fill)
        def ellipse(_, b, fill): (x0, y1), (x1, y0) = _._p([(b[0], b[1]), (b[2], b[3])]); d0.ellipse([x0, y0, x1, y1], fill=fill)
    d = D(); ph = k / 8 * 2 * np.pi; hip = np.array((0, 158 - 3 * abs(np.sin(ph)) * (1 - still)))
    for o in (0, np.pi):   # legs: thin, too long, knees forward
        c, u = np.cos(ph + o), np.sin(ph + o); f = np.array((38 * c * (1 - still) + 9 * still * (1 if o else -1), 7 + 17 * max(0, -u) * (1 - still))); kn, f = _bend(hip, f, 80, 80, 1)
        _limb(d, [hip, kn, f], (11, 7.5, 5)); t = 26 * max(0, -u) * (1 - still); _limb(d, [f - A(-t) * 5 - (0, 2), f + A(-t) * 24 - (0, 3.5)], (4.6, 2.6))
    up = A(90 - lean); sh_ = hip + up * 104; side = np.array((-up[1], up[0]))   # side = his back
    d.polygon([tuple(p) for p in (sh_ + side * 20, sh_ - side * 13 + up * 3, hip - side * 15 + up * 20, hip + (17, -20), hip + (12, -44 - 3 * np.sin(ph)), hip + (7, -26), hip + (1, -52), hip + (-5, -30), hip + (-12, -58 + 3 * np.sin(ph)), hip + (-17, -30), hip + (-24, -40), hip + side * 19)], fill=255)   # coat with a torn hem
    b = sh_ + side * 44 - up * 22; r = np.radians(sack); P = []                    # the sack: a heavy lump on his back, things pushing out of it
    for i in range(40): a = i / 40 * 2 * np.pi; R = 1 + .07 * np.sin(3 * a + 1) + .05 * np.sin(5 * a + sack * .3) + .03 * np.sin(9 * a); v = np.array((np.cos(a) * 50, np.sin(a) * 60)) * R; e = up * v[1] + side * v[0]; P.append(tuple(b + (e[0] * np.cos(r) - e[1] * np.sin(r), e[0] * np.sin(r) + e[1] * np.cos(r))))
    d.polygon(P, fill=255); g = sh_ + up * 13 - side * 2; _limb(d, [b + up * 40, g], (17, 6)); _limb(d, [g, g + up * 12 - side * 7], (6, 9))   # its neck, pulled over the shoulder
    el, _ = _bend(sh_, g - side * 12, 42, 40, 1); _limb(d, [sh_ - side * 6, sh_ - side * 40 - up * 22, g - side * 6], (8, 6, 5))             # the arm that holds it
    a = 90 - lean - 30 + head * .5; nk = sh_ + up * 4 - side * 6; c = nk + A(a) * 42; _limb(d, [nk, c], (9, 6)); a = 90 - 14 - max(0, lean - 34) * .55 + head; c = c + A(a) * 10; fw = A(a - 90)   # a long neck; the face looks ahead and a little down
    _limb(d, [c + A(a) * 4, c + fw * 3 - A(a) * 12, c + fw * 8 - A(a) * 27], (13, 11, 3.5)); _limb(d, [c + fw * 10 - A(a) * 4, c + fw * 18 - A(a) * 11], (5, 1.5))                 # long face, long chin, a nose like a beak
    t = c + A(a) * 9; br = A(a - 90 - 6); n = A(a - 6)                                                                                      # hat: brim far too wide, torn straw, drooping
    top = [t + br * x + n * (5 - (x / 60) ** 2 * 15) for x in (-62, -48, -30, 0, 30, 48, 66)]; low = [t + br * x + n * (y - (x / 60) ** 2 * 15) for x, y in ((66, 0), (60, -7), (54, 0), (45, -9), (37, 0), (20, -2), (-20, -2), (-34, -1), (-40, -10), (-47, 0), (-54, -5), (-62, 1))]
    d.polygon([tuple(p) for p in top + low], fill=255); d.polygon([tuple(t + br * x + n * y) for x, y in ((-24, 2), (-20, 24), (-9, 33), (2, 29), (13, 34), (20, 22), (24, 2))], fill=255)
    for x, l in ((-58, 13), (-36, 9), (41, 11), (57, 15), (64, 8)): p = t + br * x - n * ((x / 60) ** 2 * 15); _limb(d, [p, p + br * np.sign(x) * l * .8 - n * l], (1.4, .5))
    s0 = sh_ - side * 6 - up * 6; W_ = np.array(reach, float) if reach else s0 + (12 + 20 * np.cos(ph) * (1 - still), -118); el, W_ = _bend(s0, W_, 68, 66, -1 if reach else 1); _limb(d, [s0, el, W_], (9, 6, 4)); v = W_ - el; _hand(d, W_, np.degrees(np.arctan2(v[1], v[0])), curl, open_)
    m = np.array(im.resize((round(w * s), round(h * s)), Image.BOX)) > 110; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); return m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1], xs[0] - round(X0 * s), ys[0] - round(Y0 * s)
def flip(sprite): m, a, b = sprite; return m[:, ::-1], -a - m.shape[1], b   # looks to the left
def stamp(M, sprite, x, y, flip=False):   # lay a silhouette into a mask, its ground point at (x, y)
    m, a, b = sprite
    if flip: m, a = m[:, ::-1], -a - m.shape[1]
    x, y = int(round(x + a)), int(round(y + b)); h, w = m.shape; H, W = M.shape; y0, y1, x0, x1 = max(0, y), min(H, y + h), max(0, x), min(W, x + w)
    if y1 > y0 and x1 > x0: M[y0:y1, x0:x1] |= m[y0 - y:y1 - y, x0 - x:x1 - x]
    return M
def of(L, z, x=118, y=363, pad=24):   # the shadow of anybody: a painted Layer, z times as big, its ground point at (0, 0)
    m = L.m > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); m = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; h, w = m.shape
    return np.array(Image.fromarray(m.astype(np.uint8) * 255).resize((max(1, round(w * z)), max(1, round(h * z))), Image.BILINEAR)) > 127, round((xs[0] - pad - x) * z), round((ys[0] - pad - y) * z)
if __name__ == '__main__':   # a sheet of him
    o = np.zeros((420, 1500), bool); [stamp(o, q, 190 + 260 * i, 400) for i, q in enumerate((whistler(.8), whistler(.8, 2.), whistler(.8, 4., head=20), whistler(.8, still=1., lean=62, reach=(120, 90)), whistler(.8, still=1., lean=96, reach=(130, 60), curl=.8)))]
    import sys; Image.fromarray(np.where(o, 25, 190).astype(np.uint8)).save(sys.argv[1])
