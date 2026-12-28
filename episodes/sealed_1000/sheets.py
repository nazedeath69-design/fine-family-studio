# The sheets the director looks at.   python3 sheets.py cast|folk|monsters out.png = still    python3 sheets.py living out.mp4 = the same, breathing, walking and fighting
import sys; A_ = sys.argv[1:]; sys.argv = ['x']
from opening import *
from monsters import toad, stag, wolf, hush, dregs
import folk as Fo; from reveal import sweeping
BG = np.array((198, 200, 206), np.uint8); BIG, MID = fnt(24, font='PressStart2P-Regular.ttf'), fnt(24, font='PixelifySans.ttf')
NAMES = dict(kaen=('DAIN', 'the one who swept', 'hit first, thanked never'), aldric=('ALDRIC', 'the hero in every song', 'smiles before he lies'), seris=('SERIS', 'fire', 'an ember on her hat'), voss=('VOSS', 'bow', 'never missed, he says'), mirelle=('MIRELLE', 'lamp and bandages', 'the night inside her cloak'))
KEYS = dict(aldric=(ALD, .3, 1.75), kaen=(DAIN, 0, 1.75), seris=(SER, 2.2, 1.6), voss=(VOS, 4.0, 1.4), mirelle=(MIR, 6.0, 1.2))
def cell(f, w, h):   # draw on a sheet of its own, cut the cell out
    L = Layer(); f(L); q = seen(L); im = np.full((H, W, 3), BG); im[q] = compose([(L, 0, 0, 1.)])[q]; return im[H - h:, (W - w) // 2:(W + w) // 2]
def one(who, w, h, s, p, y=0, x=0): return cell(lambda L: hero(L, 240 + x, H - 8 + y * s, s, who, dict(p, blink=p.get('blink', False))), w, h)
def idle(who, t): p = dict(P(nh=(16, 52), fh=(-2, 38), ang=dict(aldric=64, voss=90, kaen=90).get(who, 87)), **KIT[who]); who == 'voss' and p.update(nh=(28, 50)); p = alive(p, t); p['wind'] = .16 + .1 * np.sin(t * 2.2); return p
def step(who, f): p = dict(walk(f, who), **KIT[who]); who in ('seris', 'mirelle') and p.update(nh=(24, 57)); who == 'voss' and p.update(nh=(28, 50)); p['wind'] = .5 + .15 * np.sin(f * 6.28); return p
def blow(who, u):   # u 0 .. 1 through the move this person has in the film; his feet stay in the cell
    K, a, n = KEYS[who]; x, d, p = pose(K, a + u * n); p = dict(p); y = p['hip'][1]; j = max(0, y - 47); f = lambda q: (q[0], q[1] - j) if q else q; p['hip'] = (p['hip'][0], y - j)
    for q in ('nf', 'ff', 'nh', 'fh'): p[q] = f(p[q])
    k = np.clip(p['nf'][0], -22, 22), np.clip(p['ff'][0], -22, 22); p['nf'], p['ff'] = (k[0], max(0, p['nf'][1])), (k[1], max(0, p['ff'][1])); return p, j
def label(im, L_): d = ImageDraw.Draw(im); d.fontmode = '1'; [d.text((x, y), t, fill=c, font=f, features=['-liga']) for x, y, t, f, c in L_]; return im
INK, RED_ = (30, 26, 44), (140, 52, 36)
def cast():
    rows, L_ = [], []; s = 1.12
    for i, w_ in enumerate(NAMES):
        CLOCK[0] = .4 + i; b = [blow(w_, u) for u in dict(aldric=(.38, .62), kaen=(.40, .55), seris=(.22, .40), voss=(.44, .60), mirelle=(.0, .6))[w_]]
        r = [one(w_, 124, 158, s, idle(w_, .4), x=-8)] + [one(w_, 124, 158, s, step(w_, f), x=-8) for f in (.0, .25, .5, .75)] + [one(w_, 132, 158, s, p, x=-6) for p, j in b] + [one(w_, 170, 158, 2.7, dict(idle(w_, .4), prop=None), dict(seris=54, voss=56).get(w_, 58))]
        rows.append(np.hstack(r)); a, b_, c = NAMES[w_]; L_ += [(12, i * 360 + 10, a, BIG, INK), (24 + len(a) * 24, i * 360 + 12, f'{b_}.  {c}', MID, RED_)]
    gap = np.full((22, rows[0].shape[1], 3), BG); im = Image.fromarray(up(np.vstack([x for r in rows for x in (gap, r)]), 2)); return label(im, L_)
ME = (('THE GATEKEEPER', 'stone.  hit the heart behind its ribs'), ('BELLBACK', 'bronze.  hit the crack in the bell'), ('THE HOLLOW STAG', 'roots.  hit the flame in its ribs'), ('FROSTMANE', 'ice.  hit the shard that shines'), ('THE HUSH', 'smoke.  hit the paper mask'), ('THE DREGS', 'old tea.  hit the key it swallowed'))
FK = dict(sweeper=dict(prop='broom', seals=7), smith=dict(prop=held(Fo.hammer, 0, 1.)), guard=dict(prop=held(Fo.key, 0, 1.)), soldier=dict(prop=held(Fo.stub, 0, 1.)))
HO = dict(sweeper=(25, 45), smith=(23, 46), guard=(29, 52), soldier=(26, 44))
def folk_pose(who, k, t):   # k 0 stand, 1 walk, 2 what they do
    if k == 0: p = P(nh=HO[who], fh=(-2, 38), ang=dict(sweeper=-62, smith=52, guard=90, soldier=-42).get(who), wind=.16 + .1 * np.sin(t * 2.2)); p = alive(p, t); who == 'sweeper' and p.update(mood='smile', lean=9, hip=(0, 43))
    if k == 1: p = walk(t, who); p.update(wind=.5, nh=(HO[who][0] + np.sin(6.28 * t), HO[who][1]), ang=dict(sweeper=-62, smith=50, guard=88, soldier=-38)[who] + 2 * np.sin(t * 6.28))
    if k == 2 and who == 'sweeper': p = sweeping(t * 1.1, 0, 99.)
    if k == 2 and who != 'sweeper':   # wind up, strike, stay, come back
        K = [(0, 45, 4, (22, 50), (0, 42), 60), (.36, 46, -14, (-4, 78), (8, 70), 128), (.50, 38, 24, (30, 48), (20, 50), -4), (.74, 38, 22, (28, 44), (18, 46), -14), (1., 45, 4, (22, 50), (0, 42), 60)]; u = t % 1; a, b = next((a, b) for a, b in zip(K, K[1:]) if u <= b[0]); e = ease((u - a[0]) / (b[0] - a[0])) if b[0] != .50 else ((u - a[0]) / (b[0] - a[0])) ** 2; m = lambda x, y: x + (np.array(y, float) - np.array(x, float)) * e; p = P(hip=(0, float(m(a[1], b[1]))), lean=float(m(a[2], b[2])), nh=tuple(m(np.array(a[3], float), b[3])), fh=tuple(m(np.array(a[4], float), b[4])), ang=float(m(a[5], b[5])), nf=(-15, 0), ff=(15, 0), wind=.3 + .8 * (.36 < u < .7), mood='angry')
    p.setdefault('head', 0); return {**P(), **p, **FK[who]}
SIZE = dict(sweeper=.88, smith=1.06, guard=1.06, soldier=1.)
def folk():
    rows, L_ = [], []
    for i, w_ in enumerate(Fo.FOLK):
        CLOCK[0] = .4 + i; s = 1.12 * SIZE[w_]; r = [one(w_, 124, 158, s, folk_pose(w_, 0, .4), x=-8)] + [one(w_, 124, 158, s, folk_pose(w_, 1, f), x=-8) for f in (.0, .25, .5, .75)] + [one(w_, 140, 158, s, folk_pose(w_, 2, u), x=-16 if u < .5 else -30) for u in ((.1, .75) if w_ == 'sweeper' else (.34, .55))] + [one(w_, 170, 158, 2.6, dict(folk_pose(w_, 0, .4), prop=None), 58)]; rows.append(np.hstack(r)); a, b = Fo.FOLK[w_]; L_ += [(12, i * 356 + 10, a, BIG, INK), (24 + len(a) * 24, i * 356 + 12, b, MID, RED_)]
    gap = np.full((20, rows[0].shape[1], 3), BG); return label(Image.fromarray(up(np.vstack([x for r in rows for x in (gap, r)]), 2)), L_)
def gol(L, x, s, u): g = gpose(u); g['foot'] = (g['foot'][0], max(0, g['foot'][1])); giant(L, x, H - 8, s, **g)
def monsters():
    CLOCK[0] = .7; y = H - 8; G = lambda f, w=290: cell(f, w, 270); s = .9
    A1 = np.hstack([G(lambda L: giant_front(L, 240, y, s)), G(lambda L: gol(L, 236, s, .2)), G(lambda L: gol(L, 262, s, .82))]); A2 = np.hstack([G(lambda L: giant_front(L, 240, y, s * .8, 1.4, 0, ((-88, 236), (88, 236)), heart=1)), G(lambda L: giant(L, 250, y, s, near=(-104, 40), far=(60, 90), lean=16, heart=1)), G(lambda L: giant(L, 250, y, s, near=(-90, 46), far=(66, 70), lean=9, heart=2, eye=0, broken=1))])
    rows = [A1, A2] + [np.hstack([cell(lambda L, x=x, g=g: f(L, x, y, 1., .7 + g, g), 435, h) for x, g in ((236, 0.), (256, .5 if f is toad else .85))]) for f, h in ((toad, 190), (stag, 250), (wolf, 150), (hush, 180), (dregs, 140))]
    im = Image.fromarray(up(np.vstack(rows), 2)); Y = [0, 1080, 1460, 1960, 2260, 2620]; X = [16] + [740] * 5
    return label(im, [(X[i], Y[i] + 12, a, BIG, INK) for i, (a, b) in enumerate(ME)] + [(X[i], Y[i] + 42, b, MID, RED_) for i, (a, b) in enumerate(ME)])
def living(t):   # three pages of 6 seconds: the five, the people of the temple, the six monsters
    CLOCK[0] = t; name = lambda N_: [(i * 1920 // len(N_) + 14, 8, a, BIG, INK) for i, a in enumerate(N_)]
    if t < 6: return label(Image.fromarray(up(np.hstack([np.vstack([one(w_, 192, 180, 1.4, idle(w_, t)), one(w_, 192, 180, 1.4, step(w_, 1.15 * t)), one(w_, 192, 180, 1.4, blow(w_, min(1, (t % 2) / 1.6))[0])]) for w_ in NAMES]), 2)), name([NAMES[w_][0] for w_ in NAMES]))
    if t < 12: return label(Image.fromarray(up(np.hstack([np.vstack([one(w_, 240, 180, 1.24 * SIZE[w_], folk_pose(w_, k, u), x=-20 * (k == 2)) for k, u in ((0, t), (1, 1.15 * t), (2, t if w_ == 'sweeper' else t / 2))]) for w_ in Fo.FOLK]), 2)), name([Fo.FOLK[w_][0] for w_ in Fo.FOLK]))
    u = t % 3; go = float(np.sin(np.pi * np.clip((u - 1.2) / 1.0, 0, 1)) ** 1.5); up_ = ease((u - .5) / .6); dn = np.clip((u - 1.25) / .16, 0, 1) ** 2; bk = ease((u - 2.) / .8); g = dict(near=(-66 - 44 * dn * (1 - bk), 66 + 140 * up_ * (1 - dn) + 34 * dn * (1 - bk)), far=(66, 66 + 8 * go), lean=-7 * up_ * (1 - dn) + 12 * dn * (1 - bk))
    F_ = [cell(lambda L: giant(L, 258, H - 8, .84, **g), 320, 270)] + [cell(lambda L, f=f, z=z, x=x: f(L, x, H - 8, z, t, go), 320, 270) for f, z, x in ((toad, 1., 250), (stag, .98, 250), (wolf, 1.1, 246), (hush, 1.3, 252), (dregs, 1.3, 240))]
    return label(Image.fromarray(up(np.vstack([np.hstack(F_[:3]), np.hstack(F_[3:])]), 2)), [(640 * (i % 3) + 16, 540 * (i // 3) + 12, a, BIG, INK) for i, (a, b) in enumerate(ME)] + [(640 * (i % 3) + 16, 540 * (i // 3) + 42, b, MID, RED_) for i, (a, b) in enumerate(ME)])
if __name__ == '__main__':
    if A_[0] == 'living':
        import subprocess; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '15', '-i', '-', '-r', '30', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', A_[1]], stdin=subprocess.PIPE)
        for i in range(270): p.stdin.write(np.array(living(i / 15)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    dict(cast=cast, folk=folk, monsters=monsters)[A_[0]]().save(A_[1])
