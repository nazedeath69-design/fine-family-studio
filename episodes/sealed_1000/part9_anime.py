# Part 9 of SCRIPT_3.md, "A living lock" and "Ever after": the lid closes again, the years after, the knock at the door. Its own clock, like part8_anime.py.
#   python3 part9_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: after.py (lo_ the living lock, ev_ ever after). f(c, u, q, T) as everywhere.
import importlib.util
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
MODS9 = [importlib.import_module(m) for m in ('after',) if importlib.util.find_spec(m)]
SHOTS9 = [s[:3] for m in MODS9 for s in m.SHOTS_]; NM9 = [s[0] for s in SHOTS9]; T09 = np.cumsum([0] + [s[1] for s in SHOTS9]); LEN9 = float(T09[-1]); st9 = lambda n: float(T09[NM9.index(n)]); n9 = lambda n: SHOTS9[NM9.index(n)][1]
SAY9 = sorted((st9(n) + t, i) for m in MODS9 for n, t, i in m.SAY_); AT.update({i: t for t, i in SAY9})
INK2.update(seris=(224, 200, 255), runa=(255, 224, 150), gao=(170, 222, 255), voss=(176, 236, 170), pim=(255, 236, 130))
def final9(T):
    OA.LEN = LEN9; old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS9, T09, SAY9
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check9(): bad = [(a, b) for (t, a), (u, b) in zip(SAY9, SAY9[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN9, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM9, T09)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check9())
    if k == 'still': Image.fromarray(final9(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM9; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final9(st9(n) + n9(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN9, final9; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part9_score; part9_score.mix(A_[0], sys.modules['__main__'])
