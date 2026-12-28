# Capes and scarves that really hang (director, 28 Dec: "fix how the capes move"). Weighted points on strings: they lag behind the body, swing through when it stops, lie down on the ground.
#   python3 cloth.py = the self-check
# It needs the frames in order: a picture on its own shows the cloth at rest, a film that starts in the middle first plays a second of what came before (`warm`).
import math
G, KN, KT, H_ = 620., 4.6, .6, 1 / 96   # weight; drag across the cloth and along it; one step of the clock
SCENE, SEEN = [None], []   # a new shot starts with cloth at rest: nothing is carried over a cut
def scene(k):
    if SCENE[0] != k: SCENE[0] = k; SEEN.clear()
def gust(t, k, c, air):   # the wind is never even: slow waves that run down the cloth
    a = .30 * abs(air) + 7; return a * (math.sin(2.1 * t - .8 * k + c) + .6 * math.sin(5.3 * t - 1.5 * k + 2 * c)), a * .8 * (math.sin(3.4 * t - 1.1 * k + 1.7 * c) + .5 * math.sin(7.1 * t - 1.7 * k + c))
class Cloth:
    def __init__(s, t, S): s.t, s.w, s.vx, s.f = t - 1.3, S['w'], 0., S['f']; s.P = [[(x - S['f'] * 1.5 * j, y - l * j) for j in range(S['n'])] for (x, y), l in zip(S['roots'], S['l'])]; s.V = [[(0., 0.)] * S['n'] for _ in S['l']]; s.root = S['roots']; s.go(t, S)
    def near(s, S): return math.dist(s.root[0], S['roots'][0])
    def go(s, t, S):
        if S['f'] != s.f:   # he turned round: his cape turns with him, still swinging
            s.f, m = S['f'], 2 * sum(x for x, _ in s.root) / len(s.root); s.root, s.P, s.V = [(m - x, y) for x, y in s.root], [[(m - x, y) for x, y in P] for P in s.P], [[(-x, y) for x, y in V] for V in s.V]
        dt = t - s.t; r0, r1 = s.root, S['roots']; jump = [max(0., 1 - 30 / max(1e-6, math.dist(a, b))) for a, b in zip(r0, r1)]   # faster than cloth can follow: it is carried along
        s.P = [[(x + (b[0] - a[0]) * j, y + (b[1] - a[1]) * j) for x, y in P] for P, a, b, j in zip(s.P, r0, r1, jump)]; r0 = [(a[0] + (b[0] - a[0]) * j, a[1] + (b[1] - a[1]) * j) for a, b, j in zip(r0, r1, jump)]
        m = max(1, math.ceil(dt / H_ - 1e-6)); h = dt / m; s.vx += (S['f'] * (r1[0][0] - r0[0][0]) / dt - s.vx) * min(1, dt / .08)
        for i in range(1, m + 1): s.w += (S['w'] - s.w) * min(1, h / .12); s.step(s.t + h * i, h, [(a[0] + (b[0] - a[0]) * i / m, a[1] + (b[1] - a[1]) * i / m) for a, b in zip(r0, r1)], S)
        s.t, s.root = t, r1
    def step(s, t, h, R, S):
        air = -S['f'] * 176 * s.w * min(1., max(0., 1 - s.vx / 420)); N = S['n']; old = [list(P) for P in s.P]; new = []   # the keyframes' wind stood for running, too: whoever really moves makes his own
        for c, (P, V, r) in enumerate(zip(s.P, s.V, R)):
            Q = [r]
            for k in range(1, N):
                (x, y), (vx, vy) = P[k], V[k]; tx, ty = P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]; n = math.hypot(tx, ty) or 1.; tx /= n; ty /= n; gx, gy = gust(t, k * 5 / (N - 1), .35 * c, air); ax, ay = air + gx, gy; vy -= G * h
                vn, vt, an, at = -vx * ty + vy * tx, vx * tx + vy * ty, -ax * ty + ay * tx, ax * tx + ay * ty; vn = (vn + h * KN * an) / (1 + h * KN); vt = (vt + h * KT * at) / (1 + h * KT); Q.append((x + h * (vt * tx - vn * ty), y + h * (vt * ty + vn * tx)))
            new.append(Q)
        def link(a, i, b, j, l, k, least=0):   # a[i] and b[j] pull each other towards the distance l; the top row is held by the body
            (x, y), (u, v) = a[i], b[j]; dx, dy = u - x, v - y; n = math.hypot(dx, dy) or 1.
            if least and n >= l: return
            g = k * (n - l) / n; p, q = (0., 1.) if i == 0 else (.5, .5); a[i] = (x + dx * g * p, y + dy * g * p); b[j] = (u - dx * g * q, v - dy * g * q)
        for _ in range(14):
            for c, Q in enumerate(new):
                l = S['l'][c]
                for k in range(1, N): link(Q, k - 1, Q, k, l, 1.)
                for k in range(2, N): link(Q, k - 2, Q, k, 1.86 * l, .25, 1)   # cloth does not fold like paper
            if S['pair']:
                A, B = new
                for k in range(1, N): link(A, k, B, k, S['wide'][k], .05)   # the two edges of a cape stay about as far apart as the cloth is wide
            for c, Q in enumerate(new):
                for k in range(1, N):
                    x, y = Q[k]
                    if S['back']:   # it hangs behind the legs, not in front of them
                        (ux, uy), (lx, ly) = S['back']; z = lx + (ux - lx) * min(1.2, max(0., (y - ly) / max(6., uy - ly))); o = S['f'] * (x - z) - 4
                        if o > 0: x -= S['f'] * o * .4
                    if y < S['floor']: y = S['floor']; x += (old[c][k][0] - x) * .3   # the ground holds it
                    Q[k] = (x, y)
        if S['pair']:   # the back edge never swings past the front edge
            A, B = new; a, b = old
            for k in range(1, N):
                mx, my = A[k][0] + B[k][0] - A[k - 1][0] - B[k - 1][0], A[k][1] + B[k][1] - A[k - 1][1] - B[k - 1][1]; n = math.hypot(mx, my) or 1.; nx, ny = -S['f'] * my / n, S['f'] * mx / n; o = .5 * S['wide'][k] - (A[k][0] - B[k][0]) * nx - (A[k][1] - B[k][1]) * ny
                if o > 0: o *= .15; A[k], a[k], B[k], b[k] = (A[k][0] + nx * o, A[k][1] + ny * o), (a[k][0] + nx * o, a[k][1] + ny * o), (B[k][0] - nx * o, B[k][1] - ny * o), (b[k][0] - nx * o, b[k][1] - ny * o)
        new = [[(x, max(y, S['floor'])) if k else (x, y) for k, (x, y) in enumerate(Q)] for Q in new]; lim = 700.; s.V = [[(max(-lim, min(lim, (x - a) / h)), max(-lim, min(lim, (y - b) / h))) for (x, y), (a, b) in zip(Q, P)] for Q, P in zip(new, old)]; s.P = new
