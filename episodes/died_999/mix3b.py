# The sound of part3b.py: one piece of music, 136 a minute; every card and every fight begins on a bar of it.   python3 part3b.py mix out.wav
from fx9 import *
def mix(wav, M):
    r = M.R3B; st, end, B = r.st, r.end, M.B; D = Foley(r.LEN); bar = lambda n: 4.04 + 4 * B * n; wind = lambda a, b, at=0, db=-22: D.air(D.amb, a, b, 'amb_wind', at, db, .05, .05, 3000); at = lambda n, b: st(n) + b * B
    D.music(0, st('map50'), 'taiko_ninjas', bar(12), -9, .5, .05); D.air(D.amb, 0, st('map50'), 'amb_market', 4, -25, .3, .1)
    F = [('50', 'ram1', 'b601', 'ram2'), ('32', 'mag1', 'b640', 'mag3'), ('16', 'tow1', 'b781', 'tow2'), ('8', 'emb1', 'b856', 'emb2'), ('1', 'gar1', 'b940', 'gar2')]; nx = ['map32', 'map16', 'map8', 'met8', 'cine9']
    for i, (m, a, b, c) in enumerate(F):
        t = st('map' + m); D.go(t + .05, P('pages_flip')[S_(.2):S_(1.)], -12, 1., cut=.7); D.steps(t + .15, t + .9, .2, -17, 1.25, (-.3, .3)); t = st('card' + m); D.music(t, st(b) - .11, 'taiko_ninjas', bar(1 + 4 * i), -4); D.go(t + .04, 'wood_smash1', -7, .8, cut=.5); D.deepen(t + .04, -7); D.hit(t + .04, 'card'); D.bong(st(b), .9, 1.); D.music(st(c), st('bird9') if c == 'tow2' else st(nx[i]) + (.95 if i < 3 else 0), 'taiko_ninjas', bar(4 + 4 * i), -3.5, .006, .1)
    # the market: a man who is a battering ram
    a = st('ram1'); wind(a, st('b601')); D.air(D.amb, a, st('b601'), 'amb_market', 8, -24, .05, .05); [D.boot(at('ram1', b), -6, .4) for b in (.5, 1., 1.5)]; t = at('ram1', 2); D.ground(t, -1, 1.1); D.body(t, -2, .6); D.plate(t, -7, .7); D.hit(t); D.man(t + .75, -10)
    a = st('ram2'); D.air(D.amb, a, st('map32'), 'amb_market', 14, -24, .05, .05); [D.boot(at('ram2', b), -6, .3) for b in (.5, 1., 1.5, 2., 2.5)]; D.swing(at('ram2', 2.1), -8); t = at('ram2', 3); D.go(t, 'wood_smash2', -2, .75, cut=1.2, out=.8, room=BIG); D.ground(t, -2, 1.3); D.hit(t, 'wall'); D.man(t + .8, -7); [D.go(t + x, K_('wood_break'), -15, 1.1 + .2 * x, cut=.2, p=.3) for x in (.35, .6, .95)]
    # the roofs: two thieves, light as birds
    wind(st('mag1'), st('b640'), 20, -19); wind(st('mag3'), st('b700'), 26, -19)
    for b in (1.5, 2.): t = at('mag1', b); D.swing(t, -7, 1.2, (-.4, .4)[b > 1.6]); D.steel(t, -5, 1.25); D.hit(t)
    for i, b in enumerate((1.6, 2.3, 2.8, 3.5)): t = at('mag3', b); D.swing(t, -6, 1.15, (-.4, .4)[i % 2]); D.soft(t + .1, -12, 1.3)
    t = at('mag3', 5.25); D.body(t, -2, .9); D.go(t, K_('pot_hit'), -6, .9, cut=.5); D.hit(t, 'twins'); t = at('mag3', 6.2); D.go(t + .3, 'wood_smash3', -9, .9, cut=.7, out=.5); [D.go(t + .1 * i, H_('stone_knock'), -14 - i, 1. + .1 * i, cut=.15) for i in range(5)]; D.pigeon = D.air(D.amb, t, st('b700'), P('pigeons'), .2, -18, .05, .1)
    # the snow: a tower with legs
    wind(st('tow1'), st('b781'), 40, -16); wind(st('tow2'), st('map8'), 50, -17); [D.boot(at('tow1', b), -5) for b in (.5, 1.5)]; t = at('tow1', 2); D.big(t, -5, .6); D.ground(t, 0, 1.4); D.hit(t)
    t = at('tow2', 2); D.big(t, -5, .6); D.ground(t, 0, 1.4); D.hit(t); [D.soft(at('tow2', b), -11, 1.2) for b in (2.6, 3., 3.4, 3.8, 4.3)]; t = at('tow2', 5.05); D.go(t, K_('lid_ring'), -7, .8, cut=.9, lp=5000); D.steel(t, -3, .8); D.hit(t, 'helmet'); D.go(t + .9, K_('helmet_roll'), -12, .9, cut=.9, p=.3); t = at('tow2', 7.4); D.man(t, -3, .8); D.ground(t, -1, 1.5); D.hit(t, 'falls')
    a = st('bird9'); D.go(a + 1.6, K_('cowbell'), -13, 1.5, cut=.5, p=.2); D.soft(a + 2.05, -17); D.go(st('eleven8') + M.TK[3] + .22, K_('lid_ring'), -11, 1.7, cut=.7)   # the bird: only wind, and one small bell
    a = st('boom9'); [(D.go(a + t, K_('steel_bang'), -9, .8, cut=.4, lp=2500, p=p), D.go(a + t, SFX('popper.wav'), 0, .8, cut=.6, p=p), D.ground(a + t, -8), D.hit(a + t, 'confetti')) for t, p in ((.44, -.4), (1.1, .4))]
    a = st('cine9'); D.deepen(a + .6, -3); D.go(a + .05, SFX('k_shutter.wav'), -10, .8, cut=.4); D.air(D.m, a + .6, a + 1.75, K_('arena_cheer'), 3, -15, .25, .3)   # the music stops for it
    # the fire: a chain
    [D.air(D.amb, st(x), st(y), H_('fire_big'), 1., -20, .05, .05, 4000) for x, y in (('emb1', 'b856'), ('emb2', 'eleven8'))]; chain = lambda t, db=-8: (D.go(t, K_('armour_crash'), db, 1.35, cut=.5, lp=7000), D.big(t, -7, .9))
    t = at('emb1', 2); chain(t); D.go(t, 'fire_hit', -4, .9, cut=.7); D.body(t, -3); D.hit(t)
    for b in (1.5, 2.8): t = at('emb2', b); chain(t, -6); D.ground(t, -5); D.go(t, 'fire_hit', -7, 1., cut=.6); D.hit(t)
    t = at('emb2', 4.); D.go(t, 'boot_step', -3, 1.2, cut=.2); D.go(t, K_('armour_hit'), -5, 1.1, cut=.5); D.hit(t, 'catch'); t = at('emb2', 5.2); D.go(t, K_('armour_drop1'), -7, 1.1, cut=.8, p=.5); D.swing(t, -8)
    a = st('met8'); wind(a, st('map1'), 60, -24)
    # the palace garden: Sir Garrick, fast and sure of himself
    for x, y in (('gar1', 'b940'), ('gar2', 'board1')): D.air(D.amb, st(x), st(y), 'amb_birds_after_rain', 6, -24, .05, .05)
    for i, b in enumerate((1, 1.5, 2, 2.5, 3)): t = at('gar1', b); D.swing(t, -8, 1.1); D.steel(t, -5, 1.15); D.hit(t) if b in (1, 3) else None
    for i, b in enumerate((1, 1.5, 2, 2.75, 3.25, 3.75, 4.5, 4.75, 5, 5.25, 6)): t = at('gar2', b); D.swing(t, -9, 1.1, (-.3, .3)[i % 2]); D.steel(t, -5, 1.1 + .03 * (i % 3), (-.2, .2)[i % 2]); D.soft(t + .1, -15)
    D.hit(at('gar2', 1)); D.hit(at('gar2', 6)); t = at('gar2', 7.05); D.go(t, HUNT('katana_1'), -5, .9, cut=.6, lp=6500); D.hit(t, 'cut'); D.go(t + .6, K_('lid_ring'), -12, 1.2, cut=.5, lp=5000, p=.4); D.plate(t + .75, -10)
    D.air(D.m, st('who1') + .1, st('me64'), K_('arena_cheer'), 3, -17, .2, .3)
    a = st('board1'); D.deepen(a + .05, -8); D.go(a + .05, 'wood_smash1', -9, .8, cut=.5); D.music(a + .4, r.LEN, 'black_knight', MARCH, -8, .8, .05); [D.boot(a + 2.6 + .88 * i, -9 + 2 * i, .3) for i in range(3)]; wind(a, r.LEN, 70, -23)
    D.voices(r.SAY, '3b', ARENA); D.wet(st); D.finish(wav, end=.1)
