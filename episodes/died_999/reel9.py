# What sections 4 to 8 share: voices, the clock, the subtitles, the commands.   python3 partN.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
import part1
from part1 import *
import wave
class Talk:   # the lines of one section: how long they are and when the mouth is open
    def __init__(s, n): s.dir, s.L = f'{D9}/voice{n}', json.load(open(f'{D9}/lines{n}.json')); d = f'{s.dir}/dur.json'; s.rec = os.path.exists(d); s.D = json.load(open(d)) if s.rec else [round(.25 + .36 * len(l['text'].replace('|', ' ').split()), 2) for l in s.L]; s.AT, s.W = {}, {}
    def __getitem__(s, i): return s.D[i]
    def says(s, i, T):
        t = T - s.AT.get(i, 1e9)
        if not 0 <= t < s.D[i]: return False
        if not s.rec: return t * 7 % 1 < .6
        if i not in s.W: w = wave.open(f'{s.dir}/{i:02d}.wav'); a = np.abs(np.frombuffer(w.readframes(w.getnframes()), np.int16)).astype(float); s.W[i] = a, w.getframerate(), a.max()
        a, sr, mx = s.W[i]; z = a[max(0, int((t - .03) * sr)):int((t + .05) * sr) + 1]; return len(z) > 0 and z.mean() / mx / .30 > .16
class Reel:   # shots = [(name, seconds, f)], say(reel) -> [(second, line)]
    def __init__(s, shots, talk, say):
        s.S, s.talk = shots, talk; s.N = [x[0] for x in shots]; assert len(set(s.N)) == len(s.N), 'two shots with one name'; s.T = np.cumsum([0.] + [float(x[1]) for x in shots]); s.LEN = float(s.T[-1]); s.SAY = sorted(say(s)); talk.AT.update({i: t for t, i in s.SAY})
    def st(s, n): return float(s.T[s.N.index(n)])
    def n(s, n): return float(s.S[s.N.index(n)][1])
    def end(s, n): return s.st(n) + s.n(n)
    def final(s, T):
        i = min(len(s.S) - 1, int(np.searchsorted(s.T, T + 1e-6, 'right') - 1)); NM.NOW[0] = None; o = OA.shot(s.S[i][2], T - s.T[i], float(s.S[i][1]), T, T, i)
        for t, j in s.SAY:
            if t <= T < t + s.talk[j] + .25:
                l, d = s.talk.L[j], s.talk[j]; P_ = l['text'].split('|'); n = np.cumsum([len(p) for p in P_]) / sum(map(len, P_)) * d; k = min(len(P_) - 1, int(np.searchsorted(n, T - t, 'right'))); t_ = n[k - 1] if k else 0
                S = AN.surface(); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]), colorType=skia.kRGBA_8888_ColorType), 0, 0); cap9(c, P_[k].strip(), INK9[l['who']], T - t - t_, n[k] - t_); o = np.asarray(S.toarray())[..., 2::-1].copy()
        return o
    def check(s):
        bad = [(x, y) for (t, x), (u, y) in zip(s.SAY, s.SAY[1:]) if t + s.talk[x] > u - .08]; late = [i for t, i in s.SAY if t + s.talk[i] > s.LEN]; print('ok' if not bad + late else ('VOICES OVERLAP', bad, 'AFTER THE END', late), round(s.LEN, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(s.N, s.T)]); return bool(bad + late)
    def main(s, mix=None):
        k, A9 = sys.argv[1], sys.argv[2:]
        if k == 'check': sys.exit(s.check())
        if k == 'still': Image.fromarray(s.final(float(A9[0]))).save(A9[1])
        if k == 'sheet':
            W9 = A9[1:] or s.N; U = (.06, .24, .42, .60, .78, .96); o = Image.new('RGB', (480 * len(U), 270 * len(W9))); [o.paste(Image.fromarray(s.final(s.st(n) + s.n(n) * u)).resize((480, 270), Image.LANCZOS), (480 * j, 270 * i)) for i, n in enumerate(W9) for j, u in enumerate(U)]; o.save(A9[0])
        if k == 'part': OA.LEN, OA.final = s.LEN, s.final; OA.part(int(A9[0]), A9[1], int(A9[2]) if len(A9) > 2 else 4)
        if k == 'mix': mix(A9[0])
