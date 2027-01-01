# The sound of part4.py: the duel lies on one piece of music, 142 a minute; its great return falls on move twelve.   python3 part4.py mix out.wav
from fx9 import *
def mix(wav, M):
    r = M.R4; st, end, BT = r.st, r.end, M.BT; D = Foley(r.LEN); beat = lambda b: st('meet') + b * BT; pos = lambda t: 44.01 + (t - st('meet')); bt = lambda t: (t - st('meet')) / BT
    t12 = st('twelve') + .42; D.music(0, st('meet') - .11, 'black_knight', MARCH, -7, .05, .01); D.music(st('meet'), t12 - .13, 'dream_raid', pos(st('meet')), -3.5, .004, .02); D.music(t12, st('says998') + .25, 'dream_raid', pos(t12), -2, .002, .6); D.dead(t12 - .12, t12 - .004)
    for i, (a, b, x, k, db) in enumerate(((0, 7, 'amb_wind', 0, -22), (7, 15.5, 'amb_birds_after_rain', 9, -24), (15.5, 21.2, 'amb_wind', 20, -19), (21.2, 28.2, 'amb_wind', 50, -23), (28.2, 31, 'fire', 0, -20), (31, 35.3, 'amb_wind', 40, -16), (35.3, 48.1, 'amb_wind', 70, -23), (48.1, 61.2, 'amb_wind', 90, -22), (61.2, 120, 'amb_wind', 10, -23))): D.air(D.amb, beat(a) if a else 0, min(beat(b), st('says998') + 2), H_('fire_big') if x == 'fire' else x, k, db, .05, .05, 4000)
    a = 0.; [D.bong(x, .6, -6) for x in (.35, .85, 1.3)]; D.boot(1.7, -8)
    [D.boot(beat(b), -7, .4) for b in range(1, 7)]; [D.soft(beat(b + .5), -13, 1.1, -.4) for b in range(1, 7)]
    for i, (b, m) in enumerate(M.HITS + M.FAST):
        t = beat(b); D.big(t, -6, .65 + .02 * (i % 4), (-.2, .2)[i % 2]); D.soft(t + .6 * BT, -13); D.plate(t + .5 * BT, -14)
        if m in (2, 7, 9): D.ground(t, -2, 1.1)
        elif m == 10: D.ground(t, 1, 1.6)
        elif m == 5: D.body(t, -2, .7); D.plate(t, -7)
        else: D.steel(t, -2, .85 + .05 * (i % 3))
        D.hit(t, f'm{m}')
    t = beat(40); D.go(t, K_('armour_hit'), -6, 1., cut=.5); D.swing(t, -8); D.hit(t, 'touch'); t = beat(42.5); D.go(t, HUNT('steel_slide'), -11, .6, cut=.5, lp=5000); D.plate(t, -9, .6)
    a, b = st('press'), st('sand')
    t = beat(64); D.go(t, SFX('snowhit.wav'), -3, .8, cut=.6); D.go(t, K_('sand_steps'), -7, 1., cut=.6); D.hit(t, 'sand'); D.body(beat(65), -6)
    t = beat(72); D.big(t, -5, .7); D.steps(beat(68), beat(71.5), BT, -12, 1.2); D.swing(t + .1, -7, 1.); t = beat(79); D.go(t, K_('lid_ring'), -6, .7, cut=1.2, lp=5000); D.steel(t, -3, .8); D.hit(t, 'helmet'); D.man(t + 2 * BT, -9); D.go(t + 3.4 * BT, K_('helmet_roll'), -13, .8, cut=.9, p=.4)
    a = st('raises'); D.plate(a + .2, -8, .55); D.go(a + .5, 'leather_creak', -14, .7, cut=.6); D.air(D.m, a + .6, t12 - .13, 'amb_wind', 33, -16, .9, .02, 1500)
    D.big(t12, -2, .5); D.go(t12, 'explosion', 1, .7, cut=1.8, out=1.4, lp=1600, room=BIG); D.go(t12, 'rock_hit', -1, .7, cut=1.2); D.deepen(t12, 1); D.go(t12, 'rocks_long', -6, .9, cut=3., out=2., p=.2); D.go(t12, K_('steel_bang')[S_(1.):S_(2.)], -3, .5, cut=.8, lp=3500); D.hit(t12, 'TWELVE')
    a = st('runs'); D.steps(a + .05, end('runs') - .25, .145, -9, 1.2, (-.5, .3)); [D.go(a + x, 'rock_hit', -12, 1.2, cut=.3, p=p) for x, p in ((.4, -.4), (.95, 0), (1.5, .4))]; t = st('apex'); D.cloth(t + .1, -11); D.air(D.m, t, end('apex'), 'amb_wind', 20, -14, .3, .05, 4000)
    t = st('answer') + .34; D.swing(t, -4, .8); D.steel(t, 0, .9); D.go(t, K_('bell_great'), -12, 2.2, cut=1.2, out=.9, room=None); D.hit(t, 'answer'); t = st('splits') + .3; D.go(t, P('ice_crack'), -7, .8, cut=.9, lp=5000); D.go(t + 1.3, K_('armour_drop1'), -6, .8, cut=.9); D.go(t + 1.42, K_('helmet_roll'), -12, .8, cut=.9)
    a = st('says998'); D.music(a + .1, st('b998') - .12, 'sad_piano', 0, -11, 1., .05); D.plate(st('readyw') + 1.2, -12, .6); t = st('readyw') + r.n('readyw') - .35; D.big(t, -6, .6); D.bong(st('b998'), 2.1, 3.); D.air(D.amb, st('says998') + 2, st('b998') - .12, 'amb_wind', 80, -25, .2, .02, 2500)
    D.voices(r.SAY, 4, ARENA); D.wet(st); D.finish(wav, end=.2)
