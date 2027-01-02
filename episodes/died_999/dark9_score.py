# The sound of dark9.py, on the picture's clock: one piece of fight music that stops before the last stroke, and comes back with it.   python3 dark9.py mix out.wav
from fx9 import *
def mix(wav, M):
    at, LEN, B, FR = M.at_, M.LEN, M.B, M.FR; D = Foley(LEN); p4 = M.part4.R4; t12 = 44.01 + p4.st('twelve') + .42 - p4.st('meet'); wind = lambda a, b, s=0, db=-20: D.air(D.amb, a, b, 'amb_wind', s, db, .1, .1, 3000)
    a, z, h = at['dash'], at['apex'], at['strike'] + M.CUTS
    # before: wind, one low note, two pairs of eyes
    wind(0, a + 1); D.music(0, a - .05, 'threat_drone', 2, -6, .1, .05); D.go(.1, 'flag' if 0 else K_('flag_flap'), -13, .8, cut=.8); t = at['raven'] + .28; D.go(t, 'braam', -7, .7, cut=1.3, out=.5); D.plate(at['raven'] + .05, -9, .7); t = at['gaze'] + .42; D.go(t, 'fire_hit', -5, .9, cut=.6); D.go(t, 'impact_deep', -2, .8, cut=.5, lp=400, room=None); D.hit(t, 'eyes')
    t = at['grip'] + .22; D.go(t, K_('armour_move2'), -9, 1.3, cut=.3, lp=3500); D.go(t + .08, HUNT('steel_slide'), -12, 1.1, cut=.4); t = at['lifts9'] + .2; D.swing(t + .25, -5, .6); D.plate(t, -6, .7); D.go(t + .1, HUNT('steel_slide'), -8, .7, cut=.6, lp=5500)
    # the fight
    D.music(a, z - .03, 'dream_raid', t12 - 20 * B, -1.5, .004, .02); D.soft(a + .05, -6, .9); D.big(a + .30, -3, .8); D.steps(a + .34, at['first'] - .05, .095, -11, 1.3, (.3, -.2)); D.air(D.m, a + .32, at['first'], K_('sand_slide') if 0 else HUNT('steel_slide'), .05, -14, .02, .05, 6000, .8)
    f = at['first']; D.big(f + B, -1, .6); t = f + 2.5 * B; D.swing(t, -6, 1.1); D.steel(t, 0, 1.); D.go(t, 'impact_deep', 0, .8, cut=.5, lp=400, room=None); D.hit(t, 'first')
    t = at['lock'] + .5 * B; D.big(t, -5, .6); D.steel(t, 0, .8); D.hit(t, 'lock'); [D.go(t + .2 + .28 * i, HUNT('steel_slide'), -9, .8 + .1 * i, cut=.3, lp=6000) for i in range(3)]
    t = at['thrown'] + B; D.big(t, -2, .55); D.steel(t, 0, .7); D.body(t, -4); D.hit(t, 'thrown'); D.cloth(t + .2, -8, 1.2); D.soft(at['thrown'] + 2.9 * B, 2, .9); D.ground(at['thrown'] + 2.9 * B, -8, .9)
    t = at['slam'] + B; D.big(t, -1, .5); D.steel(t, -4, .55); D.ground(t, 2, 1.5); D.go(t, 'explosion', 0, .7, cut=.9, out=.5, lp=1400); D.hit(t, 'slam')
    # nothing but cloth, and then the stroke
    wind(z, h - .32, 30, -24); D.cloth(z + .1, -12, .7); D.air(D.m, at['ember'], h - .30, H_('fire_wind'), .3, -15, .3, .01, 1500, .7)
    D.dead(h - .30, h - .02); D.go(h - .29, HUNT('steel_slide'), -7, 1.25, cut=.27); D.music(h, LEN, 'dream_raid', t12, -1, .002, .6); D.swing(h, -3, .8); D.steel(h, 1, .9); D.go(h, 'explosion', 1, .7, cut=1.1, out=.8, lp=1600); D.deepen(h, 0); D.hit(h, 'strike')
    t = h + 1.55 * B; D.swing(t, -5, 1.2); D.go(t, K_('armour_crash'), -5, 1., cut=.6, lp=7000); D.body(t, -3, .7); D.hit(t, 'late'); t = h + 2.5 * B + .35; D.plate(t, -4, .6); D.ground(t, -5, 1.); [D.go(at['cracked'] + .24 + .2 * i, P('ice_crack'), -5 - i, .8 + .12 * i, cut=.35, lp=5000) for i in range(3)]; D.cloth(at['last'] + .1, -11, .8); wind(at['cracked'], LEN, 60, -24)
    D.finish(wav, end=.5)