def drape(who, t, S, ghost=False):   # who, the clock, S = roots, l (length of a link), n, w (wind from the front), f (1 looks right), pair, wide, back, floor -> the points of every string
    C = [(c.near(S), i, c) for i, (w, c) in enumerate(SEEN) if w == who and -1e-6 < t - c.t < .15]
    same = [c for d, _, c in C if abs(t - c.t) < 1e-6 and d < 1e-3]
    if same: return same[0].P   # his shadow was drawn first
    C = [z for z in C if ghost or t - z[2].t > 1e-6]
    if C:
        c = min(C)[2]
        if ghost: return [[(x + r[0] - q[0], y + r[1] - q[1]) for x, y in P] for P, r, q in zip(c.P, S['roots'], c.root)]
        c.go(t, S); return c.P
    c = Cloth(t, S); ghost or SEEN.append((who, c)); return c.P
def warm(final, T, fps=24, s=1.): [final(T - i / fps) for i in range(int(min(T, s) * fps + 1e-6), 0, -1)]
if __name__ == '__main__':
    def S(x, f=1, w=.1, y=74.): return dict(roots=[(x + f, y), (x - 7 * f, y)], l=[9., 9.], n=6, w=w, f=f, pair=1, wide=(8, 11, 15, 19, 23, 26), back=((x, y), (x, 44)), floor=1.)
    hem = lambda P, x: sum(q[-1][0] for q in P) / 2 - x
    rest = hem(drape('a', 0., S(0)), 0); assert -30 < rest < 0, rest
    for i in range(1, 13): P = drape('a', i / 24, S(12 * i, w=1.))
    run = hem(P, 144); assert run < rest - 12, (rest, run)   # he runs: it streams out behind him
    Z = [hem(drape('a', (12 + i) / 24, S(144)), 144) for i in range(1, 60)]; assert max(Z) > rest - 6 and abs(Z[-1] - rest) < 9, (rest, max(Z), Z[-1])   # he stops: it swings through and comes to rest
    for i in range(6): P = drape('b', i / 24, S(0))
    P = drape('b', .25, S(-6, f=-1)); assert abs(hem(P, 0) + rest) < 12, (rest, hem(P, 0))   # he turns round: it hangs behind him at once
    n = len(SEEN); assert drape('a', (12 + 59) / 24, S(144)) is SEEN[0][1].P and len(SEEN) == n   # drawn twice in one picture, moved once
    for i in range(60, 100): P = drape('a', (12 + i) / 24, S(144, y=30.))
    assert min(y for q in P for _, y in q) > .99 and all(abs(math.dist(q[k], q[k - 1]) - 9) < 4.5 for q in P for k in range(1, 6)); print('ok')   # he kneels: on the ground, not through it, and no longer than it was
