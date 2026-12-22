# The Passenger: the whole soundtrack. Real recordings only (sfx/CREDITS.md). Every time comes from film.py, so the sound follows the voices.
#   python3 film.py mix            -> TMP/mix.wav, 48 kHz stereo, exactly NF / 30 seconds
#   python3 sound.py TMP stems     -> the same, plus bed / fx / mu / vo .f32 as they sit in the mix, before the master gain (for checking levels)
import sys, os, json, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
SR = 48000; R = f'{D}/../../..'; H1 = f'{R}/episodes/horror_shorts/01_never_wait_alone/sfx/'; H2 = f'{R}/episodes/horror_shorts/02_now_there_are_two/sfx/'; P1 = f'{R}/skills/fine-family-studio/assets/sfx/p1/'; MU = f'{R}/skills/fine-family-studio/assets/music/'
WHERE = {**dict.fromkeys('boom bulb bus_arrive bus_away bus_door bush creak crickets owl'.split(), H1), **dict.fromkeys('bench bones cloth laugh scratch sizzle stroke'.split(), H2),
         **dict.fromkeys('clock_tick ice_crack newspaper pages_flip'.split(), P1), **dict.fromkeys('amb_birds_after_rain amb_wind sad_piano sad_piano_long'.split(), MU)}

def load(f, ss=0, d=None, af='anull'):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ss)] + (['-t', str(d)] if d else []) + ['-i', f, '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2).copy(); assert len(x), f'{f} has nothing at {ss} s'; return x
def X(n, ss=0, d=None, af='anull'): return load(WHERE.get(n, f'{D}/sfx/') + n + '.mp3', ss, d, af)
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
CH = dict(hor=(-17, VOICE + 'equalizer=f=3200:t=q:w=1.2:g=2'),                                                                                  # dry and close
          tob=(-17, VOICE + 'equalizer=f=200:t=q:w=1:g=2,equalizer=f=2800:t=q:w=1.2:g=1.5,lowpass=f=9500,aecho=0.9:0.5:19|31|47:0.13|0.09|0.05'),   # warm, a little room, read from a page
          els=(-18.5, VOICE + 'highpass=f=130,equalizer=f=3000:t=q:w=1.2:g=1,aecho=0.9:0.5:13|23:0.12|0.07'),                                       # soft, small room
          counter=(-15.5, VOICE + 'equalizer=f=3200:t=q:w=1.2:g=2,asetrate=48000*0.84,aresample=48000,aecho=0.8:0.4:70|130:0.25|0.12'))             # slow, deep, far
def voices(film, N):
    vo = np.zeros((N, 2), np.float32)
    for l, v, t in zip(film.LINES, film.VO, film.T0):
        if v['file']:
            db, af = CH[l.get('fx') or l['who']]
            put(vo, load(f"{D}/voice/{v['file']}", af=f"aresample=48000,volume=0:enable='lt(t,{v['mute']})',{af},apad=pad_dur=0.25"), t, db, .004, .02)
    return vo

def cues(film, bed, fx, mu):
    S, LEN, s, e = film.S, film.LEN, film.s, film.e; E = lambda n: S[n] + LEN[n]; w = lambda i, n: film.w(i, n, 0); lp = lambda f: f'lowpass=f={f}'
    B = lambda *a, **k: loop(bed, *a, **k); F = lambda *a, **k: put(fx, *a, **k)
    snow = X('wind', 0, 46, lp(1800)); flakes = X('snow_night', 0, 110, 'highpass=f=90,' + lp(3500)); trees = X('wind_trees', 0, 48, 'highpass=f=60,' + lp(1400)); rain = X('rain_out', 0, 100, lp(4500)); inrain = X('rain_bus', 0, 100, lp(3000)); hut = X('rain_shelter', 0, 78, lp(5000))
    engine = X('bus_inside', 0, 48, 'highpass=f=45,' + lp(700)); idle = X('bus_idle', 0, 21, lp(1100)); ghost = X('bus_idle', 0, 21, 'asetrate=44100*0.84,aresample=48000,' + lp(700)); tick = X('clock_tick', 1., .3, lp(3000))
    def night(a, b, db=-41, fi=3, fo=2): B(snow, a, b, db, fi, fo); B(flakes, a, b, db - 4, fi, fo)   # Wren's snow nights
    def ticks(a, b, db):
        for i in range(int(b - a) + 1):
            if a + i < b - .05: F(tick, a + i, db, .002, .05)
    def out(t, db=-34): F(X('bulb', 60, 4.85, lp(6000)), t - 4.8, db - 8, 1.5, .01); F(X('bulb', 0, .25, lp(6000)), t - .02, db + 3, .001, .15)   # the lamp buzzes and goes out
    step = lambda k: X('steps', (.2, .62, .98, 1.27)[k % 4], .3)
    # ---- 1 the last page, 2 behind the sign: snow night
    dark = e(3, -.35); night(0, dark, -42, 2.5, .15); F(X('match', .05, 1.8), .45, -29, .02, .7); out(dark); put(mu, X('sad_piano', 1.8, 9), S['title'] + .25, -31, .02, 3)
    drop = e(7, .55); gust = w(7, 5) - 1; night(S['c2_wide'] - 1.2, S['c3_road'] + 1.5, -41, 3, 3); B(X('amb_wind', 3, 40, lp(1300)), gust, drop + 3.5, -36, 1.6, 2.6)
    F(X('bones', .3, 1.1, lp(3500)), w(5, 8) - .1, -39, .15, .4, .4); F(X('scratch', 5, max(.6, w(6, 10) - w(6, 2)), lp(2500)), w(6, 2), -41, .1, .2, .4)
    F(X('nail', 10.4, 1.3, lp(3200)), drop - 1.15, -33, .25, .06); F(X('stamp', .42, .7, lp(1500)), drop + .12, -26, .003, .4); F(X('creak', 2.2, .5, lp(2500)), drop + .75, -34, .05, .2); F(X('creak', 4.35, .55, lp(2500)), drop + 1.7, -38, .05, .2)
    reach = w(8, 5) - .7; F(X('cloth', 1.6, 1.1, lp(4000)), reach + .3, -36, .2, .4); q = E('c2_hole') - reach; F(X('newspaper', 0, 1.5, lp(4000)), reach + .62 * q, -35, .1, .4); F(X('pages_flip', .3, 2.2, lp(5000)), S['c2_ticket'] + .4, -34, .05, .5)
    F(X('bus_away', 16, 5, lp(900)), w(10, 10) - .4, -37, 1.2, 2.5)
    # ---- 3 the driver: a warm evening long ago
    stop_, away = S['c3_elsie'], S['c3_buttons']; B(X('meadow', 0, 74, 'highpass=f=150,' + lp(6500)), S['c3_road'] - .8, S['c3_read'] + .8, -42, 2.5, 2); halt = S['c3_watch']; B(engine, S['c3_road'] - .5, halt + .3, -38, 2, 1.); B(idle, halt - .3, away + .5, -40, .8, 1); B(engine, away, S['c3_ticket'] + .3, -39, 1.2, 1.); B(idle, S['c3_ticket'] - .3, S['c3_read'] + .5, -40, .8, 1.5)
    F(X('bus_open'), stop_ - .1, -31, .02, .2)
    c = S['c3_watch'] + .12 * LEN['c3_watch']; F(load(f'{P1}../w_click.wav', af=lp(6000)), c, -28, .001, .1); [F(X('clock_tick', 1., .2, 'highpass=f=1200,' + lp(4500)), c + .5 + .4 * i, -39, .002, .05) for i in range(int((LEN['c3_watch'] * .85 - .5) / .4))]
    F(X('bench', 0, .8, lp(2500)), w(13, 21) - .15, -38, .05, .3); F(step(0), E('c3_elsie') - 1.3, -32, .004, .08); [F(step(k), w(14, k) - .08, -34, .004, .08) for k in range(3)]
    F(X('stamp', .42, .8, lp(2500)), S['c3_ticket'] + .36 * LEN['c3_ticket'], -26, .003, .4)
    stopped = w(18, 5); night(S['c3_read'] - .6, S['c4_rain'] + .8, -41, 2.5, 2)
    x = X('scratch', 3.4, 11.4, lp(2500)); a = S['c3_read'] + 1.; loop(fx, x, a, stopped, -38, 1.5, .012, .5); F(X('creak', 1., .4, lp(1800)), s(18, -.9), -40, .1, .15, .4)   # its small sounds stop dead on the word; the snow goes on
    # ---- 4 full up: rain on the bus roof
    B(rain, S['c4_rain'] - .8, S['c4_wheel'] + .6, -36, 1.5, 1.2); hush = e(25, .1); B(inrain, S['c4_wheel'] - .4, S['c4_lights'] + .5, -37, 1, 1); B(engine, S['c4_rain'] - .5, S['c4_door'], -39, 1.5, 2.5)
    B(rain, S['c4_lights'] - .5, S['c4_door'] + .8, -36, 1, 1); B(rain, S['c4_door'] + .3, S['c4_mirror'] + .5, -35, .9, 1); B(inrain, S['c4_mirror'] - .5, hush, -38, 1, 3.5); B(idle, S['c4_door'] - 1.5, hush - .8, -41, 1.5, 3.5)
    F(X('bus_arrive', .5, 6, lp(1200)), S['c4_lights'] + .3, -35, 1.5, 2, .35); F(X('creak', 3.4, .5, lp(1500)), w(21, 12), -40, .1, .3, -.3); F(X('bus_open'), S['c4_door'] + .1, -32, .02, .2)
    ticks(w(20, 20), S['c4_crowd'] - .2, -38); ticks(S['c4_mirror'] + .5, hush, -37)   # his watch; it stops, and then there is nothing at all until "Full up" is over
    go = E('c4_tell') - 1.15; B(inrain, S['c4_seat'], go + 1.3, -39, 3.5, 1); F(X('bus_door'), go - .1, -32, .02, .2); B(rain, go, S['c4_nobody'] + .8, -37, 1.2, 1.2); F(X('bus_away', 15.2, LEN['c4_away'] + 2.5, lp(2500)), S['c4_away'] - .2, -34, 1.2, 3, -.2)
    B(inrain, S['c4_nobody'] - .4, E('c4_nobody') + .5, -39, 1.2, 4); B(engine, S['c4_nobody'] - .4, e(30, .5), -40, 1.2, 4)
    # ---- 5 the suitcase: grey morning, the woods, the kitchen
    B(X('amb_birds_after_rain', 0, 58, 'highpass=f=300,' + lp(6000)), S['c5_morning'] + .3, S['c5_search'] + .8, -42, 3, 2); B(X('drops', 0, 38, lp(2500)), S['c5_morning'], S['c5_search'], -45, 2, 2)
    B(trees, S['c5_search'] - .8, S['c5_table'] + .5, -41, 1.5, 1.2); lv = X('leaves', 1, 18, 'highpass=f=200,' + lp(4500)); F(lv[:round(LEN['c5_search'] * SR)], S['c5_search'] + .1, -39, .8, 1.5, -.4); F(lv[round(6.3 * SR):round((LEN['c5_search'] + 4) * SR)], S['c5_search'] + 1.2, -42, 1, 1.5, .5); F(X('owl', .2, 1.6, lp(2500)), S['c5_search'] + .55 * LEN['c5_search'], -40, .1, .5, .5)
    ticks(S['c5_table'] + 1, s(34, -1.3), -39); put(mu, X('sad_piano', 11., 9.7), e(34, .8), -31, .02, 3.5); night(S['c5_bench'] + 1.5, S['c6_walk'] + 1, -42, 4, 2)
    # ---- 6 the promise
    lamp = w(38, 7); back = lamp + max(3., .42 * (s(39) - lamp)); near, said = S['c6_near'], w(42, 17); wind6 = lambda a, b, db, fi, fo: B(trees, a, b, db, fi, fo)
    wind6(S['c6_walk'] - .6, lamp + .05, -40, 2, .06); F(X('walk', 0, LEN['c6_walk'], lp(2800)), S['c6_walk'], -35, .6, .8); F(X('bench', 0, 1.8, lp(2500)), S['c6_sit'] + .2 * LEN['c6_sit'], -34, .1, .5); out(lamp)
    wind6(back, said - .5, -40, 4, 3); F(X('boom', .5, 5, lp(220)), back + 1.4, -35, 1.2, 3); F(X('bones', .3, 1.6, lp(2500)), back + 1.7, -41, .3, .6, .6); F(X('sizzle', .02, 1., lp(3000)), s(40, -.35), -41, .1, .5)
    F(X('run', 1.5, LEN['c6_run'] - .7, lp(2800)), S['c6_run'], -33, .4, .25); 
    g = said - near
    for i, q in enumerate((.3 * g, .58 * g, g - .75)): F(X('bones', .35 + .5 * i, .55, lp(2200)), near + q, -42 + 2 * i, .08, .25, .5 - .12 * i)   # each time the lamp dips it stands closer
    F(X('stroke', 2.95, .85), s(43, -.95), -34, .02, .15); lift = w(44, 3); F(X('bulb', 0, .25, lp(6000)), lift, -35, .001, .15); wind6(lift + .5, S['c6_wren'] + .6, -41, 2.5, 1.2)
    night(S['c6_wren'] - .4, S['c6_paint'] + .6, -42, 1.2, 1.2); B(rain, S['c6_paint'] - .4, S['c7_seasons'] + .8, -38, 1.2, 1.5); F(X('creak', 1., .5, lp(1800)), S['c6_paint'] + .4, -36, .08, .2)
    p = X('paint', 1.3, 2.5, lp(4500)); t = S['c6_paint'] + .7
    while t < w(46, 14) - .5: F(p, t, -36, .1, .3); t += 2.9
    # ---- 7 twenty-four thousand nights: leaves, snow, spring, summer, rain, snow
    a, y = S['c7_seasons'], LEN['c7_seasons'] / 6
    for i, x in enumerate((X('bush', 1, 8, lp(3500)), snow, X('blackbirds', 5.5, 8, lp(6000)), X('meadow', 8, 8, lp(6000)), hut, snow)): B(x, a + i * y - .5, a + (i + 1) * y + .5, -40, .8, .8, cf=.5)
    B(trees, a, S['c7_people'] + 1, -45, 2, 1.5); B(trees, S['c7_people'] - .8, S['c7_bus'] + 2, -43, 2, 2); put(mu, X('sad_piano_long', .1, E('c7_bye') - S['c7_people'] + 1.5), S['c7_people'] + .2, -34, .05, 5)
    go = S['c7_bye'] + max(LEN['c7_bye'] * .5, s(49) - S['c7_bye'] + .56 * (e(49) - s(49))); F(X('bus_away', 17, 7, lp(1800)), go - .3, -36, 1, 3.5, -.3); m = S['c7_marks']
    F(X('stroke', 2.95, .9), m + .5, -31, .02, .15); F(X('stroke', 4.35, .95), m + 2.6, -31, .02, .15); z0, z1 = max(m + 4.5, w(50, 4)), w(50, 22) + .2; loop(fx, X('scratch', 3.4, 11.4, lp(2200)), z0, z1, -40, 1.5, .05, .5)   # it stops on "stopped"
    F(X('bus_arrive', .5, 8, lp(1000)), S['c7_bus'] + .4, -33, 2, 3); end7 = E('c7_door'); B(ghost, S['c7_bus'] + 3, end7 + .3, -38, 4, 2.5); F(X('bench', 0, 1.8, lp(2000)), w(52, 14) - 1.3, -36, .2, .5)
    F(X('bus_open', 0, 1.4), w(53, 1) - .1, -32, .02, .2); F(X('creak', 1., .45, lp(1800)), w(53, 14), -35, .05, .2); F(X('bus_door'), w(53, 25) - 1.2, -31, .02, .2); F(X('bus_away', 16, 6, lp(1200)), e(53, .2), -37, .8, 3.5, -.3)
    # ---- 8 the boy with the guitar: warm rain
    halt = w(56, 6); door = S['c8_bus'] + max(.6, w(56, 18) - S['c8_bus'] - .35); quiet = w(59, 7); B(hut, S['c8_boy'] - 1.5, quiet, -38, 3, 5); F(X('cloth', 1.6, 1.2, lp(4000)), S['c8_boy'] + .3 * LEN['c8_boy'], -37, .1, .4)
    g = X('guitar', .05, 53, 'asetrate=44100*0.8,aresample=48000,' + lp(5000)); a = e(55, .3); put(mu, g[:round((halt + .1 - a) * SR)], a, -27, .02, .12); F(X('bulb', 0, .25, lp(6000)), halt - .02, -33, .001, .15)   # slow notes, broken off when the lamp goes
    B(idle, S['c8_bus'] - .3, quiet, -37, 3, 5); F(X('bus_open'), door - .3, -31, .02, .2); F(step(1), S['c8_step'] + 1.1, -33, .004, .1)
    a = min(1.6, (s(60) - S['c8_off']) * .55); o = S['c8_off']; go = max(a + 1.8, s(60) - o + .5) + o; F(step(2), o + a, -31, .004, .1); F(X('bus_door'), o + a - .2, -32, .02, .2); B(hut, o - .5, S['c8_dawn'], -39, 1.5, 5); B(idle, o - .5, go + 1.5, -38, 1.5, 1.5); F(X('bus_away', 15.5, 8, lp(2000)), go - .2, -34, 1, 4, -.4)
    B(X('blackbirds', 0, 97, 'highpass=f=300,' + lp(5500)), S['c8_dawn'] - 3, w(62, 13), -41, 4, 6); B(trees, S['c8_dawn'] - 1.5, w(62, 13), -45, 3, 5); F(X('bus_away', 17, 7, lp(1200)), S['c8_dawn'] + .3, -38, 1, 4); a = S['c8_dawn'] + .5; put(mu, g[round(16.2 * SR):round((16.2 + max(4, e(61) - a)) * SR)], a, -34, .3, 3)
    # ---- 9 the frozen pages: deeper snow, softer wind
    night(S['c9_snow'] - 1, S['c10_night'] + 1, -43, 3.5, 2); z = s(63, -.7) - S['c9_snow']; [F(X('snow', k, .8, 'highpass=f=250,' + lp(3500)), S['c9_snow'] + u * z, -35, .15, .35, .3) for u, k in ((.28, .7), (.47, 2.1), (.71, 4.9))]
    F(X('ice_crack', .2, .9, lp(4000)), w(64, 8) + .5, -38, .05, .3); F(X('pages_flip', .3, 1.6, lp(3000)), S['c9_close'] + .3 * LEN['c9_close'], -37, .2, .5); F(X('cloth', 1.6, 1., lp(3000)), S['c9_close'] + .7 * LEN['c9_close'], -38, .2, .4)
    # ---- 10 forty-one: frozen silence, then one finger
    B(flakes, S['c10_night'] - .5, S['c10_finger'] + 1.2, -44, 2, 3.5); touch, op, gone = e(67, .1), s(68, -1.7), e(68, .1); F(X('bench', 0, 2, 'asetrate=48000*0.6,aresample=48000,' + lp(1500)), s(67, -2.6), -41, .4, .8, .6)
    F(X('sizzle', .02, 1., 'aresample=48000,asetrate=48000*0.6,aresample=48000,' + lp(3000)), touch + .1, -36, .15, .6); F(X('ice_crack', .2, 3.2, lp(5000)), touch + .3, -34, .1, .8); F(X('drops', 4, max(2, op + 1.8 - touch), lp(3000)), touch + 1., -37, .8, 1.5); F(X('newspaper', .1, 1.4, lp(4000)), op + .5, -35, .1, .4); F(X('bones', .3, .9, lp(2000)), gone + .2, -41, .1, .4, .6)
    B(trees, S['c10_page'] + .5, s(71, -.6), -42, 4, 4)                      # the wind dies before she counts: nothing at all until Tobias has said it
    put(mu, X('sad_piano', 1.8, 9), e(73, .5), -32, .02, 3.5); put(mu, X('sad_piano', 11., 9.7), S['c10_glow'] + .25 * LEN['c10_glow'], -30, .02, 4); night(S['c10_it'] + .5, S['c11_tired'] + 1, -44, 4, 2.5)
    # ---- 11 the last page
    F(load(f'{P1}../w_click.wav', af=lp(3000)), e(33, 1.6), -36, .002, .1)   # chapter 5: he closes the tin of letters
    F(X('pages_flip', .3, 2.2, lp(4500)), S['c11_page'] + .3, -35, .05, .5); a, b = S['c11_tired'], E('c11_hide'); h, T = S['c11_hide'], LEN['c11_hide']; B(X('crickets', 5, 75, 'highpass=f=300,' + lp(4300)), a - .8, b + .3, -46, 3, 3); B(trees, a - .8, w(82, 13), -43, 3, 5)
    a = e(77, .3); put(mu, X('sad_piano', 20.9, min(46, s(81, 1.) - a)), a, -33, .02, 5)
    F(X('pages_flip', .8, 1.5, lp(3000)), h + .11 * T, -36, .05, .5); F(X('cloth', 1.6, min(4.5, .2 * T), lp(4000)), h + .24 * T, -38, .3, .6); F(X('creak', 2.2, .5, lp(2000)), h + .6 * T, -36, .08, .2); F(X('newspaper', 0, 1.4, lp(3000)), h + .63 * T, -37, .1, .4); F(X('cloth', 3.7, .9, lp(3000)), h + .83 * T, -39, .2, .4)
    F(X('creak', 1., .4, lp(2000)), h + .93 * T, -38, .05, .15); lh = S['c11_laugh']; a = lh + max(.5, min(LEN['c11_laugh'] * .2, s(84) - lh - 1.9)); ha = lambda q: X('laugh', .12, None, f'{lp(q)},aecho=0.85:0.5:41|67:0.12|0.07,apad=pad_dur=0.2'); night(lh - 1.5, S['c11_end'] + 2, -42, 2, 3)
    F(ha(1800), lh - .85, -37, .02, .2, .4); F(ha(3800), a, -28, .02, .2, .15); F(ha(3000), a + 1.15, -32, .02, .2, .15)
    halt = w(86, 4); F(X('bus_arrive', max(0, 4.4 - (halt - S['c11_bus'])), 7.5, lp(1500)), max(S['c11_bus'], halt - 4.4), -32, 1.5, 3); hush = s(90, -1.7); B(idle, halt - 2, S['c11_three'] + .5, -37, 2.5, 2); B(idle, S['c11_three'] - .5, hush, -40, 1.5, 5); F(X('bus_away', 13.1, .8, lp(3500)), halt + .1, -34, .02, .4)
    F(X('bus_open'), S['c11_seat'] + .4, -32, .02, .2); F(X('bus_away', 13.1, .8, lp(3500)), S['c11_seat'] + .5, -37, .02, .4); out(e(90, .25), -33)   # then black, and only her voice
    for a, b in ((0, e(25, .1)), (S['c4_seat'], e(90, .2))): B(trees, a, b, -54, 1.5, 2.5)   # soft air under everything: long digital silence sounds like a broken video. Real silence only round "Full up" and at the very end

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
