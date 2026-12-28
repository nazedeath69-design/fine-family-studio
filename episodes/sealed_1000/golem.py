# The monsters, in the same hand as the friends (director's reference, 28 Dec 2026): built of many separate stones, a dark line round each, flat steps of shade, signs that glow.
# Ours: a heart behind stone ribs, a tree on the shoulder, and one sign cut into all of them, a stem with seven branches: the sword in the broom. They were never guarding the Demon King, they were guarding that.  python3 golem.py out.png = sheet
from hero import *
from cast import _bend
ramp(h_stone='15141c 2a282e 444240 625f54 827e6a a39d84 c5bf9f e6e1c6', h_moss='10190f 21331a 345022 4b6f2a 688c3a 8cab4e b8c872 e0e4a4', h_lava='2c0c14 5c1a18 a03418 dc6420 f8922c ffc04c ffe488 fffbd8', h_bronze='0c1820 163038 22504e 347468 549a80 86bc98 bcd8b0 e8efcc', h_ice='10183a 1c3264 2c5894 4688bc 74b6d8 a8dcea d8f4f4 fbffff', h_bark='140c16 2a1a22 463030 66483a 8a6a4c ae8f68 d2ba90 efe2bc', h_fur='181a30 2c3250 46507a 6876a0 92a4c4 bccbdc e0e8ec fcfcf8')
def tools(n):
    L, s = n.L, n.s; ST = lambda k, m, v, g=0.: L.put(k, m, np.clip((v + .5) / 8 * n.li, .02, .98), g)
    def stone(c, rx, ry, rot=0., b=4, seed=1, moss_=.5, mat='h_stone', r=None):   # one boulder: uneven, a flat lit face, a crack or two
        j = np.random.default_rng(seed); c = np.array(c, float); u, v = A(rot), A(rot + 90); at = lambda a, k=1.: c + u * np.cos(np.radians(a)) * rx * k + v * np.sin(np.radians(a)) * ry * k; N = 8; f = j.uniform(.86, 1.10, N); o = 360 / N
        k = n.mask([cr([at(i * o + 8, f[i]) for i in range(N)], 2)]) if min(rx, ry) > 10 else n.mask([cr([at(i * 45, 1) for i in range(8)], 3)]); n.cel(k, mat, b, r or min(rx, ry) * .75, .34, -.18)
        if s > .5 and min(rx, ry) > 8:
            for i in range(2): a = j.uniform(0, 360); p1, p2 = at(a, .95), at(a + j.uniform(-30, 30), .5); ST(n.limb([p1, p2, p2 + j.uniform(-5, 5, 2)], (.9, .7, .2)) & k, mat, b - 2)
            g = at(j.uniform(100, 170), .55); f_ = n.mask([[g + A(q_) * min(rx, ry) * z_ for q_, z_ in zip((20, 95, 160, 250, 320), j.uniform(.16, .36, 5))]]) & k; ST(f_, mat, min(7, b + 1)); ST(f_ & ~sh(f_, -1, -1), mat, b - 1)   # a chip knocked out of it
            [ST(n.mask([], [(at(j.uniform(0, 360), j.uniform(.2, .8)), .8)]) & k, mat, b - 1) for _ in range(4)]
        if moss_: moss(k, c, moss_ * 10, seed)
        return k
    def moss(k, c, h, seed):   # on everything that points up; hangs in drops
        X, Y = n.at(c); g = np.roll(blobs(L.m.shape, 23, 6, 2), (int(Y), int(X)), (0, 1)); m = np.zeros_like(k); H_ = max(1, round(h * s))
        for i in range(1, H_ + 1): m |= k & ~sh(k, 0, i) & (g > -.35 + 1.6 * (i - 1) / H_)
        ST(m, 'h_moss', 3); ST(m & ~sh(m, 0, max(1, round(1.4 * s))), 'h_moss', 5); ST(m & ~sh(m, 0, -1), 'h_moss', 2)
    def rune(c, r, rot=0., on=1., m='h_lava', *_):   # the sign of the seven branches in a broken ring; whoever has seen the sword knows it
        c = np.array(c, float); u, v = A(rot), A(rot - 90); hot = on > .05; w = max(.62 / s, .075 * r); q = lambda a, e: c + v * a * r + u * e * r; k = n.limb([q(0, -.72), q(0, .78)], (w, w))
        for e in (-.34, .16): k |= n.limb([q(0, e - .12), q(.46, e + .10), q(.46, e + .40)], (w * .9, w * .9, w * .5)) | n.limb([q(0, e + .10), q(-.46, e + .32), q(-.46, e + .62)], (w * .9, w * .9, w * .5))
        for a, b in ((-62, 62), (118, 242)): k |= n.limb([c + A(rot + 90 + g) * r * 1.12 for g in np.linspace(a, b, 8)], (w,) * 8)
        if hot: s > .6 and ST(edge(k) & (L.m > 0), m, 1, .16 * on); ST(k, m, 4 + (on > .7), .28 + .55 * on)
        else: ST(k, 'h_stone', 1)
    def seam(P_, on=1.): k = n.limb(P_, (1.5,) + (1.2,) * (len(P_) - 2) + (.3,)); on > .05 and (ST(edge(k) & (L.m > 0), 'h_lava', 2, .25 * on), ST(k, 'h_lava', 5, .35 + .55 * on)) or on <= .05 and ST(k, 'h_stone', 1)
    def fern(a, l, sway=0., seed=1, m=5):
        j = np.random.default_rng(seed); a = np.array(a, float)
        for i in range(m):
            g = 90 + (i - (m - 1) / 2) * 34 + j.uniform(-8, 8); P_ = [a]
            for z in range(5): P_.append(P_[-1] + A(g + sway * z) * l / 5); g += (g - 90) * .16
            dk = i % 2; e = n.limb(P_, (.9, .8, .7, .6, .5, .3))
            for z in range(1, 6): w = l * .20 * (1 - z / 7); t_ = P_[z] - P_[z - 1]; t_ = t_ / np.hypot(*t_); q = np.array((-t_[1], t_[0])); e |= n.limb([P_[z] + q * w - t_ * w * .1, P_[z] - t_ * w * .7, P_[z] - q * w - t_ * w * .1], (.3, .9, .3))
            s > .6 and ST(edge(e) & (L.m > 0), 'ink', 3); ST(e, 'h_moss', 5 - dk)
    def vine(a, l, sway=0., seed=1):
        j = np.random.default_rng(seed); a = np.array(a, float); P_ = [a + (sway * (i / 5) ** 2 + 1.2 * (i / 5) * np.sin(CLOCK[0] * 2 + seed + i) + j.uniform(-1., 1.), -l * i / 5) for i in range(6)]; ST(n.limb(P_, (1.1, 1., .9, .8, .7, .4)), 'h_moss', 2); [ST(n.limb([q, q + (e * 4, -2.4)], (1.6, .5)), 'h_moss', 4 + i % 2) for i, q in enumerate(P_[1:]) for e in ((-1, 1) if i % 2 else (1,))]
    def heart(c, r, state, glow_=1.):   # state 0 behind stone ribs, 1 laid open, 2 broken and dark
        c = np.array(c, float); n.cel(n.mask([[c + A(a) * r * (1.62 + .14 * (i % 2)) for i, a in enumerate(range(0, 360, 24))]]), 'h_coal', 0, 3)
        if state < 2:
            for k, m, v in ((1.24, 'h_lava', 2), (1.02, 'h_lava', 4), (.70, 'h_lava', 5), (.40, 'h_lava', 7)): ST(n.mask([[c + A(a + 15) * r * k * (1 if i % 2 else .82) for i, a in enumerate(range(0, 360, 45))]]), m, v, (v + .5) / 8 * glow_)
            [ST(n.limb([c + A(a) * r * .1, c + A(a) * r * .9], (.6, .3)), 'h_lava', 7, .95) for a in (35, 155, 275)]
        else: n.cel(n.mask([[c + A(a + 15) * r * (1 if i % 2 else .82) for i, a in enumerate(range(0, 360, 45))]]), 'h_coal', 3, 4); [ST(n.limb([c, c + A(a) * r * .5 + (1, 1), c + A(a + 14) * r * .95], (1.1, .9, .4)), 'h_lava', 3, .4) for a in (20, 100, 170, 250, 310)]
        if state == 0: [n.cel(n.mask([cr([c + (-r * 1.75, y + 4), c + (0, y + 2.4), c + (r * 1.75, y + 4), c + (r * 1.8, y - 3.4), c + (0, y - 2.6), c + (-r * 1.8, y - 3.4)], 3)]), 'h_stone', 4, 3) for y in (-r * .95, 0, r * .95)]
        else: [n.cel(n.mask([[c + A(a) * r * 1.3, c + A(a + 15) * r * 1.95, c + A(a - 13) * r * 1.9]]), 'h_stone', 4, 3) for a in (18, 66, 112, 160, 205, 250, 292, 336)]
    def tree(a):
        a = np.array(a, float); n.cel(n.limb([a, a + (2, 12), a + (-1, 24)], (3., 2.2, 1.4)), 'h_bark', 4, 1.5); n.cel(n.limb([a + (1.6, 11), a + (9, 19)], (1.5, 1.)), 'h_bark', 4, 1); w = 1.2 * np.sin(CLOCK[0] * 2.2)
        for x, y, r in ((-8, 25, 8), (11, 22, 7.4), (2, 32, 10)): k = n.mask([cr([a + (x + w * y / 30, y) + A(i * 36) * r * (1 + .14 * (i % 2)) for i in range(10)], 2)]); n.cel(k, 'h_moss', 4, r * .6, .3, -.2)
        [ST(n.mask([], [(a + (q[0] + w, q[1]), 1.5)]), 'h_white', 6) for q in ((-10, 27), (-3, 23), (4, 37), (9, 29), (14, 21), (-1, 32))]
        for x, h in ((-14, 5), (-19, 3.6), (17, 4)): n.cel(n.limb([a + (x, -1), a + (x, h)], (1.4, 1.4)), 'h_white', 4, 1); n.cel(n.mask([cr([a + (x - 4.4, h), a + (x, h + 5), a + (x + 4.4, h), a + (x, h - 1)], 3)]), 'h_red', 4, 2)
    return ST, stone, moss, rune, seam, fern, vine, heart, tree
