# Part 6 of SCRIPT_3.md, "The wedding": the first bowl, the feast, the dance that is a fight, Seris at the gate. Its own clock, like part6_anime.py.
#   python3 part6_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: stay.py (his first bowl), feast.py (the wedding, the gate), dance.py (the dance). f(c, u, q, T) as everywhere; ORDER = how they follow each other.
import importlib.util
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
MODS6 = [importlib.import_module(m) for m in ('stay', 'feast', 'dance') if importlib.util.find_spec(m)]
SHOTS6 = sorted([s[:3] for m in MODS6 for s in m.SHOTS_], key=lambda s: {'gate': 1}.get(s[0].split('_')[0], 0))   # stay, feast, dance; the shots named gate_ come last; NM6 = [s[0] for s in SHOTS6]; T06 = np.cumsum([0] + [s[1] for s in SHOTS6]); LEN6 = float(T06[-1]); st6 = lambda n: float(T06[NM6.index(n)]); n6 = lambda n: SHOTS6[NM6.index(n)][1]
SAY6 = sorted((st6(n) + t, i) for m in MODS6 for n, t, i in m.SAY_); AT.update({i: t for t, i in SAY6})
INK2.update(runa=(255, 224, 150), gao=(170, 222, 255), voss=(176, 236, 170))
def final6(T):
    OA.LEN = LEN6; old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS6, T06, SAY6
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check6(): bad = [(a, b) for (t, a), (u, b) in zip(SAY6, SAY6[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN6, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM6, T06)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check6())
    if k == 'still': Image.fromarray(final6(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM6; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final6(st6(n) + n6(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN6, final6; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part6_score; part6_score.mix(A_[0], sys.modules['__main__'])
