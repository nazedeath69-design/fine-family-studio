# Part 7 of SCRIPT_3.md, "The revenge": the roof, the jubilee, the fight in the square, Runa at the crack, the straw, the shield, the knock. Its own clock, like part6_anime.py.
#   python3 part7_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: jubilee.py (rf_ the roof, jb_ the jubilee, en_ the straw, the shield, the knock), siege.py (fg_ the fight, be_ Runa below, in the order they play). f(c, u, q, T) as everywhere.
import importlib.util
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
MODS7 = [importlib.import_module(m) for m in ('jubilee', 'siege') if importlib.util.find_spec(m)]
SHOTS7 = sorted([s[:3] for m in MODS7 for s in m.SHOTS_], key=lambda s: dict(rf=0, jb=1, en=3).get(s[0][:2], 2)); NM7 = [s[0] for s in SHOTS7]; T07 = np.cumsum([0] + [s[1] for s in SHOTS7]); LEN7 = float(T07[-1]); st7 = lambda n: float(T07[NM7.index(n)]); n7 = lambda n: SHOTS7[NM7.index(n)][1]
SAY7 = sorted((st7(n) + t, i) for m in MODS7 for n, t, i in m.SAY_); AT.update({i: t for t, i in SAY7})
INK2.update(seris=(224, 200, 255), runa=(255, 224, 150), gao=(170, 222, 255), voss=(176, 236, 170), pim=(255, 236, 130))
def final7(T):
    OA.LEN = LEN7; old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS7, T07, SAY7
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check7(): bad = [(a, b) for (t, a), (u, b) in zip(SAY7, SAY7[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN7, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM7, T07)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check7())
    if k == 'still': Image.fromarray(final7(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM7; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final7(st7(n) + n7(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN7, final7; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part7_score; part7_score.mix(A_[0], sys.modules['__main__'])
