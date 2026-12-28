# Part 5 of SCRIPT_3.md, "The arrow": one straw, arrows in the rain, Voss misses, Runa's window. Its own clock, like part4_anime.py.
#   python3 part5_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: straw.py (the contest), arrows.py (the archer), visit.py (he gives the arrow back, the window). f(c, u, q, T): u = 0..1 through the shot, q = seconds into it, T = seconds into part 5.
import importlib.util
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
MODS5 = [importlib.import_module(m) for m in ('straw', 'arrows', 'visit') if importlib.util.find_spec(m)]
SHOTS5 = [s[:3] for m in MODS5 for s in m.SHOTS_]; NM5 = [s[0] for s in SHOTS5]; T05 = np.cumsum([0] + [s[1] for s in SHOTS5]); LEN5 = float(T05[-1]); st5 = lambda n: float(T05[NM5.index(n)]); n5 = lambda n: SHOTS5[NM5.index(n)][1]
SAY5 = sorted((st5(n) + t, i) for m in MODS5 for n, t, i in m.SAY_); AT.update({i: t for t, i in SAY5})
INK2.update(runa=(255, 224, 150), gao=(170, 222, 255), voss=(176, 236, 170))
def final5(T):
    OA.LEN = LEN5; old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS5, T05, SAY5
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check5(): bad = [(a, b) for (t, a), (u, b) in zip(SAY5, SAY5[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN5, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM5, T05)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check5())
    if k == 'still': Image.fromarray(final5(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM5; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final5(st5(n) + n5(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN5, final5; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part5_score; part5_score.mix(A_[0], sys.modules['__main__'])
