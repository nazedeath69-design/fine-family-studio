# Everything the anime film needs besides the people: the hall, the cell, the temple yard at night, the big close-up faces, hands, the broom and the sword. Drawn in the 480 x 270 picture (y down) unless it says otherwise.
import types
from staging import *
from staging import _bend
import cast as CA, party as PA, golem as GO, wren as WR, hero as HE, anime as AN, battle_fx as FX, skia
from anime import C4, hx, v2, M
from battle_fx import sm, out3
from contextlib import contextmanager
from functools import lru_cache
from cast import RAMP, MATS, PAD
NIGHT_ = (((150, 190, 255), .16), ((40, 60, 140), .20), ((8, 14, 50), .46)); HALL_ = (((14, 14, 60), .46), ((40, 24, 70), .20), ((255, 176, 70), .30)); CELL_ = (((120, 150, 210), .10), ((16, 20, 60), .34), ((6, 8, 30), .56)); GOLD_ = (((255, 214, 130), .30), ((255, 190, 90), .14), ((90, 30, 40), .34))
@contextmanager
def big(c): c.save(); c.scale(4, 4); yield AN.Pen(c, -1., .4); c.restore()
@contextmanager
def soft(c, r): c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(float(r), float(r), skia.TileMode.kClamp))); yield; c.restore()
def grad(c, box, cs, ps=None, a=1.): c.drawRect(skia.Rect.MakeLTRB(*map(float, box)), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, float(box[1])), (0, float(box[3]))], [C4(hx(z), a) for z in cs], ps)))
def rad(c, x, y, r, cs, ps=None): c.drawRect(skia.Rect.MakeLTRB(-60, -60, 540, 340), skia.Paint(Shader=skia.GradientShader.MakeRadial((float(x), float(y)), float(r), [C4(hx(z)) for z in cs], ps)))
def beam(p, P, col, a, blur=6): FX.plus(p, p.path(P), col, a, blur)
# ---- people and the golem, with the light of the place on them and their own shape as shadow on the ground
def lying(c, X, Y, k, f, a=.34, flat=.20, slope=.80, col=(46, 16, 60)):   # f draws in full HD pixels
    c.saveLayer(skia.Rect.MakeLTRB(X - 90 * k, Y - 60 * k, X + 260 * k, Y + 12 * k), skia.Paint(Alphaf=float(a), ImageFilter=skia.ImageFilters.Blur(k * .5, k * .5))); c.translate(X, Y); m = skia.Matrix(); m.setAll(1, -slope, 0, 0, -flat, 0, 0, 0, 1); c.concat(m); c.translate(-X, -Y); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C4(col), skia.BlendMode.kSrcIn))); f(); c.restore(); c.restore()
RIM = {}   # a night fills in its own: tone -> the colour of the thin edge of light from up left that keeps a dark figure off a dark sky
def man(c, V, who, x, d, p, T, z=0., tone=AN.DAY, sh_=.36, slope=.8, scol=(46, 16, 60), alpha=1.):
    k = V.s * kz(z) * 4; X, Y = (4 * q for q in V.at((x, 0), z))
    if not -150 * k / 4 < X / 4 < 480 + 150 * k / 4: return
    p = dict(p, at=(x, 0)); p['prop'] = 1 if p.get('prop') is not None else None; p['wind'] = max(-.12, p.get('wind', .2)); who = 'dain' if who == 'kaen' else who
    AN.TONE[0] = tone; h = min(1, max(0, min(p['nf'][1], p['ff'][1])) / 90)
    if sh_: lying(c, X, Y, k, lambda: AN.figure(c, X, Y, k, who, p, d, T, tint=scol), sh_ * (1 - .5 * h), slope=slope, col=scol); FX.shadow(AN.Pen(c), X, Y, (20 - 10 * h) * k, sh_ * .9 * (1 - .6 * h))
    rim = tone in RIM; rim and c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(-.55 * k, -.45 * k, 0, 0, skia.Color(*RIM[tone], 230)))); AN.figure(c, X, Y, k, who, p, d, T, alpha=alpha); rim and c.restore(); AN.TONE[0] = AN.DAY
def golem(c, V, T, gp, gx=170., tone=AN.DAY, li=1., sh_=.36, slope=.5, scol=(46, 16, 60), clip=None, sink=0):   # sink = how deep he still stands in the ground
    X, Y = (4 * q for q in V.at((gx, 3))); s = V.s * 4
    if sh_: sink or lying(c, X, Y, s, lambda: AN.giant(c, X, Y, s, t=T, **gp), sh_, slope=slope, col=scol); FX.shadow(AN.Pen(c), X, Y, (62 + gp.get('tilt', 0) * .6) * s, sh_)
    c.saveLayer(None, None); clip is not None and c.clipPath(clip, skia.ClipOp.kDifference, True); sink and c.clipRect(skia.Rect.MakeLTRB(-400, -900, 2400, Y + 6 * s)); AN.giant(c, X, Y + sink * s, s, t=T, li=li, **gp); AN.wash(c, tone, (0, Y - 240 * s), (0, Y)); c.restore()
@lru_cache(1)
def _front(): return types.FunctionType(GO._front.__code__, dict(GO.__dict__, tools=AN._tools, Pen=AN.Rock), '_front', GO._front.__defaults__)
def front(c, x, y, s, eye=1., lean=0., fists=((-86, 56), (86, 56)), show=(1, 1), heart=0, T=0., tone=AN.DAY, below=None, li=1.):   # x, y, s in the small picture. below = he is cut off at this line (the ground)
    AN.CLK[0] = T; c.saveLayer(None, None); below and c.clipRect(skia.Rect.MakeLTRB(-400, -400, 2400, below * 4)); o = _front()(HL(c), x * 4, y * 4, s * 4, eye, lean, fists, show, heart); AN.wash(c, tone, (0, (y - 240 * s) * 4), (0, y * 4)); c.restore(); return o[0] / 4, o[1] / 4
class HL:   # a canvas that also answers what the old drawings ask of a layer
    def __init__(s, c): s.c = c
    def __getattr__(s, n): return getattr(s.c, n)
    def put(s, k, mat, v, g=0): r = SKIN.get(mat, M['ink']); s.c.drawPath(k, skia.Paint(AntiAlias=True, Color=C4(r[int(np.clip(v * 4, 0, 3))])))
    def add(s, k, d): s.c.drawPath(k, skia.Paint(AntiAlias=True, Color=C4((40, 14, 40) if d < 0 else (255, 255, 255), min(.6, abs(d) * 3))))
