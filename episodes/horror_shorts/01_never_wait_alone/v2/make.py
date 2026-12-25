# Never Wait Alone, second cut (why: ../../V2.md): same art and voices as ../make.py, new hook, timeline and mix. Commands: see engine/short.py main()
import sys, os, importlib.util; sys.dont_write_bytecode = True; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, p) for p in ('..', '../..', '../../cast')]
from engine.px import *
from engine.short import *
import counter, wide, wren, passenger
_s = importlib.util.spec_from_file_location('make1', f'{D}/../make.py'); v1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(v1)   # the first cut, for its shot(); by path, because this file is called make too
TMP = os.environ.get('HS_TMP', '/tmp/hs01v2'); OUT = f'{D}/never_wait_alone_v2.mp4'
L, VO, T0, T1 = timeline(D, [.02, .08, .45, .60, .30, .30, .41, .12, 1.65, .37, 1.60, .90])
OFF, ON = T0[2] + .97, T0[3] - .05          # lamp dies on "went out" / comes back with somebody in the seat
cut = cuts([('hook', 0), ('dark', T0[2] - .15), ('glance', T0[4] - .15), ('talk', T0[5] - .22), ('ask', T0[6] - .2), ('point', T0[7] - .1), ('trees', T1[7] - .15), ('arrive', T0[8] - .3),
            ('doors', T0[9] - .1), ('leave', T1[9] + .08), ('counting', T0[10] - .2), ('one', T0[11] - .45)], T0[11] - .45 + 1.85)   # one: the finished mark is held for a second; talk: the mouth is timed to .22 s before the take
S = {n: a / FPS for n, a, b in cut}; LEN = {n: (b - a) / FPS for n, a, b in cut}; NF = cut[-1][2]; CAP = [(a, min([b] + [s for s in S.values() if s > a and s > T1[L.index(l)] - .03]), l, ws) for a, b, l, ws in captions(L, VO, T0, T1)]   # a line that is over does not hang on past a cut
v1.OFF, v1.ON, v1.S = OFF, ON, S
word = lambda i, n: T0[i] + VO[i]['words'][n][1]   # when word n of line i starts
# hook: claws on the sign at frame 1, scratch, eyes open by .8 s; the hand slips away after "rule" and grabs the board again on "alone"
GRAB = word(1, 2) - .12; HOOK = [(0, .685), (.75, .875), (T0[1] - .75, .88), (T0[1] - .1, .95), (99, .951)]
def hookp(t):
    for (a, p), (b, q) in zip(HOOK, HOOK[1:]):
        if t < b: return p + (q - p) * ((t - a) / (b - a) if a == 0 else counter.ease(t, a, b))
# one: the fingertip writes the mark, instead of pointing beside it while it burns
_finger = counter.finger; TIP = {}
def finger(L, p):
    if not TIP: q = counter.Layer(); _finger(q, .5); ys, xs = np.nonzero(q.m); TIP.update(x=int(xs[ys == ys.min()].mean()), y=int(ys.min()))
    q = counter.Layer(); _finger(q, p); go = counter.ease(p, .28, .45); down = counter.ease(p, .45, .60)
    dy = round((100 + 130 * down - TIP['y']) * go); m = wren.merge((q, round((counter.SX + 4 + 12 * down - TIP['x']) * go), dy))
    for a, b in ((L.m, m.m), (L.s, m.s), (L.e, m.e)):
        a[:] = b
        if dy < 0: a[dy:] = b[2 * dy:dy][::-1]   # raised past its drawn end: the wrist goes on to the edge of the frame
counter.finger = finger
def shot(name, t, now):
    P = wide.parts()
    if 'swapped' not in P: P.update(me=wren.seated('calm'), look=wren.seated('look'), scared=wren.seated('scared'), bag=wren.bag(), him=passenger.seated('still'), swapped=1); P['calm'] = P['me']
    if name == 'hook':
        ta = 2.8 + t; f = lambda p: counter.shot_hook(ta, ta / p); img = f(hookp(t))   # only p = t / T is retimed: lamp, moth and fog keep their speed
        if t > GRAB:   # second grab: the claws of p .60 to .70, laid over the board that already has its grooves
            a, c = f(.60 + .10 * min(1, (t - GRAB) / .35)), f(.60); k = np.abs(a.astype(int) - c).sum(2) > 40; k[:, :120] = k[:, 190:] = k[:130] = k[225:] = False; img = np.where(k[..., None], a, img)
        return img
    if name == 'ask': return wren.shot_ask(t, 3.1)       # lips are timed to 3.1 s
    if name == 'one': return counter.shot_one(t, 1.47)
    if name == 'arrive': P['me'] = P['look']             # every render worker, not only the one that drew "dark"
    img = v1.shot(name, t, LEN[name], now); o = np.clip((now - OFF - .30) * 4, 0, 1)
    if name == 'dark' and o > .05 and now < ON: img = bloom(wide.eyes(img, 234, 261, o, size=4, gap=9), 240, 261, 16, (240, 110, 40), .35 * o)   # twice the size of the first cut: a phone has to show them
    return img
