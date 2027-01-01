# The sound of part3.py. Every time comes from the picture's own clock. While the song is sung nothing silences it; the blows lie in it.
#   python3 part3.py mix out.wav
import sys, os
_d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [f'{_d}/../sealed_1000', f'{_d}/../sweeper']
from part1_score import *
P = lambda n: load(f'{P1}{n}.mp3')
def mix(wav, M):
    st, n9, B, BE = M.st3, M.n3, M.B_, M.BE; end = lambda k: st(k) + n9(k); D = Desk(M.LEN3); go, air, boot = D.go, D.air, D.boot; wind, birds, cheer = load(f'{LIB}/music/amb_wind.mp3'), load(f'{LIB}/music/amb_birds_after_rain.mp3'), K_('arena_cheer'); day = lambda a, b, at=0, db=-22: air(D.amb, a, b, wind, at, db, .05, .05, 3000); inside = []
    hit = lambda t, k: (inside if M.SONG0 <= t < st('scratch') else D.hits).append((t, k)); beat = lambda n, b: st(n) + float(np.interp(b, range(40), [BE[min(len(BE) - 1, B0[n] + i)] - BE[B0[n]] for i in range(40)])); B0, k = {}, 0
    for n, l, _ in M.S3:
        if isinstance(l, tuple): B0[n] = k; k += l[1]
    def swing(t, db=-8, k=.7): go(t - .07, HUNT('air_big'), db, k * 1.25, cut=.35, out=.2)   # his great blade
    def clang(t, db=-2, k=.7, p=0.): go(t, K_('steel_bang')[S_(1.):S_(2.)], db, k, cut=.5, lp=6000, p=p); go(t, 'impact_deep', db - 3, .7, cut=.5, lp=400, room=None)
    def sand(t, db=-6, big=1.): go(t, K_('dirt_step'), db, .7 / big, cut=.4); go(t, 'impact_deep', db - 1, .7 / big, cut=.5, lp=350, room=None); go(t + .03, SFX('snowhit.wav'), db - 6, .8, cut=.4)
    def fly(t, p=.4, k=1.): D.man(t, -10, k, p)
    def soft(t, db=-14): go(t, 'boot_step', db, 1.1, cut=.25); go(t, K_('dirt_step'), db - 1, 1.1, cut=.25)
    # ---- 51, 52, 53: a nail, and the hammer. His march, chopped by the bell
    for i, b in enumerate(('b51', 'b52', 'b53')):
        a = st(f'nail{i}'); t = a + .42; air(D.bed, a, st(b) - .11, 'black_knight', .03 + .6 * i, -5, .004, .01, k=STEP); day(a, st(b), 3 * i); swing(t, -7, .62); clang(t, 0, .78 - .1 * i); sand(t + .01, -5 + i, 1. + .25 * i); go(t + .02, K_('armour_crash'), -9, .9 - .1 * i, cut=.4); hit(t, 'nail'); D.bong(st(b), 1.3, 1.5)
    # ---- 60: he turns his hip. The blade is slow for a moment, and so is the air
    a = st('turn60'); t = a + .95; day(a, st('two'), 20, -23); go(a + .2, K_('armour_move3'), -13, .6, cut=.6, p=-.3); put(D.m, t - .55, fade(pitch(HUNT('air_big')[::-1], .62)[-S_(.5):], .25, .01), -7, False); go(t, HUNT('air_big'), -4, .45, cut=.6, out=.3); sand(t + .42, -2, 1.3); go(t + .43, K_('steel_bang')[S_(1.):S_(2.)], -7, .55, cut=.5, lp=3500); hit(t + .42, 'ground')
    a = st('cheers'); D.theme(a + .02, D_ := M.AT3[0] + M.D3[0] + .30 - .1, -6, .0); [soft(a + x, -12) for x in (.41, .82, 1.24)]; air(D.m, a + .05, a + 1.3, K_('man_laugh'), .6, -15, .05, .2, None, 1.25, .2)
    a = st('chain'); go(a + .55, K_('bell_great'), -9, 4.2, cut=1.2, out=.9, lp=6500, room=BIG); go(a + .55, K_('lid_ring'), -22, 1.1, cut=.6, lp=5000); hit(a + .55, 'chime')
    a = st('two'); t = M.AT3[0] + M.D3[0] + .30; day(a, st('b61'), 40); [soft(a + x, -16) for x in np.arange(.2, t - a - .3, .286)]; swing(t, -7, .6); clang(t, 0, .7); go(t, SFX('bodyhit1.mp3'), -4, .75, cut=.35); hit(t, 'two'); D.bong(st('b61'), 2., 2.); a = st('six7'); day(a, st('b67'), 55); [go(a + x, K_('pot_hit'), -13, 1.5 + .25 * (i % 2), cut=.12) for i, x in enumerate(np.arange(.17, 1.6, .331))]; D.bong(st('b67'), 2., 2.)
    # ---- the sweeper. Birds, a broom, a boy and a post
    a, z = st('hacks'), M.SONG0 - .05; air(D.amb, a, z, birds, 6, -25, .1, .3, 6000); day(a, z, 60, -25)
    for i in range(3): t = a + .34 + .62 * i; go(t - .08, HUNT('air_3'), -15, .9, cut=.2); go(t, K_('wood_break'), -5, .75 + .05 * i, cut=.25, p=.2); go(t, H_('stone_knock'), -6, .8, cut=.2, lp=2500, p=.2); hit(t, 'post')
    air(D.m, a, st('isweep') + .15, P('broom_sweep'), 1., -23, .3, .05, 6000, 1., -.3); air(D.m, st('isweep') + 1.15, end('isweep'), P('broom_sweep'), 3., -20, .05, .1, 6000)   # his broom never stops, but for the one second in which he answers
    a = st('huss9'); [(go(a + .3 + .5 * i, HUNT('air_2'), -3, .62, cut=.24), go(a + .3 + .5 * i, 'boot_step', -7, .8, cut=.2)) for i in range(3)]; [soft(a + .185 * i, -13) for i in range(10)]   # huss, huss, huss
    a = st('oneline'); air(D.m, a + .9, a + 2.05, K_('sand_steps'), .4, -13, .25, .4, 5000, .8); x = K_('blade_scrape'); air(D.m, a + .9, a + 2.0, x, 1., -19, .3, .4, 1600, .6); go(a + .95, 'leather_creak', -19, .9, cut=.4); air(D.bed, a + .2, st('copies') + M.CS - .12, 'tender_dawn', 15.9 - .7, -9, .5, .06)
    a = st('copies'); t = a + M.CS; go(t - .05, HUNT('air_5'), -7, .85, cut=.3); go(t, HUNT('katana_1'), -9, .85, cut=.4, lp=6500); go(t, K_('wood_break'), -4, 1.1, cut=.2); hit(t, 'cut'); t += 1.05; go(t - .5, P('gate_creak')[S_(1.6):S_(2.2)], -19, 1.2, peak=False, out=.1, lp=3000); go(t, 'wood_smash1', -5, .9, cut=.4); sand(t, -8); hit(t, 'falls')
    # ---- the song: "Uncharted Lands", from the line about the sand to the last beat of the chorus
    sg = load(f'{LIB}/music/song_uncharted.mp3'); i_, j_ = M.SONG['cut']; OB, s0 = M.SONG['beats'], M.SONG['start']; a_, b_ = S_(s0 + OB[i_]), S_(s0 + OB[j_]); n_ = S_(.012); f_ = np.linspace(0, 1, 2 * n_)
    f_ = f_[:, None] if sg.ndim > 1 else f_; sg = np.concatenate([sg[S_(s0):a_ - n_], sg[a_ - n_:a_ + n_] * (1 - f_) + sg[b_ - n_:b_ + n_] * f_, sg[b_ + n_:]]); air(D.bed, M.SONG0, st('scratch') - .01, sg, 0, -3, .004, .03); s = st; day(M.SONG0, st('scratch'), 0, -29)
    for i in range(4): t = beat('lines9', 2 * i); go(t + .35 * B * 2, K_('sand_steps')[S_(.2 * i):S_(.2 * i + .5)], -13, .9, cut=.45, out=.3)
    t = beat('kick3', 2); clang(t, -2, .62); go(t, SFX('bodyhit1.mp3'), -3, .7, cut=.35); hit(t, 'kick'); go(t - .1, HUNT('air_4'), -12, .8, cut=.2); fly(t + .62, .3, 1.1); soft(t + 1.2, -12)
    for i in range(4):
        t = beat(f'low{i}', 1 if i < 3 else 1.5); swing(t, -6, .8); go(t, HUNT('steel_slide'), -15, .7, cut=.3, lp=5000)
        if i < 3: clang(t, -4, .85); go(t, SFX('bodyhit2.mp3'), -4, .85, cut=.3); hit(t, 'low')
        else: soft(t + .52, -8); hit(t + .52, 'over')
    for b in ('b98', 'b99', 'b100', 'b186', 'b289'): go(s(b), K_('bell_great'), -5, cut=1.1, out=.8, room=None); hit(s(b), 'bell')
    for i in range(6): t = beat('dancers', i); soft(t, -11); go(t, 'boot_step', -14, .95, cut=.2, p=-.4); i % 2 and go(t, 'boot_step', -12, 1.2, cut=.2, p=.4)
    for n, at in (('dancers', 4), ('acro', 15), ('child', 30), ('hatman', 38)): air(D.amb, s(n), end(n), 'amb_market', at, -25, .05, .05)
    a = s('acro'); t = a + 2.2 * B; fly(t, 0, 1.3); go(t, SFX('bodyfall.mp3'), -5, 1., cut=.4); hit(t, 'mat'); go(beat('acro', 4.7), SFX('bodyfall.mp3'), -14, 1.2, cut=.3); soft(beat('acro', 5.5), -10)
    for i in range(3): t = beat('smith9', 2 * i); go(t + .05, K_('anvil_hit'), -7, .9, cut=.6, lp=6500, p=-.1); go(t, 'impact_deep', -10, 1., cut=.2, lp=400, room=None); hit(t, 'anvil'); go(t + .12, HUNT('air_2'), -19, 1., cut=.2, p=.3)
    air(D.amb, s('smith9'), end('smith9'), H_('fire_short'), .2, -24, .05, .05, 4000)
    for i in range(7): t = beat('circle', 2 * i); go(t, HUNT(f'air_{1 + i % 6}'), -9, .9, cut=.25, p=(-.5, .5)[i % 2]); go(t, K_(f'armour_move{1 + i % 3}'), -12, .9 + .03 * i, cut=.3, p=(-.5, .5)[i % 2]); hit(t, 'one more')
    a = s('moves'); [swing(a + b * B, -5, k) for b, k in ((M.T5, .9), (M.T6, .7), (M.T7, .65))]; [go(a + b * B - .3, K_('armour_move2'), -15, .7, cut=.3, p=-.4) for b in (M.T5, M.T6, M.T7)]; sand(a + M.T7 * B + .1, -4, 1.1); hit(a + M.T7 * B + .1, 'ground'); [soft(a + b * B, -13) for b in (M.T5 + 1.5, M.T6 + 1.2, M.T7 - .1)]
    a = s('child'); air(D.m, a + 1.7 * B, end('child'), K_('horse_gallop'), 1., -9, .6, .3); go(a + 4.0 * B, HUNT('air_big'), -11, .7, cut=.6, out=.4); soft(a + .7 * B, -14); soft(a + 1.5 * B, -14)
    a = s('hatman'); air(D.m, a + 2.2 * B, a + 5.6 * B, wind, 33, -12, .8, .9, 4000); go(a + 2.5 * B, K_('flag_flap'), -15, 1.2, cut=.6)
    t = beat('slide', 2); swing(t, -5, .6); sand(t, 0, 1.5); go(t, 'rock_hit', -3, .8, cut=.7); go(t, 'explosion', -6, .65, cut=.7, out=.5, lp=800, room=None); hit(t, 'breaks'); air(D.m, t + .05, t + .85, K_('sand_steps'), .2, -11, .05, .25, None, 1.2); [go(t + x, 'rock_hit', -17 - i, 1.4 + .1 * i, cut=.2, p=.5) for i, x in enumerate((.5, .66, .9))]; go(beat('slide', 5.3), K_('armour_move3'), -12, .7, cut=.5)
    t = s('catches') + .27; go(t, 'boot_step', -4, 1.3, cut=.2); go(t + .03, 'boot_step', -7, 1.5, cut=.2); go(t, SFX('bodyhit2.mp3'), -7, 1.3, cut=.2); hit(t, 'boots')
    a = s('touch'); [swing(a + b * B, -5, k) for b, k in zip(M.RA, (.65, .8, .7, .62))]; [sand(a + M.RA[i] * B + .08, -4) for i in (0, 3)]; hit(a + M.RA[3] * B + .08, 'ground'); [soft(a + b * B, -14) for b in (.3, .8, 1.2, 2.4, 3., 4.6, 6.1, 9.2)]; go(a + M.HB * B - .1, HUNT('air_5'), -9, .9, cut=.1)
    # ---- a tiny sound. The song is gone, the crowd is gone
    a = st('scratch'); D.dead(a - .012, a + .045); x = low(K_('blade_scrape')[S_(1.):S_(1.28)], 5200); put(D.m, a + .05, fade(x, .03, .12), -8, False); go(a + .62, H_('stone_knock'), -31, 2.2, cut=.05, room=None); go(a + .74, H_('stone_knock'), -34, 2.5, cut=.05, room=None)
    a = st('bothlook'); day(a, end('bothlook'), 90, -30); go(a + .3, K_('armour_move3'), -16, .55, cut=.7, p=-.3); go(a + 1.25, 'leather_creak', -16, .7, cut=.5, p=-.3); D.bong(st('b400'), 2.6, 3.)
    # ---- move eleven, and time to look round. The song comes back, very quietly
    a = st('eleven'); air(D.bed, a, st('b600') - .11, 'song_uncharted', 143.85, -12, .8, .01); day(a, st('b600'), 110, -24); [swing(a + x, -7, k) for x, k in ((.7, .62), (1.75, .75))]; sand(a + .78, -5); hit(a + .78, 'eleven'); soft(a + .6, -14); soft(a + 2.4, -16)
    a = st('men'); [go(a + x, K_(f'armour_move{1 + i % 3}'), -11 - i % 2, .85 + .06 * i, cut=.5, p=p) for i, (x, p) in enumerate(((.15, -.5), (.45, .2), (.8, -.2), (1.15, .5), (1.5, -.1)))]; go(a + .6, K_('wood_break'), -16, .8, cut=.2, p=.3)
    a = st('behind'); air(D.m, a + .05, end('behind') + n9('turns'), P('gate_creak'), .8, -11, .3, .2, 2600, .75, .3); go(a + .7, K_('fence_break'), -15, .9, cut=.3, p=.3); go(a + .2, K_('flag_flap'), -14, .8, cut=.7, p=.3)
    a = st('turns'); go(a + .4, K_('armour_move3'), -8, .6, cut=.5, p=-.2); [boot(a + x, d, p) for x, d, p in ((.68, -9, -.1), (.93, -7, .2), (1.15, -6, .5))]
    a = st('cuts'); t = a + M.CP; boot(a + .12, -6); boot(a + .36, -5); swing(t, -3, .6); go(t, 'wood_smash2', -1, .8, cut=.9, out=.6, room=BIG); go(t, K_('wood_break'), -3, .7, cut=.3); go(t, 'impact_deep', -3, .65, cut=.5, lp=400, room=None); hit(t, 'pole'); t += .92; go(t, 'wood_smash3', -8, .8, cut=.9, out=.6, p=.5); go(t, K_('flag_flap'), -9, .7, cut=.6, p=.5); sand(t, -7); hit(t, 'lands')
    a = st('monster'); go(a + 1.3, K_('dirt_step'), -21, 1.3, cut=.2); go(a + .7, 'leather_creak', -24, 1.1, cut=.3)
    D.bong(st('b600'), 1.7, 3.)
    for t, i in M.SAY3: D.say(t, i, 'voice3', -.5, ARENA if 0 < i < 4 else LOFT, rdb=-14)
    sync(D.m, inside); D.wet(M.st3); D.finish(wav, end=.25)
