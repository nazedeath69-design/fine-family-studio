# The big close-up faces of film 1 (places.face: straight at us, drawn fine) for the people of film 2. Director, 2 Jan: "what I meant on the close up view is like on the first film". Same proportions and brush as sweeper/cast.py _face.
# face9(c, who, mood, ...) draws one; near(shot, who) turns a whole close shot into one.  python3 faces9.py out.jpg = sheet
import sys, os, types, numpy as np, skia
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, '..', 'sealed_1000'), os.path.join(D, '..', 'sweeper')]
import knights as K9, anime as AN, places as PL, look9
from functools import lru_cache
from anime import C4, M, v2
CA, HE = PL.CA, PL.HE
def _ramp(name, *c):   # eight steps from dark to light through the colours
    a = np.array([AN.hx(z) for z in c], float); x = np.linspace(0, len(a) - 1, 8); i = np.minimum(x.astype(int), len(a) - 2); r = a[i] + (a[i + 1] - a[i]) * (x - i)[:, None]; HE._G['RAMP'] = np.vstack([HE._G['RAMP'], r[None].round().astype(HE._G['RAMP'].dtype)]); CA.MATS[name] = len(HE._G['RAMP']) - 1
for n_, c_ in dict(k_fair='2a1020 8a4440 c8805e f0b88c fcd8ac fff0d0', k_tan='1e0c14 5c2c24 9a5838 c4804e dca06c f4cc98', k_old='2c1420 84483e c48064 e8b490 f6d4b0 fff0d8', k_blond='241418 5c3c28 94683c c09458 dcb878 f8e4b0', k_brown='14080c 3c1c18 64301e 8c4a2a b46c40 dca070', k_dark='08060c 1e1820 342a34 4e404a 74646c a8989c', k_mane='2a1210 70341c a85c2c d08844 ecb468 fce4a4', k_silver='1c2034 4c5878 8090ac b0bed0 dce6ee ffffff',
    k_tin='10101e 3a3e56 686e88 9098ac bcc4d0 f0f4f8', k_pad='241610 5c4028 8c6840 b48c5c d4b080 f4dcb0', k_teal='081420 123844 1c5864 2c8088 54a8a8 a0dcd0', k_night='04040a 10121e 1e2234 30364e 4c5674 8894b8', k_pearl='241c38 645c84 9890b4 c8c0d8 ece4f4 ffffff', k_blush='2c0c20 742c48 b04c6c dc7c90 f4acb4 ffdcdc', k_sky='0c1430 24406c 3c68a0 6094c8 94c0e4 d4ecfc', k_blood='1c0008 48000c 78040f a80c16 cc2020 f05048', k_orange='200c08 64280c a04814 d06c24 f09c40 ffd084',
    i_blue='081030 143070 2858b0 4c90e0 8cc8f8 dcf4ff', i_green='04180c 0c4428 1c7c44 44b064 90e090 e0ffd0', i_gold='1c0c04 5c3008 a06410 dc9c28 fcd458 fff8b0', i_violet='140830 402074 6c40b0 9c74e0 c8a8f8 f0e0ff').items(): _ramp(n_, *c_.split())
# skin, hair, iris; w = how broad the jaw, eye = how large the eyes
WHO = dict(tobin=dict(skin='k_fair', hair='k_blond', iris='i_blue', w=.97, eye=1.16, robe='k_pad', trim='red'), elin=dict(skin='k_tan', hair='k_brown', iris='i_green', w=.92, eye=1.20, robe='k_teal', trim='red', fem=1), corvin=dict(skin='k_tan', hair='k_dark', iris='i_gold', w=1.09, eye=.96, robe='k_night', trim='k_night'),
    garrick=dict(skin='k_fair', hair='k_mane', iris='i_violet', w=1.0, eye=1.02, robe='k_pearl', trim='k_blush'), broom9=dict(skin='k_old', hair='k_silver', iris='i_blue', w=.98, eye=.92, robe='k_sky', trim='k_sky'))
