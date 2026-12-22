# Character sheet of the three originals, in the manner of the director's references.   python3 cast_sheet.py -> cast_sheet.png
import sys, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../cast'))
import numpy as np, wren, passenger, counter
from engine.px import *
SW, SH = 720, 900; yy, xx = np.mgrid[0:SH, 0:SW]; g = np.clip(1.1 - np.hypot((xx - 360) / 480, (yy - 420) / 480), 0, 1); g = np.floor(g * 7 + np.tile(BAYER[:4, :4], (SH // 4, SW // 4)) * .9) / 7
img = (np.array([10, 13, 24]) + g[..., None] * np.array([18, 34, 48])).astype(np.uint8)
def stamp(L, cx, feet, lcx=135, lfeet=400, li=1.15, box=None):   # layer point (lcx, lfeet) lands on (cx, feet)
    k = L.m > 0; k = k & L.rect(*box) if box else k; i = np.clip(np.floor(np.maximum(L.s * li, L.e) * 8), 0, 7).astype(int); c = RAMP[L.m, i]; Y, X = np.nonzero(k); y, x = Y - PAD - lfeet + feet, X - PAD - lcx + cx
    q = (y >= 0) & (y < SH) & (x >= 0) & (x < SW); img[y[q], x[q]] = c[Y[q], X[q]]
def floor(cx, y, w):
    k = np.hypot((xx - cx) / w, (yy - y) / (w * .13)) < 1; img[k] = (img[k] * .35).astype(np.uint8)
def word(cx, y, t, size=16, col=(236, 220, 178)):
    global img; w = ImageDraw.Draw(Image.new('L', (4, 4))).textlength(t, fnt(size, size > 8)); img = label(img, round(cx - w / 2), y, t, col, size, size > 8)
for i, (n, L) in enumerate(wren.sheet_faces()): stamp(L, 124 + 236 * i, 366, lfeet=345, box=(24, 0, 222, 345), li=1); word(124 + 236 * i, 372, n)
for cx, y, w, L, lf, li, n in ((120, 842, 62, wren.standing(), 400, 1.15, 'WREN'), (360, 842, 62, passenger.standing(), 400, 1.15, 'THE PASSENGER')): floor(cx, y, w); stamp(L, cx, y, lfeet=lf, li=li); word(cx, 860, n)
C = counter.standing(); floor(600, 842, 74); stamp(C, 600, 842, lfeet=440, li=1.4); word(600, 860, 'THE COUNTER')
word(360, 14, 'NEVER WAIT ALONE', 24)
Image.fromarray(up(img, 3)).save('cast_sheet.png')
