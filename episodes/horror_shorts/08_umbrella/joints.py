# every pose of every frame against the joint rules, and planted feet against the road (no painting). python3 joints.py
import make as M, side as A, body as B, numpy as np
bad, n, cur = [], 0, [None]; A.view = lambda t, cam, me=None, **k: (cur.__setitem__(0, (cam, me)), np.zeros((A.H, A.W, 3), np.uint8))[1]
for name in ('dash', 'flee', 'front', 'quiet', 'nobody'):
    prev = None; slip = []
    for i in range(round(M.LEN[name] * 30)):
        M.shot(name, i / 30, M.LEN[name]); cam, me = cur[0]; k = me[2]; n += 1
        try: B.check(k[0], np.array(k[1:]))
        except AssertionError as e: bad.append((name, i, str(e)[:90]))
        J = B.joints(*k); g = dict(zip(B.N, k[1:])); w = {s: cam + me[0] + (J[s + 'f'][0] - 118) * me[1] for s in 'nf'}
        if prev and prev[2] == k[0]: slip += [(round(abs(w[s] - prev[0][s]), 1), i, s) for s in 'nf' if g[s + 'fl'] < .6 and prev[1][s + 'fl'] < .6]
        prev = w, g, k[0]
    print(name, 'worst slip of a planted foot (px a frame):', sorted(slip, reverse=True)[:4])
print(n, 'poses,', len(bad), 'break a rule', bad[:8]); raise SystemExit(bool(bad))