SKIN = dict(skin=M['skin'], jean=M['blue'], wood2=M['wrap'], wood=M['wood'], metal=M['iron'], red=M['red'], glow=M['gold'], paper=M['wrap'], white=M['white'], h_stone=tuple(hx(z) for z in '1a1626 5a4f62 9a8c86 d8caa8'.split()))
class Hand(AN.Rock):   # the pen of the old hands, answered in vector
    def paint(n, k, mat, base, round_=5., amp=.22, grain=None, ink=True): AN.Pen(n.c, -1, max(1.4, .5 * n.s)).part(k, SKIN[mat], float(np.clip(.55 * round_ * n.s, 1.5, 46)), float(np.clip(.14 * round_ * n.s, .8, 9)), 1. if ink else 0); return k
def _hand(f): return types.FunctionType(f.__code__, dict(f.__globals__, Pen=Hand, outline=lambda L: None), f.__name__, f.__defaults__)
def hand(c, f, x, y, k, *a, tone=None, **q):
    c.saveLayer(None, None); _hand(f)(HL(c), x * 4, y * 4, k * 4, *a, **q); tone and AN.wash(c, tone, (0, 0), (0, 1080)); c.restore()
def fist_stone(c, x, y, k, tone=AN.DAY):   # the golem's fist, straight at us
    c.saveLayer(None, None); n = AN.Rock(HL(c), x * 4, y * 4, k * 4); ST, stone, moss, rune, seam, *_ = AN._tools(n); stone((0, -1), 32, 29, 0, 3, 5, 0); f = lambda P, b: n.cel(n.mask([P]), 'h_stone', b, 9)
    for i in range(4): x_ = -26 + 13 * i; h = 21 - abs(i - 1.5) * 2; f([(x_ + .6, 1), (x_ + 1.6, h - 2), (x_ + 3.4, h), (x_ + 10, h), (x_ + 11.8, h - 2), (x_ + 12.6, 1)], 5); f([(x_ + 1, -17), (x_ + .6, 0), (x_ + 12.6, 0), (x_ + 12, -17), (x_ + 9, -19), (x_ + 3, -19)], 4); seam([(x_ + 4, h - 5), (x_ + 7, h - 9), (x_ + 5, 5)], .8 if i in (0, 2) else 0)
    f([(-27, -8), (-12, -13), (12, -12), (17, -19), (8, -26), (-18, -25), (-29, -17)], 5); moss(n.mask([[(-30, 8), (-27, 19), (-17, 26), (0, 29), (18, 26), (28, 18), (31, 8), (24, 17), (0, 22), (-22, 17)]]), (0, 20), 4, 4); AN.wash(c, tone, (0, (y - 30 * k) * 4), (0, (y + 30 * k) * 4)); c.restore()
def inside_shield(c, x, y, k, T):   # the back of his own shield: planks, iron, two straps, his arm through them
    c.saveLayer(None, None); c.translate(x * 4, y * 4); c.scale(4 * k, 4 * k); p = AN.Pen(c, -1, .8); O = lambda r: p.path([A(a) * r for a in range(0, 360, 12)], 1); p.part(O(100), 'iron', 6, 2); q = O(90); p.clip(q); r = np.random.default_rng(12)
    for i in range(-4, 5):
        X = i * 23.; p.fill(p.path([(X - 11.5, -110), (X + 11.5, -110), (X + 11.5, 110), (X - 11.5, 110)]), M['wood'][1 + (i % 2)], 1); p.stroke([(X - 11.5, -110), (X - 11.5, 110)], 1.5, M['wood'][0], 1, 0); p.stroke([(X - 10, -110), (X - 10, 110)], .7, M['wood'][3], .6, 0)
        for a, b, l in r.uniform(0, 1, (6, 3)): z = v2(X - 8 + 16 * a, -90 + 170 * b); p.stroke([z, z + (1.4, 9 + 8 * l), z + (-.4, 22 + 18 * l)], .7, M['wood'][0], .55)
        i % 3 == 0 and (p.stroke([(X, -30 + 9 * i), (X + 3, -14 + 9 * i), (X, 4 + 9 * i), (X + 4, 20 + 9 * i)], 1.2, M['wood'][0]), p.stroke([(X + 1.4, -30 + 9 * i), (X + 4.4, -14 + 9 * i), (X + 1.4, 4 + 9 * i)], .6, (255, 200, 130), .8))
    p.c.save(); p.c.clipPath(p.path([A(a) * 90 + (-7, 9) for a in range(0, 360, 12)], 1), skia.ClipOp.kDifference, True); p.c.drawColor(C4((30, 8, 30), .5)); p.c.restore(); p.c.restore(); [(p.dot(*(A(a) * 95), 2.8, M['iron'][0]), p.dot(*(A(a) * 95 - (.6, .7)), 1.7, M['iron'][3])) for a in range(0, 360, 30)]
    p.part(p.tube([(-86, -40), (86, -40)], (6.5, 6.5)), 'wood', 3, 1); [p.dot(e * 76, -40, 2, M['iron'][3]) for e in (-1, 1)]; p.part(p.tube([(-34, 40), (-34, -34)], (5, 5)), 'leather', 2.4, 1); sl = p.part(p.tube([(156, 126), (84, 52), (40, 28), (8, 14)], (38, 30, 26, 21)), 'blue', 9, 2.4); c.save(); c.scale(1, 1); p.folds(sl, [[(120, 118), (92, 76), (70, 66)], [(76, 78), (52, 46), (40, 44)], [(112, 62), (86, 46), (66, 26)], [(56, 58), (34, 36), (26, 34)]], 'blue', 4.4); c.restore()
    p.part(p.tube([(20, 33), (6, -7)], (6, 6)), 'wrap', 3, 1); p.part(p.tube([(27, 36), (13, -4)], (5, 5)), 'wrap', 3, 1); p.part(p.tube([(4, 12), (-14, 6), (-24, 3)], (14, 14.5, 13)), 'skin', 6, 1.6); p.part(p.tube([(60, 82), (44, 20), (38, -8)], (7.4, 7.4, 7)), 'leather', 3.4, 1.2); [p.part(p.tube([(-15, -13 + 10 * i), (-29, -15 + 10 * i), (-41, -9 + 9 * i)], (5.6, 5.6, 4.8)), 'skin', 2.6, 1.) for i in range(4)]; p.part(p.tube([(-6, -8), (-18, -21), (-32, -22)], (6, 5.6, 4.6)), 'skin', 2.6, 1.); AN.wash(c, (((255, 200, 140), .12), ((255, 160, 120), .02), ((60, 14, 70), .36)), (0, -100), (0, 110)); c.restore()
