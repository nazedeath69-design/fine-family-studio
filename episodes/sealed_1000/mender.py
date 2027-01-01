# Part 4, the quiet half: the yard and the cup, the golem before the golem fight, "a lot of dust", soup, gold on a cup. Shots of part4_anime.py.
import fame
from temple import *
AT4 = lambda n: sys.modules['part4_anime' if 'part4_anime' in sys.modules else '__main__'].st4(n)
at_ = lambda i, n: AT[i] - AT4(n)   # when line i starts inside shot n
BX, RX, DX_ = 70., 62., -14.   # the step, Runa on it, Dain in front of her
mug = lambda x, y, **k: lambda p, *a: KI.cup(p, x, y, .95, **k)
def steam(p, x, y, T, k=1., n=3):
    for i in range(n): u = (T * .45 + i / n) % 1; p.stroke(p.path([(x + (4 * (i - 1) + 1.8 * np.sin(v * 4 + T * 2 + i)) * k, y - (6 + 26 * u - 13 * v) * k) for v in np.linspace(0, 1, 6)], 1, False), 1.3 * k, (255, 255, 255), .4 * np.sin(np.pi * u))
def dainp(T, base={}, **k): return dict(P(), **{**base, **dict(prop=None, wind=.16, cuff=1, mood='calm', blink=blink(T, 4)), **k})
def seat(c, V, T, tone, d=-1, x=RX, **k): step(c, V, x - 8 * d * -1 if d < 0 else x - 8); who(c, V, 'runa', x, d, dict(SIT, **{**dict(wind=.05), **k.pop('p', {})}), T, 0, tone, .3, **k)
# ---- the yard
def come(c, u, q, T):   # snow, one footprint after another, and somebody who does not look up
    V = View(-10 + 34 * ease(u), 8, 1.02 + .16 * ease(u)); YARD['day'](c, V, T); seat(c, V, T, WINTER, p=dict(mood='focus', look=(.5, -1), head=12), hold=lambda p, *a: bowl(p, 18, 39, .8, 'jade', 1, .55))
    x = -150 + 26 * q; man(c, V, 'kaen', x, 1, dict({**dainp(T), **ST.walk(q * 26 / 25., 'kaen')}, prop=None, wind=.3, mood='sad', look=(.6, -.3)), T, 0, WINTER); snow(c, V, T)
def gold_(c, u, q, T):   # close: gold runs into the crack of a bowl
    V = View(20, 0, 2.2); k = ease(q / 2.7)
    with soft(c, 12): YARD['day'](c, V, T)
    X, Y, z = 236, 224 - 3 * u, 13.4 + .5 * u; tip = [v2(X, Y) + v2(*o) * (z, -z) for o in CR_[2]]; n = np.clip(k * 1.02, 0, .999) * 3; i = int(n); b = tip[i] * (1 - n + i) + tip[i + 1] * (n - i)
    c.save(); c.scale(4, 4); c.translate(X, Y); c.scale(1, -1); bowl(AN.Pen(c, -1, .8), 0, 0, z, 'jade', 1, .5); p = AN.Pen(c, -1, .8); L = [v2(*o) * z for o in CR_[2]]; pts = L[:i + 1] + [L[i] * (1 - n + i) + L[i + 1] * (n - i)]; p.stroke(pts, 1.25 * z, (96, 54, 12), 1, 0); p.stroke(pts, .8 * z, (255, 206, 84), 1, 0)
    sk = SR.WHO3['runa'][0]; F = lambda P_, r: p.part(p.tube(P_, r), sk, 3, 1.); F([(-190, -78), (-120, -40), (-86, 6)], (34, 28, 20)); [F([(-96 - 3 * j, 4 - 17 * j), (-78, 6 - 16 * j), (-60 + 3 * j, 2 - 15 * j)], (9, 9, 7.6)) for j in (3, 2, 1, 0)]; F([(-100, 20), (-88, 52), (-72, 70)], (11, 10, 8)); [p.dot(-59 + 3 * j, 2 - 15 * j, 5.4, (255, 206, 84)) for j in (0, 1)]
    t = v2(b[0] - X, Y - b[1]); D = v2(.62, .78); w = 1.4 * np.sin(q * 9); p.part(p.tube([t + D * 24, t + D * 110 + (0, w)], (3.4, 4.)), 'red', 1.6, .6); p.part(p.path([t, t + D * 12 + (-6, 4.6), t + D * 26 + (-3, 2), t + D * 26 + (3, -2), t + D * 12 + (6, -4.6)], 1), 'gold', 2, .7)
    h = t + D * 74; F([h + (330, -150), h + (90, -20), h + (18, 2)], (44, 30, 20)); [F([h + (24, 12 - 13 * j), h + (4, 14 - 13 * j), h + (-9, 8 - 13 * j)], (8.4, 8.4, 7)) for j in range(3)]; p.dot(*(h + (-10, 8)), 4.6, (255, 206, 84)); c.restore()
    with big(c) as p: p.glow(*b, 46, (255, 214, 110), .7); FX.sparks(p, *b, 34, (q * 1.3) % 1, 7, int(q * 1.3), cols=FX.STAR)
    snow(c, V, T)
