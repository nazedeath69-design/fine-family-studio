# Now There Are Two (Never Wait Alone, Part 2): timeline, HUD and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs02'); OUT = f'{D}/now_there_are_two.mp4'
L, VO, T0, T1 = timeline(D, [.12, .22, .85, .45, .55, .25, .50, 1.55, .75, .65, .70, .60, .35, 1.25, 1.45, .55, .55])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
STRANGER = word(13, 4); SEAT = word(14, 4)          # "The stranger wasn't being kind", "There's one seat left"
cut = cuts([('hook', 0), ('closer', T1[1] + .15), ('marks', T0[3] - .25), ('reach', T0[4] - .3), ('say', T0[6] - .22), ('two', T1[6] + .72), ('sit', T1[7] + .25), ('nights', T0[10] - .25), ('laugh', T0[11] - .25),
            ('unseen', T0[12] - .15), ('know', T0[13] - .95), ('trade', STRANGER - .12), ('bus', T1[13] + .2), ('seat', SEAT - .15), ('end', T1[16] + .6)], T1[16] + 2.4)
S = {n: a / FPS for n, a, b in cut}; NF = cut[-1][2]; CAP = captions(L, VO, T0, T1); TWO = T0[7]
WIDE = ('closer', 'sit', 'nights', 'unseen', 'bus')

_m = {}
def once(k, f):
    if k not in _m: _m[k] = f()
    return _m[k]
def shot(name, t, T):
    import wide, wren, bus, passenger, counter_close, counter_wide, marks, newcomer, seat
    if name == 'trade':   # his smile from Part 1, remembered: the same picture in one cold ramp
        i = passenger.shot_talk(2.2 + .9 * t / T, 3.4); return RAMP[MATS['pale'], np.clip(i @ np.array([.3, .5, .2]) / 28 + (BAYER - .5) * .3, 0, 7).astype(int)]
    if name == 'bus':   # the Counter still stands behind them: lend it to the shelter and bench layers for this frame only, the parts are shared
        P = wide.parts(); C = counter_wide; keep = {k: P[k] for k in ('shelter', 'bench', 'me', 'bag', 'him')}
        P.update(shelter=once('sh', lambda: wren.merge((P['shelter'], 0, 0), (C._behind(C.O3, 0, 10, 2), 0, 0))), bench=once('be', lambda: wren.merge((P['bench'], 0, 0), (C._grip(C.O3), 0, 0))),
                 me=once('look', lambda: wren.seated('look')), bag=once('bag', wren.bag), him=once('new', lambda: newcomer.seated('look')))
        img = bus.wide_arrive(t, T); P.update(keep); return img
    f = {'hook': counter_close.shot_behind, 'closer': counter_wide.wide_closer, 'marks': marks.shot_marks, 'reach': counter_close.shot_reach, 'say': wren.shot_say, 'two': counter_close.shot_two, 'sit': counter_wide.wide_sit,
         'nights': counter_wide.wide_nights, 'laugh': newcomer.shot_laugh, 'unseen': counter_wide.wide_three, 'know': wren.shot_know, 'seat': seat.shot_seat}[name]; return f(t, T)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; T = (b - a) / FPS; now = i / FPS
    if name == 'end':
        img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10)
        if t > .15: img = centre(img, 196, 'GET ON', (246, 226, 178), 24)
        if t > .55: img = centre(img, 224, 'OR STAY?', (240, 90, 50), 24)
        return centre(img, 264, 'YOUR COMMENT DECIDES PART 3', (150, 160, 160), 8) if t > .95 else img
    img = shot(name, t, T).copy()
    if name not in ('hook', 'trade'):
        night = 1 + round(40 * min(1, max(0, (now - S['nights'] - .15) / (S['laugh'] - S['nights'] - .5)))); n = 1 if now < TWO else 2 if now < S['unseen'] else 3
        img = hud(img, '3:13 AM' if now < S['nights'] else f'NIGHT {night}', f'WAITING: {n}', now - S['closer'], min(abs(now - TWO - .45), abs(now - S['unseen'] - .45)) < .5)
    return caption(img, now, CAP, 368 if name in WIDE else 300)
def centre(img, y, t, col, size):
    n = ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, size > 8)); return label(img, round((W - n) / 2), y, t, col, size, size > 8)

