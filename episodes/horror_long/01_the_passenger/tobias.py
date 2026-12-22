# Tobias Marsh in three ages: 'driver' (cap, uniform, 35), 'coat' (the first nights: thinner, black coat, bare head), 'long' (many years later: the Passenger of the Shorts).
# His eyes are the same in all three: hazel green, heavy lids that fall to the outside, small bags, a mole under the one on screen left. Lit from the LEFT like the Passenger.
#   seated(pose, age)    feet y 251, middle x 283 (the right half of the bench). poses: still, down, grip, look, sad, hat
#   standing(pose, age)  feet y 251, middle x 240. poses: stand, case, look, down, hat, back, walk0..walk7, run0..run7 (these face RIGHT, flip() for left; one pose further = 6 px walking, 12 px running)
#   bust(mood, age, mouth=0, eyes=(0, 0), lid=None)  chin y 164, eyes y 104, middle x 240. moods: see MOODS; lid: open, low, half, shut, wide, down
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
from functools import lru_cache
wr, pg = tall('wren'), tall('passenger')
S, crv, grow, shape, part, tone, step, lock, strand, bmp = wr.S, wr.crv, wr.grow, wr.shape, wr.part, wr.tone, wr.step, wr.lock, wr.strand, wr.bmp
GY, LEFT = 250, (-.62, -.78)
def tube(L, pts, mat, n, amp=1.4, ink=True):   # wren.tube, lit from the left and worked out only where the limb is (20 times quicker)
    c = np.array(crv([p if len(p) > 2 else (*p, 5) for p in pts], False, 14), np.float32); m = c[:, 2].max() + 3; h, w = L.m.shape
    y0, y1 = [int(np.clip(v + PAD, 0, h)) for v in (c[:, 1].min() - m, c[:, 1].max() + m)]; x0, x1 = [int(np.clip(v + PAD, 0, w)) for v in (c[:, 0].min() - m, c[:, 0].max() + m)]; k = np.zeros((h, w), bool)
    if y1 <= y0 or x1 <= x0: return k
    q = slice(y0, y1), slice(x0, x1); ox = (L.xx[q][..., None] - c[:, 0]) / c[:, 2]; oy = (L.yy[q][..., None] - c[:, 1]) / c[:, 2]; d = ox * ox + oy * oy; i = d.argmin(-1)[..., None]
    g = lambda a: np.take_along_axis(a, i, -1)[..., 0]; k[q] = g(d) <= 1; v = np.zeros((h, w), np.float32); v[q] = g(ox) * LEFT[0] + g(oy) * LEFT[1]
    if ink: L.put(grow(k) & ~k, 'void', S(2))
    L.put(k, mat, S(np.clip(np.round(n + amp * v), 1, 7))); return k
def ink(L): return wr.ink(L)
def remat(L, a, b, d=0, k=True):   # the same painting in another material, d ramp steps lighter
    q = (L.m == MATS[a]) & k; L.m[q] = MATS[b]; L.s[q] = np.clip(L.s[q] + d / 8, .06, .94); return L

# ================================================================== small whole figures
CLOTH = dict(driver=('jean', 3), coat=('coat', 5), long=('coat', 5)); LEG = dict(driver=('jean', 2), coat=('coat', 3), long=('coat', 3))
EK = dict(K=('void', 2), W=('white', 5), V=('white', 6), D=('leaf', 2), G=('leaf', 6), S=('skin', 4), B=('skin', 3))
EYES_S = dict(open=('KKKK', 'VDGV', '.DD.', '.SS.'), look=('KKKK', 'DGVV', 'DD..', '.SS.'), right=('KKKK', 'VVDG', '..DD', '.SS.'), down=('....', 'KKKK', '.DD.', '.SS.'), shut=('....', 'SSSS', 'KKKK', '.SS.'))
def brown(L, k, n): L.put(k, 'wood', S(n))
def head_s(L, x, y, age, look='open', sad=0):   # x middle, y chin; the same size as Wren's small head, longer and with a jaw
    if age == 'long':
        L.put(L.rect(x - 7, y - 5, 15, 9) & (L.m == 0), 'coat', S(1)); z = Layer(); pg.bits(z, x - 7, y - 17, pg.FACE_S, 'pale'); k = z.m > 0; L.put(grow(k) & ~k, 'void', S(2)); L.put(k, 'pale', z.s)
        for ex in (x - 4, x + 2): L.put(L.rect(ex, y - 13, 3, 1), 'void', S(1)); L.put(L.rect(ex + (look == 'right') * 2 + (look == 'open'), y - 12, 1, 1), 'leaf', S(6 if look not in ('down', 'shut') else 2))   # his eyes, two green sparks under the brim
        pg.small_hat(L, x, y - 20, 21, 10, 19); return
    P = lambda pts: L.poly([(x + a, y + b) for a, b in pts]); fx = x + dict(look=-2, right=2).get(look, 0)
    part(L, P([(-5, -5), (5, -5), (5, 3), (0, 6), (-5, 3)]), 'skin', 3)
    k = part(L, P([(-11, -26), (11, -26), (11, -12), (9, -7), (-9, -7), (-11, -12)]), 'wood', 2)
    for sd in (-1, 1): e = part(L, P([(sd * 9, -15), (sd * 12, -15), (sd * 11, -9), (sd * 9, -9)]), 'skin', 5 if sd < 0 else 4)
    f = part(L, P([(-9, -23), (-9, -9), (-7, -3), (-3, 0), (3, 0), (7, -3), (9, -9), (9, -23)]), 'skin', 6)
    tone(L, f & (L.xx > x + 4), 5); tone(L, f & (L.xx > x + 7), 4); tone(L, f & (L.yy < y - 16), 5); tone(L, f & L.rect(fx - 7, y - 9, 3, 3), 7)
    j = f & (L.yy > y - 6) & (np.abs(L.xx - fx) + (L.yy - y + 6) * .5 > 3); step(L, j & ((L.xx + L.yy).astype(int) % 2 == 0), -1)   # stubble
    for ex in (fx - 6, fx + 3): bmp(L, ex, y - 15, EYES_S[look], EK)
    for sd in (-1, 1):   # brows, inner ends up when he is sad
        a = fx + sd * 4.5; brown(L, L.rect(a - 1.5 + (sd > 0) * .5, y - 17, 4, 1), 2)
        if sad: q = L.rect(a + (-1.5 if sd > 0 else .5), y - 18, 2, 1); brown(L, q, 2); L.put(sh(q, 0, 1), 'skin', S(5))
    L.put(L.rect(fx, y - 11, 1, 4), 'skin', S(7)); L.put(L.rect(fx + 1, y - 10, 1, 4), 'skin', S(4)); L.put(L.rect(fx - 1, y - 7, 3, 1), 'skin', S(3)); L.put(L.rect(fx - 2, y - 4, 5, 1), 'skin', S(2)); L.put(L.rect(fx - 1, y - 2, 3, 1), 'skin', S(6))
    for sd in (-1, 1): brown(L, P([(sd * 10, -24), (sd * 7, -24), (sd * 8, -14), (sd * 10, -13)]), 3 if sd < 0 else 2)
    if age == 'driver': cap_s(L, x, y - 22)
    else:   # bare head: brown, uncombed
        k = part(L, P([(-11, -16), (-12, -24), (-8, -31), (-2, -33), (5, -32), (10, -28), (12, -21), (11, -15), (8, -20), (5, -19), (2, -22), (-3, -18), (-6, -21), (-9, -18)]), 'wood', 3); tone(L, k & (L.xx > x + 5), 2)
        for p in ([(-8, -21), (-6, -27), (0, -30)], [(-2, -21), (1, -26), (6, -28)], [(-10, -20), (-10, -26)]): tone(L, k & L.line([(x + a, y + b) for a, b in p], 1), 4)
        L.put(L.line([(x + 3, y - 33), (x + 6, y - 35)], 1) | L.line([(x - 9, y - 30), (x - 12, y - 31)], 1), 'wood', S(3))
def cap_s(L, x, y):   # driver's cap, y = band
    P = lambda pts: L.poly([(x + a, y + b) for a, b in pts])
    k = part(L, P([(-11, -3), (-15, -8), (-13, -13), (-5, -16), (5, -16), (13, -13), (15, -8), (11, -3)]), 'jean', 4); tone(L, k & (L.xx > x + 3), 3); tone(L, k & (L.xx > x + 10), 2); tone(L, k & (L.xx < x - 4) & (L.yy < y - 10), 5); step(L, k & (L.yy > y - 6), -1)
    k = part(L, P([(-11, -4), (11, -4), (11, 0), (-11, 0)]), 'red', 4); tone(L, k & (L.xx > x + 4), 3)
    k = part(L, P([(-11, 0), (11, 0), (9, 3), (4, 4), (-4, 4), (-9, 3)]), 'void', 6); L.put(k & (L.yy < y + 2) & (L.xx < x + 1) & (L.xx > x - 8), 'metal', S(5))
    bmp(L, x - 2, y - 8, ('.GG.', 'GHGG', 'GGGG', '.GG.'), dict(G=('glow', 3), H=('glow', 5)))
def shoe(L, x, y, d=0):   # y = ground; d = 1 side view, toe to the right
    k = part(L, L.poly([(x - 5, y - 5), (x + 3, y - 5), (x + (10 if d else 6), y - 2), (x + (10 if d else 6), y), (x - 6, y), (x - 6, y - 3)]), 'void', 6); L.put(k & (L.yy < y - 3), 'coat', S(5)); L.put(k & (L.yy >= y), 'void', S(2))
def coat_s(L, x, y0, y1, w, age, hem=0.):   # front of jacket or coat: y0 shoulders, y1 hem, w half width; -> mask
    mat, n = CLOTH[age]; dr = age == 'driver'; r = 2 if dr else 3; hw = w - 2 if dr else w + 1
    pts = [(x - w, y0 + 5), (x - 7, y0), (x + 7, y0), (x + w, y0 + 5), (x + w - 2, y0 + 26), (x + hw, y1)] + ([(x - hw, y1)] if dr else [(x + hw - 5, y1 - 2), (x + hw - 8, y1 + 1), (x + 3, y1 - 1), (x - 2, y1 + 1), (x - hw + 7, y1 - 2), (x - hw + 3, y1 + 1), (x - hw, y1 - 1)]) + [(x - w + 2, y0 + 26)]
    k = part(L, L.poly(pts), mat, n); step(L, k & (L.xx < x - w * .45), 1); step(L, k & (L.xx > x + w * .4), -1); step(L, k & (L.xx > x + w * .8), -1)
    for a, m, b0 in ((-.5, -.05, .45), (.45, .06, .5), (-.1, -.02, .7)): q = k & L.line([(x + a * w, y0 + (y1 - y0) * b0), (x + a * w + m * (y1 - y0), y1)], 1); step(L, q, -1); step(L, k & sh(q, -1, 0), 1)
    L.put(L.poly([(x - 5, y0), (x + 5, y0), (x + 1, y0 + (15 if dr else 11))]), 'white', S(6)); L.put(L.poly([(x + 2, y0), (x + 5, y0), (x + 1, y0 + 12)]), 'white', S(4))
    if dr: L.put(L.poly([(x - 1, y0 + 2), (x + 1, y0 + 2), (x + 2, y0 + 12), (x, y0 + 15), (x - 2, y0 + 12)]), 'coat', S(4))
    for sd in (1, -1): q = part(L, L.poly([(x + sd * 5, y0 - 3), (x + sd * 9, y0 + 2), (x + sd * 8, y0 + 9), (x + sd * 1, y0 + 17), (x + sd * 4, y0 + 5)]), mat, n + (sd < 0)); tone(L, q & ~sh(q, 1, 1), n + 1 + (sd < 0))
    L.put(L.line([(x + 1, y0 + 17), (x + 1, y1)], 1) & k, 'void', S(3))
    if dr:
        for yy in (y0 + 21, y0 + 28, y0 + 35):
            for a in (-5, 5): L.put(L.rect(x + a, yy, 2, 2), 'glow', S(4 if a < 0 else 3)); L.put(L.rect(x + a, yy, 1, 1), 'glow', S(6 if a < 0 else 4))
        for i in range(8): L.put(L.rect(x - 11 + i, y0 + 24 + round(2.4 * np.sin(i / 7 * np.pi)), 1, 1), 'glow', S(3 + i % 2))   # watch chain
    else:
        for i, yy in enumerate(range(y0 + 22, y1 - 8, 12)): L.put(L.rect(x + 3, yy, 2, 2), *(('glow', S(2)), ('red', S(4)), ('paper', S(5)))[i % 3])
    return k
def hand_s(L, x, y, age, dark=0):   # small relaxed hand, y = wrist
    m, n = ('pale', 5) if age == 'long' else ('skin', 6); ln = 11 if age == 'long' else 7
    k = part(L, L.poly([(x - 3, y), (x + 3, y), (x + 3, y + ln - 2), (x + 1, y + ln), (x - 2, y + ln), (x - 4, y + 4)]), m, n - dark); step(L, k & (L.xx > x + 1), -1)
    for a in (-1, 1): step(L, L.rect(x + a, y + 4, 1, ln - 5) & k, -2)
def arm_s(L, pts, age, dark=0, hand=True, cuff=True):   # sleeve through (x, y): shoulder, elbow, wrist
    mat, n = CLOTH[age]; r = (4.6, 4.6, 4.) if age == 'driver' else (4., 4.2, 4.)
    tube(L, [(x, y, a) for (x, y), a in zip(pts, r)], mat, n + 1 - dark, 1.2); x, y = pts[-1]
    if cuff: L.put(L.rect(x - 3, y + 2, 7, 2), 'white', S(6 - dark)); L.put(L.rect(x - 4, y, 9, 1), 'glow' if age == 'driver' else mat, S(3) if age == 'driver' else S(n - 2))
    if hand: hand_s(L, x, y + 4, age, dark)
def case_s(L, x, y):   # Elsie's suitcase, small; x middle, y = ground: people.py's own if it is there
    try: import people; q = people.suitcase(); ys, xs = np.where(q.m > 0); o = merge((q, round(x - (xs.min() + xs.max()) / 2 + PAD), round(y - ys.max() + PAD))); k = o.m > 0; L.m[k] = o.m[k]; L.s[k] = o.s[k]; L.e[k] = 0
    except Exception: pg.suitcase(L, round(x) - 12, round(y) - 19, 24, 19)
@lru_cache(None)
def _seated(pose, age):
    if age == 'long' and pose in ('still', 'point'): return lift(pg.seated(pose))
    L = Layer(); x = 283; mat, n = LEG[age]; look = dict(down='down', grip='down', look='look', sad='open', right='right').get(pose, 'open'); dr = age == 'driver'; lg = age == 'long'; y0 = 172 - 5 * lg; dip = 2 * (pose in ('down', 'grip'))
    for sd in (1, -1):   # shins, shoes, thighs that come towards us
        kx = x + sd * 9; tube(L, [(kx, 220, 5), (kx, 232, 4.6), (kx, 246, 4.2)], mat, n + 1, 1.2); shoe(L, kx + (sd > 0), GY)
        k = part(L, L.poly([(x + sd, 208), (x + sd * 13, 208), (x + sd * 16, 219), (x + sd * 15, 227), (x + sd * 11, 229), (x + sd * 5, 229), (x + sd * 2, 224)]), mat if dr else 'coat', n + 2 if dr else 5); step(L, k & (L.yy > 224), -2); step(L, k & (L.xx > kx + 2), -1); step(L, k & (np.abs(L.yy - 221) < 1) & (np.abs(L.xx - kx) < 5), 1)
    coat_s(L, x, y0, 214, 15 if dr else 14, age)
    if not dr:   # the coat falls open over the knees
        for sd in (1, -1): k = part(L, L.poly([(x + sd * 9, 212), (x + sd * 17, 212), (x + sd * 19, 236), (x + sd * 15, 238), (x + sd * 13, 228)]), 'coat', 4 + (sd < 0)); step(L, k & (L.xx > x + 16), -1)
    if pose == 'grip': case_s(L, x, 226)
    y = y0 + 6
    if pose == 'grip':
        for sd in (1, -1): arm_s(L, [(x + sd * 14, y), (x + sd * 19, y + 16), (x + sd * 7, y + 24)], age, sd > 0, False, False); k = part(L, L.ell(x + sd * 5, 205, 4.5, 3.5), 'skin' if not lg else 'pale', 6 - (sd > 0)); [step(L, L.rect(x + sd * 5 + a, 204, 1, 4) & k, -2) for a in (-2, 0, 2)]
    elif pose == 'hat':
        arm_s(L, [(x + 14, y), (x + 18, y + 18), (x + 10, y + 30)], age, 1); arm_s(L, [(x - 13, y), (x - 24, y + 4), (x - 20, y - 14)], age, 0, False); part(L, L.ell(x - 18, y - 21, 3.5, 4), 'pale' if lg else 'skin', 5)
    else:
        for sd in (1, -1): arm_s(L, [(x + sd * 14, y), (x + sd * 18, y + 18), (x + sd * 8, y + 32)], age, sd > 0)
    head_s(L, x, y0 - 2 + dip, age, look, pose in ('sad', 'down', 'grip', 'look')); return ink(L)
def seated(pose='still', age='driver'): return _seated(pose, age).copy()

def leg_ik(hx, hy, fx, fy, a, b):   # knee of a two-bone leg, bent forwards (to the right)
    dx, dy = fx - hx, fy - hy; d = min(np.hypot(dx, dy), a + b - .1); c = (a * a + d * d - b * b) / (2 * d); h = np.sqrt(max(0, a * a - c * c)); u = np.array([dx, dy]) / (np.hypot(dx, dy) + 1e-6); return hx + u[0] * c + u[1] * h, hy + u[1] * c - u[0] * h
