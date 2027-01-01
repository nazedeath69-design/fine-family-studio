# The sound of part8.py: crickets are not needed; a quiet night, two seconds of nothing, and rain.   python3 part8.py mix out.wav
from fx9 import *
def mix(wav, M):
    r = M.R8; st, end = r.st, r.end; D = Foley(r.LEN); k = st('black8'); D.music(0, k, 'night_calm', 2, -9, .8, .4); D.air(D.amb, 0, k, 'amb_wind', 70, -29, .5, .3, 1500); D.cloth(.5, -20)
    D.dead(k + .45, st('wake8') - .35, .3); w = st('wake8'); D.air(D.m, w - .3, st('rain8'), HUNT('rain_roof'), 1., -15, .5, .02, 5000)   # in the dark one waits for the bell. It is not the bell
    a = st('rain8'); D.air(D.amb, a, st('number8'), 'amb_rain', 5, -15, .01, .1); D.theme(a + .02, r.LEN, -4, .02); D.steps(a + .05, a + 1.35, .17, -9, 1.15, (-.5, 0)); [D.go(a + x, P('fountain_splash'), d, c, cut=.35, out=.2) for x, d, c in ((.22, -13, 1.6), (.56, -13, 1.5), (.9, -12, 1.7), (1.5, -6, 1.3), (2.13, -9, 1.5), (2.76, -10, 1.6))]; D.air(D.m, a + 1.3, end('rain8'), 'amb_playground', 2, -24, .2, .2)
    a = st('hat8'); D.go(a + .4, K_('flag_flap'), -9, 1.2, cut=.6); D.air(D.m, a + .3, a + 1.2, 'amb_wind', 33, -15, .2, .4, 4000); D.air(D.m, a + .8, end('hat8'), K_('man_laugh'), .6, -16, .05, .2, None, 1.1)
    a = st('number8'); D.air(D.amb, a, st('end8'), 'amb_market', 6, -25, .1, .1); D.air(D.amb, a, st('end8'), 'amb_birds_after_rain', 4, -26, .1, .1); t = a + .62; D.go(t, 'wood_smash1', -6, 1.1, cut=.3); D.hit(t, 'plate'); [D.go(a + x, H_('chalk'), -15, .8, cut=.35, lp=3500) for x in (.95, 1.2)]
    a = st('sword8'); D.go(a + .3, HUNT('steel_slide'), -12, .5, cut=.5, lp=4000); t = a + 1.17; D.big(t - .1, -7, .6); D.body(t, -3, .9); D.steel(t, -1, .6); D.ground(t, -4); D.hit(t, 'falls'); D.air(D.m, a, t - .1, K_('arena_cheer'), 2, -16, .2, .05); D.air(D.m, t + .2, end('sword8') + .3, K_('men_laugh'), .4, -15, .1, .3)
    a = st('end8'); D.air(D.amb, a, r.LEN, 'amb_rain', 20, -19, .1, .9); D.deepen(st('fin8') + .9, -14); D.voices(r.SAY, 8, ARENA); D.finish(wav, end=.9)
