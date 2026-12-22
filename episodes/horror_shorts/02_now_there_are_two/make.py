# Now There Are Two (Never Wait Alone, Part 2): timeline, HUD and sound. Commands: see engine/short.py main()
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone')]
from engine.px import *
from engine.short import *
TMP = os.environ.get('HS_TMP', '/tmp/hs02'); OUT = f'{D}/now_there_are_two.mp4'
L, VO, T0, T1 = timeline(D, [.12, .22, .85, .45, .55, .25, .50, 1.15, .75, .65, .70, .60, .35, .55, 1.45, .55, .55])
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
STRANGER = word(13, 4); SEAT = word(14, 4)          # "The stranger wasn't being kind", "There's one seat left"
cut = cuts([('hook', 0), ('closer', T1[1] + .15), ('marks', T0[3] - .25), ('reach', T0[4] - .3), ('say', T0[6] - .22), ('two', T1[6] + .2), ('sit', T1[7] + .25), ('nights', T0[10] - .25), ('laugh', T0[11] - .25),
            ('unseen', T0[12] - .15), ('know', T0[13] - .2), ('trade', STRANGER - .12), ('bus', T1[13] + .2), ('seat', SEAT - .15), ('end', T1[16] + .6)], T1[16] + 2.4)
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
    if name == 'bus':
        P = wide.parts(); P.update(me=once('look', lambda: wren.seated('look')), bag=once('bag', wren.bag), him=once('new', lambda: newcomer.seated('look'))); return bus.wide_arrive(t, T)
    f = {'hook': counter_close.shot_behind, 'closer': counter_wide.wide_closer, 'marks': marks.shot_marks, 'reach': counter_close.shot_reach, 'say': wren.shot_say, 'two': counter_close.shot_two, 'sit': counter_wide.wide_sit,
         'nights': counter_wide.wide_nights, 'laugh': newcomer.shot_laugh, 'unseen': counter_wide.wide_three, 'know': wren.shot_know, 'seat': seat.shot_seat}[name]; return f(t, T)
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; T = (b - a) / FPS; now = i / FPS
    if name == 'end':
        img = np.zeros((H, W, 3), np.uint8); img[:] = (4, 6, 10)
        if t > .15: img = centre(img, 196, 'GET ON', (246, 226, 178), 24)
        if t > .55: img = centre(img, 224, 'OR STAY?', (240, 90, 50), 24)
        return centre(img, 264, 'TELL ME IN THE COMMENTS', (150, 160, 160), 8) if t > .95 else img
    img = shot(name, t, T).copy()
    if name not in ('hook', 'trade'):
        night = 1 + round(40 * min(1, max(0, (now - S['nights'] - .15) / (S['laugh'] - S['nights'] - .5)))); n = 1 if now < TWO else 2 if now < S['unseen'] else 3
        img = hud(img, '3:13 AM' if now < S['nights'] else f'NIGHT {night}', f'WAITING: {n}', now - S['closer'], min(abs(now - TWO - .45), abs(now - S['unseen'] - .45)) < .5)
    return caption(img, now, CAP, 368 if name in WIDE else 300)
def centre(img, y, t, col, size):
    n = ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, size > 8)); return label(img, round((W - n) / 2), y, t, col, size, size > 8)

def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); one = lambda n: f'{D}/../01_never_wait_alone/sfx/{n}.mp3'; lib = lambda n: f'{D}/../../../skills/fine-family-studio/assets/sfx/p1/{n}.mp3'
    # sound cues are added when the recordings are in
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
