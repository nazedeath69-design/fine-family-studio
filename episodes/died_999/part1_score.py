# The sound of part1.py. Every time comes from the picture's own clock (M.st9, M.HIT9 ...), so it follows when a shot gets longer or shorter.
#   python3 part1.py mix out.wav     music: morning_tobin = every morning, black_knight = he is coming; assets/music and assets/sfx/knight have the credits
import sys, os
_d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [f'{_d}/../sealed_1000', f'{_d}/../sweeper']
from score import load, put, fade, low, snap, pitch, master, louder, echo, side, R, LIB, P1, S_, H_, np
K_ = lambda n: load(f'{LIB}/sfx/knight/{n}.mp3'); HUNT = lambda n: load(f'{LIB}/sfx/hunt/{n}.mp3'); REAL9 = {'rustle.wav': ('sfx/p1/broom_sweep.mp3', .2, 1.1), 'snowhit.wav': ('sfx/knight/sand_steps.mp3', 0., .5)}; SFX = lambda n: load(f'{LIB}/{REAL9[n][0]}')[S_(REAL9[n][1]):S_(REAL9[n][2])] if n in REAL9 else load(f'{LIB}/sfx/{n}')   # straw and thrown sand: recordings, not the old made-up ones
WAKES = ('boot', 'catch', 'straw')   # the blows that start the tune: it does not step back for them
ARENA, LOFT, BIG = (1.1, 2600, -14), (.35, 3200, -17), (2.2, 1500, -8)
THEME = 23.585   # morning_tobin: the strong beat where the whole band is in. It falls on whatever wakes him
MARCH, STEP = 20.748, .44 / .45       # black_knight: a heavy beat; played this much faster, its beat is one step of the Knight (.44 s)
land = lambda vy, h0=0.: (vy + np.sqrt(vy * vy + 2 * 560 * (h0 + 37))) / 560   # when somebody thrown by part1.toss comes down

