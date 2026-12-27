# The fight of ../fight.py as numbers for the 3D scene: one row per film frame, same timing, same sound. python3 export.py out.json
import sys, os, json; O = sys.argv[1]; sys.argv = ['x', 'no']; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from pilot import *
A0, N = 5.4, 940; rows = []
def yaw(keys, t):   # a turn is a real turn: the angle runs through the whole key
    i = max(0, min(len(keys) - 2, next((j for j, k in enumerate(keys) if k['t'] > t), len(keys)) - 1)); a, b = keys[i], keys[i + 1]; u = float(np.clip((t - a['t']) / (b['t'] - a['t']), 0, 1)); q = lambda k: 0. if k['d'] > 0 else 180.; return q(a) + (q(b) - q(a)) * u * u * (3 - 2 * u)
def who(keys, t):
    x, d, p = pose(keys, t); r = lambda v: [round(float(c), 2) for c in v]; return dict(x=round(float(x), 2), yaw=round(yaw(keys, t), 1), hip=r(p['hip']), lean=round(float(p['lean']), 2), head=round(float(p['head']), 2), nh=r(p['nh']), fh=r(p['fh']), nf=r(p['nf']), ff=r(p['ff']), ang=round(float(p['ang']), 2), prop=p['prop'], eye=p['eye'], wind=round(hair(keys, t), 2))
for f in range(N):
    T = A0 + f / 30; q = T - T0; say = next((LINE[i]['text'] for t, i in SAY if t <= T < t + DUR_[i] + .25), ''); sp = next((LINE[i]['who'] for t, i in SAY if t <= T < t + DUR_[i] + .25), '')
    if q < 0: i, u, t, k = -1, (T - A0) / (T0 - A0), .02, 'gao0'
    else:
        i = min(len(SEG) - 1, int(np.searchsorted(_t_ := np.cumsum([0] + [s[0] for s in SEG]), q, 'right') - 1)); g = SEG[i]; u = float(np.clip((q - _t_[i]) / g[0], 0, 1)); k = g[1] if isinstance(g[1], str) else 'fight'; t = dict(gao=4.02, kaen=5.8, hit=9.42, shock=9.43, mountain=10.6).get(k) if k != 'fight' else g[1] + (g[2] - g[1]) * u
    rows.append(dict(T=round(T, 3), i=i, u=round(u, 4), t=round(float(t), 4), k=k, gao=who(GAO, t), kaen=who(KAEN, t), say=say, sp=sp, loose=[round(float(v), 2) for v in loose(t)] if t > FREE else 0, lane=round(float(26 * np.clip((t - .98) / .28, 0, 1) * np.clip((2.5 - t) / .4, 0, 1)), 2), mouth=loud(2, round(T - said[2], 3)) if q < 0 else 2 if k in ('gao', 'shock') else 0))
json.dump(dict(rows=rows, seg=[[q if not isinstance(q, str) else 0 for q in g] for g in SEG]), open(O, 'w'), separators=(',', ':')); print(len(rows), 'frames')