def same(c, u, q, T):   # he has the same lines on his own face
    V = View(60, 0, 2.2)
    with soft(c, 10): YARD['day'](c, V, T)
    k = ease((q - .7) / .7); face(c, 'dain', 4, 6, 1.04 + .04 * u, DIM(.10, .20, (30, 40, 100)), (240, 248, 255), mend=1., lid=.62 if q < .7 else .95, look=-5 if q < 1.5 else -3, mouth=0, brow=.2 + 1. * k)
    with big(c) as p: X, Y = (216 - 240) * 1.04 + 244, 160; a = np.exp(-((q - 1.1) / .34) ** 2); p.glow(X, Y, 60, (255, 214, 110), .6 * a); a > .2 and FX.sparks(p, X, Y, 40, np.clip((q - .7) / .9, 0, 1), 9, 3, cols=FX.STAR)
    snow(c, V, T)
def pair(c, V, T, rp, dp, hold=None, snow_=1, x=DX_): YARD['day'](c, V, T); seat(c, V, T, WINTER, p=rp, hold=hold); man(c, V, 'kaen', x, 1, dainp(T, **dp), T, 0, WINTER); snow_ and snow(c, V, T)
def closed(c, u, q, T):   # RUNA: We're closed. Unless you broke something. / DAIN: This.
    a, b = at_(51, 'm_closed'), at_(52, 'm_closed'); up = q > a + d_(51) * .45; g = ease((q - b + .7) / .5); V = aim(24, 48, 2.15 + .15 * u, 150)
    pair(c, V, T, dict(mood='talk' if lev(51, T) > .2 else 'smile' if up else 'focus', look=(.8, .4) if up else (.5, -1), head=0 if up else 12), dict(look=(.8, -.5), mood='talk' if lev(52, T) > .2 else 'sad' if g > .3 else 'calm', nh=(lerp(9, 24, g), lerp(40, 46, g)), fh=(lerp(5, 22, g), lerp(38, 45, g)), under=mug(27, 45, tea=0, crack=1) if g > .4 else None, lean=3 * g), hold=lambda p, *a: bowl(p, 18, 39, .8, 'jade', 1, 1))
def drank(c, u, q, T):   # RUNA: Who drank from this? / DAIN: A friend.
    b = at_(54, 'm_drank'); V = aim(RX - 6, 58, 3.9 + .2 * u, 150) if q < b - .7 else aim(DX_ + 15, 62, 3.4 + .2 * u, 150); g = ease(q / .45)   # two close pictures: her with the cup, then him
    pair(c, V, T, dict(mood='talk' if lev(53, T) > .2 else 'calm' if q < .5 else 'sad', look=(.6, -1) if q < b - .7 else (.8, .6), head=10 if q < b - .7 else 0, nh=(18, 44 + 1.4 * np.sin(q * 2)), fh=(20, 43)), dict(look=(.7, -1), mood='talk' if lev(54, T) > .2 else 'sad', head=8, nh=(lerp(24, 9, g), lerp(46, 40, g)), fh=(lerp(22, 5, g), lerp(45, 38, g))), hold=mug(20, 43.6, tea=0, crack=1))
def well(c, u, q, T):   # RUNA: Then I'll do it well. Can you sweep?
    a = at_(55, 'm_well'); m = a + d_(55) * .58; k = ease((q - m) / .3); V = aim(24, 54, 2.6, 150)
    pair(c, V, T, dict(mood=('talk' if lev(55, T) > .2 else 'smile') if q < m else 'joy' if lev(55, T) > .15 else 'smug', look=(.8, .5), head=lerp(4, -5, k), nh=(18, 42), fh=(20, 41)), dict(look=(.7, 0), mood='calm'), hold=mug(20, 41.6, tea=0, crack=1))