def LINES(folder): import json; return json.load(open(f"{_d}/lines{folder[5:]}.json"))
def voice(a, e): return a - low(a, 80)   # the voice as it was recorded, only the rumble goes. Sharpness filter, warmth and roughness made them dull and broken (director, check 1: "sounds so bad")
class Desk:   # four buses and the few things one does with them
    def __init__(s, length): s.n = round(length * R); s.len = length; s.bed, s.amb, s.m, s.v = (np.zeros((s.n, 2), np.float32) for _ in range(4)); s.gate = np.ones(s.n, np.float32); s.hits = []
    def go(s, t, a, db, k=1., cut=None, out=.3, lp=None, p=0., room=ARENA, peak=True, run=False):   # one sound, its loudest point on t. run: with its own run-up
        a = H_(a) if isinstance(a, str) else a; a = pitch(a, k) if k != 1 else a; a = a if run or not peak else snap(a); a = a[:S_(cut)] if cut else a; a = fade(a, .002, min(out, len(a) / R * .8)); a = side(low(a, lp) if lp else a, p); put(s.m, t, a, db, peak); i = int(np.abs(a).max(1).argmax()) / R if peak else 0; room and put(s.m, t - i, echo(a, *room), db, False)
    def air(s, bus, a, b, x, at, db, i=.3, q=.3, lp=None, k=1., p=0.):   # a place, a crowd or music, as long as it is needed
        x = load(f'{LIB}/music/{x}.mp3') if isinstance(x, str) else x; x = x[S_(at):S_(at + (b - a) * k + .1)] if len(x) > S_(at + (b - a) * k) else np.tile(x[S_(at):], (2 + S_((b - a) * k) // max(1, len(x) - S_(at)), 1)); x = (pitch(x, k) if k != 1 else x)[:S_(b - a)]; x = low(x, lp) if lp else x; put(bus, a, side(fade(x / (np.sqrt((x ** 2).mean()) + 1e-6) * .1, i, q), p), db, False)
    def theme(s, down, end, db=-6, lead=.55): s.air(s.bed, down - lead, end, 'morning_tobin', THEME - lead, db, .004, .012)   # his morning: the first heavy beat falls on down
    def dead(s, a, b, soft=.006): i, j = S_(a), S_(b) - 24; f = S_(soft); s.gate[i:j] = 0; s.gate[max(0, i - f):i] *= np.linspace(1, 0, f)[:len(s.gate[max(0, i - f):i])]   # true silence, also for every echo
    def bong(s, t, tail=3.2, db=3.): s.dead(t - .11, t); s.go(t, K_('bell_great'), db, cut=tail, out=tail * .7, room=None); s.go(t, 'impact_deep', -7, .6, cut=.9, out=.7, lp=300, room=None); s.hits.append((t, 'bell'))   # always the same bell
    def man(s, t, db=-9, k=1., p=0.):   # a knight lands: body, plates, sand
        s.go(t, SFX('bodyfall.mp3'), db, .85 * k, cut=.5, p=p); s.go(t + .01, K_(('armour_crash', 'armour_drop1', 'armour_drop2')[int(t * 97) % 3]), db - 3, .8 * k, cut=.7, lp=7000, p=p); s.go(t + .04, SFX('snowhit.wav'), db - 6, .8 * k, cut=.4, p=p)
    def boot(s, t, db=-10, p=0., lp=None): s.go(t, 'boot_step', db, .60, cut=.4, lp=lp, p=p); s.go(t, 'impact_deep', db - 2, .7, cut=.25, lp=260, room=None); s.go(t + .02, K_(f'armour_move{1 + int(t * 50) % 3}'), db - 9, .7, cut=.35, lp=lp or 5500, p=p); s.go(t + .01, K_('dirt_step'), db - 3, .7, cut=.35, lp=lp, p=p)   # he is heavy
    def burst(s, t, p=0., db=0.):   # the gate of the arena
        s.go(t, K_('fence_break'), db - 2, .8, cut=.5, p=p); s.go(t, 'wood_smash3', db - 1, .72, cut=2., out=1.3, p=p, room=BIG); s.go(t, 'explosion', db - 3, .62, cut=1.2, out=.9, lp=900, room=None); s.go(t, 'boom_trailer', db - 5, .8, cut=1.2, out=.9, lp=170, room=None); s.air(s.m, t + .05, t + 1.9, H_('cave_in'), .3, db - 12, .02, 1.3, 3500, p=p); s.hits.append((t, 'gate'))
        for i, d in enumerate((.55, .72, .9, 1.06, 1.3)): s.go(t + d, K_('wood_break'), db - 15 - i, .8 + .13 * i, cut=.22, p=p + (-.5, .5, -.2, .35, .1)[i])
    def boots(s, t0, M, bm):   # two of them, and his head. part1.boots: she throws at TH, it hits at BN
        g = lambda t, a, db, **k: s.go(t0 + t, a, db, **{'room': LOFT, **k}); g(M.TH - .03, HUNT('air_2'), -13, k=.9, p=.3); g(M.TH + .10, HUNT('air_4'), -16, k=1.05, p=.3); g(.2, 'leather_creak', -18, cut=.3, p=.4)
        g(M.BN, 'boot_step', 0, k=1.25, cut=.3); g(M.BN, SFX('bodyhit1.mp3'), -4, k=.9, cut=.3); g(M.BN, K_('dirt_step'), -9, k=.9, cut=.2, lp=1500); g(M.BN + .07, 'boot_step', -9, k=1.0, cut=.3, lp=2500); s.hits.append((t0 + M.BN, 'boot'))
        for d, k in ((M.BN + .547, .95), (M.BN + .07 + .44, 1.1)): g(d, 'boot_step', -12, k=k, cut=.35, p=-.2); g(d + .03, SFX('rustle.wav'), -20, k=1.1, cut=.25, p=-.2)
    def morning(s, a, b, i=.3): s.air(s.amb, a, b, 'amb_birds_after_rain', 3, -23, i, .1); s.air(s.amb, a, b, K_('anvil_work'), .0, -25, i, .1, 1700, p=.2)   # birds outside, the smithy under the floor
    def say(s, t, i, folder, db=-3, room=None, lp=None, rdb=-9):
        f = f'{_d}/{folder}/{i:02d}.wav'
        if not os.path.exists(f): return print('no voice yet:', f)
        a = fade(load(f), .005, .03); e = np.sqrt((a ** 2).mean(1)); a = a * float(np.clip(.13 / np.sqrt((e[e > .02] ** 2).mean()), .7, 1.8)); a = low(low(a, lp), lp) if lp else voice(a, LINES(folder)[i]['energy']); put(s.v if not lp else s.m, t, a, db, False); room and put(s.m, t, echo(a, *room), db + rdb, False)
    def wet(s, st):   # blood has a sound too (gore9.LOG): cloth and water, and for the bad ones something that breaks
        import gore9
        for n, t, k, o in gore9.LOG:
            t = st(n) + t; s.go(t + .015, load(f'{P1}fountain_splash.mp3'), -13 + 5 * min(k, 2), 1.75 - .25 * min(k, 2), cut=.34, out=.22, lp=4200)
            if k >= 1.1 or 'splash' in o: s.go(t + .01, load(f'{P1}bread_break.mp3'), -10 + 2 * min(k, 2), .8, cut=.3, lp=5000); s.go(t, SFX('bodyhit2.mp3'), -7, .65, cut=.35, lp=3000)
    def finish(s, wav, muffled=(), end=.5):   # muffled: [(from, to)] everything as through wool, his ears after a blow
        s.bed, s.m = louder(s.bed, s.m, s.v); m = s.m + s.bed + s.amb; m -= .35 * low(m, 90); X = np.arange(s.n) / R
        for t, k in s.hits: w = np.interp(X[(i := S_(t - .16)):S_(t + .35)], [t - .16, t - .11, t - .004, t, t + .1, t + .35], [1, .22, .22, .5, .5, 1])[:, None].astype(np.float32); m[i:i + len(w)] *= np.where(X[i:i + len(w), None] < t - .003, w, 1); m[i:i + len(w)] -= s.bed[i:i + len(w)] * np.where(X[i:i + len(w), None] < t - .003, 0, 0 if k in WAKES else 1 - w)   # everything steps back just before a blow, the music also during it
        env = np.convolve(np.abs(s.v).max(1)[::480], np.ones(24) / 24, 'same'); m *= np.interp(X * R, np.arange(len(env)) * 480, 1 - .8 * np.clip(env / .05, 0, 1))[:, None].astype(np.float32)
        for a, b in muffled: w = np.interp(X, [a, a + .12, b - .002, b], [0, 1, 1, 0])[:, None].astype(np.float32); m = m * (1 - w) + .8 * low(low(m, 520), 1100) * w
        f = np.interp(X, [s.len - end, s.len], [1, 0]).astype(np.float32) * s.gate; master((m + s.v) * f[:, None], wav); sync(m * f[:, None], s.hits)   # the effects by themselves: a word may lie over a blow

def sync(x, hits):   # the check: where does the sound really jump up, against the frame it belongs to (24 pictures a second: 42 ms)
    x = np.abs(x).max(1); bad = 0
    for t, k in sorted(hits):
        a = S_(t - .1); w = x[a:S_(t + .15)]; e = np.maximum.accumulate(w); on = a / R + int(np.argmax(w > .5 * w.max())) / R - t; late = abs(on) > .042; bad += late; print('%7.2f %-6s %+4.0f ms%s' % (t, k, on * 1000, '   <-- OFF' if late else ''))
    print('sync', 'ok' if not bad else f'{bad} OFF')

def mix(wav, M):
    st, n9 = M.st9, M.n9; end = lambda k: st(k) + n9(k); D = Desk(M.LEN9); go, air, boot = D.go, D.air, D.boot; wind, cheer = f'{LIB}/music/amb_wind.mp3', K_('arena_cheer'); wind = load(wind)
    # ---- a black sword comes down, and the picture stops
    a = st('look'); stop = a + 1.05; air(D.bed, 0, stop, 'black_knight', .03, -4, .002, .004, k=STEP); air(D.amb, 0, stop, wind, 6, -18, .05, .01); go(.66, HUNT('steel_slide'), -12, .7, cut=.6); go(1.30, HUNT('air_big'), -3, .55, cut=.9, run=True); x = K_('blade_scrape')[::-1][:S_(1.2)]; put(D.m, .1, fade(low(x, 2600), .5, .05), -17, False); go(a, 'impact_deep', -6, .6, cut=.8, lp=400)
    put(D.m, stop - .75, fade(pitch(HUNT('air_big')[::-1], .6)[-S_(.75):], .3, .004), -7, False); D.dead(stop, a + 1.30); air(D.amb, a + 1.3, st('back'), wind, 20, -27, .2, .02, 900)   # one moment of nothing, then only he
    # ---- backwards: the same real sounds, the other way round
    a, b = st('back'), st('gate'); rev = lambda x, k=1.5: pitch(x, k)[::-1]; n = S_(b - a); [put(D.m, b - len(y) / R, fade(y, .06, .01), d, False) for y, d in ((rev(cheer[:S_(1.)])[-n:], -13), (rev(snap(K_('armour_crash')), 1.3)[-n:], -9), (rev(snap(H_('wood_smash1')), 1.9)[-n:], -8), (rev(K_('sand_steps')[:S_(1.2)], 2.)[-n:], -12))]
    go(b - .06, HUNT('air_4'), -11, .8, cut=.25, lp=3800); [go(a + n9('back') * t, HUNT('air_2'), -20, 1.3 + .1 * i, cut=.14, lp=4200, p=.4 - .2 * i) for i, t in enumerate((.1, .3, .48))]   # a wet brush
    # ---- the gate. They cheer until it bursts
    a = st('gate'); h = a + M.G9; air(D.amb, a, h + .22, cheer, 3, -11, .03, .2); air(D.amb, h + .2, st('lifts') + M.SL - .2, wind, 30, -22, .5, .1); [go(a + t, H_('stone_knock'), d, .5, lp=700, p=-.1) for t, d in ((.06, -12), (.30, -8), (.52, -6))]; go(a + .3, load(P1 + 'gate_creak.mp3'), -18, .7, cut=.4, peak=False); D.dead(h - .08, h); D.burst(h)
    for i, (vy, p) in enumerate(((250, -.5), (290, .4), (340, -.3), (320, .3), (210, -.7), (230, .6))): t = h + .06 + .03 * i; i < 4 and go(t, K_('armour_hit' if i % 2 else 'armour_crash'), -10, .75 + .1 * i, cut=.5, p=p); D.man(t + land(vy), -11, .85 + .06 * i, p)
    w = st('walks'); air(D.bed, h, w, 'black_knight', .03, -4, .002, .01, k=STEP); [boot(a + M.G9 + t, d) for t, d in ((1.2, -15), (1.68, -12))]
    # ---- he walks through all of them, one step to a beat, and his sword comes after him through the sand
    a, z = w, st('lifts') + M.SL; air(D.bed, a, z - .32, 'black_knight', MARCH - .1 * STEP, -4, .004, .05, k=STEP)
    for i in range(int((n9('walks') - .1) / .44) + 1): boot(a + .1 + .44 * i, -9, -.1)
    air(D.m, a, st('small') + 1.5, K_('blade_scrape'), .6, -21, .05, .4, 2400, .62, -.3); air(D.m, a, st('small') + 1.7, K_('sand_steps'), 0, -23, .05, .4, 3000, .7, -.3)
    for i, (t0, _, _) in enumerate(M.HIT9):
        if t0 > n9('walks'): continue
        t = a + t0; p = (.25, .3, .2)[i]; go(t - .09, HUNT(f'air_{i + 1}'), -19, .7, cut=.12, p=p); go(t, SFX('bodyhit1.mp3'), -3, .72 + .06 * i, cut=.35, p=p); go(t, K_('steel_bang')[S_(1.0 * i):S_(1.0 * i + 1)], -3, .7 + .08 * i, cut=.5, lp=6000, p=p); go(t, 'impact_deep', -4, .7, cut=.5, lp=350, room=None); go(t + .03, K_('armour_crash'), -9, .9 - .1 * i, cut=.5, p=p + .2); D.hits.append((t, 'blow')); u = t + land(210 + 60 * (i % 2)); u < end('walks') and D.man(u, -9, .9 + .05 * i, .6)
    M.GAR < n9('walks') and (go(a + M.GAR, K_('flag_flap'), -12, .9, p=.3), go(a + M.GAR + .25, K_('armour_move1'), -13, .9, p=.4))
    a = st('small'); [boot(a + t, d, -.3) for t, d in ((.1, -10), (.52, -9), (.96, -8), (1.44, -6), (1.88, -5))]; air(D.m, a + 1.2, end('small'), K_('helmet_roll'), .2, -29, .2, .1, 4000, 1.6, .5)   # and the smallest one rattles
    # ---- one great blow
    a = st('lifts'); z = a + M.SL; go(a + .25, 'sword_draw', -14, 1.1, cut=.5, lp=6000, p=.4); go(a + .45, HUNT('steel_slide'), -9, .62, cut=.8, p=-.3); go(a + .3, K_('armour_move3'), -12, .6, cut=.8, p=-.3); go(a + .1, 'leather_creak', -14, .7, cut=.5, p=-.3); air(D.m, a + .5, z - .3, K_('helmet_roll'), .2, -27, .1, .05, 4000, 1.6, .5); put(D.m, z - .42, fade(pitch(HUNT('air_big')[::-1], .8)[-S_(.3):], .15, .01), -8, False)
    D.dead(z - .12, z); go(z, K_('anvil_hit'), -1, .62, cut=.6, out=.5); go(z, K_('steel_bang'), 0, .55, cut=1., out=.8, lp=7000, room=BIG); go(z, 'explosion', -1, .6, cut=.9, out=.7, lp=1200, room=None); go(z, SFX('boom.mp3'), 1, .8, cut=1.1, out=.9, lp=200, room=None); go(z, SFX('bodyhit1.mp3'), -4, .6, cut=.4); D.hits.append((z, 'GREAT'))
    air(D.m, z + .3, st('last') + .2, drone := load(f'{LIB}/music/threat_drone.mp3'), 8, -14, .3, .4, 400); D.man(z + .02 + land(150), 1, .9, .4); go(z + 1.19, K_('armour_hit'), -2, .8, cut=.6, p=.5)
    # ---- on his back: the world as through wool. His helmet rolls away
    a = st('flat'); air(D.m, a, a + .95, K_('helmet_roll'), .0, -4, .01, .25, None, .8, .3); go(a + .95, K_('pot_hit'), -3, .8, cut=.5, p=.1); [boot(a + t, -2, -.3) for t in (.25, .6)]; go(a + 1.0, K_('armour_move3'), -1, .5, cut=.9, p=-.2); hb = load(P1 + 'heartbeat.mp3'); air(D.m, a + .3, st('bell1') - .12, hb, 0, -13, .2, .01, 300)
    D.say(a + 1.3, 6, 'voice', -6, BIG, 350, -3)   # his word. One hears that he says something
    a = st('last'); go(a + .5, HUNT('steel_slide'), 1, .55, cut=.9, p=-.1); go(a + .35, K_('armour_move2'), 0, .55, cut=.8, p=-.1); [boot(a + t, -3, -.1) for t in (.12,)]; [go(a + t, K_('flag_flap'), -3, .6, p=.4) for t in (.3, 1.0, 1.6)]; go(a + .9, load(P1 + 'gate_creak.mp3'), -4, .6, cut=1., peak=False, p=.4); put(D.bed, a + .3, fade(load(f'{LIB}/music/black_knight.mp3')[S_(MARCH):S_(MARCH + n9('last') - .4)], .8, .01), -9, False)
    D.bong(st('bell1'))
    # ---- the same morning, twice. The birds are there before the picture is
    a, g = st('wake'), st('again') + 1.25; D.morning(a - .55, st('again') + .02, .6); go(a + .2, K_('rooster'), -17, 1., lp=4500, p=-.5, room=ARENA, peak=False); [go(a + t, SFX('rustle.wav'), d, .9, cut=.35, room=LOFT) for t, d in ((.58, -11), (1.08, -16), (1.45, -16))]; go(a + .56, 'leather_creak', -18, 1.2, cut=.3, room=LOFT); D.theme(a + .55, g, -5)
    D.boots(st('boots'), M, None); b = st('dream'); [go(b + .14 + .2856 * i, load(P1 + 'cloth.mp3')[S_(5.2):S_(5.6)], -12, .9, cut=.16, room=LOFT) for i in range(4)]; go(b + 1.2, SFX('rustle.wav'), -12, 1., cut=.4, room=LOFT)
    a = st('again'); air(D.amb, a - .25, g + .2, cheer, 8, -12, .25, .18); br = load(P1 + 'broom_sweep.mp3'); [go(a + t, br[S_(o):S_(o + .8)], d, .95, cut=.6, out=.3, p=.5) for t, o, d in ((.25, .1, -17), (.86, 1.0, -17), (1.9, 2.0, -19), (2.5, 3.1, -19), (3.1, .1, -19))]   # the gate is gone, and somebody is still sweeping
    D.dead(g - .08, g); D.burst(g, -.1); air(D.amb, g + .3, st('bell2'), wind, 40, -23, .5, .01); [go(g + .06 + .1 * i, K_('armour_move2'), -12, .9, cut=.4, p=p) for i, p in enumerate((-.4, .4))]
    for p, k, o, d in ((-.5, .92, .6, 0.), (.6, 1.06, 3.4, .05), (-.3, 1., 7.1, .10)):   # everybody else knows what to do: three men in armour, running
        for j, f in enumerate(np.arange(0, 1.5, .21)): t = g + .42 + d + f; t < end('again') - .1 and (go(t, 'boot_step', -12 - 2.2 * j, 1.05 * k, cut=.2, p=p * min(1.5, .6 + .2 * j)), go(t + .02, K_(f'armour_move{1 + j % 3}'), -12 - 2.2 * j, 1.1 * k, cut=.22, p=p * min(1.5, .6 + .2 * j)))
    boot(g + .8 + 1., -17)
    D.bong(st('bell2'), 2.4); go(st('bell2') + .30, load(P1 + 'ice_chip.mp3'), -20, .9, cut=.2, p=-.3, room=BIG); go(st('boots2') + .14, SFX('rustle.wav'), -12, 1.15, cut=.3, room=LOFT, p=-.4);   # the first hair in the bronze, and he pulls his head in
    a = st('boots2'); D.morning(a - .3, st('title') - .1, .25); D.theme(a + M.BN, st('title') - .11, -5); D.boots(a, M, None)
    # ---- the title, struck by the bell. Then the bronze gives way
    a = st('title'); D.bong(a, n9('title') - .1, 3.); D.dead(a + 1.20, a + 1.50, .22);   # a hand on the bell: nothing. Then the crack
    go(a + .46, 'impact_deep', -7, .6, cut=.9, out=.7, lp=500, room=BIG); ice = load(P1 + 'ice_crack.mp3'); go(a + 1.5, ice[S_(.25):S_(1.4)], -3, .9, cut=1.2, out=.2, peak=False, p=-.4, room=BIG); D.go(a + 1.5, K_('fence_break'), -9, 1.6, cut=.15, p=-.4, room=BIG); [go(a + 1.5 + t, load(P1 + 'ice_chip.mp3'), d, k, cut=.3, p=-.4, room=BIG) for t, d, k in ((.35, -10, .7), (.7, -9, .6), (1.1, -6, .5))]
    for t, i in M.SAY9: D.say(t, i, 'voice', -.5, {3: ARENA, 4: LOFT, 5: ARENA}.get(i))
    D.wet(M.st9); D.finish(wav, [(z + .35, st('bell1'))])
