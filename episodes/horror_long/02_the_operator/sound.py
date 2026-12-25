# The Operator: the whole soundtrack. Real recordings (sfx/CREDITS.md) and the film's own voices. Every time comes from film.py, so the sound follows the voices.
#   python3 film.py mix            -> TMP/mix.wav, 48 kHz stereo, exactly NF / 30 seconds
#   python3 sound.py TMP stems     -> the same, plus bed / fx / mu / vo .f32 as they sit in the mix, before the master gain (for checking levels)
import sys, os, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
SR = 48000; R = f'{D}/../../..'; H1 = f'{R}/episodes/horror_shorts/01_never_wait_alone/sfx/'; L1 = f'{D}/../01_the_passenger/sfx/'; H2 = f'{R}/episodes/horror_shorts/02_now_there_are_two/sfx/'; P1 = f'{R}/skills/fine-family-studio/assets/sfx/p1/'; MU = f'{R}/skills/fine-family-studio/assets/music/'
WHERE = {**dict.fromkeys('boom bulb bush creak'.split(), H1), **dict.fromkeys('bench cloth'.split(), H2), **dict.fromkeys('leaves rain_bus rain_out rain_shelter steps wind wind_trees blackbirds'.split(), L1),
         **dict.fromkeys('clock_tick door_slam newspaper pages_flip'.split(), P1), 'pw_hum': f'{P1}../', **dict.fromkeys('sad_piano sad_piano_long'.split(), MU)}

# ---- when things happen in the pictures of the fourth version: seconds from the start of the shot, or from a line where it says so. "drawn" = the exact time in the picture; the others are PLANNED from V4.md: put the drawn moments here
C2_STEP = 1.7                                                    # c2_two, drawn: she comes a step nearer, foot down after the END of line 10
C5_TURN, C5_GO = (.40, .52), (.72, .80)                          # c5_away, drawn (clues._going), parts of the time under the door: the shoe and the bare foot turn; the bare foot and the shoe leave. The far sound is clues.FAR
C5_PASS = (.36, .47, .58, .84, .93)                              # c5_room, parts of the shot: her steps past the windows; she stands at the near one between .60 and .80
RUN_FIRST, RUN_STEP = .13, 1.05                                  # c10_run: her first step, and how long one takes
FALL, HER_COMING, BEND, SNAP = .7, (1.17, 2.55), 3.05, 5.9        # c10_fall, drawn (hunt.c10_fall): he falls; her last two steps; she bends down over him, until 5.55; the cord snaps tight
SPRAY, TRUNK, WOODEN, SLIP, SHOE = (.68, .80, .91, 1.04, 2.98, 3.10), 1.04, (1.62, 1.86, 2.10, 2.34, 2.58, 2.80), 2.88, 3.7   # c10_drag, drawn (of 4.2 s): splashes; he hits the trunk and it rolls; his feet on it; he slips; her one slow step
OVER, LAND, LEAVE, FALLING = 1.35, 2.20, 2.62, 2.8               # c10_stride, drawn: the bare foot passes over him, comes down on the left bank; the shoe leaves the right bank; drops fall from it
GLINT = 1.15                                                     # c10_glint, drawn: the buckle at its brightest
HAUL = (.3, .8)                                                  # c10_wait, drawn: two hauls up the bank. The rest of the shot follows the voice, as chase2.c10_wait does
BRASS = .70                                                      # c11_water, drawn: the small glint, after the END of line 108