def gift(c, u, q, T):   # RUNA: It came with the yard ... She holds out an old broom, he takes it
    g = ease((q - 1.5) / .4); V = aim(-6, 52, 2.0 + .16 * u, 150); YARD['day'](c, V, T); step(c, V, BX); t = lev(56, T); rp = dict(P(), mood='talk' if t > .2 else 'smile', look=(.8, .4), wind=.05)
    if g < .5: rp = later(rp, BRM(7), T, nh=(22, 58), fh=(16, 46), ang=80, cuff=0)
    who(c, V, 'runa', 4, -1, rp if g < .5 else dict(rp, prop=None, nh=(lerp(22, 9, ease((q - 1.75) / .5)), lerp(58, 40, ease((q - 1.75) / .5)))), T, 0, WINTER)
    h = ease((q - 1.9) / .5); dp = dainp(T, look=(.7, .3 if q < 2.6 else -1), mood='calm' if q < 3.2 else 'worry', lean=5 * ease((q - .9) / .5) * (1 - ease((q - 1.9) / .5)), nh=(lerp(9, 28, ease((q - .9) / .5)), lerp(40, 56, ease((q - .9) / .5)))); man(c, V, 'kaen', -46, 1, dp if g < .5 else later(dict(dp, nh=(lerp(28, 14, h), lerp(56, 50, h)), fh=(9, 38)), BRM(7), T, ang=lerp(99, 84, h)), T, 0, WINTER); snow(c, V, T)
def seven(c, u, q, T):   # close on the seals: one rule, seven
    V = View(20, 0, 2.2)
    with soft(c, 14): YARD['day'](c, V, T)
    OA.upright(c, 236, 290 + 50 * u, 3.3, lambda p, **k: (broom(p, **k), OA.grip_(p)), -8, t=T, seals=7, w=.3 + .3 * np.sin(T * 2)); snow(c, V, T)
def nobody(c, u, q, T):   # Nobody knows what it means. He does
    V = View(60, 0, 2.2); t = at_(56, 'm_nobody') + d_(56)
    with soft(c, 10): YARD['day'](c, V, T)
    face(c, 'dain', 4, 6, 1.03 + .03 * u, DIM(.10, .20, (30, 40, 100)), (240, 248, 255), mend=1., lid=.5 if q < .5 else .95, look=-5 if q < t + .1 else 5, mouth=0, brow=1. if q > .5 else .3); snow(c, V, T)
# ---- the golem
FL = -34.   # where Pim lies
turn_ = lambda q, t, l=.16: 88 * max(0, 1 - abs(q - t) / l) ** .8   # he shows us his front for a moment: nobody turns round between two pictures
def folk(c, V, T, q, t0, z=0.):   # Gao, his friends and Runa run for it
    for i, (w, x, v) in enumerate((('gao', 62, 150), ('tik', 112, 156), ('bo', 88, 140), ('tok', 30, 152))):
        r = max(0, q - t0 - .06 * i); X = x - v * r
        who(c, V, w, X, -1 if r > 0 else 1, dict(run_(r * v / 40 + i * .3), mood='fear' if i % 2 else 'shout', look=(.4, .5)) if r > 0 else dict(P(), mood='shock', look=(.8, .8)), T, z + (26, 44, 34, 56)[i], NIGHT_, .4)
def run_(f):   # arms and legs far apart, a moment in the air at every step
    s, k = np.sin(f * np.pi), np.cos(f * np.pi); return P(hip=(0, 43 + 3 * abs(s)), lean=19, nf=(-22 * k, max(0, 13 * s)), ff=(22 * k, max(0, -13 * s)), nh=(14 * k + 10, 50 + 6 * k), fh=(-14 * k + 10, 50 - 6 * k), wind=.8, prop=None)
