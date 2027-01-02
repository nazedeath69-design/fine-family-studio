"""Film 1's thumbnail: python3 thumb_dain.py key_dain.png out.jpg   The key picture is anime (Animagine XL 4.0, OpenRAIL++); a rounder chin, the glow, sparks and words are ours"""
import sys
KEY, OUT = sys.argv[1:3]; sys.argv = ['x', KEY, OUT]
from thumb_hero import *
k = cv2.imread(KEY)[6:762]; Y, X = np.mgrid[0:756, 0:1344].astype(np.float32); k = cv2.remap(k, X, Y + 20 * np.exp(-((X - 685) / 42) ** 2 - ((Y - 428) / 26) ** 2), cv2.INTER_CUBIC)   # no pointed chins
o = cv2.resize(k, (W, H), interpolation=cv2.INTER_LANCZOS4)[..., ::-1].astype(np.float32)
for x, y in ((535, 152), (792, 152)): o = np.clip(o + glow(x * W / 1344, y * W / 1344, 170, (95, 60, 5), (0, 0, 0)), 0, 255)
o = sparks(o, 9, 70, (255, 150, 30), (600, 60, 1300, 700)); o = words(o, ('DAY 365,000', 232, 640, 1025, GOLDEN))
cv2.imwrite(OUT, cv2.resize(np.clip(o, 0, 255).astype(np.uint8)[..., ::-1], (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 95])