def load(f, ss=0, d=None, af='anull'):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(d)] if d else []) + ['-i', f, '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2).copy(); assert len(x), f'{f} has nothing at {ss} s'; return x
def X(n, ss=0, d=None, af='anull'): return load(WHERE.get(n, f'{D}/sfx/') + n + ('.wav' if n == 'pw_hum' else '.mp3'), ss, d, af)
def rms(x, db): a = np.abs(x).max(1); return x * np.float32(10 ** (db / 20) / np.sqrt(np.mean(x[a > .02 * a.max()] ** 2)))
def put(bus, x, at, db=None, fi=.01, fo=.05, pan=0):   # lay a recording on a bus at a second, at an RMS level in dB, with fades
    x = rms(x, db) if db is not None else x; n = len(x); r = np.arange(n, dtype=np.float32) / SR; e = np.minimum(1, np.minimum(r / max(fi, 1e-3), r[::-1] / max(fo, 1e-3)))[:, None]
    x = x * e * np.float32([1 - max(0, pan), 1 + min(0, pan)]); a = round(at * SR); s = max(0, -a); m = min(n, len(bus) - a)
    if m > s: bus[a + s:a + m] += x[s:m]
def loop(bus, x, a, b, db, fi=2, fo=2, cf=3):   # a bed from second a to b; a short recording repeats with a crossfade, so no seam
    x = rms(x, db); n = round((b - a) * SR); c = round(cf * SR); u = np.linspace(0, np.pi / 2, c, dtype=np.float32)[:, None]; out = np.zeros((n + len(x), 2), np.float32); p = 0
    while True:
        y = x.copy()
        if p: y[:c] *= np.sin(u)
        if p + len(x) < n: y[-c:] *= np.cos(u)
        out[p:p + len(y)] += y; p += len(x) - c
        if p + c >= n: break
    put(bus, out[:n], a, None, fi, fo)

VOICE = 'highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=5:release=90,'
WIRE = lambda lo, hi: f'highpass=f={lo},highpass=f={lo},acompressor=threshold=-28dB:ratio=5:attack=3:release=80:makeup=2,equalizer=f=1500:t=q:w=1:g=3,lowpass=f={hi},lowpass=f={hi}'   # an old telephone line
CH = dict(hor=(-17, VOICE + 'equalizer=f=3200:t=q:w=1.2:g=2', 0),                                                   # dry and close
          phone=(-17.5, WIRE(300, 3000), -.18), phone2=(-19.5, WIRE(300, 2400), .18),                              # his own voice, in the receiver: a little to its side
          line=(-21, WIRE(350, 2800) + ',equalizer=f=2200:t=q:w=1:g=3,aecho=0.9:0.5:61|97:0.14|0.08', -.1),        # Elsie, far down the line, every word clear
          headset=(-18, 'highpass=f=150,acompressor=threshold=-26dB:ratio=4:attack=4:release=90,equalizer=f=350:t=q:w=1:g=2,lowpass=f=4200', .12),   # Edith's first line
          edi=(-17.5, VOICE + 'equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=1.5', 0),                 # then full and close
          els=(-18.5, VOICE + 'highpass=f=130,equalizer=f=3000:t=q:w=1.2:g=1,aecho=0.9:0.5:13|23:0.12|0.07', 0),   # in the phone box: small room
          pel=(-18, VOICE + 'lowpass=f=8000,aecho=0.9:0.5:23|37|53:0.16|0.11|0.07', .1))                            # in the doorway: a little room
DUCK = (109, 94, 96, 79, 80, 95, 81)   # lines in and around the hunts: everything else 8.9 dB down
CHASE, CREEP, HIGH, TAP = 6.5, 1, -2.5, -4.5   # the hunts' music. +6.5 with drums and +1 without make it 4 to 5 dB louder than in the third version, because it has less sub-bass now and a phone plays all of it; the octave above; the wooden tap on every drum
LOUD = (96, 110, 111, 112); CLOTH = (111, 112)   # the receiver speaks into a silent room, far too loud; twice he smothers it, .55 s in: earlier, "on" was heard as "them"
MOOD = dict(quiet=-2, tender=-2, scared=1)   # quiet lines step back, frightened ones come nearer; not the far end of the line and not the four loud ones, they have their level already
def voices(film, N):
    vo = np.zeros((N, 2), np.float32)
    for i, (l, v, t) in enumerate(zip(film.LINES, film.VO, film.T0)):
        if v['file']:
            db, af, pan = CH['headset' if i == 38 else l.get('fx') or l['who']]
            x = rms(load(f"{D}/voice/{v['file']}", af=f"aresample=48000,volume=0:enable='lt(t,{v['mute']})',{af},apad=pad_dur=0.25"), db + (5 if i in LOUD else 0 if l.get('fx') == 'line' else MOOD.get(l.get('emo'), 0)))
            if i in CLOTH: y = np.apply_along_axis(lambda c: np.convolve(c, np.hanning(144) / np.hanning(144).sum(), 'same'), 0, x) * .5; k = np.clip((np.arange(len(x)) / SR - .55) / .1, 0, 1)[:, None]; x = (x * (1 - k) + y * k).astype(np.float32)
            put(vo, x, t, None, .004, .02, pan)
    return vo

def cues(film, bed, fx, mu):
    S, LEN = film.S, film.LEN; E = lambda n: S[n] + LEN[n]; lp = lambda f: f'lowpass=f={f}'; at = lambda n, k: S[n] + k * LEN[n]
    def said(i): assert not film.LINES[i].get('cut'), f'cue on cut line {i}'; return i
    s = lambda i, o=0.: film.s(said(i), o); e = lambda i, o=0.: film.e(said(i), o); w = lambda i, n: film.w(said(i), n, 0)
    B = lambda x, a, b, db, *r, **k: loop(bed, x, a, b, db - 8 * (x is lane or x is lamp) - 3 * (x is dead), *r, **k)   # the phone hum and the lamps' buzz 8 dB down, the wind in the rooms 3 dB: the director found them too loud
    dice = np.random.default_rng(41)
    def V(x, t, db, *r, **k): j = dice.uniform(-.04, .04); q = np.arange(int(len(x) / (1 + j)) - 1) * (1 + j); i = q.astype(int); f = (q - i)[:, None].astype(np.float32); F(x[i] * (1 - f) + x[i + 1] * f, t, db + dice.uniform(-1.5, 1.5), *r, **k)   # like F for sounds that come again and again: never twice the same
    F = lambda *a, **k: put(fx, *a, **k); slow = lambda k, f: f'aresample=48000,asetrate=48000*{k},aresample=48000,{lp(f)}'
    # ---- the line: a real mains hum without its lowest octave, a breath of crackle, never quite the same level twice
    q = X('pw_hum', af='highpass=f=150,highpass=f=150,lowpass=f=700,lowpass=f=700'); h = np.zeros((47 * SR, 2), np.float32); loop(h, q, 0, 47, -45, .01, .01, 1); t = np.arange(len(h)) / SR
    h = h * (1 + .3 * np.sin(t * 2 * np.pi * 3 / 47) + .22 * np.sin(t * 2 * np.pi * 5 / 47 + 1))[:, None].astype(np.float32); c = X('crackle', .5, 9.5, 'highpass=f=400,lowpass=f=2200'); lane = np.zeros_like(h); loop(lane, c, 0, 47, -57, .1, .1, 1.5); lane += rms(h, -45)
    def line(a, b, db=-44, fi=1.5, fo=1.5): B(lane, a, b, db, fi, fo)
    lamp = X('pw_hum', af='aresample=48000,asetrate=48000*1.52,aresample=48000,highpass=f=250,highpass=f=250,lowpass=f=1100,lowpass=f=1100')[:4 * SR]; dead = X('wind_trees', 0, 48, 'highpass=f=60,' + lp(420))
    snow = X('wind', 0, 46, lp(1500)); trees = X('wind_trees', 0, 48, 'highpass=f=60,' + lp(1400)); rain = X('rain_out', 0, 100, lp(4000)); hut = X('rain_shelter', 0, 78, lp(4500)); pane = X('rain_bus', 0, 100, lp(2200)); river = X('river', 0, 24, lp(700)); tick = X('clock_tick', 1., .3, lp(3000)); pool = X('lap', 5, 22, 'highpass=f=120,' + lp(1300))
    fog = lambda a, b, db=-42, fi=1.5, fo=1.5: (B(snow, a, b, db, fi, fo), B(trees, a, b, db - 2, fi, fo))                                    # outside
    box = lambda a, b, fi=.4, fo=.4: (B(dead, a, b, -45, fi, fo), B(lamp, a, b, -55, fi, fo))                                                 # inside the box: the wind behind glass, the lamp
    dust = lambda a, b, fi=.6, fo=.6: B(dead, a, b, -46, fi, fo)                                                                              # the exchange now
    desk = lambda a, b, wet=1, fi=.25, fo=.25: (B(lamp, a, b, -54, fi, fo), wet and (B(pane, a, b, -41, fi, fo), B(river, a, b, -45, fi, fo)))   # the exchange then
    booth = lambda a, b, fi=.25, fo=.25: (B(hut, a, b, -39, fi, fo), B(pane, a, b, -43, fi, fo))                                              # the new box in the rain
    def ring(a, b, db, f=700, k=.86, fo=.5):   # the bell, low and muffled, as if it rang under water; every 3 s, like the bell in the picture
        x = X('bell', .04, 3., f'highpass=f=150,aresample=48000,asetrate=48000*{k},aresample=48000,{lp(f)},{lp(f)}'); y = np.zeros((round((b - a) * SR), 2), np.float32); q = 0
        while q < len(y): m = min(len(x), len(y) - q); y[q:q + m] += x[:m]; q += 3 * SR
        F(y, a, db, .02, fo)
    walk = X('leaves', 1, 18.8, 'highpass=f=150,' + lp(3200)); step = lambda k: X('steps', (.2, .62, .98, 1.27)[k % 4], .3, lp(3500))
    lift = lambda t, db=-30: F(X('rotary', 5.2, .5, lp(4000)), t, db, .005, .25); down = lambda t, db=-29, f=4000: F(X('rotary', 22.1, .75, lp(f)), t - .37, db, .01, .3)   # it lands at t
    click = lambda t, db, f=5000: F(X('click', 9.755, .5, 'highpass=f=90,' + lp(f)), t - .02, db, .002, .3)
    relay = lambda t, db=-38, pan=0, k=1.: V(X('toggle', .66, .2, slow(k, 2600)), t, db, .003, .1, pan)
    row = lambda t, i=0, db=-29: V(X('relay_row', 0, .11, slow((.92, 1., .86, 1.05)[i % 4], 3600)), t - .03, db, .003, .04, (-.35, .25, -.1, .4)[i % 4])   # a row of lamps: the relays of a real telephone exchange
    plug = lambda t, db=-31, pan=0: (F(X('plug', .37, .15, 'highpass=f=100,' + lp(4500)), t - .05, db, .004, .03, pan), F(X('wood1', 0, .3, lp(700)), t, db - 3, .002, .15, pan))
    WIREY = 'highpass=f=350,highpass=f=350,lowpass=f=2300,lowpass=f=2300,equalizer=f=1400:t=q:w=1:g=3'
    small = lambda n, t, db, pan, k=1.: F(X('small_' + n, 0, None, f'aresample=48000,asetrate=48000*{k},aresample=48000,{WIREY},aecho=0.9:0.5:83|131:0.18|0.1,apad=pad_dur=0.3'), t, db, .02, .2, pan)   # one of the hanging receivers
    def tiny(i, a, b, t, db):   # words a to b of a recorded line, out of the receiver
        v = film.VO[said(i)]
        if v['file']: t0 = max(0, v['words'][a][1] - .04); F(load(f"{D}/voice/{v['file']}", t0, v['words'][b][2] + .1 - t0, WIREY), t, db, .02, .08)
    def drop(u, db, i, p):   # a cable lets go of the board: soft rubber, then its plug on the floor
        F(X('rubber2', 1.15 + .1 * (i % 3), .55, slow(.8, 1500)), u - .3, db - 5, .15, .05, p); F(X(('wood2', 'thud', 'wood1')[i % 3], 0, .4, slow(.8 + .05 * (i % 4), 900)), u + .7, db, .003, .25, p); relay(u, db - 6, p)
    hands = lambda t, db=-37, o=1.6, d=.9, f=2800, fi=.2, fo=.4, pan=0: F(X('cloth', o, d, lp(f)), t, db, fi, fo, pan)   # sleeve, jacket, knees
    drip = lambda t, db=-36, pan=0: V(X('plop', .33, .25, slow(1.5, 2400)), t, db, .003, .15, pan)
    knock_ = lambda t, db, k=.7, f=900: (V(X('wood2', 0, .4, slow(k, f)), t, db, .003, .25), F(X('steps', .62, .3, lp(1500)), t, db - 4, .003, .1))   # a sneaker, or a knee, on the fallen pole
    # ---- the hunt. Her walk is one sound all through the film: a wet shoe, then a softer bare foot
    def her(t, bare, db, f=2400, pan=0, wood=0):   # the foot comes down at t
        n, o, d, k = (('shoe', 5.60, .5, .62), ('bare', 3.92, .3, .62), ('shoe_wood', 4.46, .3, .66), ('bare_wood', 2.55, .3, .6))[bare + 2 * wood]; db -= 3 * bare
        V(X(n, o - .06, d, f'highpass=f={(90, 340, 110, 260)[bare + 2 * wood]},' + slow(k, f * (1 - .1 * bare))), t - .06 / k, db, .02, .3, pan); F(X('thud', 0, .5, 'highpass=f=190,' + slow(.6, 800)), t, db - 4, .004, .4, pan)   # the foot, and the weight on it
        if wood: F(X(*(('bare', 4.36) if bare else ('shoe', 3.33)), .3, slow(.75, f)), t + .02, db - 8, .03, .2, pan)   # it is wet
    splash = [X('run_mud', o - .04, .3, 'highpass=f=120,' + lp(3400)) for o in (.56, 2.52, 3.34, 4.16, 4.94, 1.72)]
    def run(a, b, p, db):   # his feet in wet leaves, one step every p seconds, as they are drawn
        for n in range(max(0, int(np.ceil((b - a) / p)))): V(splash[n * 5 % 6], a + n * p - .04, db - 1.5 * (n % 2), .006, .14, (.12, -.12)[n % 2])
        F(X('leaves', 8, 12, 'highpass=f=180,' + lp(3000))[:round((b - a) * SR)], a, db - 8, .2, .08)
    strings = X('cello', 2, 23, f'aresample=48000,asetrate=48000*1.0166,aresample=48000,highpass=f=140,{lp(1100)}'); low = X('bass_bow', .4, 8.6, 'highpass=f=100,' + lp(900)); half = X('bass_bow', .4, 8.6, 'highpass=f=120,' + slow(1.0595, 800)); skin = X('bass_drum', 0, 1.6, 'highpass=f=95'); wood = X('wood2', 0, .4, slow(.5, 650)); high = X('cello', 2, 23, f'aresample=48000,asetrate=48000*2.0332,aresample=48000,highpass=f=300,highpass=f=300,lowpass=f=900,lowpass=f=900'); tap = X('wood1', 0, .2, 'highpass=f=300,' + slow(.9, 1900))
    def hunt(a, b, d0, d1, p0=0, p1=0, fi=1.5, fo=.04, sour=0):   # bowed cello and double bass, a drum skin and wood; it grows from d0 to d1 dB and stops at b. Without words a chase is as loud as the talk or louder
        n = round((b - a) * SR); y = np.zeros((n, 2), np.float32); loop(y, strings, 0, b - a, -3, fi, fo, 4); loop(y, low, 0, b - a, -9, fi, fo, 2.5); loop(y, high, 0, b - a, HIGH, fi, fo, 2.5); t = 0.   # high: the same cello an octave up, so a phone plays the hunt too
        if sour: loop(y, half, 0, b - a, -17, fi * 2, fo, 2.5)
        while p0 and t < b - a - .3: put(y, skin, t, -9, .002, .5); put(y, wood, t, -11, .002, .15); put(y, tap, t, TAP, .002, .08); put(y, skin, t + .27, -14, .002, .5); put(y, tap, t + .27, TAP - 5, .002, .08); t += p0 + (p1 - p0) * t / (b - a)
        put(mu, y * (10 ** (np.linspace(d0, d1, n, dtype=np.float32) / 20 + (CHASE if p0 else CREEP) / 20))[:, None], a, None, .02, fo)
    swish = lambda t, db=-33, p=.5: F(X('bush', 4 + 3 * (t % 5), .5, 'highpass=f=150,' + lp(1500)), t - .22, db, .18, .25, p)   # a trunk tears past the lens
    # ---- 1 thirteen minutes past three: his ear against the receiver, and something goes past outside
    box(0, S['c2_road'] + .5, .05); line(0, S['c2_road'] + 1.5, -43, .15, 2); [her(1. + 1.55 * i, i % 2, -42, 750, .5 - .33 * i) for i in range(int((LEN['c1_ear'] - 1.2) / 1.55) + 1)]; ring(S['c1_box'] + .1, S['c1_box'] + 2.2, -36, 600)
    [F(tick, S['c1_clock'] + 1.55 * k + .5 + q, -34 - g - 3 * k, .002, .1) for k in range(int((LEN['c1_clock'] - 1) / 1.55) + 1) for q, g in ((0, 0), (.3, 7))]   # the second hand tries, and stays where it is
    # ---- 2 two of me
    fog(S['c2_road'] - .5, S['c2_joke'] + .2, -40, 2, .5); box(S['c2_joke'] - .2, S['c2_rain'] + .3); line(S['c2_road'], S['c2_joke'], -50, 1, 1); line(S['c2_joke'] - .6, S['c2_rain'] + .5, -43, .8, 1.5)
    her(e(10, C2_STEP), 0, -38, 1500, -.2)   # one soft step outside; he doesn't hear it
    B(rain, S['c2_rain'] - .4, S['c2_who'] + .6, -41, .8, 1.2); put(mu, X('sad_piano', 11., 9.7), S['c2_rain'] + .4, -34, .02, 3.5); box(S['c2_who'] - .3, S['c3_wait'] + .1, .4, .1); line(S['c2_who'] - .5, S['c3_wait'] + .15, -43, 1.5, .1)
    # ---- 3 something only I would know. Outside, somebody shifts her weight: the first two steps of hers
    a, b = S['c3_wait'], E('c3_wait'); fog(a, b, -42, .1, .1); her(a + .75, 0, -39, 900, -.35); her(a + 2., 1, -38, 900, -.3); F(X('tree', 1.7, 1., lp(1200)), a + 1.3, -44, .2, .4, .3)
    box(b - .1, S['c3_door'] + .6, .1); line(b - .1, S['c3_door'] + .5, -43, .3, 1.); B(lane, b, s(18), -45, .2, .2)   # and the line leans in
    hands(S['c3_refl'] + .35); F(X('rubber', .8, .8, slow(.7, 1300)), at('c3_cord', .35), -41, .2, .3)
    a = S['c3_pull']; back, glass = max(a + 1.2, s(101, -1.55)), s(101, -.07); [F(X('rubber2', 1.05, .9, slow(.8, 1800)), a + q * (back - a), -33, .1, .2, .2) for q in (.05, .43)]   # as pbox.c3_pull draws it
    F(X('rubber', .8, .8, slow(.55, 900)), back - .6, -36, .3, .05); F(X('rubber2', 1.05, .5, slow(1.25, 2600)), back, -28, .02, .15); F(X('rubber', .8, 1.2, slow(.6, 1500)), back + .3, -35, .3, .2, .1)   # the other end pulls back; he holds against it
    F(X('rubber2', 1.05, .5, slow(1.1, 2600)), glass - .18, -29, .02, .15); F(X('palm', 0, .9, lp(1400)), glass, -27, .005, .4); F(X('glass', .07, .3, slow(.6, 1500)), glass, -39, .01, .2); F(X('rubber', .8, .8, slow(.5, 1300)), e(101, .1), -42, .3, .3, -.1)   # and has his hand at the glass; the cord stays tight
    K = lambda q: at('c3_card', q); F(X('newspaper', .2, .8, slow(.8, 2200)), K(.13), -37, .2, .2); F(X('newspaper', .5, .9, lp(2600)), K(.33), -34, .1, .15); [F(X('snip', .1, .2, lp(2800)), K(q), -40, .003, .12) for q in (.25, .46)]; hands(K(.72), -36)   # it holds at the first nail, then gives; into his pocket
    o = at('c3_door', .12); F(X('box_door', 1.15, .7, lp(2500)), o, -31, .02, .3); F(X('creak', 1., .5, lp(1500)), o + .25, -40, .1, .2); q4 = w(93, 4) + .25; fog(o, q4, -40, 1.2, q4 - S['c4_quiet']); line(S['c3_door'], q4, -48, 1, 2)
    # ---- 4 the cord: a trail, a print, three numbers
    F(walk[:round((S['c4_tracks'] + 1. - S['c4_walk']) * SR)], S['c4_walk'], -36, .5, .4); F(X('rubber', .8, .8, slow(.6, 900)), at('c4_walk', .5), -43, .2, .3, .5); F(X('tree', 3.4, .9, lp(1100)), at('c4_walk', .8), -43, .1, .5, -.5)
    t = w(99, 7) - .15; hands(t - .2); B(pool, t, E('c4_tracks') + .1, -44, .5, .3); F(X('leaves', 5, .5, lp(2000)), t + .9, -39, .1, .2)   # water still runs into it
    a, b, t = w(102, 5) - .2, w(102, 6) - .1, S['c4_poles']; [hands(t + .35 + .55 * i, -35, 1.6 + .2 * i, .5, 3200, .1, .2, (-.15, .15)[i % 2]) for i in range(int((a - t - .5) / .55))]; F(X('hook', .1, .4, slow(.7, 2400)), a - .15, -41, .004, .3)
    B(pool, b, S['c4_behind'] + 1, -39, .8, 2.)   # the hollow of pole 41
    z = LEN['c4_cross'] / 8; a = S['c4_cross']
    [F(X('leaves', 5 + 2 * i, .4, lp(2000)), a + q * z - .08, -37 - i % 2, .06, .2) for i, q in enumerate((.3, .6, .9))]; [knock_(a + q * z, -35 - i % 2) for i, q in enumerate((1.3, 1.62, 1.94, 2.26, 2.58, 6.1, 6.6, 7.1, 7.6))]; F(X('creak_slow', 2.5, 1.7, slow(.45, 900)), a + 1.4 * z, -40, .5, .6); F(X('creak_slow', 11.2, 1.6, slow(.42, 1000)), a + 2.65 * z, -30, .3, .8); F(X('tree', 1.7, .9, lp(1600)), a + 3.05 * z, -31, .03, .4)
    F(X('swirl', .1, 1.8, slow(.7, 1800)), a + 3.1 * z, -31, .05, .8); knock_(a + 4.5 * z, -26, .5, 700); F(X('swirl', .3, 1.6, slow(.6, 1400)), a + 4.55 * z, -35, .05, .8); hands(a + 5.5 * z, -38)
    a = S['c4_below']; z = LEN['c4_below'] / 6.5; free = a + 5.67 * z; hunt(at('c4_cross', .33), free, -46, -33, fi=3, fo=.5)
    for t, d in ((a + 1.5 * z, 0), (a + 3.07 * z, 3)): F(X('rubber', .8, .8, slow(.5, 900)), t - .7, -37 + d, .5, .05); F(X('dip', .75, 1.4, slow(.8, 1500)), t - .08, -30 + d, .04, .9); F(X('plop', .33, .6, slow(.6, 1300)), t, -29 + d, .005, .4)
    knock_(a + 2.55 * z, -29, .5, 700); knock_(a + 3.15 * z, -28, .5, 700); B(X('lap', 5, 22, 'highpass=f=70,' + lp(380)), a + 3.6 * z, free + .3, -33, .6, .3); F(X('plop', .33, 1.2, slow(.8, 2200)), free - .1, -28, .005, .7); F(X('rubber2', 1.05, .5, slow(.9, 1800)), free, -35, .02, .3)   # his ears go under with his eyes; then the cord is free
    a = S['c4_over']; z = LEN['c4_over'] / 3.2; [knock_(a + q * z, -32) for q in (.24, .42, .62)]; F(X('tree', 3.4, .8, lp(1500)), a + .6 * z, -34, .02, .4); F(X('thud', 0, .5, lp(1200)), a + 1.08 * z, -26, .003, .3); F(splash[1], a + 1.05 * z, -28, .005, .2); F(X('swirl', .1, 1.8, slow(.6, 1200)), a + .75 * z, -36, .1, 1.2, -.4); hands(a + 1.7 * z, -38)
    a = S['c4_behind']; F(walk[round(2.3 * SR):round((2.3 + e(25, .3) - a) * SR)], a, -39, .4, .12); F(walk[round(6 * SR):round(8 * SR)], S['c4_pole'] - .9, -40, .4, 1.4, .4)   # he goes; the pole does not
    F(X('creak_slow', 5.6, 1.4, slow(.4, 700)), at('c4_pole', .42), -37, .4, .9); F(X('cloth', 1.6, 1.3, slow(.6, 1200)), at('c4_pole', .64), -42, .4, .6); her(E('c4_pole') - .55, 0, -36, 1000, .1); her(E('c4_pole') + .75, 1, -39, 900, .1)
    # the receivers: they talk, one cord follows him, and then they stop, one after another
    a = S['c4_hang']; k = a - 1.7; n = 0
    while k < S['c4_quiet'] + .9: F(X(('wood1', 'wood2', 'wood1', 'wood3')[n % 4], 0, .4, slow((.8, .7, .9, .62)[n % 4], 1400)), k, -33 - (3 if k > s(29) - .5 else 0) - (n % 3), .002, .25, (-.3, .45, .1, -.55)[n % 4]); k += (.38, 1.7, .9, 2.6, 1.3)[n % 5] * (1 if k < s(29) else 1.6); n += 1
    z = (s(29, -.4) - a - 1.) / 5.2; WHO = (('hello1', -.6, 0, 1), ('hello2', .55, -2, 1.04), ('who1', -.2, 0, .97), ('hello4', .75, -3, 1), ('hello3', -.75, -2, .95), ('who2', .3, -3, 1.02)); [small(n, a + 1. + i * z * .86, -30 + g, p, k) for i, (n, p, g, k) in enumerate(WHO)]
    t = S['c4_empty'] + .30 * (s(32) - S['c4_empty']); F(walk[round(9 * SR):round((9 + t - .5 - S['c4_empty']) * SR)], S['c4_empty'], -39, .3, .3); hands(t + 1., -40); [F(X('rubber', .8, 1.2, slow(.5, 1300)), t + q, -40 - i, .5, .7, .2) for i, q in enumerate((.6, 2.7))]; F(X('wood1', 0, .4, slow(.6, 700)), s(32, -.35), -38, .003, .3); F(X('snip', .2, .15, lp(2600)), s(32, -.3), -40, .003, .1, .2)   # it sinks to his ear, two bare copper ends, and stops
    a = S['c4_quiet']
    for i, (n, p, g, k) in enumerate(WHO):
        stop = a + .7 + (q4 - a - .7) * i / 5; t = max(e(32, .35), a - 1.6) + .31 * i; t = min(t, stop - .5); x = X('small_' + n, 0, None, f'aresample=48000,asetrate=48000*{k},aresample=48000,{WIREY},apad=pad_dur=0.45'); y = np.zeros((round((stop - t) * SR), 2), np.float32)
        for q in range(0, len(y), len(x)): y[q:q + len(x)] += x[:len(y) - q]
        F(y, t, -35 + g * .6, .3, .05, p); F(X('wood1', 0, .3, slow(.7, 1200)), stop, -37, .003, .2, p)
    # ---- the hunt: nothing at all; the phone; and then he runs
    F(X('creak_slow', 5.6, .9, slow(.42, 650)), s(110, .5), -40, .15, .6); go = e(109, -.12); hands(w(109, 1) + .05, -34, d=1.1, f=3200, fi=.15)
    def clear(t):   # no step of hers on "It", "for" and "mine" of line 94
        for n in (0, 3, 7, 11):
            a, b = (film.T0[94] + q for q in film.VO[94]['words'][n][1:]); t = b + .16 if a - .5 < t < b + .16 else t   # a step begins a tenth before it lands and rings for half a second
        return t
    a, T = S['c4_run'], LEN['c4_run']; j = a + .465 * T; hunt(go, S['c4_feet'] + .5, -20, -35.5, 1.05, .8, .4, .45); run(go, j, .2, -31.5); run(j + .46, S['c4_feet'] + .2, .2, -32); F(X('thud', 0, .5, lp(1000)), j + .46, -29, .003, .3); F(X('leaves', 15, .8, lp(3000)), j + .44, -31, .02, .4)   # over the log
    for i, q in enumerate((.16, .33, .50, .67, .84)): swish(a + q * T, -34 + i, (-.5, .5)[i % 2]); her(clear(a + q * T + .5), i % 2, -33 + 2.2 * i, 1500 + 250 * i, -.35 + .06 * i)
    t = S['c4_feet']; run(t + .10, t + .35, .17, -26); [F(splash[i], t + .5 + .2 * i, -37 - 5 * i, .006, .15, .5) for i in range(3)]   # he is through
    a = t + .36 * LEN['c4_feet']; her(a, 0, -22.5, 3600, -.1); her(a + 1.25, 1, -19.5, 3400, .1); B(pool, a + .3, S['c4_near'], -39, .5, .1)
    shut = at('c5_shut', .15); a, i = S['c4_near'], S['c5_ivy']; t = i + 1.4; hunt(a - .02, shut, -30, -25, .72, .56, .03, .03, 1); run(a, i, .176, -27); run(i, i + 1.65, .176, -27); her(e(96, .16), 0, -22.5, 2600, 0); her(i + .75, 1, -22.5, 2200, -.4); her(i + 1.5, 0, -22.5, 2200, -.3); F(X('creak', 3.4, .5, lp(1800)), t, -31, .03, .2, .2); [F(step(k), i + 1.68 + .19 * k, -31 - 2 * k, .004, .08) for k in range(2)]; fog(go, shut, -39, .4, .03)
    # ---- 5 the door
    from clues import KNOCKS, JAM, FAR; K = lambda q: at('c5_shut', q)
    F(X('door_slam', 5.0, 1.4, lp(3200)), shut - .05, -23, .01, .8); F(X('thud', 0, .5, lp(900)), shut + .02, -25, .003, .3); F(X('plank', .08, 1.2, lp(3000)), K(.22), -30, .003, .3); F(X('broom', .1, .5, lp(2600)), K(.32), -30, .003, .2); F(X('floor', .72, .5, lp(1600)), K(.32) + .05, -33, .02, .2)
    her(K(JAM + .085), 0, -33, 1000, 0, 1); her(K(JAM + .165), 1, -32, 900, 0, 1); [F(X('knock', o, .26, lp(2200)), K(q) - .07, -25, .004, .1) for q, o in zip(KNOCKS, (0, .27, .53))]   # she waits; three times, politely
    dust(shut, S['c5_hush'] + .1, .03, .3); B(dead, S['c5_hush'], S['c5_away'] + .3, -53, .1, .4); hands(s(111, .36), -33, d=1.3, f=2600, fi=.1, fo=.5)
    F(X('creak_slow', 9.1, 2.2, slow(.4, 620)), e(111, 1.1), -33, .5, .8); F(X('floor', 1.75, .8, slow(.6, 900)), E('c5_hush') - 1.6, -36, .1, .4)   # an ear is leaned against the wood
    a = S['c5_away']; u = s(97, -.55) - a; small('hello4', a + FAR * u, -38, .65); F(X('wood1', 0, .4, slow(.8, 1500)), a + FAR * u + .4, -41, .003, .25, .65)   # far off to the right a receiver talks and knocks against its pole
    [F(X('shoe_wood' if i == 0 else 'bare', 3.55 if i == 0 else 4.36, .3, 'highpass=f=300,' + slow(.55, 1800)), a + q * u, -38 - 2 * i, .05, .3, .15 - .2 * i) for i, q in enumerate(C5_TURN)]; [her(a + q * u + .15, 1 - i, -32 - 2 * i, 1500, .15 + .2 * i, 1) for i, q in enumerate(C5_GO)]; her(a + u + .5, 1, -40, 1000, .6, 1); hands(a + u + .15, -35, d=1.6, f=2600, fo=.5); F(X('floor', .3, .6, lp(1300)), a + u + 1., -37, .02, .3); dust(a, S['c6_desk'] + .5, .4, .6)
    a, T = S['c5_room'], LEN['c5_room']; [(her(a + q * T, i % 2, -38, 1300, .1 + .12 * i), i % 2 or F(X('bush', 4 + i, .7, 'highpass=f=150,' + lp(1300)), a + q * T + .2, -45, .25, .3, .1 + .12 * i)) for i, q in enumerate(C5_PASS)]   # and past the windows, outside
    put_on = at('c5_set', .6) + .3; line(a, put_on, -48, 1.5, .03); t = min(e(33, .55), E('c5_tea') - 1.5); F(X('finger', 1.2, .4, lp(1800)), t - .06, -34, .005, .25); F(X('cup', 3.35, .35, lp(3000)), t + .06, -40, .01, .2)
    [hands(at('c5_coat', q), -36, 1.6 + .25 * i, .7, 2800, .1, .3, -.3 + .2 * i) for i, q in enumerate((.04, .14, .24, .34))]; her(at('c5_coat', .50), 0, -40, 1300, 0); [F(X('hook', .1, .5, slow(.75, 2600)), at('c5_coat', q), g, .004, .35, .3) for q, g in ((.63, -35), (.72, -43))]   # dust off four names; the empty hook. In between one step outside, with her shadow
    a = S['c5_rule']; F(X('newspaper', .2, .7, lp(2400)), a + .7, -37, .1, .3); [F(X('finger', o, .4, lp(2000)), q, g, .005, .2) for o, q, g in ((1.2, a + 2., -39), (3.77, w(34, 13) + .1, -33))]; F(X('newspaper', .5, .5, lp(2400)), w(34, 11) - .2, -38, .1, .2)
    a, g = S['c5_log'], w(104, 3) - 1.2; [F(X('pages_flip', o, .7, lp(3000)), t, d, .05, .3) for o, t, d in ((.3, a + .25, -35), (.9, a + 1.05, -35), (.3, g, -34))]; hands(a + 2.3, -37, 1.9, .7, 2400, .1, .25); F(X('swirl', .3, .4, slow(1.2, 2500)), a + 2.5, -42, .05, .2); F(X('finger', 1.2, .4, lp(2000)), g + 3., -38, .005, .2)   # wet ink; his finger stops at the tear
    # ---- the power: on his stomach, by hand, in the dark
    a, T = S['c5_back'], LEN['c5_back']; [(F(X('palm', 0, .4, lp(900)), a + i * .364, -35, .005, .2, (-.2, .2)[i % 2]), i % 2 == 0 and F(X('drag', 3.4, .5, slow(.8, 1400)), a + i * .364 + .1, -36, .12, .2)) for i in range(int(T / .364))]; F(X('floor', .72, .5, lp(1500)), a + T * .55, -37, .02, .3)   # two drawn steps of his hands
    def twist(a, b, p, db):   # a held step of his hands every p seconds
        for n in range(int((b - a) / p)): F(X('twist', (.40, 1.86, 2.07, 2.54, 2.77)[n % 5], .22, slow(1.3, 3200)), a + n * p, db - n % 2, .01, .08); n % 3 == 0 and F(X('snip', .2, .12, lp(2600)), a + n * p + .05, db - 9, .003, .08)
    twist(w(100, 4), E('c5_wire') - .8, .25, -36); twist(S['c5_join'] + .7, E('c5_join') - .85, 1 / 7, -34); t = E('c5_join') - .8; spark = lambda t, db: F(X('spark', 0, None, 'highpass=f=250,' + lp(3600)), t, db, .002, .06); spark(t, -28); F(X('snip', .2, .3, lp(3000)), t, -32, .002, .15)
    K = lambda q: at('c5_one', q); row(K(.10), 0, -31); row(K(.27), 1, -29); B(lamp, K(.10), K(.21), -46, .05, .1); B(lamp, K(.25), K(.92), -42, .3, .12); relay(K(.75), -37); relay(K(.92), -32); hunt(K(.38), K(.93), -46, -38, fi=1.5, fo=.1)   # far off between the trees she stands in the light
    K = lambda q: at('c5_two', q); [row(K(q), i, -28) for i, q in enumerate((.09, .18, .27))]; B(lamp, K(.09), K(.94), -40, .4, .2); relay(K(.88), -30); F(X('palm', 0, .9, lp(500)), K(.42), -36, .03, .4); hunt(K(.34), K(.93), -39, -33, 1.2, 1.1, fi=.6, fo=.05)
    [her(at('c5_dark', q + .10), i % 2, -29 + (1.5, 2, 1, 0)[i], 1700, -.6 + .4 * i, 1) for i, q in enumerate((.10, .32, .54, .76))]; F(X('twist', .40, .3, lp(2000)), at('c5_dark', .89), -40, .05, .15)   # only the two feet, on the other side of the board
    a = at('c5_three', .12); spark(a - .06, -33); [row(a + .34 * i, i, -31 + .7 * i) for i in range(8)]; [B(lamp, a + .34 * i, E('c5_set') + .5, -54 + i, .3, .8) for i in range(0, 8, 2)]
    hands(S['c5_set'] + .1, -36, d=1.1, f=3500); hands(at('c5_set', .38), -38, 3, .8, 3500); F(X('toggle', .66, .6, lp(4500)), put_on - .03, -28, .003, .15); desk(put_on + .2, S['c5_chair'] + .4, 0, 1.2, .8); F(X('rubber', .8, .8, slow(.5, 800)), e(38, .5), -41, .4, .5, .3)
    # ---- 6 the night desk: lamplight, a cup, plugs, his goodnight
    a, b = S['c6_desk'], S['c6_door']; B(lamp, a - .4, b + .3, -52, 1, .5); B(dead, a - .4, b + .3, -47, 1, .5); put(mu, X('sad_piano_long', .1, b - a), a + .3, -33, .05, 2.5); p = S['c6_plugs']
    F(X('cup', 3.35, .45, lp(4000)), a + .2, -34, .01, .15, .25); plug(a + 5.5, -34, .3); [plug(p + LEN['c6_plugs'] * q, -30, r) for q, r in ((.13, -.3), (.36, .3), (.60, -.15), (.84, .2))]; plug(S['c6_smile'] + 7.6, -35, .3); relay(S['c6_smile'] + 7.65, -37, .3)
    # behind him: no sound but four fingertips. He dives; her two feet; the phone; and she stops
    B(dead, b, S['c7_rain'] + .5, -52, .4, 1.); K = lambda q: at('c6_door', q); [F(X('finger', o, .4, 'highpass=f=450,highpass=f=450,' + slow(.8, 2600)), K(.49 + .10 * i) - .07, -34 - i % 2, .005, .25, .3) for i, o in enumerate((1.2, 3.77, 6.13, 3.77))]; F(X('creak_slow', 5.6, .8, slow(.4, 500)), K(.88), -40, .3, .3, .3)
    K = lambda q: S['c6_dive'] + q * LEN['c6_dive'] / 3.2; [F(step(i), K(q), -33, .004, .1) for i, q in enumerate((.50, .72))]; hands(K(.38), -31, d=.7, f=3200, fi=.05); knock_(K(.75), -32); F(X('thud', 0, .5, lp(900)), K(1.27), -28, .003, .25); hands(K(1.06), -31, d=.5, f=3000, fi=.08); [F(X('palm', 0, .4, lp(1000)), K(q), -31, .004, .2) for q in (1.25, 1.52, 1.80)]; F(X('drag', 3.4, .75, slow(.95, 1500)), K(1.30), -33, .1, .3); hands(K(2.05), -35, 3, .4, 2600, .05, .2)
    on = s(112); hunt(K(.38), on, -38.5, -35.5, 1.15, 1.0, .5, .02)
    for i in range(5): t = at('c6_feet', (4 * i + .6) / 18.6); her(t, (i + 1) % 2, -26 + .8 * i, 3000, -.6 + .26 * i, 1); F(X('floor', .72, .45, slow(.8, 1400)), t + .15, -36, .03, .25, -.6 + .26 * i)
    her(on - .12, 1, -23, 2600, .4, 1); hands(on + .36, -32, d=1.2, f=2400, fi=.08, fo=.5)   # one step more, "Hold on.", and nothing
    K = lambda q: at('c6_bend', q); F(X('shoe_wood', 3.55, .35, slow(.55, 1600)), K(.20), -32, .05, .3, .4); F(X('floor', 1.75, .8, slow(.6, 1200)), K(.24), -31, .05, .4, .4); F(X('cloth', 1.6, 1.9, slow(.6, 1100)), K(.36), -37, .4, .7, .3); [F(X('palm', 0, .5, 'highpass=f=110,' + slow(.8, f)), K(.57) + q, g, .01, .3, .1) for q, g, f in ((0, -36, 2000), (.16, -34, 1700), (.36, -30, 1500))]
    row(K(.72), 0, -25); F(X('cloth', 1.6, 1.5, slow(.6, 1000)), K(.78), -39, .3, .6, .3)
    [drip(S['c6_under'] + .95 + 2.6 * i, -36, (-.5, -.3, -.4)[i % 3]) for i in range(int((LEN['c6_under'] - 1.1) / 2.6) + 1)]   # water from her hem
    from hide import TURN; k, z = w(113, 5) - .3, e(113, .15); g = lambda q: z + .6 + q * (S['c7_rain'] - z - .6)   # as hide.c6_under draws it
    hands(k + .12, -34, d=1.4, f=2600, fi=.1, fo=.6); F(X('shoe_wood', 3.55, .35, slow(.45, 1600)), g(TURN[0]), -34, .06, .35, .3); F(X('bare', 4.36, .3, slow(.55, 1700)), g(TURN[1]), -37, .05, .25, .3); her(g(.86), 0, -34, 1500, .45, 1); F(X('floor', 1.75, .8, slow(.6, 1200)), g(.86) + .1, -39, .1, .4, .45)   # he shuts the receiver in, both arms round it, and the hum with it. No sound: her feet turn away, one slow step
    # ---- 7 one line: rain on the windows, rain on the box; each picture has its own room
    gone = e(59, .06); kind = dict(c7_coin=booth, c7_call=booth, c7_forty=booth, c7_boots=booth, c7_rude=booth); line(S['c6_under'], e(113, .15), -48, .6, 1.1)
    for n, m, a, b in film.cut:
        a, b = a / film.FPS, b / film.FPS
        if n[:3] == 'c7_' and n not in ('c7_dust', 'c7_hand', 'c7_under'): kind.get(n, desk)(a - .12, gone if n == 'c7_plug' else b + .12, *(() if n in kind else (1,)), 1.2 if n == 'c7_rain' else .25, .012 if n == 'c7_plug' else .25)
    [dust(S[n] - .1, E(n) + .1, .2, .2) for n in ('c7_hand', 'c7_dust')]; B(dead, S['c7_under'] - .1, E('c7_under') + .1, -54, .25, .25); drip(at('c7_hand', .4), -36, -.3); F(X('palm', 0, .5, lp(600)), S['c7_hand'] + .15, -37, .02, .3)
    [her(S['c7_dust'] + .25 + (LEN['c7_dust'] - .75) * (i + .8) / 3, i % 2, -31 - i, 2000, -.2 + .25 * i, 1) for i in range(3)]; hands(S['c7_dust'] + .5, -40, d=.6, f=2200, fi=.1)
    a = S['c7_under'] + .46 * LEN['c7_under']; [F(X('palm', 0, .4, 'highpass=f=110,' + slow(.8, f)), a + q, d, .008, .25, .1) for q, d, f in ((-.05, -40, 2200), (.26, -39, 1900), (.58, -37, 1500))]; [F(X('finger', o, d, 'highpass=f=400,highpass=f=400,' + slow(.8, 2200)), a + q, -42, .1, .2, .05) for q, o, d in ((.75, 1.2, .4), (1.35, 3.77, .36))]   # under Edith's kind voice, as hide.c7_under draws it: fingertips, fingers, palm; it feels its way nearer, twice; then it is still
    a, b, k = w(43, 5), w(43, 15), w(43, 17) - S['c7_line']
    [relay(a + (b - a) * n / 6, -36, (-.5, .5, -.35, .35, -.2, .2, 0)[n], .85) for n in range(7)]; [relay(S['c7_line'] + q, -37, p, .85) for q, p in ((k * .3, -.4), (k + .3, .4), (k + 1.1, .2))]   # the rows go dark, one after another
    a, b = w(43, 28) - .5, max(e(43), w(43, 28) + 1) - .1; [relay(a + (b - a) * (n / 9) ** .8, -43, (-.5, .3, -.1, .5, -.3)[n % 5], 1.05) for n in range(9)]   # and the whole county wants the last line
    F(X('box_door', 1.15, .7, lp(1500)), S['c7_pell'] + .1, -33, .02, .3, .3); F(X('creak', 2.2, .5, lp(1300)), S['c7_pell'] + .7, -41, .1, .2, .3); F(step(0), S['c7_pell'] + .95, -34, .004, .1, .3)
    K = lambda q: at('c7_light', q); F(tick, K(.20), -32, .002, .1); relay(K(.36), -31); B(lamp, K(.36), E('c7_light') + .1, -47, .1, .3); plug(K(.80), -31)   # 3:13, and one lamp
    F(X('coin', .15, .8, lp(4000)), at('c7_coin', .325) - .7, -32, .01, .06); [F(X('wood1', 0, .3, lp(900)), at('c7_coin', q), g, .002, .15) for q, g in ((.33, -33), (.385, -37), (.645, -37))]   # it sticks; she pushes; once more, politely
    a, b = w(47, 8) - .1, w(47, 11) + .3; F(X('rubber', .8, .8, slow(.9, 1500))[:round((b - a) * SR)], a, -41, .1, .2, .3)   # one more stroke on the misty pane
    hands(E('c7_busy') - .6, -42, d=1.15, f=2200, fi=.2, fo=.4, pan=.1)   # her hand sinks with the plug, and comes back to her ear without it
    [relay(t, -40, .35) for t in (S['c7_dear'] + .5, S['c7_busy'] + .5, e(52, .4), S['c7_girl'] + .5)]   # somebody else wants the line
    line(e(58, .3), gone, -47, 1, .012)
    click(gone, -22)   # So I did. One small click, and then nothing at all: no rain, no hum, no room, until she speaks again
    # ---- 8 four minutes
    a = S['c8_man']; plug(a + .55, -29, .2); desk(a + .55, S['c8_rings'] + .3, 1, 2.5, .4); plug(E('c8_man') - .28, -30, -.2); r = S['c8_rings']; booth(r - .2, r + 2.6, .5, 2.); ring(r, S['c8_count'] + .4, -31, 1100, .95, .8); F(X('creak', 1., .4, slow(.7, 1000)), at('c8_rings', .4), -42, .1, .2)
    a, b = S['c8_count'], e(114); u = s(114, -.75) - a; z = E('c8_count') - b; dust(a - .3, S['c8_lost'] + .4); [(F(X('palm', 0, .4, lp(1500)), a + q * u, -36, .005, .2, -.3), hands(a + q * u + .15, -40, 1.6 + .2 * i, .5, 2400, .1, .2, -.25)) for i, q in enumerate((.26, .37, .48, .59, .70))]; hands(a + u - .1, -37, d=1., f=3000, pan=-.2); hands(w(114, 2), -42, d=.5, f=2200, fi=.1, fo=.3)   # as acts_b.c8_count draws it: he crawls out; nobody. She says she never left it; his head turns: an empty chair
    F(X('cloth', 1.6, 1.3, slow(.55, 1300)), b + .12 * z, -40, .5, .8, .15); F(X('rubber', .8, .8, slow(.5, 900)), b + .2 * z, -39, .4, .5, .35); F(X('chair2', 5.65, 1.4, slow(.6, 1300)), b + .57 * z, -31, .3, .8, .15); F(X('bench', 0, 2., slow(.55, 1000)), b + .62 * z, -32, .3, .8, .15); F(X('thud', 0, .5, slow(.5, 600)), b + .92 * z, -33, .03, .5, .15)   # the chair takes a weight
    a = S['c8_years']; b, c = w(65, 5) - .1, w(65, 10) - .1; F(X('pencil', .1, 4, 'highpass=f=200,' + lp(3800))[:round((b - a) * SR)], a, -38, .1, .2); [F(step(k), b + .1 + .3 * k, -36 - k * .5, .004, .1, -.5 + .2 * k) for k in range(max(2, int((c - b) / .3)))]; F(X('plug', .37, .15, lp(3000)), a + 5.15, -33, .004, .05); F(X('snip', .2, .3, lp(3000)), a + 5.15, -36, .002, .15)   # she writes; they go home; the wires are cut
    ring(w(65, 15) - .3, S['c8_lost'] + .3, -41, 500, .8, 1.5); [F(X('rubber', .8, .8, slow(.5, 800)), at('c8_hair', q), -42, .4, .5, r) for q, r in ((.2, -.3), (.6, .3))]
    a = S['c8_lost']; box(a, S['c8_mute'] + .2); lift(a + .3, -33); down(e(66, -.1), -26); fog(S['c8_mute'] - .1, S['c8_sits'] + .3, -42, .5, .5); F(walk[round(3 * SR):round(4.6 * SR)], S['c8_mute'] + .7, -40, .2, .4)   # he calls, and there is only the wind
    dust(S['c8_sits'] - .3, S['c9_cord'] + .3); [F(X('rubber', .8, .8, slow(.5, 900)), at('c8_sits', .05 + .2 * i), -40, .4, .5, .4 - .2 * i) for i in range(4)]; F(X('toggle', .66, .6, lp(3500)), S['c8_us'] + .35, -33, .003, .15); line(S['c8_us'] + .4, S['c9_cord'] + .5, -43, .5, 1)
    # ---- 9 two ends: almost nothing, and she is there
    a = S['c9_cord']; dust(a - .3, S['c9_ends'] + .2, .6, .6); line(a, S['c9_face'], -47, 1, 3); [F(X('rubber', .8, .8, slow(.5, 700)), at('c9_cord', q), -43, .4, .5, r) for q, r in ((.25, -.4), (.65, .2))]
    F(X('drag', 3.4, 1.1, slow(.35, 420)), at('c9_turn', .12), -40, .8, 1.); F(X('bench', 0, 1.8, slow(.5, 500)), at('c9_turn', .45), -40, .5, .8); F(X('boom', .5, 6, lp(180)), S['c9_face'] - .2, -36, 1.8, 3.5)
    line(S['c9_say'] - .5, S['c9_ends'] + .4, -45, 1.5, 1); d = S['c9_dial']; tiny(71, 5, 9, d + .05, -29)
    r = s(72) - d; F(X('dial', .1, .9, slow(.9 / max(.5, .22 * r), 3000)), d + .19 * r, -35, .03, .1); [F(X('dial', 1.24 + .1 * (n % 5), .1, slow(.62, 2600)), d + (.46 + .054 * n) * r, -35, .003, .06) for n in range(10)]   # wound right round, then back, one hole at a time
    F(X('cloth', 1.6, 1.9, slow(.5, 900)), S['c9_lean'] + .4, -40, .6, 1., .2); F(X('creak_slow', 5.6, 1.2, slow(.4, 500)), e(74, -.2), -41, .5, .8, .2); B(lane, e(74, .2), s(75, -.1), -46, .4, .4)   # she bends down to listen with him
    relay(S['c9_lamp'] + .15, -38); B(lamp, S['c9_lamp'], S['c9_ends'] + .3, -48, .3, .4)
    a, b = S['c9_ends'], S['c9_mist']; q = max(a + 1., e(76, .5)); booth(a - .2, q + 1.2, .5, 1.8); fog(q - .3, b + .4, -42, 2, 1); F(X('creak', 1., .4, slow(.7, 1000)), a + 1.2, -42, .1, .2); box(b - .3, S['c10_amber'] + .4); line(a, S['c10_amber'] + .4, -48, 1, 1); put(mu, X('sad_piano', 20.9, min(24, S['c10_amber'] - s(77))), s(77, -.4), -34, .02, 3)
    # ---- 10 the cord goes tight, and the second hunt, bigger than the first
    a, b = S['c10_amber'], S['c10_rise']; dust(a - .2, S['c10_door'] + .2, .6, .2); line(a, S['c10_door'] + .3, -45, .5, .5); tiny(75, 0, 0, a + .35, -28); [relay(at('c10_amber', .16 + .066 * i), -38 - .2 * i, -.4 + .08 * i, .9) for i in range(10)]
    [drop(at('c10_rise', q), -33, i, p) for i, (q, p) in enumerate(((.10, -.6), (.20, .5), (.285, -.4), (.37, .4), (.45, -.7), (.52, .65), (.59, -.25), (.655, .25), (.72, -.5), (.785, .45), (.845, -.3), (.90, .6)))]; F(X('boom', .5, 6, lp(150)), b + .5, -39, 2, 3); [relay(at('c10_rise', q), -36, p, .8) for q, p in ((.04, .3), (.13, -.3), (.215, .2), (.30, -.2), (.43, .3), (.56, 0), (.69, -.3), (.81, .2))]   # row after row of lamps goes out
    snap = e(79, .45); F(X('rubber', 1.2, .42, slow(.8, 2500)), snap - .3, -28, .1, .03); F(X('wood2', 0, .4, slow(.7, 1200)), snap, -30, .002, .25); hands(snap + .1, -31, d=.8, f=3500, fi=.05); F(X('drag', 3.4, .8, lp(1600)), snap + .2, -32, .1, .3); hunt(snap + 1.1, S['c10_door'], -44, -36, fi=1.5, fo=.02)
    fell, tight, still = S['c10_fall'] + FALL, S['c10_fall'] + SNAP, S['c10_stride']; a = S['c10_door']; hunt(a, fell, -23, -24.5, .9, .5, .05, .02, 1); fog(a - .1, fell + .3, -39, .2, .3); line(a, fell, -46, .3, .02); hold = a + .2 * LEN['c10_door']   # it stops when he falls
    [F(step(i), a + .1 + .24 * i, -30, .004, .1) for i in range(5)]; F(X('creak', 1., .5, slow(.8, 1200)), hold, -31, .05, .3); F(X('creak_slow', 9.1, 1.6, slow(.45, 800)), hold + .2, -31, .3, .5, .2); F(X('palm', 0, .6, lp(700)), hold + .3, -31, .005, .3, .3); her(at('c10_door', .51), 0, -23.5, 2200, .3, 1); her(at('c10_door', .85), 1, -21.5, 2600, .2)
    a, T = S['c10_woods'], LEN['c10_woods']; run(at('c10_door', .45), a, .2, -30); run(a, S['c10_run'], .158, -28); [swish(a + q * T, -31, -.5) for q in (.27, .56, .84)]; [her(a + .55 + 1.54 * i, i % 2, -24 + i, 2600, .4 - .15 * i) for i in range(int((T - .5) / 1.54) + 1)]; z = (T - .5) / 7
    [small(n, a + .3 + i * z, -31, p, (1, 1.03, 1, 1, .96, .98, 1.02)[i]) for i, (n, p) in enumerate((('hold1', -.6), ('hold2', .5), ('hold4', -.25), ('hangup', .7), ('hold3', -.75), ('hold2', .25), ('hold1', .6)))]
    a, T = S['c10_run'], LEN['c10_run']; [F(X('drum_roll', .4, 5, 'highpass=f=45,' + lp(700)), q, d, .1, 1.5) for q, d in ((a - .9, -31), (fell - 3.2, -29))]; run(a, fell, .2, -28); n = int((T - RUN_FIRST) / RUN_STEP) + 1; [her(a + RUN_FIRST + RUN_STEP * i, i % 2, -24 + 4 * i / n, 3000) for i in range(n)]; F(X('rubber2', 1.15, .7, slow(.5, 900)), a + .3, -36, .3, .4); [swish(a + q * T, -33, p) for q, p in ((.2, -.5), (.45, .5), (.7, -.5), (.9, .5))]
    a = S['c10_fall']; F(X('thud', 0, .5, lp(1200)), fell + .05, -23, .003, .3); V(splash[1], fell + .02, -24, .005, .2); F(X('leaves', 15, 1., lp(3000)), fell, -30, .02, .5)   # he falls, and everything stops
    fog(fell + .5, tight, -53, 1., .02); [her(a + q, 1 - i, -29 + 5 * i, 2200 + 700 * i, .4 - .1 * i) for i, q in enumerate(HER_COMING)]; F(X('cloth', 1.6, 1.4, slow(.55, 1300)), a + BEND + .2, -40, .6, .9, .2); F(X('creak_slow', 5.6, .8, slow(.42, 900)), a + BEND + 1.1, -43, .4, .6, .2)   # only her steps, coming; then nothing
    F(X('rubber', 1.2, .42, slow(.8, 2500)), tight - .2, -28, .1, .03); F(X('wood2', 0, .4, slow(.7, 1500)), tight, -27, .002, .25); F(X('rubber2', 1.05, .5, slow(1.25, 2600)), tight, -28, .005, .2); hands(tight + .05, -30, d=.8, f=3500, fi=.03); V(splash[2], tight + .04, -27, .006, .25, -.3)   # the cord snaps tight, water flies off it
    a = S['c10_drag']; hunt(tight, still, -26.5, -24, .56, .48, .05, .02, 1); fog(tight, still, -40, .1, .05); B(pool, tight, still, -36, .2, .1)
    G = lambda q: a + q * LEN['c10_drag'] / 4.2; [V(splash[i], G(q), -25 + 2 * (q == TRUNK), .006, .2, (.25, -.1)[i % 2]) for i, q in enumerate(SPRAY)]; [F(X('swirl', .1, 1.2, slow(.8, 2400)), G(q), -30, .03, .5) for q in (TRUNK, SLIP + .1)]; F(X('dip', .75, 1.2, 'highpass=f=150,' + slow(.9, 2600)), G(TRUNK) - .06, -27, .02, .6)
    [knock_(G(q), d, .6, 1300) for q, d in ((TRUNK, -23), (SLIP, -25))]; [V(X('log_roll', o, d, 'highpass=f=90,' + slow(.75, 1700)), G(q), -27, .05, .4, p) for q, o, d, p in ((TRUNK + .05, .45, 1.1, -.2), (1.9, 4.35, .85, .1), (SLIP + .05, 6.75, 1.1, .2))]; F(X('creak_slow', 11.2, 1., slow(.6, 1300)), G(TRUNK) + .2, -33, .1, .3)   # he hits the trunk, and it rolls
    [knock_(G(q), -28 - i % 2, .85, 1500) for i, q in enumerate(WOODEN)]; [V(X('bark', o, .45, slow(.75, 3200)), G(q), -31, .03, .15, -.15) for o, q in ((.05, 1.12), (.45, 1.36), (.85, 3.15), (.05, 3.5), (.45, 3.85))]; her(G(SHOE), 0, -24, 2800, .4)   # knees and hands on bark, a few steps, down again
    a = S['c10_stride']; F(X('cloth', 1.6, 1.9, slow(.5, 1300)), a + OVER - .9, -37, .8, 1.); F(X('wind', 6, 1.6, 'highpass=f=80,' + lp(700)), a + OVER - .8, -39, .75, .8)   # almost nothing: a very long skirt goes over him, and the air it moves
    F(X('dip', .75, 1.6, 'highpass=f=150,' + slow(.6, 2000)), a + LAND - .1, -25, .03, 1., -.2); V(X('bare', 3.86, .35, 'highpass=f=350,' + slow(.45, 2600)), a + LAND - .13, -23, .02, .4, -.25); F(X('thud', 0, .5, 'highpass=f=200,' + slow(.45, 700)), a + LAND, -25, .004, .6, -.2)   # one step, over the whole water
    F(X('shoe', 3.33, .4, 'highpass=f=80,' + slow(.6, 1900)), a + LEAVE - .05, -31, .06, .25, .3); F(X('swirl', .1, 1.2, slow(.6, 1500)), a + LEAVE, -37, .1, .6, .3); [drip(a + FALLING + q, d, .3) for q, d in ((0, -37), (.22, -40), (.5, -42), (.95, -45))]   # the mud lets go of her shoe
    fog(still - .05, S['c10_wait'] + .5, -54, .1, .5); B(pool, a + LAND + .3, S['c10_wait'] + 2.5, -43, .6, 2.); F(X('hook', .1, .35, slow(.5, 1500)), S['c10_glint'] + GLINT, -44, .004, .25)   # rings run out; brass, once, quite small
    a, b = S['c10_wait'], S['c10_in']; fog(a - .3, b + .3, -43, 1.5, .4); line(a - .3, b + .3, -47, 1.5, .4)   # she waits: the line hums, far off
    up, on, after = e(95, .15), s(81, -.57), w(81, 4) - .05; V(splash[0], up + .7 * (on - up), -40, .006, .12, -.05); [(F(X('swirl', .1, 1., slow(.8, 1800)), a + q, -35 - 2 * i, .05, .5), hands(a + q + .05, -35, 1.6 + .3 * i, .7, 2800, .06, .3)) for i, q in enumerate(HAUL)]; F(X('rubber', .8, .8, slow(.6, 1300)), a + 1.05, -42, .2, .3, -.3)   # out of the water; the cord goes slack; and he sees her
    hands(up, -36, d=.9, f=2900, fi=.1); [V(splash[i], on + .1 + .33 * i, -38, .006, .12, -.1 - .08 * i) for i in range(3)]; F(X('rubber', .8, .9, slow(.5, 1300)), on + .85, -41, .4, .5, .1); her(after + 1.38, 1, -32, 2000, .1)   # he goes past her; her head follows; then she does, one step
    i = b; shut = at('c10_in', .60) + .2; hunt(i - .4, shut, -46, -38, fi=.8, fo=.03); fog(i, shut, -42, .3, .03); run(i, at('c10_in', .36), .24, -31); her(i + .55, 1, -27, 2600, .4); her(i + 1.6, 0, -26, 2800, .3); F(X('thud', 0, .5, lp(1000)), at('c10_in', .40), -26, .003, .3)   # no drums any more: she only follows
    F(X('box_door', 4.42, .7, lp(2600)), shut - .08, -26, .005, .4); F(X('rubber', .8, .8, slow(.5, 700)), shut + .4, -40, .2, .3); box(shut, S['c10_hand'] + .1, .05, .1); line(shut + .6, S['c11_clues'], -44, 2, 1)   # the door shuts everything out: only the line
    fog(S['c10_hand'] - .1, S['c10_print'] + .1, -48, .3, .2); F(X('palm', 0, .9, lp(1100)), at('c10_hand', .62), -39, .03, .5); F(X('glass', .07, .3, slow(.6, 1500)), at('c10_hand', .62), -48, .02, .2); box(S['c10_print'] - .1, S['c11_clues'] + .2, .3, .3)
    # ---- 11 where is your other shoe
    a = S['c11_clues']; dust(a - .1, S['c11_ask'] + .1, .3, .2); F(X('hook', .1, .5, slow(.75, 2400)), w(105, 8) + .5, -41, .004, .35, .2); [drip(w(105, 13) + q, -41, .2) for q in (.5, 1.7)]
    a, T = S['c11_shoe'], LEN['c11_shoe']; box(S['c11_ask'] - .1, a + .3, .2, .4); line(S['c11_ask'], a, -46, .5, .8); fog(a, E('c11_shoe') + .1, -51, .6, .4); [drip(a + q * T, -39) for q in (.46, .62)]; F(X('cloth', 1.6, 1.2, slow(.5, 800)), a + .74 * T, -40, .5, .8)   # near silence: she looks at her own feet
    a, b = S['c11_water'], S['c11_know']; B(pool, a - .3, b + .2, -44, .6, .3); fog(a, b + .1, -52, .4, .3); F(X('hook', .1, .3, slow(.5, 1400)), e(108, BRASS), -52, .004, .25); box(b - .1, S['c11_out'] + .3, .3, .5); line(b, S['c11_out'] + .3, -45, 1, .6)   # still black water between two poles; the brass once more, hardly there
    c = S['c11_cord']; B(snow, c - .2, S['c11_hold'] + .2, -40, .4, .5)   # the empty cord in the woods: only wind
    a, b = S['c11_out'], S['c11_hold']; fog(a - .2, b + .3, -42, .5, .5); line(a, b, -50, .5, .5)
    end = E('black'); black = S['black']; box(b - .3, black, .5, .02); line(b - .5, end - .4, -44, 1, 2.2); F(tick, e(85, .7), -37, .002, .1); hands(S['c11_know'] + .8, -39, d=1.2, f=2500, fi=.3, fo=.5); fog(w(85, 9) - .22, S['c11_bent'] + .1, -45, .15, .3)
    q = e(91); z = black - q; dies = q + .5 * z; B(lamp, s(91, -.4), black, -41, 1.2, black - dies); [F(X('bulb', 0, .25, lp(3500)), a, d, .001, .15) for a, d in ((q + .15 * z, -39), (dies + .3 * z, -33))]   # the light buzzes, dips once, and dies away
    for a, b in ((0, gone), (S['c8_man'] + .5, end + 1.)): B(trees, a, b, -56, .05 if a == 0 else 2, .012 if a == 0 else 2)   # soft air under everything; real silence only after the click
    a = S['c12_box']; B(snow, a - .6, film.END, -47, 2.5, 1.); B(trees, a - .6, film.END, -48, 2.5, 1.)   # the last picture: night air, and it goes out in the last second

def mix(TMP, stems=False):
    import film
    os.makedirs(TMP, exist_ok=True); N = film.NF * SR // film.FPS; bed, mu = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); fx = np.zeros_like(bed) if stems else bed   # effects share the bed's bus unless we want to look at them
    cues(film, bed, fx, mu); vo = voices(film, N)
    n = SR // 100; k = np.abs(vo[:N // n * n]).max(1).reshape(-1, n).max(1); k = np.convolve(k, np.ones(12) / 12, 'same'); d = 1 - np.clip(k / .05, 0, 1); q = np.zeros_like(d)
    for i in DUCK: q[round((film.T0[i] - .1) * 100):round((film.T1[i] + .15) * 100)] = 1
    d = np.minimum(d, 1 - q); d, q = (np.convolve(x, np.ones(30) / 30, 'same') for x in (d, q))   # d 0 = somebody speaks: everything else steps back; q 1 = a line in a hunt: it steps back further and stays there for the whole line
    g = lambda deep: np.interp(np.arange(N), np.arange(len(d)) * n + n / 2, 1 - (deep + (.64 - deep) * q) * (1 - d)).astype(np.float32)[:, None]
    if stems:
        for name, x, deep in (('bed', bed, .45), ('fx', fx, .45), ('mu', mu, .5), ('vo', vo, 0)): (x * g(deep)).tofile(f'{TMP}/{name}.f32')
        bed += fx
    del fx; bed *= g(.45); mu *= g(.5); m = bed; m += mu; del mu; m += vo; del vo; m[-1440:] *= np.linspace(1, 0, 1440, dtype=np.float32)[:, None]; raw = f'{TMP}/mix.f32'; m.tofile(raw); del m, bed
    src = ['ffmpeg', '-nostdin', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw]
    lufs = lambda a, *o: float(subprocess.run([*a, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True, check=True).stderr.split('I:')[-1].split()[0]); gain = -14 - lufs(src)
    for _ in range(2):   # the limiter takes a little loudness away; the second pass gives it back
        subprocess.run([*src, '-v', 'error', '-af', f'volume={gain}dB,aresample=96000,alimiter=limit=0.79:level=0:attack=3:release=60:latency=1,aresample={SR},apad=whole_len={N},atrim=end_sample={N}', '-c:a', 'pcm_s16le', f'{TMP}/mix.wav'], check=True)
        gain += (miss := -14 - lufs(['ffmpeg', '-nostdin', '-hide_banner', '-i', f'{TMP}/mix.wav']))
        if abs(miss) < .2: break
    os.remove(raw)
if __name__ == '__main__': mix(sys.argv[1], 'stems' in sys.argv)
