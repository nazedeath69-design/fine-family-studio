# Kaen's moveset. Six moves are seen in the fight (a slice of fight.py), six are new, for the next videos. python3 moves.py check | strip out.png | reel out.mp4
from fight import *
G = lambda t, x=0, **k: K(t, x, 40, 2, x - 16, x + 14, (20, 60), (12, 50), prop=1, **k)   # his guard: knees soft, near hand high, far hand at the ribs
B = lambda t, x=0, **k: K(t, x, 42, 2, x - 14, x + 13, (14, 48), None, -50, **k)          # the same with the broom
MOVES = [   # name, where it comes from, what it does; then (fight, from, to, camera, size) or his own keys
 ('ROLL BACK', 'Tai Chi', 'let the blow pass, stay stuck to it', ('fight', .55, 2.25, 22, 1.45)),
 ('LOW SWEEP', 'drop stance', 'under the cut, take the front leg', ('fight', 2.6, 3.95, 40, 1.45)),
 ('ROOF GUARD', 'staff', 'catch the chop on the shaft, sink with it', ('fight', 4.05, 5.05, 44, 1.5)),
 ('WRIST LOCK', 'Qin Na', 'turn the hand, the sword falls', ('fight', 6.55, 8.0, 6, 1.5)),
 ('HAND TRAP', 'Wing Chun', 'pin the punch above, load below', ('fight', 8.1, 9.3, 4, 1.6)),
 ('ONE PUNCH', 'Xingyi, beng quan', 'heel, hip, shoulder, fist', ('fight', 9.0, 10.3, 26, 1.3)),
 ('SIDE KICK', 'Sanda', 'knee up first, then the heel', [G(0), K(.35, 4, 43, -6, (6, 24), 14, (18, 62), (6, 52), prop=1), K(.52, 8, 43, -30, (50, 52), 14, (6, 54), (16, 58), prop=1, snap=1), K(.72, 8, 43, -28, (49, 51), 14, (6, 54), (16, 58), prop=1), K(.95, 6, 42, -8, (12, 22), 14, (16, 60), (8, 52), prop=1), G(1.4)]),
 ('TURNING KICK', 'Changquan', 'turn the back, whip the leg round', [G(0), K(.28, 6, 36, 10, -16, 20, (4, 52), (18, 58), prop=1), K(.45, 14, 42, 6, 4, 20, (10, 56), (10, 52), prop=1, d=-1), K(.60, 18, 44, -26, (58, 66), 20, (-4, 58), (18, 62), prop=1, snap=1), K(.78, 18, 43, -20, (50, 60), 20, (-2, 56), (18, 62), prop=1), K(1.05, 16, 36, 8, 0, 30, (18, 58), (8, 50), prop=1), G(1.5, 16)]),
 ('TIGER PALMS', 'Xingyi, tiger form', 'both palms, the back leg pushes', [G(0), K(.4, -6, 33, -8, -16, 14, (4, 46), (6, 42), prop=1), K(.55, 14, 33, 16, -16, 34, (40, 64), (38, 56), prop=1, snap=1), K(.85, 15, 33, 14, -16, 34, (40, 64), (38, 56), prop=1), G(1.4, 14)]),
 ('LEAN', 'Bajiquan, tie shan kao', 'no hands: the shoulder goes through him', [G(0), K(.35, -4, 36, -6, -16, 14, (6, 44), (2, 44), prop=1), K(.52, 22, 31, 32, -16, 42, (2, 34), (-8, 40), prop=1, snap=1), K(.85, 23, 31, 30, -14, 42, (2, 34), (-8, 40), prop=1), G(1.4, 24)]),
 ('RISING PALM', 'Tongbei', 'sink, then stand up through his chin', [G(0), K(.42, 4, 24, 12, -16, 20, (12, 22), (12, 46), prop=1), K(.6, 10, 46, -4, 0, 20, (16, 98), (-2, 44), prop=1, snap=1), K(.9, 10, 45, -3, 0, 20, (15, 97), (-2, 44), prop=1), G(1.4, 14)]),
 ('SWEEP THE GATE', 'broom as a spear', 'one long step, the whole body behind the straw', [B(0), K(.4, -6, 36, -10, -16, 14, (0, 58), None, 8), K(.56, 18, 32, 18, -16, 42, (30, 60), None, 2, snap=1), K(.8, 18, 32, 17, -16, 42, (30, 60), None, 2), K(1.0, 14, 36, 4, -10, 32, (18, 54), None, 30), B(1.45, 14)])]
