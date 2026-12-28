# The Demon King: huge, tired, polite. He sits, faces left, and makes tea. Units: y up, x 0 = the middle of him, the floor at 0, about 200 tall with his horns (Dain on the same scale: 100).
from places import *
ASH = tuple(hx(z) for z in '241a2c 6d5a70 a9949f dccbc9'.split()); ROBE = tuple(hx(z) for z in '0e0a1c 251c40 43325f 7d64a0'.split()); FUR = tuple(hx(z) for z in '0c0a16 1e1a2e 383149 6a6080'.split()); BEARD = tuple(hx(z) for z in '3a3450 a3a0bd e6e3ee ffffff'.split()); HORN = tuple(hx(z) for z in '120c16 32263a 5d4a5c a48c94'.split()); CLAY = tuple(hx(z) for z in '241620 5b3a3a 96604c d8a47c'.split()); CUP = tuple(hx(z) for z in '26304a 8ea0b8 dfe6ea ffffff'.split()); OAK = tuple(hx(z) for z in '1c0f18 4a2c2a 7c4e38 b9825a'.split())
def cup(p, x, y, k=1., tea=1, crack=0, gold=0):   # his little cup. crack: open; gold: mended
    c = p.c; c.save(); c.translate(float(x), float(y)); c.scale(k, k); q = p.path([(-5, 9), (-4.7, 4), (-3, .8), (3, .8), (4.7, 4), (5, 9)], 0); p.part(q, CUP, 1.5, .6, .8); p.part(p.path([(-2.6, 0), (2.6, 0), (2.8, 1.2), (-2.8, 1.2)]), CUP, .6, .2, .6); p.c.drawOval(skia.Rect.MakeLTRB(-5, 7.9, 5, 10.1), skia.Paint(AntiAlias=True, Color=C4(CUP[1]))); tea and p.dot(0, 9, 4.1, (150, 84, 40), 1, .75); p.stroke([(-4.3, 6), (4.3, 6)], .5, (70, 100, 170))
    if crack or gold: L = [(1.4, 7.9), (.5, 6.4), (1.8, 4.8), (.8, 2.6), (1.4, .9)]; p.stroke(L, 1.0 if gold else .7, (90, 50, 14) if gold else (20, 14, 26), 1, 0); gold and p.stroke(L, .6, (255, 206, 84), 1, 0)
    c.restore()
def kettle(p, x, y, k=1., rot=0.):   # spout to the left; x, y = its handle
    c = p.c; c.save(); c.translate(float(x), float(y)); c.rotate(float(rot)); c.scale(k, k); p.part(p.tube([(-9, -13), (-14, -9), (-17, -4)], (2.6, 1.8, 1.2)), CLAY, 1, .5); p.stroke([(-7, -7), (-7.5, 0), (0, 3), (7.5, 0), (7, -7)], 1.9, CLAY[0]); p.stroke([(-7, -7), (-7.5, 0), (0, 3), (7.5, 0), (7, -7)], .9, CLAY[2])
    q = p.path([(-9, -8), (-11, -14), (-8, -21), (0, -23), (8, -21), (11, -14), (9, -8), (0, -6)], 1); p.part(q, CLAY, 3, 1.); p.part(p.path([(-5, -7), (0, -5), (5, -7), (0, -8.4)], 1), CLAY, .8, .4); p.dot(0, -4.4, 1.3, CLAY[3]); p.clip(q); p.stroke([(-11, -12), (0, -10.5), (11, -12)], .7, (246, 190, 90), .9); c.restore(); c.restore()
def table(p, x, w=46, h=17):
    [p.part(p.path([(x + e * w * .38 - 2.4, 0), (x + e * w * .38 + 2.4, 0), (x + e * w * .38 + 2, h - 2), (x + e * w * .38 - 2, h - 2)]), OAK, 1.6, .5) for e in (-1, 1)]; p.part(p.path([(x - w / 2, h - 3.6), (x + w / 2, h - 3.6), (x + w / 2 + 1.5, h), (x - w / 2 - 1.5, h)]), OAK, 1.4, .8); p.stroke([(x - w * .4, h - 1.6), (x + w * .1, h - 2)], .4, OAK[0], .7)