def frame(i):
    name, a, b = next(c for c in cut if c[1] <= i < c[2]); t = (i - a) / FPS; now = i / FPS; img = shot(name, t, now).copy()
    if name not in ('hook', 'one'):
        clock = '3:00 AM' if now < OFF else '3:01 AM' if now < S['arrive'] else '3:13 AM'; hot = any(0 <= now - x < .9 for x in (ON, S['leave']))
        img = hud(img, clock, f"WAITING: {2 if ON <= now < S['leave'] else 1}", now - S['dark'] + .6, hot)   # half typed at the cut, so it can be read before the lamp dies
    y = 360 if name in ('dark', 'arrive', 'leave') else 282 if name == 'counting' else 300; return caption(mark(img, y + 22), now, CAP, y)
def mix():
    N = round(NF / FPS * SR); bed, fx = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); X = lambda n: f'{D}/../sfx/{n}.mp3'; heart = f'{D}/../../../../skills/fine-family-studio/assets/sfx/p1/heartbeat.mp3'
    END = NF / FPS; one = S['one']; tail = .3; at = lambda n, q: S[n] + q * LEN[n]   # everything stops dead at "one"
    for n, ss, d, db, fo in (('crickets', 5, OFF + .1, -37, .12), ('wind', 10, one, -41, .04)):   # the last .3 s are the recording just before frame 1, so the loop has no gap
        x = rms(load(X(n), ss - tail, tail + d), db); k = round(tail * SR); put(bed, x[k:], 0, None, .001, fo); put(bed, x[:k], END - tail, None, .25, .001)
    put(bed, load(X('drone'), 4, one - ON), ON, -36, 2.5, .04); put(bed, load(X('drone'), 60, one - S['leave']), S['leave'], -28, 1.8, .04)
    put(bed, load(X('bulb'), 3, OFF), 0, -42, .05, .02); put(bed, load(X('bulb'), 0, S['trees'] - ON), ON, -40, .003, .3)
    put(fx, load(X('boom'), 0, 4), 0, -24, .002, 1.5); put(fx, load(X('creak'), 1.0, .5), 0, -21, .002, .12, .25)   # new: the claws drag over the board on frame 1
    put(fx, load(X('bulb'), 0, .25), OFF - .02, -30, .001, .1); put(fx, load(X('creak'), 0, 1.3), OFF + .3, -27, .05, .3, .3); put(fx, load(X('hit'), .25, 3.2), ON - .05, -19, .05, 2)
    put(fx, load(heart, 0, S['point'] - S['glance']), S['glance'], -29, .3, .4)
    put(fx, load(X('bush'), 6, 1.8), S['trees'] - .1, -27, .2, .5, .5); put(fx, load(X('whisper')), S['trees'] - .9, -29, .3, .5, -.3)
    put(fx, load(X('bus_arrive'), 17.5, 4.2), at('arrive', .84) - 3.55, -20, 1.6, .5, .3); put(fx, load(X('bus_away'), 13.1, 1.1), S['doors'] - .25, -20, .01, .5)
    put(fx, load(X('bus_door')), at('doors', .49), -21, .01, .2); put(fx, load(X('bus_away'), 15, 6), S['leave'] - .35, -25, .3, 3, -.3)
    put(fx, load(X('whispers'), 4, one - S['counting']), S['counting'], -31, 1.6, .03); put(fx, load(X('creak'), 1.5, 3), S['counting'] + .5, -26, .1, .6, .3); put(fx, load(heart, 0, one - S['counting']), S['counting'], -26, .3, .03)
    put(fx, load(X('boom'), 0, END - one - .88), one + .88, -20, .02, tail)   # the stroke is burnt in, the word is over
    master(bed, fx, voices(D, L, VO, T0, N), TMP)
if __name__ == '__main__': main(__file__, frame, cut, mix, TMP, OUT)
