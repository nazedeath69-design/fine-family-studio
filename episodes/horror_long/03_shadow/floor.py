# Looking straight down on the lit cobbles, and his shadow lying on them, close: used by scenes 1, 2, 10, 11 and 12.
from kit import *
import avenue as AV
def floor(lx, ly, t=0., cam=(0., 0.), zoom=1., li=1., amb=.07, reach=230., shade=None, warm=(1., .74, .42)):   # lamp above screen point (lx, ly); shade = 0..1 HxW, takes only the lamp's light away
    X, Y = (XX - 240 + cam[0]) / 92 / zoom, (YY - 135 + cam[1]) / 92 / zoom; b, ex, ey, wet = AV.stones(X + 40, Y + 40); d2 = ((XX - lx) ** 2 + (YY - ly) ** 2) / (reach * zoom ** .3) ** 2; f = 1 / (1 + 3.2 * d2) ** 1.5
    n = 1 + .8 * (ex * np.clip((lx - XX) / 120, -1, 1) + ey * np.clip((ly - YY) / 120, -1, 1)); g = V.soft(blobs((H, W), 77, 60, 2) * .5 + .5, 6); k = f * n * (1 + .025 * np.sin(t * 21) * (np.sin(t * 3.1) > .6)); k = k * (1 - .985 * shade) if shade is not None else k
    c = V.to_lin(np.array((150, 136, 122), np.uint8)) * (b * (1 - .30 * wet) * (.86 + .28 * g))[..., None]; x = c * (k[..., None] * np.array(warm) * 2.1 * li + amb * np.array((.45, .75, 1.3))); sp = np.clip(1 - np.hypot(XX - lx, (YY - ly)) / 150, 0, 1) ** 3 * wet * .5 * (1 if shade is None else 1 - shade); x = x + sp[..., None] * np.array(warm) * li
    lum = np.maximum(x.max(2), 1e-5); s = np.sqrt(lum); st = np.floor(s * 15 + BAYER * .9 + .05) / 15; return V.to_srgb(x * (st * st / lum)[..., None])
@lru_cache(2)
def _head():   # his real outline, head and scarf, from the locked close-up pieces
    L = wren.merge(wren.f_back(), wren.f_head(), wren.f_hat(), wren.f_body()); m = L.m > 0; ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); return m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1][:, ::-1]
def horns(g, x, y, z):   # two antlers growing out of his hat, g 0..1; (x, y) = middle of the hat's top on the screen
    L = Layer()
    B_ = [((0, 0), (10, 26), (4, 52), (16, 80)), ((8, 22), (26, 34), (32, 52)), ((6, 48), (-8, 62), (-10, 78)), ((10, 62), (26, 74), (30, 90)), ((29, 44), (42, 50))]; o = np.zeros(L.m.shape, bool)
    for sd in (-1, 1):
        for i, P in enumerate(B_):
            u = np.clip(g * 2.2 - (0, .55, .75, .95, 1.1)[i], 0, 1) * (len(P) - 1); q = [(x + sd * (17 + P[0][0]) * z, y - P[0][1] * z)]
            for (a, b), (c, d) in zip(P, P[1:]):
                f = min(1, u); u -= f
                if f <= 0: break
                q.append((x + sd * (17 + a + (c - a) * f) * z, y - (b + (d - b) * f) * z))
            for j in range(len(q) - 1): o |= L.line([q[j], q[j + 1]], max(1, round((5.2 - j * 1.3 - i * .5) * z)))
    return o[PAD:PAD + H, PAD:PAD + W]
def last_piece(x, y, z, lift_=0., sway=0., horn=0., grab=(.5, .12), hs=1.):
    """the shadow of his head, all that is left. (x, y) = middle of its lower edge, z = size (1 = 190 px wide). lift_ 0..1 = it comes off the ground at the point grab (parts of its size) and hangs there like wet paper"""
    m = _head(); h, w = m.shape; hh = 214; v, u = (YY - y) / z + hh, (XX - x) / z + w / 2; gx, gy = grab[0] * w, grab[1] * hh
    if lift_: k = np.clip((v - gy) / hh, 0, 1.3); u = (u - gx) / (1 - .55 * lift_ * np.exp(-np.maximum(v - gy, 0) / 55)) / (1 - .22 * lift_) + gx + 26 * lift_ * np.sin(v * .035 + sway) * k; v = (v - gy) / (1 + .22 * lift_) + gy
    a, b = np.round(v).astype(int), np.round(u).astype(int); g = (a >= 0) & (a < hh) & (b >= 0) & (b < w); o = np.zeros((H, W), bool); nz = blobs((H, W), 9, 9, 2) * 9; rag = 188 + 15 * np.sin(u * .09) + 9 * np.sin(u * .23 + 1) + nz * .6 - 26 * (np.abs(u - w / 2) / (w / 2)) ** 3 * 2; o[g] = m[a[g], b[g]]; o &= (v < rag) & (np.abs(u - w / 2) + nz * .5 < w * .47)
    return o | horns(horn, x, y - (hh - 6) * z, z * 1.15 * hs) if horn else o
