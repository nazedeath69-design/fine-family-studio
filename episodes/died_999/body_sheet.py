# The bodies before and after (director, 2 Jan: "they are just stick men without actual real shape").  python3 body_sheet.py out.png
import sys, knights as K, look9, skia, places as PL
AN = K.AN; look9.NOW['l'] = None; s = skia.Surface(1920, 1320); c = s.getCanvas(); c.clear(skia.Color(62, 64, 92)); G = 800
P = [('tobin', 190, 6.6, dict(ang=68, nh=(17, 46), fh=(-9, 44), mood='focus')), ('elin', 455, 6.6, dict(nh=(13, 44), fh=(-8, 42), mood='warm')), ('corvin_bare', 720, 5.9, dict(ang=-88, nh=(21, 66.6), fh=(-9, 42), mood='grim'))]
c.drawRect(skia.Rect.MakeLTRB(0, G - 14, 1920, 850), skia.Paint(Color=skia.Color(48, 48, 72)))
for i, n in enumerate(('BEFORE', 'AFTER')):
    i and look9.shaped(); [K.one(c, x + i * 960, G, k, w, .4, **dict(q, nf=(-11, 0), ff=(12, 0))) for w, x, k, q in P]
    PL.text(c, n, 'Bangers-Regular.ttf', 64, 480 + i * 960, 78, (255, 214, 120) if i else (190, 190, 215))
c.drawRect(skia.Rect.MakeLTRB(958, 30, 962, 830), skia.Paint(Color=skia.Color(120, 120, 160))); c.drawRect(skia.Rect.MakeLTRB(0, 850, 1920, 1320), skia.Paint(Color=skia.Color(24, 22, 40)))
DOT = lambda x, y, n: (c.drawCircle(x, y, 21, skia.Paint(AntiAlias=True, Color=skia.Color(255, 206, 100))), PL.text(c, str(n), 'AlegreyaSans-ExtraBold.ttf', 30, x, y + 10, (30, 20, 40)))
[DOT(*z) for z in ((1052, 335, 1), (1035, 655, 2), (1300, 530, 3), (1318, 600, 4), (1600, 600, 5), (1030, 740, 6))]
for i, (a, b) in enumerate((('Smaller heads, wider shoulders', 'a narrow waist under them'), ('Real legs', 'thigh, knee and calf swell where muscles are'), ('Hands with fingers and a thumb', 'bigger, they close round the grip'), ('Every body its own build', 'Tobin lean, Elin curved, the Knight a wall'), ('Shadow shows the form', 'dark side, and a shadow under the chest'), ('Clothes that fit', 'shorter coats, forearm guards, boots that taper'))):
    x, y = 60 + (i % 2) * 930, 930 + (i // 2) * 130; DOT(x, y, i + 1); f = lambda n, z: skia.Font(skia.Typeface.MakeFromFile(n), z)
    from glob import glob
    F = glob('/home/user/fine-family-studio/episodes/**/AlegreyaSans-ExtraBold.ttf', recursive=True)[0]; c.drawString(a, x + 44, y + 6, f(F, 40), skia.Paint(AntiAlias=True, Color=skia.Color(255, 244, 222))); c.drawString(b, x + 44, y + 46, f(F, 29), skia.Paint(AntiAlias=True, Color=skia.Color(178, 174, 208)))
K.save(s, sys.argv[1])