# ---- the broom, and what it hides. Frame: y up along it, 0 = its lower end
SEALP = lambda i: 40 + i * 6.2 + 3 * (i > 3)
M['night'] = tuple(hx(z) for z in '080c22 1e2c62 3f5fae b8dcff'.split())
def broom(p, t=0., seals=6, w=0., burn=-1.):
    for a, b in ((0, 30), (34, 62), (66, 86)): p.part(p.tube([(0, a), (0, b)], (1.7, 1.7)), 'wood', 1.1, .5); [p.stroke([(-.5 + .7 * (i % 2), a + 3 + 7 * i), (-.3 + .5 * (i % 2), a + 8 + 7 * i)], .24, M['wood'][0], .8) for i in range(4) if a + 8 + 7 * i < b]
    for y in (32, 64): p.part(p.tube([(0, y - 3.8), (0, y + 3.8)], (2.1, 2.1)), 'gold', 1.2, .5); [p.stroke([(-2, y + e), (2, y + e)], .4, M['gold'][0]) for e in (-1.6, 1.6)]
    B = [(i * 1.5, 93, i * 3.4 - w * 2.4 + .5 * np.sin(t * 6 + i), 110 - .16 * i * i) for i in (-5, 5, -4, 4, -3, 3, -2, 2, -1, 1, 0)]; [p.part(p.tube([(a * .25, 84), (a, b), (x, y)], (1.7, 2.1, .3)), 'wrap', .9, .4, .8) for a, b, x, y in B]; [p.stroke([(a * .5, 90), (a * 1.1, 97), (x * .9, y - 3)], .22, M['wrap'][0], .7) for a, b, x, y in B]
    for y in (86.5, 90.5): p.part(p.tube([(-3.4 - (y - 87) * .5, y), (3.4 + (y - 87) * .5, y)], (1.15, 1.15)), 'red', .8, .4, .8)
    for i in range(seals):   # paper that moves in every draught
        y = SEALP(i); s = 1 if i % 2 else -1; f = 1.2 * np.sin(t * 5 + i * 1.3) - 1.6 * w; q = p.path([(s * 1.2, y), (s * 6.4, y - 1), (s * 7.4 + f * .5, y - 6), (s * 7.2 + f, y - 11.4), (s * 2.2 + f, y - 10.6), (s * 1.8 + f * .5, y - 5)], 0); p.part(q, 'white', 1.1, .5, .7); p.stroke([(s * 4, y - 2.4), (s * 4.4 + f * .5, y - 5.6), (s * 4.7 + f, y - 9)], .75, M['red'][2]); [p.stroke([(s * 4.2 - 1.3 + f * z, y - 2 - 6 * z), (s * 4.2 + 1.3 + f * z, y - 2.2 - 6 * z)], .5, M['red'][2]) for z in (.2, .6, 1.)]
def legend(p, t=0., lit=1, w=0.):   # one branch for each seal, one star lit for each seal burned
    e = p.path([(-3.2, 27), (-3., 100), (0, 115), (3., 100), (3.2, 27)]); br = [p.path([(s * 1.4, y - 6), (s * 5.4, y - 3.6), (s * 9.8, y + 1.6), (s * 11.2, y + 11.5), (s * 7, y + 4.8), (s * 1.4, y + 3.4)]) for s, y in PA_STAR]
    [p.part(q, 'night', 1., .5, .8) for q in br]; [p.stroke([(s * 5.4, y - 2.6), (s * 9.2, y + 2), (s * 10.9, y + 10.4)], .34, (230, 246, 255)) for s, y in PA_STAR]; p.part(e, 'night', 0, 0, .9); p.fill(p.path([(0, 27), (0, 114), (3, 100), (3.2, 27)]), M['night'][1]); p.fill(p.path([(-3.1, 28), (-2.9, 100), (-.4, 112.6), (-1.9, 99), (-2., 28)]), M['night'][3])
    lit and FX.plus(p, p.tube([(0, 30), (0, 107)], (1.6, .8)), (255, 200, 90), .55, 1.6); p.stroke([(0, 30), (0, 107)], .75, M['gold'][3 if lit else 1])
    for i, (x, y) in enumerate([(0, 36)] + [(s * 1.2, y - 1) for s, y in PA_STAR]):
        on = i < lit; r = 2.7 if on else 1.25; on and p.glow(x, y, 13, (255, 214, 120), .9); p.fill(p.path([(x + r * 1.6 * np.cos(np.radians(a)) * (1 if a % 90 == 0 else .42), y + r * 1.6 * np.sin(np.radians(a)) * (1 if a % 90 == 0 else .42)) for a in range(0, 360, 45)]), (255, 250, 214) if on else (142, 160, 206))
    z = 28 + (t * 60) % 190; z < 104 and p.fill(p.path([(-3, z), (3, z + 4), (3, z + 8), (-3, z + 4)]), (255, 255, 255), .9)
    p.part(p.tube([(0, 1), (0, 22)], (1.9, 1.8)), 'wood', 1.1, .5); [p.stroke([(-1.8, y), (1.8, y + 1.6)], 1., M['red'][2]) for y in (5, 9, 13, 17)]; [p.part(p.tube([(0, 23), (s * 7, 23.5), (s * 12.4, 28 + 2 * a), (s * (13.4 - 3 * a), 34 + 4 * a)], (2.4, 2., 1.3, .15)), 'gold', 1.1, .5, .9) for s in (-1, 1) for a in (1, 0)]; p.part(p.path([A(a) * 3.5 + (0, 24) for a in range(0, 360, 45)], 1), 'gold', 1.4, .6); p.dot(0, 24, 1.5, M['sky'][2]); p.dot(-.5, 24.6, .5, (255, 255, 255))
    [p.part(p.tube([(0, 1), (i * 1.2 - w, -4), (i * 2.4 - 2.4 * w + .5 * np.sin(t * 6 + i), -11 + abs(i))], (1.1, 1.3, .2)), 'wrap', .6, .3, .7) for i in (-2, 2, -1, 1, 0)]; p.part(p.tube([(-1.9, .8), (1.9, .8)], (1.2, 1.2)), 'gold', .7, .4, .8)
from weapons import STAR as PA_STAR
def held(f, at, k, **q):   # a thing drawn y up, put into a fist: at = where the fist is on it
    def g(p, t, w): p.c.save(); p.c.rotate(-90); p.c.scale(k, k); p.c.translate(0, -at); f(AN.Pen(p.c, p.lx, p.w / k), t=t, w=w, **q); p.c.restore()
    return g
def upright(c, x, y, k, f, rot=0., x0=0, y0=0, **q): c.save(); c.translate(x * 4, y * 4); c.scale(4 * k, -4 * k); c.rotate(rot); c.translate(-x0, -y0); f(AN.Pen(c, -1, max(.35, 1.6 / (4 * k))), **q); c.restore()
def planted(c, V, x, T, tone=NIGHT_):   # the sword waits, point down in the snow
    X, Y = V.at((x, 0)); s = V.s; FX.shadow(AN.Pen(c), X * 4, Y * 4 + 6, 34 * s, .5); c.saveLayer(None, None); c.clipRect(skia.Rect.MakeLTRB(-99, -999, 2400, (Y + 1) * 4)); upright(c, X, Y - 104 * s, s, legend, 174, t=T, lit=1); AN.wash(c, tone, (0, (Y - 120 * s) * 4), (0, Y * 4)); c.restore()
    with big(c) as p: p.part(p.path([(X - 9 * s, Y + 2), (X - 5 * s, Y - 3 * s), (X, Y - 5 * s), (X + 6 * s, Y - 3 * s), (X + 11 * s, Y + 2)], 1), SNOW, 1.6 * s, .8, 0)
