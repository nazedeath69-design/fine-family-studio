# The sound of part5.py: a talk under a bridge, and then the lamps go out.   python3 part5.py mix out.wav
from fx9 import *
def mix(wav, M):
    r = M.R5; st, end = r.st, r.end; D = Foley(r.LEN); water = lambda a, b, db=-27: D.air(D.amb, a, b, 'amb_rain', 12, db, .3, .2, 900, .6); d = 'ducks5'
    D.theme(.02, end('dash5'), -7, 0.02); D.steps(.05, 1.3, .17, -8, 1.15, (-.5, .6)); D.air(D.amb, 0, end('dash5'), 'amb_market', 3, -23, .05, .2)
    D.air(D.amb, st('bridge5'), st(d) + .4, 'amb_birds_after_rain', 2, -25, .3, .8); water(st('bridge5'), st('over5')); D.steps(st('bridge5') + .1, st('bridge5') + .95, .2, -11, 1.1, (-.5, -.1)); D.go(st('sit5') + .15, K_('wood_break'), -19, .6, cut=.3); D.body(st('hurt5') + .15, -15, 1.1)
    a = st('old1'); D.music(a, st('told5'), 'sad_piano_long', 0, -9, .9, .5); D.air(D.m, a + .2, st('old2'), 'amb_wind', 30, -23, .6, .6, 1500)
    for x, k in (('old1', -12), ('old2', -12), ('old3', -11)): D.deepen(st(x) + .05, k)
    t = st('old3') + 1.2; D.go(t, K_('steel_bang')[S_(1.):S_(2.)], -16, .6, cut=.9, out=.6, lp=2000, room=BIG); D.go(t + 1.3, K_('steel_bang')[S_(1.):S_(2.)], -18, .5, cut=.9, out=.6, lp=1600, room=BIG)
    a = st('told5'); D.body(a + .1, -14, 1.); D.music(st('afraid5'), st(d) + .3, 'sad_piano_long', st('afraid5') - st('old1'), -10, .4, .5); D.cloth(st('gotup5') + .3, -19)
    a = st(d); [D.go(a + .35 + .09 * i, K_('flag_flap')[S_(.1):S_(.35)], -12 - i % 3, 1.5 + .1 * i, cut=.2, p=.5 - .2 * i) for i in range(6)]; D.go(a + .3, P('fountain_splash'), -12, 1.3, cut=.6); water(a, st('over5'), -25)
    D.music(a + .9, st('push5') + M.HIT5 - .12, 'threat_drone', 2, -8, .8, .01); a = st('lamps5'); n = r.n('lamps5')
    for i in range(4): t = a + .3 + i * (n - .5) / 4; D.go(t, 'impact_deep', -7 + i, .7, cut=.6, lp=300, room=None); D.go(t, 'fire_wind', -15 + i, 1.2, cut=.45, p=-.5 + .33 * i); D.hit(t, 'lamp')
    a = st('over5'); D.go(a + .3, 'braam', -6, .8, cut=1.9, out=1.2); D.air(D.m, a, st('push5') + M.HIT5 - .12, H_('fire_wind'), .3, -17, .6, .02, 1200, .5); a = st('swords5'); [(D.go(a + .3 + .3 * i, HUNT('steel_slide'), -7, .75 + .06 * i, cut=.5, lp=5500, p=(-.5, .5, -.3, .3)[i])) for i in range(4)]
    a = st('push5'); t = a + M.HIT5; D.steps(a + .1, a + .85, .14, -9, 1.25, (-.5, .2)); D.body(t - .28, -5, 1.); D.big(t - .05, -5, .6); D.deepen(t, 0); D.go(t, 'impact_deep', -1, .6, cut=.9, out=.7, lp=500); D.hit(t, 'her')
    a = st('taken5'); D.dead(t + .5, a + .05, .2); D.music(a + .1, st('reach5') + .2, 'sky_choir', 4, -12, .8, .5); D.go(a + 1.1, P('glass_tinkle'), -16, .7, cut=1.2, out=.9, lp=5000)
    t = st('hammer5') + .42; D.go(t, K_('steel_bang')[S_(1.):S_(2.)], -8, 1.1, cut=.5, lp=5000); D.ground(t, -9); D.hit(t, 'hammer'); t = st('lantern5') + .55; D.go(t, K_('lid_ring'), -12, .9, cut=1.1, lp=4000); D.hit(t, 'lantern')
    a = st('eyes5'); D.plate(a + .15, -8, .6); D.big(end('eyes5') - .15, -5, .55); t = st('breaks5') + .62; D.air(D.m, st('reach5'), t - .11, 'amb_wind', 60, -18, .3, .01, 1000); D.dead(t - .11, t); D.go(t, K_('bell_great'), 2., .8, cut=2.1, out=1.6, room=None); D.go(t, 'rocks_long', -7, 1.1, cut=1.6, out=1.2); D.go(t, P('metal_clang'), -5, .6, cut=1., lp=4000); D.deepen(t, 0); D.hit(t, 'breaks')
    D.voices(r.SAY, 5, ARENA); D.wet(st); D.finish(wav, end=.3)