def rise(c, u, q, T):   # the ground opens behind the sweeper
    a = ease((q - 1.0) / 1.); up = ease((q - 2.0) / .6); shake(3. * np.sin(np.pi * np.clip((q - .8) / 1.5, 0, 1)) + pulse(q, 2.6, 5.)); V = View(48 - 6 * u, 4, .98 + .05 * u); PL.yard(c, V, T)
    if a > .01: rock(c, V, T, .86, sink=250 * (1 - a) ** 1.3, near=(-86 + 20 * up, 80 + 146 * up), far=(66, 66), lean=2 - 9 * up, eye=1. * (q > 1.6))
    with big(c) as p: q > 1.6 and p.glow(*V.at((GX - 22, 208 - 250 * (1 - a) ** 1.3)), 46, (255, 80, 44), .7); [FX.puffs(p, *V.at((172, 2)), (110 + 14 * i) * V.s, (q - 1. - .3 * i) / .8, 26, 7 + i, 0, .2, COLD, size=.08, flat=.16) for i in range(4)]; q > 1.3 and FX.chunks(p, V, 172, 20, q - 1.3, 14, 5, 1.2, 6, ((20, 28, 60), (70, 90, 140), (190, 214, 250)))
    folk(c, V, T, q, 1.75); s = RE.sweeping(q, T, 1.2); f = q > 1.4; man(c, V, 'kaen', -16, 1 if f else -1, later(dict(P(), **s, yaw=turn_(q, 1.4)), BRM(7), T, mood='calm' if q < 1. else 'worry' if not f else 'grim', look=(.4, -.7) if q < 1. else (.8, .9)), T, 0, NIGHT_, .5)
    who(c, V, 'pim', 126 - 58 * max(0, q - 2.2), 1 if q < 2.15 else -1, dict(P(), mood='calm' if q < 1.1 else 'fear', look=(.7, .9)) if q < 2.2 else dict(run_((q - 2.2) * 2.4), mood='fear'), T, 0, NIGHT_, .4); snow(c, V, T)
def fall(c, u, q, T):   # Pim falls. Over her a fist as big as a house
    k = ease((q - .28) / .34); up = ease((q - .9) / .8); shake(pulse(q, .60, 3.5) + 1.2 * up); V = aim(56, 92, 1.06 + .05 * u, 150); PL.yard(c, V, T); rock(c, V, T, .86, near=(-80, 200 + 16 * up), far=(66, 66), lean=-7 - 5 * up, eye=1.)
    with big(c) as p: X, Y = V.at((62, 0)); p.dot(X, Y + 3, 60 * V.s * up, (6, 8, 30), .5, 14)
    pose = run_(q * 2.4) if q < .28 else P(hip=(lerp(4, 0, k), lerp(44, 9, k)), lean=lerp(24, 62, k), nf=(-24, 2), ff=(-19, 1), nh=(26, lerp(40, 3, k)), fh=(21, lerp(44, 3, k)), prop=None, head=-38 * k); who(c, V, 'pim', 72 - 24 * ease(q / .5), -1, dict(pose, mood='fear' if q < .9 else 'cry', look=(.6, .4) if q < .9 else (-.6, 1)), T, 0, NIGHT_, .5)
    with big(c) as p: FX.puffs(p, *V.at((40, 1)), 30 * V.s, (q - .60) / .5, 9, 3, 0, .3, COLD, size=.2, flat=.3)
    man(c, V, 'kaen', -34, 1, later(dict(P(), nh=(14, 50), fh=(9, 38), ang=80, hip=(3 * up, 44 - 2 * up)), BRM(7), T, mood='shock', look=(.8, .4), wind=.4), T, 0, NIGHT_, .5); snow(c, V, T)
def choose(c, u, q, T):   # no trick is fast enough
    V = View(0, 0, 2.2)
    with soft(c, 12): PL.yard(c, V, T)
    e = q > .95; face(c, 'dain', 0, 4, 1.06 + .08 * u, DIM(.30, .55, (8, 10, 40)), (255, 110, 70) if not e else (190, 214, 255), mend=1., lid=.95 if not e else .6, look=5 if q < .5 else -4 if not e else 0, mouth=4 if not e else 5, brow=1. if not e else -1.3, power=.5 * ease((q - .95) / .3)); snow(c, V, T)
