# The sound of trailer9.py, on the picture's clock: the film's own voices, music and blows.   python3 trailer9.py mix out.wav
from fx9 import *
def mix(wav, M):
    at, LEN, B, BT = M.at_, M.LEN, M.B, M.part4.BT; D = Foley(LEN); end = lambda n, k=0: at(n, k) + [c[1] for c in M.CUT if c[0] == n][k]; wind = lambda a, b, s=0, db=-22: D.air(D.amb, a, b, 'amb_wind', s, db, .05, .05, 3000)
    film = lambda n, q, k=0: at(n, k) + (q - [c for c in M.CUT if c[0] == n][k][2]) / [c for c in M.CUT if c[0] == n][k][3]   # a moment of the film's shot, on this clock
    # the sword comes down, the picture stops, and then the blow
    stop = film('look', 1.05); hit = film('lifts', M.SL); D.music(0, stop, 'black_knight', .03, -4, .002, .004); D.go(.03, 'impact_deep', -5, .7, cut=.8, lp=500); D.go(.2, HUNT('steel_slide'), -10, .7, cut=.6); D.big(at('look'), -5, .55); put(D.m, hit - .55, fade(pitch(HUNT('air_big')[::-1], .8)[-S_(.45):], .2, .01), -7, False)
    D.dead(hit - .09, hit); D.go(hit, K_('anvil_hit'), -1, .62, cut=.6, out=.5); D.go(hit, K_('steel_bang'), 0, .55, cut=.7, out=.5, lp=7000); D.go(hit, 'explosion', -1, .6, cut=.7, out=.5, lp=1200, room=None); D.hit(hit, 'GREAT')
    for n, tail in (('#1', .8), ('#12', .5), ('#600', .45), ('#999', .95), ('card', 2.6)): D.bong(at(n), tail, 1.)
    # boots, and his tune starts with them
    t = film('boots', M.BN); D.morning(at('boots'), at('#12'), .05); D.go(film('boots', part1_TH(M)), HUNT('air_2'), -12, .9, cut=.25, p=.3); D.go(t, 'boot_step', 0, 1.25, cut=.3); D.body(t, -4, .9); D.hit(t, 'boot'); D.theme(t, at('#12') - .1, -5, 0.02); D.theme(at('inside') + .03, at('ram1') - .1, -5, .03)
    a = at('inside'); D.go(a + .05, H_('stone_knock'), -7, 1.1, cut=.3); D.plate(a + .25, -10, .6); a = at('points'); D.plate(a + .1, -8, .7); D.go(a + .45, K_('cow_moo2'), -8, .95, cut=.6, peak=False, p=.3)
    # five places, five foes: one blow to a cut
    bar = lambda n: 4.04 + 4 * B * n; a = at('ram1'); D.music(a, at('met8') - .05, 'taiko_ninjas', bar(1), -3.5, .004, .04); wind(a, at('#600'), 20)
    t = a + B; D.ground(t, -2, 1.1); D.body(t, -3, .6); D.hit(t, 'ram')
    for x in (1.6, 2.3): t = film('mag3', x * B); D.swing(t, -6, 1.15); D.steel(t, -5, 1.25); D.hit(t, 'magpie')
    t = at('tow1') + B; D.big(t, -5, .6); D.ground(t, 0, 1.4); D.hit(t, 'tower'); t = at('emb1') + B; D.go(t, K_('armour_crash'), -8, 1.35, cut=.5, lp=7000); D.go(t, 'fire_hit', -4, .9, cut=.6); D.body(t, -3); D.hit(t, 'chain')
    for x in (1, 1.5, 2): t = film('gar2', x * B); D.swing(t, -8, 1.1); D.steel(t, -4, 1.1); D.hit(t, 'garrick')
    D.go(at('eleven8') + 1.0, K_('lid_ring'), -12, 1.7, cut=.5)
    # the duel. The great return of the music falls on the last blow
    p4 = M.part4.R4; b0 = p4.st('meet'); t12 = 44.01 + p4.st('twelve') + .42 - b0; a, z = at('press2'), film('answer', .34); D.music(a, z - .12, 'dream_raid', t12 - .11 - (z - a), -3.5, .004, .02); D.music(z, at('splits') + .1, 'dream_raid', t12, -2, .002, .25)
    for n in ('press2', 'bench'):
        for b in [x[0] for x in M.part4.HITS + M.part4.FAST] + [72, 79]:
            t = film(n, b0 + b * BT - p4.st(n))
            if at(n) + .05 < t < end(n) - .05: D.big(t, -6, .7); D.steel(t, -2, .9); D.hit(t, n)
    a = at('runs'); D.steps(a + .05, end('runs') - .1, .145, -8, 1.2, (-.3, .3)); D.cloth(at('apex') + .1, -10); D.go(at('apex') + .12, 'fire_wind', -10, 1., cut=.9, out=.5)
    D.dead(z - .09, z); D.swing(z, -4, .8); D.steel(z, 0, .9); D.go(z, 'explosion', 0, .7, cut=1.1, out=.8, lp=1600); D.deepen(z, 0); D.hit(z, 'answer'); D.go(at('splits') + .1, P('ice_crack'), -9, .8, cut=.9, lp=5000)
    # then something rises
    a = at('splits'); D.music(a, at('#999') - .12, 'threat_drone', 2, -9, .4, .01); wind(a, at('over5'), 80, -25); a = at('over5'); D.go(a + .02, 'braam', -5, .8, cut=1.7, out=.8); D.air(D.m, a, at('#999') - .12, H_('fire_wind'), .3, -17, .3, .02, 1200, .5); [D.go(at('swords5') + .12 + .17 * i, HUNT('steel_slide'), -8, .75 + .06 * i, cut=.4, lp=5500, p=(-.5, .5, -.3, .3)[i]) for i in range(4)]
    a = at('four7'); D.music(a, LEN, 'heroic_arcana', 43.78, -3, .004, .1); t = film('four7', M.part7.FO)
    if a < t < end('four7'): D.big(t, -4, .5); D.steel(t, 1, .55); D.ground(t, 0, 1.4); D.hit(t, 'four')
    t = at('wake'); D.go(t - .25, HUNT('air_big'), -12, .8, cut=.3, run=True)
    for t, j in M.SAY:   # the piece of the recording that is used, at the loudness of the film's voices
        n, i, _, a, b = M.L9[j]; x = load(f'{M.D9}/voice{n}/{i:02d}.wav')[S_(a):S_(b)]; e = np.sqrt((x ** 2).mean(1)); x = fade(x, .008, .04) * float(np.clip(.13 / np.sqrt((e[e > .02] ** 2).mean()), .7, 1.8)); put(D.v, t, voice(x, LINES(f'voice{n}')[i]['energy']), -.5, False)
    D.finish(wav, end=.06)
part1_TH = lambda M: M.part1.TH