def _side(kind, i, age):   # walking or running to the right, 8 poses. The planted foot moves back exactly as far as the figure moves on
    L = Layer(); x = 240; run = kind == 'run'; st, half = (.375, 18) if run else (.5, 12); lg = age == 'long'; dr = age == 'driver'; mat, n = LEG[age]; cm, cn = CLOTH[age]
    bob = round((1.6 if run else 1) * np.cos(4 * np.pi * i / 8 + (.6 if run else 0))); hy = 200 + bob + 2 * run - 4 * lg; lean = 8 if run else 3; feet = []
    for o in (.5, 0):   # far leg, near leg
        p = (i / 8 + o) % 1
        if p < st: feet.append((half - 2 * half * p / st, 0, 0))
        else: f = (p - st) / (1 - st); feet.append((-half + 2 * half * ease(f), (14 if run else 6) * np.sin(np.pi * f) ** .8, 1))
    def leg(j):
        fx, up, sw = feet[j]; an = (x + fx - 1, GY - 6 - up); kn = leg_ik(x - 1, hy, *an, 24 + 2 * lg, 24 + 2 * lg); tube(L, [(x - 1, hy, 6), (*kn, 5.2), (*an, 4)], mat, n + 1 + j, 1.2); shoe(L, round(x + fx), round(GY - up), 1)
    swing = np.cos(2 * np.pi * (i / 8)); ar = 14 if run else 7; sy = 158 + bob - 6 * lg; sx = x + lean
    def arm(d, dark, case=False):
        el = (sx + d * ar * .6 - 2, sy + 21); w = (sx + d * ar * 1.3 + (10 if run else 2), sy + (28 if run else 39)); w = (sx + d * 3, sy + 40) if case else w
        if case: case_s(L, w[0] + 1, w[1] + 27)
        arm_s(L, [(sx, sy + 5), el, w], age, dark, not case); 
        if case: part(L, L.ell(w[0], w[1] + 6, 3.6, 3.4), 'pale' if lg else 'skin', 5)
    arm(swing, 1); leg(0); leg(1); xs = [f[0] for f in feet]; lo, hi = min(xs) * .75, max(xs) * .6; hem = hy + (28 if not dr else 6)
    k = part(L, L.poly([(sx - 8, sy + 2), (sx - 3, sy - 3), (sx + 4, sy - 3), (sx + 9, sy + 4), (sx + 8, sy + 22), (x + 9, hy)] + ([(x + 9, hem), (x - 9, hem)] if dr else [(x + 8 + hi, hem - 2), (x + 2 + hi * .4, hem), (x - 3, hem - 3), (x - 6 + lo * .6, hem + 1), (x - 11 + lo, hem - 3 - 2 * run)]) + [(x - 9, hy), (sx - 10, sy + 20)]), cm, cn)
    step(L, k & (L.xx < x + (L.yy < hy) * lean * .6 - 5), 1); step(L, k & (L.xx > x + 5), -1)
    for a in (-4, 2): q = k & L.line([(x + a, hy - 4), (x + a + (lo if a < 0 else hi) * .5, hem)], 1); step(L, q, -1)
    if dr: [L.put(L.rect(sx + 6, sy + yy, 2, 2), 'glow', S(4)) for yy in (14, 21, 28)]
    arm(-swing, 0, not run and not dr); head_side(L, sx + 2, sy - 3, age, run); return ink(L)
def head_side(L, x, y, age, run=False):   # profile to the right, y chin
    if age == 'long': head_s(L, x, y, age, 'right'); return
    P = lambda pts: L.poly([(x + a, y + b) for a, b in pts]); part(L, P([(-6, -6), (3, -6), (3, 7), (-6, 7)]), 'skin', 4)
    f = part(L, P([(-8, -24), (8, -24), (9, -15), (12, -9), (9, -7), (10, -5), (9, -3), (9, 0), (3, 1), (-4, -3), (-8, -8)]), 'skin', 5); tone(L, f & (L.xx > x + 5), 6); tone(L, f & (L.yy > y - 4) & ((L.xx + L.yy).astype(int) % 2 == 0), 4); tone(L, f & (L.xx < x - 1) & (L.yy > y - 9), 4)
    bmp(L, x + 4, y - 15, ('KKK', 'VDG', '.DD', '.SS'), EK); brown(L, L.rect(x + 4, y - 17, 5, 1), 2); L.put(L.rect(x + 6, y - 4, 4, 1), 'skin', S(2))
    k = part(L, P([(-2, -15), (1, -15), (1, -9), (-1, -9)]), 'skin', 5); L.put(L.rect(x - 1, y - 13, 1, 3), 'skin', S(3))
    k = part(L, P([(-11, -24), (3, -26), (2, -17), (-2, -16), (-3, -9), (-8, -6), (-11, -12)]), 'wood', 3); tone(L, k & (L.xx < x - 7), 4)
    if age == 'driver':
        k = part(L, P([(-12, -23), (-13, -29), (-8, -34), (3, -36), (11, -32), (10, -23)]), 'jean', 4); step(L, k & (L.xx > x + 3), -1); part(L, P([(-11, -25), (10, -25), (10, -21), (-11, -21)]), 'red', 4); part(L, P([(8, -22), (16, -19), (15, -17), (7, -19)]), 'void', 6)
    else:
        k = part(L, P([(-12, -14), (-13, -24), (-8, -31), (0, -34), (7, -32), (11, -26), (10, -20), (6, -23), (3, -20), (-2, -21), (-5, -14)]), 'wood', 3); tone(L, k & (L.xx < x - 5) & (L.yy < y - 20), 4)
        if run: L.put(P([(-10, -26), (-18, -27), (-11, -22)]) | P([(-10, -20), (-17, -19), (-11, -16)]), 'wood', S(3))
@lru_cache(None)
def _standing(pose, age):
    if pose[:4] == 'walk' or pose[:3] == 'run': return _side(pose.rstrip('0123456789'), int(pose.lstrip('walkrun') or 0) % 8, age)
    L = Layer(); x = 240; dr = age == 'driver'; lg = age == 'long'; mat, n = LEG[age]; y0 = 157 - 9 * lg; w = 17 if dr else 15; back = pose == 'back'
    for sd in (1, -1): kx = x + sd * 7; tube(L, [(x + sd * 6, 200, 6), (kx, 222, 5.2), (kx, 246, 4.4)], mat, n + 1 + (sd < 0), 1.2); shoe(L, kx + (sd > 0), GY)
    if back:
        mt, c = CLOTH[age]; hem = 206 if dr else 234; k = part(L, L.poly([(x - w, y0 + 5), (x - 7, y0), (x + 7, y0), (x + w, y0 + 5), (x + w - 2, y0 + 28), (x + w, hem), (x - w, hem), (x - w + 2, y0 + 28)]), mt, c); step(L, k & (L.xx < x - 6), 1); step(L, k & (L.xx > x + 7), -1); step(L, k & L.line([(x, y0 + 10), (x, hem)], 1), -2)
        for a in (-8, 7): step(L, k & L.line([(x + a, y0 + 34), (x + a * 1.3, hem)], 1), -1)
    else: coat_s(L, x, y0, 206 if dr else 234, w, age)
    if pose == 'hat':
        arm_s(L, [(x + w - 1, y0 + 6), (x + w + 4, y0 + 27), (x + w + 3, y0 + 45)], age, 1); arm_s(L, [(x - w + 1, y0 + 6), (x - w - 12, y0 + 8), (x - w - 5, y0 - 12)], age, 0, False); part(L, L.ell(x - w - 3, y0 - 19, 3.6, 4.2), 'pale' if lg else 'skin', 6)
    else:
        for sd in (1, -1): cs = pose == 'case' and sd > 0; [case_s(L, x + w + 6, GY - 8 - 8 * lg)] if cs else 0; arm_s(L, [(x + sd * (w - 1), y0 + 6), (x + sd * (w + 4), y0 + 27), (x + sd * (w + 3), y0 + 45)], age, sd > 0)
    if back:
        P = lambda pts: L.poly([(x + a, y0 - 6 + b) for a, b in pts])
        part(L, P([(-6, -5), (6, -5), (7, 7), (-7, 7)]), 'pale' if lg else 'skin', 4); k = part(L, P([(-10, -26), (10, -26), (11, -12), (7, -5), (-7, -5), (-11, -12)]), 'coat' if lg else 'wood', 3); tone(L, k & (L.xx < x - 5), 4)
        for a in (-5, 0, 5): tone(L, k & L.line([(x + a, y0 - 26), (x + a, y0 - 12)], 1), 2)
        if lg: pg.small_hat(L, x, y0 - 26, 21, 10, 19); remat(L, 'paper', 'coat', -1); [tone(L, L.poly([(x - 9, y0 - 38), (x - 2, y0 - 38), (x - 2, y0 - 31), (x - 9, y0 - 31)]) & (L.m == MATS['coat']), 4)]
        elif dr: cap_s(L, x, y0 - 26); L.put(L.rect(x - 3, y0 - 34, 6, 5), 'jean', S(4)); L.put(L.rect(x - 11, y0 - 25, 23, 4), 'wood', S(2)); tone(L, L.rect(x - 11, y0 - 25, 7, 4), 4)
        else: k = part(L, P([(-11, -14), (-12, -24), (-7, -31), (0, -33), (8, -31), (12, -23), (11, -13)]), 'wood', 3); tone(L, k & (L.xx < x - 4) & (L.yy < y0 - 24), 4)
        k = part(L, L.poly([(x - 9, y0 - 3), (x + 9, y0 - 3), (x + 10, y0 + 4), (x - 10, y0 + 4)]), *((CLOTH[age][0], CLOTH[age][1] + 1))); step(L, k & (L.xx > x + 4), -1)
    else: head_s(L, x, y0 - 4 + (pose == 'down') * 2, age, dict(look='look', right='right', down='down').get(pose, 'open'), pose in ('down', 'look'))
    return ink(L)
def standing(pose='stand', age='driver'): return _standing(pose, age).copy()

# ================================================================== the big portrait
CX, EY, CHIN = 240, 104, 164
# mood: (lid, brow inner lift, brow outer lift, mouth, blush of the cheeks)
MOODS = dict(calm=('open', 1, 0, 'calm'), smile=('low', 1, 1, 'smile'), laugh=('squint', 2, 2, 'laugh'), sad=('low', 4, -1, 'sad'), down=('down', 3, -1, 'sad'), guilt=('low', 4, -2, 'press'), shut=('shut', 3, -1, 'sad'), tired=('half', 2, -1, 'calm'),
             fear=('wide', 4, 1, 'part'), gone=('half', 0, -1, 'calm'), warm=('open', 3, 1, 'part'), stern=('low', -1, 1, 'press'))
LIDS = dict(open=(6.2, 6.4), low=(4.6, 6.4), half=(2, 5.5), squint=(3.5, 3), wide=(8, 7), down=(1, 6), shut=(0, 6))
def P_(L, pts): return shape(L, [(CX + a, b) for a, b in pts])
@cached
def _b_face(age):   # head without eyes, brows, mouth: painted in skin, turned pale for the last age
    L = Layer(); c = CX; thin = age != 'driver'
    if age != 'long':   # hair behind and beside
        k = part(L, P_(L, [(-45, 60), (-49, 84), (-46, 104), (-42, 112), (42, 112), (46, 104), (49, 84), (45, 60)]), 'wood', 2)
    for sd in (-1, 1):   # ears
        k = part(L, P_(L, [(sd * 41, 98), (sd * 47, 95), (sd * 52, 100), (sd * 50, 113), (sd * 45, 122), (sd * 40, 120)]), 'skin', 6 if sd < 0 else 4); tone(L, k & P_(L, [(sd * 43, 102), (sd * 47, 100), (sd * 48, 107), (sd * 44, 117)]), 4 if sd < 0 else 3)
    ck = 2 if thin else 0
    f = part(L, P_(L, [(-42, 66), (-44, 92), (-43, 112), (-40 + ck, 130), (-33 + ck, 146), (-22, 158), (-10, 164), (0, 165), (10, 164), (22, 158), (33 - ck, 146), (40 - ck, 130), (43, 112), (44, 92), (42, 66), (0, 52)]), 'skin', 6)
    tone(L, f & P_(L, [(26, 60), (22, 92), (33, 108), (28, 124), (22, 138), (14, 150), (6, 158), (0, 168), (60, 170), (60, 60)]), 5)      # planes: the far side turns away from the lamp
    tone(L, f & P_(L, [(38, 60), (37, 100), (39, 112), (31, 132), (25, 146), (10, 160), (20, 172), (60, 170), (60, 60)]), 4)
    tone(L, f & P_(L, [(-50, 50), (50, 50), (50, 84), (26, 88), (0, 85), (-26, 88), (-50, 90)]), 5)                                          # shadow of cap or hair
    for sd in (-1, 1): q = f & P_(L, [(sd * 6, 97), (sd * 12, 92), (sd * 28, 92), (sd * 34, 100), (sd * 32, 108), (sd * 20, 112), (sd * 8, 108)]); tone(L, q, 5 if sd < 0 else 4)   # deep sockets
    tone(L, f & P_(L, [(-37, 113), (-28, 116), (-17, 118), (-16, 124), (-24, 129), (-34, 124)]), 7)                                          # lit cheek bone
    tone(L, f & P_(L, [(15, 118), (25, 115), (30, 119), (24, 125), (16, 125)]), 6)
    tone(L, f & P_(L, [(-9, 154), (0, 152), (6, 155), (1, 159), (-6, 159)]), 7); tone(L, f & P_(L, [(-8, 149), (0, 151), (9, 149), (6, 153), (-6, 153)]), 5)
    if thin:   # hollow cheeks
        for sd in (-1, 1): q = f & P_(L, [(sd * 38, 122), (sd * 30, 128), (sd * 23, 142), (sd * 27, 146), (sd * 36, 136)]); step(L, q, -1)
    # nose: long, straight, a little too big, which makes him kind
    tone(L, P_(L, [(1, 92), (5, 96), (5, 112), (9, 121), (8, 127), (1, 127), (3, 118), (2, 104)]), 4); tone(L, P_(L, [(-5, 98), (0, 96), (1, 116), (-3, 118), (-5, 112)]), 6); tone(L, L.rect(c - 2, 97, 2, 20), 7); tone(L, P_(L, [(-5, 117), (0, 115), (3, 119), (0, 123), (-5, 122)]), 7)
    tone(L, strand(L, [(c - 10, 121), (c - 9, 126), (c - 4, 127), (c, 129), (c + 4, 127), (c + 9, 126), (c + 10, 121)]), 3); tone(L, L.rect(c - 6, 126, 4, 2) | L.rect(c + 3, 126, 4, 2), 1); tone(L, strand(L, [(c - 9, 118), (c - 10, 123)]), 4)
    for sd in (-1, 1):   # lines from the nose to the mouth, crow's feet: he has smiled a lot
        q = strand(L, [(c + sd * 13, 124), (c + sd * 18, 131), (c + sd * 20, 138)]) & f; step(L, q, -1); q = strand(L, [(c + sd * 34, 101), (c + sd * 39, 99)]) | strand(L, [(c + sd * 34, 104), (c + sd * 39, 106)]); step(L, q & f, -1)
    j = f & (((L.yy > 141) & (np.abs(L.xx - c) > 14 - (L.yy - 141) * .3)) | (L.yy > 156) | ((L.yy > 131) & (L.yy < 137) & (np.abs(L.xx - c) < 15) & (np.abs(L.xx - c) > 1)) | ((np.abs(L.xx - c) > 34) & (L.yy > 122)))
    step(L, j & (np.random.default_rng(5).random(L.m.shape) < (.30 if thin else .17)), -1)                                                           # stubble in loose single hairs
    L.put(L.rect(c - 30, 121, 2, 2), 'skin', S(2)); L.put(L.rect(c - 30, 120, 1, 1), 'skin', S(4))                                         # the mole
    if age == 'long':
        remat(L, 'skin', 'pale'); q = f & (L.yy < 111 + 3 * np.cos((L.xx - c) / 14)); step(L, q, -2); step(L, f & (L.yy < 96), -1)
        for pts in ([(-33, 116), (-26, 120), (-18, 119)], [(33, 116), (26, 120), (18, 119)]): step(L, strand(L, [(c + a, b) for a, b in pts]) & f, -1)
    return L
@cached
def cap_big():   # the driver's cap from the front, on its own layer (he also holds it in his hands)
    L = Layer(); c = CX
    k = part(L, P_(L, [(-46, 66), (-61, 50), (-62, 36), (-48, 24), (-22, 16), (4, 14), (30, 17), (52, 27), (63, 40), (60, 52), (46, 66)]), 'jean', 4)   # crown
    x = L.xx - c; tone(L, k & P_(L, [(-60, 46), (-58, 34), (-42, 24), (-14, 18), (-22, 30), (-34, 44), (-40, 60)]), 5); tone(L, k & P_(L, [(16, 12), (26, 34), (30, 70), (70, 70), (70, 12)]), 3); tone(L, k & P_(L, [(44, 20), (50, 44), (44, 70), (74, 60), (70, 20)]), 2); tone(L, k & P_(L, [(-54, 38), (-44, 28), (-30, 23), (-36, 31), (-46, 41)]), 6)
    for p, w in (([(-50, 58), (-46, 46), (-36, 38)], 5), ([(-22, 58), (-20, 46), (-10, 40)], 5), ([(20, 58), (16, 44), (4, 38)], 5), ([(46, 60), (40, 46), (28, 40)], 6)): q = lock(L, [(c + a, b) for a, b in p], w, 0, .5); step(L, k & q, -1); step(L, k & sh(q, -2, -1) & ~q, 1)
    q = strand(L, [(c - 61, 47), (c - 30, 53), (c, 55), (c + 30, 53), (c + 61, 47)]); step(L, k & q, -2); step(L, k & sh(q, 0, 1), 1); step(L, k & sh(q, 0, 1) & (x > 10), -1)   # piped seam
    b = part(L, P_(L, [(-46, 58), (-24, 63), (0, 65), (24, 63), (46, 58), (46, 74), (24, 80), (0, 82), (-24, 80), (-46, 74)]), 'red', 4); tone(L, b & (x > 12), 3); tone(L, b & (x > 34), 2); tone(L, b & (x < -20) & (x > -36), 5)
    for o in (0, 14): q = strand(L, [(c - 45, 60 + o), (c - 24, 65 + o), (c, 67 + o), (c + 24, 65 + o), (c + 45, 60 + o)]) & b; L.put(q, 'glow', S(3)); L.put(q & (x > 10), 'glow', S(1)); L.put(q & (np.abs(x + 26) < 8), 'glow', S(5))
    v = part(L, P_(L, [(-47, 73), (-24, 79), (0, 81), (24, 79), (47, 73), (44, 82), (30, 89), (14, 92), (0, 93), (-14, 92), (-30, 89), (-44, 82)]), 'void', 6); tone(L, v & (L.yy > 88 - (x / 14) ** 2 * .6), 4)   # patent leather peak
    L.put(v & lock(L, [(c - 38, 81), (c - 22, 85), (c - 4, 86)], 4, .2, .3), 'metal', S(5)); L.put(v & lock(L, [(c - 32, 83), (c - 22, 85), (c - 12, 86)], 2, .2, .3), 'metal', S(7)); L.put(v & strand(L, [(c + 20, 86), (c + 34, 82)]), 'metal', S(3))
    k = part(L, P_(L, [(-10, 53), (0, 49), (10, 53), (11, 64), (6, 72), (0, 76), (-6, 72), (-11, 64)]), 'glow', 3); tone(L, k & (x > 3), 2); tone(L, k & ~sh(k, 1, 1), 5); L.put(P_(L, [(-7, 56), (7, 56), (7, 66), (0, 71), (-7, 66)]), 'jean', S(2)); L.text(c - 6, 56, '13', 'glow', S(5), 8)
    for sd in (-1, 1): k = part(L, L.ell(c + sd * 44, 74, 3, 3), 'glow', 4 if sd < 0 else 2); L.put(L.rect(c + sd * 44 - 1, 73, 1, 1), 'glow', S(6 if sd < 0 else 4))
    return L