# ---- after it
def dust(c, u, q, T):   # he sweeps. He turns round. RUNA: That was a lot of dust
    a = at_(61, 'm_dust'); t = a - 1.5; f = q > t; V = aim(-16, 50, lerp(1.3, 1.62, ease(q / 3.)), 150); PL.yard(c, V, T)
    with big(c) as p: OA.RB.crater(p, V, 178, 9., 150, 5, 0, 0, 1., OA.RB.COLD_)
    who(c, V, 'pim', -88, 1, dict(P(), nh=(16, 40), fh=(13, 38), mood='shock' if q < t else 'smile', look=(.8, .2), wind=.1), T, 16, NIGHT_, .4)   # she is safe, and holds on to RUNA
    with world(c, V, 74, 10) as p: r = np.random.default_rng(5); [p.part(p.path([v2(x, y) + A(w + 60 * z) * (2.4 + 3.4 * z) * (1, .8) * m for w, m in zip(range(0, 360, 60), (1, .8, 1.1, .85, 1, .9))]), ((14, 18, 40), (52, 66, 104), (104, 124, 166), (206, 224, 250)), 3, .8) for x, y, z in sorted([((a_ - .5) * 100, 2 + 17 * b_ * (1 - abs(a_ - .5) * 2), d) for a_, b_, d in r.uniform(0, 1, (70, 3))], key=lambda o: -o[1])]
    who(c, V, 'runa', -62, 1, dict(P(), nh=(16, 54), fh=(18, 52), mood='shock' if q < a - .2 else 'talk' if lev(61, T) > .2 else 'worry' if q < a + d_(61) + .4 else 'smug', look=(.8, .5) if q < a - .6 else (.8, .1), wind=.12), T, 0, NIGHT_, .5, hold=lambda p, *z: bowl(p, 18, 52, .8, 'jade', 1, 1))
    s = RE.sweeping(q, T, t - .2); man(c, V, 'kaen', 22, 1 if not f else -1, later(dict(P(), **(s if not f else {}), yaw=turn_(q, t)), BRM(6), T, **({} if not f else dict(nh=(14, 50), fh=(9, 38), ang=lerp(-58, 80, ease((q - t) / .45)) if q < t + .45 else 80)), mood='calm' if not f else 'shock' if q < a else 'guilt', look=(.4, -.7) if not f else (.8, .2) if q < a + d_(61) else (-.8, .3)), T, 0, NIGHT_, .5)
    with big(c) as p: not f and [FX.puffs(p, *V.at((52 + 5 * i, 1)), 18 * V.s, ((q - .55 * i) % 1.12) / .6, 6, i, .5, .3, COLD, size=.2, flat=.3) for i in (0, 1)]
    snow(c, V, T)
def soup(c, u, q, T):   # hot food, the first in a thousand years
    V = aim(2, 46, 2.3 + .12 * u, 150); PL.yard(c, V, T); eat = ease((q - .9) / .45) * (1 - ease((q - 2.) / .4)); step(c, V, 0, 62); who(c, V, 'runa', 38, -1, dict(SIT, mood='smile', look=(.8, .3) if q > .8 else (.6, -.6), wind=.05), T, 0, NIGHT_, .3, hold=lambda p, *a: bowl(p, 18, 39, .8, 'clay_', 1, 1, soup=1))
    man(c, V, 'kaen', -36, 1, dainp(T, dict(SIT, nh=(15 - 3 * eat, 41 + 14 * eat), fh=(19 - 3 * eat, 40 + 14 * eat)), mood='calm' if q < 2.05 else 'shock' if q < 2.6 else 'sad', blink=1.3 < q < 1.95, look=(.6, -.8), head=6 - 14 * eat, under=lambda p, *a: bowl(p, 17 - 3 * eat, 39 + 12.5 * eat, .8, 'jade', 1, 1, rot=26 * eat, soup=1), wind=.05), T, 0, NIGHT_, .3)
    with big(c) as p: [steam(p, *V.at((x, 50 + y)), T, V.s * .8) for x, y in ((-18, 12 * eat), (20, 0))]
    snow(c, V, T)
def away(c, u, q, T):   # and he has to look away
    V = View(60, 0, 2.2)
    with soft(c, 10): PL.yard(c, V, T)
    t = q > .9; face(c, 'dain', 4 - 5 * ease((q - .9) / .4), 6 + 2 * ease((q - .9) / .4), 1.05 + .03 * u, DIM(.14, .34, (10, 12, 50)), (255, 180, 100), mend=1., lid=.8 if not t else .4, look=0 if not t else -7, mouth=0 if q < 1.4 else 4, brow=1.2); tear(c, 6, 1.05, (q - 1.5) / 1.5, 1)
    with big(c) as p: steam(p, 250, 292, T, 3.4)
