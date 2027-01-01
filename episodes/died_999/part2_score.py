# The sound of part2.py: deaths 3 to 50, then the quiet morning. The desk, the bell, the boots: part1_score.py. All times from the picture's clock.
#   python3 part2_score.py out.wav     every bell stops Tobin's tune dead, and every boot on his head starts it again on the beat
from part1_score import *
from part1_score import _d
def mix(wav, M):
    st, n2 = M.st2, M.n2; end = lambda k: st(k) + n2(k); D = Desk(M.LEN2); go, air, boot = D.go, D.air, D.boot; P = lambda n: load(P1 + n + '.mp3'); wind, birds = load(f'{LIB}/music/amb_wind.mp3'), 'amb_birds_after_rain'
    def day(a, b, at, db=-27): air(D.amb, a, b, wind, at, db, .1, .01)   # the arena, empty: only a little wind
    def crowd(a, b, db, at=0., i=.05): air(D.m, a, b, K_('men_laugh'), .2 + at, db, i, .15, None, .86, .35); air(D.m, a, b, K_('pub_laugh'), .5 + at * .4, db - 2, i, .15, None, .9, .1); air(D.m, a, b, K_('three_laugh'), .0, db - 3, i, .15, None, .88, .55)
    def thud(t, db=0, k=1.25, room=LOFT, p=0., name='boot'): go(t, 'boot_step', db, k, cut=.3, room=room, p=p); go(t, SFX('bodyhit1.mp3'), db - 4, .8 * k, cut=.3, room=room, p=p); D.hits.append((t, name))
    def toss(t, db=-14, k=1.): go(t, HUNT('air_2'), db, k, cut=.25, room=LOFT, p=.3)
    # ---- the bell. The same stroke every time; what changes is the crack, a little longer and deeper each time
    bells = [n for n in M.NM2 if n[0] == 'b' and n[1:].isdigit()]; ice = P('ice_crack')
    for i, b in enumerate(bells):
        t = st(b); D.bong(t, 2.6 if b == bells[-1] else 1.45); w = (i + 1) / len(bells); go(t + .30, K_('fence_break'), -23 + 9 * w, 1.7 - .6 * w, cut=.16, p=-.3, room=BIG); go(t + .32, ice[S_(.25):S_(.25 + .15 + .9 * w)], -22 + 9 * w, 1.05 - .2 * w, out=.12, peak=False, p=-.3, room=BIG); [go(t + .42 + .11 * j, P('ice_chip'), -23 + 9 * w, .9 - .07 * i, cut=.2, p=-.3, room=BIG) for j in range(i // 2)]
    for a, b, lead in (('hides', 'b3', 0.), ('m7', 'b7', .44), ('m12', 'b12', .42), ('m19', 'b19', .27), ('m26', 'b26', .22)): D.theme(st(a) + lead, st(b) - .11, -5, lead)
    # ---- 3: the barrel
    a = st('hides'); day(a, st('b3'), 5); [boot(a + t, d, -.5 + .2 * i) for i, (t, d) in enumerate(((.3, -13), (.75, -11), (1.2, -10), (1.65, -8), (2.1, -6)))]; go(a + .08, 'leather_creak', -16, 1.2, cut=.3, p=.2); go(a + .10, K_('wood_break'), -17, .9, cut=.12, p=.2)
    go(a + 1.31, H_('stone_knock'), -6, 1., cut=.3, p=.2); D.hits.append((a + 1.31, 'lid')); [go(a + 1.42 + .137 * i, H_('stone_knock'), -17, 1.5 + .1 * (i % 2), cut=.09, p=.2) for i in range(8)]
    a = st('inside'); IN = (.5, 900, -6); go(a + .36, H_('stone_knock'), -7, 1.1, cut=.3, room=IN); air(D.m, a + .36, a + .74, H_('stone_door'), .3, -15, .02, .1, 2500, 1.3, .3); go(a + .75, K_('armour_move3'), -11, .6, cut=.5, room=IN, p=.2); [go(a + .75 + .105 * i, H_('stone_knock'), -19, 1.7, cut=.07, room=IN) for i in range(8)]; go(a + 1.1, 'leather_creak', -13, .7, cut=.4, room=IN)
    # ---- 7: boots, he warns them, they laugh, and one laughs longest
    a = st('m7'); D.morning(a, end('m7'), .05); toss(a + .16); toss(a + .27, -17, 1.15); thud(a + .44, 0); go(a + .53, 'boot_step', -12, 1.1, cut=.25, room=LOFT)
    a = st('warns'); L = st('longest'); day(a, st('b7'), 12); crowd(a - .12, L + .8, -9); air(D.m, L - .3, L + .85, K_('man_laugh'), .6, -7, .25, .1, None, .95, .1)   # the last one laughs alone
    [go(L + .79 + .393 * i, SFX('rustle.wav'), -13, 1.5 + .1 * (i % 2), cut=.17, p=.1) for i in range(2)]; b = L + 1.55; go(L + 1.1, H_('stone_knock'), -14, .5, cut=.3, lp=600, p=-.3); go(L + 1.38, H_('stone_knock'), -9, .5, cut=.3, lp=600, p=-.3); D.dead(b - .07, b); D.burst(b, -.3, -1.); [boot(b + t, d, -.3) for t, d in ((.62, -10), (1.0, -8))]
    # ---- 12: the biggest sword there is
    a = st('m12'); D.morning(a, end('m12'), .05); toss(a + .2); thud(a + .42, 0, 1.3); a = st('proud12'); day(a, st('b12'), 21); go(a + .02, HUNT('steel_slide'), -8, .55, cut=.7); go(a + .45, K_('armour_move1'), -16, .8, cut=.5); go(a + .5, 'leather_creak', -12, .9, cut=.4)
    a = st('timber'); t = a + M.FA + .40; air(D.m, a + .02, a + .75, P('gate_creak'), 1.6, -14, .05, .1, 2500, .9); [go(a + x, K_('dirt_step'), -14, 1.1, cut=.2) for x in (.12, .34, .55)]; put(D.m, t - .74, fade(pitch(HUNT('air_big')[::-1], .55)[-S_(.66):], .35, .01), -5, False)   # it tips, slowly, then not slowly
    D.dead(t - .07, t); go(t, K_('steel_bang'), 0, .42, cut=.9, out=.7, lp=6000, room=BIG); go(t, 'impact_deep', 0, .5, cut=.9, out=.7, lp=500, room=None); go(t, 'explosion', -4, .6, cut=.7, out=.5, lp=900, room=None); go(t + .02, SFX('bodyfall.mp3'), -4, .8, cut=.5); go(t + .05, SFX('snowhit.wav'), -6, .7, cut=.5); go(t + .28, K_('pot_hit'), -9, .9, cut=.4, p=.3); D.hits.append((t, 'timber')); go(a + 1.85, K_('armour_move3'), -15, .6, cut=.5, p=-.3)
    # ---- 19: he catches one. Then four cows
    a = st('m19'); D.morning(a, end('m19'), .05); toss(a + .06); toss(a + .2, -17, 1.1); go(a + .27, SFX('bodyhit2.mp3'), -1, 1.25, cut=.25, room=LOFT); go(a + .27, 'boot_step', -9, 1.5, cut=.2, room=LOFT); D.hits.append((a + .27, 'catch')); go(a + .62, 'boot_step', -13, 1.1, cut=.2, room=LOFT, p=-.3)
    a = st('cows'); day(a, st('b19'), 33); [boot(a + .18 + .43 * i, d, -.5 + .2 * i) for i, d in enumerate((-15, -14, -13))]; bell = lambda t, db, k=1.: go(t, K_('cowbell'), db, .62 * k, cut=.5, lp=3500, p=.4); go(a + .05, K_('cow_moo2'), -9, .9, cut=1.3, peak=False, p=-.5); bell(a + .62, -17); bell(a + .84, -20, 1.03); go(a + 1.5, K_('cow_moo3'), -11, .95, cut=1., peak=False, p=.6); bell(a + 2.15, -18, .97)
    a = st('points'); go(a + .3, K_('armour_move1'), -11, .7, cut=.3, p=-.2); go(a + .47, K_('armour_hit'), -5, .8, cut=.35, p=-.2); D.hits.append((a + .47, 'points')); bell(a + .86, -12, 1.1); bell(a + 1.02, -15, 1.14)   # the third cow shakes
    # ---- 26: nobody in the straw. He rides away
    a = st('m26'); D.morning(a, a + .6, .05); toss(a + .05, -15); go(a + .22, SFX('rustle.wav'), -4, .9, cut=.3, room=LOFT); go(a + .22, 'boot_step', -6, .9, cut=.25, lp=1600, room=LOFT); go(a + .28, SFX('rustle.wav'), -9, 1.1, cut=.25, room=LOFT); D.hits.append((a + .22, 'straw'))
    a = st('rides'); h = st('ahead'); air(D.m, a - .25, h + .28, K_('horse_gallop'), 1.0, -5, .25, .12); air(D.amb, a - .1, h + .5, wind, 50, -13, .2, .5, 3000); air(D.m, a + .05, a + 1.75, K_('man_laugh'), 2.6, -11, .1, .25, None, 1.08, .1); go(a + 1.72, P('cloth')[S_(5.2):S_(5.7)], -14, .9, cut=.3)
    x = K_('horse_stop'); go(h + .05, x[-S_(1.35):], -4, peak=False, out=.4); go(h + .32, K_('horse_whinny'), -7, 1., cut=1.15, peak=False, lp=5500, p=-.1); go(h + 1.12, 'hooves', -8, .8, cut=.25) ; day(h + .4, st('b26'), 60)
    # ---- 33: he simply asks. No tune: only wind, and the armour when the head tilts
    a = st('asks'); day(a, st('b33'), 70, -24); go(a + .4, K_('dirt_step'), -16, 1.1, cut=.25, p=-.3); a = st('tilts'); go(a + .5, K_('armour_move3'), -9, .55, cut=.8); go(a + .4, 'leather_creak', -10, .6, cut=.5); go(a + 1.45, K_('armour_move2'), -11, .6, cut=.4); put(D.m, st('b33') - .55, fade(pitch(HUNT('air_big')[::-1], .6)[-S_(.43):], .2, .01), -7, False)
    # ---- 36: he dances out. The same beat as the steps, and the Knight's boots come in on beat four
    a = st('dance9'); z = st('b36'); BT = 60 / 117.5; day(a, z, 75); air(D.bed, a, z - .11, 'pip_cute', 16.1, -5, .004, .02); go(st('timber') + M.FA + .78, K_('pot_hit'), -11, .6, cut=.5)
    for i in range(7): go(a + i * BT + .2, K_('dirt_step'), -8, 1.1 + .1 * (i % 2), cut=.2); i > 3 and boot(a + i * BT + .2, -6, .4)
    # ---- 41: the pit
    a = st('digs'); D.theme(a, st('admires') + 1.55, -5, 0.); day(a, st('b41'), 80)
    for i in range(3):
        t = a + i / 1.9; go(t + .13, K_('dirt_step'), -5, .8, cut=.25); go(t + .13, HUNT('bow_draw1'), -9, 1.1, cut=.2); go(t + .14, HUNT('steel_slide'), -19, 1.2, cut=.2); go(t + .29, HUNT('air_1'), -14, .9, cut=.2, p=.3); t + .8 < st('b41') and go(t + .8, SFX('snowhit.wav'), -13, 1.1, cut=.3, p=.5)
    a = st('admires'); t = a + 1.55; [go(a + x, K_('dirt_step'), d, .95 + .05 * i, cut=.25) for i, (x, d) in enumerate(((.62, -11), (.92, -11), (1.24, -10)))]; go(t, K_('armour_hit'), -5, .7, cut=.4, p=-.2); go(t, K_('pot_hit'), -9, 1.1, cut=.3); D.hits.append((t, 'bump')); go(t + .55, K_('armour_move3'), -13, .55, cut=.6, p=-.3)   # his back finds something, and the tune stops too
    # ---- 45: the ball. Three bounces, a long look, and then it
    a = st('ball9'); day(a, st('b45'), 84); [go(a + .9 * x, 'boot_step', d, 1.5, cut=.2, p=.4) or go(a + .9 * x, K_('pot_hit'), d - 9, .7, cut=.2, p=.4) for x, d in ((.2, -10), (.6, -8), (1., -7))]; go(a + 1.0, 'leather_creak', -8, 1.3, cut=.5, p=.2); t = a + 1.62; D.dead(t - .07, t); go(t, K_('pot_hit'), -4, .8, cut=.35); go(t, SFX('bodyhit2.mp3'), 0, .9, cut=.35); D.hits.append((t, 'ball')); go(t + .75, SFX('bodyfall.mp3'), -7, .9, cut=.4, p=-.4)
    # ---- the fiftieth morning. Few birds, straw, a real orchestra, very softly; it opens when the light comes
    a = st('stays'); z = M.LEN2; air(D.amb, a - .5, z, birds, 20, -30, .8, .6, 5000); g = lambda t, x, db, k=1., c=.3, **q: go(t, x, db, k, cut=c, room=LOFT, **q); g(a + .41, HUNT('air_2'), -24, .9); g(a + .85, 'boot_step', -13, 1., p=.1); g(a + .91, 'boot_step', -16, 1.1, p=.2); g(a + 1.07, 'boot_step', -21, 1.2); g(a + 1.95, P('cloth')[S_(5.2):S_(5.9)], -19, .9, .5, p=.3)
    DAWN = 15.9; o = st('first') + 1.0 - DAWN; b = max(a + .9, o); air(D.bed, b, z, 'tender_dawn', b - o, -9, .5, .7)
    a = st('sits'); g(a + .3, 'boot_step', -20, 1.2, p=.3); g(a + .62, 'boot_step', -19, 1.1, p=.2); g(a + .5, P('cloth')[S_(5.2):S_(6.2)], -18, .85, .7, p=.2); g(a + .95, SFX('rustle.wav'), -11, .8, .5, p=.1); a = st('good'); g(a + .9, P('cloth')[S_(1.):S_(1.6)], -23, .9, .4)
    a = st('gives'); g(a + .4, SFX('rustle.wav'), -17, .9, .4); t = a + 1.05; g(t, 'sword_draw', -12, 1.15, .5, lp=7000); g(t, K_('lid_ring'), -24, 1.5, 1.2, lp=6000); D.hits.append((t, 'sword')); a = st('first'); g(a + .6, HUNT('steel_slide'), -18, 1.1, .5, lp=6000); g(a + .3, SFX('rustle.wav'), -21, 1., .3)
    for t, i in M.SAY2: D.say(t, i, 'voice2', -.5, ARENA if i == 3 else LOFT, rdb=-9 if i < 4 else -14)
    D.wet(M.st2); D.finish(wav, end=.7)
if __name__ == '__main__': sys.path.insert(0, _d); import part2; mix(sys.argv[1], part2)
