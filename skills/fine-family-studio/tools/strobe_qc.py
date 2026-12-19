"""strobe_qc.py VIDEO: comfort / flash-safety check (Master Fix Directory, comfort_and_strobe_qc).

WCAG 2.3.1 general-flash rule, simplified: a transition is a frame where at least 25 % of the picture changes relative
luminance by 10 % or more (linear light, against the previous frame); two opposing transitions are one flash.
More than 3 flashes inside any 1 s window fails. Prints every failing window and exits 1 on a fail.
"""
import subprocess, sys
import numpy as np

W, H, FPS = 160, 90, 30


def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-nostdin', '-i', path, '-vf', f'fps={FPS},scale={W}:{H}',
                          '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        y = np.frombuffer(b, np.uint8).astype(np.float32) / 255
        yield np.where(y <= .04045, y / 12.92, ((y + .055) / 1.055) ** 2.4)   # sRGB -> linear light
    p.wait()


def main(path):
    prev, sign, t = None, [], []
    for i, f in enumerate(frames(path)):
        if prev is not None:
            d = f - prev
            up, dn = (d >= .1).mean(), (d <= -.1).mean()
            s = 1 if up >= .25 else -1 if dn >= .25 else 0
            if s:
                sign.append(s); t.append(i / FPS)
        prev = f
    # a flash = a transition followed by an opposing one; count flashes per 1 s window
    fl = [t[k] for k in range(1, len(t)) if sign[k] == -sign[k - 1] and t[k] - t[k - 1] < .5]
    bad, last = 0, -9
    for k, a in enumerate(fl):
        n = sum(1 for b in fl[k:] if b - a < 1)
        if n > 3 and a - last >= 1:
            bad += 1; last = a
            print(f'FLASH {int(a // 60)}:{a % 60:05.2f}: {n} flashes in 1 s')
    print(f'strobe qc: {len(t)} big luminance transitions, {len(fl)} flashes, {bad} failing window(s)')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