@cached
def _b_top(age):   # what lies over the forehead
    L = Layer(); c = CX
    if age == 'long': pg.hat(L, c, 77, .82); return L
    for sd in (-1, 1):   # sideburns, cut short
        k = part(L, P_(L, [(sd * 46, 74), (sd * 38, 76), (sd * 40, 96), (sd * 41, 108), (sd * 45, 106), (sd * 48, 92)]), 'wood', 3 if sd < 0 else 2)
        for y in (84, 91, 98): step(L, k & strand(L, [(c + sd * 47, y), (c + sd * 41, y + 5)]), 1)
    if age == 'driver':
        hair = [([(-30, 67), (-24, 77), (-14, 82)], 9), ([(-14, 67), (-8, 77), (2, 83)], 10), ([(8, 67), (12, 75), (20, 79)], 8)]
        for p, w in hair: k = part(L, lock(L, [(c + a, b) for a, b in p], w), 'wood', 3); tone(L, k & ~sh(k, 1, 0), 5); tone(L, k & ~sh(k, -1, 0), 2)
        L = merge(L, (_mem(cap_big), 0, -5))
    else:   # bare head, brown hair that nobody combs any more
        k = part(L, P_(L, [(-46, 82), (-51, 62), (-46, 40), (-30, 25), (-6, 18), (18, 20), (38, 32), (49, 50), (50, 70), (46, 84), (38, 72), (28, 64), (0, 60), (-28, 66), (-40, 74)]), 'wood', 3); tone(L, k & (L.xx > c + 22), 2)
        L_ = [([(-34, 40), (-46, 58), (-49, 84)], 15), ([(38, 40), (47, 58), (49, 84)], 13), ([(-20, 26), (-38, 42), (-44, 66)], 16), ([(22, 24), (42, 40), (46, 68)], 17), ([(-16, 24), (-32, 46), (-37, 74)], 14), ([(12, 22), (36, 40), (40, 72)], 16),
              ([(-14, 24), (-24, 44), (-24, 68)], 12), ([(0, 21), (28, 38), (33, 76)], 17), ([(-8, 22), (18, 40), (24, 72)], 17), ([(-11, 23), (8, 42), (14, 80)], 16), ([(-13, 25), (-4, 44), (2, 70)], 14), ([(-13, 26), (-13, 46), (-9, 78)], 11), ([(-6, 26), (-20, 17), (-31, 19)], 8), ([(-6, 25), (12, 15), (26, 19)], 8)]
        for i, (p, w) in enumerate(L_):
            q = [(c + a, b) for a, b in p]; k = part(L, lock(L, q, w), 'wood', 2 if p[1][0] > 20 else 3); r = np.array(q, float); tone(L, k & ~sh(k, 1, 0), 5 if p[1][0] < 8 else 3); tone(L, k & strand(L, [tuple(z) for z in r + (w * .16, 0)]), 2); tone(L, k & strand(L, [tuple(z) for z in r + (-w * .2, 1)]), 4 if p[1][0] < 20 else 3)
    return L
@lru_cache(None)
def _b_eyes(age, lid='open', dx=0, dy=0, spark=1.):
    L = Layer(); lg = age == 'long'; sk = 'pale' if lg else 'skin'; dk = -2 if lg else 0
    for sd in (-1, 1):
        x, y = CX + sd * 20, EY; up, dn = LIDS[lid]; P = lambda u, v: (x + sd * u * 12.5, y + v); lit = sd < 0; up_ = max(up, 1)
        full = shape(L, [P(-1.05, 3), P(-.6, -4.5), P(-.1, -6.5), P(.5, -5.5), P(.95, -1.5), P(1.12, 3), P(.6, 5.6), P(0, 6.4), P(-.62, 5.4)])
        if lid in ('shut', 'down'):   # the lid itself, lashes low
            L.put(full, sk, S((6 if lit else 5) + dk)); L.put(full & (L.yy < y - 3), sk, S((5 if lit else 4) + dk)); k = strand(L, [P(-1.05, 3), P(-.5, 5), P(.1, 5.6), P(.7, 5), P(1.15, 3.5)])
            L.put(k | sh(k, 0, 1) & (sd * (L.xx - x) > -5), 'void', S(2)); L.put(strand(L, [P(-.9, -3), P(-.1, -7), P(.9, -3)]), sk, S(3 + (dk < 0) * -1))
            if lid == 'down': q = full & (L.yy > y + 2) & (L.yy < y + 5) & (np.abs(L.xx - x - dx) < 5); L.put(q, 'leaf', S(3)); L.put(strand(L, [P(-1, 2), P(0, 2.4), P(1, 2)]), 'void', S(2))
        else:
            op = shape(L, [P(-1.05, 3), P(-.6, -up_ * .7), P(-.1, -up_), P(.5, -up_ * .85), P(.95, -up_ * .2), P(1.12, 3), P(.6, dn * .9), P(0, dn), P(-.62, dn * .85)]); w = 'white'
            L.put(full & ~op, sk, S((6 if lit else 5) + dk)); L.put(op, w, S((6 if lit else 5) + (dk < 0) * -1)); L.put(op & ~sh(op, 0, 2), w, S((4 if lit else 3) + (dk < 0) * -1))
            ix, iy = x + dx, y + dy + .3; I = op & L.ell(ix, iy, 5.6, 6.2); L.put(I, 'void', S(2)); J = I & L.ell(ix, iy, 4.5, 5.1); L.put(J, 'leaf', S(4)); L.put(J & (L.yy > iy), 'leaf', S(5)); L.put(J & (L.yy > iy + 2), 'leaf', S(6)); L.put(J & L.ell(ix - 1, iy + 3.4, 2, 1), 'leaf', S(7))
            L.put(op & L.ell(ix, iy, 2.1, 2.6), 'void', S(1)); L.put(I & (L.yy < iy - 3.4), 'void', S(2))
            if spark > 0: L.put(op & L.rect(round(ix) - 3, round(iy) - 3, 3 if spark > .6 else 2, 3 if spark > .6 else 1), 'white', S(7 if spark > .3 else 5), .9 * spark); L.put(op & L.rect(round(ix) + 2, round(iy) + 2, 1, 1), 'white', S(5))
            k = (sh(op, 0, -1) | (sh(op, 0, -2) & (sd * (L.xx - x) > -6)) | sh(op, sd, -1) | (sh(op, sd * 2, -1) & (sd * (L.xx - x) > 6))) & ~op & (L.yy < y + 4); L.put(k, 'void', S(2))   # lashes, heavier to the outside
            fo = strand(L, [P(-.9, -up_ - 1), P(-.1, -up_ - 5), P(.7, -up_ - 4), P(1.25, 1)]) & ~k & ~op; L.put(fo, sk, S(3 + (dk < 0) * -1))   # the fold falls to the outside: tired and kind
            j = sh(op, 0, 1) & ~op & (L.yy > y + 2); L.put(j, sk, S(4 + (dk < 0) * -2)); L.put(L.rect(x - sd * 11 - (sd < 0), y + 2, 2, 2), 'plum', S(5 + (dk < 0) * -2))
        b = strand(L, [P(-.8, 8), P(-.1, 11), P(.8, 9)]); L.put(b, sk, S(4 if lit else 3) if not lg else S(2)); L.put(strand(L, [P(-.6, 9), P(-.1, 9.6), P(.6, 8.6)]), sk, S(6 if lit else 5) if not lg else S(4))   # small bags
    return L
@lru_cache(None)
def _b_brows(age, a, b):   # a: inner ends up, b: outer ends up
    L = Layer(); c = CX
    for sd in (-1, 1):
        x, y = c + sd * 20, 91 - (age == 'coat') * 0 + (age == 'long') * 2; k = lock(L, [(x - sd * 11, y + 2 - a), (x - sd * 3, y - 1 - a * .5 - b * .3), (x + sd * 6, y - b), (x + sd * 14, y + 4 - b)], 5, .15, .7)
        L.put(k, 'coat' if age == 'long' else 'wood', S(2)); tone(L, k & ~sh(k, 0, 1), 3); L.m[k & (L.xx == c - 29)] = 0   # a small old scar cuts the one on screen left
    return L
@lru_cache(None)
def _b_mouth(age, kind, o):
    L = Layer(); c, y = CX, 141; sk = 'pale' if age == 'long' else 'skin'; w, lift_ = dict(calm=(12, 0), smile=(15, 3), laugh=(16, 4), sad=(11, -2), press=(10, -1), part=(10, 0))[kind]; o = max(o, dict(laugh=1, part=1).get(kind, 0))
    if o == 0:
        L.put(strand(L, [(c - w, y - lift_), (c - 5, y), (c, y + (kind != 'press')), (c + 5, y), (c + w, y - lift_)]), sk, S(1)); L.put(L.rect(c - w - 1, y - lift_ - (lift_ > 0), 2, 2) | L.rect(c + w, y - lift_ - (lift_ > 0), 2, 2), sk, S(3))
        L.put(strand(L, [(c - 7, y - 2), (c - 2, y - 3), (c, y - 2), (c + 2, y - 3), (c + 7, y - 2)]), sk, S(5)); L.put(L.rect(c - 5, y + 3, 9, 2), sk, S(6 if kind == 'press' else 7)); L.put(strand(L, [(c - 5, y + 6), (c, y + 7), (c + 5, y + 6)]), sk, S(4))
    else:
        h = (0, 4, 8)[o]; w -= 1 + (o == 2); k = shape(L, [(c - w, y - lift_), (c - 5, y - 2), (c, y - 1), (c + 5, y - 2), (c + w, y - lift_), (c + w * .7, y + h - 1.5), (c, y + h), (c - w * .7, y + h - 1.5)])
        L.put(grow(k) & ~k, sk, S(3)); L.put(sh(k, 0, -1) & ~k, sk, S(2)); L.put(k, 'red', S(1)); L.put(k & (L.yy < y + (1 if o == 2 else 0)) & (np.abs(L.xx - c) < w - 2), 'white', S(6))
        if o == 2: L.put(k & L.ell(c, y + h + 1, 6, 3.4), 'plum', S(4))
        L.put(L.rect(c - 5, y + h + 2, 10, 2), sk, S(7)); L.put(strand(L, [(c - 6, y + h + 5), (c, y + h + 6), (c + 6, y + h + 5)]), sk, S(4))
    if lift_ > 0:   # a smile lifts the cheeks and deepens the lines
        for sd in (-1, 1): L.put(strand(L, [(c + sd * 14, 124), (c + sd * 20, 131), (c + sd * 20, 140)]), sk, S(3)); L.put(strand(L, [(c + sd * 17, 125), (c + sd * 23, 131)]), sk, S(7 if sd < 0 else 6))
    if age == 'long': pass
    return L
@cached
def seam_x(y): return np.interp(y, [200, 236, 262, 300], [53, 48, 51, 55])   # 'long': how far from the middle the sleeve is sewn to the coat
def _coat_body(left, right):   # 'long' without the hanging sleeve on the sides where the arm is lifted (arm_to draws that one)
    L = _mem(_body_up, 'long').copy(); x = L.xx - CX
    for sd, up in ((-1, left), (1, right)):
        if up: k = (sd * x > seam_x(L.yy)) & (L.yy > 208 + .55 * np.maximum(0, sd * x - 53)); L.m[k] = 0; e = k & sh(L.m > 0, sd, 0); L.put(e, 'void', S(2))
    return L
def _b_body(age):
    L = Layer(); c = CX
    if age == 'long':   # and where the sleeves hang: the seam from the shoulder down along the chest, with the cloth pulled into it
        pg.bust(L, c, 134, .82); k = L.m == MATS['coat']
        for sd in (-1, 1):
            z = [(c + sd * float(seam_x(y)), y) for y in range(207, 296, 8)]; a = strand(L, z) & k; step(L, a | sh(a, -sd, 0) & k & (L.yy > 226), -1.6); step(L, sh(a, sd, 0) & k, .9)
            for p, w in (([(56, 214), (66, 226), (74, 246)], 5), ([(55, 246), (66, 258), (80, 262)], 6), ([(58, 280), (68, 272), (82, 268)], 5)): f = lock(L, [(c + sd * x, y) for x, y in p], w, 0, .3) & k; step(L, f, -1); step(L, sh(f, 1, -2) & ~f & k, .8)
        return L
    k = part(L, P_(L, [(-21, 148), (21, 148), (25, 206), (-25, 206)]), 'skin', 4); tone(L, k & (L.xx > c + 3), 3); tone(L, k & P_(L, [(-24, 150), (0, 172), (24, 150), (26, 172), (0, 182), (-26, 168)]), 2); step(L, k & strand(L, [(c - 13, 176), (c - 7, 194)]), -1); step(L, k & P_(L, [(-3, 184), (3, 184), (2, 192), (-3, 192)]), 1)
    dr = age == 'driver'; mat, n = ('jean', 3) if dr else ('coat', 4); w = 1. if dr else .93; Q = lambda pts: P_(L, [(a * w, b) for a, b in pts]); x = L.xx - c
    k = part(L, L.poly([(c - 26, 184), (c, 196), (c + 26, 184), (c + 30, 330), (c - 30, 330)]), 'white', 5); tone(L, k & (x > 4), 4); tone(L, k & (L.yy < 200), 3)   # shirt
    if dr:
        k = part(L, L.poly([(c - 7, 192), (c + 7, 192), (c + 5, 203), (c - 5, 203)]), 'coat', 4); k2 = part(L, L.poly([(c - 5, 203), (c + 5, 203), (c + 10, 300), (c - 10, 300)]), 'coat', 4); tone(L, (k | k2) & (x < -2), 5); step(L, k2 & ((L.yy + L.xx).astype(int) % 9 < 2), 1)
    for sd in (-1, 1): k = part(L, L.poly([(c + sd * a * w, b) for a, b in ((26, 166), (20, 172), (2, 191), (13, 212), (32, 194), (33, 176))]), 'white', 6 if sd < 0 else 4); tone(L, k & ~sh(k, 0, -2), 4 if sd < 0 else 3)
    if not dr: tone(L, P_(L, [(-5, 190), (5, 190), (3, 206), (-3, 206)]), 2)
    for sd in (1, -1):   # shoulders
        k = part(L, Q([(sd * 28, 172), (sd * 40, 182), (sd * 72, 192), (sd * 92, 204), (sd * 102, 226), (sd * 108, 330), (sd * 4, 330), (sd * 10, 240), (sd * 22, 200)]), mat, n + (sd < 0))
        step(L, k & Q([(sd * 40, 180), (sd * 76, 192), (sd * 96, 206), (sd * 92, 212), (sd * 70, 200), (sd * 40, 190)]), 1); step(L, k & (sd * x > 84 * w), -1); a = lock(L, [(c + sd * 80 * w, 204), (c + sd * 74 * w, 236), (c + sd * 76 * w, 320)], 4, 1); step(L, k & a, -2); step(L, k & sh(a, 3, 0) & ~a, 1)
        for p, q in (([(56, 212), (48, 236), (54, 270)], 8), ([(98, 224), (90, 246), (96, 280)], 7), ([(72, 236), (54, 256), (34, 262)], 7)): f = lock(L, [(c + sd * a_ * w, b_) for a_, b_ in p], q, 0, .3); step(L, k & sh(f, -3, 0) & ~f, 1); step(L, k & f, -1)
        k = part(L, Q([(sd * 28, 166), (sd * 38, 176), (sd * 42, 194), (sd * 30, 204), (sd * 38, 210), (sd * 10, 262), (sd * 2, 262), (sd * 14, 212), (sd * 24, 186)]), mat, n + 1 + (sd < 0)); tone(L, k & ~sh(k, 1, 1), n + 2 + (sd < 0)); step(L, k & ~sh(k, -2, -1), -1); step(L, k & strand(L, [(c + sd * 30 * w, 204), (c + sd * 18 * w, 212)]), -3)   # collar and lapel
        if dr:   # shoulder strap with a brass button, lapel badge
            k = part(L, Q([(sd * 46, 182), (sd * 86, 198), (sd * 84, 206), (sd * 44, 190)]), 'jean', 4 if sd < 0 else 3); k = part(L, L.ell(c + sd * 54, 189, 3.4, 3), 'glow', 4 if sd < 0 else 2); L.put(L.rect(c + sd * 54 - 1, 187, 2, 1), 'glow', S(6 if sd < 0 else 4)); L.put(L.ell(c + sd * 28, 216, 3, 3), 'glow', S(4 if sd < 0 else 2))
    if dr:
        for y in (228, 252):
            for sd in (-1, 1): k = part(L, L.ell(c + sd * 26 + 0, y, 5.5, 5.5), 'glow', 3 if sd < 0 else 2); tone(L, k & ~sh(k, 1, 1), 5 if sd < 0 else 4); L.put(L.ell(c + sd * 26, y, 3, 3) & ~L.ell(c + sd * 26, y, 2, 2), 'glow', S(2 if sd < 0 else 1)); L.put(L.rect(c + sd * 26 - 3, y - 3, 2, 1), 'glow', S(7 if sd < 0 else 5))
    else:
        for i, y in enumerate((246, 268)): k = part(L, L.ell(c + 14, y, 4.6, 4.6), 'metal', 3); tone(L, k & ~sh(k, 1, 1), 5); L.put(L.rect(c + 13, y, 1, 1) | L.rect(c + 15, y, 1, 1), 'void', S(2))
    return L
