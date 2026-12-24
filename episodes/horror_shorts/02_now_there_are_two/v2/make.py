# Now There Are Two, second cut (see ../../V2.md): starts with the hand, no black card, about 45 s. Commands: see engine/short.py main()
# voice/ = the first cut's takes without "Never wait alone." and "And I finally understood..."; line01 loses its 0.05 s of room tone, the rest are copies
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); E1 = f'{D}/..'; P1 = f'{D}/../../01_never_wait_alone'; sys.path[:0] = [D, E1, f'{D}/../..', f'{D}/../../cast', P1]
from engine.px import *
from engine.short import *
import counter_wide, counter_close
TMP = os.environ.get('HS_TMP', '/tmp/hs02v2'); OUT = f'{D}/now_there_are_two_v2.mp4'
L, VO, T0, T1 = timeline(D, [0, .55, .62, .50, .25, .50, .95, .75, .62, 1.55, .55, .35, 1.95, .55, .50])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
cut = cuts([('hook', 0), ('closer', T1[0] + .12), ('marks', T0[2] - .15), ('reach', T0[3] - .3), ('say', T0[5] - .22), ('two', T1[5] + .65), ('sit', T1[6] + .25), ('nights', T0[9] - 1.15), ('laugh', T0[10] - .22),
            ('unseen', T0[11] - .12), ('know', T1[11] + .30), ('bus', T0[12] - .75), ('seat', word(12, 4) - .15), ('alone', word(13, 4) - .15), ('seat2', T1[13] + .2)], T1[14] + 2.35)
S = {n: a / FPS for n, a, b in cut}; NF = cut[-1][2]; END = NF / FPS; CAP = captions(L, VO, T0, T1); TWO = word(6, 1); ASK = T1[14] + .05   # GET ON / OR STAY?
WIDE = ('closer', 'sit', 'nights', 'unseen', 'bus', 'alone')
# the lamp: nearly black for 0.23 s instead of 0.38, the first time 0.8 s after the cut; the second on "goes out", the third opens on "closer"
counter_wide.closer_dark = lambda T: [(a, a + .23) for a in (.80, 1.92, 3.00)]
# the hand behind his shoulder (the only fingers without a glowing tip) was black on black: lighter bark
_finger = counter_close.finger; counter_close.finger = lambda L, J, ws, base=.46, hot=1., rim=.88: _finger(L, J, ws, base, hot, rim) if hot else _finger(L, J, ws, .72, 0, 1.)

_m = {}
def once(k, f):
    if k not in _m: _m[k] = f()
    return _m[k]
def full_bus():   # doors shut until the close-up opens them, and a hat in every window
    import bus; L = bus.bus_layer(0).copy()
    for i, (x, w) in enumerate(bus.WINS):
        for cx in (x + 11, x + 33):
            k = bus.rr(L, x, 228, w, 60, 6); y = 244 + (cx + i) % 3
            for q in (bus.rr(L, cx - 5, y - 9, 11, 10, 3), L.rect(cx - 10, y, 21, 2), bus.rr(L, cx - 4, y + 2, 9, 12, 3), L.poly([(cx - 13, 290), (cx - 12, y + 22), (cx - 5, y + 14), (cx + 5, y + 14), (cx + 12, y + 22), (cx + 13, 290)])): L.put(q & k, 'void', .5, .4)
            L.put(L.rect(cx - 5, y - 2, 11, 2) & k, 'red', .4, .36); L.put(L.rect(cx - 2, y + 8, 5, 5) & k, 'pale', .5, .42)
    return L
def shot(name, t, T):
    import wide, wren, bus, marks, newcomer, seat
    if name == 'hook': p = .70 + .25 * t / T; return counter_close.shot_behind(t + 1, (t + 1) / p)   # the hand's half of the shot, slowed; breath, glow and mist keep their speed
    if name == 'two': p = (t / T) ** 1.9; return counter_close.shot_two(t, t / p if p else T)   # the second stroke burns on "Two.", not on "One."
    if name == 'know': return wren.shot_know(t + .5, 2.)   # his look, without its line: from her to us. Keeps two wide shots of the same picture apart
    if name == 'bus':   # the Counter still stands behind them, in the snow: lent to the shared layers for this frame only
        P = wide.parts(); C = counter_wide; keep = {k: P[k] for k in ('shelter', 'bench', 'pole', 'me', 'bag', 'him')}; z = lambda *Ls: wren.merge(*[(L, 0, 0) for L in Ls])
        P.update(shelter=once('sh', lambda: z(P['shelter'], C._behind(C.O3, 0, 10, 2), C._snow())), bench=once('be', lambda: z(P['bench'], C._grip(C.O3))), pole=once('po', lambda: z(P['pole'], C._pole())),
                 me=once('look', lambda: z(wren.seated('look'), C._mounds(((100, 252, 10, 5), (88, 286, 5, 3))))), bag=once('bag', wren.bag), him=once('new', lambda: newcomer.seated('look')))
        for d in range(3): bus._c['b', d, False] = once('full', full_bus)
        img = bus.wide_arrive(t, T); P.update(keep); C._flakes(img, t); return img
    if name in ('seat', 'seat2'): return seat.shot_seat(S[name] - S['seat'] + t, END - S['seat'])
    if name == 'laugh':
        img = newcomer.shot_laugh(t, T).copy(); f = img.copy(); counter_wide._flakes(f, t); img[:, 219:] = f[:, 219:]; return img
    f = {'closer': counter_wide.wide_closer, 'marks': marks.shot_marks, 'reach': counter_close.shot_reach, 'say': wren.shot_say, 'sit': counter_wide.wide_sit,
         'nights': counter_wide.wide_nights, 'unseen': counter_wide.wide_three, 'alone': counter_wide.wide_alone}[name]; return f(t, T)