def pack(p, hip, U, sd, w):   # he carries it all: sack, blanket roll, the pot
    T = hip + U * 27; q = p.path([T - sd * 5 + U * 8, T - sd * 21 + U * 10, T - sd * 28 - U * 6, T - sd * 25 - U * 25, T - sd * 5 - U * 25], 1); p.part(q, 'leather', 4, 1); p.folds(q, [[T - sd * 7 + U * 5, T - sd * 14 - U * 4, T - sd * 15 - U * 15], [T - sd * 20 + U * 7, T - sd * 21 - U * 6, T - sd * 18 - U * 18]], 'leather', 2.4); p.part(p.path([T - sd * 23 + U * 4, T - sd * 9 + U * 3, T - sd * 9 - U * 6, T - sd * 24 - U * 7], 0), 'wood', 2, .8); p.part(p.tube([T - sd * 25 + U * 14, T - sd * 5 + U * 13], (6, 6)), 'red', 3, 1); [p.part(p.tube([T - sd * a + U * 8, T - sd * a + U * 19.6], (1.1, 1.1)), 'leather', .6, .4) for a in (10, 20)]; p.part(p.path([T - sd * 25.4 + U * 14 + A(a) * 5.6 for a in range(0, 360, 45)], 1), 'red', 2, .6); p.stroke([T - sd * 25.4 + U * 14 + A(a) * (3.4 - a / 320) for a in range(0, 700, 45)], .5, M['red'][0])
    c = T - sd * 27 - U * 19 - v2(1.4 * w, 0); p.part(p.path([c + A(a) * 7 for a in range(0, 360, 30)], 1), 'iron', 3, 1.2); p.stroke([c + A(a) * 4.6 for a in range(0, 361, 30)], .5, M['iron'][0]); p.stroke([c + U * 6.6, c + U * 12 + sd * 3], 1.2, M['iron'][1])
# ---- the big faces, exactly the drawings the director chose, eight times as fine
Z = 8; X0, Y0, WW, HH = 60, -12, 360, 300
class Fine:
    def __init__(s): s.m = np.zeros((HH * Z, WW * Z), np.uint8); s.s = np.zeros(s.m.shape, np.float32); s.e = np.zeros(s.m.shape, np.float32); s.yy, s.xx = (a.astype(np.float32) for a in np.meshgrid(np.arange(HH * Z) / Z + Y0, np.arange(WW * Z) / Z + X0, indexing='ij'))
    def mask(s, d): im = Image.new('L', s.m.shape[::-1]); d(ImageDraw.Draw(im)); return np.array(im) > 0
    P = staticmethod(lambda q: [((float(x) - X0) * Z, (float(y) - Y0) * Z) for x, y in q])
    def poly(s, q): return s.mask(lambda d: d.polygon(s.P(q), fill=255))
    def line(s, q, w=1): return s.mask(lambda d: d.line(s.P(q), fill=255, width=round(w * Z * .9), joint='curve'))
    ell, put, add = (CA.Layer.__dict__[n] for n in ('ell', 'put', 'add'))
    def rect(s, x, y, w, h): return s.ell(x + w / 2, y + h / 2, w * .56, h * .56) if w > 2 else s.xx > 1e5   # single lit pixels become round lights
    def copy(s): return s
def _sh(a, dx, dy): return CA.sh(a, int(round(dx * Z)), int(round(dy * Z)))
def _grow(k): from scipy.ndimage import uniform_filter; return uniform_filter(k.astype(np.float32), int(1.5 * Z) | 1) > .02
def _fine(who, k):
    G = dict(CA.__dict__, Layer=Fine, sh=_sh, grow=_grow, lift=lambda L, *a: L); F = lambda f, g=G: types.FunctionType(f.__code__, g, f.__name__, f.__defaults__)
    B = dict(WR.__dict__, sh=_sh, grow=_grow)
    for n in ('shape', 'part', 'lock', 'strand', 'step'): B[n] = G[n] = types.FunctionType(getattr(WR, n).__code__, B, n, getattr(WR, n).__defaults__)
    G['flame'] = F(CA.flame); f_ = F(CA._face); G['face'] = lambda w, lid=.45, look=0, mouth=0, power=0., brow=0.: f_(w, lid, look, mouth, power, brow); return F(getattr(PA, who + '_face'), dict(PA.__dict__, **{n: G[n] for n in ('shape', 'part', 'lift', 'face', 'sh', 'grow')}))(**dict(k))
