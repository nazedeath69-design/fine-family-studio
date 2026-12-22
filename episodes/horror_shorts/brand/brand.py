# Channel profile picture and banner, painted with the locked Wren sprites.   python3 brand.py -> pfp.png (1080x1080), banner.png (2560x1440), preview_devices.png
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, '..'), os.path.join(D, '../cast'), os.path.join(D, '../01_never_wait_alone')]
import numpy as np, engine.px as px, wren, wide, counter
from engine.px import *
from bus import stamp

def pfp():   # his face under the lamp, eyes sliding to what is behind him; made to read inside a circle at 48 px
    G = 14; fl = 1.; pool = lamp(262, 80, 330, 1.1)
    img = compose([(wren.bg_woods(11), 0, 0, .55 + pool * .45), (wren.f_back(), 0, G, fl), (wren.f_head(), 0, G, fl), (wren.f_eyes('wide', 5, 0, .86), 0, G, fl), (wren.f_brows('uneasy'), 0, G, fl), (wren.f_mouth('uneasy'), 0, G, fl), (wren.f_hat(), 0, G, fl), (wren.f_body(), 0, G, fl)])
    for ex in (229, 241): k = np.hypot((XX - ex) / 3.2, (YY - 158) / 4.6) < 1; free = wren.skin_at(wren.merge(wren.f_back(), wren.f_head(), wren.f_hat(), wren.f_body()), 0, G); img[k & ~free] = RAMP[MATS['eye'], 5]; img[(np.hypot(XX - ex, YY - 158) < 1.6) & ~free] = RAMP[MATS['eye'], 7]
    return img[44:314]

BW, BH, DX, DY = 640, 360, 62, -122   # the bus stop of the first Short moved so that Wren fills the strip every device shows (rows 127..233)
GY = wide.GY + DY
@cached
def b_sky():
    L = Layer(BW, BH); L.put(L.m == 0, 'sky', np.clip(.20 + .0024 * (L.yy + 60) + .10 * blobs(L.m.shape, 3, 46, 3), 0, 1)); r = np.random.default_rng(5)
    for _ in range(110): L.put(L.rect(r.integers(-PAD, BW + PAD), r.integers(-PAD, 120), 1, 1), 'white', r.choice([.35, .5, .8], p=[.6, .3, .1]))
    k = L.ell(402, 62, 27, 27); L.put(k, 'white', np.clip(.86 - .014 * (L.xx - 394) + .10 * blobs(L.m.shape, 8, 9, 2), .55, .99)); L.rim(k, -1, -1, .06, -.12); return L
@cached
def b_woods(i):
    L = Layer(BW, BH); mat = ('fog1', 'fog2', 'fog3')[i]; r = np.random.default_rng(60 + i)
    if i == 0:
        L.put(L.yy > 120 + 8 * np.sin(L.xx / 23), mat, .45)
        for _ in range(40): conifer(L, int(r.integers(-20, BW + 20)), 210, int(r.integers(110, 190)), int(r.integers(30, 52)), mat, int(r.integers(1e6)), .33)
    for x in range(-10, BW + 20, 47) if i == 1 else ((8, 98, 300, 505, 634) if i == 2 else ()):
        if i == 1 and 350 < x < 450: continue   # a clear gap for the moon
        w = int(r.integers(8, 14)) if i == 1 else int(r.integers(15, 21)); x += int(r.integers(-10, 10)) * (i == 1); trunk(L, x, -PAD, GY + 5, w, mat, int(r.integers(1e6)), .35, -1, r.integers(-8, 8))
        branch(L, x, int(r.integers(20, 100)), r.choice([28, 150]), 40, 3 + i - 1, mat, x + 50, .28, 3)
    if i == 2: foliage(L, [(x, GY - r.integers(2, 14), r.integers(13, 24), r.integers(9, 17)) for x in range(-20, BW + 24, 13)], mat, 77, base=.36, amp=.3, dens=.55)
    fade = np.clip((L.yy - 85) / 130, 0, 1); L.add(L.m > 0, fade * (.26, .2, .1)[i]); return L
@cached
def b_ground():
    L = Layer(BW, BH); g = streaks(L.m.shape, 50, 4, 16); st = blobs(L.m.shape, 51, 20, 3); r = np.random.default_rng(8); L.put(L.yy >= GY - 3, 'grass', np.clip(.36 + .06 * g + .08 * st, 0, 1)); x = 80
    while x < 314: w = int(r.integers(15, 27)); q = L.rect(x, GY - 3, w - 1, 11); L.put(q, 'road', np.clip(.70 + .05 * g + r.normal(0, .03), 0, 1)); L.rim(q, 0, -1, .1, -.22); x += w
    L.put(L.rect(x - 1, GY - 3, 2, 11), 'road', .08); q = L.rect(-PAD, GY + 8, BW + 2 * PAD, 7); L.put(q, 'road', np.clip(.60 + .06 * g, 0, 1)); L.rim(q, 0, -1, .2, -.35); L.put(L.yy >= GY + 15, 'road', np.clip(.40 + .07 * g + .09 * st - .0006 * (L.yy - GY), 0, 1))
    for x0 in range(-30, BW, 92): L.put(L.poly([(x0, 306), (x0 + 50, 306), (x0 + 46, 312), (x0 - 7, 312)]), 'white', np.clip(.46 + .1 * g, 0, 1))
    tufts(L, -PAD, 84, GY, 'grass', 2, 5, 14, .4); tufts(L, 312, BW + PAD, GY, 'grass', 3, 5, 15, .4); tufts(L, 80, 314, GY - 2, 'grass', 4, 2, 6, .42, 5); tufts(L, x - 3, x + 14, GY + 8, 'grass', 6, 5, 12, .38, 1); return L
