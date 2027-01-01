# Part 8 of SCRIPT_3.md, "She stood in front": the thing below, Runa, full power, the crack mended. Its own clock, like part7_anime.py.
#   python3 part8_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: stands.py (ri_ it rises, ho_ he holds her, me_ he mends her), stars.py (po_ full power). f(c, u, q, T) as everywhere.
import importlib.util
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
MODS8 = [importlib.import_module(m) for m in ('stands', 'stars') if importlib.util.find_spec(m)]
SHOTS8 = sorted([s[:3] for m in MODS8 for s in m.SHOTS_], key=lambda s: dict(ri=0, ho=1, po=2, me=3)[s[0][:2]]); NM8 = [s[0] for s in SHOTS8]; T08 = np.cumsum([0] + [s[1] for s in SHOTS8]); LEN8 = float(T08[-1]); st8 = lambda n: float(T08[NM8.index(n)]); n8 = lambda n: SHOTS8[NM8.index(n)][1]
SAY8 = sorted((st8(n) + t, i) for m in MODS8 for n, t, i in m.SAY_); AT.update({i: t for t, i in SAY8})
INK2.update(seris=(224, 200, 255), runa=(255, 224, 150), gao=(170, 222, 255), voss=(176, 236, 170), pim=(255, 236, 130))
def final8(T):
    OA.LEN = LEN8; old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS8, T08, SAY8
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check8(): bad = [(a, b) for (t, a), (u, b) in zip(SAY8, SAY8[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN8, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM8, T08)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check8())
    if k == 'still': Image.fromarray(final8(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM8; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final8(st8(n) + n8(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN8, final8; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part8_score; part8_score.mix(A_[0], sys.modules['__main__'])