@lru_cache(40)
def _pic(who, k):
    L = _fine(who, k); q = np.clip(L.s * 8 - .5, 0, 7); i = np.floor(q).astype(int); j = np.minimum(i + 1, 7); f = (q - i)[..., None]; R = HE._G['RAMP'].astype(np.float32); o = R[L.m, i] * (1 - f) + R[L.m, j] * f; o = np.dstack([o, 255. * (L.m > 0)]); o[..., :3] *= (L.m > 0)[..., None]; a, b = o.shape[:2]; o = o.reshape(a // 2, 2, b // 2, 2, 4).mean((1, 3)); e = L.e.reshape(a // 2, 2, b // 2, 2).mean((1, 3)); gl = np.dstack([np.full(e.shape + (1,), v, np.float32) for v in (255, 200, 90)] + [e * 255]); gl[..., :3] *= e[..., None]
    return tuple(skia.Image.fromarray(np.ascontiguousarray(z.astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType) for z in (o, gl))
STARS_ = ((196, 92, 2.6, .1), (214, 60, 1.8, .4), (236, 27, 2.4, .7), (252, 38, 1.5, .2), (272, 62, 2.2, .55), (286, 96, 1.7, .9), (189, 140, 1.6, .3), (186, 176, 2.5, .8), (196, 212, 1.7, .6), (291, 148, 2.1, .15), (296, 190, 1.6, .45), (288, 222, 2.4, .75), (226, 78, 1.3, .35))
def face(c, who, x=0., y=0., zoom=1., tone=((( 0, 0, 0), 0.),) * 3, rim_=None, alpha=1., mend=0., **k):   # mend = the gold that closed his cracks, after the thousand years
    k = {**dict(lid=.45, look=0, mouth=0, power=0., brow=0.), **k}; k = tuple(sorted((a, round(b, 1) if a in ('lid', 'power', 'brow') else round(b)) for a, b in k.items())); im, gl = _pic(who, k); R = skia.Rect.MakeXYWH(X0, Y0, WW, HH); S_ = skia.SamplingOptions(skia.CubicResampler.Mitchell()); c.save(); c.scale(4, 4); c.translate(240 + x, 150 + y); c.scale(zoom, zoom); c.translate(-240, -150)
    if rim_: c.save(); c.translate(-1.1, -.8); c.drawImageRect(im, R, S_, skia.Paint(ColorFilter=skia.ColorFilters.Blend(C4(rim_), skia.BlendMode.kSrcIn), Alphaf=alpha)); c.restore()
    c.saveLayer(None, skia.Paint(Alphaf=float(alpha))); c.drawImageRect(im, R, S_, skia.Paint()); AN.wash(c, tone, (0, 40), (0, 270)); c.drawImageRect(gl, R, S_, skia.Paint(BlendMode=skia.BlendMode.kPlus, Alphaf=.55, ImageFilter=skia.ImageFilters.Blur(3, 3))); p = AN.Pen(c, -1, .3)
    if who == 'dain':   # the night is in his hair: he is the piece of sky nobody looks at
        for x, y, r, h in STARS_: g = r * (.55 + .45 * np.sin(HE.CLOCK[0] * (1 + 2 * h) + 9 * h)); p.glow(x, y, 3.4 * r, (150, 190, 255), .5); p.fill(p.path([(x + np.cos(np.radians(a)) * (g if a % 90 == 0 else g * .26), y + np.sin(np.radians(a)) * (g if a % 90 == 0 else g * .26)) for a in range(0, 360, 45)]), (236, 244, 255))
    if mend:   # the crack stops for the eye
        for L_ in (((200, 108), (206, 114), (204, 121), (209, 128)), ((206, 114), (212, 111)), ((210, 150), (216, 158), (213, 168), (221, 179), (219, 191)), ((216, 158), (224, 160), (228, 167)), ((213, 168), (206, 173), (208, 181))): q = p.path(L_, 0, False); FX.plus(p, p.tube(L_, [1.6] * len(L_)), (255, 170, 50), .55 * mend, 2.6); p.stroke(q, 2., (80, 30, 14), 1, 0); p.stroke(q, 1.25, (246, 180, 62), 1, 0); p.stroke(q, .5, (255, 244, 180), 1, 0)
    c.restore(); c.restore()
DIM = lambda a, b, col=(6, 8, 26): ((col, a), (col, (a + b) / 2), (col, b))
# ---- the hall of the Demon King
def hall(c, V, T, a=1., blur=0.):
    with big(c) as p:
        grad(c, (-60, -60, 540, 270), ('05050f', '0c0c26', '1c1840', '2c2250'), [0, .4, .75, 1]); hz = V.at((0, 0), 1e6)[1]; s = V.s; cx = V.cx; st = lambda k: tuple(hx(z) for z in k.split())
        for k, w, par, C_ in ((.62, 62, .35, st('0a0a20 14143a 1e1c4c 3a3474')), (1., 104, .7, st('07071a 141338 282455 5a4c92'))):
            Y = hz + 5 + 9 * (k > .8); o = cx * s * par
            for i in range(-6, 7):
                x = 240 + i * w * s * .8 - o + (0 if k > .8 else 20); r = 13 * k * s
                if k < .8 and i % 2 == 0: x_ = x + w * .4 * s; q = p.path([(x_ - 13 * s, -10), (x_ + 13 * s, -10), (x_ + 12 * s, 62 * s), (x_ + 5 * s, 54 * s), (x_ + 1, 74 * s), (x_ - 6 * s, 56 * s), (x_ - 12 * s, 66 * s)]); p.part(q, st('10061a 3a0f28 641a38 9c3048'), 4, .5, .8); p.stroke([(x_ - 6 * s, 20 * s), (x_, 34 * s), (x_ + 6 * s, 20 * s)], 1.2, (190, 120, 60), .7, 0); p.stroke([(x_, 14 * s), (x_, 44 * s)], 1.2, (190, 120, 60), .7, 0)
                col = p.part(p.path([(x - r, -20), (x + r, -20), (x + r * .94, Y), (x - r * .94, Y)]), C_, r * .9, .8, .8); p.clip(col); [p.stroke([(x + r * e, -20), (x + r * e * .95, Y)], .9, C_[0], .8, 0) for e in (-.5, 0, .5)]; [p.stroke([(x - r, z), (x + r * .2, z + 1.5 * (-1) ** int(z)), (x + r, z)], .8, C_[0], .7, 0) for z in range(int(18 + 11 * (i % 3)), int(Y), 46)]; grad(c, (x - r, Y - 90, x + r, Y), ('ffb040', 'ffb040'), None, .0); FX.plus(p, p.path([(x - r, Y), (x + r, Y), (x + r, Y - 70), (x - r, Y - 50)]), (255, 150, 50), .16 * a * k, 14); c.restore(); p.part(p.path([(x - r * 1.5, Y + 3), (x - r * 1.35, Y - 6 * k * s), (x + r * 1.35, Y - 6 * k * s), (x + r * 1.5, Y + 3)]), C_, 3, .7, .8)
                q = p.path([(x + r, 34 * s * k), (x + w * s * .22, 8 * s * k), (x + w * s * .4, 2 * s * k), (x + w * s * .4, -20), (x + r, -20)], 0); p.fill(q, C_[1])
            k < .8 and (beam(p, [(300 - o, -20), (380 - o, -20), (250 - o, hz + 10), (120 - o, hz + 10)], (90, 120, 255), .13, 10), beam(p, [(420 - o, -20), (450 - o, -20), (330 - o, hz + 10), (270 - o, hz + 10)], (90, 120, 255), .10, 8))
        grad(c, (-60, hz + 5, 540, 340), ('1a1636', '2a2250', '16122c'), [0, .4, 1.]); X, Y = V.at((4, 0)); p.glow(X, Y, 190 * s, (255, 150, 50), .38 * a)
        for i in range(-14, 15): p.stroke([(240 + (i * 26 - cx * .5) * s * .5, hz + 6), (240 + (i * 26 - cx) * s * 1.9, 300)], .7, (8, 6, 22), .8, 0)
        for z in (0, .07, .17, .31, .5, .75): p.stroke([(-60, hz + 6 + 130 * z), (540, hz + 6 + 130 * z)], .7, (8, 6, 22), .8, 0)
# ---- the hole under the slab
STONE_ = tuple(hx(z) for z in '05070f 0c1220 182238 34486a'.split())
def blocks(p, x0, y0, x1, y1, w=46, h=24, seed=1, li=1., cols=STONE_):   # old masonry
    j = np.random.default_rng(seed); p.c.save(); p.c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); p.c.drawColor(C4(cols[0]))
    for r, y in enumerate(np.arange(y0, y1, h)):
        for x in np.arange(x0 - w * (r % 2) * .5, x1, w):
            e = j.uniform(-1.6, 1.6, 8); v = j.uniform(.8, 1.2) * li; q = p.path([(x + 1.4 + e[0], y + 1.2), (x + w - 1.6 + e[1], y + 1 + e[2] * .4), (x + w - 1.2, y + h - 1.4 + e[3] * .4), (x + 1.2 + e[4], y + h - 1.2)]); p.part(q, (cols[0],) + tuple(tuple(min(255, k * v) for k in c_) for c_ in cols[1:]), 2.6, .7, .3)
            [p.dot(x + 6 + (w - 12) * a, y + 5 + (h - 9) * b, .5 + c_, cols[0], .7) for a, b, c_ in j.uniform(0, 1, (3, 3))]; e[5] > .7 and p.stroke([(x + w * .3, y + 1), (x + w * .42, y + h * .4), (x + w * .36, y + h * .7)], .8, cols[0], 1, 0); e[6] > .5 and p.fill(p.path([(x + 3, y + 1.4), (x + 20, y + 1.4), (x + 15, y + 4.5), (x + 11, y + 3), (x + 7, y + 6)]), (34, 66, 56), .8)
    p.c.restore()
# ---- the temple yard, a thousand years on
SNOW = tuple(hx(z) for z in '20386a 6f93cc c4dcf6 ffffff'.split()); FLK = np.random.default_rng(71).uniform(0, 1, (190, 4))
def flakes(p, T, cam=0., wind=8., lift_=0.):
    for i, (a, b, k, f) in enumerate(FLK): n = 0 if i < 100 else 1 if i < 165 else 2; x = (a * 580 - cam * (.5, 1.2, 2.2)[n] - T * wind * (1, 1.6, 3)[n] * (.5 + k) + (2, 4, 8)[n] * np.sin(T * 1.3 * (.5 + k) + 6 * f)) % 580 - 50; y = (b * 310 + T * (20, 38, 80)[n] * (.5 + k) * (1 - 1.5 * lift_)) % 310 - 20; r = (.6, 1.1, 3.6)[n] * (.7 + .6 * f); p.dot(x, y, r, (232, 242, 255), (.75, .9, .28)[n]) if n < 2 else p.c.drawCircle(float(x), float(y), float(r), skia.Paint(AntiAlias=True, Color=C4((220, 234, 255), .5), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.6)))
