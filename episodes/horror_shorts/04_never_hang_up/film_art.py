# Pieces of the long film The Operator on our tall canvas. The film's own code draws them in its own process, on a canvas 480 wide and 480 HIGH (the film's is 270 high), so the box can be drawn bigger than the film ever needs it. Then we cut 270 columns out.
#   from film_art import art
#   B, F = art('pbox', 'outside_parts', 'now', 0, 1., 2.4, put=dict(FOOT=430, MID=240))     the box, 360 px high, standing on y 430 (B behind figures, F in front)
#   L = art('pbox', '_cardpin')                                                              film x 105..375 becomes our x 0..270; dx, dy move it (dx default -105)
# put = module constants set before drawing. Result: a Layer of our engine, or a tuple of Layers. Copies: paint on them freely. Functions that return a finished PICTURE do not work here: use the layer painters (usually named _something).
import sys, os, subprocess, pickle, hashlib
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LONG = os.path.join(D, '../../horror_long'); HOME = os.path.expanduser('~/.cache/ff_px480')   # its own cache: the film's cached layers have another height
CODE = r"""
import sys, os, types, pickle
sys.path[:0] = ['.', '..']; s = open('../engine/wpx.py').read(); a = "'W, H, K, FPS = 480, 270, 4, 30'"; assert s.count(a) == 1
import engine; m = types.ModuleType('engine.wpx'); m.__file__ = os.path.abspath('../engine/wpx.py'); sys.modules['engine.wpx'] = engine.wpx = m; exec(compile(s.replace(a, a.replace('270', '480')), m.__file__, 'exec'), m.__dict__)
mod, fn, args, k, put, t = pickle.loads(bytes.fromhex(sys.argv[1])); M = __import__(mod); [setattr(M, n, v) for n, v in put.items()]
r = getattr(M, fn)(*args, **k); r = r if type(r) in (tuple, list) else (r,); pickle.dump([(q.m, q.s, q.e) for q in r], open(t, 'wb'))
"""
def _draw(film, mod, fn, a, k, put):
    src = CODE + ''.join(open(f'{LONG}/{p}').read() for p in (f'{film}/{mod}.py', 'engine/wpx.py')) + repr((film, mod, fn, a, sorted(k.items()), sorted(put.items())))
    if fn in ('_me',) or 'wren' in mod: src += open(f'{D}/../cast/wren.py').read()
    f = f'{HOME}/a_' + hashlib.sha1(src.encode()).hexdigest()
    if not os.path.exists(f):
        os.makedirs(HOME, exist_ok=True); t = f'{f}.{os.getpid()}'
        subprocess.run([sys.executable, '-c', CODE, pickle.dumps((mod, fn, a, k, put, t)).hex()], cwd=f'{LONG}/{film}', env={**os.environ, 'HOME': HOME}, check=True); os.replace(t, f)
    return pickle.load(open(f, 'rb'))
_mem = {}
def art(mod, fn, *a, dx=-105, dy=0, film='02_the_operator', put={}, **k):
    from engine.px import Layer
    key = repr((mod, fn, a, dx, dy, film, sorted(put.items()), sorted(k.items())))
    if key not in _mem:
        o = []
        for m, s, e in _draw(film, mod, fn, a, k, put):
            L = Layer(); H_, W_ = L.m.shape; h, w = m.shape; y, x = slice(max(0, dy), min(H_, h + dy)), slice(max(0, dx), min(W_, w + dx)); yy, xx = slice(y.start - dy, y.stop - dy), slice(x.start - dx, x.stop - dx)
            L.m[y, x], L.s[y, x], L.e[y, x] = m[yy, xx], s[yy, xx], e[yy, xx]; o.append(L)
        _mem[key] = o
    o = [L.copy() for L in _mem[key]]; return tuple(o) if len(o) > 1 else o[0]
if __name__ == '__main__':   # python3 film_art.py out.png: what is there to use
    sys.path[:0] = [D] + [os.path.join(D, p) for p in ('..', '../cast')]
    from engine.px import *; g = Layer(); g.put(g.m == 0, 'fog2', .5); G = lambda *L: compose([(g, 0, 0, 1)] + [(q, 0, 0, 1) for q in L])
    P = dict(FOOT=430); fr = [G(*art('pbox', 'outside_parts', 'now', 0, 1., 2.4, put=P)), G(*art('pbox', 'outside_parts', 'now', 0, 1., 1.)), G(art('pbox', '_front')), G(art('pbox', '_board'), art('pbox', '_cardpin')), G(art('pbox', '_slot')), G(art('pbox', '_in_wall', 'now', 1), art('pbox', '_in_card', 'now', 1), art('pbox', '_in_phone', 'now')), G(art('pbox', '_lg_frame')), G(art('pbox', '_dark', 104))]
    Image.fromarray(np.hstack(fr)).save(sys.argv[1])
