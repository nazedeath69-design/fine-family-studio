# Our own sheets (paint.py) hung on our own skeleton: every person is a dozen painted pieces, each pinned to a joint. Cloth is a web of points that bends, armour and stone only turn.
#   python3 puppet.py out.png = test sheet
import numpy as np
from functools import lru_cache
from PIL import Image
from scipy.cluster.vq import kmeans2
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from hero import *
from cast import _bend
import paint as Pt
def lab(a): a = a.astype(np.float32); y = a @ np.array((.3, .59, .11), np.float32); return np.stack([y, (a[..., 0] - a[..., 1]) * 1.2, ((a[..., 0] + a[..., 1]) / 2 - a[..., 2]) * .8], -1)
class Sheet:   # the pieces of one person, and the ramps of the engine that hold their colours
    def __init__(s, who):
        s.d = {k: v for k, v in Pt.sheet_(who).items() if v is not None}; q = np.concatenate([v.rgb[v.al > .6] for k, v in s.d.items() if not k.startswith('head_') or k == 'head_calm'])[::2]; L_ = lab(q); K = 11; cen, w = kmeans2(L_[:, 1:], K, seed=3, minit='++'); s.cols, s.mats, s.lv = [], [], {}
        for k in range(K):
            z = q[w == k]; y = L_[w == k, 0]
            if len(z) < 12: continue
            e = np.linspace(np.percentile(y, .5), np.percentile(y, 99.8) + .5, 9); c = [z[(y >= e[i]) & (y <= e[i + 1])].mean(0) if ((y >= e[i]) & (y <= e[i + 1])).sum() > 3 else z[np.abs(y - (e[i] + e[i + 1]) / 2).argmin()] for i in range(8)]; m = f'p_{who}{k}'; ramp(**{m: ' '.join('%02x%02x%02x' % tuple(int(v) for v in np.clip(u, 0, 255)) for u in c)}); s.mats.append(MATS[m]); s.cols += c
        s.tree = cKDTree(lab(np.array(s.cols))); s.mats = np.array(s.mats)
    def level(s, name, z):   # a piece at about the size it is shown in: shrunk (or grown) once, then given the colours of the ramps
        i = int(round(np.log(max(.08, min(5., z))) / np.log(1.12))); f = 1.12 ** i
        if (name, i) not in s.lv:
            a = s.d[name]; w, h = max(1, round(a.w * f)), max(1, round(a.h * f)); r = lambda q: np.asarray(Image.fromarray(q.astype(np.float32)).resize((w, h), Image.BOX if f < 1 else Image.BICUBIC)); al = r(a.al); c = np.stack([r(a.rgb[..., k] * a.al) for k in range(3)], -1) / np.maximum(.05, al)[..., None]
            if f < .9: c = np.clip(c + (c - np.stack([gaussian_filter(c[..., k], .9) for k in range(3)], -1)) * .5, 0, 255)   # crisp again after shrinking
            _, j = s.tree.query(lab(c)); s.lv[name, i] = (s.mats[j // 8].astype(np.uint8), ((j % 8 + .5) / 8).astype(np.float32), al > .5, np.clip(r(a.e), 0, 1), (a.x, a.y), (w / a.w, h / a.h))
        return s.lv[name, i]
sheet = lru_cache(None)(Sheet)
def tri(L, S, p, src, dst, li=1., on=1., ref=None):   # three points of a piece onto three points of the screen; ref = only what lies inside the triangle
    src, dst = np.array(src, float), np.array(dst, float) + PAD; M = np.linalg.solve(np.c_[src, np.ones(3)], dst); D = abs(np.linalg.det(M[:2]))
    if D < 1e-5: return
    a = S.d[p]; mt, sv, al, gl, o, f = S.level(p, np.sqrt(D)); q = dst if ref else np.c_[[(a.x, a.y), (a.x + a.w, a.y), (a.x, a.y + a.h), (a.x + a.w, a.y + a.h)], np.ones(4)] @ M; x0, y0 = np.maximum(0, np.floor(q.min(0)).astype(int) - 1); x1, y1 = np.ceil(q.max(0)).astype(int) + 2; x1, y1 = min(L.m.shape[1], x1), min(L.m.shape[0], y1)
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1]; u = np.stack([X - M[2, 0], Y - M[2, 1]], -1) @ np.linalg.inv(M[:2]); i = np.floor((u[..., 0] - o[0]) * f[0]).astype(int); j = np.floor((u[..., 1] - o[1]) * f[1]).astype(int); k = (i >= 0) & (j >= 0) & (i < al.shape[1]) & (j < al.shape[0]); i, j = np.clip(i, 0, al.shape[1] - 1), np.clip(j, 0, al.shape[0] - 1); k &= al[j, i]
    if ref: k &= (np.stack([X, Y, np.ones_like(X)], -1) @ np.linalg.inv(np.c_[dst, np.ones(3)]) > -1e-3).all(-1)
    s = (slice(y0, y1), slice(x0, x1)); g = gl[j, i]; v = sv[j, i]; L.m[s][k] = mt[j, i][k]; L.s[s][k] = np.where(g > .3, v * (.35 + .65 * on), v * li)[k]; L.e[s][k] = (g * v * on)[k]
def bone(n, S, p, pa, pb, a, b, k, li=1., on=1., flip=1):   # a piece between two joints: stretched along, never across
    a, b, pa, pb = (np.array(q, float) for q in (a, b, pa, pb)); u = (pb - pa) * (1, -1); u /= np.hypot(*u); v = b - a; v = v / max(np.hypot(*v), 1e-6); c = pa + np.array((-u[1], -u[0])) * 10; tri(n.L, S, p, [pa, pb, c], [n.at(a), n.at(b), n.at(a + np.array((-v[1], v[0])) * flip * 10 * k)], li, on)
def rigid(n, S, p, a, up_, k, li=1., on=1.): bone(n, S, p, (0, 0), (0, -10), a, np.array(a, float) + np.array(up_) * 10 * k, k, li, on)   # turned so that its own "up" lies along up_
def web(n, S, p, src, dst, li=1.):   # rows of (outer, inner) points of the piece onto the same rows in units
    for (a, b), (c, d), (a_, b_), (c_, d_) in zip(src, src[1:], dst, dst[1:]): P_, Q_ = [n.at(z) for z in (a_, b_, c_, d_)], (a, b, c, d); [tri(n.L, S, p, [Q_[i] for i in t], [P_[i] for i in t], li, 1., 1) for t in ((0, 1, 2), (3, 1, 2))]
SIZE = dict(dain=(.535, 7), aldric=(.555, 8.5), seris=(.53, 7), voss=(.535, 7), mirelle=(.525, 7)); HEM = dict(dain=(31, 60), aldric=(29, 54), seris=(32, 70), voss=(27, 46), mirelle=(30, 68)); CAPE = dict(dain=104, aldric=110, seris=108, voss=90, mirelle=106)
def warp(p):   # the whole body turned round the hips: roll = somersault (degrees, + forwards), yaw = a turn on the spot (180 = back to front). Local point -> local point
    h = np.array(p['hip'], float); yw, ro = p.get('yaw', 0.), np.radians(-p.get('roll', 0.)); c = np.cos(np.radians(yw)); c = np.copysign(max(.36, abs(c)), c); a, b = np.cos(ro), np.sin(ro)
    return lambda q: h + (lambda u, v: np.array((a * u - b * v, b * u + a * v)))((q[0] - h[0]) * c, q[1] - h[1])
def figure(L, x, y, s, who, p, d=1, li=1.):   # the same joints and units as cast.fig
    who = 'dain' if who == 'kaen' else who; s = float(s); S = sheet(who); k, sh_ = SIZE[who]; n = Pen(L, x, y, s, d, (-.5, -.8), li); (p.get('yaw') or p.get('roll')) and (lambda at, f: setattr(n, 'at', lambda q: at(f(q))))(n.at, warp(p)); t = CLOCK[0] + dict(aldric=.3, seris=.8, voss=1.3, mirelle=1.9).get(who, 0); w = p['wind']; hip = np.array(p['hip'], float); U = A(90 - p['lean']); sd = np.array((U[1], -U[0])); br = .4 * np.sin(t * 2.2); nk = hip + U * (29.4 + br); T = hip + U * 24.6; bend = float(p.get('bend', np.clip(.35 * p['lean'], -10, 13))); tw = float(np.clip(p.get('twist', (p['nh'][0] - p['fh'][0]) / 46), -1, 1)) * 7.5; hu = A(90 - p['lean'] - p['head'] - .6 * bend); bh = p.get('behind'); pack = getattr(bh, '__name__', '') == 'pack'
    if who != 'dain' or (bh is not None and not pack):   # the cloak: every row of it turns a little further, a little later
        o = T + U * 2.5 - sd * 1.5; src = Pt.CLOAK(CAPE[who]); dst = []
        for j, r_ in enumerate(src):
            f = j / 4; th = -np.radians(max(-12, 58 * np.tanh(1.1 * w) - 6) * (.35 + .65 * f) + 5.5 * f * np.sin(t * 3.4 - 2.4 * f)); c, z = np.cos(th), np.sin(th); row = []
            for q in r_: v = np.array(q, float) * (k, -k); e = o + np.array((c * v[0] - z * v[1], z * v[0] + c * v[1])); row.append((e[0], max(1.4 + .03 * abs(e[0] - o[0]), e[1])))
            dst.append(row)
        web(n, S, 'cape', src, dst, li * .96)
    if pack: bh(n, hip, U, sd, w)
    if who == 'dain': tail(n, nk, hu, w, t)
    if who == 'voss': a = T - sd * 9 + U * 9; v = U * .94 - sd * .34; n.cel(n.limb([a, a - v * 26], (4.4, 3.8)), 'h_brown', 3, 3); [(n.cel(n.limb([a + sd * e, a + sd * e * 1.3 + v * (7 + i)], (.7, .7)), 'h_nut', 4, 1), n.cel(n.limb([a + sd * e * 1.25 + v * (5 + i), a + sd * e * 1.4 + v * (11 + i)], (1.8, 1.)), 'h_white' if i % 2 else 'h_red', 4, 1.5)) for i, e in enumerate((-3, 0, 3))]
    B = lambda q, pa, pb, a, b, z=1., l=1.: bone(n, S, q, pa, pb, a, b, k * z, li * l)
    def arm(h, o): a = T + sd * o - U * 1.2; e, h = _bend(a, h, 17, 17, -1); return a, e, h, (h - e) / max(1e-6, np.hypot(*(h - e)))
    pad = lambda a, e, l=1.: who == 'aldric' and rigid(n, S, 'pad', a + U * 1.6, (U * 1.4 - (e - a) / 17) / 2, k * .9, li * l)
    a, e, h, v = arm(p['fh'], sh_ - tw); B('up', (0, 0), (32, 0), a, e, 1, .80); B('fore', (0, 0), (35, 0), e, h + v * 1.5, 1, .84); pad(a, e, .84)
    kn = []
    for f, o, l in ((p['ff'], 4.6, .82), (p['nf'], -3.8, 1.)):   # legs
        f = np.array(f, float); h_ = hip + sd * o * .8; q, g = _bend(h_, f + (0, 3.5), 23, 23, 1); kn.append((q, g)); v = (q - g) / max(1e-6, np.hypot(*(q - g))); lift_ = np.clip((g[1] - 5) / 8, 0, 1); an = np.degrees(np.arctan2(v[1], v[0])) - 90; an *= (.30 if who != 'aldric' else .12) + (.70 if who != 'aldric' else .88) * lift_; u = A(90 + an); sole = g - u * 3.5; B('leg', (0, 0), (0, 28), h_, q, 1.05, l)
        if who == 'aldric': bone(n, S, 'boot', (0, -46), (0, 0), sole + (q - sole) * 1.02, sole, k, li * l)
        else: B('leg', (0, 0), (0, 28), q, g + v * 7, .92, l); bone(n, S, 'boot', (0, -24), (0, 0), sole + u * 24 * k, sole, k, li * l)
    # the coat: pinned to the belt, its hem goes where the knees go
    wd, hh = HEM[who]; low = max(1.6, hip[1] - hh * k * np.clip((hip[1] - 4) / 36, .30, 1)); mid = (p['nf'][0] + p['ff'][0]) * .30; sp = abs(p['nf'][0] - p['ff'][0]); W_ = wd * k + .10 * sp; near_ = [q for q, _ in kn if q[1] > low - 5]; fl = 1.1 * np.sin(t * 4.2); xl = min([mid - W_] + [q[0] - 9 for q in near_]) - (2.4 + 1.6 * abs(w)) * w; xr = max([mid + W_] + [q[0] + 9.5 for q in near_]) - 2.2 * w; up_ = max([0.] + [q[1] - hip[1] + 16 for q in near_ if q[0] > 6]); pt = lambda a, e: hip + sd * a * k + U * e * k
    r0 = (pt(-26, 3), pt(26, 3)); r2 = (np.array((xl - 6 * k, low - 5 * k + max(0, fl))), np.array((xr + 8 * k, low - 5 * k - min(0, fl) + min(14, up_ * .7)))); m_ = [(r0[i] + r2[i]) / 2 + ((-1.4, .6), (1.8, .6))[i] for i in (0, 1)]; near_ and m_[1].__setitem__(0, max(m_[1][0], max(q[0] for q in near_) + 8.5 + 6 * k)); web(n, S, 'skirt', [((-26, -3), (26, -3)), ((-(26 + wd + 6) / 2, hh * .5), ((26 + wd + 8) / 2, hh * .5)), ((-wd - 6, hh + 5), (wd + 8, hh + 5))], [r0, m_, r2], li)
    tl = 48 * k + 1.6 + br; bu = np.tan(np.radians(bend)) * tl * .34; row = lambda f, y_: (lambda c, g: [c + g * e * k for e in (-27, 27)])(hip - U + U * tl * f - sd * bu * 4 * f * (1 - f), (lambda g: g / np.hypot(*g))(sd + U * bu * 4 * (1 - 2 * f) / tl)); R_ = [(-.16, 7.7), (0, 0), (.33, -16), (.66, -32), (1, -48), (1.1, -53)]   # a back that rounds and arches
    web(n, S, 'torso', [((-27, y_), (27, y_)) for _, y_ in R_], [row(f, y_) for f, y_ in R_], li)
    if 'bag' in S.d: rigid(n, S, 'bag', hip - sd * 8.6 - U * 1.5, A(90 + 5 * np.sin(t * 5) + 10 * w), k * .98, li)
    M_ = p.get('mood', 'calm'); M_ = 'shut' if p.get('blink') and M_ not in ('shout', 'pain') else M_; M_ = f'head_{M_}' if f'head_{M_}' in S.d else 'head_calm'; hd = lambda: bone(n, S, M_, (0, 0), (0, -40), nk + sd * .6 - U * .6, nk + sd * .6 - U * .6 + hu * 40 * k, k, li)
    if who == 'dain': [n.cel(n.limb(hang(T - sd * 6.4 + U * 5, l_, w * 1.5 + .7, t, 6, ph=i * 1.3, rest=26), (2., 2.6, 3.2, 3.4, 3.2, 2.8, 1.8)), 'h_red', 2 + i, 2.5) for i, l_ in enumerate((38, 30))]
    if who == 'mirelle': 'collar' in S.d and rigid(n, S, 'collar', T + U * 1.5, U, k, li); hd()
    else: hd(); 'collar' in S.d and rigid(n, S, 'collar', T + U * (1.5 if who != 'dain' else 2.6), U, k, li)
    a, e, h, v = arm(p['nh'], -sh_ + tw); c = A(p['ang'])
    if callable(p['prop']): p['prop'](n, h, c)
    elif p['prop'] == 'broom': broom(n, h, c, p, w, t)
    B('up', (0, 0), (32, 0), a, e); B('fore', (0, 0), (35, 0), e, h + v * 1.5); pad(a, e)
    if p.get('cuff'): z = h - v * 5; n.cel(n.limb([z + (0, 5), z - (0, 5)], (1.9, 1.9)), 'h_steel', 5, 1.5); [n.cel(n.limb([z + (-1.2 * w * i, -4 - 3.2 * i), z + (-1.2 * w * i - .3, -5.4 - 3.2 * i)], (1.2, 1.2)), 'h_steel', 5 - i % 2, 1) for i in range(1, 5)]   # the broken chain of a thousand years
    return n.at(h + c * 50), n.at(h), n.at(h + c * 8)
def tail(n, nk, hu, w, t):   # his long hair, loose from the knot
    hs = np.array((hu[1], -hu[0])); k = hang(nk + hu * 21 - hs * 5.4, 34, w * 1.2 + .15, t, 6, ph=1., rest=20); n.cel(n.limb(k, (3., 4., 4.4, 3.8, 2.8, 1.6, .3)), 'h_black', 2, 3); [n.L.put(n.limb([a - (o, 0) for a in k[1:6]], (.45,) * 5), 'h_black', (v + .5) / 8 * n.li) for o, v in ((1.8, 4), (-.6, 1))]
def broom(n, h, v, p, w, t):
    ST = lambda k, m, u: n.L.put(k, m, (u + .5) / 8 * n.li); m = np.array((-v[1], v[0])); z = h + v * 32; n.cel(n.limb([h - v * 27, z], (1.7, 1.8)), 'h_brown', 4, 1); f = n.mask([[z - m * 2.6, z + v * 8 - m * 6.4, z + v * 22 - m * 10.4 - (2 * w, 0), z + v * 20 - m * 6, z + v * 23.4 - m * 3, z + v * 21 + m * .6, z + v * 23.4 + m * 4, z + v * 20 + m * 7, z + v * 22 + m * 10.4 - (2 * w, 0), z + v * 8 + m * 6.4, z + m * 2.6]]); n.cel(f, 'h_blond', 3, 4); [ST(n.limb([z + v * 6 + m * i * 1.4, z + v * 20 + m * i * 2.8 - (1.6 * w, 0)], (.4, .5)) & f, 'h_blond', 1 if i % 2 else 5) for i in range(-3, 4)]
    [n.cel(n.limb([z - m * (2.8 + .3 * a) + v * a, z + m * (2.8 + .3 * a) + v * a], (1.3, 1.3)), 'h_red', 3, 1) for a in (1.5, 5.5)]
    for i in range(p.get('seals', 0)): o = h + v * (8 + 3.3 * i); g = np.array((-.5 * w + .22 * np.sin(i * 1.7 + t * 4), -1.)); n.cel(n.limb([o, o + g * 7.6], (1.7, 1.7)), 'h_white', 5 - i % 2, 1); ST(n.limb([o + g * 2.4, o + g * 5.4], (.5, .5)), 'h_red', 4)
if __name__ == '__main__':
    import sys, party as Y; bg = np.full((H, W, 3), (216, 216, 217), np.uint8); rows = []
    for r_, (z, mk) in enumerate(((1.5, lambda w_: dict(nh=(14, 46), fh=(16, 52), wind=.12)), (1.5, lambda w_: dict(nh=(30, 62), fh=(12, 48), wind=.9, hip=(2, 41), lean=12, nf=(-17, 0), ff=(16, 0))), (1., lambda w_: dict(nh=(24, 88), fh=(16, 70), wind=.5, hip=(0, 34), lean=4, nf=(-20, 0), ff=(18, 0))))):
        im = bg.copy(); CLOCK[0] = .4 + r_; L = Layer()
        for i, w_ in enumerate(('kaen', 'aldric', 'seris', 'voss', 'mirelle')): F = Layer(); figure(F, 48 + i * 94, 262, z, w_, P(**{**dict(ang=dict(aldric=62, voss=90, kaen=90).get(w_, 86)), **Y.KIT[w_], **mk(w_)})); m = F.m > 0; L.m[m], L.s[m], L.e[m] = F.m[m], F.s[m], F.e[m]
        q = seen(L); im[q] = compose([(L, 0, 0, 1.)])[q]; rows.append(im)
    Image.fromarray(up(np.vstack(rows), 3)).save(sys.argv[1])