def yard(c, V, T, li=1.):
    with big(c) as p:
        hz = V.at((0, 0), 1e6)[1]; s = V.s; z = max(1., s / 1.3) * 1.02; cx = V.cx; j = np.random.default_rng(5); grad(c, (-60, -60, 540, hz + 4), ('060a24', '0e1c4c', '24427c', '4a74a8'), [0, .35, .75, 1]); mx, my = 52 - cx * .06, 34
        [p.dot(600 * a - 50 - cx * .04, 120 * b, .35 + .7 * k, (255, 255, 255), .35 + .6 * abs(np.sin(T * (1 + 2 * k) + 9 * a))) for a, b, k in j.uniform(0, 1, (70, 3))]; p.glow(mx, my, 120, (120, 160, 255), .5); p.dot(mx, my, 20, (250, 250, 236)); [p.dot(mx + x, my + y, r, (214, 220, 226), .8) for x, y, r in ((-6, -4, 4), (7, 5, 5), (3, -9, 2.4), (-5, 9, 2.6))]
        for i, (a, b, k) in enumerate(j.uniform(0, 1, (5, 3))): X = (a * 640 + 3 * T - cx * .07) % 640 - 80; Y = 26 + 62 * b; w = 50 + 40 * k; q = p.path([(X - w, Y + 4), (X - w * .5, Y - 1), (X - w * .2, Y - 6), (X + w * .2, Y - 3), (X + w * .6, Y - 5), (X + w, Y + 4), (X + w * .3, Y + 6), (X - w * .4, Y + 6)], 1); p.fill(q, (70, 96, 160), .5); p.clip(q); p.fill(moved_(q, 0, 4), (34, 52, 108), .55); c.restore()
        for w, h, par, col in ((70, 60, .10, '1a3060'), (46, 44, .2, '122450')):   # firs on the hill
            for i in range(-2, 13):
                x = i * w * .8 - (cx * s * par) % (w * .8); h_ = h * (.7 + .5 * ((i * 7) % 5) / 5) * z; [p.fill(p.path([(x - (6 + 7 * n) * z, hz - h_ * .2 * (3 - n) - h_ * .2 + 5), (x, hz - h_ * .2 * (3 - n) - h_ * .62 + 4), (x + (6 + 7 * n) * z, hz - h_ * .2 * (3 - n) - h_ * .2 + 5)]), hx(col)) for n in range(4)]
        X_ = lambda u: 240 + (u - cx * .55) * z; Y_ = lambda h: hz + 3 - h * z; W_ = tuple(hx(q) for q in '160a18 3c1420 7c2230 c4483c'.split()); D_ = tuple(hx(q) for q in '0a0e22 18244a 2a3c70 5a7ab4'.split()); TI = tuple(hx(q) for q in '081420 12303c 1f4c56 4a8a8c'.split()); U0, U1 = -520, 620; q4 = lambda a, b, h0, h1: p.path([(X_(a), Y_(h0)), (X_(b), Y_(h0)), (X_(b), Y_(h1)), (X_(a), Y_(h1))])
        p.fill(q4(U0, U1, 0, 92), (22, 16, 38)); fl = lambda i: 1 - .06 * (np.sin(T * 11 + i * 5) > .8)
        for i, u in enumerate(range(U0 + 10, U1, 62)):   # windows of paper, light behind them, sometimes a shadow
            if not -80 < X_(u + 30) < 560: continue
            f = fl(i); a, b = u + 9, u + 53; g = q4(a, b, 16, 68); p.stroke(g, 2.4 * z, W_[0]); c.drawPath(g, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(X_(u + 31)), float(Y_(40))), 40. * z, [C4(tuple(v * f for v in k)) for k in ((255, 226, 140), (250, 160, 64), (196, 84, 40))], [0, .55, 1]))); [p.stroke([(X_(a + 44 * k / 6), Y_(16)), (X_(a + 44 * k / 6), Y_(68))], .9 * z, W_[0], 1, 0) for k in range(1, 6)]; [p.stroke([(X_(a), Y_(16 + 52 * k / 6)), (X_(b), Y_(16 + 52 * k / 6))], .9 * z, W_[0], 1, 0) for k in range(1, 6)]; p.stroke([(X_(u + 31), Y_(16)), (X_(u + 31), Y_(68))], 2.2 * z, W_[0], 1, 0); p.part(q4(a, b, 10, 15), W_, 1.4 * z, .6)
            p.glow(X_(u + 31), Y_(42), 54 * z, (255, 150, 60), .24 * f)
        for i, u in enumerate(range(U0, U1, 62)): X = X_(u + 5); -40 < X < 520 and (p.part(p.path([(X - 5 * z, Y_(4)), (X - 4.6 * z, Y_(80)), (X + 4.6 * z, Y_(80)), (X + 5 * z, Y_(4))]), W_, 3.4 * z, 1. * z, .9), p.part(p.path([(X - 7 * z, Y_(0)), (X - 6.4 * z, Y_(7)), (X + 6.4 * z, Y_(7)), (X + 7 * z, Y_(0))]), D_, 2 * z, .8), p.part(p.path([(X - 11 * z, Y_(86)), (X - 6 * z, Y_(78)), (X + 6 * z, Y_(78)), (X + 11 * z, Y_(86))]), 'gold', 2 * z, .8, .8))
        p.part(q4(U0, U1, 82, 91), W_, 3 * z, 1); [p.fill(p.path([(X_(u), Y_(86.5) - 2.6 * z), (X_(u) + 3 * z, Y_(86.5)), (X_(u), Y_(86.5) + 2.6 * z), (X_(u) - 3 * z, Y_(86.5))]), M['gold'][1 + (i % 2)]) for i, u in enumerate(range(U0, U1, 15)) if -10 < X_(u) < 490]
        ro = p.path([(X_(U0 - 60), Y_(80)), (X_(U0 - 20), Y_(128)), (X_(U1 + 20), Y_(128)), (X_(U1 + 60), Y_(80)), (X_(U1), Y_(88)), (X_(U0), Y_(88))]); p.part(ro, TI, 5 * z, 1); p.clip(ro)
        for i, u in enumerate(range(U0 - 60, U1 + 60, 9)): X = X_(u); -40 < X < 520 and (p.stroke([(X, Y_(84)), (X, Y_(130))], 3. * z, TI[2 + (i % 2) * 0], 1, 0), p.stroke([(X + 2.6 * z, Y_(84)), (X + 2.6 * z, Y_(130))], 1.4 * z, TI[0], .9, 0), p.stroke([(X - .8 * z, Y_(84)), (X - .8 * z, Y_(130))], .6 * z, TI[3], .8, 0), p.dot(X, Y_(86.4), 2.4 * z, TI[3]), p.dot(X, Y_(86.4), 1.4 * z, TI[1]))
        [p.stroke([(X_(U0 - 60), Y_(h)), (X_(U1 + 60), Y_(h))], .7 * z, TI[0], .6, 0) for h in range(96, 128, 9)]; j = np.random.default_rng(8)
        for a, b, k in j.uniform(0, 1, (34, 3)): X = X_(U0 + (U1 - U0) * a); Y = Y_(99 + 27 * b); w = (16 + 30 * k) * z; -80 < X < 560 and p.part(p.path([(X - w, Y + 3 * z), (X - w * .5, Y - 3 * z), (X + w * .3, Y - 4 * z), (X + w, Y + 1 * z), (X + w * .5, Y + 5 * z), (X + w * .1, Y + 3 * z), (X - w * .4, Y + 6 * z)], 1), SNOW, 2.4 * z, .8, 0)   # snow that has not slid off yet
        c.restore(); p.part(q4(U0 - 20, U1 + 20, 126, 133), TI, 3 * z, 1.); top = [(X_(U0 - 60 + 24 * i), Y_(89 + 1.6 * np.sin(i * 1.7))) for i in range(54)]; p.stroke(top, 3.4 * z, SNOW[1]); p.stroke([(x, y - .9 * z) for x, y in top], 2.2 * z, SNOW[3]); [p.fill(p.path([(X_(u) - 1.1 * z, Y_(87)), (X_(u) + 1.1 * z, Y_(87)), (X_(u), Y_(87) + (4 + 6 * k) * z)]), (214, 234, 255), .95) for u, k in zip(U0 + (U1 - U0) * j.uniform(0, 1, 90), j.uniform(0, 1, 90)) if -10 < X_(u) < 490]
        for i, u in enumerate((-250, -95, 60, 215, 370)):   # lanterns under the eaves
            X, Y = X_(u + 36), Y_(70); a_ = 2.6 * np.sin(T * 1.4 + i); X += a_ * .5; p.stroke([(X - a_ * .5, Y_(82)), (X, Y - 7 * z)], .7, W_[0]); p.glow(X, Y, 40 * z, (255, 120, 50), .5 * fl(i)); p.part(p.path([(X - 5.5 * z, Y + 5 * z), (X - 7 * z, Y), (X - 5.5 * z, Y - 6 * z), (X + 5.5 * z, Y - 6 * z), (X + 7 * z, Y), (X + 5.5 * z, Y + 5 * z)], 1), ((70, 14, 20), (200, 50, 36), (255, 130, 60), (255, 226, 150)), 2.4 * z, 1.4 * z); [p.stroke([(X + e * z, Y - 6 * z), (X + e * 1.3 * z, Y), (X + e * z, Y + 5 * z)], .4, (110, 26, 26)) for e in (-3, 0, 3)]; p.stroke([(X, Y + 6 * z), (X - a_ * .4, Y + 13 * z)], .9, M['red'][1])
        for h0, h1, e in ((-3, 3, 0), (-9, -3, 9)): p.part(q4(U0 - e, U1 + e, h0, h1), D_, 2.4 * z, 1); p.stroke([(X_(U0), Y_(h1)), (X_(U1), Y_(h1))], 1.8 * z, SNOW[2], 1, 0)
        g0 = Y_(-9); grad(c, (-60, g0, 540, 340), ('5f86c0', '86aede', '5c80bc', '2c4680'), [0, .16, .6, 1.]); [beam(p, [(X_(u + 12), g0), (X_(u + 50), g0), (X_(u + 50) + (X_(u + 31) - 240) * .35 + 14, g0 + 40 * z), (X_(u + 12) + (X_(u + 31) - 240) * .35 - 14, g0 + 40 * z)], (255, 170, 90), .20 * fl(i), 5) for i, u in enumerate(range(U0 + 10, U1, 62)) if -120 < X_(u + 30) < 600]
        for a, b, k, f in np.random.default_rng(17).uniform(0, 1, (64, 4)):   # drifts and hollows
            zz = -120 + 460 * b; x = a * 1100; x += 1100 * round((cx - x) / 1100); X, Y = V.at((x, 0), zz); k_ = s * kz(zz); w = (18 + 44 * k) * k_
            if -90 < X < 570 and Y > g0 + 2: p.fill(p.path([(X - w, Y), (X - w * .3, Y - 2.6 * k_), (X + w * .5, Y - 2 * k_), (X + w, Y + .6), (X + w * .2, Y + 1.6 * k_)], 1), SNOW[2] if f > .45 else (64, 96, 160), .75 if f > .45 else .5)
        for i in range(26): zz = 26 + 10 * np.sin(i * 1.1) + 5 * (i % 2); X, Y = V.at((-300 + 26 * i, 0), zz); k_ = s * kz(zz); -20 < X < 500 and (p.dot(X, Y, 4 * k_, (52, 82, 146), .8, 1.5 * k_), p.stroke([(X - 3.4 * k_, Y + 1.5 * k_), (X + 3.4 * k_, Y + 1.5 * k_)], .5, SNOW[3], .8))   # somebody swept here every day
        [p.dot(x * 480, g0 + 4 + (268 - g0) * y, .55, (255, 255, 255), max(0, np.sin(T * 3 + 40 * k))) for x, y, k in np.random.default_rng(3).uniform(0, 1, (40, 3))]
