# The Shorts' pixel engine (../horror_shorts/engine/px.py) on a widescreen canvas: 480x270 art pixels shown x4 (1920x1080). Same materials, lamps and texture tools.
# from engine.wpx import *   gives every px.py name at W=480, H=270, plus lift() to bring the Shorts' tall art over.
import os, sys
_L = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SHORTS = os.path.join(_L, '..', 'horror_shorts')
_s = open(os.path.join(SHORTS, 'engine', 'px.py')).read(); assert _s.count('W, H, K, FPS = 270, 480, 4, 30') == 1
exec(compile(_s.replace('W, H, K, FPS = 270, 480, 4, 30', 'W, H, K, FPS = 480, 270, 4, 30').replace('os.path.dirname(os.path.abspath(__file__))', repr(os.path.join(SHORTS, 'engine'))), __file__, 'exec'))
def tall(name):   # a module of the Shorts (wren, wide, passenger, bus, counter, counter_wide, counter_close, newcomer, seat, marks). It draws on ITS OWN 270x480 canvas
    import importlib
    for p in (SHORTS, *(os.path.join(SHORTS, q) for q in ('cast', '01_never_wait_alone', '02_now_there_are_two'))):
        if p not in sys.path: sys.path.append(p)
    ours = {k: sys.modules.pop(k) for k in list(sys.modules) if k == 'engine' or k.startswith('engine.')}   # both folders have a package called engine
    keep = sys.path[:]; sys.path[:] = [SHORTS] + [p for p in keep if os.path.abspath(p) != os.path.abspath(_L)]
    for k, m in _TALL.items(): sys.modules[k] = m
    try: return importlib.import_module(name)
    finally:
        for k in list(sys.modules):
            if k == 'engine' or k.startswith('engine.'): _TALL[k] = sys.modules.pop(k)
        sys.modules.update(ours); sys.path[:] = keep
        if 'engine.px' in _TALL: sys.modules.setdefault('engine.px', _TALL['engine.px'])   # the Shorts' disk-cached layers are unpickled by this name, also after we return
_TALL = {}
STOP = (105, -112)   # lift offset that puts the Shorts' bus stop in the middle of our screen: roof ridge y 0, bench seat y 214, kerb y 251 (their GY 363)
def lift(L, dx=STOP[0], dy=STOP[1], keep=None):   # a tall Layer -> a new wide Layer, moved by whole pixels; keep = bool mask on the tall layer (default: everything painted)
    o = Layer(); h, w = L.m.shape; hh, ww = o.m.shape; dx, dy = int(dx), int(dy)
    ys = slice(max(0, dy), min(hh, h + dy)); xs = slice(max(0, dx), min(ww, w + dx)); yt = slice(ys.start - dy, ys.stop - dy); xt = slice(xs.start - dx, xs.stop - dx)
    k = L.m[yt, xt] > 0
    if keep is not None: k &= keep[yt, xt]
    for a in 'mse': getattr(o, a)[ys, xs][k] = getattr(L, a)[yt, xt][k]
    return o
def merge(*Ls):   # several wide Layers, or (Layer, dx, dy), flattened into one, back to front
    o = Layer()
    for q in Ls:
        L, dx, dy = q if isinstance(q, tuple) else (q, 0, 0); m = sh(L.m, dx, dy); k = m > 0
        o.m[k] = m[k]; o.s[k] = sh(L.s, dx, dy)[k]; o.e[k] = sh(L.e, dx, dy)[k]
    return o
def ease(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def flip(L): o = L.copy(); o.m, o.s, o.e = o.m[:, ::-1].copy(), o.s[:, ::-1].copy(), o.e[:, ::-1].copy(); return o   # mirror image
def dissolve(a, b, k): return np.where((BAYER < np.clip(k, 0, 1))[..., None], b, a)   # ordered-dither cross-fade of two finished pictures, k 0..1
if __name__ == '__main__':   # self-check: a Shorts character sits on our canvas
    w = tall('wren'); L = lift(w.seated('calm')); i = compose([(L, 0, 0, 1)]); assert i.shape == (270, 480, 3) and Layer is not type(w.seated('calm')) and (L.m > 0).sum() > 3000; tall('counter_wide'); print('ok')