def mix():
    import counter_wide
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); X = lambda n: f'{D}/sfx/{n}.mp3'; A = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'
    beat = load(f'{D}/../../../skills/fine-family-studio/assets/sfx/p1/heartbeat.mp3'); heart = lambda a, b, db: put(fx, beat[:round((b - a) * SR)], a, db, .3, .1)
    put(bed, load(A('wind'), 10, S['end']), 0, -41, .02, .04); put(bed, load(A('drone'), 4, S['sit'] + .4), 0, -32, .02, .8)          # dread, until it sits down
    put(bed, load(X('strings'), 0, S['unseen'] - S['sit'] + .3), S['sit'] + .2, -36, 1, .6); put(bed, load(A('drone'), 60, S['end'] - S['unseen']), S['unseen'], -29, .4, .04)
    put(bed, load(A('bulb'), 3, S['marks']), 0, -42, .02, .1); put(bed, load(X('rain'), 5, 2.4), S['nights'] + .7, -34, .5, .8)
    # hook, and the lamp
    put(fx, load(A('hit'), .25, 3.2), -.1, -22, .002, 2); put(fx, load(X('sizzle'), .05), .05, -30, .005, .3); put(fx, load(X('bones'), 0, 1.6), S['hook'] + 2.9, -31, .1, .5, .4); heart(1., S['closer'], -30)
    for i, (a, b) in enumerate(counter_wide.closer_dark(S['marks'] - S['closer'])):
        put(fx, load(A('bulb'), 0, .25), S['closer'] + a - .02, -28, .001, .1); put(fx, load(A('boom'), 0, 2), S['closer'] + b, -27 + 2 * i, .005, 1.4, .4 - .15 * i)
    # marks, the finger, "Two."
    put(fx, load(X('cloth'), 12, 1.2), S['marks'] + 1., -36, .3, .4); put(fx, load(X('scratch'), 5, 3.6), S['marks'] + .5, -36, .6, .8, .3); put(fx, load(X('sizzle')), T0[3] + 3.4, -33, .1, .4)
    put(fx, load(X('bones'), .3, 1.6), S['reach'] + .1, -28, .1, .5, .5); put(fx, load(X('breath'), .1, 1.), T1[4] + .02, -32, .1, .3); heart(S['reach'], S['say'], -27); put(fx, load(A('whisper')), S['say'] + .1, -35, .3, .5, .4)
    T = S['sit'] - S['two']; put(fx, load(X('stroke'), 2.76, .32 * T), S['two'] + .11 * T, -23, .02, .08); put(fx, load(X('sizzle')), S['two'] + .2 * T, -29, .02, .3); put(fx, load(A('boom'), 0, 4), TWO - .02, -21, .005, 2)
    # it sits, the nights, the newcomer
    put(fx, load(X('bones'), 0, 1.5), S['sit'] + .1, -31, .1, .4, .3); put(fx, load(X('bench')), S['sit'] + 1.1, -24, .05, .5, .3); put(fx, load(A('owl')), S['nights'] + .1, -33, .05, .5, -.4)
    T = S['unseen'] - S['laugh']; put(fx, load(X('laugh')), S['laugh'] + .38 * T, -25, .005, .1); put(fx, load(A('creak'), 0, 1.6), S['laugh'] + .55 * T, -29, .1, .4, .4); put(fx, load(A('boom'), 0, 3), S['unseen'], -25, .005, 1.8)
    heart(S['know'], S['trade'], -28); put(fx, load(A('hit'), .25, 3.2), S['trade'] - .05, -24, .05, 2); put(fx, load(A('whispers'), 4, S['bus'] - S['trade']), S['trade'], -37, .5, .3)
    # the bus, the seat; everything stops at the end card
    put(fx, load(A('bus_arrive'), 17.5, 4.2), S['bus'] - 1.2, -21, 1.2, .5, .3); put(fx, load(A('bus_door')), S['seat'] + .1, -23, .01, .2); put(bed, load(A('bus_away'), 0, S['end'] - S['seat']), S['seat'], -38, .3, .04)
    put(fx, load(A('whispers'), 4, S['end'] - S['seat'] - 1.5), S['seat'] + 1.5, -33, 2, .03); T = S['end'] - S['seat']; heart(S['seat'] + 2.2, S['end'], -26); put(fx, load(A('creak'), 1.5, 1.2), S['seat'] + .8 * T, -27, .1, .1)
    put(fx, load(A('boom'), 0, 1.8), S['end'] + .55, -21, .005, .9)
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
