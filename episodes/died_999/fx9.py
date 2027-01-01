# The blows, steps and falls that the sounds of sections 3b to 8 share. One set of recordings, so a sword always sounds like the same sword.
import json
from part1_score import *
P = lambda n: load(f'{P1}{n}.mp3')
class Foley(Desk):
    def hit(s, t, k='hit'): s.hits.append((t, k))
    def swing(s, t, db=-9, k=.9, p=0.): s.go(t - .07, HUNT(f'air_{1 + int(t * 31) % 6}'), db, k, cut=.35, out=.2, p=p)
    def big(s, t, db=-6, k=.75, p=0.): s.go(t - .07, HUNT('air_big'), db, k, cut=.45, out=.25, p=p)
    def steel(s, t, db=-3, k=1., p=0.): x = int(t * 37) % 3; s.go(t, K_('steel_bang')[S_(1.):S_(2.)] if x == 0 else H_(('clash_a', 'clash_b')[x - 1]), db, .82 * k, cut=.5, lp=6000, p=p); s.go(t, 'impact_deep', db - 4, .8 * k, cut=.4, lp=400, room=None)   # never the same one twice in a row
    def ground(s, t, db=-3, big=1., p=0.): s.go(t, K_('dirt_step'), db - 2, .7 / big, cut=.4, p=p); s.go(t, 'rock_hit', db - 3, .85 / big, cut=.6, p=p); s.go(t, 'impact_deep', db, .7 / big, cut=.5, lp=350, room=None); big > 1.2 and (s.go(t, 'explosion', db - 4, .65, cut=.9, out=.6, lp=800, room=None), s.air(s.m, t + .05, t + 1.4, H_('cave_in'), .3, db - 11, .02, .9, 3500, p=p))
    def body(s, t, db=-4, k=.8, p=0.): s.go(t, SFX(('bodyhit1.mp3', 'bodyhit2.mp3')[int(t * 41) % 2]), db, k, cut=.35, p=p)
    def plate(s, t, db=-10, k=.8, p=0.): s.go(t, K_(f'armour_move{1 + int(t * 50) % 3}'), db, k, cut=.45, p=p)
    def soft(s, t, db=-14, k=1.1, p=0.): s.go(t, 'boot_step', db, k, cut=.25, p=p); s.go(t, K_('dirt_step'), db - 1, k, cut=.25, p=p)
    def steps(s, a, b, dt, db=-14, k=1.1, p=(0., 0.)): [s.soft(t, db - i % 2, k, float(np.interp(t, (a, b), p))) for i, t in enumerate(np.arange(a, b, dt))]
    def music(s, a, b, x, at, db=-4, i=.006, q=.03): s.air(s.bed, a, b, x, at, db, i, q)
    def deepen(s, t, db=-5): s.go(t, 'boom_trailer', db, .8, cut=1.6, out=1.2, lp=200, room=None)
    def cloth(s, t, db=-13, k=.9, p=0.): s.go(t, K_('flag_flap'), db, k, cut=.6, p=p)
    def voices(s, say, n, place): [s.say(t, i, f'voice{n}', -.5, place(t) if callable(place) else place, rdb=-14) for t, i in say]