def fingers(n, stone, F, v, r, b, seed):   # a fist: the palm, four thick fingers folded over it, a thumb
    F = np.array(F, float); m = np.array((-v[1], v[0])); m = m if m[0] < 0 else -m; stone(F, r * .90, r * .88, 0, b - 1, seed, .3)
    for i in range(4): c = F + v * r * (-.42 + .36 * i) * .9 + m * r * .40; stone(c, r * .58, r * .29, np.degrees(np.arctan2(m[1], m[0])), b + (i % 2), seed + 2 + i, 0)
    stone(F + m * r * .1 - v * r * .72 + m * r * .30, r * .42, r * .26, np.degrees(np.arctan2(v[1], v[0])) + 60, b + 1, seed + 9, 0)
def giant(L, x, y, s, near=(-70, 60), far=(60, 70), lean=0., foot=(-34, 0), eye=1., broken=0, d=1, li=1., back=(38, 0), tilt=0., heart=0):
    """250 units tall, looks left. near, far = where his fists are (from the ground under him); foot = his front foot; broken 1 = the near fist is gone; tilt = he topples backwards round his heel, degrees"""
    G = Layer(); o = _giant(G, x, y, s, near, far, lean, foot, eye, broken, li, back, tilt, heart); k = G.m > 0; e = edge(k) if s < 1.8 else rim_(k, 2); G.put(e, 'ink', .3); k |= e; L.m[k], L.s[k], L.e[k] = G.m[k], G.s[k], G.e[k]; return o
