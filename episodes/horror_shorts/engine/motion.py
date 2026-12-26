# Every n-th frame of one shot side by side, big enough to judge knees, feet and hands. In the episode's folder:  python3 ../engine/motion.py out.png dash 0 1.4 2   (shot, from s, to s, every n-th frame)
import sys; sys.path.insert(0, '.'); import make as M, numpy as np
from PIL import Image
from multiprocessing import Pool
def f(i): return M.frame(i)[150:352]
if __name__ == '__main__':
    n, a, b, k = sys.argv[2], *map(float, sys.argv[3:6]); s = round(M.S[n] * 30)
    with Pool(4) as p: o = p.map(f, range(s + round(a * 30), s + round(min(b, M.LEN[n]) * 30), int(k)), 1)
    o += [o[0] * 0] * (-len(o) % 8); Image.fromarray(np.vstack([np.hstack(o[i:i + 8]) for i in range(0, len(o), 8)])).save(sys.argv[1])
