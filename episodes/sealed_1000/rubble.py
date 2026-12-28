# Broken ground that obeys gravity. Stones: a real physics engine (Pymunk: weight, friction, bounce, stones that push each other), worked out once per blow and then played back, so every render is the same.
#   100 units = a man of about 1.75 m, so gravity is 9.81 m/s2 = 560.   python3 rubble.py = self-check
import functools, numpy as np, pymunk
G, HZ_, LONG = 560., 60, 3.5; STEP = 4
@functools.lru_cache(256)
def stones(y, n, seed, v, sz, pit=0.):   # -> shapes, sizes, depth track, frames[k] = (x, height, angle), landings (second, x, size)
    j = np.random.default_rng(seed); S = pymunk.Space(); S.gravity = 0, -G; S.iterations = 20; xs = np.linspace(-1, 1, 17); P_ = [(-3000., 0.)] + [(float(pit * a), float(-.16 * pit * np.cos(a * np.pi / 2) ** 2)) for a in (xs if pit else (-1, 1))] + [(3000., 0.)]
    for a, b in zip(P_, P_[1:]): s = pymunk.Segment(S.static_body, (a[0], a[1] - 8), (b[0], b[1] - 8), 8); s.friction, s.elasticity = .95, .3; S.add(s)
    B, SH, R, Z = [], [], [], []
    for i in range(n):
        a, b, c, d, e, f = j.uniform(0, 1, 6); r = sz * (.45 + 1.25 * c ** 3) * (1.5 if i == 0 else 1); w = np.sort(j.uniform(0, 360, 7)) + np.arange(7) * 4; q = [(float(r * np.cos(np.radians(k)) * h), float(r * np.sin(np.radians(k)) * h * .85)) for k, h in zip(np.linspace(0, 360, 8)[:-1] + j.uniform(-16, 16, 7), j.uniform(.8, 1.15, 7))]
        m = r * r; body = pymunk.Body(m, pymunk.moment_for_poly(m, q)); body.position = float((a - .5) * 5 * sz), float(max(r * 1.3, y + (b - .5) * 5 * sz)); k = v * (1.15 - .35 * min(1.6, r / sz) / 1.6); body.velocity = float(420 * (a - .5) * k), float((110 + 250 * b) * k); body.angular_velocity = float(18 * (e - .5) / max(.6, r / sz))
        s = pymunk.Poly(body, q, radius=.25); s.friction, s.elasticity = .8, .28; s.filter = pymunk.ShapeFilter(categories=1 << (1 + i % 3), mask=1 | 1 << (1 + i % 3)); S.add(body, s); B.append(body); SH.append(np.array(q)); R.append(r); Z.append((-2 - 66 * f, -18 * d * v))
    for s in S.static_body.shapes: s.filter = pymunk.ShapeFilter(categories=1)
    F, L, low = [], [], [False] * n
    for k in range(int(LONG * HZ_)):
        F.append([(b.position.x, b.position.y, b.angle) for b in B])
        for _ in range(STEP): S.step(1 / HZ_ / STEP)
        for i, b in enumerate(B):
            if low[i] and b.position.y < R[i] * 1.5: b.velocity *= .955; b.angular_velocity *= .93   # rough ground eats the roll
            if not low[i] and b.position.y < R[i] * 1.25 and k > 5: low[i] = True; L.append((k / HZ_, b.position.x, R[i]))
    return SH, R, Z, np.array(F, np.float32), L
def at(sim, t):   # where every stone is t seconds after the blow
    F = sim[3]; k = min(max(t, 0) * HZ_, len(F) - 1.001); i = int(k); return F[i] + (F[i + 1] - F[i]) * (k - i)
def chunks(p, view, x, y, t, n=16, seed=1, v=1., sz=5., cols=((52, 40, 58), (112, 98, 96), (188, 172, 150)), pit=0., dust=1):
    import battle_fx as FX
    if t < 0: return
    M = stones(round(float(y), 1), n, seed, float(v), float(sz), float(pit)); W = at(M, t); zt = (1 - np.exp(-2.4 * t)) / 2.4; Z = [a + b * zt for a, b in M[2]]
    if dust:   # a stone that lands throws up its own dust
        for tl, xl, r in sorted(M[4], key=lambda l: -l[2])[:6]: 0 < t - tl < .45 and FX.puffs(p, *view.at((x + xl, 1), -14), r * 3.4 * view.s, (t - tl) / .45, 5, int(tl * 60), 0, .2, (cols[0],) + tuple(tuple(int(a + (b - a) * k) for a, b in zip(cols[1], cols[2])) for k in (.2, .6, 1.)), size=.3, flat=.4)
    for i in sorted(range(n), key=lambda i: -Z[i]):
        X, H, a = W[i]; c, s = np.cos(a), np.sin(a); Q = M[0][i] @ np.array(((c, s), (-s, c))); P_ = np.array([view.at((x + X + u, H + w), Z[i]) for u, w in Q]); r = M[1][i]
        h = max(0., H - r); k = 1 / (1 + h / (6 * r)); X0, Y0 = view.at((x + X, 0), Z[i]); H < r * 9 and p.fill(p.path([(X0 + r * 1.3 * view.s * k * np.cos(g), Y0 + r * .32 * view.s * k * np.sin(g)) for g in np.linspace(0, 6.28, 11)[:-1]]), cols[0], .4 * k)
        g = p.path(P_); p.stroke(g, max(.5, .12 * r * view.s), cols[0]); p.fill(g, cols[1]); mid = P_.mean(0) + (-.10 * r * view.s, .12 * r * view.s); p.fill(p.path(np.vstack([P_[P_[:, 1] <= np.median(P_[:, 1])], [mid]]) if len(P_) > 3 else P_), cols[2])