def _giant(L, x, y, s, near, far, lean, foot, eye, broken, li, back, tilt, heart):
    n = Pen(L, x, y, float(s), 1, (-.5, -.8), li)
    if tilt: co, si = np.cos(np.radians(-tilt)), np.sin(np.radians(-tilt)); o = np.array((40., 0.)); at = n.at; n.at = lambda q: at(o + np.array((co * (q[0] - o[0]) - si * (q[1] - o[1]), si * (q[0] - o[0]) + co * (q[1] - o[1]))))
    ST, stone, moss, rune, seam, fern, vine, core, tree = tools(n); hip = np.array((4., 78.)); U = A(90 + lean); sd = np.array((U[1], -U[0])); B = lambda a, e: hip + sd * a + U * e; on = 0. if heart == 2 else (.62 + .18 * np.sin(CLOCK[0] * 3.)) * (1.25 if heart else 1); Z = -lean
    def arm(T, F, b, dk, sd0, fist):
        F = np.array(F, float); e, F = _bend(T, F, 74, 74, 1); w = lambda a, c: np.degrees(np.arctan2(*(c - a)[::-1])); v = (F - e) / max(1, np.hypot(*(F - e))); u = (e - T) / max(1, np.hypot(*(e - T))); g = 90 - np.degrees(np.arctan2(v[0], v[1]))
        stone(T + u * 38, 26, 19, w(T, e), b - 1, sd0, 0); stone(e, 17, 16, 0, b - 2, sd0 + 1, 0); T_ = T + sd * 5 - U * 3; stone(T_, 28, 26, 12, b, sd0 + 2, .9)
        if not dk: rune(T_ + (-2, 0), 13, 90 + lean, on)
        c = e + v * 34; m = np.array((-v[1], v[0])); m = m if m[1] > 0 else -m; k = n.mask([cr([e - v * 2 + m * 13, e + v * 14 + m * 22, e + v * 44 + m * 25, e + v * 58 + m * 18, e + v * 58 - m * 16, e + v * 40 - m * 23, e + v * 12 - m * 19, e - v * 2 - m * 11], 2)]); n.cel(k, 'h_stone', b, 14, .34, -.18); moss(k, c, 8, sd0); ST(n.limb([e + v * 8 + m * 9, e + v * 20 + m * 2, e + v * 22 - m * 12], (1., .9, .3)) & k, 'h_stone', b - 2)
        if not dk: rune(e + v * 40, 13, w(e, F), on)
        if fist: fingers(n, stone, F + v * 4, v, 26, b, sd0 + 20)
        else: [stone(F + v * q[0] + m * q[1], 7, 6, 20, b - 1, 90 + i, 0) for i, q in enumerate(((-6, 10), (-4, -8), (0, 1)))]
        return e, F
    def leg(H_, f, b, sd0):
        f = np.array(f, float); kn = (H_ + f) / 2 + (-9, 7); g = np.degrees(np.arctan2(*(kn - H_)[::-1])); stone((H_ + kn) / 2 + (0, 2), 27, 22, g, b, sd0, .3); g = np.degrees(np.arctan2(*(f + (0, 12) - kn)[::-1])); stone((kn + f + (0, 12)) / 2, 22, 19, g, b, sd0 + 1, .3); stone(kn, 14, 13, 0, b + 1, sd0 + 2, 0)
        k = n.mask([cr([f + (-29, 0), f + (-29, 9), f + (-16, 18), f + (10, 20), f + (20, 11), f + (20, 0)], 3)]); n.cel(k, 'h_stone', b, 8, .34, -.18); [ST(n.limb([f + (a, 0), f + (a + 2, 9)], (.9, .4)) & k, 'h_stone', b - 2) for a in (-20, -11)]
    Tn, Tf = B(-46, 100), B(44, 100); arm(Tf, far, 3, 1, 40, 1); leg(hip + sd * 22, back, 3, 50); leg(hip - sd * 18, foot, 4, 60)
    n.cel(n.mask([cr([B(-34, -8), B(-46, 40), B(-56, 78), B(-40, 116), B(10, 128), B(50, 112), B(54, 66), B(38, 24), B(30, -6)], 3)]), 'h_stone', 1, 20)   # the dark between the stones
    stone(B(28, 78), 34, 44, 96 + lean, 3, 70, 0); stone(B(-4, -2), 34, 17, lean, 4, 71, .4); [stone(B(a, e), rx, ry, lean, b, 72 + i, 0) for i, (a, e, rx, ry, b) in enumerate(((16, 24, 22, 14, 3), (-24, 22, 20, 14, 4), (18, 46, 20, 13, 3), (-28, 43, 19, 12, 4)))]
    stone(B(16, 88), 34, 26, lean - 6, 4, 80, .5); stone(B(-46, 86), 19, 24, lean + 14, 5, 81, .4); cp = B(-20, 70)
    [seam([cp + (A(a) * 20 + (0, 0)), cp + A(a + 10) * 30, cp + A(a - 8) * 42, cp + A(a + 6) * 54], on) for a in (-98, -40, 24, 158)]; core(cp, 13, heart); rune(B(22, 90), 11, 60 + lean, on)
    hump = n.mask([cr([B(-34, 104), B(-10, 124), B(22, 130), B(54, 116), B(60, 96), B(40, 100), B(12, 108), B(-12, 102)], 3)]); n.cel(hump, 'h_stone', 4, 8, .3, -.2); moss(hump, B(10, 110), 14, 5); fern(B(58, 112), 26, Z * .3, 3); tree(B(30, 122))
    [vine(B(a, e), l, Z * .3, i) for i, (a, e, l) in enumerate(((54, 62, 50), (34, 8, 30), (-38, 2, 24)))]
    # head: a skull of three stones, a brow like a lintel, a jaw that moves when he strikes
    h = B(-28, 141); fern(B(-2, 122), 22, Z * .3, 8); J_ = 5 * max(0., eye - 1) * 1.4; stone(h + U * -16 - sd * 6 - U * J_, 20, 11, lean, 4, 91, 0); [ST(n.mask([[h + sd * a - U * (9 + J_), h + sd * (a + 5) - U * (9 + J_), h + sd * (a + 2.5) - U * (5 + J_)]]), 'h_stone', 6) for a in (-20, -11, -2)]; stone(h + U * 4 + sd * 2, 25, 24, lean, 4, 92, .5); stone(h - U * 5 - sd * 13, 12, 8, lean, 5, 95, 0)
    e = h - sd * 13 + U * 3; k = n.limb([e - sd * 10, e + sd * 11], (4.6, 5.)); ST(k, 'ink', 3)
    if eye: [(ST(n.mask([[e + sd * (a - w * z) + U * 2.6 * eye, e + sd * (a + w * z) - U * .2, e + sd * (a + w * .7 * z) - U * 2.8 * eye, e + sd * (a - w * .8 * z) - U * 1.6 * eye]]), 'h_lava', 4, .85), ST(n.mask([], [(e + sd * a - U * .6, 1.25 * eye)]), 'h_lava', 6, .97)) for a, z, w in ((-7.6, 1, 3.2), (6., -1, 4.4))]
    n.cel(n.mask([cr([h - sd * 28 + U * 8, h - sd * 25 + U * 15, h - sd * 2 + U * 13, h + sd * 14 + U * 16, h + sd * 16 + U * 8, h - sd * 3 + U * 5.4], 3)]), 'h_stone', 5, 4, .3, -.2); ST(n.limb([h + sd * 2 + U * 27, h + sd * 6 + U * 20, h + sd * 3 + U * 16], (1., .8, .3)), 'h_stone', 2)
    el, F = arm(Tn, near, 5 if li >= .9 else 4, 0, 10, not broken); vine(el + (4, -12), 26, 0, 7)
    return n.at(F), n.at(e), n.at(cp)