moved_ = AN.moved
COLD = ((36, 58, 110), (98, 138, 196), (176, 206, 240), (244, 250, 255))   # dust of snow
NAV = ('24407c', '122254', '080e28', '04060f')
def rays(c, T, x=240., y=130., a=1., col=(96, 140, 230)):   # a dark room full of speed
    with big(c) as p:
        rad(c, x, y, 320, NAV, [0, .3, .7, 1.]); j = np.random.default_rng(int(T * 24))
        for i, (q, u, v) in enumerate(j.uniform(0, 1, (int(70 * a), 3))): w = AN.A(360 * (i + .9 * q) / max(1, int(70 * a))); n = v2(-w[1], w[0]); b = v2(x, y) + w * (1.5, 1.) * (50 + 80 * u); e = v2(x, y) + w * 420; m = n * (2 + 9 * v); p.fill(p.path([b, e + m, e - m]), col if v < .8 else (214, 232, 255), (.16 + .3 * v) * min(1, a))
def gather(p, x, y, T, a, r0=130, col=((255, 240, 190), (150, 200, 255), (255, 206, 110)), seed=3):   # light runs in from everywhere, faster the closer it gets
    if a <= .02: return
    for i, (h, w, z) in enumerate(np.random.default_rng(seed).uniform(0, 1, (int(60 * min(a, 1.4)), 3))): u = (T * (1.1 + .8 * z) + h) % 1; r = r0 * (1 - u) ** .8 * (.5 + z); an = w * 6.283 + 1.1 * (1 - u); d = v2(np.cos(an) * 1.3, np.sin(an)); an2 = an + .10; d2 = v2(np.cos(an2) * 1.3, np.sin(an2)); q = p.tube([v2(x, y) + d * r, v2(x, y) + (d + d2) / 2 * (r + 4 + 11 * u), v2(x, y) + d2 * (r + 7 + 24 * u)], (.35 + .9 * u, .3 + .5 * u, .05)); FX.plus(p, q, col[i % 3], .8, 1.2); p.fill(q, tuple(min(255, k + 40) for k in col[i % 3]))
    p.glow(x, y, 26 + 50 * a, col[0], .8 * a); p.glow(x, y, 9 + 12 * a, (255, 255, 255), .9 * a)
