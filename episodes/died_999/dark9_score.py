# The sound of dark9.py, on the picture's clock: one piece of fight music that stops before the last stroke, and comes back with it.   python3 dark9.py mix out.wav
from fx9 import *
def mix(wav, M):
    at, LEN, B, FR = M.at_, M.LEN, M.B, M.FR; D = Foley(LEN); t12 = 82.88; wind = lambda a, b, s=0, db=-20: D.air(D.amb, a, b, 'amb_wind', s, db, .1, .1, 3000)
    a, z, h = at['dash'], at['apex'], at['strike'] + M.CUTS
    # before: wind, one low note, two pairs of eyes
    wind(0, a + 1); D.music(0, a - .05, 'threat_drone', 2, -6, .1, .05); D.go(.1, 'flag' if 0 else K_('flag_flap'), -13, .8, cut=.8); t = at['raven'] + .28; D.go(t, 'braam', -7, .7, cut=1.3, out=.5); D.plate(at['raven'] + .05, -9, .7); t = at['gaze'] + .42; D.go(t, 'fire_hit', -5, .9, cut=.6); D.go(t, 'impact_deep', -2, .8, cut=.5, lp=400, room=None); D.hit(t, 'eyes')
    t = at['grip'] + .22; D.go(t, K_('armour_move2'), -9, 1.3, cut=.3, lp=3500); D.go(t + .08, HUNT('steel_slide'), -12, 1.1, cut=.4); t = at['lifts9'] + .2; D.swing(t + .25, -5, .6); D.plate(t, -6, .7); D.go(t + .1, HUNT('steel_slide'), -8, .7, cut=.6, lp=5500)
    # the fight: 42 beats in the run up to the leap; the piece's own quieter bars lie under the fall against the pillar
    n = 44; D.music(a, at['pillar'] + .7 * B, 'dream_raid', t12 - n * B, -1.5, .004, .02); D.music(at['pillar'] + .7 * B, at['rise'] + 2 * B, 'threat_drone', 4, -5, .02, .02); D.music(at['rise'] + 2 * B, z - .03, 'dream_raid', t12 - 16 * B, -.5, .004, .02); D.soft(a + .05, -6, .9); D.big(a + .30, -3, .8); D.steps(a + .34, at['first'] - .05, .095, -11, 1.3, (.3, -.2)); D.air(D.m, a + .32, at['first'], HUNT('steel_slide'), .05, -14, .02, .05, 6000, .8)
    f = at['first']; D.big(f + B, -1, .6); t = f + 2.5 * B; D.swing(t, -6, 1.1); D.steel(t, 0, 1.); D.go(t, 'impact_deep', 0, .8, cut=.5, lp=400, room=None); D.hit(t, 'first')
    for i, (b, *_) in enumerate(M.FL): t = at['flurry'] + b; D.swing(t, -8, .95 + .05 * (i % 3), (-.3, .3)[i % 2]); D.steel(t, (-4, -2, 1)[(i % 2) + (i == 8)], .9 + .07 * (i % 4), (-.2, .2)[i % 2]); D.soft(t + .10, -12); D.hit(t, f'blow{i}')
    t = at['split']; D.go(t, 'braam', -6, .9, cut=.8, out=.3); D.swing(t + .05, -4, .6)
    t = at['pillar'] + .75 * B; D.body(t, 0, .7); D.ground(t, 3, 1.5); D.go(t, 'rocks_long', -4, .9, cut=1.6, out=.9); D.plate(t + .05, -6, .9); D.hit(t, 'pillar'); D.cloth(at['pillar'], -8, 1.2); D.soft(t + .42, -4, .8)
    t = at['blood9']; [D.go(t + x, K_('heart'), -5, .9, cut=.4, lp=500, room=None) for x in () ]; D.go(t + .62, 'fire_hit', -2, .9, cut=.6); D.go(t + .62, 'impact_deep', 0, .8, cut=.5, lp=400, room=None); D.hit(t + .62, 'eyes again')
    t = at['rise'] + 2 * B; D.air(D.m, at['rise'], t, H_('fire_wind'), .3, -13, .4, .01, 2500, .8); D.go(t, 'explosion', 2, .75, cut=1.4, out=.9, lp=2200); D.ground(t, 3, 1.6); D.go(t, 'rocks_long', -6, 1., cut=1.5, out=.8); D.deepen(t, -1); D.hit(t, 'rise'); D.air(D.m, t, at['storm'], H_('fire_wind'), .6, -11, .02, .1, 4000, 1.)
    for i, (b, _) in enumerate(M.CH): t = at['storm'] + b; D.swing(t, -4, 1. + .08 * i, (.4, -.4)[i % 2]); D.steel(t, -3 + i, .8 + .06 * i, (-.3, .3)[i % 2]); D.body(t, -6, .9); D.hit(t, f'storm{i}')
    t = at['bladerun']; D.steps(t + .05, t + 2 * B - .05, .11, -7, 1.3, (.4, -.3)); D.air(D.m, t, t + 2 * B, HUNT('steel_slide'), .05, -12, .02, .05, 6000, 1.1); D.swing(t + 2 * B, -3, .7); D.cloth(t + 2 * B + .05, -6, 1.)
    t = at['lock'] + .5 * B; D.big(t, -5, .6); D.steel(t, 0, .8); D.hit(t, 'lock'); [D.go(t + .2 + .28 * i, HUNT('steel_slide'), -9, .8 + .1 * i, cut=.3, lp=6000) for i in range(3)]
    t = at['thrown'] + B; D.big(t, -2, .55); D.steel(t, 0, .7); D.body(t, -4); D.hit(t, 'thrown'); D.cloth(t + .2, -8, 1.2); D.soft(at['thrown'] + 2.9 * B, 2, .9); D.ground(at['thrown'] + 2.9 * B, -8, .9)
    t = at['slam'] + B; D.big(t, -1, .5); D.steel(t, -4, .55); D.ground(t, 2, 1.5); D.go(t, 'explosion', 0, .7, cut=.9, out=.5, lp=1400); D.hit(t, 'slam')
    # nothing but cloth, and then the stroke
    wind(z, h - .32, 30, -24); D.cloth(z + .1, -12, .7); D.air(D.m, at['ember'], h - .30, H_('fire_wind'), .3, -15, .3, .01, 1500, .7)
    D.dead(h - .30, h - .02); D.go(h - .29, HUNT('steel_slide'), -7, 1.25, cut=.27); D.music(h, LEN if not M.CAPTION else at['last'] - .02, 'dream_raid', t12, -1, .002, .6); D.swing(h, -3, .8); D.steel(h, 1, .9); D.go(h, 'explosion', 1, .7, cut=1.1, out=.8, lp=1600); D.deepen(h, 0); D.hit(h, 'strike')
    t = h + 1.55 * B; D.swing(t, -5, 1.2); D.go(t, K_('armour_crash'), -5, 1., cut=.6, lp=7000); D.body(t, -3, .7); D.hit(t, 'late'); t = h + 2.5 * B + .35; D.plate(t, -4, .6); D.ground(t, -5, 1.); [D.go(at['cracked'] + .24 + .2 * i, P('ice_crack'), -5 - i, .8 + .12 * i, cut=.35, lp=5000) for i in range(3)]; D.cloth(at['last'] + .1, -11, .8); wind(at['cracked'], LEN, 60, -24)
    D.finish(wav, end=.5)
