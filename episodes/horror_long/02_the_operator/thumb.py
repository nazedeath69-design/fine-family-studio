# Thumbnail of The Operator, from the film's own drawings: python3 thumb.py [out.png] -> thumb.png (1920x1080)
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.dirname(D)]
from engine.wpx import *
import dialop as dl, acts_a as a
wren = a.wren; CX, CY, R = 368, 92, 94   # her dial, huge and right behind him
seen = lambda L: L.m[PAD:PAD + H, PAD:PAD + W] > 0
def make(out):
    B, F = dl.curtain(CX, CY, R)
    img = compose([(L, dx, dy, np.minimum(li, 1) * .10) for L, dx, dy, li in a.BOX(2., .4)] + [(B, 0, 0, .7), (dl.near_dial(0, 10, CX, CY, R), 0, 0, .8), (F, 0, 0, .8)])
    f = img.astype(float); f[(f[..., 0] > f[..., 1] * 1.25) & (f[..., 0] > 90)] *= (1.1, .42, .35)   # the film's amber turns red here
    img = bloom(np.clip(f, 0, 255).astype(np.uint8), CX, CY, R * 1.5, (230, 30, 20), .34)
    him = lift(wren.phone_front('wide', 6, -1, 'terrified', 'open', 1, iris=.62), -7, -34); k = seen(him)
    img[sh(k, 7, 2) & ~k] //= 3; img = np.where(k[..., None], compose([(him, 0, 0, np.clip(.84 + .45 * lamp(CX, CY, 230), 0, 1.35))]), img)
    hand = lift(dl.hand_glass(), -14, 44); top = np.argmax((hand.m > 0).any(1))   # her hand on his shoulder; the sleeve is mirrored upwards, out of the picture
    for q in (hand.m, hand.s, hand.e): q[:top] = q[top + 1:top + 1 + 24][np.abs((np.arange(top)[::-1]) % 46 - 23)]
    k = seen(hand); img[sh(k, -5, 4) & ~k] //= 2; img = np.where(k[..., None], compose([(hand, 0, 0, np.clip(.45 + YY / 90, 0, 1.05))]), img)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((292, 206), '3:13', fill=(255, 60, 36), font=fnt(40, font='PressStart2P-Regular.ttf'), stroke_width=4, stroke_fill=(6, 6, 12))
    Image.fromarray(up(np.array(im), 4)).save(out, optimize=True); print(os.path.getsize(out), 'bytes')
if __name__ == '__main__': make(sys.argv[1] if len(sys.argv) > 1 else f'{D}/thumb.png')