def brim(x, y, s=2., d=-1, lean=74., reach=None, head=0.):   # the shadow of the torn hat, as he bends over it: (x, y) = where the hat's middle is
    m, a, b = S.whistler(s, still=1., lean=lean, reach=reach, head=head); m, a, b = S.flip((m, a, b)) if d < 0 else (m, a, b); up_ = np.radians(90 - lean); hx = d * s * (104 * np.cos(up_) + 48); return S.stamp(np.zeros((H, W), bool), (m, a, b), x - hx, y + s * (158 + 104 * np.sin(up_) - 20))
def hatshade(x, y, s=1., tilt=0., neck=(200, -160)):   # the torn hat alone, as its shadow lies on the stones: wide brim, crushed crown, a thin neck going off to `neck` (screen offset)
    c, n = np.cos(tilt), np.sin(tilt); u, v = ((XX - x) * c + (YY - y) * n) / s, (-(XX - x) * n + (YY - y) * c) / s; j = blobs((H, W), 21, 7, 2) * 3; o = (np.abs(u) < 104 + j) & (np.abs(v - .0011 * u * u) < 7.5 - .035 * np.abs(u) + (np.abs(u) < 60) * 3) & ~((np.abs(u + 62) < 6 - (v + 8) * .5) & (v > -8)); o |= (v < 2) & (v > -50 - .10 * u + 7 * np.exp(-(u - 4) ** 2 / 160)) & (np.abs(u) < 40 + v * .12)
    L = Layer(); q = [(x + 6 * s * c, y + 8 * s), (x + neck[0] * .45, y + neck[1] * .25 + 46 * s), (x + neck[0], y + neck[1])]; return o | (v > 2) & (v < 30) & (np.abs(u) < 21 - .25 * v) | (L.line(q, max(2, round(13 * s))) | L.line(q[1:], max(2, round(17 * s))))[PAD:PAD + H, PAD:PAD + W]
def handlamp(img, X, Y, on, t=0., li=.8):   # the lamp he puts down beside Wren's head: (X, Y) = middle of its glass
    L = Layer(); Y -= 8; k = L.rect(X - 13, Y - 6, 26, 28); L.put(k, 'glow', .5 + .45 * on); g = k & (np.hypot(L.xx - X, L.yy - Y - 8) < 10); L.put(g, 'glow', .98 * max(.5, on)); L.e[g] = on * .9
    [L.put(q, 'metal', v) for q, v in ((L.rect(X - 17, Y + 22, 34, 7), .30), (L.poly([(X - 17, Y - 6), (X + 17, Y - 6), (X + 8, Y - 17), (X - 8, Y - 17)]), .36), (L.rect(X - 14, Y - 6, 3, 28), .26), (L.rect(X + 11, Y - 6, 3, 28), .26), (L.rect(X - 1, Y - 6, 2, 28), .26), (L.ell(X, Y - 20, 8, 7) & ~L.ell(X, Y - 20, 5, 4), .36))]
    img = lay(darken(img, sh(seen(L), 0, 3) & ~seen(L), .4, 3.), L, li + .2 * on); return V.lamp(img, X, Y + 8, 90, .55 * on, 6, t, cone=0, h=10) if on else img
def lying(x, y, li=1., head=-1):   # Wren on his back from above: his standing front, turned by exactly 90 degrees (no pixel changes), head to the left; (x, y) = his middle
    s_ = wren.standing(); m, s, e = (np.rot90(q, -head) for q in (s_.m, s_.s, s_.e)); ys, xs = np.flatnonzero((m > 0).any(1)), np.flatnonzero((m > 0).any(0)); c = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]; m, s = m[c], s[c]; L = Layer(); h, w = m.shape; a, b = round(y - h / 2) + PAD, round(x - w / 2) + PAD
    y0, x0 = max(0, a), max(0, b); q = m[y0 - a:L.m.shape[0] - a, x0 - b:L.m.shape[1] - b]; z = s[y0 - a:L.m.shape[0] - a, x0 - b:L.m.shape[1] - b]; t = np.s_[y0:y0 + q.shape[0], x0:x0 + q.shape[1]]; L.m[t] = q; L.s[t] = np.clip(z * li, 0, 1); return L
def lit(lx, ly, r=300, lo=.35, hi=1.1): return np.clip(lo + (hi - lo) * np.clip(1.15 - np.hypot(XX - lx, YY - ly) / r, 0, 1), 0, 1.3)