def _body_up(age): return merge((_mem(_b_body, age), 0, 0 if age == 'long' else -9))
@lru_cache(256)
def _head(mood, age, mouth, dx, dy, lid, spark=1., top=True):
    l, a, b, m = MOODS.get(mood, MOODS['calm']); return merge(_mem(_b_face, age), _b_eyes(age, lid or l, dx, dy, spark), _b_brows(age, a, b), _b_mouth(age, m, mouth), *([_mem(_b_top, age)] if top else []))
@lru_cache(None)
def _mem(fn, *a): return fn(*a)
def bust_parts(mood='calm', age='driver', mouth=0, eyes=(0, 0), lid=None, spark=1.):   # (body, head): the head may nod and the chest breathe on their own. Shared, do not paint on them
    dx, dy = int(np.clip(round(eyes[0]), -5, 5)), int(np.clip(round(eyes[1]), -3, 3)); return _mem(_body_up, age), _head(mood, age, int(mouth), dx, dy, lid, spark)
@lru_cache(64)
def _bust(*a): return merge(*bust_parts(*a))
def bust(mood='calm', age='driver', mouth=0, eyes=(0, 0), lid=None): return _bust(mood, age, int(mouth), tuple(eyes), lid)

# ================================================================== hands
def hand(L, x, y, ang, pose='fist', mir=1, mat='skin', n=6, sleeve=None, ln=62, dark=0):
    """One hand, wrist at (x, y), fingers pointing to ang (degrees, 0 right, 90 down). mir 1 / -1 = side of the thumb. poses: fist, point, pinch, flat, hold (thumb in front of a thing, fingers behind it), or its two halves behind and thumb.
    sleeve = an age: forearm of ln px in his cloth. Long pale fingers when mat is 'pale'."""
    a = np.radians(ang); u, v = np.array([np.cos(a), np.sin(a)]), mir * np.array([-np.sin(a), np.cos(a)]); T = lambda *q: [(x + p[0] * u[0] + p[1] * v[0], y + p[0] * u[1] + p[1] * v[1], *p[2:]) for p in q]; n -= dark; lg = 1.28 if mat == 'pale' else 1.
    if sleeve:
        m_, s_ = CLOTH[sleeve]; tube(L, T((-ln - 14, 0, 19), (-ln * .5 - 14, 0, 17), (-18, 0, 15)), m_, s_ + 1 - dark, 1.3)
        for o, w in ((-ln * .75 - 8, 5), (-ln * .42 - 10, 4)): q = lock(L, [p[:2] for p in T((o, -13), (o + 5, 0), (o - 2, 12))], w, 0, .4) & (L.m == MATS[m_]); step(L, q, -1); step(L, sh(q, 2, 0) & ~q & (L.m == MATS[m_]), 1)
        if sleeve == 'driver': tone(L, strand(L, [p[:2] for p in T((-24, -15), (-22, 0), (-24, 15))]) | strand(L, [p[:2] for p in T((-26, -15), (-24, 0), (-26, 15))]), 4 - dark, 'glow')
        tube(L, T((-13, -2, 12), (-13, 2, 12)), 'white', 5 - dark, 1.2)
    tube(L, T((-10, 0, 9), (6, 0, 11)), mat, n - 1, 1.2)
    F = [(-14, 5, 22), (-5, 5.6, 27), (5, 5.8, 29), (14, 5.4, 26)]   # little finger .. index: side, thickness, length
    def nail(p, q, w=2.6): d = lock(L, [r[:2] for r in T(p, q)], w * 2, .7, .9); step(L, grow(d) & (L.m == MATS[mat]) & ~d, -1); L.put(d, mat, S(min(7, n + 1)))
    def thumb(*q): tube(L, T(*q), mat, n, 1.7); nail((q[-1][0] - 1, q[-1][1]), (q[-1][0] + 3, q[-1][1]), 2.4)
    if pose == 'behind':   # what one sees of a hand whose fingers are on the back of the thing: draw it first, then the thing, then the same hand as 'thumb'
        k = tube(L, T((0, 0, 13), (16, 0, 16), (34, -2, 15)), mat, n - 1, 1.5); [step(L, k & strand(L, [p[:2] for p in T((30, w), (52, w - 1))]), -2) for w in (-9, -2, 6)]; return L
    if pose == 'thumb': L.m[:] = 0; thumb((2, 8, 8), (18, 13, 7), (32 * lg, 12, 5.8), (42 * lg, 8, 4.6)); return L
    if pose == 'hold':
        k = tube(L, T((0, 0, 13), (18, -2, 15), (30, -3, 11)), mat, n - 1, 1.4); thumb((4, 9, 7), (20, 15, 6.4), (36 * lg, 13, 5.4), (46 * lg, 10, 4.4)); return L
    curl = [i for i in range(4) if not (pose == 'flat' or i == 3 and pose in ('point', 'pinch'))]; back = shape(L, [p[:2] for p in T((-4, -13), (14, -19), (34, -19), (42, -12), (43, 4), (41, 17), (30, 21), (12, 17), (-4, 12))])
    if pose == 'pinch': tube(L, T((10, 14, 7), (28, 27, 6), (44, 30, 5.4), (56, 25, 4.6)), mat, n, 1.7)
    for i in range(4):
        w, r, l = F[i]
        if i in curl: tube(L, T((34, w, r + .8), (44, w * 1.04, r + .5), (50, w * 1.04, r - .6)), mat, n, 1.8)
        elif pose == 'pinch': tube(L, T((36, w, 6.4), (54, w + 1, 6), (62, w + 6, 5), (64, w + 11, 4.2)), mat, n, 1.7)
        else: tube(L, T((36, w * 1.02, r + .6), (36 + l * lg * .5, w * 1.05, r), (36 + l * lg, w * 1.05, r - 1.4)), mat, n, 1.7); nail((34 + l * lg, w * 1.05), (38 + l * lg, w * 1.05), 2.4); step(L, strand(L, [p[:2] for p in T((36 + l * lg * .5, w - 3), (37 + l * lg * .5, w), (36 + l * lg * .5, w + 3))]) & (L.m == MATS[mat]), -1)
    L.put(grow(back) & ~back & (L.m != MATS[mat]), 'void', S(2)); s_ = ((L.xx - x) * v[0] + (L.yy - y) * v[1]) * 0 + (L.xx - x - 18 * u[0]) * LEFT[0] + (L.yy - y - 18 * u[1]) * LEFT[1]; L.put(back, mat, S(np.clip(np.round(n + s_ / 15), 2, 7)))
    for w, r, l in F:   # knuckles and the sinews behind them
        q = L.ell(*T((37, w))[0], 5.2, 5.2); step(L, q & back & ~L.ell(*T((36, w))[0] + np.array([-1.5, -2]), 5, 5), -1); step(L, lock(L, [p[:2] for p in T((30, w * .95), (12, w * .6))], 2.4, 0, .5) & back, 1)
    if pose == 'flat': thumb((6, 13, 7.4), (20, 24, 6.4), (36, 27, 5.4), (46, 25, 4.4))
    elif pose != 'pinch': thumb((4, 13, 7), (18, 21, 6.2), (30, 20, 5.4), (38, 16, 4.6))
    return L
_c = {}
def keep(k, fn, *a, **kw):   # built once, then kept
    if k not in _c: _c[k] = fn(*a, **kw)
    return _c[k]
SHOULDER = dict(driver=(82, 214), coat=(82, 214), long=(60, 230)); BONE = 98.
def shoulder(age, side, dx=0): x, y = SHOULDER[age]; return CX + dx + side * x, y
def hang(age, side, dx=0): x, y = shoulder(age, side, dx); return x - side * 4, y + 182   # wrist of an arm that hangs down; there the sleeve lies exactly on the one of the coat, so _coat_body and arm_to can change places unseen
def elbow(age, wx, wy, side=1, dx=0):   # where the elbow goes when both bones keep their length: outward and down
    s_, w_ = np.array(shoulder(age, side, dx), float), np.array((wx, wy), float); d = w_ - s_; ln = max(1., np.hypot(*d)); p = np.array((-d[1], d[0])) / ln; p = p if side * p[0] + p[1] > 0 else -p
    return tuple(s_ + d / ln * min(ln / 2, BONE) + p * np.sqrt(max(0, BONE ** 2 - ln ** 2 / 4)))
def swing(age, wx, wy, k, side, dx=0):   # elbow on the way from hanging down (k 0) to its place when the wrist has arrived at (wx, wy) (k 1)
    a, b = shoulder(age, side, dx), elbow(age, wx, wy, side, dx); return round(a[0] + side * 4 + (b[0] - a[0] - side * 4) * k), round(a[1] + 92 + (b[1] - a[1] - 92) * k)
def arm_to(age, wx, wy, side=1, ex=None, ey=None, dx=0):   # a coat sleeve from his shoulder (side 1 = screen right) to a wrist; both bones keep their length, so the elbow finds its own place, or give it
    def go():
        L = Layer(); m, n = CLOTH[age]; n += side < 0 and age != 'long'; V = lambda x, y: np.array((x, y), float); s_, w_ = V(*shoulder(age, side, dx)), V(wx, wy); e = V(*(elbow(age, wx, wy, side, dx) if ex is None else (ex, ey)))
        u = (e - s_) / (np.hypot(*(e - s_)) + 1e-6); v = (w_ - e) / (np.hypot(*(w_ - e)) + 1e-6); o = u - v; q = np.hypot(*o); o = o / q if q > .2 else V(side, 0); bend = min(1, q); nu, nv = V(-u[1], u[0]), V(-v[1], v[0]); P = lambda *a: L.poly([tuple(a_) for a_ in a]); wob = keep('wob', lambda: blobs(Layer().m.shape, 21, 15, 2))
        tw = keep('tw', lambda: .09 * streaks(L.m.shape, 51, 2, 8, keep=.5) + .10 * blobs(L.m.shape, 52, 10, 3)); sx = side * (L.xx - CX - dx); sewn = sx > seam_x(L.yy) if age == 'long' else ~L.ell(*s_, 33, 31)
        def limb(k, a, nn, ra, rb, b):   # long planes of light and shadow along the limb, not round like a pipe
            f = np.clip(((L.xx - a[0]) * (b - a)[0] + (L.yy - a[1]) * (b - a)[1]) / max(1, np.sum((b - a) ** 2)), 0, 1); c_ = ((L.xx - a[0]) * nn[0] + (L.yy - a[1]) * nn[1]) / (ra + (rb - ra) * f); c_ = (c_ if nn @ V(-.8, -.6) < 0 else -c_) + .16 * wob
            if age == 'long': L.put(k, m, pg.q(.58 - .06 * (side > 0) + .5 * tw + .10 * (c_ < -.55) - .08 * (c_ > .25) - .10 * (c_ > .72))); return   # the same worn cloth as his coat
            L.put(k, m, S(n)); tone(L, k & (c_ < -.50), n + 1); tone(L, k & (c_ > .30), n - 1); tone(L, k & (c_ > .74), n - 2)
        c = w_ - v * 13; part(L, P(c - nv * 11, c + nv * 11, w_ - v * 5 + nv * 10, w_ - v * 5 - nv * 10), 'white', 5)   # shirt cuff
        a1 = P(s_ + nu * 26, s_ - nu * 26, e - nu * 21, e + nu * 21) | L.ell(*s_, 26, 24)
        if age == 'long': a1 &= sewn & ((sx > 90) | (L.yy > np.interp(sx, [53, 72, 81, 90], [202, 214, 232, 255]) - 300 * (1 - u[1])))   # no round cap: cut where it is sewn to the coat, and hanging down it slopes like the coat's own shoulder
        limb(a1, s_, nu, 26, 21, e); L.put(grow(a1) & ~a1 & sewn, 'void', S(2))
        if age == 'long': z = a1 & ~sh(a1, side, 0) & (sx < seam_x(L.yy) + 2); step(L, z, -1.6); step(L, sh(z, side, 0) & a1, .9)
        for f, w in ((.30, 6), (.56, 7), (.78, 6)): z = s_ + (e - s_) * f; k = lock(L, [tuple(z - o * 21), tuple(z - o * 6 + u * 5), tuple(z + o * 9 + u * 15)], w, 0, .5) & a1; step(L, k, -1); step(L, sh(k, 1, -2) & ~k & a1, 1)
        h = w_ - v * 12; a2 = P(e + nv * 23, e - nv * 23, e + (h - e) * .5 - nv * 20.5, h - nv * 15.5, h + nv * 15.5, e + (h - e) * .5 + nv * 20.5) | L.ell(*e, 22, 22) | P(e + u * 4 + nu * 21, e + o * (22 + 9 * bend), e - v * 4 + nv * 21, e - o * 8, e - v * 4 - nv * 21, e + u * 4 - nu * 21)
        limb(a2, e, nv, 23, 15.5, h); L.put(grow(a2) & ~a2 & ~(L.ell(*(e + o * 10 - u * 14), 21, 21) & a1), 'void', S(2))
        if bend > .35:   # cloth is pushed together inside the elbow and pulled tight over its point
            I = e - o * 19
            for t_, l_ in ((-.95, 25), (-.35, 31), (.25, 30), (.85, 25)): D = o * np.cos(t_) + v * np.sin(t_) * 1.1; k = lock(L, [tuple(I), tuple(I + D * l_ * .55 + v * 2), tuple(I + D * l_)], 7, 0, 1.) & (a1 | a2); step(L, k, -2); step(L, sh(k, -1, -2) & ~k & (a1 | a2), 1)
        for f, w in ((.42, 5), (.66, 5)): z = e + (h - e) * f; k = lock(L, [tuple(z + o * 17), tuple(z + v * 6), tuple(z - o * 13 + v * 4)], w, 0, .5) & a2; step(L, k, -1); step(L, sh(k, 1, -2) & ~k & a2, 1)
        cu = P(h - v * 13 - nv * 18, h - v * 13 + nv * 18, h + nv * 17.5, h - nv * 17.5); limb(cu, h - v * 13, nv, 18, 17.5, h); L.put(grow(cu) & ~cu & (a2 | ~(L.m > 0)), 'void', S(2)); step(L, cu & ~sh(cu, 0, 1), 1)   # turned-up cuff with two buttons
        for f in (-3, -9): L.put(L.ell(*(h + v * f + o * 9), 1.8, 1.8), 'wood', S(6)); L.put(L.ell(*(h + v * f + o * 9 + V(1, 1)), .8, .8), 'void', S(2))
        return L
    old = [k for k in _c if isinstance(k, tuple) and k[0] == 'arm']
    if len(old) > 12: del _c[old[0]]   # a moving arm is new in every frame: do not let four render workers fill the memory
    return keep(('arm', age, wx, wy, side, ex, ey, dx), go)
def H_(*a, **kw): return keep(('hand', a, tuple(kw.items())), lambda: hand(Layer(W + 160, H + 160), *a, **kw))   # a hand on its own layer