def rocks(n):   # loose pieces for the shots through Dain's eyes
    ST, stone, moss, *_ = tools(n)
    def rock(P_, mat='h_stone', b=.42, rd=14): j = np.random.default_rng(int(abs(P_[0][0] * 7 + P_[0][1])) + 1); k = n.mask([cr([np.array(q) + j.uniform(-1.5, 1.5, 2) for q in P_], 2)]); n.cel(k, 'h_stone', round(b * 9), min(rd, 10), .34, -.18); moss(k, P_[0], 5, 1); return k
    def blob(c, R, b=.42, m=9, mat=None): return stone(c, R, R * .95, 0, round(b * 9), int(abs(c[0] * 3 + c[1])) + 1, .5)
    return rock, blob
def giant_front(L, x, y, s, eye=1., lean=0., fists=((-86, 56), (86, 56)), show=(1, 1), heart=0):
    G = Layer(); o = _front(G, x, y, s, eye, lean, fists, show, heart); k = G.m > 0; e = edge(k) if s < 1.8 else rim_(k, 2); s > .3 and G.put(e, 'ink', .3); k = G.m > 0; L.m[k], L.s[k], L.e[k] = G.m[k], G.s[k], G.e[k]; return o
def _front(L, x, y, s, eye, lean, fists, show, heart):
    n = Pen(L, x, y, float(s), 1, (-.5, -.8)); ST, stone, moss, rune, seam, fern, vine, core, tree = tools(n); on = 0. if heart == 2 else .62 + .18 * np.sin(CLOCK[0] * 3.)
    for e in (-1, 1):
        stone((e * 30, 66), 25, 21, 90, 4, 50 + e, .3); stone((e * 34, 30), 21, 20, 90, 4, 54 + e, .3); stone((e * 32, 48), 13, 12, 0, 5, 58 + e, 0); k = n.mask([cr([(e * 10, 0), (e * 11, 13), (e * 26, 19), (e * 50, 15), (e * 58, 0)], 3)]); n.cel(k, 'h_stone', 4, 8, .3, -.2); [ST(n.limb([(e * a, 0), (e * a, 8)], (.9, .4)), 'h_stone', 2) for a in (22, 34, 46)]
    n.cel(n.mask([cr([(-34, 72), (-62, 120), (-74, 170), (-34, 200), (34, 200), (74, 170), (62, 120), (34, 72)], 3)]), 'h_stone', 1, 20); [stone((e * 46, 118), 18, 28, e * 10, 3, 77 + e, 0) for e in (-1, 1)]; stone((0, 80), 36, 16, 0, 4, 71, .4); [stone((e * 17, y_), 18, 11, 0, 4, 72 + e + int(y_), 0) for e in (-1, 1) for y_ in (98, 116)]
    for e in (-1, 1): stone((e * 34, 158), 33, 26, e * 8, 5 if e < 0 else 4, 80 + e, .5); rune((e * 38, 162), 12, 90 + e * 30, on)
    [seam([(np.cos(np.radians(a)) * 22, 134 + np.sin(np.radians(a)) * 22), (np.cos(np.radians(a + 8)) * 36, 134 + np.sin(np.radians(a + 8)) * 36), (np.cos(np.radians(a - 6)) * 50, 134 + np.sin(np.radians(a - 6)) * 50)], on) for a in (-90, 90, 20, 160, -50, -130)]; core((0, 134), 16, heart)
    tr = n.mask([cr([(-70, 176), (-40, 200), (0, 206), (40, 200), (70, 176), (40, 186), (0, 190), (-40, 186)], 3)]); n.cel(tr, 'h_stone', 4, 7); moss(tr, (0, 190), 12, 5); tree((56, 190)); fern((-62, 188), 26, 0, 3)
    for i, e in enumerate((-1, 1)):
        T, F = np.array((e * 74., 166.)), np.array(fists[i], float); el, F = _bend(T, F, 74, 74, e)
        if show[i]:
            g = lambda a, c: np.degrees(np.arctan2(*(c - a)[::-1])); v = (F - el) / max(1, np.hypot(*(F - el))); m = np.array((-v[1], v[0])); stone((T + el) / 2, 27, 18, g(T, el), 3, 11 + i, 0); stone(el, 16, 15, 0, 3, 13 + i, 0); k = n.mask([cr([el + m * 12, el + v * 18 + m * 22, el + v * 46 + m * 24, el + v * 58 + m * 17, el + v * 58 - m * 17, el + v * 46 - m * 24, el + v * 18 - m * 22, el - m * 12], 2)]); n.cel(k, 'h_stone', 4, 14, .34, -.18); moss(k, el, 8, 3); rune(el + v * 38, 13, g(el, F), on); fingers(n, stone, F + v * 3, v, 26, 4, 30 + 9 * i)
        stone(T, 32, 30, 0, 5 if e < 0 else 4, 16 + i, .9); rune(T + (0, -2), 15, 90, on)
    [vine(a, l, 0, i) for i, (a, l) in enumerate((((-64, 128), 44), ((66, 126), 52), ((-30, 72), 28), ((30, 72), 22)))]
    h = np.array((0., 208. - lean)); J_ = 6 * max(0., eye - 1); stone(h + (0, -17 - J_), 21, 11, 0, 4, 91, 0); [ST(n.mask([[h + (a, -10 - J_), h + (a + 5, -10 - J_), h + (a + 2.5, -5 - J_)]]), 'h_stone', 6) for a in (-15, -5, 5)]; stone(h + (0, 4), 27, 24, 0, 4, 92, .5); [stone(h + (e * 15, -6), 11, 8, -e * 14, 5, 94 + e, 0) for e in (-1, 1)]
    ST(n.limb([h + (-14, 1), h + (14, 1)], (5.4, 5.4)), 'ink', 3)
    if eye: [(ST(n.mask([[h + (e * 16, 1 + 3.4 * eye), h + (e * 4.6, .4), h + (e * 6, 1 - 3.6 * eye), h + (e * 14, 1 - 2.4 * eye)]]), 'h_lava', 4, .85), ST(n.mask([], [(h + (e * 9.6, .2), 1.6 * eye)]), 'h_lava', 6, .97)) for e in (-1, 1)]
    n.cel(n.mask([cr([h + (-27, 13), h + (-22, 18), h + (0, 13), h + (22, 18), h + (27, 13), h + (24, 5), h + (0, 4.6), h + (-24, 5)], 3)]), 'h_stone', 5, 4, .3, -.2); ST(n.limb([h + (6, 28), h + (3, 21), h + (7, 16)], (1., .8, .3)), 'h_stone', 2)
    return n.at(h + (0, 0))
