# The sound of part4.py: the duel lies on one piece of music, 142 a minute; its great return falls on move twelve.   python3 part4.py mix out.wav
from fx9 import *
def mix(wav, M):
    r = M.R4; st, end, BT = r.st, r.end, M.BT; D = Foley(r.LEN); beat = lambda b: st('meet') + b * BT; pos = lambda t: 44.01 + (t - st('meet')); bt = lambda t: (t - st('meet')) / BT
    du = st('duel'); D.music(0, st('meet') - .11, 'black_knight', MARCH, -7, .05, .01); D.music(st('meet'), du - .02, 'dream_raid', pos(st('meet')), -3.5, .004, .25)   # the duel itself brings its own sound, dark9_score.py; film.py lays it in
    for i, (a, b, x, k, db) in enumerate(((0, 7, 'amb_wind', 0, -22), (7, 15.5, 'amb_birds_after_rain', 9, -24), (15.5, 21.2, 'amb_wind', 20, -19), (21.2, 28.2, 'amb_wind', 50, -23), (28.2, 31, 'fire', 0, -20), (31, 35.3, 'amb_wind', 40, -16))): D.air(D.amb, beat(a) if a else 0, min(beat(b), du), H_('fire_big') if x == 'fire' else x, k, db, .05, .05, 4000)
    a = 0.; [D.bong(x, .6, -6) for x in (.35, .85, 1.3)]; D.boot(1.7, -8)
    [D.boot(beat(b), -7, .4) for b in range(1, 7)]; [D.soft(beat(b + .5), -13, 1.1, -.4) for b in range(1, 7)]
    for i, (b, m) in enumerate(x for x in M.HITS + M.FAST if x[0] < 35):
        t = beat(b); D.big(t, -6, .65 + .02 * (i % 4), (-.2, .2)[i % 2]); D.soft(t + .6 * BT, -13); D.plate(t + .5 * BT, -14)
        if m in (2, 7, 9): D.ground(t, -2, 1.1)
        elif m == 10: D.ground(t, 1, 1.6)
        elif m == 5: D.body(t, -2, .7); D.plate(t, -7)
        else: D.steel(t, -2, .85 + .05 * (i % 3))
        D.hit(t, f'm{m}')
    t = st('splits') + .3; D.go(t, P('ice_crack'), -7, .8, cut=.9, lp=5000); D.go(t + 1.3, K_('armour_drop1'), -6, .8, cut=.9); D.go(t + 1.42, K_('helmet_roll'), -12, .8, cut=.9)
    D.air(D.amb, st('splits'), st('says998') + 2, 'amb_wind', 60, -24, .05, .1, 2500); a = st('says998'); D.music(a + .1, st('b998') - .12, 'sad_piano', 0, -11, 1., .05); D.plate(st('readyw') + 1.2, -12, .6); t = st('readyw') + r.n('readyw') - .35; D.big(t, -6, .6); D.bong(st('b998'), 2.1, 3.); D.air(D.amb, st('says998') + 2, st('b998') - .12, 'amb_wind', 80, -25, .2, .02, 2500)
    D.voices(r.SAY, 4, ARENA); D.wet(st); D.finish(wav, end=.2)