@cached
def b_front():
    L = Layer(BW, BH); trunk(L, 2, -PAD, BH + PAD, 34, 'near', 71, .42, 1, 4); branch(L, 636, 30, 200, 80, 6, 'near', 15, .4, 4); branch(L, 10, 60, 30, 70, 6, 'near', 12, .4, 4); r = np.random.default_rng(3)
    foliage(L, [(x, r.integers(-16, 0), r.integers(26, 46), r.integers(12, 24)) for x in range(-10, BW + 30, 44)], 'leaf', 13, base=.3, amp=.34, dens=.6); tufts(L, -PAD, BW + PAD, lambda x: 366 - 20 * abs((x - 320) / 340) ** 3, 'near', 14, 8, 30, .4); return L

def banner():
    global W, H
    S = {k: stamp(Layer(BW, BH), L, DX, DY) for k, L in dict(shelter=wide.shelter(), bench=wide.bench(), pole=wide.stop_pole(), bag=wren.bag(), me=wren.seated('look'), on=wide.bulb(1)).items()}
    J = counter.J_PEEK; C, T, G = Layer(), Layer(), Layer(); counter.figure(C, J, .55, tilt=-16); C.m[(C.xx > 186) | (C.yy > 330)] = 0; trunk(T, 192, -PAD, H, 24, 'fog3', 5, .2, -1, 0, False); counter.figure(G, J, grip=1, part='hand')
    thing = Layer(BW, BH)
    for q in (C, T, G): stamp(thing, q, 394, -42)   # the Counter peeks from behind his tree at the far right
    px.W, px.H = BW, BH; px.BAYER = np.tile(px._b, (BH // 4, BW // 4)).astype(np.float32); px.YY, px.XX = np.mgrid[0:BH, 0:BW].astype(np.float32); lx, ly = wide.LAMP[0] + DX, wide.LAMP[1] + DY
    pool = px.lamp(lx, ly + 40, 175, 1., 1, 1.05); cone = px.lamp(lx, GY + 10, 140, .62, 1.25, .5); li = .36 + pool * 1.25 + cone * 1.2; near = .36 + pool * .8 + cone * 1.7
    b, s = blobs((BH, BW), 91, 26, 3), streaks((BH, BW), 92, 6, 26); wet = (px.YY > GY + 15) & (b + .5 * s > .05 + (px.YY - GY - 15) / 190)
    img = px.compose([(b_sky(), 0, 0, 1), (b_woods(0), 0, 0, 1), (b_woods(1), 0, 0, 1), (thing, 0, 0, 1), (b_woods(2), 0, 0, .92 + pool * .35), (b_ground(), 0, 0, near), (S['shelter'], 0, 0, li), (S['bench'], 0, 0, li), (S['bag'], 0, 0, li), (S['me'], 0, 0, li), (S['on'], 0, 0, 1), (S['pole'], 0, 0, .5 + pool * .7), (b_front(), 0, 0, .9 + pool * .3)], mirror=(GY + 15, BH, wet, .62))
    img = px.bloom(img, lx, ly, 46, a=.34); img = px.bloom(img, lx, ly, 12, (255, 240, 190), .6, 3)
    img = px.label(img, 328, 152, 'ONE RULE.', (246, 226, 178), 24, True); return px.label(img, 329, 182, "DON'T BREAK IT.", (226, 84, 52), 16, True)

if __name__ == '__main__':
    p = pfp(); save(p, f'{D}/pfp.png', 4); b = banner(); save(b, f'{D}/banner.png', 4); assert b.shape == (360, 640, 3) and p.shape == (270, 270, 3)
    # what each device shows: phone = middle 1546x423, desktop = full width x 423, TV = everything; the profile picture as a circle
    t = up(b, 4); c = Image.new('RGB', (1546, 1420), (15, 15, 15)); c.paste(Image.fromarray(t[508:932, 507:2053]), (0, 0)); c.paste(Image.fromarray(t[508:932]).resize((1546, 256), Image.LANCZOS), (0, 440)); c.paste(Image.fromarray(t).resize((1200, 675), Image.LANCZOS), (0, 712)); y = 712
    for n in (260, 98, 48): q = Image.new('L', (n * 4, n * 4)); ImageDraw.Draw(q).ellipse((0, 0, n * 4, n * 4), fill=255); c.paste(Image.fromarray(up(p, 4)).resize((n, n), Image.LANCZOS), (1240, y), q.resize((n, n), Image.LANCZOS)); y += n + 24
    c.save(f'{D}/preview_devices.png')