def _draw(who, lid, look, mouth, brow, hat, hurt):
    G = _G(); L = G['Layer'](); shape, part, lock, strand, S = (G[n] for n in ('shape', 'part', 'lock', 'strand', 'S')); sh = G['sh']; P = WHO[who]; c = 240; sk, hair, W, ek = P['skin'], P['hair'], P['w'], P['eye']; fem = P.get('fem'); J = lambda *p: [(c + a, b) for a, b in p]; hs = 'k_silver' if who == 'corvin' else hair
    def locks(Q, m=hair, v=4, hi=1):
        for *p, w in Q: k = lock(L, J(*p), w, 0, .8); part(L, k, m, v if p[1][0] > -6 else v - 1); hi and L.put(strand(L, J(*[(a + w * .22, b) for a, b in p])) & k, m, S(6 if p[1][0] > 0 else 5))
    def mane(cap, Q, m=hair, v=4, k_=1.5):   # cap and locks become one mass: a line only round the outside, partings and lights inside
        A_ = [(p, w * k_, lock(L, J(*p), w * k_, 0, .55)) for *p, w in Q]; k = cap.copy() if cap is not None else A_[0][2].copy()
        for _, _, z in A_: k |= z
        part(L, k, m, v)
        for i, (p, w, z) in enumerate(A_): s_ = 1 if p[-1][0] > p[0][0] else -1; L.put(z & ~sh(z, -s_ * w * .30, 0) & k, m, S(v - 1)); L.put(lock(L, J(*[(a - s_ * w * .10, b) for a, b in p]), w * .30, 0, .1) & k, m, S(v + 2 if i % 2 else v + 1)); L.put(strand(L, J(*[(a + s_ * w * .34 * (1 - j / 2), b) for j, (a, b) in enumerate(p)])) & k, m, S(v - 2))
    # ---- hair behind
    if who == 'garrick': part(L, shape(L, J((-40, 52), (-74, 84), (-82, 140), (-92, 206), (-76, 262), (-40, 250), (40, 250), (78, 262), (92, 204), (80, 138), (72, 82), (40, 52))), hair, 3); mane(None, [((-60, 80), (-86, 130), (-98, 190), 15), ((60, 80), (88, 128), (98, 192), 15), ((-62, 130), (-80, 190), (-84, 268), 15), ((62, 130), (82, 190), (82, 270), 15)], v=3)
    if who == 'elin': part(L, shape(L, J((34, 66), (62, 74), (86, 104), (92, 150), (84, 196), (70, 214), (64, 170), (56, 120))), hair, 3); mane(shape(L, J((34, 66), (62, 74), (86, 104), (92, 150), (84, 196), (70, 214), (64, 170), (56, 120))), [((54, 84), (80, 128), (80, 204), 13), ((60, 84), (94, 130), (98, 182), 10)], v=3); part(L, shape(L, J((46, 76), (58, 70), (66, 82), (54, 92))), 'red', 4)
    if who == 'tobin': locks([((-46, 120), (-58, 160), (-60, 206), 12), ((46, 120), (58, 160), (62, 204), 12), ((-44, 130), (-50, 176), (-44, 214), 10), ((44, 130), (50, 176), (46, 212), 10)], v=3)
    # ---- neck and clothes
    nw = 19 * (W if who != 'corvin' else 1.5) * (.82 if fem else 1); part(L, L.poly(J((-nw, 180), (nw, 180), (nw + 5, 246), (-nw - 5, 246))), sk, 4); L.put(shape(L, J((-nw, 194), (0, 222), (nw, 194), (nw + 1, 214), (0, 236), (-nw - 1, 214))), sk, S(3))
    sw = dict(elin=.86, corvin=1.35).get(who, 1.); bd = part(L, shape(L, J((-26, 226), (-60 * sw, 238), (-112 * sw, 254), (-140 * sw, 304), (140 * sw, 304), (112 * sw, 254), (60 * sw, 238), (26, 226), (8, 268), (-6, 268))), P['robe'], 4); L.add(bd & (L.xx > c + 40), .08); L.add(bd & (L.xx < c - 60), -.10)
    for a, b in ((-88, -96), (-60, -58), (70, 84), (96, 112)): f = lock(L, J((a, 250), ((a + b) / 2, 272), (b, 296)), 5, .3) & bd; L.add(f, -.13); L.add(sh(f, 2, 0) & bd & ~f, .09)
    if who == 'tobin' and not hat: part(L, shape(L, J((-22, 218), (-52, 234), (-48, 260), (-4, 274), (0, 250))), 'red', 4); part(L, shape(L, J((22, 218), (52, 234), (48, 260), (4, 274), (0, 250))), 'red', 5)
    if who == 'tobin' and hat:
        part(L, shape(L, J((60, 244), (96, 240), (136, 262), (150, 304), (62, 304))), 'k_tin', 5); part(L, shape(L, J((58, 262), (98, 256), (140, 280), (146, 304), (62, 304))), 'k_tin', 4)
        part(L, shape(L, J((-58, 216), (-30, 232), (0, 238), (30, 232), (58, 216), (72, 242), (50, 268), (0, 278), (-50, 268), (-74, 244))), 'red', 3); part(L, shape(L, J((-56, 224), (0, 248), (62, 226), (66, 240), (0, 264), (-64, 242))), 'red', 4); part(L, shape(L, J((-50, 250), (0, 268), (54, 250), (52, 262), (0, 280), (-54, 264))), 'red', 4); part(L, shape(L, J((-46, 258), (-22, 268), (-26, 304), (-58, 304))), 'red', 3)
    if who == 'elin':
        part(L, shape(L, J((-22, 218), (-50, 234), (-44, 262), (-8, 250))), 'red', 4); part(L, shape(L, J((22, 218), (50, 234), (44, 262), (8, 250))), 'red', 5)
        for s_ in (-1, 1): part(L, shape(L, J((s_ * 48, 240), (s_ * 62, 242), (s_ * 58, 304), (s_ * 40, 304))), 'wood', 4)
        part(L, shape(L, J((-46, 284), (46, 284), (48, 304), (-48, 304))), 'wood', 4)
    if who == 'corvin' and hat == 1: part(L, shape(L, J((-26, 222), (-56, 240), (-50, 274), (-6, 292), (0, 262))), 'k_night', 5); part(L, shape(L, J((26, 222), (56, 240), (50, 274), (6, 292), (0, 262))), 'k_night', 5)
    if who == 'corvin' and hat != 1:
        for s_ in (-1, 1): mane(None, [((s_ * 60, 268), (s_ * (74 + 20 * i), 236 - 6 * (i < 3)), (s_ * (80 + 30 * i), 196 + 13 * abs(i - 1)), 15) for i in range(5)], 'k_night', 3, 1.25)
        for s_ in (-1, 1): part(L, shape(L, J((s_ * 58, 262), (s_ * 92, 240), (s_ * 142, 250), (s_ * 176, 304), (s_ * 60, 304))), 'k_night', 5 if s_ > 0 else 4); part(L, shape(L, J((s_ * 60, 284), (s_ * 104, 268), (s_ * 158, 282), (s_ * 170, 304), (s_ * 60, 304))), 'k_night', 4 if s_ > 0 else 3)
        part(L, shape(L, J((-40, 226), (-62, 246), (-30, 282), (0, 294), (30, 282), (62, 246), (40, 226), (0, 256))), 'k_night', 3)
    if who == 'garrick':
        for s_ in (-1, 1): part(L, shape(L, J((s_ * 62, 254), (s_ * 98, 238), (s_ * 142, 258), (s_ * 152, 304), (s_ * 64, 304))), 'k_pearl', 6 if s_ > 0 else 5); part(L, shape(L, J((s_ * 64, 282), (s_ * 104, 264), (s_ * 148, 284), (s_ * 150, 294), (s_ * 104, 274), (s_ * 64, 292))), 'glow', 5)
        part(L, shape(L, J((-30, 222), (-54, 240), (-34, 264), (0, 272), (34, 264), (54, 240), (30, 222), (0, 246))), 'k_blush', 4); part(L, L.ell(c, 266, 9, 9), 'glow', 5); L.put(L.ell(c, 266, 5, 5), 'red', S(5))
    if who == 'broom9': part(L, shape(L, J((-24, 220), (-48, 238), (-20, 266), (0, 272), (20, 266), (48, 238), (24, 220), (0, 248))), 'k_sky', 5)
    # ---- ears, head
    for s_ in (-1, 1): part(L, shape(L, J((s_ * 45 * W, 128), (s_ * 53 * W, 124), (s_ * 55 * W, 138), (s_ * 49 * W, 156), (s_ * 43 * W, 156))), sk, 4 if s_ < 0 else 5); L.put(strand(L, J((s_ * 50 * W, 130), (s_ * 49 * W, 146))), sk, S(3))
    ch = 1.18 if who == 'corvin' else .88 if fem else 1.; by = 211 if who == 'corvin' else 205 if who in ('tobin', 'elin') else 208   # round chins, all of them
    f = part(L, shape(L, J(*[(a * W, b) for a, b in ((-46, 108), (-48, 142), (-45, 166), (-37 * ch ** .5, 187), (-22 * ch, by - 5), (0, by), (22 * ch, by - 5), (37 * ch ** .5, 187), (45, 166), (48, 142), (46, 108), (28, 76), (-28, 76))])), sk, 6)
    side = f & (L.xx < c - 30 * W + 9 * np.sin((L.yy - 90) * .035) + (L.yy - 170) * .32 * (L.yy > 170)); L.put(side, sk, S(5)); L.put(side & sh(~f, 9, -2), sk, S(4)); L.put(f & (L.yy > by - 9) & (np.abs(L.xx - c) < 26), sk, S(5)); L.put(f & (L.yy < (118 if who == 'tobin' and hat else 97) + 5 * np.sin(L.xx * .22)), sk, S(4 if who == 'tobin' and hat else 5))
    # ---- nose, mouth
    nl = -6 if who in ('tobin', 'elin') else 0; L.put(shape(L, J((-3, 130 - nl), (-7, 158), (-4, 164), (0, 159))), sk, S(5)); L.put(strand(L, J((-7, 164), (-2, 167), (4, 166))), 'plum' if sk != 'k_tan' else 'wood2', S(3)); L.put(strand(L, J((2, 136 - nl), (4, 150), (5, 158))), sk, S(7)); L.put(L.rect(c + 2, 156, 4, 4), sk, S(7)); lp = 'plum' if sk != 'k_tan' else 'k_blood'
    def beard():
        m = hair; part(L, shape(L, J(*[(a * W, b) for a, b in ((-50, 128), (-49, 160), (-45, 186), (-33, 210), (-16, 222), (0, 226), (16, 222), (33, 210), (45, 186), (49, 160), (50, 128), (43, 152), (36, 172), (20, 177), (0, 175), (-20, 177), (-36, 172), (-43, 152))])) if who == 'corvin' else shape(L, J((-46, 142), (-50, 176), (-42, 216), (-24, 246), (0, 262), (24, 246), (42, 216), (50, 176), (46, 142), (36, 168), (18, 176), (0, 173), (-18, 176), (-36, 168))), m, 3 if who == 'corvin' else 5)
        locks([((-38, 168), (-38, 192), (-22, 214), 9), ((38, 168), (38, 192), (22, 214), 9), ((-20, 190), (-16, 206), (-8, 222), 9), ((20, 190), (16, 206), (8, 222), 9), ((0, 196), (1, 210), (0, 226), 9)] if who == 'corvin' else [((-34, 176), (-36, 210), (-18, 244), 12), ((34, 176), (36, 210), (18, 244), 12), ((0, 196), (-4, 226), (0, 262), 13)], m, 3 if who == 'corvin' else 5)
        for a, b in ((-30, 176), (-12, 200), (16, 202), (31, 180)): L.put(strand(L, J((a, b), (a * .9, b + 12), (a * .7, b + 22))), hs, S(4 if who == 'corvin' else 7))
    who in ('corvin', 'broom9') and beard(); bm = hair if who in ('corvin', 'broom9') else sk
    if mouth in (0, 3, 4, 7): L.put(strand(L, J(*{3: ((-14, 183), (-5, 187.5), (5, 187.4), (15, 181.6)), 0: ((-13, 186.6), (-4, 186), (5, 186), (14, 186.8)), 4: ((-13, 190.6), (-5, 185.8), (5, 185.4), (14, 191)), 7: ((-11, 188), (-6, 184.8), (-1, 187.6), (4, 184.8), (10, 188.4))}[mouth])), lp, S(2)); (L.put(shape(L, J((-7, 189), (0, 188), (8, 189), (5, 193), (-4, 193))), 'red', S(5)) if fem else L.put(strand(L, J((-6, 193), (6, 193))), bm, S(4))); mouth == 3 and [L.put(strand(L, J((s_ * 17, 178), (s_ * 19, 182))), sk, S(4)) for s_ in (-1, 1)]
    elif mouth in (5, 6): h = mouth == 6; k = shape(L, J(*(((-16, 178), (0, 182), (16, 177), (16, 194), (0, 205), (-15, 195)) if h else ((-14, 185), (0, 181), (15, 184), (16, 192.6), (0, 190), (-15, 193))))); part(L, k, lp, 2); q = k & sh(k, 0, 1) & sh(k, 0, -1) & sh(k, 1, 0) & sh(k, -1, 0); L.put(q & ((L.yy < 186.5) | (L.yy > 200) | (not h)), 'white', S(6)); h or [L.put(strand(L, J((a, 180), (a, 195))) & q, lp, S(4)) for a in (-9, -4, 1, 6, 11)] and L.put(strand(L, J((-13, 187), (0, 187.4), (14, 186.4))) & q, lp, S(3)); h and L.put(q & L.ell(c, 199, 8, 4) & (L.yy <= 200), 'red', S(4)); who in ('corvin', 'broom9') or [L.put(strand(L, J((s_ * 20, 169), (s_ * 24, 177), (s_ * 23, 187))), sk, S(4)) for s_ in (-1, 1)]
    elif mouth == 8: k = shape(L, J((-19, 179), (-8, 182.5), (8, 182.5), (20, 178), (14, 191), (1, 198), (-12, 191))); part(L, k, lp, 2); L.put(k & (L.yy < 187.5), 'white', S(7)); L.put(k & L.ell(c + 1, 196, 9, 4.6), 'red', S(5)); [L.put(strand(L, J((s_ * 23, 173), (s_ * 25.5, 179), (s_ * 23.5, 184))), sk, S(4)) for s_ in (-1, 1)]
    else: k = shape(L, J((-11, 183), (0, 181), (11, 183), (8, 188 + 6 * (mouth - 1)), (0, 191 + 8 * (mouth - 1)), (-8, 188 + 6 * (mouth - 1)))); part(L, k, lp, 2); L.put(k & (L.yy < 186), 'white', S(6)); mouth == 2 and L.put(k & L.ell(c, 199, 7, 4), 'red', S(4))
    if who == 'corvin': [part(L, lock(L, J((s_ * 1, 172), (s_ * 12, 175), (s_ * 27, 186)), 7, .9, .3), hair, 3) for s_ in (-1, 1)]; [L.put(strand(L, J((s_ * 6, 174), (s_ * 16, 178))), hs, S(4)) for s_ in (-1, 1)]
    if who == 'broom9': [part(L, lock(L, J((s_ * 1, 171), (s_ * 14, 174), (s_ * 32, 190)), 9, .9, .2), hair, 6) for s_ in (-1, 1)]
    if who == 'garrick': [L.put(lock(L, J((s_ * 2, 174.6), (s_ * 12, 177), (s_ * 24, 169)), 3.4, .8, .1), 'k_brown', S(3)) for s_ in (-1, 1)]
    # ---- eyes: the same long narrow ones, larger for the young
    for s_ in (-1, 1):
        X, Y = c + s_ * 23 * W, 141; U = lambda *p: [(X + s_ * a * (1 + (ek - 1) * .5), Y + b) for a, b in p]; up_ = (2 + 11 * lid) * ek; dn = (3 + 3.5 * lid) * ek; op = shape(L, U((-13, 4), (-6, -up_ * .8), (3, -up_), (12, -up_ * .65), (17, -2.5), (8, dn), (-5, dn))) if lid > .05 else L.xx > 1e5
        L.put(op, 'white', S(6 if s_ > 0 else 5)); L.put(op & ~sh(op, 0, 3), 'white', S(4)); ir = (8.6 if lid < .85 else 6.8) * ek; ix = X + look + s_; I = op & L.ell(ix, Y - 1, ir, ir + 1.8); L.put(I, 'void', S(1)); J_ = I & L.ell(ix, Y - 1, ir - 1.3, ir + .4); i_ = P['iris']; L.put(J_, i_, S(3)); L.put(J_ & (L.yy > Y - 1), i_, S(4)); L.put(J_ & (L.yy > Y + 3), i_, S(5)); L.put(op & L.ell(ix, Y - 1, 3.3 * ek, 4.4 * ek), 'void', S(1)); L.put(op & L.ell(ix + 2.6, Y - 4.6, 2.3, 2.5), 'white', S(7), .9); L.put(op & L.ell(ix - 3, Y + 3.6, 1.3, 1.3), 'white', S(6))
        if lid > .05:
            k = (sh(op, 0, -1) | sh(op, 0, -2) | sh(op, s_, -2) | sh(op, s_ * 2, -1) | (sh(op, 0, -3) if fem else op)) & ~op & (L.yy < Y + 1); L.put(k, 'void', S(1)); L.put(sh(op, 0, 1) & ~op & (L.yy > Y + 2), sk, S(3)); L.put(sh(k, 0, -4) & ~k & ~op, sk, S(4)); fem and [L.put(lock(L, U((14, -4 - 2 * i), (18, -7 - 3 * i), (21 - i, -10 - 4 * i)), 2.2, .1, .8), 'void', S(1)) for i in range(2)]
        else: k = lock(L, U((-13, 1), (0, 5), (16, -1)), 3.6, .4, .4); L.put(k, 'void', S(2)); L.put(strand(L, U((-10, -6), (2, -8), (14, -5))), sk, S(4))
        b = 9 * brow; L.put(lock(L, [(X - s_ * 15, Y - 17 - b), (X + s_ * 2, Y - 23 - .2 * b), (X + s_ * 19, Y - 18 + .4 * b)], dict(corvin=8., elin=4.4, broom9=7.).get(who, 5.4), .15, .7), 'k_brown' if who in ('tobin', 'garrick') else hair, S(3 if who != 'broom9' else 6))
        if who in ('corvin', 'broom9'): L.put(strand(L, U((-10, dn + 7), (1, dn + 10), (12, dn + 7))), sk, S(4)); [L.put(strand(L, U((19, a), (25, a * 1.9))), sk, S(4)) for a in (-2, 3)]
    brow <= -.5 and [L.put(strand(L, J((s_ * 5, 122), (s_ * 3.4, 128), (s_ * 4.4, 134))), sk, S(3)) for s_ in (-1, 1)]; brow >= .5 and not hat and [L.put(strand(L, J((-15, y_), (0, y_ - 1.6), (15, y_))), sk, S(4)) for y_ in (105, 111)]
    if who == 'corvin': L.put(lock(L, J((-36, 104), (-25, 134), (-20, 166)), 3.2, .3, .3), sk, S(3)); L.put(strand(L, J((-34, 106), (-24, 134), (-19.4, 164))), sk, S(7)); [L.put(strand(L, J((-14, y_), (0, y_ - 2), (14, y_))), sk, S(4)) for y_ in (106, 112)]
    if who == 'elin': [L.put(L.ell(c + a, b, .9, .9), sk, S(3)) for a, b in ((-27, 160), (-21, 163), (-15, 159), (-32, 165), (17, 160), (23, 164), (30, 160), (35, 165), (-4, 156))]; [L.put(lock(L, J((-37 + 5 * i, 158), (-40 + 5 * i, 170)), 2., .5, .4), 'k_dark', S(3)) for i in range(2)]
    if who == 'tobin': [L.put(strand(L, J((26 + 5 * i, 160 - i), (33 + 5 * i, 170 - i))), 'red', S(4)) for i in range(2)]
    # ---- blood that has run down
    if hurt:
        for A_, w in ((((16, 100), (18, 124), (14, 150), (20, 176)), 4.2), (((-34, 150), (-36, 172), (-31, 190)), 3.)) + ((((9, 186), (10, 198), (8, 212)), 3.6), ((30, 156), (38, 160), (42, 168), 3.)[:0] or (((-16, 96), (-20, 112), (-17, 126)), 3.4)) * (hurt > 1): k = lock(L, J(*A_), w, .5, .8) if len(A_) == 3 else lock(L, J(A_[0], A_[1], A_[2]), w, .6, .9) | lock(L, J(*A_[1:]), w, .9, .6); L.put(k & (L.m > 0), 'k_blood', S(4)); L.put(k & ~sh(k, 1, 0) & (L.m > 0), 'k_blood', S(6))
        L.put(lock(L, J((-41, 150), (-33, 155), (-24, 157)), 2.6, .2, .2), 'k_blood', S(3))
    # ---- hair on top
    if who in ('tobin', 'broom9'):
        top_ = shape(L, J((-51, 126), (-60, 96), (-56, 64), (-36, 40), (-8, 30), (22, 32), (46, 48), (59, 76), (60, 100), (51, 126), (45, 104), (20, 84), (-20, 84), (-45, 104))) if not hat else shape(L, J((-50, 120), (-50, 80), (50, 80), (50, 120), (30, 108), (-30, 108))); mane(top_, ([((-16, 48), (-40, 36), (-60, 38), 21), ((-30, 62), (-54, 62), (-72, 74), 20), ((4, 46), (-6, 28), (-24, 14), 21), ((14, 46), (24, 26), (40, 16), 20), ((28, 54), (50, 46), (68, 52), 20), ((40, 68), (60, 76), (72, 94), 18)] if not hat else []) + [((-8, 64), (-22, 88), (-38, 122), 13), ((2, 62), (-6, 92), (-16, 126), 12), ((8, 62), (12, 92), (6, 120), 11), ((14, 62), (28, 88), (32, 124), 13), ((-38, 84), (-50, 112), (-51, 152), 11), ((38, 84), (51, 112), (52, 150), 11)], v=4 if who == 'tobin' else 5)
    if who == 'elin':
        cap = shape(L, J((-50, 130), (-57, 96), (-46, 58), (-16, 40), (16, 40), (46, 57), (57, 94), (50, 130), (45, 106), (24, 86), (-18, 86), (-44, 106))); mane(cap, [((10, 72), (-8, 92), (-32, 122), 13), ((6, 72), (-20, 86), (-46, 116), 13), ((12, 72), (28, 90), (40, 118), 13), ((8, 72), (10, 92), (2, 116), 8), ((-46, 100), (-54, 138), (-46, 182), 9), ((46, 100), (54, 138), (48, 178), 9)]); [L.put(strand(L, J((a * 2 + 4, 44), (a * 7 + 3, 60), (a * 9.6, 84 + abs(a) * 4))) & cap, hair, S(5 if a > 0 else 3)) for a in range(-5, 6)]
        part(L, shape(L, J((-56, 84), (-30, 68), (0, 64), (30, 68), (56, 84), (57, 96), (30, 80), (0, 76), (-30, 80), (-57, 96))), 'k_orange', 3)
        for s_ in (-1, 1): part(L, L.ell(c + s_ * 21, 73, 18, 17), 'glow', 4); part(L, L.ell(c + s_ * 21, 73, 12.5, 11.5), 'k_teal', 2); L.put(L.ell(c + s_ * 21, 73, 11, 10) & (L.yy + .6 * (L.xx - c - s_ * 21) < 71), 'k_teal', S(4)); L.put(L.ell(c + s_ * 21 - 4, 68.6, 3.4, 2.4), 'white', S(7))
        part(L, shape(L, J((-5, 70), (5, 70), (5, 76), (-5, 76))), 'glow', 4)
    if who == 'corvin':
        part(L, shape(L, J((-50, 126), (-60, 98), (-58, 66), (-40, 42), (-12, 32), (18, 32), (44, 44), (59, 68), (60, 100), (50, 126), (48, 104), (36, 88), (8, 82), (-22, 86), (-44, 104))), hair, 3); mane(shape(L, J((-50, 126), (-60, 98), (-58, 66), (-40, 42), (-12, 32), (18, 32), (44, 44), (59, 68), (60, 100), (50, 126), (48, 104), (36, 88), (8, 82), (-22, 86), (-44, 104))), [((-16, 54), (-38, 42), (-58, 42), 21), ((-28, 66), (-52, 64), (-70, 78), 20), ((0, 50), (-12, 32), (-30, 22), 22), ((12, 50), (16, 30), (12, 14), 22), ((22, 54), (38, 36), (54, 32), 21), ((34, 66), (56, 60), (72, 72), 20), ((4, 68), (-14, 84), (-30, 108), 11), ((10, 68), (28, 84), (40, 110), 12), ((-44, 90), (-54, 116), (-52, 146), 10), ((44, 90), (54, 116), (52, 146), 10)], v=3); [L.put(lock(L, J((a, b), (a + d_, b + 12), (a + 2 * d_, b + 27)), 2.6, .3, .2), 'k_silver', S(4)) for a, b, d_ in ((-46, 70, -3), (-40, 66, -3), (45, 70, 3), (39, 64, 4), (20, 52, 3))]
    if who == 'garrick': part(L, shape(L, J((-50, 122), (-62, 90), (-54, 54), (-28, 32), (6, 26), (36, 36), (58, 60), (62, 94), (50, 122), (47, 98), (30, 76), (10, 64), (-14, 78), (-44, 100))), hair, 4); mane(shape(L, J((-50, 122), (-62, 90), (-54, 54), (-28, 32), (6, 26), (36, 36), (58, 60), (62, 94), (50, 122), (47, 98), (30, 76), (10, 64), (-14, 78), (-44, 100))), [((12, 52), (-16, 46), (-48, 62), 16), ((8, 46), (-24, 30), (-56, 42), 14), ((14, 48), (40, 36), (62, 54), 14), ((12, 56), (-20, 70), (-50, 112), 15), ((14, 56), (38, 72), (52, 110), 15), ((-46, 86), (-60, 130), (-54, 196), 14), ((46, 86), (60, 130), (56, 200), 14)])
    if who == 'broom9':
        for s_ in (-1, 1): k = L.ell(c + s_ * 22, 145, 16, 13.5); L.put(k & ~L.ell(c + s_ * 22, 145, 14, 11.6), 'glow', S(4))
        L.put(strand(L, J((-7, 142), (0, 140), (7, 142))), 'glow', S(4))
    # ---- the helmet: a cooking pot with a ridge. A tuft always gets out
    if hat and who == 'tobin':
        locks([((0, 20), (-10, 4), (-22, -4), 9), ((2, 20), (4, 2), (12, -8), 9)], v=4)
        for s_ in (-1, 1): part(L, shape(L, J((s_ * 47, 92), (s_ * 63, 92), (s_ * 64, 130), (s_ * 58, 166), (s_ * 50, 172), (s_ * 45, 150))), 'k_tin', 5 if s_ > 0 else 4); part(L, L.ell(c + s_ * 55, 150, 3.2, 3.2), 'glow', 5)
        dm = part(L, shape(L, J((-64, 98), (-66, 66), (-50, 32), (-22, 15), (22, 15), (50, 32), (66, 66), (64, 98))), 'k_tin', 5); L.put(dm & (L.xx < c - 34 + 6 * np.sin(L.yy * .05)), 'k_tin', S(4)); L.put(dm & (L.xx < c - 54), 'k_tin', S(3)); L.put(dm & lock(L, J((18, 22), (38, 36), (52, 62)), 7, .3, .3), 'k_tin', S(6)); rd = shape(L, J((-5, 13), (5, 13), (7, 98), (-7, 98))); part(L, rd, 'k_tin', 6); L.put(shape(L, J((-42, 48), (-33, 58), (-41, 70), (-50, 58))), 'k_tin', S(2)); [L.put(strand(L, J(*z)), 'k_tin', S(1)) for z in (((36, 62), (45, 70), (38, 80)), ((20, 30), (26, 36)))]
        part(L, shape(L, J((-78, 104), (-66, 90), (-30, 84), (0, 82), (30, 84), (66, 90), (78, 104), (60, 108), (30, 101), (0, 99), (-30, 101), (-60, 108))), 'k_tin', 5); [part(L, L.ell(c + a, 93 + .0012 * a * a, 2.6, 2.6), 'k_tin', 2) for a in (-54, -28, 0, 28, 54)]
    if who == 'corvin' and hat == 2:
        q = part(L, L.poly(J((-4, 22), (-38, 30), (-64, 58), (-72, 104), (-68, 160), (-56, 200), (-42, 214), (-47, 178), (-38, 158), (-46, 138), (-36, 118), (-24, 100), (-30, 78), (-12, 60))), 'k_night', 4); L.put(q & (L.xx < c - 58), 'k_night', S(3)); L.put(lock(L, J((-20, 34), (-46, 54), (-56, 96)), 5, .3, .3) & q, 'k_night', S(6)); part(L, L.ell(c - 54, 128, 5, 5), 'glow', 4); [L.put(strand(L, J((-62 + 4 * i, 168), (-58 + 4 * i, 186))), 'k_night', S(1)) for i in range(3)]; mane(None, [((-44, 40), (-64, 20), (-88, 14), 11), ((-30, 32), (-44, 8), (-64, -4), 11), ((-58, 58), (-82, 48), (-104, 54), 11)], 'k_night', 3)
    return L
