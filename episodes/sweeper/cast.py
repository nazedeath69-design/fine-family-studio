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
# iris (colour, shade), how open, slant of the eye (+ = sharp, outer corner up), brow thickness, lashes, own mark
EYES = dict(kaen=('glow', .46, .72, 0, 1, 0, ''), aldric=('jean', .66, 1., 0, 1.5, 0, ''), seris=('leaf', .72, .92, 1, 1, 1, 'lips'), voss=('wood', .55, .74, 0, 1.6, 0, 'scar'), mirelle=('wood', .66, 1.15, 0, .8, 1, 'blush'), gao=('wood', .5, .85, 1, 1.4, 0, ''))
# mood: how open the eyes, brows (inner end up +, down -), brows raised, mouth
MOOD = dict(calm=(1, 0, 0, 'line'), smile=(.9, .2, .6, 'smile'), angry=(.85, -1, -.3, 'grit'), fear=(1.35, 1, 1.4, 'open'), shout=(1.1, -.8, .4, 'shout'), pain=(.45, -.9, -.6, 'grit'), sad=(.75, 1, .2, 'line'), cold=(.7, -.45, -.2, 'line'), aim=(.8, -.6, -.2, 'line'), talk=(.95, .1, .5, 'open'))
MOOD.update({k: MOOD[v] for k, v in dict(sad='sad', hurt='fear', cry='shout', shock='fear', rage='shout', strain='pain', worry='fear', guilt='sad', sneer='cold', focus='aim', joy='smile', relief='smile', grim='cold').items() if v in MOOD})   # the finer feelings of anime.py, as near as pixels get
def features(L, n, q, s, d, who, p, c, li):   # the face, set pixel by pixel: whites, iris, glint, lids, brows, nose, mouth. p: mood, look (-1 back .. 1 ahead, -1 down .. 1 up), blink
    ir, ish, op, slant, bt, lash, mark = EYES.get(who, ('wood', .55, .95, 0, 1, 0, '')); eye = p.get('eye', 1); mood = p.get('mood') or ('fear' if eye > 1.25 and who != 'kaen' else 'calm'); mo, tilt, rise, mouth = MOOD[mood]; lx, ly = p.get('look', (.35, 0)); shut = p.get('blink') or eye < .15
    if eye < 1: op = min(op, max(.5, eye + .15))
    if who == 'kaen' and eye > 1.25: op = 1.05
    def dot(x, y, w, h, mat, v, glow_=0.):   # x runs forward from the middle of the feature
        x0 = x if d > 0 else -x - w; a, b = int(PAD + X + x0), int(PAD + Y + y); box = (slice(max(0, b), max(0, b + int(h))), slice(max(0, a), max(0, a + int(w)))); L.m[box] = MATS[mat]; L.s[box] = np.clip(v * li, .02, .98); L.e[box] = glow_ * li
    one = max(1, round(s * .62))
    for ex, w_ in ((1.3, 3.5), (6.5, 2.7)):
        X, Y = (round(float(v)) for v in n.at(q(ex, .6))); w = max(2, round(w_ * s)); h = min(round(w * 1.3) + 1, max(1 if op * mo < .6 else 2, round(3.1 * s * op * mo))); x0 = -(w // 2); y0 = -(h // 2); near = ex < 4; closed = shut or (mood == 'aim' and near)
        if closed: dot(x0, one // 2, w, one, 'void', .4)
        else:
            dot(x0, y0, w, h, 'white', .90, .86); iw = max(1, round(w * .56)); ih = h; ix = round((w - iw) * (.5 + .5 * lx)); iy = round(-ly * s * .8); dot(x0 + ix, max(y0, y0 + iy), iw, ih - abs(iy) if ih > abs(iy) + 1 else ih, ir, ish, ish * .92)
            if iw >= 3: r = max(1, round(iw * .45)); dot(x0 + ix + (iw - r) // 2, y0 + iy + max(1, (h - r) // 2), r, r, 'void', .3)
            elif iw == 2: dot(x0 + ix + 1, y0 + max(0, h // 2), 1, max(1, h // 2), 'void', .3)
            if h > 2: dot(x0 + ix, y0 + iy + (h > 4), one, one, 'white', .98, .98)
            dot(x0 - (lash or not near), y0 - one, w + 1, one, 'void', .4)                                        # upper lid
            if slant and w > 2: dot(x0 - 1 if near else x0 + w - 1, y0 - one - (s > 1), 1 + (s > 1), one, 'void', .4)
            if s > 1.5: dot(x0 + 1, y0 + h, w - 2, 1, 'skin', .42)
        bw = max(2, round((w_ + .9) * s)); by = min(-(h // 2) - one - max(1, round(1.3 * s)), -round(3.2 * s)) - round(rise * s * .8); inner = 1 if near else -1; t = max(1, round(bt * s * .58))
        for a in range(bw): u = (a / max(1, bw - 1) * 2 - 1) * inner; dot(-(bw // 2) + a, by - round(tilt * u * s * .85), 1, t, c['hair'], .22 if who != 'aldric' else .34)
    X, Y = (round(float(v)) for v in n.at(q(5.0, -2.8))); dot(0, 0, one, max(1, round(1.3 * s)), 'skin', .50); dot(-one if s > 1 else 0, max(1, round(1.2 * s)), one * 2, max(1, one // 2 + (s > 2)), 'skin', .42)
    X, Y = (round(float(v)) for v in n.at(q(4.4, -6.2))); w = max(2, round(3.4 * s)); x0 = -(w // 2); lip = ('red', .46) if mark == 'lips' else ('plum', .34)
    if mouth == 'line': dot(x0, 0, w, one, *lip)
    if mouth == 'smile': dot(x0, 0, w, one, *lip); dot(x0 + w - 1, -one, one, one, *lip); dot(x0 - (one > 1), -one, one, one, *lip)
    if mouth == 'grit': dot(x0, -one, w, one * 3, 'void', .3); dot(x0 + (w > 3), 0, w - 2 * (w > 3), one, 'white', .8, .7)
    if mouth in ('open', 'shout'): big = mouth == 'shout'; w = max(2, round((3.4 if big else 2.3) * s)); h = max(2, round((3.1 if big else 2.1) * s)); dot(-(w // 2), -(h // 3), w, h, 'void', .3); w > 3 and dot(-(w // 2) + 1, -(h // 3), w - 2, one, 'white', .82, .7); h > 4 and dot(-(w // 2) + 1, h - h // 3 - 1 - one // 2, w - 2, one, 'red', .5)
    if mark == 'scar' and s > .9: X, Y = (round(float(v)) for v in n.at(q(.4, -3.4))); [dot(a, a, 1, one, 'skin', .93) for a in range(max(2, round(2.6 * s)))]
    if mark == 'blush' and s > .7: X, Y = (round(float(v)) for v in n.at(q(.6, -3.0))); dot(-round(s), 0, max(2, round(2.4 * s)), one, 'red', .72); X, Y = (round(float(v)) for v in n.at(q(7.2, -3.0))); dot(0, 0, max(1, round(1.2 * s)), one, 'red', .72)
def fig(L, x, y, s, who='kaen', p=REST, d=1, li=1., light=(-.5, -.8), aura=0.):
    """100 units tall, s px a unit, soles at (x, y). hands (nh, fh) and feet (nf, ff) are targets in units from the ground under him, x forward; prop 'broom' | 'sword' sits in the near hand and points to ang degrees (90 = up)"""
    s = float(s); c = {**LOOK[who], **p.get('dress', {})}; n = Pen(L, x, y, s, d, light, li); hip = np.array(p['hip'], float); up = A(90 - p['lean']); sd = np.array((up[1], -up[0])); nk = hip + up * 31; T = hip + up * 27; w = p['wind']; b = c['b']; tight, up_hem, wd, legs = c.get('tight'), c.get('hem', 0), c.get('wide', 1.), c.get('legs')   # dress: tight sleeves with bracers, a tunic instead of a robe, shoulders, trousers
    def leg(f, o, dk):
        f = np.array(f, float) + (0, 3.5); k, f = _bend(hip + sd * o, f, 23, 23, 1); n.paint(n.limb([hip + sd * o, k, f + (0, 3)], (6.2, 4.6, 3.4) if legs else (6.5, 5.2, 3.6)), legs or (c['trim'] if who == 'kaen' else c['robe']), (.44 if legs else b - .14) - dk, 4)
        if legs: v = (k - f) / max(1e-6, np.hypot(*(k - f))); n.paint(n.limb([f + v * 2, f + v * 11, f + v * 13], (3.4, 4.2, 4.6)), c.get('greave', c['boots']), c.get('gb', .46) - dk, 2.5); n.paint(n.limb([f + v * 12.4 - (4, 0), f + v * 12.4 + (4.4, 0)], (1.3, 1.3)), c['trim'], .58 - dk, 1)
        n.paint(n.limb([f + (0, 6), f, f + (0, -.5), f + (6.5, -1.2)], (3.6, 3.4, 3., 2.)), c['boots'], .42 - dk, 2.5)
    def arm(h, o, dk):
        e, h = _bend(T + sd * o, h, 17, 17, -1); v = (h - e) / max(1e-6, np.hypot(*(h - e))); m = np.array((-v[1], v[0]))
        if tight:
            n.paint(n.limb([T + sd * o, e, h - v * 5], (5. * wd, 4.1, 3.3)), c['robe'], b + .02 - dk, 3); n.paint(n.limb([e + v * 5.5, h - v * 3.4], (4., 3.3)), c['cuff'], c.get('cb', .5) - dk, 2); n.paint(n.limb([e + v * 5.8 + m * 3.6, e + v * 5.8 - m * 3.6], (1.1, 1.1)), c['trim'], .62 - dk, 1)
        else:
            n.paint(n.limb([T + sd * o, e, e + v * 12], (5.4, 5.2, 5.6)), c['robe'], b + .02 - dk, 4); drop = e + v * 12; hang = np.array((-.25 * w, -1.)) * (9 + 1.5 * abs(w))
            n.paint(n.mask([[drop + m * 4.6, drop - m * 4.6, drop - m * 3 + hang, e + v * 3 + hang * .75, e]]), c['robe'], b - .04 - dk, 4); n.paint(n.limb([drop + v * 1.5 + m * 4.6, drop + v * 1.5 - m * 4.6], (1.2, 1.2)), c['trim'], .62 - dk, 1)
        n.paint(n.limb([h - v * 4, h], (2.4, 2.8)), 'skin', .68 - dk, 2.4); return h
    if p.get('behind'): p['behind'](n, hip, up, sd, w)   # a cape
    # behind: far arm, tail of hair, far leg
    head = nk + A(90 - p['lean'] - p['head']) * (11.6 if p.get('dress') else 13); hu = A(90 - p['lean'] - p['head']); hs = np.array((hu[1], -hu[0])); q = lambda a, e: head + hu * 1.2 + (hs * a + hu * e) * 1.14   # heads a little larger than life: a face has to be read from far away
    fh = arm(p['fh'], 3, .12)
    if c.get('tail', who != 'pupil'): n.paint(n.limb([q(-6, 9), q(-11, 0) + (-2 * w, 0), q(-13, -14) + (-6 * w, 2 * abs(w)), q(-12, -27) + (-12 * w, 5 * abs(w))], (4, 4.6, 3.8, .6)), c['hair'], .60, 3, .26)
    leg(p['ff'], 2, .10); leg(p['nf'], -2, 0)
    # robe: skirt open in front, hem swings
    kx = (p['nf'][0] + p['ff'][0]) / 2; sp = abs(p['nf'][0] - p['ff'][0]) / 2; low = (13 + up_hem) * np.clip((hip[1] - 9) / 18, .12, 1) + max(0., hip[1] - 52); lay = lambda q_: np.array((q_[0] + max(0., 1.6 - q_[1]) * .8, max(1.6, q_[1]))); hem = lambda a: np.array((kx + a - 3 * w, low + 1.3 * np.sin(a * .9 + w * 3)))
    kn = [(_bend(hip + sd * o_, np.array(f_, float) + (0, 3.5), 23, 23, 1), f_) for f_, o_ in ((p['nf'], -2), (p['ff'], 2)) if f_[1] < 26]; edge = [hip + sd * 8.5 + up * 3, hip - sd * 8 + up * 3, hip + sd * 9.5, hip - sd * 9] + [hem(a_) for a_ in (9 + .5 * sp, 4, -3, -10 - .5 * sp)]
    for (k_, f_), _ in kn if not up_hem else (): g_ = k_ + (f_ - k_) * np.clip((k_[1] - low) / max(4., k_[1] - f_[1]), 0, 1); edge += [k_ + (6.5, 2), k_ + (3, 6), k_ - (6, 0), (g_[0] + 7, max(low, g_[1])), (g_[0] - 7, max(low, g_[1]))]
    sk = n.mask([hull(edge)]); n.paint(sk, c['robe'], b, 7, .26)
    for a in (-6, -1, 5): L.add(n.limb([hip + sd * a * .7 - (0, 4), hem(a * 1.3) + (0, 2)], (.5, .9)) & sk, -.13)
    e = sk & ~sh(sk, 0, -max(1, round(2 * s))); L.put(e, c['trim'], .52 * li)
    if who == 'kaen': pt = n.mask([[hip + sd * 1 - (0, 14), hip + sd * 8 - (0, 15), hip + sd * 7 - (0, 23), hip - (0, 22)]]) & sk; L.put(pt, 'wood', .46 * li)
    ws = 7.2 if p.get('dress') else 8.5; to = n.mask([[nk + sd * 4, T + sd * 8 * wd, hip + sd * ws + up * 9, hip + sd * 8.5, hip - sd * 8.5, hip - sd * ws + up * 9, T - sd * 8 * wd, nk - sd * 4.5]]); n.paint(to, c['robe'], b + .05, 7, .26)
    n.paint(n.limb([nk + sd * 4.5, T + sd * 2 - up * 6, hip - sd * 1 + up * 8], (1.7, 1.7, 1.5)) & grow(to), c['trim'], .66, 1.5); L.put(n.mask([[nk + sd * 5, nk - sd * 1, T + sd * 3 - up * 5]]) & grow(to), 'skin', .55 * li)
    n.paint(n.limb([hip - sd * 8.4 + up * 5, hip + sd * 8.4 + up * 5], (2.6, 2.6)), c['sash'], .50, 2); n.paint(n.limb([lay(q_) for q_ in ((hip + sd * 4 + up * 4, hip + sd * 5 - (1.5 * w, 9), hip + sd * 5 - (5 * w, 18)) if hip[1] > 22 else (hip + sd * 4 + up * 4, hip + (10, 2), hip + (15, -3)))], (1.6, 1.8, 1.4)), c['sash'], .46, 1.5)
    # head, three quarters
    n.paint(n.limb([nk - up * 2, nk + up * 4], (3.6, 3.4)), 'skin', .50, 2); fc = n.mask([[q(*v) for v in ((-6, 6), (-5, -4), (0, -9.6), (3.5, -10.4), (6.6, -8.4), (8.6, -2), (8.8, 6), (4, 10), (-3, 10))]]); n.paint(fc, 'skin', .74, 5, .16)
    L.put(n.limb([q(-4.4, -1), q(-4.6, 1.5)], (1.5, 1.6)), 'skin', .56 * li)
    n.paint(n.mask([[q(*v) for v in ((-8.6, -3), (-9.8, 5), (-7.5, 13), (0, 16.4), (7, 14), (10, 7.4), (8.8, 5), (6.6, 8.6), (3.8, 6), (2, 9), (-1, 5.6), (-3, 7), (-4.2, -2), (-6, -5))]]), c['hair'], .60, 5, .30)
    if s > .45: features(L, n, q, s, d, who, p, c, li)   # after the hair, so a fringe never hides the eyes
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
    if p.get('top'): p['top'](n, hip, up, sd)   # a shoulder plate over the near arm
    if p.get('cuff'): c0 = h - (h - e) / max(1e-6, np.hypot(*(h - e))) * 5; n.paint(n.limb([c0 + (0, 2.6), c0 - (0, 2.6)], (1.5, 1.5)), 'metal', .7, 1); [L.put(n.limb([lay(c0 + (-.9 * w * i, -2.4 - 2.6 * i)), lay(c0 + (-.9 * w * i - .3, -3.6 - 2.6 * i))], (.9, .9)), 'metal', .75 - .18 * (i % 2)) for i in range(1, 5)]   # the broken chain of a thousand years
    if s > 1: outline(L)
    return n.at(h + v * 50), n.at(h), n.at(h + v * 8)
def flame(L, x, y, h, glow_=.95):   # the ember on his brow
    k = shape(L, [(x, y - h), (x + h * .38, y - h * .1), (x + h * .26, y + h * .42), (x, y + h * .55), (x - h * .28, y + h * .4), (x - h * .34, y - .05 * h), (x - h * .1, y - h * .35)]); L.put(grow(k) & ~k, 'wood', .55); L.put(k, 'glow', .62, .62 * glow_); L.put(shape(L, [(x, y - h * .4), (x + h * .18, y + h * .1), (x, y + h * .42), (x - h * .18, y + h * .1)]), 'glow', .9, glow_)
FACE = {}
def face(who='kaen', lid=.45, look=0, mouth=0, power=0., brow=0., x=0, y=0):
    """close-up, chin about (240 + x, 214 + y). lid 0 shut .. 1 wide; mouth 0 shut, 1 half, 2 open, 3 the smallest smile, 4 corners down, 5 teeth set, 6 roar, 7 trembling; power 0..1 = gold in his eyes; brow + raised (fear), - pressed (anger)"""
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
    if mouth in (0, 3, 4, 7): u = 3 if mouth == 3 else 0; L.put(strand(L, J(*{3: ((-13, 185), (-4, 187.5), (5, 187), (14, 183)), 0: ((-13, 187.6), (-4, 186.8), (5, 186.8), (14, 187.8)), 4: ((-13, 191), (-5, 186.6), (5, 186.2), (14, 191.4)), 7: ((-11, 188.6), (-6, 185.6), (-1, 188.2), (4, 185.6), (10, 189))}[mouth])), 'plum', S(2)); L.put(strand(L, J((-6, 193), (6, 193))), 'skin', S(4)); u and L.put(L.rect(c + 15, 182, 2, 3), 'skin', S(4))
    elif mouth in (5, 6):   # 5 = teeth set, 6 = everything he has got
        h = 0 if mouth == 5 else 1; k = shape(L, J(*(((-15, 179), (0, 183), (15, 178), (15, 195), (0, 206), (-14, 196)) if h else ((-13, 186), (0, 182), (14, 185.4), (15, 192.6), (0, 190), (-14, 193))))); part(L, k, 'plum', 2); q = k & sh(k, 0, 1) & sh(k, 0, -1) & sh(k, 1, 0) & sh(k, -1, 0); L.put(q & ((L.yy < 187) | (L.yy > 200) | (h == 0)), 'white', S(6)); h or L.put(strand(L, J((-13, 187), (0, 188.4), (13, 186.4))) & q, 'plum', S(3)); h and L.put(q & L.ell(c, 199, 8, 4) & (L.yy <= 200), 'red', S(4)); [L.put(strand(L, J((s_ * 19, 170), (s_ * 23, 178), (s_ * 22, 188))), 'skin', S(4)) for s_ in (-1, 1)]
    else: k = shape(L, J((-11, 184), (0, 182), (11, 184), (8, 189 + 6 * (mouth - 1)), (0, 192 + 8 * (mouth - 1)), (-8, 189 + 6 * (mouth - 1)))); part(L, k, 'plum', 2); L.put(k & (L.yy < 187), 'white', S(6)); L.put(strand(L, J((-6, 199 + 7 * (mouth - 1)), (6, 199 + 7 * (mouth - 1)))), 'skin', S(4))
    # eyes: long and narrow; gold when he stops pretending
    for sd in (-1, 1):
        X, Y = c + sd * 23, 141; U = lambda *p: [(X + sd * a, Y + b) for a, b in p]; up_ = 2 + 11 * lid; dn = 3 + 3.5 * lid; op = shape(L, U((-13, 4), (-6, -up_ * .8), (3, -up_), (12, -up_ * .65), (17, -2.5), (8, dn), (-5, dn))) if lid > .05 else L.xx > 1e5
        L.put(op, 'white', S(6 if sd > 0 else 5)); L.put(op & ~sh(op, 0, 3), 'white', S(4)); ir = 8.4 if lid < .85 else 6.4; ix = X + look + sd; I = op & L.ell(ix, Y - 1, ir, ir + 1.6); L.put(I, 'void', S(2)); J_ = I & L.ell(ix, Y - 1, ir - 1.4, ir)
        L.put(J_, 'wood' if g else 'glow', S(4) if g else S(1 + 2.5 * power), 0 if g else .22 + .5 * power); L.put(J_ & (L.yy > Y + 1), 'wood' if g else 'glow', S(5) if g else S(3 + 2 * power), 0 if g else .3 + .6 * power); L.put(op & L.ell(ix, Y - 1, 3.2 - 1.4 * power, 4.2), 'void', S(1)); L.put(op & L.rect(ix + 2, Y - 6, 3, 3), 'white', S(7), .9)
        if lid > .05: k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, sd, -2) | sh(op, sd * 2, -1)) & ~op & (L.yy < Y + 1); L.put(k, 'void', S(2)); L.put(sh(op, 0, 1) & ~op & (L.yy > Y + 2), 'skin', S(3)); L.put(sh(k, 0, -4) & ~k & ~op, 'skin', S(4))
        else: k = lock(L, U((-13, 1), (0, 5), (16, -1)), 3.4, .4, .4); L.put(k, 'void', S(2)); L.put(strand(L, U((-10, -6), (2, -8), (14, -5))), 'skin', S(4))
        b = 9 * brow; L.put(lock(L, [(X - sd * 15, Y - 17 - b), (X + sd * 2, Y - 22 - .2 * b), (X + sd * 19, Y - 18 + .4 * b)], 5.4, .15, .7), hair, S(4))
    brow <= -.5 and [L.put(strand(L, J((s_ * 5, 122), (s_ * 3.4, 128), (s_ * 4.4, 134))), 'skin', S(3)) for s_ in (-1, 1)]; brow >= .5 and [L.put(strand(L, J((-15, y_), (0, y_ - 1.6), (15, y_))), 'skin', S(4)) for y_ in (105, 111)]   # the brow tells it first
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
