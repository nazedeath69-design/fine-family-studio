# Thumbnails of the Shorts, 2160x3840 (the size YouTube asks for), painted with the videos' own sprites.   python3 thumbs.py -> thumb.png in each episode folder
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two', '../03_stay', '../04_never_hang_up')]
import counter, wren, passenger, counter_close, wide, door, face
from engine.px import *
from engine.short import mark

def words(img, y, text, tag, col=(255, 236, 184)):   # big line with a thick dark edge, the part on a red plate under it; all inside rows 71-409, the part left when YouTube crops the picture to 4:5
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = next(f for s in (48, 40, 32) if d.textlength(text, f := fnt(s, True)) < W - 16)
    x = round((W - d.textlength(text, f)) / 2); d.text((x, y), text, font=f, fill=col, stroke_width=4, stroke_fill=(5, 8, 14)); g = fnt(24, True); w = round(d.textlength(tag, g)); x = (W - w) // 2; y += 50
    d.rectangle((x - 9, y, x + w + 7, y + 27), fill=(168, 38, 30), outline=(5, 8, 14), width=2); d.text((x, y - 1), tag, font=g, fill=(255, 244, 222)); return mark(np.array(im), y + 34, .8)

def part1():   # staged like part 2: the rule on the left, and the man who said "now there are two of us" smiling over his shoulder
    C = counter_close; dx, dy = 66, 6; mv = lambda L, x, y: wren.merge((L, x, y)); P = wren.merge(*[(L, dx, dy) for L in (passenger._bust_layer(), passenger._mouths()['smile'], passenger._hat_layer())])
    key = lamp(120, 120, 260, 1.2); li = .30 + lamp(108, 60, 210, 1.15)
    img = compose([(wide.sky(), 0, 0, .8), *[(wide.woods(i), 0, 0, .8) for i in range(3)], (P, 0, 0, .62 + 1.15 * key), (C.wall(), 0, 0, li), (C.sign(), 0, 0, li * .92), (C.mv(counter.hook_lamp, -44, 0), 0, 0, 1)] + C.face(-44, 58, 0, 0, 1, ('wide', 9, 0, .78), 'terrified', 'uneasy'))
    img = bloom(bloom(img, 108, 48, 80, a=.28), 108, 48, 22, (255, 240, 190), .55, 3)
    for j, r in enumerate(passenger.GLINT):   # the ember under the brim
        for k, c in enumerate(r):
            if c != '.': img[158 + dy + j, 110 + dx + k] = RAMP[MATS['eye'], min(6, int(c))]
    return words(bloom(img, 112 + dx, 159 + dy, 14, (220, 70, 20), .5, 3), 298, 'ONE RULE', 'PART 1')
def part2(): return words(counter_close.shot_behind(4.3, 5.03), 298, 'I BROKE IT', 'PART 2')
def part3(): return words(door.hook(.4, 3.9), 298, 'I STAYED', 'PART 3')
def phone1(): return words(face.ear(.5, 2.9), 298, "IT'S ME", 'PART 1')
def phone2():   # the choice: two cold reflections of him in the panes, the left one frightened, the right one calm, and he looks at us
    f = face; bg = f.box_(1., (-34, 33, 234, 300), (-60, 84, 214, 344, 474)); img = compose(bg)
    for x, up_, look, mood, mouth, tint in ((-124, 14, -1, 1., 'wide', (.58, .92, .74)), (80, 9, -5, 0., 'calm', (.42, .72, .92))):   # green and blue as in the video
        Z = 1.05, x, -40; q = [f.P_(*Z, 'f_back'), f.P_(*Z, 'f_head'), f.E_(*Z, 'f_eyes', f.lids(up_), look, 0), f.E_(*Z, 'f_brows', f.mood(mood, 'calm')), f.P_(*Z, 'f_mouth', mouth), f.P_(*Z, 'f_hat'), f.P_(*Z, 'f_body')]
        k = np.any([L.m[PAD:PAD + H, PAD:PAD + W] > 0 for L in q], 0); g = compose([(L, 0, 0, 1) for L in q]).mean(2, keepdims=True); img[k] = np.clip(img * .25 + g * tint, 0, 255).astype(np.uint8)[k]
    Z = 1.15, -2, -38; P = lambda n, *a: (f.P_(*Z, n, *a), 0, 0, 1); C = lambda n: (f.D_(Z, 135, 150, n), 0, 0, 1)
    him = [C('f_back'), P('f_head'), (f.E_(*Z, 'f_eyes', f.lids(14), 0, 0, .86), 0, 0, 1), (f.E_(*Z, 'f_brows', f.mood(.75)), 0, 0, 1), P('f_mouth', 'calm'), P('f_hat'), C('f_body'), C('phone_arm')]
    k = np.any([L.m[PAD:PAD + H, PAD:PAD + W] > 0 for L, *_ in him], 0); img[k] = compose(him)[k]; img = f.cord(img, 95, 263, 1., 76)
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; t = 'HANG UP'; g = fnt(40, True); d.text((round((W - d.textlength(t, g)) / 2), 252), t, font=g, fill=(150, 206, 255), stroke_width=4, stroke_fill=(5, 8, 14)); return words(np.array(im), 298, 'HOLD ON?', 'PART 2', (140, 240, 184))

def phone3():   # she has caught up with him: the dial beside his head, and he knows it
    sys.path.insert(0, os.path.join(D, '../06_pole_41')); import self as me; return words(me.behind(1.45, 1.6), 298, 'BEHIND ME', 'PART 3')

def whistler1():   # the hat on the wall beside him is not his
    sys.path[:0] = [os.path.join(D, p) for p in ('../07_quiet', '../06_pole_41')]; import wall; wall.V.begin(); return words(wall.V.grade(wall.open_(1.75, 2.37)), 298, 'NOT MINE', 'PART 1')

def whistler2():   # a yellow umbrella over somebody made of rain, pointing at us
    sys.path[:0] = [os.path.join(D, p) for p in ('../08_umbrella', '../07_quiet', '../06_pole_41')]; import road as R; from engine.px import np; t = 2.3; cam = R.Cam(236, 1.35, -.9); img = R.scene(t, cam, lamps=(7.5, 13., 20.), back=.5); img, b = R.holder(img, t, -.95, 2.55, cam, lift=.85, li=1.15, a=1.); return words(R.shot(img, t, b, cam), 298, 'NOBODY', 'PART 2')

def whistler3():   # an empty car, lights on, and what they make visible
    sys.path[:0] = [os.path.join(D, p) for p in ('../09_headlights', '../08_umbrella', '../07_quiet', '../06_pole_41')]; import shots as A; from engine.px import np; cam = A.Cam(150, 1.5)
    img = A.car(A.road(2., cam, light=A.beams(cam, [(0., 2.75, 1.)])), 0., 2.75, cam, on=1.); return words(img, 298, 'NO DRIVER', 'PART 3')

if __name__ == '__main__':
    for f, ep in ((part1, '01_never_wait_alone'), (part2, '02_now_there_are_two'), (part3, '03_stay'), (phone1, '04_never_hang_up'), (phone2, '05_hold_on'), (phone3, '06_pole_41'), (whistler1, '07_quiet'), (whistler2, '08_umbrella'), (whistler3, '09_headlights')): i = f(); assert i.shape == (H, W, 3); save(i, f'{D}/../{ep}/thumb.png', 4 if f in (phone2, phone3) else 8)
