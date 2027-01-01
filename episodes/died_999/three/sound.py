# The sound of the 3D sample (scene.js has the same times): python3 sound.py out.wav
import sys, os; D9 = os.path.dirname(os.path.abspath(__file__)) + '/..'; sys.path.insert(0, D9)
from part1_score import *
L, GT, HIT, W0 = 17.6, .45, 13.02, 1.15; D = Desk(L); A = D.air
A(D.amb, 0, 9.9, K_('arena_cheer'), 1, -24); A(D.amb, HIT + .1, 15.68, K_('arena_cheer'), 4, -19, .15, .02); D.burst(GT, 0, 0)
for k in range(1, 8): D.boot(W0 + .45 * k, -13 + 1.4 * k, 0)
A(D.bed, W0 + .45, 9.7, 'black_knight', MARCH, -8, .05, .25, k=STEP)
D.say(4.62, 2, 'voice', -.5, ARENA)
D.go(7.1, HUNT('air_2'), -12, .7); D.go(7.3, 'leather_creak', -14, .8, cut=.4); D.go(9.42, HUNT('air_4'), -8, .7)
D.go(9.9, 'impact_deep', -6, .5, cut=1.4, out=1.2, lp=300); A(D.amb, 9.9, 12.9, 'amb_birds_after_rain', 3, -34, .2, .1, 900)   # time stands still: nearly nothing
D.dead(HIT - .12, HIT - .005); D.go(HIT, SFX('bodyhit1.mp3'), 2, .8, cut=.6); D.go(HIT, 'impact_deep', 1, .6, cut=1., out=.8, lp=400); D.go(HIT, K_('armour_crash'), -2, .8, cut=1.1); D.go(HIT, 'explosion', -5, .6, cut=1.2, out=1., lp=800); D.hits.append((HIT, 'hit'))
D.go(HIT + .45, K_('helmet_roll'), -9, cut=1.6, out=.5, p=.5)
D.go(14.05, K_('armour_move1'), -12, .7); D.go(14.2, 'impact_deep', -8, .7, cut=.5, lp=400); D.bong(15.7, 1.9); D.finish(sys.argv[1], end=.6)