WARM_ = ((52, 24, 48), (104, 56, 74), (176, 112, 104), (244, 184, 142)); COLD_ = ((14, 20, 46), (44, 58, 100), (104, 126, 172), (206, 224, 250))
def crater(p, view, x, t, r, seed=1, z=0., hot=0., deep=1., cols=WARM_):   # the ground gives way: a bowl, the floor round it broken into slabs that tip up, swing and settle; a few short cracks
    if t < 0: return
    import battle_fx as FX
    j = np.random.default_rng(seed); s = view.s; R = .62 * r * (1 - (1 - min(1, t / .09)) ** 3) + .01; n = 13; A_ = np.linspace(0, 360, n + 1)[:-1] + j.uniform(-11, 11, n); K = j.uniform(.78, 1.16, n); g = lambda a, k, h=0.: view.at((x + R * k * np.cos(np.radians(a)), h), z + .8 * R * k * np.sin(np.radians(a))); rim = [g(a, k) for a, k in zip(A_, K)]
    for a in A_[::2] + 12:   # few and short
        L = [(a, .9)]; [L.append((L[-1][0] + j.uniform(-13, 13), L[-1][1] + j.uniform(.14, .32))) for _ in range(4)]; P_ = [g(*q) for q in L]; w = np.linspace(.05 * R * s ** .3, .1, 5) * s * .5; p.fill(p.path(P_ + [(X, Y + b) for (X, Y), b in zip(P_[::-1], w[::-1])]), cols[0]); p.stroke([(X, Y + b) for (X, Y), b in zip(P_, w)], .5, cols[3], .7, 0)
    def slab(i):   # one broken piece of floor, no two alike: a jagged outer edge, a thick broken side, sometimes missing
        a, b, k0, k1 = A_[i], A_[(i + 1) % n] + (360 if i == n - 1 else 0), K[i], K[(i + 1) % n]; u, w, l, m1, m2 = rs[i]
        if l < .12: return
        q = max(0, t - .02 - .05 * w); h = R * (.03 + .24 * u * u) * (1 - np.exp(-9 * q) * np.cos(24 * q)) * (.45 + .55 * deep); e = (.03 + .10 * m1) * (b - a); a, b = a + e, b - .6 * e; out_ = .10 + .34 * l; m = (a + b) / 2
        inn = [g(a, k0 * (1.0 + .04 * m2)), g(m, (k0 + k1) / 2 * .96), g(b, k1 * 1.03)]; e_ = [(b - .10 * (b - a), k1 * (1 + out_ * (.55 + .4 * m1)), h * (.35 + .5 * w)), (m + 8 * (m2 - .5), (k0 + k1) / 2 * (1.06 + out_), h * (.8 + .2 * m1)), (a + .06 * (b - a), k0 * (1 + out_ * (.6 + .4 * m2)), h)]
        o = [g(*z_) for z_ in e_]; th = .055 * R * s * (.6 + .6 * w); o0 = [(X, min(Y + th + .7 * max(0, g(z_[0], z_[1])[1] - Y), g(z_[0], z_[1])[1] + .3 * th)) for z_, (X, Y) in zip(e_, o)]; top = p.path(inn + o, 0); face = p.path(o + o0[::-1], 0); lw = max(.4, .010 * R * s)
        m % 360 < 180 or (p.stroke(face, lw * 1.6, cols[0]), p.fill(face, cols[1])); p.stroke(top, lw * 1.6, cols[0]); p.fill(top, cols[2] if m2 < .6 else tuple(int(.8 * a + .2 * b) for a, b in zip(cols[2], cols[0]))); p.stroke(o, lw, cols[3], .9, 0)
        w > .5 and p.stroke([inn[1], tuple((np.array(inn[1]) + o[1]) / 2 + (2 * m1 * s, 0)), o[1]], lw * .8, cols[1], 1, 0)   # a crack through it
    rs = j.uniform(0, 1, (n, 5)); mid = lambda i: (A_[i] + 16) % 360
    [slab(i) for i in sorted(range(n), key=lambda i: -np.sin(np.radians(mid(i)))) if mid(i) < 180]
    d = .17 * R * s * deep; bowl = p.path(rim, 0); p.fill(bowl, cols[1] if deep > .3 else cols[2]); p.c.save(); p.c.clipPath(bowl, True); C = np.mean(rim, 0); fl = [tuple(C + (np.array(q) - C) * f + (0, d * e)) for f, e in ((.88, .55),) for q in rim]; p.fill(p.path(fl, 0), tuple(int(.5 * a + .5 * b) for a, b in zip(cols[0], cols[1])) if deep > .3 else cols[1]); deep > .3 and p.fill(p.path([tuple(C + (np.array(q) - C) * .66 + (0, d)) for q in rim], 0), cols[0])
    if hot > .02: p.glow(*(C + (0, d)), R * s * .9, (255, 120, 30), .9 * hot)
    p.c.restore(); [slab(i) for i in sorted(range(n), key=lambda i: -np.sin(np.radians(mid(i)))) if mid(i) >= 180]
if __name__ == '__main__':
    M = stones(4., 20, 1, 1.2, 7., 90.); F = M[3]; end = F[-1]; assert len(M[4]) == 20 and (end[:, 1] < 60).all() and (F[:, :, 1] > -.16 * 90 - 3).all(), 'a stone hangs in the air or fell through the floor'; assert np.abs(F[-1] - F[-20])[:, :2].max() < 1., 'still sliding'; assert np.array_equal(F, stones.__wrapped__(4., 20, 1, 1.2, 7., 90.)[3]); print('ok', 'top', F[:, :, 1].max().round(), 'spread', end[:, 0].min().round(), end[:, 0].max().round())
