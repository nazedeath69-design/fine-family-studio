# The Operator: the whole soundtrack. Real recordings (sfx/CREDITS.md) and the film's own voices. Every time comes from film.py, so the sound follows the voices.
#   python3 film.py mix            -> TMP/mix.wav, 48 kHz stereo, exactly NF / 30 seconds
#   python3 sound.py TMP stems     -> the same, plus bed / fx / mu / vo .f32 as they sit in the mix, before the master gain (for checking levels)
import sys, os, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
SR = 48000; R = f'{D}/../../..'; H1 = f'{R}/episodes/horror_shorts/01_never_wait_alone/sfx/'; L1 = f'{D}/../01_the_passenger/sfx/'; H2 = f'{R}/episodes/horror_shorts/02_now_there_are_two/sfx/'; P1 = f'{R}/skills/fine-family-studio/assets/sfx/p1/'; MU = f'{R}/skills/fine-family-studio/assets/music/'
WHERE = {**dict.fromkeys('boom bulb creak'.split(), H1), **dict.fromkeys('bench cloth'.split(), H2), **dict.fromkeys('leaves rain_bus rain_out rain_shelter steps wind wind_trees blackbirds'.split(), L1),
         **dict.fromkeys('clock_tick newspaper pages_flip'.split(), P1), 'pw_hum': f'{P1}../', **dict.fromkeys('sad_piano sad_piano_long'.split(), MU)}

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
def voices(film, N):
    vo = np.zeros((N, 2), np.float32)
    for i, (l, v, t) in enumerate(zip(film.LINES, film.VO, film.T0)):
        if v['file']:
            db, af, pan = CH['headset' if i == 38 else l.get('fx') or l['who']]
            put(vo, load(f"{D}/voice/{v['file']}", af=f"aresample=48000,volume=0:enable='lt(t,{v['mute']})',{af},apad=pad_dur=0.25"), t, db, .004, .02, pan)
    return vo