def candle(p, x, y, T, k=1., bend=0., lit=1.):
    p.part(p.path([(x - 1.9, y), (x + 1.9, y), (x + 1.7, y + 9), (x - 1.7, y + 8.4)]), ((70, 50, 60), (190, 160, 140), (244, 226, 196), (255, 250, 230)), .9, .4)
    if lit > .05: f = 1 + .10 * np.sin(T * 17) + .06 * np.sin(T * 31); b = bend + .5 * np.sin(T * 7); p.glow(x, y + 13, 74 * k * f, (255, 160, 70), .75 * lit); p.fill(p.path([(x - 1.7, y + 11), (x - .4 + b * .4, y + 15 * f - f * 1), (x + b, y + 9 + 11 * f * lit), (x + 1.3 + b * .3, y + 13), (x + 1.6, y + 11), (x, y + 9.4)], 1), (255, 150, 50)); p.fill(p.path([(x - .8, y + 11), (x + b * .5, y + 9 + 7 * f * lit), (x + .8, y + 11), (x, y + 10)], 1), (255, 246, 190))
def hand_(p, h, u, k=1., grip=1):   # a very big, careful hand; u = where the fingers point
    n = v2(-u[1], u[0]); h = v2(*h); q = p.tube([h - u * 7 * k, h, h + u * 5 * k], [6.2 * k, 7.4 * k, 6.4 * k]); p.part(q, ASH, 2.4, .8); L = 5 if grip else 11
    for i in (-1.5, -.5, .5, 1.5): b = h + u * 7 * k + n * i * 3.5 * k; p.part(p.tube([b - u * 2 * k, b + u * L * .6 * k, b + u * L * k + n * (-1.5 if grip else 0) * k], [2.3 * k, 2.1 * k, 1.5 * k]), ASH, 1., .5, .8)
    p.part(p.tube([h - n * 4 * k, h - n * 7 * k + u * 5 * k, h - n * 5.4 * k + u * 9 * k], [2.7 * k, 2.4 * k, 1.8 * k]), ASH, 1., .5, .8)
