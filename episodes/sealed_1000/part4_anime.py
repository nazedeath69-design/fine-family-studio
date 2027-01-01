# Part 4 of SCRIPT_3.md, "The sweeper and the mender": the yard, the broom with seven seals, bad luck, the Gatekeeper, soup, a year, a cup with gold in its crack. Its own clock, like part3_anime.py.
#   python3 part4_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# Shots: mender.py (yard, the bridge to the golem, soup, cup), luck.py (the comedy fight), seasons.py (the year), and the golem fight from opening_anime.py. f(c, u, q, T): u = 0..1 through the shot, q = seconds into it, T = seconds into part 4.
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
import mender, luck, seasons
G0, OLD = OA.unfold(OA.st('seal')), OA.final; _G = [('golem', OA.LEN - G0, None)]   # one block, on the clock of the opening
_S = mender.YARD_ + luck.SHOTS_ + mender.FEAR_ + _G + mender.AFTER_ + seasons.SHOTS_ + mender.CUP_
SHOTS4 = [(n, l, f) for n, l, f, *_ in _S]; NM4 = [s[0] for s in SHOTS4]; T04 = np.cumsum([0] + [s[1] for s in SHOTS4]); LEN4 = float(T04[-1]); st4 = lambda n: float(T04[NM4.index(n)]); n4 = lambda n: SHOTS4[NM4.index(n)][1]
SAY4 = sorted((st4(n) + t, i) for m in (mender, luck, seasons) for n, t, i in m.SAY_) ; SAY4 = sorted(SAY4 + [(st4('golem') + OA.unfold(t) - G0, i) for t, i, *_ in list(OA.CALLS) + list(OA.SAY) if i in (10, 14)]); AT.update({i: t for t, i in SAY4})
INK2.update(runa=(255, 224, 150), gao=(170, 222, 255))
def final4(T):
    q = T - st4('golem'); OA.LEN = LEN4
    if 0 <= q < n4('golem'):
        OA.PIM = lambda c, V, T: mender.who(c, V, 'pim', -116, 1, mender.P(hip=(0, 15), lean=18, nf=(-15, 0), ff=(7, 0), nh=(17, 22), fh=(14, 24), prop=None, mood='fear', look=(.8, .6), wind=.2), T, 16, mender.NIGHT_, .4)
        try: return OLD(G0 + q)
        finally: OA.PIM = lambda c, V, T: 0
    old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS4, T04, SAY4
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check4(): bad = [(a, b) for (t, a), (u, b) in zip(SAY4, SAY4[1:]) if t + d_(a) > u - .1]; print('ok' if not bad else ('voices overlap', bad), round(LEN4, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM4, T04)]); return bool(bad)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check4())
    if k == 'still': Image.fromarray(final4(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM4; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final4(st4(n) + n4(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN4, final4; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part4_score; part4_score.mix(A_[0], sys.modules['__main__'])