@lru_cache(1)
def _G():
    G = dict(CA.__dict__, Layer=PL.Fine, sh=PL._sh, grow=PL._grow, lift=lambda L, *a: L); B = dict(PL.WR.__dict__, sh=PL._sh, grow=PL._grow)
    for n in ('shape', 'part', 'lock', 'strand', 'step'): B[n] = G[n] = types.FunctionType(getattr(PL.WR, n).__code__, B, n, getattr(PL.WR, n).__defaults__)
    return G
@lru_cache(24)
def _pic(*k):
    L = _draw(*k); q = np.clip(L.s * 8 - .5, 0, 7); i = np.floor(q).astype(int); j = np.minimum(i + 1, 7); f = (q - i)[..., None].astype(np.float32); R = HE._G['RAMP'].astype(np.float32); o = R[L.m, i] * (1 - f) + R[L.m, j] * f; o = np.dstack([o, 255. * (L.m > 0)]); o[..., :3] *= (L.m > 0)[..., None]; a, b = o.shape[:2]; o = o.reshape(a // 2, 2, b // 2, 2, 4).mean((1, 3)); return skia.Image.fromarray(np.ascontiguousarray(o.astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType)
MO = dict(line=0, smile=3, teeth=5, open=2, small=1, roar=6, wave=7, frown=4, grin=8, smirk=3, o=1, clench=5)
def face9(c, who, mood='calm', blink=0., look=(0, 0), x=0., y=0., zoom=1., tilt=0., hat=1, hurt=0, tone=None, rim=None, t=0., squash=0.):
    m = AN.MOOD[mood]; lid = 0. if blink > .35 or m[0] <= .08 else float(np.clip(.27 + (m[0] - .5) * .80, .15, 1.)); brow = float(np.clip(-.85 * m[1] + .12 * m[2], -1, 1)); im = _pic(who, round(lid, 1), int(np.clip(round(look[0] * 2.5) * 2, -6, 6)), MO.get(m[3], 0), round(brow * 5) / 5, int(hat), int(hurt)); R = skia.Rect.MakeXYWH(PL.X0, PL.Y0, PL.WW, PL.HH); S_ = skia.SamplingOptions(skia.CubicResampler.Mitchell())
    c.save(); c.scale(4, 4); c.translate(240 + x, 150 + y); c.rotate(float(tilt)); c.scale(float(zoom * (1 + squash)), float(zoom * (1 - squash))); c.translate(-240, -150)
    for s_, col, a in (((-1, rim[1], .6), (1, rim[0], 1.)) if rim else ()): c.save(); c.translate(1.3 * s_, -.8); c.drawImageRect(im, R, S_, skia.Paint(Alphaf=a, ColorFilter=skia.ColorFilters.Blend(C4(tuple(int(z) for z in col)), skia.BlendMode.kSrcIn))); c.restore()
    c.saveLayer(None, None); c.drawImageRect(im, R, S_, skia.Paint()); tone and AN.wash(c, tone, (0, 30), (0, 280)); p = AN.Pen(c, -1, .3); e = m[4] if len(m) > 4 else ''
    if e == 'flush': [p.glow(240 + s_ * 31, 163, 13, (255, 90, 80), .42) for s_ in (-1, 1)]
    if e == 'tear':
        for s_ in (-1, 1): X = 240 + s_ * 27; q = p.tube([(X, 150), (X + 2 * s_, 168), (X + 1.4 * s_, 188 + 3 * np.sin(t * 5))], (1.7, 2.1, 2.7)); p.fill(q, (190, 226, 255), .85); p.stroke([(X + .6, 152), (X + 2 * s_ + .6, 168), (X + 1.4 * s_ + .6, 184)], .7, (255, 255, 255)); p.stroke([(X - 9, 150.4), (X, 151.6), (X + 9, 150)], 1.3, (226, 244, 255))
    if e == 'sweat': k = (t * .5) % 1; p.part(p.path([(282, 118 + 26 * k), (285.4, 125 + 26 * k), (282, 129 + 26 * k), (278.6, 125 + 26 * k)], 1), ((40, 60, 120), (130, 180, 230), (200, 232, 255), (255, 255, 255)), .8, .4, .5)
    c.restore(); c.restore()
# ---- a close shot becomes a big face: everything is drawn as planned except the people; what one of them feels is taken over into the large drawing
MODE = [None]; BASE = dict(corvin_bare='corvin', corvin_shirt='corvin', corvin4='corvin', corvin6='corvin', garrick_2='garrick', garrick2='garrick', tobinb='tobin', tobinh='tobin', broom9='broom9')
def base(w): w = BASE.get(w, w); return w if w in WHO else next((k for k in WHO if w.startswith(k)), w)
f_ = AN.figure
def figure(c, X, Y, s, who, q, d=1, *a, **k):
    if MODE[0] is None: return f_(c, X, Y, s, who, q, d, *a, **k)
    if base(who) == MODE[0]['who'] and not k.get('tint'): MODE[0].update(q=q, d=d, name=who)
AN.figure = figure
def tone9(l): return ((tuple(map(int, l[0])), l[1] * .8), (tuple(map(int, l[0])), (l[1] + l[2]) * .28), (tuple(map(int, l[0])), l[2] * .8)) if l else None
def big9(c, draw, who, T, u=0., zoom=.98, x=None, hurt=0, hit=None, hat=None, y=6.):   # hit = seconds since the blow
    MODE[0] = dict(who=who, q=None)
    try: draw()
    finally: m, MODE[0] = MODE[0], None
    if m['q'] is None: return False
    q, d, l = m['q'], m['d'], look9.NOW['l']; lo = q.get('look', (.4, 0)); j = 0. if hit is None else np.exp(-hit * 9) * np.sin(hit * 46); k = zoom * (1 + .05 * u); x = -d * 16 if x is None else x
    hat = (who == 'tobin' and q.get('over') is not None and 'tobinb' != m['name']) if hat is None else hat; face9(c, who, q.get('mood', 'calm'), q.get('blink', 0), (lo[0] * d, lo[1]), x + 9 * j, y + 1.1 * np.sin(T * 2.1) - .25 * q.get('head', 0), k, -d * .22 * q.get('head', 0) * .6 + 5 * j, hat, hurt, tone9(l), (l[3], l[5]) if l else None, T, .02 * j); return True
# which shots of each section are one large face: shot: (who, helmet or coat (None = as he is dressed), blood 0..2)
HERO = {'1': dict(look=('tobin', None, 0), small=('tobin', None, 0), dream=('tobin', 0, 0), again=('tobin', None, 0)), '2': dict(longest=('garrick', 0, 0), lost=('elin', 0, 0)), '3': dict(askg=('tobin', None, 0), isweep=('broom9', 0, 0), monster=('tobin', None, 1)),
    '3b': dict(eleven8=('tobin', None, 1), who1=('garrick', 0, 0), me64=('tobin', None, 1)), '4': dict(says998=('corvin', 2, 1), hears=('tobin', None, 2), readyw=('tobin', None, 2)), '5': dict(sit5=('corvin', 1, 0), hurt5=('tobin', 0, 0), every5=('tobin', 0, 0), before5=('corvin', 1, 0), afraid5=('corvin', 1, 0), taken5=('elin', 0, 0), eyes5=('corvin', 1, 0)),
    '6': dict(face6=('tobin', None, 0), tries6=('corvin', 0, 0), thisone=('tobin', None, 0)), '7': dict(there7=('tobin', None, 1), elin7=('elin', 0, 0)), '8': dict(think8=('tobin', 0, 0), close8=('tobin', 0, 0))}
def hero(S, n):
    H = HERO[n]; names = [s[0] for s in S]; assert not set(H) - set(names), set(H) - set(names)
    for i, s in enumerate(S):
        if s[0] in H and not hasattr(s[2], 'big'):   # once, also when a section is dressed twice
            def f(c, u, q, T, f0=s[2], h=H[s[0]]):
                if not big9(c, lambda: f0(c, u, q, T), h[0], T, u, .98, None, h[2], None, h[1]): f0(c, u, q, T)
            f.__name__, f.big = getattr(s[2], '__name__', s[0]), 1; S[i] = (s[0], s[1], f, *s[3:])
if __name__ == '__main__':
    N = [('tobin', 'calm', {}), ('tobin', 'grin' if 'grin' in AN.MOOD else 'goof', {}), ('tobin', 'fear', dict(hurt=1)), ('tobin', 'rage', dict(hurt=2)), ('tobin', 'joy', dict(hat=0)), ('elin', 'calm', {}), ('elin', 'joy', {}), ('elin', 'cry', {}), ('corvin', 'cold', {}), ('corvin', 'kind', {}), ('corvin', 'rage', dict(hurt=1)), ('garrick', 'proud_', {}), ('garrick', 'shock', {}), ('broom9', 'wise' if 'wise' in AN.MOOD else 'kind', {}), ('broom9', 'joy', {})]
    import look9 as L9; l = L9.L['arena']; sh_ = skia.Surface(1920, 1080); c = sh_.getCanvas(); c.clear(skia.Color(52, 58, 96))
    for i, (w, m, k) in enumerate(N): c.save(); c.clipRect(skia.Rect.MakeXYWH(384 * (i % 5), 360 * (i // 5), 382, 358)); c.translate(384 * (i % 5) - 288 * .0 - 149, 360 * (i // 5)); c.scale(.355, .34); face9(c, w, m, tone=tone9(l), rim=(l[3], l[5]), **k); c.restore()
    K9.save(sh_, sys.argv[1])