def head_(p, T, tilt=0., look=(-.5, 0.), lid=.8, brow=0., talk=0., smile=0.):   # about (0,0) = the middle of his skull, 24 = half his face
    c = p.c; c.save(); c.rotate(float(tilt)); sway = 1.2 * np.sin(T * 1.1)
    p.part(p.path([(6, 22), (22, 16), (28, -6), (34, -40 + sway), (30, -66 + sway), (18, -50), (8, -20), (2, 6)], 1), BEARD, 5, 1, dk=0)   # white hair down his back
    far = p.tube([(-6, 20), (-10, 38), (-26, 50), (-34, 66)], (5.5, 5, 3.6, .5)); p.part(far, HORN, 2, .8, dk=1)
    q = p.path([(-22, 6), (-20, 18), (-10, 26), (8, 27), (20, 18), (22, 2), (16, -16), (2, -24), (-14, -20), (-21, -8)], 1); p.part(q, ASH, 7, 1.4); p.clip(q); [p.stroke([(-15, y), (-6, y + 1.6), (4, y + .4)], .55, ASH[0], .55) for y in (17.5, 20.5)]; p.stroke([(-6, -3), (2, -6), (6, -12)], .6, ASH[0], .5); c.restore()
    p.part(p.path([(16, 6), (25, 10), (31, 16), (27, 2), (18, -5)], 1), ASH, 2, .7)   # ear
    p.part(p.path([(-23.4, 5), (-29, -5), (-31, -10), (-27, -12.6), (-20, -10.5), (-18, 0)], 1), ASH, 2.4, 1.)   # a long tired nose
    for x, w, s in ((-15.4, 5.2, .86), (.6, 6.8, 1.)):   # small warm eyes behind small round glasses
        y = 4; h = 3.6 * lid * s; e = p.path([(x - w * .8, y), (x - w * .2, y + h), (x + w * .7, y + h * .5), (x + w * .8, y - .8), (x, y - h * .75)], 1); p.fill(e, (60, 12, 26)); p.clip(e); p.dot(x + look[0] * 2.4, y + .3 + look[1] * 1.6, 2.7 * s, (240, 84, 44)); p.dot(x + look[0] * 2.4, y + .3 + look[1] * 1.6, 1.7 * s, (255, 206, 96)); p.dot(x + look[0] * 2.4, y + .3 + look[1] * 1.6, .8 * s, (50, 8, 16)); p.dot(x + look[0] * 2.4 + .9, y + 1.6 + look[1] * 1.6, .55, (255, 255, 255)); c.restore()
        p.stroke([(x - w * .85, y + .2), (x - w * .2, y + h + .5), (x + w * .8, y + h * .4 + .3)], 1.15, ASH[0]); p.stroke([(x - w * .7, y - h * .8 - 2), (x + w * .5, y - h * .8 - 2.6)], .6, ASH[0], .6)
        o = p.path([v2(x, y - .4) + A(a) * (w + 1.9, w + 1.5) for a in range(0, 360, 30)], 1); p.stroke(o, 1.5, (70, 40, 16)); p.stroke(o, .8, (246, 196, 84)); p.fill(p.path([(x - w * .7, y + 4), (x - w * .2, y + 5.2), (x - w * .9, y - 2)]), (255, 255, 255), .28)
        b = 13 + 2.2 * brow; p.part(p.path([(x - w * 1.25, b - 2 - 1.6 * brow * (x < -5)), (x - w * .3, b + 3), (x + w * 1.2, b + 1 - 2.4 * (x > -5)), (x + w * 1.7, b - 4 * (x > -5)), (x + w * .5, b - .6), (x - w * .6, b - .8)], 1), BEARD, 1.2, .6, .8)
    p.stroke([(-9.4, 4.4), (-7.4, 5)], .9, (246, 196, 84)); p.stroke([(8.8, 5), (18, 7)], .7, (246, 196, 84))
    j = 3.2 * talk; bd = p.path([(-24, -11), (-29, -26 - j), (-30, -46 - j + sway), (-22, -66 - j + 1.4 * sway), (-15, -84 + 2 * sway), (-8, -64 - j + sway), (4, -46 - j), (12, -26), (17, -6), (10, -9), (0, -13), (-12, -13)], 1); p.part(bd, BEARD, 5, 1.2); p.clip(bd); [p.stroke([(x, -14), (x - 3, -38 - j), (x * .5 - 9, -66 + sway)], .7, BEARD[1], .9) for x in (-22, -15, -7, 1, 8)]; c.restore()
    talk > .08 and p.fill(p.path([(-20, -14.5), (-14, -13.4), (-8, -14.6), (-13, -15.4 - 5 * talk)], 1), (52, 16, 30)); [p.part(p.path(P, 1), BEARD, 1.6, .8, .9) for P in ([(-19, -8.4), (-28, -12 + 2 * smile), (-35, -20 + 5 * smile), (-28, -19 + 3 * smile), (-18, -14.4)], [(-19, -8.4), (-8, -10), (2, -17 + 4 * smile), (6, -25 + 7 * smile), (-6, -18 + 2 * smile), (-17, -14.4)])]
    q = p.tube([(-14, -66), (-15, -72)], (3.4, 3.4)); p.part(q, 'gold', 1, .6)   # one gold ring in the beard
    p.part(p.path([(-13, 25), (0, 33), (16, 27), (24, 12), (20, 4), (14, 17), (2, 24)], 1), BEARD, 3, 1.)
    q = p.tube([(12, 21), (22, 38), (40, 44), (50, 60), (48, 78)], (8, 7.4, 6.2, 4.4, .6)); p.part(q, HORN, 3, 1.2); p.clip(q); [p.stroke([(x, y), (x + 8, y - 8)], .8, HORN[0], .8) for x, y in ((8, 30), (13, 36), (19, 43), (27, 48), (36, 54), (42, 62), (42, 70))]; c.restore()
    q = p.tube([(27, 40.4), (30, 41.4)], (7.2, 7.2)); p.part(q, 'gold', 1.6, .8)   # where the near horn once broke, somebody put gold
    c.restore()