# ================================================================== what all shots use
def fit(L, dx, dy):   # any layer moved by any distance onto a screen-sized one
    o = Layer.__new__(Layer); h, w = H + 2 * PAD, W + 2 * PAD; hh, ww = L.m.shape
    for n in 'mse':
        a = getattr(L, n); q = np.zeros((h, w), a.dtype); y0, y1, x0, x1 = max(0, dy), min(h, hh + dy), max(0, dx), min(w, ww + dx)
        if y1 > y0 and x1 > x0: q[y0:y1, x0:x1] = a[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
        setattr(o, n, q)
    return o
def over(img, parts):   # compose() in front of a finished picture, however far a part has moved
    k = np.zeros((H, W), bool); q = []
    for L, dx, dy, li in parts:
        dx, dy = int(round(dx)), int(round(dy))
        if max(abs(dx), abs(dy)) > PAD or L.m.shape != (H + 2 * PAD, W + 2 * PAD): L, dx, dy = fit(L, dx, dy), 0, 0
        k |= L.m[PAD - dy:PAD - dy + H, PAD - dx:PAD - dx + W] > 0; q.append((L, dx, dy, li))
    return np.where(k[..., None], compose(q), img)
def grade(img, mul, add=(0, 0, 0)): return np.clip(img * np.array(mul, np.float32) + np.array(add, np.float32), 0, 255).astype(np.uint8)
def bands(g, n=6): return np.floor(np.clip(g, 0, 1) * n + BAYER * .95) / n
def glowing(img, g, col, a=.5): return np.clip(img + (np.array(col, np.float32) - img * .35) * (bands(g) * a)[..., None], 0, 255).astype(np.uint8)   # coloured light on part of the picture, in hard bands
def lid_at(t, base=None, every=3.7, off=1.3, hold=()):   # natural blinking; hold = [(from, to, lid)] beats it
    for a, b, l in hold:
        if a <= t < b: return l
    u = (t + off) % every; k = int((t + off) / every); u -= .3 * (k % 3); return 'shut' if .05 <= u < .13 else 'half' if 0 <= u < .19 else base
def breath(t, r=1.7): return round(.5 + .5 * np.sin(t * r))
def blend(a, b, k): return (a + (b.astype(np.float32) - a) * float(k)).astype(np.uint8)
def look(t, keys):   # keys [(second, dx, dy)]: the eyes jump and rest
    d = keys[0][1:]
    for a, x, y in keys:
        if t >= a: d = (x, y)
    return d
def him(t, mood, age, mouth=0, eyes=(0, 0), lid=None, dx=0, dy=0, nod=0, turn=0, li=1., spark=1., wear=None, lifted=(False, False)):   # parts of the portrait; wear = other clothes than the head's age; lifted = which arms of 'long' the shot draws itself
    b = _mem(_coat_body, *lifted) if any(lifted) else _mem(_body_up, wear or age); _, h = bust_parts(mood, age, mouth, eyes, lid, spark); return [(b, dx, dy + breath(t), li), (h, dx + turn, dy + nod, li)]
def mix(t, a, b, d=.5): return float(ease((t - a) / d)) * (1 - float(ease((t - b) / d)))
def puff(img, x, y, age, a=.5): return wr_mist(img, x, y, age, a) if 0 <= age < 1.6 else img
def wr_mist(img, x, y, age, a):   # one breath, drifting left and up
    f = age / 1.6; d = np.zeros((H, W), np.float32)
    for i in range(5): r = 5 + (10 + 3 * (i % 3)) * f ** .6; d = np.maximum(d, np.clip(1.25 - np.hypot(XX - x + (10 + 9 * i) * f ** .7, (YY - y + (6 + 5 * i) * f) * 1.35) / r, 0, 1))
    d = np.floor(d * 3 + BAYER * .8) / 3 * a * min(1, f * 6) * (1 - f) ** .8; return (img + (np.array((186, 206, 208)) - img) * d[..., None]).astype(np.uint8)
def dust(img, t, n, x0, y0, x1, y1, col=(255, 214, 140), seed=3, a=.6):
    r = np.random.default_rng(seed).random((n, 4))
    for p in r:
        x = int(x0 + (p[0] * (x1 - x0) + 7 * np.sin(t * .5 + 9 * p[2]) + 3 * t) % (x1 - x0)); y = int(y0 + (p[1] * (y1 - y0) - (3 + 4 * p[3]) * t) % (y1 - y0)); k = a * (.4 + .6 * np.sin(t * 1.2 + 7 * p[3]) ** 2); img[y, x] = np.clip(img[y, x] * (1 - k) + np.array(col) * k, 0, 255)
    return img

# ================================================================== inside the bus, at the wheel (we look back at him from the windscreen)
def _hx(s): return np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in s.split()], np.float32)
def outside(t, go=True):   # what the windows show: the golden evening of bus_in. go False: the bus stands, only a bird and a few leaves move
    import bus_in; img = bus_in.paint([(L, -(int(t * v) % 480 if go else o), -16, 1.) for L, v, o in zip(keep('evening', lambda: [bus_in._trees(i) for i in range(3)]), (3, 26, 92), (0, 40, 262))])
    if go: return img
    x, y, f = 436 - int(62 * t), 62 - round(5 * np.sin(t * 1.3) + 3 * t), int(t * 7) % 3
    for a, b in (((-4, -2), (-3, -1), (-2, 0), (2, 0), (3, -1), (4, -2)), ((-4, 0), (-3, 0), (-2, 0), (2, 0), (3, 0), (4, 0)), ((-3, 2), (-3, 1), (-2, 0), (2, 0), (3, 1), (3, 2)))[f] + ((-1, 0), (0, 0), (1, 0), (0, 1)):
        if 0 <= x + a < W: img[y + b, x + a] = (74, 40, 62)
    for a, b, v in ((116, .1, .23), (228, .7, .19), (352, .45, .21), (462, .9, .25)):
        u = (b + v * t) % 1; X, Y = int(a - 22 * u + 7 * np.sin(u * 14 + a)), int(30 + 112 * u); w = 1 + (int(t * 5 + a) % 2); img[Y:Y + 3 - w, X:min(W, X + w + 1)] = (176, 74, 42)
    return img
def _wall():   # cream window frames with rounded corners, a rail, dark red panels below; the windows stay empty
    L = Layer(); g = streaks(L.m.shape, 8, 8, 30, 1, .6); f = L.yy > -99; win = np.zeros(L.m.shape, bool)
    for x0, x1 in ((-60, 62), (78, 176), (192, 290), (306, 404), (420, 540)):
        q = L.rect(x0, 34, x1 - x0, 104); 
        for cx, cy, sx, sy in ((x0, 34, 1, 1), (x1 - 1, 34, -1, 1), (x0, 137, 1, -1), (x1 - 1, 137, -1, -1)): a, b = (L.xx - cx) * sx, (L.yy - cy) * sy; q &= ~((a < 9) & (b < 9) & ((a - 9) ** 2 + (b - 9) ** 2 > 82))
        win |= q
    L.put(f, 'paper', S(4)); step(L, f & (g > .4), 0); step(L, f & (L.yy < 8), -2); step(L, f & (L.yy >= 8) & (L.yy < 12), -3); step(L, f & (L.yy == 12), 2)
    o = grow(grow(grow(win))) & ~win; tone(L, o, 3); tone(L, grow(win) & ~win, 1); tone(L, o & ~grow(grow(sh(win, 0, 1))), 6)
    p = L.yy >= 150; L.put(p, 'red', S(3)); step(L, p & (g > .9), 1); L.put(L.rect(-PAD, 146, W + 2 * PAD, 4), 'wood', S(5)); L.put(L.rect(-PAD, 146, W + 2 * PAD, 1), 'wood', S(7)); L.put(L.rect(-PAD, 150, W + 2 * PAD, 2), 'void', S(3))
    for x in range(-15, 500, 114): L.put(L.rect(x, 152, 1, 140), 'void', S(3)); L.put(L.rect(x + 1, 152, 1, 140), 'red', S(5)); [L.put(L.rect(x + 5, y, 2, 2), 'metal', S(5)) for y in (158, 200, 242)]
    L.m[win] = 0
    for x0, x1 in ((-60, 62), (78, 176), (192, 290), (306, 404), (420, 540)):   # a little curtain, tied back
        k = L.poly([(x0, 34), (x0 + 22, 34), (x0 + 20, 60), (x0 + 9, 84), (x0 + 13, 110), (x0 + 11, 137), (x0, 137)]) & win; L.put(k, 'red', S(4)); step(L, k & ((L.xx - x0 - (L.yy > 84) * 2).astype(int) % 5 == 0), -2); step(L, k & ((L.xx - x0).astype(int) % 5 == 3), 1); L.put(L.rect(x0, 82, 11, 3) & k, 'glow', S(3))
    return L
def _pole(): L = Layer(); k = L.rect(54, -PAD, 7, H + 2 * PAD); L.put(grow(k), 'void', S(2)); L.put(k, 'glow', S(2)); tone(L, L.rect(55, -PAD, 2, 400), 5); tone(L, L.rect(59, -PAD, 2, 400), 1); return L   # brass
def _wheel():   # top of the big steering wheel, near us
    L = Layer(); e = lambda d: ((L.xx - 240) / (150 + d)) ** 2 + ((L.yy - 330) / (92 + d)) ** 2 <= 1; k = e(0) & ~e(-13); L.put(grow(k), 'void', S(2)); L.put(k, 'coat', S(4)); tone(L, k & ~e(-3), 6); tone(L, k & e(-9), 2); tone(L, k & ~e(-1.5) & (L.xx < 240), 7)
    for a in range(-140, 141, 14): q = k & (np.abs((L.xx - 240) * .96 - a) < 1); step(L, q, -2)
    return L
def cab(t, go=True):   # finished background
    img = outside(t, go); b = int(round(.5 + .5 * np.sin(t * 5.3) * (np.sin(t * .9) > .2))) * go; li = .78 + .3 * lamp(120, -20, 420)
    return over(img, [(keep('wall', _wall), 0, -b, li), (keep('pole', _pole), 0, 0, li * 1.1)])
def warm_edge(img, t, a=.26, go=True):   # the low sun comes and goes between the trees
    k = .6 + .4 * np.sin(t * 1.7) * np.sin(t * .63) * go; return glowing(img, np.clip(1 - np.hypot(XX - 20, (YY - 70) * .8) / 330, 0, 1) * k, (255, 190, 110), a)

def _watch(o):   # pocket watch in his palm; o 0 shut .. 3 open
    L = Layer(); x, y = 172, 214
    c = strand(L, [(x + 6, y - 20), (190, 180), (204, 196), (213, 232)]); L.put(grow(c), 'void', S(2)); L.put(c, 'glow', S(4)); tone(L, c & ((L.xx + L.yy).astype(int) % 3 == 0), 2)
    if o: h = (0, 5, 12, 17)[o]; k = part(L, L.ell(x, y - 17 - h * .7, 16, h), 'glow', 3); tone(L, k & ~sh(k, 1, 1), 5); tone(L, k & L.ell(x, y - 17 - h * .7, 11, h * .6), 2)
    part(L, L.rect(x - 3, y - 23, 6, 6), 'glow', 4); k = part(L, L.ell(x, y, 18, 18), 'glow', 4); tone(L, k & ~sh(k, 2, 2), 6); tone(L, k & ~sh(k, -2, -2), 2)
    if o < 2: tone(L, L.ell(x, y, 12, 12) & ~L.ell(x, y, 11, 11), 2); L.text(x - 6, y - 6, '13', 'glow', S(2), 8); return L
    L.put(L.ell(x, y, 14, 14), 'white', S(7)); L.put(L.ell(x + 2, y + 2, 14, 14) & ~L.ell(x, y, 12, 12) & L.ell(x, y, 14, 14), 'white', S(5))
    for i in range(12): a = i * np.pi / 6; L.put(L.rect(round(x + 11 * np.sin(a)), round(y - 11 * np.cos(a)), 1 + (i % 3 == 0), 1 + (i % 3 == 0)), 'void', S(2))
    L.put(L.line([(x, y), (x + 4, y - 5)], 2) | L.line([(x, y), (x - 6, y - 5)], 1), 'void', S(2)); L.put(L.rect(x - 1, y - 1, 2, 2), 'red', S(5)); return L
def c3_watch(t, T, c):   # the lid springs open; on time to the second; he likes that
    p = t / T; o = int(np.clip((p - .12) / .10 * 3 + 1, 0, 3)); up = p > .60; img = cab(t, False); rise = round(26 * (1 - ease(p / .16)))
    e = (-4, 3) if not up else (0, 0); img = over(img, him(t, 'smile' if p > .36 else 'calm', 'driver', 0, e, lid_at(t, 'low' if up else 'low', hold=((.54 * T, .54 * T + .12, 'shut'),)), 24, 0, 1 if not up else 0)
        + [(H_(168, 262, -96, 'flat', 1, sleeve='driver'), 0, rise + 12, .95), (keep(('watch', o), _watch, o), 0, rise + 2, 1.)])
    if o == 3 and p < .5: img = bloom(img, 163, 200 + rise, 10, (255, 250, 210), .7 * mix(t, .24 * T, .36 * T, .1), 3)
    return warm_edge(img, t, go=False)
def c3_buttons(t, T, c):   # looks down at the brass buttons, counts them with a finger, laughs, looks over to her seat
    b, w = c.word(15, 4), c.word(15, 9); down = b - .3 < t < w - .2; laugh = w - .3 <= t; k = 0 if t < w - .9 else 1
    e = look(t, [(-9, 4, 1), (b - .3, -2, 3), (w - .9, 2, 3), (w - .2, 0, 0), (w + .7, 4, 1)]); m = 'laugh' if w - .1 < t < w + 1.3 else 'smile'; nod = (2 if down else 0) + (round(1.2 * abs(np.sin((t - w) * 9))) if w < t < w + .9 else 0)
    hx, hy = (0, 0) if k == 0 else (0, 24); hy += round(60 * (1 - ease((t - b + .9) / .7)) + 60 * ease((t - w - .2) / .7)); img = cab(t)
    img = over(img, him(t, m, 'driver', 0, e, lid_at(t, 'squint' if m == 'laugh' else 'low', off=.4), 0, 0, nod) + [(keep('wheel', _wheel), 0, 0, .95), (H_(112, 292, -62, 'fist', 1, sleeve='driver'), round(1.4 * np.sin(t * .9)), round(1.4 * np.sin(t * .9)), .95), (H_(262, 268, -112, 'point', -1, sleeve='driver'), hx + 2, hy - 4, 1.)]); return warm_edge(img, t)

def _ticket(stamped):
    L = Layer(); x, y = 206, 226; k = part(L, L.poly([(x, y + 4), (x + 66, y), (x + 72, y + 25), (x + 5, y + 30)]), 'paper', 6); tone(L, k & ~sh(k, 0, 1), 7); tone(L, k & ~sh(k, -1, -1), 5)
    q = k & (L.line([(x + 4, y + 7), (x + 63, y + 4), (x + 68, y + 22), (x + 9, y + 26), (x + 4, y + 7)], 1)); L.put(q, 'red', S(4)); L.text(x + 11, y + 6, '13', 'red', S(3), 16)
    L.text(x + 36, y + 7, 'ONE', 'paper', S(2), 8); L.text(x + 37, y + 14, 'WAY', 'paper', S(2), 8)
    if stamped: cx, cy = x + 53, y + 14; z = [(cx + r * np.sin(a), cy - r * np.cos(a) * .8) for a, r in ((i * np.pi / 5, 9 if i % 2 == 0 else 4) for i in range(10))]; L.put(L.poly(z), 'plum', S(5)); L.put((L.ell(cx, cy, 13, 11) & ~L.ell(cx, cy, 11.4, 9.4)) & k, 'plum', S(4))
    return L
def _ledge(): L = Layer(); plank(L, -PAD, 238, W + 2 * PAD, 60, 'wood', .52, 31); L.put(L.rect(-PAD, 236, W + 2 * PAD, 2), 'wood', S(7)); L.put(L.rect(-PAD, 235, W + 2 * PAD, 1), 'void', S(2)); k = part(L, L.poly([(70, 246), (130, 243), (134, 262), (72, 266)]), 'metal', 3); tone(L, k & ~sh(k, 1, 1), 5); return L   # and the ticket tray
def _stamp(): L = Layer(); x, y = 252, 232; k = part(L, L.poly([(x - 14, y - 8), (x + 14, y - 8), (x + 16, y), (x - 16, y)]), 'wood', 3); tone(L, k & (L.xx < x - 4), 5); k = tube(L, [(x, y - 12, 6), (x, y - 26, 5), (x, y - 40, 8)], 'wood', 4, 2); return L
def c3_ticket(t, T, c):   # great ceremony: the stamp goes up, waits, comes down; then the ticket travels down to somebody small
    p = t / T; hit = .36; up = ease((p - .04) / .16) * (1 - ease((p - .32) / (hit - .32)) if p < hit else 0); after = ease((p - .46) / .16); sy = -round(46 * up) + round(96 * after); sx = round(34 * up) + round(46 * after); st = p >= hit + .11   # the print shows when the stamp lifts
    give = ease((p - .60) / .22); tx, ty = -round(96 * give), round(12 * np.sin(np.pi * give) * -1 + 6 * give); jolt = 1 if 0 <= p - hit < .03 else 0
    m = 'stern' if p < hit + .05 else 'smile'; e = look(p, [(-1, 1, 3), (.10, 2, -1), (.30, 1, 3), (.50, 1, 2), (.62, -4, 3)]); nod = 2 * (hit <= p < hit + .06) + (p > .6)
    img = cab(t, False); hand_ = [(H_(204, 296, -58, 'pinch', 1, sleeve='driver'), tx + 6, round(60 * (1 - ease((p - .48) / .12))) + ty - 6, 1.)]
    img = over(img, him(t, m, 'driver', 0, e, lid_at(t, 'low' if m == 'smile' else None, off=2.6), 0, 0, nod) + [(keep('ledge', _ledge), 0, 0, .9), (keep(('tick', st), _ticket, st), tx + 2 * jolt, ty + jolt, 1.)] + (hand_ if p > .48 else []) + [(keep('stamp', _stamp), sx, sy, 1.), (arm_to('driver', 298 + sx, 206 + sy, 1, 356, 268), 0, 0, 1.), (H_(298, 206, -156, 'fist', 1), sx, sy, 1.)]); return warm_edge(img, t, go=False)

def _drops():   # rain on the glass: (x, y, speed, length)
    return np.random.default_rng(12).random((70, 4))
def _nightwin(t): 
    img = keep('nw', lambda: np.where((YY < 150)[..., None], _hx('0a1226')[0] + (np.array((22, 40, 66)) * bands(np.clip(YY / 170, 0, 1) * .9, 5)[..., None]), 0).astype(np.uint8)).copy()
    for a, b, v, l in keep('drops', _drops):
        s = (t * (.10 + .5 * v) + b) % 1.2; y = int(30 + 120 * s); x = int(a * W + 4 * np.sin(s * 9 + a * 30)); n = 3 + int(9 * l); y0 = max(0, y - n)
        if y < 150: img[y0:y, x] = (58, 92, 122); img[y - 1:y + 1, x:x + 2] = (150, 176, 186)
    return img
def c4_face(t, T, c):   # he cannot look at her (she stands low on the left). "Full up."
    f = c.on(26); after = t > c.off(26); rel = t - f; img = _nightwin(t); fl = 1 + .02 * np.sin(t * 9) + .015 * np.sin(t * 23); wipe = np.sin(t * 2.2)   # shadow of the wiper crosses him
    e = look(t, [(-9, -4, 2), (c.word(25, 5) - .4, 0, 1), (c.word(25, 8), 4, 0), (c.word(25, 11), 4, 2), (f - 1.5, -4, 2), (f - .7, 4, 1), (f + .9, 3, 3)]); nod = round(3 * ease((t - c.off(26) + .1) / .8)) + (1 if f - .6 < t < f - .25 else 0)
    img = over(img, [(keep('wall', _wall), 0, 0, .34 + .34 * lamp(60, 0, 330) * fl), (keep('pole', _pole), 0, 0, .6)]); li = np.where(XX < 262 + .3 * (YY - 104), .98, .72) * fl - .12 * (np.abs(XX - 240 - 190 * wipe - .4 * (YY - 135)) < 9)
    img = over(img, him(t, 'guilt' if not after else 'down', 'driver', c.mouth(26, t), e, lid_at(t, None, 3.1, .8, ((c.off(26) + .25, 1e9, 'shut'),)), 14, 0, nod, li=li))
    img = grade(img, (.84, .88, .98), (0, 1, 5)); return glowing(img, np.clip(1 - np.hypot(XX - 40, YY + 10) / 260, 0, 1), (230, 180, 110), .16 * fl)

