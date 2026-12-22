# Thumbnail of The Passenger, from the film's own drawings: python3 thumb.py -> thumb.png (1920x1080)
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import reading as r, counter_w as cw
X = -112; far = lambda parts: [(r.at(L, X + round(dx), round(dy)), 0, 0, li) for L, dx, dy, li in parts]   # he moves to the left third
J = [(560, 268), (478, 196), (404, 166), (344, 172), (290, 176), (236, 164)]   # the finger comes from the right and stops just short of the book
TX, TY = J[-1]; glow = lamp(TX, TY - 10, 235, 1.0, 1.1, 1.)
pose = (292, 78, 57, 80, .42, .10, -6); red = lamp(292, 74, 150, 1.)
face_ = cw.thing(pose, .50 + .34 * red, glow=1.1, body=(300, 150, 34, 330, 120, 5))
img = compose([(r.lay(r.wall), 0, 0, .16 + glow * .22)] + face_ + far(r.face(('wide', 6, 2, .7), 'terrified', 'wide', 0, 0, .52 + glow * .62, spark=1.)) + far(r.cov(92, 0, .95, (0, 0))))
img = bloom(img, 292, 78, 95, (255, 60, 20), .34)
F = r.long_finger(J, 1.2); m = F.m[PAD:PAD + H, PAD:PAD + W] > 0; img[sh(m, -5, 8) & ~m] //= 2; img = np.where(m[..., None], compose([(F, 0, 0, np.clip(.62 + .6 * glow, 0, 1.2))]), img)
img = bloom(img, TX, TY, 110, (246, 116, 44), .42); img = bloom(img, TX, TY, 20, (255, 224, 160), .6, 3)
im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'
for t, x, y, s, c in (("IT'S", 373, 12, 24, (255, 244, 214)), ('ABOUT', 359, 38, 24, (255, 244, 214)), ('ME', 354, 74, 56, (255, 70, 40))): d.text((x, y), t, fill=c, font=fnt(s, font='PressStart2P-Regular.ttf') if s == 56 else fnt(s, True), stroke_width=4, stroke_fill=(6, 6, 12))
Image.fromarray(up(np.array(im), 4)).save(f'{D}/thumb.png', optimize=True); print(os.path.getsize(f'{D}/thumb.png'), 'bytes')
