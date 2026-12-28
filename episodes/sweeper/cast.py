# The cast of The Sweeper. Kaen (hero: long black hair in a topknot, gold ember on his brow, half-shut eyes) and Young Master Gao (crimson, gold crown, sword).
# fig(...) = whole body from joints, any size; face(...) = close-up. python3 cast.py out.png = sheet
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); _e = os.path.join(D, '..', 'horror_long'); sys.path[:0] = [os.path.join(_e, '03_shadow'), _e]
from engine.wpx import *
from engine import wlight as V
from whistler import Pen, A, _bend
from functools import lru_cache
_w = tall('wren'); shape, part, lock, strand, grow, step, S = (getattr(_w, n) for n in 'shape part lock strand grow step S'.split())   # drawing tools only, nothing of Wren
RAMP[MATS['bus']] = [[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in '0a1420 14263a 233d55 38586f 5b7d8c 8ba5a8 c6c6ab f8e6bc'.split()]   # snow (the bus is not in this show)
LOOK = dict(kaen=dict(robe='jean', b=.50, trim='wood2', sash='wood', hair='coat', boots='wood2'), gao=dict(robe='red', b=.56, trim='white', sash='glow', hair='coat', boots='coat'),
            pupil=dict(robe='white', b=.50, trim='jean', sash='jean', hair='wood', boots='coat'))
REST = dict(hip=(0, 46), lean=2, head=0, nh=(7, 40), fh=(-3, 40), nf=(-6, 0), ff=(7, 0), wind=0., eye=1, prop=None, ang=0)
def mix(a, b, k):   # between two poses
    o = dict(b if k > .5 else a)
    for q in ('hip', 'nh', 'fh', 'nf', 'ff'): o[q] = tuple(np.array(a[q]) * (1 - k) + np.array(b[q]) * k)
    for q in ('lean', 'head', 'wind', 'ang'): o[q] = a[q] * (1 - k) + b[q] * k
    return o
P = lambda **k: {**REST, **k}
def hull(pts):   # smallest convex outline round the points
    q = sorted(tuple(map(float, a)) for a in pts); o = []
    for S_ in (q, q[::-1]):
        h = []
        for a in S_:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (a[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (a[0] - h[-2][0]) <= 0: h.pop()
            h.append(a)
        o += h[:-1]
    return o
def fig(L, x, y, s, who='kaen', p=REST, d=1, li=1., light=(-.5, -.8), aura=0.):
    """100 units tall, s px a unit, soles at (x, y). hands (nh, fh) and feet (nf, ff) are targets in units from the ground under him, x forward; prop 'broom' | 'sword' sits in the near hand and points to ang degrees (90 = up)"""
    s = float(s); c = LOOK[who]; n = Pen(L, x, y, s, d, light, li); hip = np.array(p['hip'], float); up = A(90 - p['lean']); sd = np.array((up[1], -up[0])); nk = hip + up * 31; T = hip + up * 27; w = p['wind']; b = c['b']
    def leg(f, o, dk):
        f = np.array(f, float) + (0, 3.5); k, f = _bend(hip + sd * o, f, 23, 23, 1); n.paint(n.limb([hip + sd * o, k, f + (0, 3)], (6.5, 5.2, 3.6)), c['trim'] if who == 'kaen' else c['robe'], b - .14 - dk, 4)
        n.paint(n.limb([f + (0, 6), f, f + (0, -.5), f + (6.5, -1.2)], (3.6, 3.4, 3., 2.)), c['boots'], .42 - dk, 2.5)
    def arm(h, o, dk):
        e, h = _bend(T + sd * o, h, 17, 17, -1); v = (h - e) / max(1e-6, np.hypot(*(h - e))); m = np.array((-v[1], v[0]))
        n.paint(n.limb([T + sd * o, e, e + v * 12], (5.4, 5.2, 5.6)), c['robe'], b + .02 - dk, 4); drop = e + v * 12; hang = np.array((-.25 * w, -1.)) * (9 + 1.5 * abs(w))
        n.paint(n.mask([[drop + m * 4.6, drop - m * 4.6, drop - m * 3 + hang, e + v * 3 + hang * .75, e]]), c['robe'], b - .04 - dk, 4); n.paint(n.limb([drop + v * 1.5 + m * 4.6, drop + v * 1.5 - m * 4.6], (1.2, 1.2)), c['trim'], .62 - dk, 1)
        n.paint(n.limb([h - v * 4, h], (2.4, 2.8)), 'skin', .68 - dk, 2.4); return h
    if p.get('behind'): p['behind'](n, hip, up, sd, w)   # a cape
    # behind: far arm, tail of hair, far leg
    head = nk + A(90 - p['lean'] - p['head']) * 13; hu = A(90 - p['lean'] - p['head']); hs = np.array((hu[1], -hu[0])); q = lambda a, e: head + hs * a + hu * e
    fh = arm(p['fh'], 3, .12)
    if c.get('tail', who != 'pupil'): n.paint(n.limb([q(-6, 9), q(-11, 0) + (-2 * w, 0), q(-13, -14) + (-6 * w, 2 * abs(w)), q(-12, -27) + (-12 * w, 5 * abs(w))], (4, 4.6, 3.8, .6)), c['hair'], .60, 3, .26)
    leg(p['ff'], 2, .10); leg(p['nf'], -2, 0)
    # robe: skirt open in front, hem swings
    kx = (p['nf'][0] + p['ff'][0]) / 2; sp = abs(p['nf'][0] - p['ff'][0]) / 2; low = 13 * np.clip((hip[1] - 9) / 18, .12, 1) + max(0., hip[1] - 52); lay = lambda q_: np.array((q_[0] + max(0., 1.6 - q_[1]) * .8, max(1.6, q_[1]))); hem = lambda a: np.array((kx + a - 3 * w, low + 1.3 * np.sin(a * .9 + w * 3)))
    kn = [(_bend(hip + sd * o_, np.array(f_, float) + (0, 3.5), 23, 23, 1), f_) for f_, o_ in ((p['nf'], -2), (p['ff'], 2)) if f_[1] < 26]; edge = [hip + sd * 8.5 + up * 3, hip - sd * 8 + up * 3, hip + sd * 9.5, hip - sd * 9] + [hem(a_) for a_ in (9 + .5 * sp, 4, -3, -10 - .5 * sp)]
    for (k_, f_), _ in kn: g_ = k_ + (f_ - k_) * np.clip((k_[1] - low) / max(4., k_[1] - f_[1]), 0, 1); edge += [k_ + (6.5, 2), k_ + (3, 6), k_ - (6, 0), (g_[0] + 7, max(low, g_[1])), (g_[0] - 7, max(low, g_[1]))]
    sk = n.mask([hull(edge)]); n.paint(sk, c['robe'], b, 7, .26)
    for a in (-6, -1, 5): L.add(n.limb([hip + sd * a * .7 - (0, 4), hem(a * 1.3) + (0, 2)], (.5, .9)) & sk, -.13)
    e = sk & ~sh(sk, 0, -max(1, round(2 * s))); L.put(e, c['trim'], .52 * li)
    if who == 'kaen': pt = n.mask([[hip + sd * 1 - (0, 14), hip + sd * 8 - (0, 15), hip + sd * 7 - (0, 23), hip - (0, 22)]]) & sk; L.put(pt, 'wood', .46 * li)
    to = n.mask([[nk + sd * 4, T + sd * 8, hip + sd * 8.5 + up * 9, hip + sd * 8.5, hip - sd * 8.5, hip - sd * 8.5 + up * 9, T - sd * 8, nk - sd * 4.5]]); n.paint(to, c['robe'], b + .05, 7, .26)
    n.paint(n.limb([nk + sd * 4.5, T + sd * 2 - up * 6, hip - sd * 1 + up * 8], (1.7, 1.7, 1.5)) & grow(to), c['trim'], .66, 1.5); L.put(n.mask([[nk + sd * 5, nk - sd * 1, T + sd * 3 - up * 5]]) & grow(to), 'skin', .55 * li)
    n.paint(n.limb([hip - sd * 8.4 + up * 5, hip + sd * 8.4 + up * 5], (2.6, 2.6)), c['sash'], .50, 2); n.paint(n.limb([lay(q_) for q_ in ((hip + sd * 4 + up * 4, hip + sd * 5 - (1.5 * w, 9), hip + sd * 5 - (5 * w, 18)) if hip[1] > 22 else (hip + sd * 4 + up * 4, hip + (10, 2), hip + (15, -3)))], (1.6, 1.8, 1.4)), c['sash'], .46, 1.5)
    # head, three quarters
    n.paint(n.limb([nk - up * 2, nk + up * 4], (3.6, 3.4)), 'skin', .50, 2); fc = n.mask([[q(*v) for v in ((-6, 6), (-5, -4), (0, -9.6), (3.5, -10.4), (6.6, -8.4), (8.6, -2), (8.8, 6), (4, 10), (-3, 10))]]); n.paint(fc, 'skin', .74, 5, .16)
    L.put(n.limb([q(-4.4, -1), q(-4.6, 1.5)], (1.5, 1.6)), 'skin', .56 * li)
    if s > .55:
        for ex in (1.6, 6.6):
            o = p['eye']; k = n.limb([q(ex - .7, .3), q(ex + .8, .4)], (.25 + .45 * (1 if who == 'kaen' and o > 1 else o),) * 2); L.put(k, 'void', .3)
            if o > 1: L.put(n.limb([q(ex - .5, .5), q(ex + .7, .6)], (.35, .35)) if who == 'kaen' else n.limb([q(ex, .8), q(ex + .3, .8)], (.6, .6)), 'glow' if who == 'kaen' else 'white', .92, .95)
            t = -1.1 if who == 'gao' else .3; L.put(n.limb([q(ex - 1.5, 4.6 + (t if ex < 4 else -t) * -.8), q(ex + 1.4, 4.6 + (t if ex < 4 else -t) * .8)], (.4, .4)), c['hair'], .3)
        L.put(n.limb([q(4.2, -6), q(6.4, -5.9)], (.45, .45)), 'plum', .5)
        if p['eye'] > 1.4 and who != 'kaen': L.put(n.limb([q(5, -6.2), q(5.6, -6.2)], (1.2, 1.3)), 'void', .3)
    n.paint(n.mask([[q(*v) for v in ((-8.6, -3), (-9.8, 5), (-7.5, 13), (0, 16.4), (7, 14), (10, 7.4), (8.8, 5), (6.6, 8.6), (3.8, 6), (2, 9), (-1, 5.6), (-3, 7), (-4.2, -2), (-6, -5))]]), c['hair'], .60, 5, .30)
    if who == 'kaen': n.paint(n.limb([q(-3, 6), q(-4.4, -3), q(-3.4 - 1.5 * w, -13)], (1.6, 1.5, .5)), c['hair'], .62, 1.5); L.put(n.limb([q(4.6, 8.4), q(4.5, 6.4)], (.4, 1.1)), 'glow', .9, .9)
    if c.get('knot', who != 'pupil'): n.paint(n.limb([q(-2, 15.6), q(-2.4, 20.5)], (3., 3.8)), c['hair'], .62, 2.5); n.paint(n.limb([q(-4.8, 16.6), q(1., 16.6)], (1.3, 1.3)), 'glow' if who == 'gao' else 'wood', .62 if who == 'gao' else .5, 1.2)
    elif who == 'pupil': n.paint(n.limb([q(-2, 15.8), q(-2, 17)], (2.8, 2.6)), c['hair'], .6, 2)
    if who == 'gao': n.paint(n.mask([[q(-5, 18), q(-4, 24), q(-2, 20), q(0, 25), q(1.4, 18)]]), 'glow', .6, 1.5)
    if p.get('over'): p['over'](n, hip, up, sd, w, q)   # armour, a circlet
    # near hand's thing, then the near arm over it
    e, h = _bend(T - sd * 4, p['nh'], 17, 17, -1); v = A(p['ang']); m = np.array((-v[1], v[0]))
    if callable(p['prop']): p['prop'](n, h, v)
    if p['prop'] == 'broom':
        a, z = h - v * 26, h + v * 34; n.paint(n.limb([a, z], (1.2, 1.3)), 'wood', .58, 1); 
        for i in range(-3, 4): n.paint(n.limb([z, z + v * 9 + m * i * 1.4, z + v * 21 + m * i * 2.7 - (w * 3, 0)], (1.6, 1.4, .5)), 'grass' if False else 'paper', .50 + .05 * (i % 2), 1.2, .1)
        n.paint(n.limb([z - m * 2 + v * 2, z + m * 2 + v * 2], (1.5, 1.5)), 'wood', .4, 1)
        for i in range(p.get('seals', 0)): o = h + v * (10 + 3.4 * i); f = 7 + 1.2 * np.sin(i * 2.1); g_ = np.array((-.5 * w + .25 * np.sin(i * 1.7), -1.)); L.put(n.limb([o, o + g_ * f], (1.5, 1.5)), 'white', .86 - .1 * (i % 2)); L.put(n.limb([o + g_ * 2.5, o + g_ * (f - 2)], (.5, .5)), 'red', .5)   # the paper seals: his hidden strength, counted
    if p['prop'] == 'straw': n.paint(n.limb([h - v * 5, h + v * 24], (.8, .6)), 'glow', .95, .5)
    if p['prop'] in ('saber', 'stub'):   # Gao's sword: all show. Broad, flared, a sun cut out of it, gold back, red tassel
        F_ = lambda a, b: h + v * a + m * b; z = 50 if p['prop'] == 'saber' else 17; n.paint(n.limb([F_(-9, 0), F_(3, 0)], (1.5, 1.5)), 'red', .4, 1); n.paint(n.limb([F_(-11, -1.5), F_(-13, 0), F_(-11, 1.5)], (1., 1., 1.)), 'glow', .6, 1); tl = F_(-12, 0); n.paint(n.limb([tl, tl + (-2 * w, -8), tl + (-5 * w, -15)], (1.2, 2., 1.2)), 'red', .55, 1.5)
        n.paint(n.limb([F_(4, -5.5), F_(3.4, 0), F_(4, 5.5)], (1.6, 1.8, 1.6)), 'glow', .62, 1.5); q_ = [(5, -2.6), (20, -2.8), (34, -4.6), (44, -5.4), (50, 1), (42, 3.4), (28, 2.4), (5, 2.4)] if z == 50 else [(5, -2.6), (17, -2.8), (13, -.8), (18, .6), (12, 2.4), (5, 2.4)]; k = n.mask([[F_(*u_) for u_ in q_]]); n.paint(k, 'white', .74, 1.8); L.put(n.limb([F_(5, 2.), F_(min(z, 41) - 1, 2.6)], (.9, .9)) & k, 'glow', .62)
        if z == 50 and s > .9: L.put(n.limb([F_(38, -.8), F_(38.2, -.8)], (1.5, 1.5)), 'void', .3)
    if p['prop'] in ('sword', 'stump'):
        z = h + v * (50 if p['prop'] == 'sword' else 15); n.paint(n.limb([h - v * 6, h + v * 3], (1.3, 1.3)), 'wood', .4, 1); n.paint(n.limb([h + v * 3.4 - m * 4, h + v * 3.4 + m * 4], (1.3, 1.3)), 'glow', .55, 1)
        k = n.limb([h + v * 5, z - v * 5, z], (1.9, 1.6, .4 if p['prop'] == 'sword' else 1.4)); n.paint(k, 'white', .74, 1.5); L.add(n.limb([h + v * 5 - m * .8, z - m * .6], (.6, .5)) & k, .2)
    arm(p['nh'], -4, 0)
    if p.get('cuff'): c0 = h - (h - e) / max(1e-6, np.hypot(*(h - e))) * 5; n.paint(n.limb([c0 + (0, 2.6), c0 - (0, 2.6)], (1.5, 1.5)), 'metal', .7, 1); [L.put(n.limb([lay(c0 + (-.9 * w * i, -2.4 - 2.6 * i)), lay(c0 + (-.9 * w * i - .3, -3.6 - 2.6 * i))], (.9, .9)), 'metal', .75 - .18 * (i % 2)) for i in range(1, 5)]   # the broken chain of a thousand years
    if s > 1: outline(L)
    return n.at(h + v * 50), n.at(h), n.at(h + v * 8)
def flame(L, x, y, h, glow_=.95):   # the ember on his brow
    k = shape(L, [(x, y - h), (x + h * .38, y - h * .1), (x + h * .26, y + h * .42), (x, y + h * .55), (x - h * .28, y + h * .4), (x - h * .34, y - .05 * h), (x - h * .1, y - h * .35)]); L.put(grow(k) & ~k, 'wood', .55); L.put(k, 'glow', .62, .62 * glow_); L.put(shape(L, [(x, y - h * .4), (x + h * .18, y + h * .1), (x, y + h * .42), (x - h * .18, y + h * .1)]), 'glow', .9, glow_)
FACE = {}
def face(who='kaen', lid=.45, look=0, mouth=0, power=0., brow=0., x=0, y=0):
    """close-up, chin about (240 + x, 214 + y). lid 0 shut .. 1 wide; mouth 0 shut, 1 half, 2 open, 3 the smallest smile; power 0..1 = gold in his eyes; brow + raised (fear), - pressed (anger)"""
    k = (who, round(lid, 1), round(look), mouth, round(power, 1), round(brow, 1))
    if k not in FACE:
        if len(FACE) > 80: FACE.clear()
        FACE[k] = _face(*k)
    return lift(FACE[k], round(x), round(y))
def _face(who, lid, look, mouth, power, brow):
    L = Layer(); R = LOOK[who]; g = R.get('face', who) == 'gao'; c = 240; hair = R['hair']; J = lambda *p: [(c + a, b) for a, b in p]; hl = R.get('shine', 'jean')
    if R.get('tail', True): part(L, shape(L, J((-50, 60), (-66, 120), (-62, 190), (-74, 262), (-40, 300), (40, 300), (72, 262), (60, 190), (66, 120), (50, 60))), hair, 3)                          # hair behind him
    for a in () if not R.get('tail', True) else ((-62, 150, -80, 250), (-54, 160, -58, 280), (58, 150, 76, 246), (52, 160, 60, 280)): L.put(strand(L, J((a[0], a[1] - 30), (a[0] - 3, (a[1] + a[3]) / 2), (a[2], a[3]))), hl, .30)
    part(L, L.poly(J((-19, 180), (19, 180), (24, 246), (-24, 246))), 'skin', 4); L.put(shape(L, J((-19, 196), (0, 220), (19, 196), (20, 212), (0, 232), (-20, 212))), 'skin', S(3))
    bd = part(L, shape(L, J((-24, 226), (-60, 238), (-112, 252), (-140, 300), (140, 300), (112, 252), (60, 238), (24, 226), (8, 268), (-6, 268))), R['robe'], 4); L.add(bd & (L.xx > c + 40), .08); L.add(bd & (L.xx < c - 60), -.10)
    for a, b in ((-88, -96), (-60, -58), (70, 84), (96, 112)): f = lock(L, J((a, 250), ((a + b) / 2, 272), (b, 296)), 5, .3) & bd; step(L, f, -1); step(L, sh(f, 2, 0) & bd & ~f, .7)
    part(L, lock(L, J((-27, 224), (-14, 250), (6, 284)), 13, .9), R['trim'], 5 if g else 4); part(L, lock(L, J((29, 224), (14, 252), (-10, 290)), 14, .9), R['trim'], 6 if g else 5)
    for sd in (-1, 1): part(L, shape(L, J((sd * 45, 128), (sd * 53, 124), (sd * 55, 138), (sd * 49, 156), (sd * 43, 156))), 'skin', 4 if sd < 0 else 5); L.put(strand(L, J((sd * 50, 130), (sd * 49, 146))), 'skin', S(3))
    f = part(L, shape(L, J((-46, 108), (-47, 142), (-40, 174), (-22, 200), (-5, 212), (5, 212), (22, 200), (40, 174), (47, 142), (46, 108), (28, 76), (-28, 76))), 'skin', 6)
    side = f & (L.xx < c - 30 + 9 * np.sin((L.yy - 90) * .035) + (L.yy - 170) * .32 * (L.yy > 170)); L.put(side, 'skin', S(5)); L.put(side & sh(~f, 9, -2), 'skin', S(4)); L.put(f & (L.yy > 196) & (np.abs(L.xx - c) < 30) & (L.yy > 226 - np.abs(L.xx - c) * .2 - 22) , 'skin', S(5))
    L.put(f & (L.yy < 96 + 5 * np.sin(L.xx * .22)), 'skin', S(5)); L.put(shape(L, J((18, 156), (34, 150), (38, 160), (24, 170))) & f, 'skin', S(6) + .05)
    # nose, mouth
    L.put(shape(L, J((-3, 128), (-8, 160), (-5, 166), (0, 160))), 'skin', S(5)); L.put(strand(L, J((-8, 166), (-3, 169), (3, 168))), 'plum', S(3)); L.put(strand(L, J((2, 132), (4, 150), (5, 160))), 'skin', S(7)); L.put(L.rect(c + 2, 158, 4, 4), 'skin', S(7))
    if mouth in (0, 3): u = 3 if mouth == 3 else 0; L.put(strand(L, J((-13, 186 - u * .3), (-4, 187.5), (5, 187), (14, 186 - u))), 'plum', S(2)); L.put(strand(L, J((-6, 193), (6, 193))), 'skin', S(4)); u and L.put(L.rect(c + 15, 182, 2, 3), 'skin', S(4))
    else: k = shape(L, J((-11, 184), (0, 182), (11, 184), (8, 189 + 6 * (mouth - 1)), (0, 192 + 8 * (mouth - 1)), (-8, 189 + 6 * (mouth - 1)))); part(L, k, 'plum', 2); L.put(k & (L.yy < 187), 'white', S(6)); L.put(strand(L, J((-6, 199 + 7 * (mouth - 1)), (6, 199 + 7 * (mouth - 1)))), 'skin', S(4))
    # eyes: long and narrow; gold when he stops pretending
    for sd in (-1, 1):
        X, Y = c + sd * 23, 141; U = lambda *p: [(X + sd * a, Y + b) for a, b in p]; up_ = 2 + 11 * lid; dn = 3 + 3.5 * lid; op = shape(L, U((-13, 4), (-6, -up_ * .8), (3, -up_), (12, -up_ * .65), (17, -2.5), (8, dn), (-5, dn))) if lid > .05 else L.xx > 1e5
        L.put(op, 'white', S(6 if sd > 0 else 5)); L.put(op & ~sh(op, 0, 3), 'white', S(4)); ir = 8.4 if lid < .85 else 6.4; ix = X + look + sd; I = op & L.ell(ix, Y - 1, ir, ir + 1.6); L.put(I, 'void', S(2)); J_ = I & L.ell(ix, Y - 1, ir - 1.4, ir)
        L.put(J_, 'wood' if g else 'glow', S(4) if g else S(1 + 2.5 * power), 0 if g else .22 + .5 * power); L.put(J_ & (L.yy > Y + 1), 'wood' if g else 'glow', S(5) if g else S(3 + 2 * power), 0 if g else .3 + .6 * power); L.put(op & L.ell(ix, Y - 1, 3.2 - 1.4 * power, 4.2), 'void', S(1)); L.put(op & L.rect(ix + 2, Y - 6, 3, 3), 'white', S(7), .9)
        if lid > .05: k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, sd, -2) | sh(op, sd * 2, -1)) & ~op & (L.yy < Y + 1); L.put(k, 'void', S(2)); L.put(sh(op, 0, 1) & ~op & (L.yy > Y + 2), 'skin', S(3)); L.put(sh(k, 0, -4) & ~k & ~op, 'skin', S(4))
        else: k = lock(L, U((-13, 1), (0, 5), (16, -1)), 3.4, .4, .4); L.put(k, 'void', S(2)); L.put(strand(L, U((-10, -6), (2, -8), (14, -5))), 'skin', S(4))
        b = 9 * brow; L.put(lock(L, [(X - sd * 15, Y - 17 - b), (X + sd * 2, Y - 22 - .2 * b), (X + sd * 19, Y - 18 + .4 * b)], 5.4, .15, .7), hair, S(4))
    # hair on top: parted fringe, long side locks, topknot
    cap = shape(L, J((-52, 128), (-58, 92), (-44, 54), (-14, 38), (16, 38), (46, 55), (58, 92), (52, 128), (47, 104), (32, 80), (6, 70), (-10, 72), (-34, 84), (-47, 106))); part(L, cap, hair, 4)
    for a in range(-5, 6): st = strand(L, J((a * 2, 40), (a * 7, 54), (a * 9.6, 74 + abs(a) * 5))) & cap; L.put(st, hl, S(3 if a < 0 else 4)); 
    sh_ = cap & (np.abs(L.yy - 60 - .008 * (L.xx - c) ** 2 - 2 * np.sin(L.xx * .9)) < 3) & (np.abs(L.xx - c - 14) < 30); L.put(sh_, hl, S(5))
    LK = [((4, 66), (-10, 92), (-26, 124), 9), ((0, 66), (-22, 84), (-40, 112), 12), ((8, 66), (18, 88), (20, 108), 7), ((8, 64), (30, 82), (42, 110), 12), ((-44, 88), (-56, 132), (-50, 206), 13), ((46, 88), (57, 132), (52, 212), 13), ((-50, 100), (-66, 150), (-66, 226), 9), ((50, 100), (66, 146), (68, 220), 9)] if not g else [((-44, 84), (-54, 112), (-49, 150), 9), ((46, 84), (55, 112), (50, 150), 9), ((-6, 62), (-30, 76), (-44, 100), 13), ((6, 62), (30, 76), (45, 100), 13)]
    for *p, w in LK: k = lock(L, J(*p), w, 0, .8); part(L, k, hair, 4); L.put(strand(L, J(*[(a + 1, b) for a, b in p])) & k, hl, S(4 if p[1][0] > 0 else 3))
    if not R.get('knot', True): return L
    t = part(L, shape(L, J((-13, 40), (-20, 22), (-10, 6), (8, 4), (20, 18), (14, 40))), hair, 4); [L.put(strand(L, J((a, 38), (a * 1.5, 22), (a, 8))) & t, hl, S(4)) for a in (-8, 0, 8)]; part(L, shape(L, J((-16, 36), (0, 40), (17, 36), (16, 44), (0, 48), (-15, 44))), 'glow' if g else 'wood', 4)
    if g: part(L, L.poly(J((-19, 36), (-22, 10), (-10, 22), (0, 0), (10, 22), (22, 10), (19, 36))), 'glow', 4); L.put(L.ell(c, 28, 4, 5), 'red', S(5))
    else: flame(L, c - 1, 104, 10, .6 + .4 * power)
    return L
seen = lambda L: L.m[PAD:PAD + H, PAD:PAD + W] > 0
if __name__ == '__main__':
    bg = lambda: np.full((H, W, 3), (52, 74, 92), np.uint8); L = Layer()
    fig(L, 70, 255, 1.7, 'kaen', P(prop='broom', nh=(12, 42), fh=(16, 56), ang=-72)); fig(L, 190, 255, 1.7, 'gao', P(prop='sword', nh=(20, 62), ang=20)); fig(L, 330, 255, 1.7, 'pupil'); fig(L, 420, 255, 1.7, 'kaen', P(hip=(-3, 38), lean=14, nf=(-20, 0), ff=(16, 0), nh=(30, 66), fh=(-8, 50), wind=1.2))
    r = []
    for K_ in ((('kaen', .4), dict(x=-110)), (('kaen', .6, 0, 3, 1.), dict(x=110)), (('gao', .5, 0, 1, 0, -.8), dict(x=-110)), (('gao', 1., 0, 2, 0, 1.), dict(x=110))): r.append(face(*K_[0], **K_[1]))
    def on(*Ls): i = bg(); [i.__setitem__(seen(q), compose([(q, 0, 0, 1.)])[seen(q)]) for q in Ls]; return i
    Image.fromarray(up(np.vstack([on(L), on(r[0], r[1]), on(r[2], r[3])]), 2)).save(sys.argv[1])