def big(img, y, t, col):   # the question: pixel letters with a thick dark edge
    f = fnt(24, True); im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; w = d.textlength(t, f); assert w < 190, w   # 190 = clear of the buttons
    d.text((round((W - w) / 2), y), t, fill=col, font=f, stroke_width=4, stroke_fill=(5, 8, 14)); return np.array(im)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); now = i / FPS; img = shot(name, (i - a) / FPS, (b - a) / FPS).copy()
    if name != 'hook':
        night = 1 + round(40 * min(1, max(0, (now - S['nights'] - .15) / (S['laugh'] - S['nights'] - .5)))); n = 1 if now < TWO else 2 if now < S['unseen'] or name == 'alone' else 3
        img = hud(img, '3:13 AM' if now < S['nights'] else f'NIGHT {night}', f'WAITING: {n}', now - S['closer'], min(abs(now - TWO - .45), abs(now - S['unseen'] - .45)) < .5)
    if now >= ASK: img = big(img, 150, 'GET ON', (246, 226, 178))   # over and under the hat on the seat
    if now >= ASK + .3: img = big(img, 280, 'OR STAY?', (255, 120, 64))
    y = 360 if name in WIDE else 300; return caption(mark(img, y + 22), now, CAP, y)

def mix():
    N = round(END * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); X = lambda n: f'{E1}/sfx/{n}.mp3'; A = lambda n: f'{P1}/sfx/{n}.mp3'
    beat = load(f'{D}/../../../../skills/fine-family-studio/assets/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .3)
    # beds: wind and drone run through the end at the level of the first frames, so the loop has no hole
    put(bed, load(A('wind'), 10, END), 0, -41, .02, .02); put(bed, load(A('drone'), 4, S['sit'] + .4), 0, -32, .02, .8)          # dread, until it sits down
    put(bed, load(X('strings'), 0, S['unseen'] - S['sit'] + .3), S['sit'] + .2, -36, 1, .6); put(bed, load(A('drone'), 60, END - S['unseen']), S['unseen'], -30, .4, .02)
    put(bed, load(A('bulb'), 3, S['marks']), 0, -42, .02, .1); put(bed, load(X('rain'), 5, 2.2), S['nights'] + .6, -34, .5, .8)
    # hook: the hand creaks up from the first frame; and the lamp
    put(fx, load(A('hit'), .25, 3.2), -.1, -22, .002, 2); put(fx, load(X('sizzle'), .05), .05, -30, .005, .3); put(fx, load(X('bones'), 0, 2.2), 0, -29, .02, .6, .4); heart(.6, S['closer'], -30)
    for i, (a, b) in enumerate(counter_wide.closer_dark(0)):
        put(fx, load(A('bulb'), 0, .25), S['closer'] + a - .02, -28, .001, .1); put(fx, load(A('boom'), 0, 2), S['closer'] + b, -27 + 2 * i, .005, 1.4, .4 - .15 * i)
    # marks, the finger, "Two."
    put(fx, load(X('cloth'), 12, 1.2), S['marks'] + .9, -36, .3, .4); put(fx, load(X('scratch'), 5, 3.4), S['marks'] + .5, -36, .6, .8, .3); put(fx, load(X('sizzle')), T0[2] + 3.4, -33, .1, .4)
    put(fx, load(X('bones'), .3, 1.6), S['reach'] + .1, -28, .1, .5, .5); put(fx, load(X('breath'), .1, 1.), T1[3] + .02, -32, .1, .3); heart(S['reach'], S['say'], -27); put(fx, load(A('whisper')), S['say'] + .1, -35, .3, .5, .4)
    T = S['sit'] - S['two']; put(fx, load(X('stroke'), 2.98, .32 * T), S['two'] + .31 * T, -23, .02, .08); put(fx, load(X('sizzle')), S['two'] + .43 * T, -29, .02, .3); put(fx, load(A('boom'), 0, 1.2), TWO + .55, -24, .005, .9)   # after the word, or it covers it
    # it sits, the nights, the newcomer
    put(fx, load(X('bones'), 0, 1.5), S['sit'] + .1, -31, .1, .4, .3); put(fx, load(X('bench'), 0, 1.3), S['sit'] + 1.1, -26, .05, .4, .3); put(fx, load(A('owl'), 0, 3), S['nights'] + .1, -33, .05, .5, -.4)
    T = S['unseen'] - S['laugh']; put(fx, load(X('laugh'), .12), S['laugh'] + .38 * T, -25, .005, .1); put(fx, load(X('laugh'), .12), S['laugh'] + .66 * T, -31, .005, .1); put(fx, load(A('creak'), 0, 1.6), S['laugh'] + .55 * T, -29, .1, .4, .4); put(fx, load(A('boom'), 0, 3), S['unseen'], -25, .005, 1.8)
    heart(S['know'], S['bus'] + .3, -28)
    # the bus, the seat, the question; the last 0.3 s fall back to wind and drone
    put(fx, load(A('bus_arrive'), 17.5, 4.2), S['bus'] - 1.2, -21, 1.2, .5, .3); put(fx, load(A('bus_door'), 1.), S['seat'] + .12, -26, .01, .2); T = END - S['seat']; put(bed, load(A('bus_away'), 0, T), S['seat'], -38, .3, .3)
    put(fx, load(A('whispers'), 4, T - 1.5), S['seat'] + 1.5, -33, 2, .3); heart(S['seat'] + 2.2, END, -26); put(fx, load(A('creak'), 3.25, .75), S['seat'] + .82 * T - .03, -29, .03, .15)
    put(fx, load(A('boom'), 0, 1.4), S['alone'], -27, .005, 1); put(fx, load(A('boom'), 0, 1.2), ASK + .3, -22, .005, .8)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