DUR = 2.6
def solo(keys, u, T, s=1.5):
    e = keys[-1]['t']; t = min(e, max(0., u - .25) * .9); V.begin(); cx = 12 + .5 * pose(keys, t)[0]; img, lf = court(cx, s, T + 20); L = Layer(); a, x = body(L, keys, t, cx, s, 'kaen'); img = put(img, L, lf, [(240 + (x - cx) * s, GY + 1, 22 * s)]); k = next((q for q in keys if q['snap']), None)
    if k and k['t'] <= t < k['t'] + .3:   # the beat of the blow: snow jumps at the feet that carry it
        r = np.random.default_rng(3); q = t - k['t']
        for _ in range(26): v, w = r.uniform(-60, 60), r.uniform(20, 90); X, Y = int(240 + (k['front'] + v * q - cx) * s), int(GY + 1 - (w * q - 190 * q * q) * s); 0 <= X < W - 2 and 0 <= Y < GY + 5 and img[Y:Y + 2, X:X + 2].__setitem__(slice(None), (206, 218, 210))
    return snow(V.grade(img), T + 20)
def frame_(T):
    i = min(len(MOVES) - 1, int(T / DUR)); u = T - i * DUR; n, st, what, m = MOVES[i]
    if m[0] == 'fight': _, a, b, cx, s = m; t = a + (b - a) * min(1, u / (DUR - .35)); img = wide(t, .5, cx, s, T)
    else: img = solo(m, u, T)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'
    for y, tx, z, c in ((14, f'{i + 1}. {n}', 24, (255, 226, 140)), (42, st, 16, (236, 236, 222)), (226 + 18, what, 16, (236, 236, 222))): f = fnt(z, font='PixelifySans.ttf'); d.text((16 if y < 200 else round((W - d.textlength(what, f)) / 2), y), tx, fill=c, font=f, stroke_width=2, stroke_fill=(5, 8, 14))
    return np.array(im)
def check_moves():
    for n, _, _, m in MOVES:
        if m[0] == 'fight': continue
        for t in np.arange(0, m[-1]['t'], 1 / 30):
            x, d, p = pose(m, t)
            for q in ('nf', 'ff'): r = np.hypot(p[q][0], p['hip'][1] - p[q][1] - 3.5); assert r < 50, (n, 'leg too short', round(float(t), 2), q, round(float(r), 1)); assert p[q][1] >= -.01, (n, 'foot under the ground', t)
    print('moves ok', len(MOVES))
if __name__ == '__main__':
    c = sys.argv[1]; check_moves()
    if c == 'strip': f = [solo(m, .25 + t / .9, 1.) for *_, m in MOVES if m[0] != 'fight' for t in (m[1]['t'], (m[1]['t'] + m[2]['t']) / 2, next(q['t'] for q in m if q['snap']) + .02, m[-2]['t'])]; Image.fromarray(np.vstack([np.hstack(f[i:i + 4]) for i in range(0, len(f), 4)])).save(sys.argv[2])
    if c == 'reel':
        import mixdown as sound; from film_out import render; hits = [(i * DUR + .25 + next(q['t'] for q in m if q['snap']) / .9, 'move') if m[0] != 'fight' else (i * DUR + (DUR - .35) * (f - m[1]) / (m[2] - m[1]), k) for i, (*_, m) in enumerate(MOVES) for f, k in ([(0, 0)] if m[0] != 'fight' else [e for e in sound.EV if m[1] < e[0] < m[2]])]
        render(__file__, 'moves', len(MOVES) * DUR, frame_, sys.argv[2], lambda wav: sound.reel(wav, len(MOVES) * DUR, hits))
    if c == 'part': from film_out import part; part(len(MOVES) * DUR, frame_, int(sys.argv[2]), sys.argv[3])
