# Wren's acting close-ups, chapters 1 to 6, and the soft backgrounds for faces (BOX = in the phone box, EXCH = in the dusty exchange).
# He is stacked from his locked parts (cast/wren.py), so head, eyes, mouth, shoulders and the arm with the receiver move apart by whole pixels.
#   python3 acts_a.py <shot> ...   strip of 8 and the time of a frame
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
wren = tall('wren'); S, part, tone, step, lock, shape, grow, strand = (getattr(wren, n) for n in 'S part tone step lock shape grow strand'.split())
_m = {}
def lay(fn, *a):   # painted layers stay in memory
    k = (fn, a)
    if k not in _m: _m[k] = fn(*a)
    return _m[k]
def ramp(t, a, b): return float(ease((t - a) / max(1e-3, b - a)))
def flick(t): return 1 + .02 * np.sin(t * 9) + .012 * np.sin(t * 23)

# ------------------------------------------------------------------ backgrounds
def _fogbank(seed, thr, v):   # drifting fog, 900 px long: long low veils that thin out in dots, never a hard cloud
    L = Layer(900, H); a = blobs((L.m.shape[0] * 2, L.m.shape[1]), seed, 150, 3)[::2] - .9 * np.clip((120 - L.yy) / 150, 0, 1) - thr; n = np.floor(a * 3.2 + np.tile(BAYER[:4, :4], (L.m.shape[0] // 4 + 1, L.m.shape[1] // 4 + 1))[:L.m.shape[0], :L.m.shape[1]] * 1.1)
    L.put(n >= 1, 'fog1', S(v)); L.put(n >= 2, 'fog1', S(v + 1)); return L
def _night():   # outside the box: cold fog with the ghosts of trees, brighter low down
    L = Layer(); L.put(L.m == 0, 'fog1', np.clip(.02 + .0010 * (L.yy + 20) + .03 * blobs(L.m.shape, 4, 70, 2), 0, 1)); r = np.random.default_rng(8)
    for i, (x, w, m, v) in enumerate(((12, 9, 'fog2', .30), (112, 7, 'fog2', .34), (143, 8, 'fog2', .32), (351, 9, 'fog2', .33), (452, 7, 'fog2', .34), (40, 22, 'fog3', .24), (375, 26, 'fog3', .22), (472, 14, 'fog3', .26))):
        trunk(L, x, -PAD, H + PAD, w, m, 40 + i, v, 1, r.integers(-12, 12), False)
        for a, y in ((r.choice([25, 40]), r.integers(10, 120)), (r.choice([140, 155]), r.integers(0, 90))): branch(L, x, y, a, 46, max(2, w // 5), m, 60 + i, v - .04, 3)
    return L
MULL, TRAN = (-14, 72, 158, 312, 398, 480), (44, 132, 220)   # left edges of the upright bars, top edges of the cross bars
def _panes():   # what sits on the glass: old streaks of light, dust in the corners, drops
    L = Layer(); r = np.random.default_rng(3)
    for i, x in enumerate(MULL[:-1]):
        for j, y in enumerate((-44, *TRAN)):
            q = L.rect(x + 9, y + 9, 200, 80) & (L.xx < MULL[i + 1]); a = r.integers(4, 40)
            for o, w in ((a, 5), (a + 9, 2)): L.put(q & (np.abs(L.xx - x - 9 - o - (y + 88 - L.yy) * .5) < w / 2) & ((L.xx + L.yy).astype(int) % 2 == 0), 'fog1', S(2))
            for _ in range(5): u, v = x + r.integers(12, 74), y + r.integers(14, 78); L.put(L.rect(u, v, 1, 2) & q, 'fog1', S(4)); L.put(L.rect(u, v + 2, 1, r.integers(1, 12)) & q, 'fog1', S(2))
    return L
def _frame():   # the red frame from inside, a little out of focus: broad clean tones, worn edges
    L = Layer(); b = blobs(L.m.shape, 21, 16, 2)
    def bar(k, horizontal, a, w):
        L.put(k, 'red', S(2)); u = (L.yy if horizontal else L.xx) - a; tone(L, k & (u < 2), 4 if horizontal else 1); tone(L, k & (u >= 2) & (u < w * .4), 3); tone(L, k & (u >= w - 2), 1)
        L.put(k & (u >= w - 1), 'void', S(3)); step(L, k & (b > .55), 1); L.put(k & (b < -.86) & (u > 1) & (u < w - 2), 'metal', S(2))   # paint gone to the iron
    for y in TRAN: bar(L.rect(-PAD, y, W + 2 * PAD, 8), 1, y, 8)
    for x in MULL: w = 14 if x in (-14, 480) else 9; bar(L.rect(x, -PAD, w, H + 2 * PAD), 0, x, w)
    for x in MULL:
        for y in TRAN: L.put(L.ell(x + 4, y + 4, 1.6, 1.6), 'metal', S(4))
    k = L.rect(-PAD, -PAD, W + 2 * PAD, PAD + 7); L.put(k, 'red', S(2)); tone(L, k & (L.yy > 4), 5); return L
def BOX(t, on=1., fog=0):
    """-> list of compose() parts, back to front, for a face inside the phone box; on 0..1 = the lamp in the roof, fog = shift in px (camera drift, -20..20)"""
    f = round(fog); warm = .42 + (.08 + lay(lamp, 240, -30, 360, 1.25)) * on * flick(t); a = round(-((t * 3.1 + 40) % 390)); b = round(-((t * 5.3 + 150) % 390))
    return [(lay(_night), round(f * .3), 0, 1 + .25 * lay(lamp, 240, 300, 330, 1) * on), (lay(_fogbank, 5, .30, 1), a, 0, 1), (lay(_fogbank, 6, .52, 2), b, 0, 1), (lay(_panes), f, 0, .8 + .2 * on), (lay(_frame), f, 0, warm)]
def _exch():   # the dead switchboard on the left, plaster, two boarded windows with moon on the right
    L = Layer(); g = blobs(L.m.shape, 9, 46, 3); L.put(L.m == 0, 'plum', np.clip(.24 + .05 * g - .0003 * L.yy, 0, 1)); L.put(g < -.62, 'wood2', S(2))   # plaster, fallen off in places
    k = L.rect(-PAD, -PAD, 330, H + 2 * PAD); L.put(k, 'wood', np.clip(.34 + .05 * streaks(L.m.shape, 5, 8, 40, 0, .6), 0, 1)); L.put(L.rect(304, -PAD, 3, H + 2 * PAD), 'void', S(2)); L.put(L.rect(301, -PAD, 3, H + 2 * PAD), 'wood', S(4)); L.put(L.rect(296, -PAD, 1, H + 2 * PAD), 'wood', S(1))
    for x in (92, 194): L.put(L.rect(x, -PAD, 2, H + 2 * PAD), 'void', S(2)); L.put(L.rect(x + 2, -PAD, 1, H + 2 * PAD), 'wood', S(4))
    for i in range(24):   # rows of sockets, each with its dead lamp above
        for j in range(10):
            x, y = -8 + i * 13 + (i > 7) * 2 + (i > 15) * 2, 6 + 27 * j
            if x > 290: continue
            L.put(L.ell(x, y, 2.6, 2.6), 'metal', S(3)); L.put(L.ell(x, y, 1.7, 1.7), 'wood2', S(3 + (i * 7 + j * 3) % 5 // 3)); L.put(L.rect(x - 1, y - 2, 1, 1), 'metal', S(5))
            L.put(L.ell(x, y + 11, 3.4, 3.4), 'wood', S(4)); L.put(L.ell(x, y + 11, 2.3, 2.3), 'void', S(1)); L.put(L.ell(x, y + 11, 3.4, 3.4) & ~L.ell(x, y + 10, 3.4, 3.4), 'wood', S(5))
    r = np.random.default_rng(2)   # old cords, still plugged in
    for x0, y0, x1, y1, d in ((44, 71, 135, 152, 60), (109, 44, 230, 98, 80), (200, 125, 280, 71, 70), (18, 179, 96, 206, 40), (243, 152, 170, 233, 50)):
        k = lock(L, [(x0, y0), ((x0 * 2 + x1) / 3, max(y0, y1) + d * .7), ((x0 + 2 * x1) / 3, max(y0, y1) + d * .7), (x1, y1)], 4, 1); L.put(grow(k) & ~k, 'void', S(1)); L.put(k, 'coat', S(4)); tone(L, k & ~sh(k, 0, 1), 7)
        for x, y in ((x0, y0), (x1, y1)): L.put(L.rect(x - 2, y - 3, 5, 8), 'wood', S(3)); L.put(L.rect(x, y - 3, 2, 8), 'wood', S(6))
    for x in (338, 424):   # windows
        k = L.rect(x, 18, 62, 150); L.put(grow(grow(grow(k))), 'wood2', S(3)); L.put(k, 'sky', np.clip(.50 + .16 * blobs(L.m.shape, 13, 40, 2) - .001 * L.yy, .3, .8))
        foliage(L, [(x + r.integers(0, 62), y, r.integers(7, 13), r.integers(6, 11)) for y in range(10, 176, 13) for _ in (0, 1) if r.random() < .55 or y > 130], 'fog3', x, (1, -1), .2, .2, .5); q = ~k & (L.m == MATS['fog3']); L.put(q & (L.xx < 332), 'plum', S(1))
        L.put(L.rect(x + 29, 18, 4, 150) | L.rect(x, 66, 62, 4) | L.rect(x, 116, 62, 4), 'wood2', S(2)); L.put(L.rect(x + 29, 18, 1, 150) | L.rect(x, 66, 62, 1), 'wood2', S(4))
        q = L.poly([(x - 6, 30), (x + 68, 46), (x + 68, 60), (x - 6, 44)]); part(L, q, 'wood2', 3); tone(L, q & ~sh(q, 0, 1), 5)   # board nailed across
    return L
def _beams():   # where the moon falls into the dusty air, 0..1
    b = np.zeros((H, W), np.float32)
    for x in (338, 424): u = XX - x + (YY - 60) * .95; b = np.maximum(b, ((u > 0) & (u < 62) & (YY > 40)) * np.clip(1 - (YY - 40) / 330, 0, 1) * np.where(np.abs(u - 31) < 3, .5, 1))
    return b
def _lit(k, rows=range(10)):   # the same board alive: every lamp of _exch burning, k = how strongly
    L = Layer()
    for i in range(24):
        for j in rows:
            x, y, n = -8 + i * 13 + (i > 7) * 2 + (i > 15) * 2, 6 + 27 * j, S(5 + (i * 5 + j * 3) % 3) * k
            if x <= 290: L.put(L.ell(x, y, 2.6, 2.6), 'glow', S(3) * k, S(3) * k); L.put(L.ell(x, y, 1.6, 1.6), 'glow', n, n)
    return L
def EXCH(t, dx=0, lamps=0., rows=tuple(range(10))):
    """-> list of compose() parts, back to front, for a face in the dusty exchange; dx = camera drift in px, lamps 0..1 = the switchboard burns (1 from c5_three to the end of chapter 8, .55 in chapter 9), rows = which of its rows"""
    P = [(lay(_exch), round(dx), 0, .92 + .3 * lay(_beams) + .02 * np.sin(t * .9) + .75 * lamps * lay(lamp, 120, 130, 330, 1) * len(rows) / 10)]
    return P + [(lay(_lit, lamps, rows), round(dx), 0, 1)] if lamps else P
def _dust(): return .5 + .5 * blobs((H, W + 600), 31, 60, 3)
def air(img, t=0, a=.24):   # moonlight standing in the dust, which drifts through it in slow veils
    x = round(t * 7) % 600; b = np.floor(lay(_beams) * (.35 + lay(_dust)[:, x:x + W]) * 4 + BAYER * .8) / 4 * a; return (img + (np.array((120, 160, 170)) - img) * b[..., None]).astype(np.uint8)

# ------------------------------------------------------------------ Wren
def _part(name, args, dx, dy): return lift(getattr(wren, name)(*args), dx, dy)
FX, FY, QX, QY = 109, -42, 109, -52   # where the front and the turned face sit
EDGE = np.where(((XX - 246) / 190) ** 2 + ((YY - 150) / 150) ** 2 < 1, 1, .8).astype(np.float32)
def blink(t, lid='calm', seed=0):   # a blink now and then, never on a beat
    k = int(t / 3.7 + seed); u = t + seed * 3.7 - k * 3.7 - .9 - 1.9 * ((k * .618 + seed * .37) % 1)
    return 'shut' if .05 <= u < .13 and lid != 'shut' else 'half' if 0 <= u < .19 and lid != 'shut' else lid
def breath(t, r=2.5): return round(.5 + .5 * np.sin(t * r))
def front(t, lid='calm', dx=0, dy=0, brow='calm', mouth='calm', iris=1., nod=0, tilt=0, ear=1, arm=(0, 0), x=0, li=1., br=None, extra=()):
    """compose parts of the front face; nod / tilt = head down / aside in px, arm = shift of hand and receiver, x = the whole of him"""
    x += FX; b = breath(t) if br is None else br; li = li * (1. if x == FX else 1); E = li * EDGE; g = lambda n, *a: (lay(_part, n, a, x, FY), tilt, nod, li)
    P = [(lay(_part, 'f_back', (), x, FY), 0, b, li), g('f_head'), g('f_eyes', lid, int(dx), int(dy), iris), g('f_brows', brow), g('f_talk', mouth), g('f_hat'), (lay(_part, 'f_body', (), x, FY), 0, b, E)]
    if ear == 2: P.append(g('headset'))
    ax, ay = round(arm[0]), round(arm[1]); return P + list(extra) + [(lay(_part, 'phone_arm', (), x + ax, FY + ay), tilt if not (ax or ay) else 0, nod if not (ax or ay) else 0, li)]
def turned(t, lid='calm', dx=0, dy=0, raise_=0, knit_=0, mouth='shut', iris=1., nod=0, lean=0, ear=1, x=0, li=1., br=None):
    """the same, turned three quarters to the right"""
    x += QX; b = breath(t) if br is None else br; E = li * EDGE; g = lambda n, *a: (lay(_part, n, a, x, QY), lean, nod, li); m = {0: 'shut', 1: 'small', 2: 'mid'}.get(mouth, mouth)
    P = [(lay(_part, 'q_back', (), x, QY), 0, b, li), g('q_head'), g('q_eyes', lid, int(dx), int(dy), iris), g('q_brows', int(raise_), int(knit_)), g('q_mouth', m), g('q_hat'), (lay(_part, 'q_body', (), x, QY), 0, b, E)]
    return P + [g('headset_q')] * (ear == 2) + [g('phone_arm_q')]
def cord(img, x, y, t, to=None):   # the black cord from the receiver down out of the picture, breathing with him
    x, y = round(x), round(y); x1 = (to if to is not None else x - 14) + 1.5 * np.sin(t * .9); im = Image.fromarray(img); d = ImageDraw.Draw(im); q = np.linspace(0, 1, 12); X = x + (x1 - x) * q ** 1.6 + 5 * np.sin(np.pi * q); Y = y + (H + 6 - y) * q
    p = list(zip(X.round(), Y.round())); d.line([(a + 1, b) for a, b in p], fill=tuple(int(v) for v in RAMP[MATS['void'], 1]), width=4); d.line(p, fill=tuple(int(v) for v in RAMP[MATS['metal'], 1]), width=2); d.line([(a + 1, b) for a, b in p], fill=tuple(int(v) for v in RAMP[MATS['metal'], 4]), width=1); return np.array(im)
def motes(img, t, n=12, seed=4):   # dust in the light
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)): x, y = int((a * W + 6 * np.sin(t * (.4 + c) + 9 * e) + 4 * t) % W), int((b * H - 5 * t * (c + .3)) % H); img[y, x] = np.minimum(255, img[y, x] * .5 + np.array((120, 96, 58)) * (.6 + .4 * np.sin(t * 1.3 + 7 * e)))
    return img
def track(t, *keys):   # (time, value) steps: the last one reached. For eyes and brows, which jump and then rest
    return ([v for a, v in keys if t >= a] or [keys[0][1]])[-1]

# ------------------------------------------------------------------ other angles
def outglass(img, t, li=.5, dx=0, veil=.14):   # the finished inside, now seen from OUTSIDE: two bands of night on the pane, wet runs, and the bars dark against the lamp
    import dialop; q = XX * .8 + YY * .5; band = ((q > 330) & (q < 368) | (q > 378) & (q < 386)) * .10; f = img.astype(np.float32); f += (np.array((58, 92, 112)) - f) * (veil + band)[..., None]
    for i, (a, b, c_) in enumerate(np.random.default_rng(12).random((34, 3))):   # drops that sit, and a few that run
        x, y = int(98 + a * 284 + dx), int((b * 196 + (i % 6 == 0) * (12 + 16 * c_) * t) % 204); n = 1 + (i % 6 == 0) * 11; k = slice(max(0, y - n), y + 1); f[k, x] += (np.array((170, 206, 214)) - f[k, x]) * .3; f[y, x] = (196, 222, 226)
    return over(f.clip(0, 255).astype(np.uint8), [(dialop.frame_(), dx, 0, li)], (.86, .94, 1.12))
def _behind():   # Wren from behind, near the lens and out of the light: the outline of his own front parts turned round (so the receiver is on screen RIGHT), hair where the face would be, no pin
    a = {n: lift(getattr(wren, n)(), FX, FY) for n in ('f_back', 'f_head', 'f_hat', 'f_body', 'phone_arm')}; L = Layer(); g = streaks(L.m.shape, 6, 5, 16, 0); hd, ht, ar = (a[n].m > 0 for n in ('f_head', 'f_hat', 'phone_arm')); q = a['f_hat']
    for n in ('f_back', 'f_body'): k = a[n].m > 0; L.m[k] = a[n].m[k]; L.s[k] = a[n].s[k] * .42
    L.put(hd & (L.yy < 206), 'coat', np.clip(.16 + .10 * g, .06, .4)); L.put(ht, 'jean', np.clip(np.where(np.isin(q.m, (MATS['jean'], MATS['sky'], MATS['void'])), q.s, .5) * .42, .06, .5)); L.put(ht & (q.m == MATS['coat']), 'coat', S(1))
    L.m[ar] = a['phone_arm'].m[ar]; L.s[ar] = a['phone_arm'].s[ar] * .5; M = L.m > 0; e = M & ~sh(M, 2, 1); L.s[e] = np.clip(L.s[e] + .30, 0, .8); return flip(L)
def behind(x=0, dy=0, li=1.): return [(lay(_behind), round(x), round(dy), li)]
def slat(y0, tilt_=-.34, h=20, x0=240, lo=.26, hi=1.12):   # light through one gap in the boards: a band over his eyes, the rest of him stays dark. Two clean steps
    d = np.abs(YY - y0 - tilt_ * (XX - x0)); return np.where(d < h, hi, np.where(d < h + 5, (hi + lo) * .5, lo)).astype(np.float32)
def _tall():   # somebody very tall right behind the glass: the head is above the picture. Only a dark dress, long hanging hair, a pale collar, folded hands
    import dialop; L = Layer(); c = 240; k = shape(L, [(c - 34, -50), (c + 34, -50), (c + 54, 8), (c + 58, 70), (c + 46, 128), (c + 54, 200), (c + 66, 330), (c - 66, 330), (c - 54, 200), (c - 46, 128), (c - 58, 70), (c - 54, 8)]); L.put(k, 'void', S(2)); L.put(k & ~sh(k, 2, 0), 'void', S(5))
    for i in range(-5, 6): step(L, L.line([(c + i * 7, 126), (c + i * 11, 320)], 2) & k, 1 if i % 2 else -1)
    for sd in (-1, 1): L.put(shape(L, [(c + sd * 2, -14), (c + sd * 26, -16), (c + sd * 27, -2), (c + sd * 14, 5), (c + sd * 4, 0)]), 'white', S(2))
    for i in range(11):
        for sd in (-1, 1): dialop.cable(L, [(c + sd * (20 + 3 * i), -50), (c + sd * (24 + 3.4 * i), 20), (c + sd * (22 + 3 * i + 4 * np.sin(i * 2)), 56 + 17 * (i % 4))], 3, 2, 4)
    dialop.hands(L, c, 122, 2.6, 2); return L
def tall_at(t, x, li=1.): return (lay(_tall), round(x - 240 + 5 * np.sin(t * 4.2)), 22 + round(1.5 * np.sin(t * 8.4)), li)   # she walks: a long slow step, the body gives a little on each
def _near(h): import dialop; return dialop.sil(h)
def nearer(t, x, h, h1=0, at=1e6, d=.9):   # she stands out there, h px tall, head over his eye line; at `at` one slow step up to h1. Never announced, he never sees it
    k = ramp(t, at, at + d); q = round((h + (h1 - h) * k * bool(h1)) / 5) * 5; return (lay(_near, q), x - 240 + round(3 * np.sin(np.pi * k)), round(.58 * q) - 108 + round(2 * np.sin(np.pi * k)), .95)
def lidat(t, lid, *at):   # a lid with blinks at chosen seconds only
    u = next((t - a for a in at if a <= t < a + .19), None); return lid if u is None else 'shut' if .05 <= u < .13 else 'half'

# ------------------------------------------------------------------ the shots
def c1_ear(t, T, c):   # the first picture of the film. A lit face that looks at us; the caller speaks with his voice. While he tells us who it is, somebody very tall goes by behind the glass
    a, b = c.on(1), c.off(1); w = c.word(2, 0); X = -58
    dx, dy = track(t, (0, (0, 0)), (a + .10, (-7, 0)), (b + .65, (-7, 3)), (w - .12, (0, 0))); fear = t > a + .4
    lid = 'half' if w - .30 < t < w - .05 else 'wide' if t < a - .25 or a + .15 < t < b + .5 else lidat(t, 'calm', a - .2, c.word(2, 2) + .5)
    nod = round(1 * ramp(t, a + .1, a + .4) - 2 * ramp(t, w - .3, w + .1) + 1 * ramp(t, c.word(2, 2), c.word(2, 2) + .5)); li = flick(t)
    B = BOX(t, 1, 5 - 10 * t / T); B.insert(2, tall_at(t, 540 - 440 * t / T))   # she needs the whole shot for it
    img = compose(B + front(t, lid, dx, dy, 'sad' if t > w + .2 else 'uneasy' if fear else 'calm', 'press' if a + .5 < t < w else 'uneasy' if t > w else 'calm', .84 if fear and t < w else 1., nod, x=X, li=li))
    return motes(cord(img, 193 + X, 220 + nod, t), t)
def c2_joke(t, T, c):   # past his shoulder: his face is only in the dark glass. Half a smile for the joke, then it says something else
    w, a, b = c.word(6, 6), c.on(7), c.word(7, 3); d = 2 - 4 * t / T; joke = .5 < t < w - .1
    dx = track(t, (0, 5), (.6, -4), (w - .1, 0), (a, -5), (b, 0)); lid = 'wide' if t > b + .05 else 'low' if .6 < t < w - .2 else blink(t, 'calm', 2)
    B = BOX(t, .8, d); img = compose(B[:4]); img = glass(img, lay(_mirror, lid, dx, 'up' if joke else 'uneasy' if t > b else 'calm', 'press' if t > b else 'calm', 359), .92, (120, 130, 130), .14, .96, dy=breath(t) + round(2 * ramp(t, .5, .9) - 2 * ramp(t, w - .2, w + .2)) - 22)
    return motes(over(over(img, [B[4]]), behind(-128 - 3 * ramp(t, b, b + .3), 12 + breath(t))), t, seed=8)
def _mirror(lid, dx, brow, mouth, x):   # his face as the dark glass gives it back: mirrored, receiver and all. x = middle of the face
    L = wren.merge(wren.f_back(), wren.f_head(), wren.f_eyes(lid, dx, 0), wren.f_brows(brow), wren.f_talk(mouth), wren.f_hat(), wren.f_body(), wren.phone_arm()); return flip(lift(L, W - 1 - x - 131, -36))
def _cold(L, tint, k, li):   # the colours of a reflection, worked out once: cold, no light of its own
    m = L.m > 0; ys, xs = np.where(m); y, x = slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1); r = RAMP[L.m[y, x], np.clip(np.floor(L.s[y, x] * li * 8), 0, 7).astype(int)].astype(np.float32)
    return y.start - PAD, x.start - PAD, m[y, x], r * (1 - k) + r.mean(2, keepdims=True) / 128 * np.array(tint, np.float32) * k
def glass(img, L, a, tint=(70, 120, 150), k=.35, li=.86, dy=0):   # lay a reflection into the picture, see-through
    y, x, m, r = lay(_cold, L, tint, k, li); y += dy; q = slice(max(0, y), min(H, y + m.shape[0])), slice(max(0, x), min(W, x + m.shape[1])); p = tuple(slice(b.start - o, b.stop - o) for b, o in zip(q, (y, x)))
    o = img.copy(); g = o[q]; o[q] = np.where(m[p][..., None], g * (1 - a) + r[p] * a, g).astype(np.uint8); return o
def over(img, parts, tint=1.):   # painted layers on a finished picture
    k = np.zeros((H, W), bool)
    parts = [q for q in parts if abs(q[1]) < W + PAD and abs(q[2]) < H + PAD]
    for L, dx, dy, _ in parts: k |= sh(L.m, round(dx), round(dy))[PAD:PAD + H, PAD:PAD + W] > 0
    return np.where(k[..., None], compose(parts) * np.array(tint), img).astype(np.uint8)
def c2_two(t, T, c):   # him, and two of him in the glass: the left one speaks, then the right one; he never does. Then the right one fades, and what is left behind it is not a reflection: it comes one step nearer
    z = c.off(10); B = BOX(t, .8, round(-3 + 6 * t / T)); B.insert(2, nearer(t, 362, 160, 215, z + 1.1)); img = compose(B[:5]); m1, m2 = c.mouth(9, t), c.mouth(10, t); a2 = ramp(t, c.word(8, 3), c.word(8, 3) + 1.4) * (1 - ramp(t, z + .2, z + 1.)); b1, b2 = breath(t + .8, 2.1), breath(t + 1.7, 1.8)
    s1, s2 = c.on(9), c.on(10); l1 = 'wide' if s1 - .4 < t < s1 + 2 else blink(t, 'calm', 5)
    img = glass(img, lay(_mirror, l1, -5, 'sad', m1, 72), .66 + .12 * (s1 - .3 < t < s2 - .5), dy=b1); img = glass(img, lay(_mirror, 'low' if t < s2 - .3 or t > s2 + 2.4 else 'calm', 5, 'calm', m2, 404), .56 * a2, (64, 112, 176), .6, .8, dy=b2)
    img = over(img, [B[5]]); dx, dy = track(t, (0, (0, 2)), (c.word(8, 3) + .5, (6, 0)), (s1 - .5, (0, 1)), (s1 + .15, (-6, 0)), (s1 + 1.9, (0, 2)), (s2 + .15, (6, 0)), (c.off(10) + .5, (0, 0)))
    lid = 'wide' if s2 + .1 < t < s2 + 1.6 else blink(t, 'calm', 3); P = front(t, lid, dx, dy, 'uneasy' if t > c.word(8, 3) else 'calm', 'uneasy' if t > s2 else 'calm', .9, round(ramp(t, c.off(10) + .5, c.off(10) + .9)), track(t, (0, 0), (s1 + .2, -1), (s1 + 1.9, 0), (s2 + .2, 1), (c.off(10) + .5, 0)), li=flick(t))
    return motes(cord(over(img, P), 193, 220 + P[1][2], t), t)
def _gap():   # the box door, very near and dark, open by a hand's breadth: rain on its edges
    L = Layer(); a, b = L.rect(-PAD, -PAD, 156 + PAD, H + 2 * PAD), L.rect(330, -PAD, 190, H + 2 * PAD); g = streaks(L.m.shape, 17, 5, 60, 0); wear = blobs(L.m.shape, 18, 16, 3); L.put(a | b, 'red', np.clip(.20 + .05 * g, .1, .34)); L.put((a | b) & (wear > .66), 'metal', S(1))
    for x0, x1 in ((-20, 118), (368, 500)):   # the panels of the door, sunk in
        for y0, y1 in ((-20, 84), (108, 290)): k = L.rect(x0, y0, x1 - x0, y1 - y0); L.put(k & ~(sh(k, 3, 3) & sh(k, -3, -3)), 'void', S(2)); L.put(sh(k, 0, 1) & ~k | k & ~sh(k, 1, 0) & (L.xx > x1 - 2), 'red', S(3))
    for x, e in ((151, 155), (330, 330)): L.put(L.rect(x, -PAD, 5, H + 2 * PAD), 'red', S(3)); L.put(L.rect(e, -PAD, 1, H + 2 * PAD), 'red', S(5))
    for x, y, n in np.random.default_rng(6).integers((0, 0, 1), (480, 270, 9), (70, 3)): L.put(L.rect(x, y, 1, n) & (a | b), 'fog3', S(4))
    return L
def c2_far(t, T, c):   # a detail, through the gap of the door: the receiver, his ear, one eye. He hears a third voice, far behind the two; by "One" he knows it, and shuts his eyes
    a = c.on(13); far = c.word(12, 4); k = ramp(t, a + .15, a + .7); sad = ramp(t, a - .9, a + .4); d = -6 + 12 * t / T
    dx, dy = track(t, (0, (3, 5)), (far - .2, (-8, 0)), (far + 1.5, (-9, -2)), (a - 1., (-4, 3))); lid = 'shut' if t > a + .42 else 'half' if t > a + .22 else blink(t, 'calm', 4) if t < a - 1.6 else 'calm'
    P = turned(t, lid, dx, dy, round(2 * ramp(t, far, far + .5) * (1 - sad)), round(6 * sad), 'press' if t > a + .3 else 'shut', 1., round(4 * k), round(2 * ramp(t, far - .2, far + .5) - 2 * k), x=40, li=flick(t))
    img = cord(compose(BOX(t + 30, 1, d) + P), 267 + P[-1][1], 212 + P[-1][2], t); return over(img, [(lay(_gap), round(d * 2), 0, 1.)])
def c2_who(t, T, c):   # she still counts: he hears it, sad, then looks at us
    m = c.off(15) + .3; d = 8 - 14 * t / T
    dx, dy = track(t, (0, (1, 6)), (c.word(15, 2) - .1, (4, 4)), (m - .2, (0, 0))); lid = 'low' if dy > 3 else blink(t, 'calm', 6)
    P = front(t, lid, dx, dy, 'sad' if t < m else 'calm', 'uneasy' if t < m else 'calm', 1., round(3 * (1 - ramp(t, m - .4, m + .1))), 0, x=62, li=flick(t))
    return motes(cord(compose(BOX(t + 55, 1, d) + P), 255, 220 + P[1][2], t), t, seed=5)
def c3_ask(t, T, c):   # from outside, through the wet glass, as somebody out there would see him: he asks it, and waits. Then a look past the pane, as if something had moved
    q, e_ = c.word(17, 14), c.off(17); mo = c.mouth(17, t) if t >= q - .02 else 0; d = round(3 - 6 * t / T)
    dx, dy = track(t, (0, (-6, 2)), (q - .1, (-3, 0)), (c.word(17, 19), (-7, 1)), (e_ - .1, (0, 1))); sly = q - .3 < t < e_ - .15
    P = front(t, 'low' if q - .1 < t < q + .5 else lidat(t, 'calm', e_ - .28), dx, dy, 'up' if sly else 'calm' if t < e_ else 'uneasy', mo or ('calm' if t < q else 'press'), 1., round(ramp(t, q - .3, q)), track(t, (0, 0), (c.word(17, 19), -1), (e_ - .1, 0)), x=4, li=flick(t) * .96)
    return outglass(bloom(cord(compose(BOX(t + 80, 1, -d) + P), 197, 220 + P[1][2], t), 240, -10, 230, (255, 176, 92), .30, 6), t, .5, d)
def c3_said(t, T, c):   # inside again: he gets his own question back. Behind his back she is one step nearer than in c2_two
    B = BOX(t + 80, 1, -8 + 16 * t / T); B.insert(2, nearer(t, 112, 250))
    a, n = c.on(18), c.on(19); back = c.word(18, 5)
    dx, dy = track(t, (0, (3, 3)), (a + .2, (8, 0)), (back + .1, (2, 1)), (n + .2, (5, 4)), (c.word(19, 5), (7, 0)), (c.word(19, 9), (-3, 1))); fear = ramp(t, back, back + .5)
    P = turned(t, 'wide' if back < t < n - .3 else blink(t, 'calm', 7), dx, dy, round(3 * (1 - ramp(t, a + .3, a + .9))), round(5 * fear), 'press' if t > back else 'shut', .85 if t > back else 1., 1 - round(ramp(t, 0, a)), round(2 * ramp(t, 0, a) - 4 * ramp(t, back, back + .35)), x=46, li=flick(t))
    return motes(cord(compose(B + P), 273 + P[-1][1], 212 + P[-1][2], t), t, seed=8)
def c3_refl(t, T, c):   # he takes the receiver from his ear; the one in the glass does not
    go, v = .13 * T, c.on(21); k = ramp(t, go, go + 1.3); see = v + 1.4; B = BOX(t + 20, .85, round(4 - 8 * t / T)); img = compose(B[:4])
    img = glass(img, lay(_mirror, 'wide' if t > see + .6 else blink(t, 'calm', 9), 6 if t > go + .8 else 0, 'calm', 'calm', 78), .74, li=.92, dy=breath(t, 2.1)); img = over(img, [B[4]])
    dx, dy = track(t, (0, (0, 2)), (go - .1, (-7, 4)), (go + 1.6, (0, 1)), (v + .1, (-6, 5)), (see, (-9, 0))); lid = 'wide' if t > see + .1 else blink(t, 'calm', 8) if t < v else 'calm'
    P = front(t, lid, dx, dy, 'uneasy' if t > see else 'firm' if go - .4 < t < v else 'calm', 'press' if go < t < v or t > see else 'calm', .82 if t > see else 1., 0, 0, arm=(-34 * k, 17 * k + round(np.sin(t * 1.7)) * (k > .9)), x=104, li=flick(t))
    return motes(cord(over(img, P), 297 - 34 * k, 220 + 17 * k, t), t)
def c4_stop(t, T, c):   # walking, until the voice asks for her; then he listens to the wood over his head
    import pwoods; a, b, n = c.on(27), c.word(27, 1), c.on(28); up_ = ramp(t, T - 1.7, T - 1.2); stop = b + .35; s = min(t, stop); go = 1 - ramp(t, b - .2, stop); st = s * 2 * np.pi / 1.05
    X = 34 * (s - max(0, s - b + .2) ** 2 * .9); bob = round(go * 2.2 * np.abs(np.sin(st))); sw = round(go * 1.6 * np.sin(st)); img = pwoods.woods_bg(t, round(X + 3 * t))
    img = (img * .86).astype(np.uint8); fear = ramp(t, b + .3, b + .8)
    dx, dy = track(t, (0, (7, 2)), (b + .25, (2, 1)), (c.off(27) + .7, (-4, 2)), (n - .2, (6, 0)), (c.word(28, 6) - .1, (8, 1)), (T - 1.6, (5, -5))); lid = 'wide' if b + .25 < t < c.off(27) + 1.2 or t > T - 1.5 else blink(t, 'calm', 10)
    P = turned(t, lid, dx, dy, round(3 * up_), round(6 * fear), 'press' if t > b + .4 else 'shut', .85 if t > b else 1., bob - round(2 * up_), sw - round(3 * ramp(t, b + .2, b + .5)), li=1., br=round(go * 2 * np.abs(np.sin(st + .4))) if go > .05 else None)
    return pwoods.fog(cord(over(img, P, (.82, .82, .92)), 227 + P[-1][1], 212 + P[-1][2], t, 150), t + 9, .35, 190)
def c4_look(t, T, c):   # it has turned round to him because the phone spoke. He looks at the receiver, at her, smothers it, and runs
    import pwoods, acts_b as F; a, h = c.on(109), c.word(109, 1); run = c.off(109) - .12; img = (pwoods.woods_bg(t + 3, round(30 + 260 * max(0, t - run) ** 2)) * .80).astype(np.uint8); li = .86
    if t < run:
        dx, dy = track(t, (0, (1, -3)), (.45, (-5, 6)), (a - .45, (1, -3)), (h - .1, (-5, 6)), (h + .75, (1, -3))); k = ramp(t, h + .05, h + .45); cr = round(5 * ramp(t, run - .28, run - .05))   # down against his chest, both hands over it; then he gathers himself
        P = F.face(lidat(t, 'low' if dy > 3 else 'wide', a - .52, h + .68), dx, dy, .82 if dy < 0 else .95, 'uneasy' if t < h else 'firm', 0, 'press' if t > .5 else 'uneasy', round(ramp(t, .4, .7) - ramp(t, a - .5, a - .2)) + 2 * cr, 0, cr, li, hold=(int(t > h + .2), round(26 * k), round(14 * k) + cr), px=10)
    else:
        u = t - run; P = F.turned('calm' if u > .05 else 'half', 9, 1, .9, 0, 3, 'press', round(5 - 4 * ramp(u, 0, .2) + 4 * abs(np.sin(u * 13))), round(1900 * u * u), round(3 * abs(np.sin(u * 13 + .5))), li, px=10)
    return pwoods.fog(over(img, P, (.84, .86, .96)), t + 9, .4, 180)
def amber(img, t, x=470, y=120, a=.26): return bloom(img, x, y, 170, (255, 170, 70), a * (.94 + .06 * np.sin(t * 2.1)), 4)   # the one lamp that is still on, from outside the picture
def _put_hand():   # his left hand on the ear piece of the headset, f_ coordinates: thumb hidden, four fingers from the right, sleeve out of the lower corner
    L = Layer(480, 480); c = 131; tubes = wren.tube; tubes(L, [(c + 112, 208, 14), (c + 122, 226, 13), (c + 132, 246, 14)], 'skin', 5, 1.4); P = wren._frame((c + 72, 215), (c + 72, 155))
    k = part(L, shape(L, [P(8, -28), P(6, -38), P(18, -44), P(40, -42), P(50, -34), P(48, -24), P(14, -20)]), 'skin', 5); tone(L, k & (L.xx > c + 106), 6); wren._fingers(L, P, [46, 36, 25, 15])
    wren._sleeve(L, [(c + 136, 252, 20), (c + 156, 300, 26), (c + 176, 420, 32)], [(c + 118, 252), (c + 134, 244), (c + 150, 234)], [([(c + 142, 264), (c + 152, 286), (c + 146, 306)], 8), ([(c + 130, 270), (c + 140, 296), (c + 134, 318)], 7)], 81, 5, 5.); return L
def _hand_w(x, dy): return lift(lay(_put_hand), x, FY + dy)
RAILX = (58, 184, 310, 436)
def _rail():   # the edge of the switchboard right in front of the lens, lamps on it as big as eggs; the third has a paper label
    L = Layer(); k = L.rect(-PAD, 192, W + 2 * PAD, 110); L.put(k, 'wood2', np.clip(.24 + .05 * streaks(L.m.shape, 8, 9, 50), 0, 1)); L.put(k & (L.yy < 194), 'wood2', S(5)); L.put(sh(k, 0, -1) & ~k, 'void', S(1))
    for x in RAILX: L.put(L.ell(x + 1, 218, 16, 16), 'void', S(0)); L.put(L.ell(x, 216, 15, 15), 'metal', S(3)); L.put(L.ell(x, 216, 15, 15) & ~L.ell(x + 1, 218, 15, 15), 'metal', S(6)); L.put(L.ell(x, 216, 11.5, 11.5), 'void', S(1))
    k = L.rect(RAILX[2] - 48, 235, 96, 13); L.put(sh(k, 1, 2), 'void', S(0)); L.put(k, 'paper', S(5)); L.put(k & (L.yy > 246), 'paper', S(3)); L.text(RAILX[2] - 44, 237, 'RIVER ROAD BOX', 'void', S(2), 8); return L
def _bulbs(which, k):   # their light, k 0..1
    L = Layer()
    for x in (RAILX[2:3] if which else (*RAILX[:2], RAILX[3])):
        for r, n in ((11.5, 2), (9.6, 3), (7.4, 5), (4.4, 6)): L.put(L.ell(x, 216, r, r), 'glow', S(n) * k, S(n) * k)
        L.put(L.rect(x - 5, 209, 3, 2), 'white', S(7) * max(.4, k))
    return L
def c5_set(t, T, c):   # seen from between the lamps: up he comes from behind the board. One lamp grows brighter than the others. The headset is on the desk, and one ear is free
    see, a, b = .23 * T, .36 * T, .60 * T; click = b + .3; y = round(170 * (1 - ramp(t, 0, .20 * T)) - 5 * np.sin(np.pi * np.clip((t - .14 * T) / .7, 0, 1))); k = ramp(t, a, b); off = ramp(t, b + .12, b + .75); one = ramp(t, see - .1, see + .5); x = -26
    dx, dy = track(t, (0, (-3, 2)), (see, (7, 6)), (a + .1, (7, 3)), (b - .25, (0, 0)), (click, (8, 0)), (click + .8, (4, 1))); lid = 'wide' if click + .04 < t < click + .7 else 'half' if b - .12 < t < b + .08 else lidat(t, 'low' if dy > 5 else 'calm', see - .1, click + .8)
    P = front(t, lid, dx, dy, 'up' if see < t < a + .2 or t > click else 'calm', 'press' if a < t < click else 'calm', .9 if t > click else 1., round(2 * (dy > 5) + 2 * np.sin(np.pi * np.clip((t - b + .06) / .3, 0, 1))), 0, x=x, li=flick(t)); nod = P[1][2]; P = [(L, u, v + y, q) for L, u, v, q in P]
    if t > a:   # from the desk up at his side, over the head, down on the ear
        hx, hy = np.interp(k, (0, .55, .85, 1), (150, 78, 6, 0)), np.interp(k, (0, .55, .85, 1), (190, -8, -20, 0)); P.insert(-1, (lay(_part, 'headset', (), FX + x, FY), round(hx), round(hy) + nod, flick(t)))
        if off < 1: P.append((lay(_hand_w, FX + x, 0), round(hx + 34 * off), round(hy + 150 * off) + nod, flick(t)))
    q = lambda v: round(v * 6) / 6; img = compose(EXCH(t, 4 - 8 * t / T, 1.) + P + [(lay(_rail), 0, 0, 1.), (lay(_bulbs, 0, q(1 - .5 * one)), 0, 0, 1), (lay(_bulbs, 1, q(.62 + .38 * one)), 0, 0, 1)]); return motes(bloom(img, RAILX[2], 216, 120, (255, 176, 76), .22 + .32 * one, 6), t, 44)
def c5_who(t, T, c):   # headset on, the board burning behind him; he asks into the dark of the wire. The chair behind him is empty
    a, e_ = c.on(37), c.off(37); mo = c.mouth(37, t); x = 74; dx, dy = track(t, (0, (4, 3)), (a - .45, (8, -1)), (e_ + .45, (5, 2))); d = 3 - 6 * t / T
    img = over(compose(EXCH(t + 9, d, 1.)), [(lay(_chair_l), round(d), 0, .8)])
    P = turned(t, 'low' if t < a - .5 else lidat(t, 'calm', a - .5, e_ + .5), dx, dy, round(3 * ramp(t, a - .3, a) + 2 * ramp(t, e_, e_ + .3)), round(2 + 3 * ramp(t, a, a + .3)), mo or ('shut' if t < e_ else 'press'), 1., round(ramp(t, a - .1, a + .3)), round(2 * ramp(t, a - .4, a) + 1 * ramp(t, e_ + .3, e_ + .7)), ear=2, x=x, li=flick(t))
    return motes(cord(amber(over(img, P), t, 470, 250, .34), 227 + x + P[-1][1], 212 + P[-1][2], t), t, 44)
def _chair_l(): import exch_now; L = exch_now.chair_back(0, 1); o = L.copy(); o.m, o.s, o.e = (sh(q, -146, 34) for q in (L.m, L.s, L.e)); return o
if __name__ == '__main__':
    import time, film; O = '/tmp/claude-0/s/391580751063/scratchpad/op/acts_a/'
    for n in sys.argv[1:]:
        _, _, a, b = next(x for x in film.cut if x[0] == n); f = lambda: [film.frame(round(a + (b - 1 - a) * i / 7)) for i in range(8)]; t0 = time.time(); fr = f(); t1 = time.time(); f(); t2 = time.time()
        Image.fromarray(np.vstack([np.hstack(fr[:4]), np.hstack(fr[4:])])).save(f'{O}{n}.png'); print(n, 'build', round(t1 - t0, 1), 's, frame', round((t2 - t1) / 8 * 1000), 'ms')
