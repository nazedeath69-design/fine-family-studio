# lines.json -> voice/NN.wav and voice/dur.json, spoken by Kokoro (Apache-2.0, free, local).  KOKORO=<folder with kokoro-v1.0.onnx and voices-v1.0.bin> python3 speak.py [2]
import json, os, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.path.dirname(os.path.abspath(__file__)); M = os.environ['KOKORO']; N = sys.argv[1] if len(sys.argv) > 1 else ''; os.makedirs(f'{D}/voice{N}', exist_ok=True); k = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin'); dur = []
for i, l in enumerate(json.load(open(f'{D}/lines{N}.json'))):
    w, sr = k.create(l['text'].replace('|', ' '), voice=l['voice'], speed=l['speed'], lang='en-us'); g = np.flatnonzero(np.abs(w) > .012); w = w[max(0, g[0] - sr // 50):g[-1] + sr // 12]; sf.write(f'{D}/voice{N}/{i:02d}.wav', w, sr); dur.append(round(len(w) / sr, 3))
json.dump(dur, open(f'{D}/voice{N}/dur.json', 'w')); print(dur, round(sum(dur), 1))