def cues(film, bed, fx, mu):
    S, LEN, s, e = film.S, film.LEN, film.s, film.e; E = lambda n: S[n] + LEN[n]; w = lambda i, n: film.w(i, n, 0); lp = lambda f: f'lowpass=f={f}'; at = lambda n, k: S[n] + k * LEN[n]
    B = lambda x, a, b, db, *r, **k: loop(bed, x, a, b, db - 8 * (x is lane or x is lamp), *r, **k)   # the phone hum and the lamps' buzz 8 dB down: the director found them too loud
    F = lambda *a, **k: put(fx, *a, **k); slow = lambda k, f: f'aresample=48000,asetrate=48000*{k},aresample=48000,{lp(f)}'
    # ---- the line: a real mains hum without its lowest octave, a breath of crackle, never quite the same level twice
    q = X('pw_hum', af='highpass=f=150,highpass=f=150,lowpass=f=700,lowpass=f=700'); h = np.zeros((47 * SR, 2), np.float32); loop(h, q, 0, 47, -45, .01, .01, 1); t = np.arange(len(h)) / SR
    h = h * (1 + .3 * np.sin(t * 2 * np.pi * 3 / 47) + .22 * np.sin(t * 2 * np.pi * 5 / 47 + 1))[:, None].astype(np.float32); c = X('crackle', .5, 9.5, 'highpass=f=400,lowpass=f=2200'); lane = np.zeros_like(h); loop(lane, c, 0, 47, -57, .1, .1, 1.5); lane += rms(h, -45)
    def line(a, b, db=-44, fi=1.5, fo=1.5): B(lane, a, b, db, fi, fo)
    lamp = X('pw_hum', af='aresample=48000,asetrate=48000*1.52,aresample=48000,highpass=f=250,highpass=f=250,lowpass=f=1100,lowpass=f=1100')[:4 * SR]; dead = X('wind_trees', 0, 48, 'highpass=f=60,' + lp(420))
    snow = X('wind', 0, 46, lp(1500)); trees = X('wind_trees', 0, 48, 'highpass=f=60,' + lp(1400)); rain = X('rain_out', 0, 100, lp(4000)); hut = X('rain_shelter', 0, 78, lp(4500)); pane = X('rain_bus', 0, 100, lp(2200)); river = X('river', 0, 24, lp(700)); tick = X('clock_tick', 1., .3, lp(3000))
    fog = lambda a, b, db=-42, fi=1.5, fo=1.5: (B(snow, a, b, db, fi, fo), B(trees, a, b, db - 2, fi, fo))                                    # outside
    box = lambda a, b, fi=.4, fo=.4: (B(dead, a, b, -45, fi, fo), B(lamp, a, b, -55, fi, fo))                                                 # inside the box: the wind behind glass, the lamp
    dust = lambda a, b, fi=.6, fo=.6: B(dead, a, b, -46, fi, fo)                                                                              # the exchange now
    desk = lambda a, b, wet=1, fi=.25, fo=.25: (B(lamp, a, b, -54, fi, fo), wet and (B(pane, a, b, -41, fi, fo), B(river, a, b, -45, fi, fo)))   # the exchange then
    booth = lambda a, b, fi=.25, fo=.25: (B(hut, a, b, -39, fi, fo), B(pane, a, b, -43, fi, fo))                                              # the new box in the rain
    def ring(a, b, db, f=700, k=.86, fo=.5):   # the bell, low and muffled, as if it rang under water; every 3 s, like the bell in the picture
        x = X('bell', .04, 3., f'highpass=f=150,aresample=48000,asetrate=48000*{k},aresample=48000,{lp(f)},{lp(f)}'); y = np.zeros((round((b - a) * SR), 2), np.float32); q = 0
        while q < len(y): m = min(len(x), len(y) - q); y[q:q + m] += x[:m]; q += 3 * SR
        F(y, a, db, .02, fo)
    walk = X('leaves', 1, 26, 'highpass=f=150,' + lp(3200)); step = lambda k: X('steps', (.2, .62, .98, 1.27)[k % 4], .3, lp(3500))
    lift = lambda t, db=-30: F(X('rotary', 5.2, .5, lp(4000)), t, db, .005, .25); down = lambda t, db=-29, f=4000: F(X('rotary', 22.1, .75, lp(f)), t - .37, db, .01, .3)   # it lands at t
    click = lambda t, db, f=5000: F(X('click', 9.755, .5, 'highpass=f=90,' + lp(f)), t - .02, db, .002, .3)
    relay = lambda t, db=-38, pan=0, k=1.: F(X('toggle', .66, .2, slow(k, 2600)), t, db, .003, .1, pan)
    plug = lambda t, db=-31, pan=0: (F(X('plug', .37, .15, 'highpass=f=100,' + lp(4500)), t - .05, db, .004, .03, pan), F(X('wood1', 0, .3, lp(700)), t, db - 3, .002, .15, pan))
    WIREY = 'highpass=f=350,highpass=f=350,lowpass=f=2300,lowpass=f=2300,equalizer=f=1400:t=q:w=1:g=3'
    small = lambda n, t, db, pan, k=1.: F(X('small_' + n, 0, None, f'aresample=48000,asetrate=48000*{k},aresample=48000,{WIREY},aecho=0.9:0.5:83|131:0.18|0.1,apad=pad_dur=0.3'), t, db, .02, .2, pan)   # one of the hanging receivers
    def tiny(i, a, b, t, db):   # words a to b of a recorded line, out of the receiver
        v = film.VO[i]
        if v['file']: t0 = max(0, v['words'][a][1] - .04); F(load(f"{D}/voice/{v['file']}", t0, v['words'][b][2] + .1 - t0, WIREY), t, db, .02, .08)
    def drop(u, db, i, p):   # a cable lets go of the board: soft rubber, then its plug on the floor
        F(X('rubber2', 1.15 + .1 * (i % 3), .55, slow(.8, 1500)), u - .3, db - 5, .15, .05, p); F(X(('wood2', 'thud', 'wood1')[i % 3], 0, .4, slow(.8 + .05 * (i % 4), 900)), u + .7, db, .003, .25, p); relay(u, db - 6, p)
    # ---- 1 thirteen minutes past three: the bell, then his ear against the receiver
    a = S['c1_ear']; fog(0, a + .3, -42, 1.5, .5); ring(0, a - .1, -29, fo=.12); lift(a - .1); box(a - .1, S['title'] + .5); line(a + .15, S['c2_road'] + 1.5, -43, .6, 2)
    [F(tick, S['c1_clock'] + 1.55 * k + .5 + q, -34 - g - 3 * k, .002, .1) for k in range(int((LEN['c1_clock'] - 1) / 1.55) + 1) for q, g in ((0, 0), (.3, 7))]   # the second hand tries, and stays where it is
    # ---- 2 two of me
    fog(S['c2_road'] - .5, S['c2_joke'] + .2, -40, 2, .5); box(S['c2_joke'] - .2, S['c2_rain'] + .3); line(S['c2_road'], S['c2_joke'], -50, 1, 1); line(S['c2_joke'] - .6, S['c2_rain'] + .5, -43, .8, 1.5)
    B(rain, S['c2_rain'] - .4, S['c2_who'] + .6, -41, .8, 1.2); put(mu, X('sad_piano', 11., 9.7), S['c2_rain'] + .4, -34, .02, 3.5); box(S['c2_who'] - .3, S['c3_door'] + .6); line(S['c2_who'] - .5, S['c3_door'] + .5, -43, 1.5, 1.)
    # ---- 3 something only I would know
    B(lane, e(17), s(18), -45, .6, .6)   # the long pause: the line leans in
    F(X('cloth', 1.6, .9, lp(3000)), S['c3_refl'] + .35, -37, .15, .4); F(X('rubber', .8, .8, slow(.7, 1300)), at('c3_cord', .35), -41, .2, .3)
    for k, d in ((.1, 0), (.5, 2), (.8, 5)): F(X('rubber2', 1.05, .9, slow(.75, 1800)), at('c3_pull', k), -35 - d, .1, .2, .3); F(X('leaves', 3 + 2 * k, .9, 'highpass=f=250,' + lp(2500)), at('c3_pull', k) + .15, -41, .2, .3, .5)
    o = at('c3_door', .12); F(X('box_door', 1.15, .7, lp(2500)), o, -31, .02, .3); F(X('creak', 1., .5, lp(1500)), o + .25, -40, .1, .2); fog(o, S['c4_hang'] + 1, -39, 1.2, 2); line(S['c3_door'], S['c4_hang'] + 1, -49, 1, 2)
    # ---- 4 the cord
    F(walk[:round((e(25, .1) - S['c4_walk']) * SR)], S['c4_walk'], -37, .8, .25); q = s(27, .25); a = min(e(26, .1), q - 1); F(walk[round(2.3 * SR):round((2.3 + q - a) * SR)], a, -38, .5, .2)
    F(X('rubber', .8, .8, slow(.6, 900)), at('c4_walk', .5), -43, .2, .3, .5); a, b = S['c4_hang'], S['c5_ivy']; fog(a - 1, b + .8, -43, 2, 1.5); line(a, b, -47, 2, 1.5)
    k = a - 1.7; n = 0
    while k < b - 1.5: F(X(('wood1', 'wood2', 'wood1', 'wood3')[n % 4], 0, .4, slow((.8, .7, .9, .62)[n % 4], 1400)), k, -33 - (3 if k > s(29) - .5 else 0) - (n % 3), .002, .25, (-.3, .45, .1, -.55)[n % 4]); k += (.38, 1.7, .9, 2.6, 1.3)[n % 5] * (1 if k < s(29) else 1.6); n += 1
    z = (s(29, -.4) - a - 1.) / 5.2
    for i, (n, p, g) in enumerate((('hello1', -.6, 0), ('hello2', .55, -2), ('who1', -.2, 0), ('hello4', .75, -3), ('hello3', -.75, -2), ('who2', .3, -3))): small(n, a + 1. + i * z * .86, -30 + g, p, (1, 1.04, .97, 1, .95, 1.02)[i])
    for n, t, p in (('hello3', e(29, .35), .6), ('hello2', e(30, -1.2), -.7), ('who1', e(30, .3), .4)): small(n, t, -37, p)
    F(X('cloth', 1.6, .9, lp(2500)), s(31, -1.8), -40, .2, .4); F(X('rubber', .8, .8, slow(.55, 900)), e(31, .7), -39, .3, .4); F(X('wood1', 0, .4, slow(.6, 700)), e(31, 2.3), -38, .003, .3)   # it sinks with him, and stops
    # ---- 5 the exchange: dust, then one click, and a warm room
    fog(S['c5_ivy'] - .6, S['c5_room'] + .5, -43, 1, .6); F(X('leaves', 9, 3, 'highpass=f=200,' + lp(3000)), S['c5_ivy'] + .3, -41, .8, 1.2); put_on = s(37, -2.2); dust(S['c5_room'] - .4, put_on, .8, .03); line(S['c5_room'], put_on, -47, 1.5, .03)
    F(X('creak', 3.4, .5, lp(1200)), S['c5_room'] + 1.1, -41, .1, .3, -.4); F(X('newspaper', .2, .9, lp(2500)), w(34, 11) - .1, -39, .1, .3); F(X('pages_flip', .3, 1.3, lp(3000)), S['c5_log'] + .3, -38, .1, .5); F(X('pencil', 11.5, 2.2, 'highpass=f=200,' + lp(3500)), at('c5_log', .45), -43, .05, .1)
    relay(S['c5_lamp'] + .1, -36); B(lamp, S['c5_lamp'], S['c5_set'] + .5, -49, .3, .8); F(X('cloth', 1.6, 1.1, lp(3500)), w(36, 5), -37, .2, .5)
    F(X('toggle', .66, .6, lp(4500)), put_on - .03, -28, .003, .15); desk(put_on + .2, S['c5_chair'] + .4, 0, 1.2, .8)
    # ---- 6 the night desk: lamplight, a cup, plugs, his goodnight
    a, b = S['c5_chair'], S['c6_back']; dust(a, S['c6_desk'] + .5); B(lamp, S['c6_desk'] - .4, b + .4, -52, 1, .8); B(dead, S['c6_desk'] - .4, b + .4, -50, 1, .8); put(mu, X('sad_piano_long', .1, b - S['c6_desk'] + 1), S['c6_desk'] + .3, -33, .05, 4)
    F(X('cup', 3.35, .45, lp(4000)), s(39, -1.6), -33, .01, .15, .25); p = S['c6_plugs']; [plug(p + LEN['c6_plugs'] * q, -30, r) for q, r in ((.13, -.3), (.36, .3), (.60, -.15), (.84, .2))]
    [F(tick, S['c6_hale'] + .4 + i, -38, .002, .05) for i in range(int(LEN['c6_hale'] - 1.6))]; down(min(e(40, .9), E('c6_hale') - .4), -32, 2800); [plug(at('c6_smile', q), -38, r) for q, r in ((.3, -.5), (.75, .5))]
    dust(b - .2, S['c7_rain'] + .4); line(b, S['c7_rain'] + .4, -48, 1, 1)
    # ---- 7 one line: rain on the windows, rain on the box; each picture has its own room
    gone = e(59, .06); kind = dict(c7_coin=booth, c7_call=booth, c7_forty=booth, c7_boots=booth, c7_driver=booth, c7_rude=booth)
    for n, m, a, b in film.cut:
        a, b = a / film.FPS, b / film.FPS
        if n[:3] == 'c7_' and n not in ('c7_dust', 'c7_hand'): kind.get(n, desk)(a - .12, gone if n == 'c7_plug' else b + .12, *(() if n in kind else (1,)), 1.2 if n == 'c7_rain' else .25, .012 if n == 'c7_plug' else .25)
    dust(S['c7_hand'], E('c7_hand')); a, b, k = w(43, 5), w(43, 15), w(43, 17) - S['c7_line']
    [relay(a + (b - a) * n / 6, -36, (-.5, .5, -.35, .35, -.2, .2, 0)[n], .85) for n in range(7)]; [relay(S['c7_line'] + q, -37, p, .85) for q, p in ((k * .3, -.4), (k + .3, .4), (k + 1.1, .2))]   # the rows go dark, one after another
    a, b = w(43, 28) - .5, max(e(43), w(43, 28) + 1) - .1; [relay(a + (b - a) * (n / 9) ** .8, -43, (-.5, .3, -.1, .5, -.3)[n % 5], 1.05) for n in range(9)]   # and the whole county wants the last line
    F(X('box_door', 1.15, .7, lp(1500)), S['c7_pell'] + .1, -33, .02, .3, .3); F(X('creak', 2.2, .5, lp(1300)), S['c7_pell'] + .7, -41, .1, .2, .3); F(step(0), S['c7_pell'] + .95, -34, .004, .1, .3)
    F(tick, w(45, 3), -34, .002, .1); relay(w(45, 7), -32); B(lamp, w(45, 7), E('c7_light') + .1, -47, .1, .3)
    F(X('coin', .15, .8, lp(4000)), at('c7_coin', .325) - .7, -32, .01, .06); [F(X('wood1', 0, .3, lp(900)), at('c7_coin', q), g, .002, .15) for q, g in ((.33, -33), (.385, -37), (.645, -37))]   # it sticks; she pushes; once more, politely
    [relay(t, -40, .35) for t in (S['c7_dear'] + .5, S['c7_busy'] + .5, e(52, .4), S['c7_girl'] + .5, S['c7_girl'] + 1.4)]   # somebody else wants the line
    line(e(58, .3), gone, -47, 1, .012)
    click(gone, -22)   # So I did. One small click, and then nothing at all: no rain, no hum, no room, until she speaks again
    # ---- 8 four minutes
    desk(s(60, .3), S['c8_rings'] + .3, 1, 3, .4); relay(e(61, -1.2), -36); r = S['c8_rings']; booth(r - .2, S['c8_count'] + .4, .5, .8); ring(r, S['c8_count'] + .6, -31, 1100, .95, 1.5); F(X('creak', 1., .4, slow(.7, 1000)), at('c8_rings', .4), -42, .1, .2)
    dust(S['c8_count'] - .3, S['c8_log'] + .5); B(X('blackbirds', 5.5, 40, 'highpass=f=300,' + lp(2500)), S['c8_log'], S['c8_years'] + .6, -49, 1.5, 1.5); B(dead, S['c8_log'] - .3, S['c8_lost'] + .4, -47, 1, .6)
    F(X('pencil', .1, 5.5, 'highpass=f=200,' + lp(3800)), s(64, -.8), -38, .1, .3); [F(step(k), at('c8_log', .3) + .62 * k, -38 - k * .5, .004, .1, -.5 + .2 * k) for k in range(6)]
    F(X('pages_flip', .3, 1.4, lp(3000)), w(65, 0) + .3, -38, .1, .5); F(X('drag', 3.4, 1.1, slow(.7, 1300)), w(65, 9), -40, .3, .4, .4); F(X('box_door', 4.4, .5, lp(1200)), w(65, 13) - .3, -38, .01, .3, .3); cutw = w(65, 14); F(X('plug', .37, .15, lp(3000)), cutw, -35, .004, .05)
    ring(w(65, 15) - .3, S['c8_lost'] + .3, -41, 500, .8, 1.5); [F(X('rubber', .8, .8, slow(.5, 800)), at('c8_hair', q), -42, .4, .5, r) for q, r in ((.2, -.3), (.6, .3))]
    a = S['c8_lost']; box(a, S['c8_mute'] + .2); lift(a + .3, -33); down(e(66, -.1), -26); fog(S['c8_mute'] - .1, S['c8_hung'] + .3, -42, .5, .5); F(walk[round(3 * SR):round(4.6 * SR)], S['c8_mute'] + .7, -40, .2, .4)   # he calls, and there is only the wind
    dust(S['c8_hung'] - .3, S['c9_cord'] + .3); F(X('toggle', .66, .6, lp(3500)), S['c8_us'] + .35, -33, .003, .15); line(S['c8_us'] + .4, S['c9_cord'] + .5, -43, .5, 1)
    # ---- 9 two ends: almost nothing, and she is there
    a = S['c9_cord']; dust(a - .3, S['c9_ends'] + .2, .6, .6); line(a, S['c9_face'], -47, 1, 3); [F(X('rubber', .8, .8, slow(.5, 700)), at('c9_cord', q), -43, .4, .5, r) for q, r in ((.25, -.4), (.65, .2))]
    F(X('drag', 3.4, 1.1, slow(.35, 420)), at('c9_turn', .12), -40, .8, 1.); F(X('bench', 0, 1.8, slow(.5, 500)), at('c9_turn', .45), -43, .5, .8); F(X('boom', .5, 6, lp(180)), S['c9_face'] - .2, -36, 1.8, 3.5)
    line(S['c9_say'] - .5, S['c9_ends'] + .4, -45, 1.5, 1); d = S['c9_dial']; tiny(71, 5, 9, d + .05, -29)
    r = s(72) - d; F(X('dial', .1, .9, slow(.9 / max(.5, .22 * r), 3000)), d + .19 * r, -35, .03, .1); [F(X('dial', 1.24 + .1 * (n % 5), .1, slow(.62, 2600)), d + (.46 + .054 * n) * r, -35, .003, .06) for n in range(10)]   # wound right round, then back, one hole at a time
    B(lane, e(74, .2), s(75, -.1), -46, .4, .4); relay(S['c9_lamp'] + .15, -38); B(lamp, S['c9_lamp'], S['c9_ends'] + .3, -48, .3, .4)
    a, b = S['c9_ends'], S['c9_mist']; q = e(76, .5); booth(a - .2, q + 1.2, .5, 1.8); fog(q - .3, b + .4, -42, 2, 1); F(X('creak', 1., .4, slow(.7, 1000)), a + 1.2, -42, .1, .2); box(b - .3, S['c10_amber'] + .4); line(a, S['c10_amber'] + .4, -48, 1, 1); put(mu, X('sad_piano', 20.9, min(24, S['c10_amber'] - s(77))), s(77, -.4), -34, .02, 5)
    # ---- 10 the cord goes tight
    a, b = S['c10_amber'], S['c10_rise']; dust(a - .2, S['c10_woods'] + .3); line(a, S['c10_woods'] + .3, -45, .5, .5); tiny(75, 0, 0, a + .35, -28); [relay(at('c10_amber', .16 + .066 * i), -38 - .2 * i, -.4 + .08 * i, .9) for i in range(10)]
    [drop(at('c10_rise', q), -33, i, p) for i, (q, p) in enumerate(((.10, -.6), (.20, .5), (.285, -.4), (.37, .4), (.45, -.7), (.52, .65), (.59, -.25), (.655, .25), (.72, -.5), (.785, .45), (.845, -.3), (.90, .6)))]; F(X('boom', .5, 6, lp(150)), b + .5, -39, 2, 3); snap = e(79, .5); F(X('rubber', 1.2, .42, slow(.8, 2500)), snap - .3, -30, .1, .03); F(X('wood2', 0, .4, slow(.7, 1200)), snap, -34, .002, .25); F(X('cloth', 1.6, .8, lp(3500)), snap + .5, -34, .05, .3)
    a, f, up = S['c10_woods'], S['c10_fall'], s(81) + .55 * (e(81) - s(81)); fell = f + .10 * LEN['c10_fall']; fog(a - .2, S['c10_in'] + .3, -40, .4, .4); F(X('leaves', 8, 12, 'highpass=f=180,' + lp(3200))[:round((fell - a) * SR)], a, -34, .3, .05)
    F(X('rubber2', 1.15, .7, slow(.5, 900)), at('c10_woods', .3), -38, .3, .4); line(a, S['c10_in'], -46, .3, .3); z = (s(81, -.5) - a - .5) / 7
    for i, (n, p) in enumerate((('hold1', -.6), ('hold2', .5), ('hold4', -.25), ('hangup', .7), ('hold3', -.75), ('hold2', .25), ('hold1', .6))): small(n, a + .5 + i * z * (.8 if i < 4 else 1), -31 - (3 if i > 4 else 0), p, (1, 1.03, 1, 1, .96, .98, 1.02)[i])
    F(X('thud', 0, .5, lp(900)), fell + .25, -28, .003, .3); F(X('leaves', 15, 1., lp(3000)), fell + .2, -33, .02, .5); F(walk[round(8 * SR):round((8 + max(.5, E('c10_fall') - up)) * SR)], up, -37, .3, .3)
    i = S['c10_in']; F(X('thud', 0, .5, lp(700)), i + .25, -29, .003, .3); F(X('box_door', 4.42, .7, lp(2200)), at('c10_in', .42) + .52, -28, .005, .4); F(X('rubber', .8, .8, slow(.5, 700)), at('c10_in', .72), -41, .2, .3); shut = at('c10_in', .42) + .6; fog(i - .2, shut, -40, .2, .1); line(shut + .6, S['c11_know'], -44, 2, 1)   # the door shuts the wind out: only the line
    F(X('palm', 0, .9, lp(420)), at('c10_hand', .62), -38, .03, .5); F(X('glass', .07, .3, slow(.6, 1500)), at('c10_hand', .62), -48, .02, .2); box(S['c10_print'], S['c11_out'] + .3, 2, .5)
    # ---- 11 you first
    line(S['c11_know'] - .8, S['c11_out'] + .3, -44, 1, .6); a, b = S['c11_out'], S['c11_empty']; fog(a - .2, b + .3, -41, .5, .5); line(a, b, -50, .5, .5); click(w(84, 16) - .1, -30, 2500); fog(b - .2, S['c11_hold'] + .3, -43, .5, .5); F(X('wood1', 0, .4, slow(.62, 900)), at('c11_empty', .35), -37, .003, .3, -.2); F(X('wood2', 0, .4, slow(.6, 800)), at('c11_empty', .62), -40, .003, .3, .4)
    end = E('black'); black = S['black']; box(S['c11_hold'] - .3, black, .5, .02); line(b, S['c11_hold'], -49, .5, .5); line(S['c11_hold'] - .5, end - .4, -44, 1, 2.2); F(tick, e(85, .7), -37, .002, .1)
    F(X('palm', 0, .9, lp(300)), w(88, 6), -42, .1, .5); F(X('cloth', 1.6, 1.1, lp(2500)), at('c11_hook', .12), -38, .2, .5)
    a = e(90, .3); B(lamp, a, black, -41, 1.2, .02); F(X('bulb', 0, .25, lp(3500)), black - .03, -32, .001, .15)   # the light buzzes, and goes out
    for a, b in ((0, gone), (s(60), end - .3)): B(trees, a, b, -56, 1.5 if a == 0 else 3, .012 if a == 0 else 2)   # soft air under everything; real silence only after the click

def mix(TMP, stems=False):
    import film
    os.makedirs(TMP, exist_ok=True); N = film.NF * SR // film.FPS; bed, mu = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32); fx = np.zeros_like(bed) if stems else bed   # effects share the bed's bus unless we want to look at them
    cues(film, bed, fx, mu); vo = voices(film, N)
    n = SR // 100; k = np.abs(vo[:N // n * n]).max(1).reshape(-1, n).max(1); k = np.convolve(k, np.ones(12) / 12, 'same'); d = 1 - np.clip(k / .05, 0, 1); d = np.convolve(d, np.ones(30) / 30, 'same')   # 0 = somebody speaks; everything else steps back
    g = lambda deep: np.interp(np.arange(N), np.arange(len(d)) * n + n / 2, 1 - deep * (1 - d)).astype(np.float32)[:, None]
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
