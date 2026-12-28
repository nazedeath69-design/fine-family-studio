# Part 3 of SCRIPT_3.md, "What they did with my name": the sky, a golden city, his name as a swear word, the heroes ride by. Its own clock, like part2_anime.py.
#   python3 part3_anime.py check | still T out.png | sheet out.png [shot ...] | part k out.mp4 [n] | mix out.wav
# The shots are drawn in fame.py (sky to bun) and street.py (ball to lid): f(c, u, q, T): u = 0..1 through the shot, q = seconds into it, T = seconds into part 3.
import part2_anime as P2
from part2_anime import *
for i_, l_ in enumerate(LINE): i_ >= len(DUR) and (DUR.append(.35 + len(l_['say']) / 15), WORD.append(DUR[-1] / 2))   # until the voice is there: about as long as it will be
import fame, street
_S = [('sky', 3.9, fame), ('eyes', 2.8, fame), ('city', 5.4, fame), ('coins', 2.2, fame), ('soap', 2.4, fame), ('candles', 2.4, fame), ('arrows', 2.6, fame), ('puppets', 2.6 + d_(44), fame), ('shout', d_(45) + 1.5, fame), ('bun', 4.8, fame),
      ('ball', 4.2, street), ('dont', d_(46) + 1.5, street), ('word', d_(47) + 1.6, street), ('parade', 5.4, street), ('wave', 3.4, street), ('grey', 3.8, street), ('low', d_(48) + 1.2, street), ('one', d_(49) + 1.0, street), ('knock', 2.6, street), ('lid', d_(50) + 2.2, street)]
def blank(c, u, q, T): c.clear(C4((60, 60, 80)))
SHOTS3 = [(n, l, m.__dict__[n] if getattr(m.__dict__.get(n), '__module__', '') == m.__name__ else blank) for n, l, m in _S]; NM3 = [s[0] for s in SHOTS3]; T03 = np.cumsum([0] + [s[1] for s in SHOTS3]); LEN3 = float(T03[-1]); st3 = lambda n: float(T03[NM3.index(n)]); n3 = lambda n: SHOTS3[NM3.index(n)][1]
SAY3 = [(st3('puppets') + 1.9, 44), (st3('shout') + .25, 45), (st3('dont') + .5, 46), (st3('word') + .7, 47), (st3('low') + .4, 48), (st3('one') + .4, 49), (st3('lid') + .4, 50)]; AT.update({i: t for t, i in SAY3})   # AT is the one of part2_anime: lev(i, T) moves the mouths here too
INK2.update(puppet=(255, 214, 150), kids=(255, 236, 170), brother=(200, 236, 170))
def final3(T):
    old = P2.SHOTS2, P2.T0_, P2.SAY2; P2.SHOTS2, P2.T0_, P2.SAY2 = SHOTS3, T03, SAY3
    try: return P2.final2(T)
    finally: P2.SHOTS2, P2.T0_, P2.SAY2 = old
def check3(): bad = [(a, b) for (t, a), (u, b) in zip(SAY3, SAY3[1:]) if t + d_(a) > u - .1]; todo = [n for n, _, f in SHOTS3 if f is blank]; print('ok' if not bad and not todo else ('voices overlap', bad, 'not drawn', todo), round(LEN3, 2), 's'); print([(n, round(float(t), 2)) for n, t in zip(NM3, T03)]); return bool(bad or todo)
if __name__ == '__main__':
    k, A_ = sys.argv[1], sys.argv[2:]
    if k == 'check': sys.exit(check3())
    if k == 'still': Image.fromarray(final3(float(A_[0]))).save(A_[1])
    if k == 'sheet':
        W = A_[1:] or NM3; o = Image.new('RGB', (1920, 360 * len(W))); [o.paste(Image.fromarray(final3(st3(n) + n3(n) * u)).resize((640, 360), Image.LANCZOS), (640 * j, 360 * i)) for i, n in enumerate(W) for j, u in enumerate((.12, .55, .92))]; o.save(A_[0])
    if k == 'part': OA.LEN, OA.final = LEN3, final3; OA.part(int(A_[0]), A_[1], int(A_[2]) if len(A_) > 2 else 4)
    if k == 'mix': import part3_score; part3_score.mix(A_[0], sys.modules['__main__'])
