# Characters of the long films on our tall canvas. The film's own code draws them in its own process (its engine is 480x270 and shares module names with ours); we only move the finished layers over.
#   from film_art import art;  L = art('people', 'elsie', 'stand')                     at the bus stop: lands where it stands in the film (kerb y 363)
#   art('people', 'elsie_bust', 'hope', dx=-105, dy=60)   art('tobias', 'bust_parts', 'sad', 'long')   -> a Layer, or a tuple of Layers when the film gives several. Copies: paint on them freely.
import sys, os, subprocess, pickle, hashlib
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LONG = os.path.join(D, '../../horror_long'); STOP = (-105, 112)
def _draw(film, mod, fn, a, k):
    src = ''.join(open(f'{LONG}/{p}').read() for p in (f'{film}/{mod}.py', 'engine/wpx.py')) + repr((film, mod, fn, a, sorted(k.items()))) + open(f'{D}/../cast/wren.py').read()
    f = os.path.expanduser('~/.cache/ff_px/film_') + hashlib.sha1(src.encode()).hexdigest()
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True); t = f'{f}.{os.getpid()}'
        code = "import sys, pickle; sys.path.insert(0, '.'); mod, fn, a, k, t = pickle.loads(bytes.fromhex(sys.argv[1])); r = getattr(__import__(mod), fn)(*a, **k); r = r if isinstance(r, tuple) else [r]; pickle.dump((type(r) is tuple, [(q.m, q.s, q.e) for q in r]), open(t, 'wb'))"
        subprocess.run([sys.executable, '-c', code, pickle.dumps((mod, fn, a, k, t)).hex()], cwd=f'{LONG}/{film}', check=True); os.replace(t, f)
    return pickle.load(open(f, 'rb'))
def art(mod, fn, *a, dx=STOP[0], dy=STOP[1], film='01_the_passenger', **k):
    from engine.px import Layer
    many, q = _draw(film, mod, fn, a, k); o = []
    for m, s, e in q:
        L = Layer(); H_, W_ = L.m.shape; h, w = m.shape; y, x = slice(max(0, dy), min(H_, h + dy)), slice(max(0, dx), min(W_, w + dx)); yy, xx = slice(y.start - dy, y.stop - dy), slice(x.start - dx, x.stop - dx)
        L.m[y, x], L.s[y, x], L.e[y, x] = m[yy, xx], s[yy, xx], e[yy, xx]; o.append(L)
    return tuple(o) if many else o[0]
if __name__ == '__main__':   # sheet of what stands at the bus stop: python3 film_art.py out.png
    sys.path[:0] = [D, f'{D}/..', f'{D}/../cast', f'{D}/../01_never_wait_alone', f'{D}/../02_now_there_are_two']
    from engine.px import *; import wide; P = wide.parts(); g = np.full((H, W, 3), 30, np.uint8); fr = []
    big = lambda *q, **k: compose([(L, 0, 0, 1.) for L in (lambda r: r if type(r) is tuple else (r,))(art(*q, dx=-105, dy=80, **k))])
    for q in (('people', 'elsie', 'wave'), ('people', 'elsie', 'seated'), ('tobias', 'seated', 'still', 'long'), ('tobias', 'standing', 'stand', 'long')):
        fr.append(compose([(P[n], 0, 0, .9) for n in ('shelter', 'bench', 'ground', 'pole')] + [(art(*q), 0, 0, 1.)]))
    fr += [big('people', 'elsie_bust', 'hope'), big('tobias', 'bust_parts', 'sad', 'long'), big('tobias', 'bust_parts', 'calm', 'coat'), big('bus_in', 'free_seat', 1., 'now') if 0 else g]
    Image.fromarray(np.hstack(fr)).save(sys.argv[1])