# ================================================================== the kitchen
def _kitchen():
    L = Layer(); g = streaks(L.m.shape, 21, 6, 22, 0, .6); f = L.yy > -99; L.put(f, 'plum', S(2)); tone(L, f & (((L.xx.astype(int) + 60) // 12) % 2 == 0), 3); step(L, f & (g > .7), -1)   # striped wallpaper
    for y in range(-10, 190, 24):
        for x in range(-18, 486, 24): bmp(L, x + 5 + 12 * ((y // 24) % 2), y, ('.F.', 'FFF', '.F.'), dict(F=('plum', 4)))
    k = L.rect(300, 24, 74, 92); L.put(grow(grow(grow(grow(k)))), 'wood', S(3)); L.put(grow(grow(grow(k))) & ~grow(grow(k)), 'wood', S(5)); L.put(grow(k), 'void', S(2)); L.put(k, 'sky', S(2)); tone(L, k & (L.yy > 80), 3); L.put(L.rect(336, 24, 3, 92) | L.rect(300, 66, 74, 3), 'wood', S(3))
    for x0, x1, s in ((288, 312, 1), (366, 392, -1)): k = part(L, L.poly([(x0, 14), (x1, 14), (x1 - 3 * (s > 0), 122), (x0 + 3 * (s < 0), 122)]), 'paper', 3); step(L, k & ((L.xx.astype(int) % 6) < 2), -1)
    part(L, L.rect(278, 10, 124, 5), 'wood', 4)
    k = part(L, L.rect(392, 60, 90, 6), 'wood', 4); 
    for x, w, h, m, n in ((400, 16, 22, 'metal', 3), (422, 12, 15, 'paper', 3), (440, 18, 26, 'red', 3), (462, 12, 18, 'metal', 2)): k = part(L, L.rect(x, 60 - h, w, h), m, n); tone(L, k & (L.xx < x + 4), n + 1); part(L, L.rect(x - 1, 57 - h, w + 2, 4), m, n + 1)   # shelf with tins
    k = part(L, L.ell(66, 96, 21, 21), 'wood', 3); L.put(L.ell(66, 96, 17, 17), 'paper', S(5)); [L.put(L.rect(round(66 + 14 * np.sin(i * np.pi / 6)), round(96 - 14 * np.cos(i * np.pi / 6)), 1, 2), 'void', S(2)) for i in range(12)]   # a kitchen clock
    return L
def _hands_clock(i): L = Layer(); a = i * np.pi / 30; L.put(L.line([(66, 96), (66 + 7, 96 + 3)], 2) | L.line([(66, 96), (66 - 9, 96 - 6)], 1), 'void', S(2)); L.put(L.line([(66, 96), (66 + 12 * np.sin(a), 96 - 12 * np.cos(a))], 1), 'red', S(5)); return L
def _klamp():
    L = Layer(); x = 140; L.put(L.rect(x, -PAD, 1, PAD + 14), 'void', S(5)); k = part(L, L.poly([(x - 5, 12), (x + 6, 12), (x + 30, 34), (x + 32, 39), (x - 31, 39), (x - 29, 34)]), 'leaf', 3); tone(L, k & (L.xx < x - 8), 4); tone(L, k & (L.yy > 36), 6); L.put(L.ell(x, 40, 7, 5) & (L.yy >= 39), 'glow', S(7), .95); return L
def _table(o=0):   # o = lid of the tin box: 0 open .. 3 shut
    L = Layer(); k = L.yy > 206; g = streaks(L.m.shape, 32, 10, 40, 1, .5); L.put(k, 'wood', S(4)); step(L, k & (g > .4), 1); step(L, k & (g < -.4), -1); L.put(L.rect(-PAD, 204, 600, 2), 'void', S(2)); L.put(L.rect(-PAD, 206, 600, 2), 'wood', S(6))
    for y in (222, 246): L.put(L.rect(-PAD, y, 600, 1), 'void', S(3)); L.put(L.rect(-PAD, y + 1, 600, 1), 'wood', S(5))
    step(L, sh(k, 0, 0) & L.poly([(326, 236), (452, 236), (470, 244), (330, 246)]), -2)   # tin box of letters, open
    if o == 0: k = part(L, L.poly([(336, 164), (438, 164), (444, 192), (332, 192)]), 'metal', 3); tone(L, k & (L.yy < 168), 5); tone(L, L.poly([(342, 169), (433, 169), (437, 188), (338, 188)]), 2)
    for i, (x, h, n) in enumerate(((342, 16, 5), (352, 21, 6), (364, 17, 5), (374, 23, 7), (388, 18, 5), (400, 21, 6), (414, 16, 5)) if o < 2 else ()): q = part(L, L.poly([(x, 200), (x + 1, 200 - h), (x + 16, 198 - h), (x + 17, 200)]), 'paper', n); L.put(L.line([(x + 2, 201 - h), (x + 8, 205 - h), (x + 15, 199 - h)], 1), 'paper', S(n - 2))
    k = part(L, L.poly([(330, 194), (446, 194), (444, 240), (332, 240)]), 'metal', 4); step(L, k & (g > .5), 1); tone(L, k & (L.yy < 197), 6); tone(L, k & (L.xx > 420), 3); q = L.poly([(350, 204), (426, 204), (426, 230), (350, 230)]); L.put(q & ~sh(sh(q, 1, 1), -2, -2) | (q & ~sh(q, 1, 1)), 'metal', S(6)); L.put(L.ell(388, 217, 12, 9), 'red', S(3)); L.put(L.ell(386, 215, 7, 5), 'red', S(4)); part(L, L.rect(382, 192, 12, 8), 'glow', 3)
    if o: y0, y1 = ((172, 190), (180, 195), (187, 198))[o - 1]; k = part(L, L.poly([(331, y0), (445, y0), (447, y1), (329, y1)]), 'metal', 5); step(L, k & (g > .5), 1); tone(L, k & (L.yy < y0 + 2), 7); tone(L, k & (L.yy > y1 - 2), 3)
    k = part(L, L.poly([(262, 238), (314, 232), (322, 254), (268, 262)]), 'paper', 6); tone(L, k & ~sh(k, 0, 1), 7)   # one letter on the table, a child's hand
    for i in range(4): q = strand(L, [(272 + i, 243 + i * 4), (284, 241 + i * 4), (296, 241 + i * 4), (308 - 4 * (i == 3) * 3, 238 + i * 4)]) & k; L.put(q & ((L.xx.astype(int) + i) % 7 > 1), 'sky', S(3))
    k = part(L, L.poly([(58, 192), (88, 192), (86, 226), (60, 226)]), 'white', 5); tone(L, k & (L.xx > 78), 3); tone(L, k & (L.xx < 64), 6); e = part(L, L.ell(73, 192, 15, 4), 'white', 6); L.put(L.ell(73, 193, 12, 2.6), 'wood', S(1)); part(L, L.ell(92, 207, 7, 9) & ~L.ell(92, 207, 4, 6) & (L.xx > 87), 'white', 4); return L   # cold tea
def c5_table(t, T, c):   # his cap goes round in his hands; the letters; the question; "I said no."
    a, q, no, end = c.word(33, 8), c.word(33, 11), c.on(34), c.off(34); img = compose([(L_, 0, 0, (.34 + .62 * lamp(140, 60, 250)) * (1 - .10 * ease((t - end) / 1.5))) for L_ in (keep('kitchen', _kitchen), keep(('sec', int(t) % 60), _hands_clock, int(t) % 60))])
    r = keep('drops', _drops)
    for x, y, v, l in r[:40]:   # rain on the kitchen window
        X = int(301 + x * 72); Y = int(24 + 90 * ((t * (.10 + .4 * v) + y) % 1.1)); 
        if Y < 112 and not (335 <= X <= 339 or 65 <= Y <= 69): img[Y:Y + 2, X] = (72, 104, 130)
    li = (.50 + .62 * lamp(140, 90, 300, 1, 1, .9)); e = look(t, [(-9, 0, 3), (a - .3, 0, 0), (a + 1.1, 0, 3), (q - .2, 5, 2), (c.off(33) + 2., 0, 3), (no - 1.3, 0, 0), (no + .9, 0, 3)]); dn = e[1] > 2
    turn_ = round(4 * np.sin(t * .55)) if t < no - 1.2 else round(4 * np.sin((no - 1.2) * .55)); sw = mix(t, c.off(33) + 1.4, c.off(33) + 1.8, .25); m = 'guilt' if no - 1.3 < t < end + .3 else 'sad'
    A = c.off(33); go = float(ease((t - A - .25) / .45)) * (1 - float(ease((t - A - 2.45) / .45))); tin = float(ease((t - A - .7) / .5)) * (1 - float(ease((t - A - 2.) / .45))); o = int(np.clip((t - A - 1.25) / .16 + 1, 0, 3))   # in the long silence he lets go of the cap and shuts the letters in
    rub = float(ease((t - .5) / .8)) * (1 - float(ease((t - A + .3) / .5))); hx = {-1: turn_, 1: turn_ + round(-36 * rub + 4 * rub * np.sin(t * 2.6))}; hy = {-1: round(-turn_ * .4), 1: round(turn_ * .4 + 70 * go)}; G = lambda pose, **k: [(H_(226 + sd * 82, 264, -90 - sd * 34, pose, -sd, **k), hx[sd], hy[sd], li * 1.12) for sd in (-1, 1)]   # his thumb strokes the badge
    img = over(img, him(t, 'down' if t > end + .3 else m, 'coat', 0, e, lid_at(t, 'down' if dn and e[0] == 0 else 'low', 4.3, .5, ((end + .5, 1e9, 'shut'),)), -14, 6, round(2 * dn + 3 * ease((t - end - .2) / .9) - 2 * sw), li=li, wear='driver')
        + [(keep(('table', o), _table, o), 0, 0, .40 + .66 * lamp(150, 200, 330, 1, 1.2, .8))] + ([(arm_to('driver', round(330 + 44 * tin), round(236 - 72 * tin) + (0, 6, 12, 18)[o], 1, 322, 268), 0, 0, li * 1.12), (H_(374, 164, 14, 'flat', 1), round(-44 * (1 - tin)), round(72 * (1 - tin)) + (0, 6, 12, 18)[o], li * 1.12)] if tin > 0 else []) + G('behind', sleeve='driver', ln=50) + [(keep('cap', cap_big), -14 + turn_, 180, li * 1.08), *G('thumb'), (keep('klamp', _klamp), round(1.2 * np.sin(t * .8)), 0, .9)])
    img = bloom(img, 140 + round(1.2 * np.sin(t * .8)), 40, 70, (255, 214, 140), .34, 5); return dust(img, t, 12, 90, 50, 230, 190, a=.35)

# ================================================================== the bench, the board
def _case(): import people; return people.suitcase_big()
FARP = ((436, 100, 15, 21), (421, 94, 23, 32), (404, 88, 33, 46))   # the Counter behind him in three painted sizes; before them its small standing figure
def _behind(img, i, t, li, glow):   # its real plate, no counts on it yet but the first, dark and blue so that it stays behind him; the backrest stays in front
    import counter_w as cw; bg = img; dy = round(.8 * np.sin(t * 1.4))
    if i == 0: a = over(img, [(cw.standing(1), 135, dy, li * 2.3)])
    else: x, y, w, h = pose = FARP[i - 1]; a = over(img, [(L, X, Y + dy, l) for L, X, Y, l in cw.thing((*pose, .12, .06, -3), li * 1.9, False, 0., (0, 0), 0., (x, y + h * .62, w * .36, 330, 1.9 * w, 5), li)])
    k = (a != bg).any(2); a = np.where(k[..., None], (a * np.array((.62, .82, 1.04))).clip(0, 255).astype(np.uint8), a)
    if i: a = over(a, [(cw.lit(cw.stroke(cw.ONE, 1., *pose, .12, .06, -3), glow), 0, dy, 1)]); a = bloom(a, x - 4, y + dy, h, (240, 100, 36), .16 * glow)
    return np.where((((YY >= 196) & (YY < 216)) | ((YY >= 222) & (YY < 242)))[..., None], bg, a)
def _bench_light(on=1., x=150): return .54 + .70 * on * lamp(x, 0, 340)
def _case_on_knees(t, dx, dy, li, both):   # the case from people.py on his knees, his fists on its handle; dx = where he sits
    p = [(keep('case', _case), dx - 6, 134 + dy, li)]
    for sd in ((-1, 1) if both else (1,)): wx, wy = CX + dx - 6 + sd * 52, 238; p += [(arm_to('coat', wx, wy, sd, CX + dx + sd * 104, 284, dx), 0, dy, li), (H_(240 + sd * 52, 238, 180 - 166 if sd < 0 else 166, 'fist', sd, n=6 - (sd > 0)), dx - 6, dy, li)]
    return p
def c6_sit(t, T, c):   # he lets himself down on the bench, her suitcase on his knees, and looks at the empty place beside him
    import stop; p = t / T; dn = -round(24 * (1 - ease(p / .30))) + round(3 * np.sin(np.pi * np.clip((p - .28) / .12, 0, 1))); li = _bench_light(1 + .02 * np.sin(t * 9)); img = stop.CLOSE(t, push=(p - .5) * .5)
    e = look(p, [(-1, 0, 3), (.42, -5, 1), (.70, -5, 3), (.86, 0, 3)]); d = p > .86 or p < .34
    img = over(img, him(t, 'down' if d else 'sad', 'coat', 0, e, lid_at(t, None, 3.3, .2, ((.40 * T, .40 * T + .12, 'half'), (.85 * T, .85 * T + .12, 'half'))), 50, dn, 2 * (p > .84), li=li) + _case_on_knees(t, 50, dn, li, False))
    return puff(puff(img, 270, 142 + dn, t - .36 * T), 270, 142, t - .8 * T)
def c6_near(t, T, c):   # "Good. Now there are two of us." He does not look up; behind him the pale plate comes nearer, in steps, whenever the lamp dips
    import stop; g = c.word(42, 17); q = t / T; at = [g * .30, g * .58, g - .75]; on = 1 - sum(.45 * mix(t, a - .2, a + .3, .2) for a in at); img = stop.CLOSE(t, on=on, push=(q - .5) * .4); i = sum(t > a for a in at); li = .40 * (.7 + .3 * on) * (1 - 1.6 * (1 - on)); gl = (.60 + .12 * np.sin(t * 1.9)) * (1 - 2 * (1 - on))   # it sinks into the dark with the lamp, and there, in one frame, it is nearer
    img = _behind(img, i, t, li, gl)
    li = _bench_light(on) * .96; tr = (np.sin(t * 21) > .3) * (np.sin(t * 2.3) > .45) * (t < g)   # his hands shake until he speaks
    said = c.off(42); lids = ((g - .5, g - .36, 'shut'), (said + .15, said + 1.1, 'shut')); m = c.mouth(42, t) if t >= g - .05 else 0
    img = over(img, him(t, 'down' if t < g - .2 else 'sad', 'coat', m, (0, 3) if t < said + 1.1 else (4, 2), lid_at(t, 'half' if g - .2 <= t else None, 3.9, .3, lids), 0, 0, 3 if t < g - .3 else 2, li=li) + [(l, x + int(tr), y, a) for l, x, y, a in _case_on_knees(t, 0, 0, li, True)])
    for a in (.6, 3.0, 5.2, g + .4, g + 2.6): img = puff(img, 224, 146, t - a, .6)
    return grade(img, (.90, .94, 1.0))

ROWS = (('NEVER', 215, 33), ('WAIT', 242, 85), ('ALONE', 214, 137))
def _strokes():   # the letters of the rule board (Shorts' GLYPH), as the way the brush goes: [(x0, y0, x1, y1, paints)], and at which segment each letter starts
    from counter import GLYPH
    r = np.random.default_rng(6); o = []; at = []; p = None
    for w_, x, y in ROWS:
        for ch in w_:
            ww = {'W': 37, 'N': 31, 'I': 8}.get(ch, 28); dy = int(r.integers(-2, 3)); at.append(len(o))
            for st in GLYPH[ch]:
                Q = [(x + a * ww + r.normal(0, .5), y + dy + b * 34 + r.normal(0, .6)) for a, b in st]
                if p: o.append((*p, *Q[0], False))
                o += [(*a, *b, True) for a, b in zip(Q, Q[1:])]; p = Q[-1]
            x += ww + 13
    return o, at
def _way(): o, at = _strokes(); e = np.cumsum([0] + [np.hypot(c - a, d - b) * (1 if k else .45) + .01 for a, b, c, d, k in o]); return o, e, e[at + [len(o)]]
def brush_at(n): o, e, _ = keep('way', _way); i = min(len(o) - 1, int(np.searchsorted(e, n, 'right')) - 1); a, b, c, d, _ = o[i]; f = np.clip((n - e[i]) / (e[i + 1] - e[i]), 0, 1); f = f if o[i][4] else ease(f); return a + (c - a) * f, b + (d - b) * f
def _paint():   # -> bare board, painted board, and for every pixel how far the brush has come when it turns red
    L = Layer(); g = streaks(L.m.shape, 5, 8, 34, 1, .6)
    for y, h in ((24, 52), (77, 51), (129, 53)): k = L.rect(196, y, 236, h - 1); L.put(k, 'paper', S(6)); step(L, k & (g > .85), 1); step(L, k & (g < -.7), -1); tone(L, L.rect(196, y, 236, 1), 7); tone(L, L.rect(196, y + h - 2, 236, 1), 4); L.put(L.rect(196, y + h - 1, 236, 1), 'void', S(3))
    b = L.rect(196, 24, 236, 157); L.put(grow(b) & ~b, 'void', S(2)); tone(L, b & (L.xx > 428), 4); [L.put(L.ell(x, y, 2.2, 2.2), 'metal', S(4)) for x in (204, 424) for y in (34, 172)]
    o, e, la = keep('way', _way); born = np.full(L.m.shape, 1e9); r = np.random.default_rng(3)
    for (x0, y0, x1, y1, k), e0, e1 in zip(o, e, e[1:]):
        if not k: continue
        m = int(np.hypot(x1 - x0, y1 - y0)) + 1; q0, q1 = r.uniform(2.7, 3.5, 2)
        for i in range(m + 1):
            f = i / m; q = q0 + (q1 - q0) * f; X, Y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f; a, d = round(Y) + PAD, round(X) + PAD; z = np.s_[a - 5:a + 6, d - 5:d + 6]; u, v = L.xx[z] - X, L.yy[z] - Y; hit = (np.abs(u + .4 * v) < q) & (np.abs(v - .4 * u) < q); born[z] = np.where(hit, np.minimum(born[z], e0 + (e1 - e0) * f), born[z])
    for x, y, i, ln in ((262, 66, 2, 7), (344, 68, 5, 11), (247, 118, 6, 9), (357, 120, 9, 6), (283, 170, 11, 8), (383, 172, 14, 6)):   # paint runs in the rain, slowly
        for j in range(ln): z = L.rect(x, y + j, 2 if j < ln - 2 else 1, 1); born[z] = np.minimum(born[z], la[i] + 14 + 9 * j)
    k = born < 1e9; F = L.copy(); n = blobs(L.m.shape, 12, 14, 2); F.put(sh(k, 1, 1) & ~k, 'paper', S(4)); born[sh(k, 1, 1) & ~k] = sh(born, 1, 1)[sh(k, 1, 1) & ~k]; F.put(k, 'red', S(4)); tone(F, k & (n + .8 * g > .5), 5); tone(F, k & ~sh(k, 1, 1), 5); tone(F, k & ~sh(k, -1, -1), 3); return L, F, born
def painted(n): a, b, born = keep('paint', _paint); L = a.copy(); k = born <= n; L.m[k], L.s[k] = b.m[k], b.s[k]; return L
def _painter():   # Tobias from behind, on the ladder: head and shoulders, wet
    L = Layer(); x0 = 96
    for sd in (1, -1): k = part(L, L.poly([(x0 + sd * 60, 120), (x0 + sd * 68, 120), (x0 + sd * 84, 330), (x0 + sd * 74, 330)]), 'wood', 4 + (sd < 0)); step(L, k & ~sh(k, 2, 0), 1)
    for y in (150, 206, 262): k = part(L, L.poly([(x0 - 66, y), (x0 + 66, y), (x0 + 68, y + 8), (x0 - 68, y + 8)]), 'wood', 5); tone(L, k & (L.yy > y + 5), 3)
    P = lambda pts: shape(L, [(x0 + a, b) for a, b in pts])
    k = part(L, P([(-24, 128), (24, 128), (56, 142), (76, 164), (84, 210), (88, 340), (-88, 340), (-84, 210), (-76, 164), (-56, 142)]), 'coat', 4); tone(L, k & P([(-90, 120), (-40, 134), (-54, 200), (-50, 340), (-100, 340)]), 5); tone(L, k & P([(40, 130), (58, 200), (52, 340), (100, 340), (100, 130)]), 3); step(L, k & strand(L, [(x0, 168), (x0 + 2, 230), (x0, 320)]), -2)
    for p, w in (([(-60, 170), (-46, 210), (-56, 260)], 8), ([(52, 168), (38, 214), (50, 262)], 8), ([(-26, 190), (-14, 230), (-24, 290)], 6), ([(24, 196), (12, 240), (20, 292)], 6)): q = lock(L, [(x0 + a, b) for a, b in p], w, 0, .4); step(L, k & q, -1); step(L, k & sh(q, -3, 0) & ~q, 1)
    k = part(L, P([(-15, 100), (15, 100), (19, 134), (-19, 134)]), 'skin', 4); tone(L, k & (L.xx > x0 + 5), 3)
    k = part(L, P([(-27, 122), (0, 130), (27, 122), (34, 138), (22, 150), (0, 154), (-22, 150), (-34, 138)]), 'coat', 5); tone(L, k & (L.xx > x0 + 10), 4); tone(L, k & ~sh(k, 0, 1), 6)
    for sd in (-1, 1): part(L, P([(sd * 38, 66), (sd * 47, 66), (sd * 46, 84), (sd * 38, 92)]), 'skin', 5 if sd < 0 else 4)
    k = part(L, P([(-38, 60), (-34, 32), (-14, 16), (12, 14), (34, 30), (40, 58), (37, 86), (22, 106), (0, 111), (-22, 106), (-37, 88)]), 'wood', 3); tone(L, k & (L.xx > x0 + 16), 2)
    for a, b, d in ((-30, -34, 92), (-22, -26, 102), (-13, -15, 108), (-4, -5, 111), (6, 6, 111), (15, 16, 107), (24, 27, 100), (31, 35, 90)): q = part(L, lock(L, [(x0 + a * .35, 24), (x0 + a, 56), (x0 + b, d)], 11), 'wood', 3 if a < 10 else 2); tone(L, q & ~sh(q, 1, 0), 5 if a < 6 else 3); tone(L, q & ~sh(q, -1, 0), 2)
    return L
def _brush():   # brush, its wet tip at (0, 0) of the screen's middle (240, 135)
    L = Layer(); x, y = 240, 135; k = part(L, lock(L, [(x - 44, y + 34), (x - 14, y + 11)], 5, 1, 1), 'wood', 5); tone(L, k & ~sh(k, 0, 1), 6); part(L, L.poly([(x - 16, y + 9), (x - 11, y + 15), (x - 6, y + 9), (x - 10, y + 4)]), 'metal', 5); k = part(L, L.poly([(x - 10, y + 4), (x - 5, y + 9), (x + 1, y + 1), (x, y - 1)]), 'red', 4); tone(L, k & ~sh(k, 0, 1), 6); return L
def _pot(): L = Layer(); k = part(L, L.poly([(148, 224), (184, 224), (181, 262), (151, 262)]), 'metal', 4); tone(L, k & (L.xx < 156), 6); tone(L, k & (L.xx > 174), 2); e = part(L, L.ell(166, 224, 18, 5), 'metal', 5); L.put(L.ell(166, 225, 15, 3.6), 'red', S(4)); L.put(L.ell(162, 224, 6, 1.4), 'red', S(6)); L.put(L.rect(153, 228, 4, 14) | L.rect(159, 228, 2, 8), 'red', S(4)); k = part(L, L.rect(140, 262, 54, 6), 'wood', 5); return L
def c6_paint(t, T, c):   # letter by letter, in the rain
    import stop; end = c.word(46, 16) + .6; la = keep('way', _way)[2]; n = float(np.interp(t, [0, c.word(46, 14), c.word(46, 15) + .2, end], [.8 * la[1], la[7], la[9] + .5 * (la[10] - la[9]), la[14]])); bx, by = brush_at(n); bd = painted(n + 60 * max(0, t - end))
    if t > end: k = ease((t - end) / .9); bx, by = bx - 60 * k, by + 58 * k   # done: the arm sinks, he looks at it
    bx, by = round(bx), round(by); sway = round(np.interp(bx, [220, 410], [-3, 11])); up_ = round(np.interp(by, [40, 190], [-3, 3])); fl = 1 + .02 * np.sin(t * 9); img = keep('paintbg', lambda: grade(stop.CLOSE(0.), (.72, .76, .84))).copy(); li = _bench_light(fl); wx, wy = bx - 60, by + 76
    img = over(img, [(bd, 0, 0, .62 + .42 * lamp(300, 40, 260) * fl), (keep('pot', _pot), 0, 0, li), (arm_to('coat', wx, wy, 1, 206 + sway, 240 + up_, sway - 144 - 16), 0, 0, li), (keep('painter', _painter), sway, up_, li), (keep('brush', _brush), bx - 240, by - 135, 1.), (H_(200, 150, -42, 'pinch', -1), wx - 200, wy - 150, li * 1.02)])
    return stop.rain(img, t, roof=False)

# ================================================================== the long years
def _golden(img, t, cx, cy, r, a=.55): g = np.clip(1 - np.hypot(XX - cx, (YY - cy) * .8) / r, 0, 1); return glowing((img * (1 + np.clip(g * 1.7, 0, 1)[..., None] * np.array((.16, -.10, -.44)) * min(1, a * 2.2))).clip(0, 255), g, (255, 186, 96), a * .7)
def _door():   # the open door of Bus 13 at the left edge, warm light behind it
    L = Layer(); L.put(L.xx < 62, 'glow', S(2)); tone(L, L.xx < 38, 3); tone(L, L.xx < 10, 4); L.e[L.xx < 62] = L.s[L.xx < 62]
    for y in (60, 150): L.put(L.rect(-PAD, y, 80, 3), 'wood', S(6), .5)
    k = L.rect(46, -PAD, 5, 400); L.put(grow(k), 'void', S(2)); L.put(k, 'glow', S(5), .7); tone(L, L.rect(49, -PAD, 2, 400), 2)
    k = L.rect(62, -PAD, 22, 400); L.put(k, 'red', S(4)); g = blobs(L.m.shape, 44, 12, 2); L.put(k & (g > .35), 'wood', S(3)); tone(L, L.rect(62, -PAD, 2, 400), 7); L.put(L.rect(82, -PAD, 2, 400), 'void', S(2)); L.put(L.rect(66, -PAD, 3, 400), 'void', S(5)); [L.put(L.rect(75, y, 3, 3), 'metal', S(4)) for y in range(-10, 280, 34)]; return L
def _steps():   # two iron-edged steps, golden from inside; for a shoe that comes from the right
    L = Layer()
    L.put(L.yy > 226, 'road', S(3)); g = streaks(L.m.shape, 15, 6, 24); step(L, (L.yy > 226) & (g > .6), 1); L.put(L.poly([(150, 232), (300, 232), (420, 300), (60, 300)]), 'road', S(5)); step(L, L.poly([(170, 232), (250, 232), (300, 300), (120, 300)]), 1)
    L.put(L.rect(-PAD, -PAD, 230, 400), 'glow', S(2)); tone(L, L.poly([(-24, -24), (120, -24), (90, 150), (-24, 170)]), 3); tone(L, L.poly([(-24, -24), (70, -24), (40, 130), (-24, 140)]), 4); L.e[L.xx < 206] = L.s[L.xx < 206] * .9
    for y0, y1, x1, n in ((96, 128, 150, 4), (162, 200, 214, 5)):
        k = part(L, L.rect(-PAD, y0, x1 + PAD, y1 - y0), 'wood', n); tone(L, k & (L.yy > y0 + 7), n - 2); step(L, k & (g > .5), 1); L.put(L.rect(-PAD, y0, x1 + PAD, 3), 'glow', S(5), .6); L.put(L.rect(-PAD, y0 + 3, x1 + PAD, 4), 'metal', S(4))
        for x in range(-20, x1 - 4, 9): L.put(L.rect(x, y0 + 4, 4, 1), 'metal', S(6))
        k = part(L, L.rect(-PAD, y1, x1 + PAD - 8, 30), 'red', 2)
    k = part(L, L.rect(214, -PAD, 26, 250), 'red', 4); g = blobs(L.m.shape, 46, 13, 2); L.put(k & (g > .3), 'wood', S(3)); tone(L, L.rect(214, -PAD, 3, 250), 6); k = part(L, L.rect(-PAD, 226, 264, 8), 'void', 5); return L
def _boot():   # his shoe and coat hem, coming from the right, toe to the left; sole y 160, toe x 130
    L = Layer(W + 160, H + 160); tube(L, [(226, -60, 34), (224, 60, 30), (214, 118, 24)], 'coat', 4, 1.6)
    for p, w in (([(222, 20), (208, 66), (216, 108)], 8), ([(238, 30), (232, 74), (234, 104)], 6)): q = lock(L, p, w, 0, .4) & (L.m == MATS['coat']); step(L, q, -1); step(L, sh(q, -3, 0) & ~q & (L.m == MATS['coat']), 2)
    k = part(L, shape(L, [(190, 116), (238, 114), (244, 140), (240, 153), (150, 154), (132, 153), (129, 145), (138, 137), (164, 131)]), 'void', 6); tone(L, k & shape(L, [(134, 146), (142, 139), (166, 133), (188, 122), (192, 128), (168, 140), (146, 146)]), 5, 'coat'); L.put(k & lock(L, [(140, 143), (152, 138), (168, 135)], 3, .2, .3), 'glow', S(3)); L.put(k & strand(L, [(172, 130), (182, 140), (184, 153)]), 'void', S(3))
    for i in range(4): L.put(L.line([(180 + i * 6, 121 - i), (190 + i * 6, 127 - i)], 1), 'coat', S(6)); 
    q = part(L, L.poly([(128, 154), (244, 154), (244, 160), (206, 160), (204, 157), (190, 157), (188, 160), (130, 160)]), 'void', 4); L.put(L.rect(130, 154, 60, 1), 'glow', S(2))
    m = L.m == MATS['coat']; tone(L, m & ~sh(L.m > 0, 1, 0) | m & sh(~(L.m > 0), 2, 0) & (L.yy < 112), 4, 'glow'); return L
def _coat_hem():   # the skirts of the coat hang in front of the leg
    L = Layer(W + 160, H + 160); k = part(L, L.poly([(182, -PAD), (440, -PAD), (446, 90), (428, 98), (410, 88), (392, 100), (372, 90), (352, 99), (336, 90), (318, 100), (300, 91), (286, 90), (270, 102), (254, 92), (236, 100), (222, 90), (206, 97), (190, 88)]), 'coat', 4)
    for p, w in (([(204, -20), (200, 40), (206, 92)], 9), ([(234, -20), (238, 40), (230, 90)], 9), ([(268, -20), (262, 40), (272, 96)], 10), ([(298, -20), (302, 40), (296, 92)], 9), ([(340, -20), (334, 40), (344, 94)], 10), ([(384, -20), (390, 40), (380, 96)], 10)): q = lock(L, p, w, .4, .5) & k; step(L, q, -1); step(L, sh(q, -4, 0) & ~q & k, 1)
    tone(L, k & ~sh(k, 2, 0), 3, 'glow'); return L
def c8_step(t, T, c):   # one foot on the step; then the warmth on his face
    cut_ = c.word(57, 6) + .15; k = ease((t - cut_) / .8)
    def low():
        s = ease((t + .1) / 1.3); a = np.sin(np.pi * s); x, y = round(110 * (1 - s)), round(66 * (1 - s) - 30 * a) + round(1.4 * np.sin(np.pi * np.clip((t - 1.25) / .3, 0, 1))); fl = 1 + .02 * np.sin(t * 5); img = np.zeros((H, W, 3), np.uint8); img[:] = (10, 20, 34); img = over(keep('lowbg', lambda: grade(stop_close(0.), (.42, .5, .62))), [(keep('steps', _steps), 0, 0, fl)])
        li = np.clip(1.15 - (XX - 120) / 420, .55, 1.1) * fl; img = over(img, [(keep('boot', _boot), 118, 80, li * .72), (keep('boot', _boot), x - 20, y + 2, li), (keep('hem', _coat_hem), round(x * .55) + round(1.3 * np.sin(t * 1.1)) + 6, round(y * .4), li)]); img = _golden(img, t, 40, 60, 330, .34 * fl); return dust(img, t, 16, 10, 20, 230, 220)
    def face():
        q = c.word(57, 9); u = t - q; warm = ease(u / 1.6); fl = 1 + .02 * np.sin(t * 5); img = over(keep('facebg', lambda: grade(stop_close(0.), (.5, .56, .66))), [(keep('door', _door), 0, 0, fl)]); li = np.clip(1.22 - (XX - 170) / 260, .5, 1.12) * fl
        a, b = c.word(57, 13), c.off(57); lid = ((a - .2, a - .06, 'half'), (a - .06, b - .6, 'shut'), (b - .6, b - .45, 'half')); m = 'warm' if u < .4 else 'smile' if t < b else 'sad'
        img = over(img, him(t, m if m != 'warm' else 'sad', 'long', 0, look(t, [(-9, -5, 0), (b - .4, -5, 1), (b + .5, -2, 3)]), lid_at(t, 'low', 4.1, .4, lid), 34, 0, -1 if a < t < b - .5 else 0, li=li)); img = _golden(img, t, 60, 90, 300, (.30 + .16 * warm) * fl); return dust(img, t, 22, 60, 10, 330, 250, a=.7)
    return low() if k <= 0 else face() if k >= 1 else dissolve(low(), face(), k)
def stop_close(t, **k): import stop; return stop.CLOSE(t, **k)
def c8_fade(t, T, c):   # the light goes out of his face, one shade at a time
    z = c.off(62); ws = [c.word(62, n) for n in (4, 7, 10, 12, 13, 14)]; f = sum(float(ease((t - w) / .7)) for w in ws) / 6; img = blend(keep('fadeA', lambda: stop_close(0., light='dawn')), keep('fadeB', lambda: grade(stop_close(0., on=.35), (.70, .76, .88))), np.clip(f * 1.15, 0, 1))
    li = (1.12 - .52 * f) * np.where(XX < 250, 1, 1 - .12 * f); m = 'smile' if f < .16 else 'calm' if f < .5 else 'gone'; b = look(f, [(-1, 2, 0), (.2, 0, 0), (.6, 0, 1)])
    img = over(img, him(t, m, 'long', 0, b, lid_at(t, 'open' if f < .3 else 'low' if f < .7 else 'half', 3.6 + 2 * f, .6, ((z + .95, z + 1.15, 'down'), (z + 1.15, z + 1.6, 'shut'), (z + 1.6, z + 1.8, 'down'))), 0, 0, round(2 * f), li=li, spark=round((1 - .85 * f) * 4) / 4)); img = _golden(img, t, 90, 60, 340, .34 * (1 - f)); img = puff(puff(img, 224, 148, t - z - .1, .55), 224, 148, t - z - 1.75, .55); return grade(img, tuple(1 - f * (1 - v) for v in (.80, .88, .98)))

# ---- in the trees, looking back at the stop
def _dark():   # near trunks left and right, ferns below; the clearing in between stays open
    L = Layer(); r = np.random.default_rng(3)
    for x, w, m, v in ((438, 54, 'near', .62), (-14, 26, 'near', .55)): trunk(L, x, -PAD, H + PAD, w, m, 40 + x, v, -1, 5, False)
    branch(L, 420, 60, 150, 90, 7, 'near', 8, .5, 4); branch(L, 8, 40, 30, 70, 6, 'near', 9, .45, 4); foliage(L, [(x, 272 - r.integers(0, 14), r.integers(20, 32), r.integers(12, 20)) for x in range(-20, 500, 20)], 'near', 11, base=.42, amp=.36, dens=.5); return L
def _moontree(): L = Layer(); trunk(L, 380, -PAD, GY + 2, 28, 'fog3', 77, .34, -1, 0); return L   # stands in front of the moon: the woods are mirrored at the right, and there must not be two
def _boy(u):   # the Shorts' sprite; u = 1: laughing, everything above the lap one pixel up, the feet stay
    L = lift(wr.seated('calm')); k = PAD + 212
    if u: L.m[:k - 1], L.s[:k - 1], L.e[:k - 1] = L.m[1:k].copy(), L.s[1:k].copy(), L.e[1:k].copy()
    return L
def trees(t, who, T, laugh=None):   # finished picture: he stands in the dark and looks back at the lit stop. who = '' / 'wren' / 'counter', both only as their own modules draw them
    import stop; p = []; X = 112
    if not who:   # only the woods around him, the stop is out of the picture
        u = t / T - .5; return over(stop.paint([(stop.once(stop.sky, 'cloud'), 0, 0, .55)] + [(stop.once(stop.woods, i), round((2, 4, 7)[i] * u), 0, (.62, .58, .54)[i]) for i in range(3)]), [(keep('dark', _dark), -round(3 * u), 0, .8)])
    if who == 'wren': u = int(laugh is not None and laugh < t < laugh + 1.5 and int((t - laugh) * 6) % 2); p = [(keep(('boy', u), _boy, u), 0, 0)]
    if who == 'counter': import counter_w; p = [(q, 0, 0) for q in counter_w.seated()]
    img = stop.scene(t, parts=p, push=t / T - .5, dim=.9, trees=[(keep('moontree', _moontree), 0, 0)]); img = np.hstack([img[:, X:], img[:, :-X - 1:-1]]); return over(grade(img, (.80, .86, .96)), [(keep('dark', _dark), -round(3 * (t / T - .5)), 0, .8)])
def _tree_light(t, k=1., dx=88): x = XX + 88 - dx; return np.clip(.84 - (x - 270) / 330, .46, .86) * k * (1 + .02 * np.sin(t * 9)) + .24 * np.clip(1 - np.abs(x - 296 - .2 * (YY - 104)) / 40, 0, 1) * k
def _night(img): return grade(img, (.88, .94, 1.04), (0, 0, 2))
def c10_watch(t, T, c):   # it sits there alone and counts; his hand goes to his mouth
    look_, knew, cnt = c.word(70, 6), c.word(70, 17), c.word(70, 26); up = ease((t - cnt + .1) / 1.3); img = trees(t, 'counter', T); li = _tree_light(t); lean = round(5 * ease((t - knew) / 2.)); cl = t > cnt
    e = look(t, [(-9, 3, 2), (look_ - .3, -5, 1)]); lids = ((look_ - .32, look_ - .2, 'half'), (cnt + 1.7, cnt + 2.1, 'shut'))
    tr = int(np.sin(t * 13) > .72 and up >= 1); D = 92 - lean; (sx, sy), (hx, hy) = shoulder('long', 1, D), hang('long', 1, D); z = lambda a, b: round(a + (b - a) * up); wx, wy = z(hx, 366 - lean), z(hy, 176); arm = [(arm_to('long', wx, wy, 1, z(sx + 4, 438), z(sy + 92, 272), D), 0, breath(t), li), (H_(372, 176, -148, 'flat', 1, mat='pale'), wx - 372, wy - 176 + tr, np.minimum(1, li * 1.12))] if up > 0 else []
    img = over(img, him(t, 'sad' if t > look_ else 'tired', 'long', int(knew < t < cnt + .9 and t > knew + .6), e, lid_at(t, None if t > look_ else 'low', 3.4, .2, lids), 92 - lean, 0, round(up), li=li, lifted=(False, up > 0)) + arm)
    for a in (1.0, 4.2, 7.4): img = puff(img, 312, 146, t - a, .4)
    return _night(img)
def c11_tired(t, T, c):   # his eyes close, all by themselves
    s = c.word(78, 2); img = trees(t, '', T); D = -34; li = _tree_light(t, dx=D); n = float(ease((t - s) / 1.4)); back = ease((t - T + .7) / .5)
    lids = ((s + .1, s + .7, 'low'), (s + .7, s + 1.2, 'half'), (s + 1.2, T - .55, 'shut'), (T - .55, 1e9, 'half')); img = over(img, him(t, 'tired' if t < s else 'sad', 'long', 0, (-4, 2), lid_at(t, 'low', 9, 5, lids), D, 0, round(4 * n - 2 * back), round(2 * n), li=li)); return _night(puff(img, 216 + D, 148, t - s - .5, .5))
def c11_boy(t, T, c):   # the small red coat in the light; he would like to be glad about it
    a, laugh, off, kind, she = c.on(79), c.word(79, 12), c.off(79), c.on(80), c.word(80, 3); img = trees(t, 'wren', T, laugh); li = _tree_light(t, 1.04); end = c.off(80)
    m = 'tired' if t < a - .4 else 'sad' if t < laugh + .5 else 'smile' if t < she + 1.3 else 'guilt'; e = look(t, [(-9, 0, 3), (a - .5, -5, 1), (end - .1, 0, 3)]); lids = ((a - .5, a - .4, 'half'), (end - .2, end, 'half'), (end, 1e9, 'down'))
    img = over(img, him(t, m, 'long', 0, e, lid_at(t, 'low', 3.8, .9, lids), 88 - round(3 * ease((t - a) / 2)), 0, round(2 * ease((t - end + .2) / .8)), li=li))
    for q in (2.4, 6.4, 10.2): img = puff(img, 308, 146, t - q, .4)
    return _night(img)

def _tilt_hat(dy, dx=0): return (_mem(_b_top, 'long'), dx, dy)
def bare(mood, mouth=0, eyes=(0, 0), lid=None, spark=1.): return _head(mood, 'long', int(mouth), int(eyes[0]), int(eyes[1]), lid, spark, False)   # 'long' without the hat: the hat moves by itself
def c2_memory(t, T, c):   # a memory, cold: he tips his hat, the light of a bus goes over him, he is gone
    said, bus, me = c.word(10, 6), c.word(10, 10), c.word(10, 14); tip = mix(t, said - 1.1, bus - .2, 1.3); sweep = np.clip((t - bus + .2) / 2.4, 0, 1); go = ease((t - me) / 1.6)
    img = keep('membg', lambda: grade(stop_close(0., on=.5), (.55, .66, .86))).copy(); lightx = 80 + 420 * sweep; beam = np.clip(1 - np.abs(XX - lightx - .3 * (YY - 135)) / 70, 0, 1) * np.sin(np.pi * sweep)
    li = np.where(XX < 250 + .16 * (YY - 110), .92, .34) * (1 - .62 * go) + .45 * beam; hat_dy = round(6 * tip); m = 1 if said < t < bus - .5 and int(t * 5) % 3 == 0 else 0; e = look(t, [(-9, 0, 0), (bus - .1, 4, 0), (me - .2, 0, 1)])
    h = bare('calm', m, e, lid_at(t, 'low', 4.4, 2.2), spark=1. if go < .5 else .5); up = float(ease(tip * 1.25)); b = _mem(_coat_body, up > 0, False); (hx, hy) = hang('long', -1); wx, wy = round(114 + (hx - 114) * (1 - up)), round(116 + hat_dy + (hy - 116) * (1 - up)); dx = round(3 * (t / T - .5))
    img = over(img, [(b, dx, breath(t, 1.2), li), (h, dx, round(2 * tip), li), (_mem(_b_top, 'long'), dx, hat_dy, li)] + ([(arm_to('long', wx, wy, -1, *swing('long', 114, 122, up, -1)), dx, breath(t, 1.2), li), (H_(114, 128, -52, 'pinch', 1, mat='pale'), dx + wx - 114, wy - 128, li)] if up > 0 else []))
    img = glowing(img, beam * .8, (255, 220, 160), .4); g = img.astype(np.float32); lum = (g @ np.array((.3, .59, .11), np.float32))[..., None]; g = g * .52 + lum * np.array((.40, .48, .58)) ; img = np.clip(g * 1.04 + (1, 4, 9), 0, 255).astype(np.uint8); return puff(puff(img, 226, 148, t - said - .3, .5), 226, 148, t - bus - 1.2, .5)


def _rule(): import people; return people._sign()   # the old board of Part 2, x 37 to 177, y 23 to 105
def _bundle(i):   # 0 open notebook, 1 closed, 2 and 3 the oilcloth folds over it, 4 tied up. middle (240, 214)
    L = Layer(); x, y = 240, 214; P = lambda pts: L.poly([(x + a, y + b) for a, b in pts])
    if i == 0:
        part(L, P([(-44, -22), (44, -22), (47, 22), (-47, 22)]), 'wood', 3)
        for sd in (-1, 1):
            k = part(L, P([(0, -19), (sd * 20, -24), (sd * 41, -20), (sd * 43, 17), (sd * 21, 13), (0, 18)]), 'paper', 6 if sd < 0 else 5); step(L, k & (np.abs(L.xx - x) < 5), -1)
            for j in range(6): q = strand(L, [(x + sd * 6, y - 12 + j * 5), (x + sd * 20, y - 16 + j * 5), (x + sd * (36 - (j * 7) % 11), y - 13 + j * 5)]) & k; L.put(q & ((L.xx.astype(int) * 3 + j) % 11 > 1), 'sky', S(3))
        return L
    if i in (2, 3): k = part(L, P([(-46, -14), (0, -40), (46, -14), (44, 20), (0, 38), (-44, 20)]), 'coat', 5.2); step(L, k & strand(L, [(x - 40, y - 10), (x, y + 2), (x + 40, y - 10)]), -1)
    if i < 4: k = part(L, P([(-26, -20), (26, -21), (27, 19), (-25, 20)]), 'wood', 4); tone(L, k & (L.xx < x - 19), 3); tone(L, k & ~sh(k, 0, 1), 6); L.put(P([(-24, 17), (26, 16), (26, 19), (-24, 20)]), 'paper', S(6)); step(L, k & (blobs(L.m.shape, 9, 9, 2) > .6), 1); L.put(k & strand(L, [(x - 10, y - 8), (x + 12, y - 9)]), 'glow', S(3))
    if i == 3: k = part(L, P([(-46, -14), (-20, -28), (8, -22), (10, 22), (-18, 28), (-44, 20)]), 'coat', 5.8); tone(L, k & ~sh(k, 1, 1), 6.5); step(L, k & strand(L, [(x - 38, y - 4), (x - 10, y + 2), (x + 6, y - 6)]), -1)
    if i == 4:
        k = part(L, P([(-29, -22), (28, -24), (31, 20), (-28, 23)]), 'coat', 5.8); tone(L, k & ~sh(k, 1, 1), 6.5); tone(L, k & (L.xx > x + 18), 5); step(L, k & (strand(L, [(x - 24, y - 16), (x - 6, y - 4), (x + 22, y - 14)]) | strand(L, [(x - 20, y + 16), (x + 4, y + 8), (x + 24, y + 14)])), -1)
        for p in ([(x - 28, y), (x + 30, y - 2)], [(x + 1, y - 23), (x + 2, y + 21)]): q = L.line(p, 2); L.put(grow(q) & k, 'void', S(2)); L.put(q, 'paper', S(6))
        L.put(L.line([(x + 1, y - 1), (x - 6, y - 8), (x - 9, y - 3), (x + 1, y - 1), (x + 9, y - 8), (x + 11, y - 2), (x + 1, y - 1)], 1), 'paper', S(7))
    return L
def c11_hide(t, T, c):   # closes the notebook, wraps it, carries it over, pushes it up behind the board, straightens his hat, and looks up the road
    p = t / T; i = 0 if p < .13 else 1 if p < .24 else 2 if p < .31 else 3 if p < .39 else 4; go = float(ease((p - .46) / .15)); slid = float(ease((p - .625) / .09)); back = float(ease((p - .735) / .11)); fix = mix(p, .81, .92, .07); img = stop_close(t, push=(p - .5) * .5); li = _bench_light(1 + .02 * np.sin(t * 9), 230); dx = 86; R_ = lambda a, b, f: a + (b - a) * f
    jog = lambda a: round(3 * np.sin(np.pi * np.clip((p - a) / .035, 0, 1))); j = jog(.115) + jog(.225) + jog(.30) + jog(.375); trem = int(p < .12 and np.sin(t * 17) > .8); w = 47 if i == 0 else 46 if i in (2, 3) else 38
    bx, by = round(R_(R_(326, 142, go), 128, slid)), round(R_(R_(222, 152, go) - 10 * np.sin(np.pi * go), 64, slid)); bun = (keep(('bundle', i), _bundle, i), bx - 240, by - 214 + trem, np.minimum(li * 1.4, .95)); board_ = (keep('rule', _rule), 0, -round(2 * mix(p, .63, .76, .03)), .55 + .5 * lamp(200, 0, 260))
    e = look(p, [(-1, 0, 3), (.42, -5, 0), (.80, 0, 1), (.90, 4, 1)]); dn = p < .42; m = 'down' if dn else 'sad' if p < .9 else 'stern'; hat = round(-3 * fix); lean = round(3 * go * (1 - back))
    turn = float(ease((p - .42) / .05)); hx, hy = hang('long', -1, dx); lx, ly = round(R_(R_(bx - w - 18, bx - 6, turn), hx, back)), round(R_(by + 40 + 5 * turn + j, hy, back)); ang = -40 - 10 * round(5.5 * turn); H1 = lambda pose: (H_(300, 262, ang, pose, 1, mat='pale'), lx - 300, ly - 262, li)   # his arm on the left of the picture carries the bundle
    hx, hy = hang('long', 1, dx); k = float(ease((p - .42) / .07)); up = float(ease(fix * 1.25)); rx, ry = (round(R_(bx + w + 18, hx, k)), round(R_(by + 40 - j, hy, k))) if up <= 0 else (round(R_(hx, 440, up)), round(R_(hy, 118 + hat, up)))
    ea, eb = elbow('long', lx, ly, -1, dx), elbow('long', rx, ry, 1, dx); hold = 1 - float(ease((p - .42) / .09)); sa, sb = shoulder('long', -1, dx), shoulder('long', 1, dx)
    if go < 1: E = elbow('long', 136, 197, -1, dx); ea = R_(sa[0] - 20, E[0], go), R_(296, E[1], go)   # while he carries, the elbow glides to its arrival place: solved per frame it snaps to the other side
    ea = (R_(ea[0], sa[0] - 20, hold), R_(ea[1], 296, hold)); eb = (R_(sb[0] + 4, sb[0] + 20, hold), R_(sb[1] + 92, 296, hold)) if up <= 0 else swing('long', 440, 115, up, 1, dx)
    if back > 0: ea = swing('long', 122, 109, 1 - back, -1, dx)
    lift_ = float(ease((p - .885) / .10)); q = round(56 * (1 - lift_)); case_ = []   # at last he takes her suitcase: handle and lid come up into his hand
    if lift_ > 0: hx, hy = hang('long', -1, dx); lx, ly = round(R_(hx, CX + dx - 46, lift_)), round(R_(hy, 246, lift_)); ea = R_(sa[0] - 4, CX + dx - 108, lift_), R_(sa[1] + 92, 290, lift_); case_ = [(keep('case', _case), dx - 6, 144 + q, li), (H_(188, 238, 14, 'fist', -1, n=6, mat='pale'), CX + dx - 46 - 188, 8 + q, li)]
    grip = [H1('behind'), bun, H1('thumb')] if back <= 0 else [H1('flat')]; far_ = slid > 0 and ly < 165
    img = over(img, (grip if far_ else []) + [board_, (_mem(_coat_body, back < 1 or lift_ > 0, k < 1 or up > 0), dx, breath(t), li), (bare(m, 0, e, lid_at(t, None if dn else 'low', 4.3, 1.1)), dx - lean, 2 * dn, li), (_mem(_b_top, 'long'), dx - lean, 2 * dn + hat, li)])
    arms = [(arm_to('long', lx, ly, -1, round(ea[0]), round(ea[1]), dx), 0, breath(t), li)] * (back < 1 or lift_ > 0) + [(arm_to('long', rx, ry, 1, round(eb[0]), round(eb[1]), dx), 0, breath(t), li)] * (k < 1 or up > 0)
    if k < 1: arms += [(H_(352, 262, -140, 'behind', -1, mat='pale'), rx - 352, ry - 262, li)]
    img = over(img, arms + ([] if far_ or back >= 1 else grip) + ([(H_(352, 262, -140, 'thumb', -1, mat='pale'), rx - 352, ry - 262, li)] if k < 1 else [(H_(438, 118, -132, 'pinch', -1, mat='pale'), rx - 438, ry - 118, li)] if up > 0 else []) + case_)
    for q in (.2, .44, .70, .95): img = puff(img, 300, 146, t - q * T, .45)
    return img
if __name__ == '__main__':   # self-check: sizes, exports, planted feet
    for a in ('driver', 'coat', 'long'):
        for L in (seated('still', a), standing('stand', a), standing('walk0', a), bust('calm', a)): assert isinstance(L, Layer) and (L.m > 0).sum() > 2000
        ys = np.where((standing('stand', a).m > 0).any(1))[0]; assert ys[-1] - PAD in (251, 252), ys[-1] - PAD
    print('ok')