def tell(c, u, q, T):   # RUNA: You don't have to tell me who you are. / DAIN: Good. / RUNA: But you're washing the bowl
    a, b = at_(63, 'm_tell'), at_(64, 'm_tell'); V = aim(2, 48, 2.45 + .15 * u, 150); PL.yard(c, V, T); step(c, V, 0, 62); g = ease((q - b - .3) / .35); g2 = ease((q - b - d_(64) - .1) / .35)
    who(c, V, 'runa', 38, -1, dict(SIT, mood='talk' if max(lev(62, T), lev(64, T) * (q < b + .5)) > .2 else 'joy' if q > b + .5 else 'smile', look=(.8, .3), wind=.05, nh=(17 + 9 * g, 40 + 5 * g), fh=(20 + 7 * g, 39 + 5 * g)), T, 0, NIGHT_, .3, hold=lambda p, *z: bowl(p, 18 + 9 * g, 39 + 5 * g, .8, 'clay_', 1, 1))
    man(c, V, 'kaen', -36, 1, dainp(T, SIT, mood='talk' if lev(63, T) > .2 else 'sad' if q < a - .3 else 'relief' if q < b else 'worry' if q < b + d_(64) else 'smile', look=(-.7, -.4) if q < a - .4 else (.7, .2 if q < b else -.3), head=6 if q < a else 0, wind=.05, under=lambda p, *z: bowl(p, 17, 39, .8, 'jade', 1, 1)), T, 0, NIGHT_, .3); snow(c, V, T)
# ---- the cup, whole
def whole(c, u, q, T):   # gold in the crack
    V = View(20, 0, 2.2)
    with soft(c, 12): YARD['dusk'](c, V, T)
    c.save(); c.scale(4, 4); c.translate(240, 246); c.scale(1, -1); p = AN.Pen(c, -1, .8); z = 19 + 1.2 * u; sk = SR.WHO3['runa'][0]; F = lambda P_, r: p.part(p.tube(P_, r), sk, 3, 1.)
    [F([(s * 220, -130), (s * 170, -74), (s * 118, -10)], (40, 34, 26)) for s in (-1, 1)]; [F([(s * 128, 40 - 24 * j), (s * 108, 60 - 25 * j), (s * 84, 58 - 24 * j)], (12, 12, 10)) for s in (-1, 1) for j in (0, 1, 2)]; KI.cup(p, 0, 0, z, 1, 1, 1); [F([(s * 116, 0), (s * 90, 44), (s * 62, 50)], (15, 13, 10.6)) for s in (-1, 1)]; [p.dot(s * 60, 51, 6.6, (255, 206, 84)) for s in (-1, 1)]; c.restore()
    with big(c) as p: k = np.clip((q - .5) / 1.1, 0, 1); L = [v2(240 + z * a, 246 - z * b) for a, b in ((1.4, 7.9), (.5, 6.4), (1.8, 4.8), (.8, 2.6), (1.4, .9))]; j = min(3, int(k * 4)); o = L[j] + (L[j + 1] - L[j]) * (k * 4 - j); 0 < k < 1 and (p.glow(*o, 50, (255, 224, 130), .9), FX.sparks(p, *o, 30, (q * 2) % 1, 6, int(q * 2), cols=FX.STAR)); steam(p, 240, 70, T, 2.4); bokeh(p, T, 0, (255, 200, 120), 26, .6)
scar_ = on_(lambda p, w, t: [p.stroke(L, wd, col, 1, 0) for L in ([(-2, -4.2), (-.9, -5.2), (-1.6, -6.3), (-.6, -7.3)], [(-.9, -5.2), (.3, -5.4)]) for wd, col in ((.9, (110, 60, 20)), (.55, (255, 206, 84)))])   # the gold in his cheek
def strong(c, u, q, T):   # RUNA: People hide where they were broken. I paint it gold. It's the strongest part. She touches the gold on his cheek
    a = at_(65, 'm_strong'); g = ease((q - a - d_(65) * .62) / .8); V = aim(-4, 62, 2.75 + .35 * ease(u), 146); YARD['dusk'](c, V, T); step(c, V, 0, 62)
    man(c, V, 'kaen', -30, 1, dainp(T, dict(SIT, nh=(17, 40), fh=(20, 39)), mood='calm' if g < .3 else 'shock' if g < .95 else 'sad', look=(.6, -1 if q < a + 1. else .3), head=8 * (1 - g), over=lambda *a: scar_(*a, None), under=mug(19, 39.6, tea=1, gold=1), wind=.05), T, 0, DUSK_, .3)
    h_ = (lerp(13, 39.5, g), lerp(35, 53.5, g))
    who(c, V, 'runa', 20, -1, dict(SIT, mood='talk' if lev(65, T) > .2 else 'smile', look=(.8, lerp(-.6, .5, ease((q - a - .6) / .4))), wind=.05, lean=6 + 9 * g, fh=h_, nh=(12, 34)), T, 0, DUSK_, .3, hold=lambda p, *a: g > .5 and fame.palm(p, v2(*h_) + (1.2, 1.6), AN.unit(v2(1., .75)), 1.15, 'skin'))
    with big(c) as p: bokeh(p, T, 0, (255, 200, 120), 26, .5)
