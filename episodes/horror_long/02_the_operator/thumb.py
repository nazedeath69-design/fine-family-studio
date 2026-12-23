# Thumbnail of The Operator, from the film's own drawings: python3 thumb.py -> thumb.png (1920x1080)
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import dialop as dl, acts_a as a
wren = a.wren; OX = 122; WX = 109 - 116   # she stands right, he is close on the left
def make(glow, out):
    warm = lamp(240 + OX, 84, 210, 1.1); red = lamp(60, 40, 250, .9)
    her = [(merge((L, dx + OX, dy + 4)), 0, 0, .34 + .62 * warm) for L, dx, dy, _ in dl.big_parts(0, glow)]
    img = compose([(L, dx, dy, np.minimum(li, 1) * .22) for L, dx, dy, li in a.BOX(2., .5)] + her)
    img = bloom(img, 240 + OX, 84, 120, (246, 150, 50), .30 if glow else .12)
    him = lift(wren.phone_front('wide', 6, 1, 'terrified', 'press', 1, iris=.74), WX, -34); k = him.m[PAD:PAD + H, PAD:PAD + W] > 0
    img[sh(k, 7, 2) & ~k] //= 2; img = np.where(k[..., None], compose([(him, 0, 0, np.clip(.92 + .3 * red + .5 * warm, 0, 1.4))]), img)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((246, 192), '3:13', fill=(255, 70, 40), font=fnt(56, font='PressStart2P-Regular.ttf'), stroke_width=5, stroke_fill=(6, 6, 12))
    Image.fromarray(up(np.array(im), 4)).save(out, optimize=True); print(os.path.getsize(out), 'bytes')
if __name__ == '__main__': make(float(sys.argv[1]) if len(sys.argv) > 1 else 10, sys.argv[2] if len(sys.argv) > 2 else f'{D}/thumb.png')