def king(c, X, Y, k, T, near=(-46, 34), far=(-54, 30), hold=None, holdf=None, u=(-1, -.15), tilt=0., tone=HALL_, alpha=1., lean=0., grip=1, **face_):   # X, Y in the small picture; k = small-picture pixels for one unit
    c.saveLayer(None, skia.Paint(Alphaf=float(alpha))); c.saveLayer(None, None); c.translate(float(X * 4), float(Y * 4)); c.scale(4 * k, -4 * k); p = AN.Pen(c, -1, max(.45, 1.7 / (4 * k))); br = 1.2 * np.sin(T * 1.4); L = v2(-lean * .6, br * .5)
    body = p.path([(-58, 0), (-60, 22), (-50, 56), (-46 + L[0], 92), (-26 + L[0], 114 + br), (16 + L[0], 120 + br), (46 + L[0] * .8, 104 + br), (62, 66), (76, 26), (84, 0)], 1)
    def sleeve(S, h, dk): h = v2(*h); S = v2(*S) + L; J, _ = AN.bend_(S, h, 46, 46, 1); d = AN.unit(h - J); n = v2(-d[1], d[0]); q = p.path([S + (8, 12), S + (20, -2), J + (12, -10), h - d * 14 - n * 13 + (3, -9), h - d * 10 + n * 1, h - d * 11 + n * 9, J + (-10, 7), S + (-12, 8)], 1); p.part(q, ROBE, 6, 1.4, dk=dk); p.clip(q); [p.stroke([S + (4 - 5 * i, 2), (S + J) / 2 + (6 - 6 * i, -2), J + (4 - 5 * i, -4)], .8, ROBE[0], .7) for i in range(3)]; p.stroke([h - d * 15 - n * 14 + (3, -8), h - d * 12 + n * 10], 2.4, (196, 96, 50)); p.stroke([h - d * 16.4 - n * 14 + (3, -8), h - d * 13.4 + n * 10], .8, (255, 206, 110)); c.restore()
    sleeve((-30, 92), far, 1); holdf and holdf(p, far); hand_(p, far, AN.unit(v2(*u)), .92, grip)
    p.part(body, ROBE, 13, 1.8); p.clip(body)
    for P in ([(20, 100), (30, 60), (24, 20), (30, 0)], [(44, 96), (54, 50), (52, 0)], [(2, 90), (4, 50), (-6, 24)], [(-30, 60), (-38, 36), (-34, 20)]): p.stroke([v2(*z) + L * (z[1] / 100) for z in P], 1.5, ROBE[0], .7)
    p.stroke([(-62, 5), (0, 3), (86, 5)], 5, (112, 46, 60)); p.stroke([(-62, 8.6), (0, 6.6), (86, 8.6)], 1., (255, 190, 90)); [p.fill(p.path([(x - 3, 5), (x, 7), (x + 3, 5), (x, 3)]), (255, 190, 90), .9) for x in range(-52, 84, 12)]; c.restore()
    for P in ([(-66, 0), (-74, 10), (-62, 26), (-30, 30), (0, 24), (6, 8), (0, 0)], [(-18, 0), (-26, 8), (-14, 22), (20, 26), (50, 18), (54, 0)]): q = p.path(P, 1); p.part(q, ROBE, 6, 1.4); p.clip(q); p.stroke([v2(*P[2]) + (12, -4), v2(*P[3]) + (-2, -14), v2(*P[4]) + (0, -14)], .9, ROBE[0], .7); c.restore()
    fur = [(-50, 84), (-54, 98), (-40, 112), (-22, 124), (10, 128), (38, 120), (58, 102), (62, 84), (52, 90), (50, 78), (40, 88), (34, 74), (24, 86), (12, 72), (4, 86), (-10, 74), (-18, 88), (-30, 78), (-36, 90), (-46, 78)]; p.part(p.path([v2(*z) + L + (0, br) for z in fur], 0), FUR, 6, 1.4)
    c.save(); c.translate(*map(float, v2(-20, 132) + L * 1.5 + (0, br))); head_(p, T, tilt, **face_); c.restore()
    sleeve((14, 96), near, 0); hold and hold(p, near); hand_(p, near, AN.unit(v2(*u)), 1., grip); AN.wash(c, tone, (0, 200), (0, 0)); c.restore(); c.restore()
if __name__ == '__main__':
    S = AN.surface(); c = S.getCanvas(); c.clear(C4((70, 60, 90)))
    king(c, 150, 262, 1.1, 1., near=(-52, 44), far=(-70, 22), hold=lambda p, h: kettle(p, h[0] - 6, h[1] + 2, 1.2, 14), tone=(((255, 200, 140), .1), ((40, 30, 80), .05), ((10, 10, 40), .25)))
    king(c, 520, 420, 2.3, 2., talk=.8, smile=.6, tilt=6, tone=(((255, 200, 140), .1), ((40, 30, 80), .05), ((10, 10, 40), .25)))
    with big(c) as p: c.save(); c.translate(70, 262); c.scale(1.1, -1.1); p2 = AN.Pen(c, -1, .45); table(p2, 0); cup(p2, -10, 17); cup(p2, 6, 17, crack=1); candle(p2, 18, 17, 1.); c.restore()
    man(c, View(200, 0, 1.1), 'kaen', 25, 1, dict(P(), prop=None), 1., 0, AN.DAY, 0)
    Image.fromarray(np.asarray(S.toarray())[..., 2::-1]).save(sys.argv[1])