def cheek(c, u, q, T):   # he lets her
    V = View(60, 0, 2.2)
    with soft(c, 10): YARD['dusk'](c, V, T)
    k = ease(q / .7); e = q > 1.3; z = 1.05 + .04 * u; face(c, 'dain', 4, 6, z, DIM(.12, .26, (30, 20, 70)), (255, 200, 130), mend=1., lid=1. if q < .55 else .7 if not e else .06, look=-5 if q < 1. else 0, mouth=0 if q < 2. else 3, brow=1.2 if not e else .5)
    with big(c) as p:   # her fingers, gold on the tips, along the line
        o = v2(lerp(120, 215, k), lerp(262, 172, k) + 9 * ease((q - .8) / 1.)); sk = SR.WHO3['runa'][0]; F = lambda P_, r: p.part(p.tube([o + v2(*a) for a in P_], r), sk, 3, 1.); p.part(p.tube([o + (-190, 190), o + (-110, 108), o + (-74, 70)], (46, 40, 31)), 'milk', 5, 1.2); F([(-84, 80), (-58, 48), (-34, 28)], (19, 20, 18)); [F([(-40 + 9 * j, 20 + 12 * j), (-18 + 7 * j, 4 + 12 * j), (3 * j, 1 + 11 * j)], (8.6, 7.8, 6)) for j in (3, 2, 1, 0)]; F([(-52, 26), (-46, 2), (-34, -14)], (9.6, 8.4, 6.6)); p.dot(*(o + (0, 0)), 4.6, (255, 206, 84)); p.glow(*o, 54, (255, 214, 110), .55 * k); q > .8 and FX.sparks(p, *o, 34, (q * .8) % 1, 6, int(q * .8), cols=FX.STAR); bokeh(p, T, 0, (255, 200, 120), 26, .5)
import staging as ST
_t = lambda i, a=.35, b=.45: a + d_(i) + b
YARD_ = [('m_come', 4.6, come), ('m_gold', 3.0, gold_), ('m_same', 2.6, same), ('m_closed', _t(51) + 1.0 + d_(52) + .5, closed), ('m_drank', .7 + d_(53) + .9 + d_(54) + .7, drank), ('m_well', _t(55), well), ('m_gift', 3.2, gift), ('m_seven', max(1.6, d_(56) * .72 - 2.2), seven), ('m_nobody', d_(56) * .28 + 1.4, nobody)]
FEAR_ = [('m_rise', 3.2, rise), ('m_fall', 2.0, fall), ('m_choose', 1.9, choose)]
AFTER_ = [('m_dust', 3.6 + d_(61) + 1.3, dust), ('m_soup', 3.0, soup), ('m_away', 3.0, away), ('m_tell', _t(62, .3, .5) + _t(63, 0, .7) + _t(64, 0, 1.2), tell)]
CUP_ = [('m_whole', 2.6, whole), ('m_strong', .4 + d_(65) + .3, strong), ('m_cheek', 4.4, cheek)]
SAY_ = [('m_closed', .35, 51), ('m_closed', .35 + d_(51) + 1.0, 52), ('m_drank', .7, 53), ('m_drank', .7 + d_(53) + .9, 54), ('m_well', .35, 55), ('m_gift', 1.0, 56), ('m_dust', 3.6, 61), ('m_tell', .3, 62), ('m_tell', .8 + d_(62), 63), ('m_tell', 1.5 + d_(62) + d_(63), 64), ('m_strong', .4, 65)]
