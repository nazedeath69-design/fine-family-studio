# Thumbnails of the Shorts, 2160x3840 (the size YouTube asks for), painted with the videos' own sprites.   python3 thumbs.py -> thumb.png in each episode folder
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, p) for p in ('..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two', '../03_stay', '../04_never_hang_up')]
import counter, wren, passenger, counter_close, wide, door, face
from engine.px import *
from engine.short import mark

def words(img, y, text, tag):   # big line with a thick dark edge, the part on a red plate under it; all inside rows 71-409, the part left when YouTube crops the picture to 4:5
    im = Image.fromarray(img); d = ImageDraw.Draw(im); d.fontmode = '1'; f = next(f for s in (48, 40, 32) if d.textlength(text, f := fnt(s, True)) < W - 16)
    x = round((W - d.textlength(text, f)) / 2); d.text((x, y), text, font=f, fill=(255, 236, 184), stroke_width=4, stroke_fill=(5, 8, 14)); g = fnt(24, True); w = round(d.textlength(tag, g)); x = (W - w) // 2; y += 50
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

if __name__ == '__main__':
    for f, ep in ((part1, '01_never_wait_alone'), (part2, '02_now_there_are_two'), (part3, '03_stay'), (phone1, '04_never_hang_up')): i = f(); assert i.shape == (H, W, 3); save(i, f'{D}/../{ep}/thumb.png', 8)