def trail(p, P, w, cols=FX.LIGHT):   # a line of light behind something fast; P from the newest point back
    if len(P) < 3: return
    n = len(P); R = lambda k: [w * k * (1 - i / (n - 1)) ** .8 + .05 for i in range(n)]; P = [v2(*q) + (0, 1e-3 * i) for i, q in enumerate(P)]; FX.plus(p, p.tube(P, R(1.6)), cols[0], .6, w * .8); p.fill(p.tube(P, R(1.)), cols[1]); p.fill(p.tube(P, R(.62)), cols[2]); p.fill(p.tube(P, R(.32)), cols[3])
def bokeh(p, T, cam=0., col=(255, 210, 150), n=26, a=.5):   # what floats between us and them
    for x, y, k, f in np.random.default_rng(91).uniform(0, 1, (n, 4)): X = (x * 560 - cam * (1 + k) + 9 * T * (1 + k) + 8 * np.sin(T + 7 * f)) % 560 - 40; Y = (y * 300 - 7 * T * (.4 + k) + 5 * np.sin(1.3 * T + 9 * f)) % 300 - 15; r = .5 + 3.4 * k ** 5; p.dot(X, Y, r, col, a * (.9 if r < 1 else .25) * (.6 + .4 * np.sin(2 * T + 20 * f)))
def shafts(p, x, y, T, a=.10, col=(255, 200, 130)):   # the low sun through the dust
    for i, (an, w) in enumerate(((-8, 5), (6, 8), (19, 4), (31, 9), (-22, 6))): d = v2(np.cos(np.radians(an + 1.2 * np.sin(T * .5 + i))), np.sin(np.radians(an + 1.2 * np.sin(T * .5 + i)))); n = v2(-d[1], d[0]); beam(p, [v2(x, y) + n * 3, v2(x, y) + d * 520 + n * w * 5, v2(x, y) + d * 520 - n * w * 5, v2(x, y) - n * 3], col, a * (.7 + .3 * np.sin(T * .9 + 2 * i)), 5)
def near(c, V, T, col=(38, 14, 42), at=(-236, 236)):   # rocks and grass close to the lens, out of focus
    with soft(c, 7), big(c) as p:
        for e in at:
            X = 240 + e + (0 if abs(e) > 230 else 0) - (V.cx * .0); j = np.random.default_rng(int(abs(e)) + (e > 0)); p.fill(p.path([(X - 90, 290), (X - 70, 246), (X - 38, 232), (X - 6, 226), (X + 26, 236), (X + 62, 248), (X + 90, 290)]), col); [p.stroke([(X + a, 240), (X + a + 4 + 3 * np.sin(T * 2 + a), 222 - 10 * b), (X + a + 12 + 6 * np.sin(T * 2 + a), 206 - 16 * b)], 2.6, col) for a, b in zip(j.uniform(-60, 60, 12), j.uniform(0, 1, 12))]
F_ = lru_cache(None)(lambda n: skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', n)))
def text(c, s, font, size, x, y, fill=(255, 255, 255), line=(10, 6, 20), lw=0., grad_=None, a=1., mid=True, track=0.):   # full HD pixels
    f = skia.Font(F_(font), size); f.setEdging(skia.Font.Edging.kAntiAlias); W_ = [f.measureText(q) + track for q in s]; w = sum(W_) - track; X = x - w / 2 if mid else x
    for st in ((1, 0) if lw else (0,)):
        X_ = X
        for q, d in zip(s, W_): c.drawTextBlob(skia.TextBlob.MakeFromString(q, f), X_, y, skia.Paint(AntiAlias=True, Color=C4(line if st else fill, a), Style=skia.Paint.kStroke_Style if st else skia.Paint.kFill_Style, StrokeWidth=lw, StrokeJoin=skia.Paint.kRound_Join, Shader=skia.GradientShader.MakeLinear([(0, y - size * .75), (0, y)], [C4(z, a) for z in grad_]) if grad_ and not st else None)) if q != ' ' else 0; X_ += d
    return w
