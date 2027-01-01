"""python pick_xi.py: one ElevenLabs take per line -> voice<section>/NN.wav, dur.json, word.json. Every take is heard by Whisper first; of two takes the one with the right words wins, and what is not word for word is printed"""
import glob, json, os, re, sys, difflib, librosa, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)); W = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3)
plain = lambda s: re.sub(r"[^a-z0-9' ]", ' ', re.sub(r'\[.*?\]', ' ', s).lower()).split()
for n in sys.argv[1:] or ['', '2', '3', '3b', '4', '5', '6', '7', '8']:
    L = json.load(open(f'{D}/lines{n}.json')); du, on_ = [], []; os.makedirs(f'{D}/voice{n}', exist_ok=True)
    for i, l in enumerate(L):
        R = []
        for f in sorted(glob.glob(f"{D}/voice_xi/{n or '1'}_{i:02d}_*.mp3")):
            w, _ = librosa.load(f, sr=48000); t = ' '.join(s.text for s in W.transcribe(librosa.resample(w, orig_sr=48000, target_sr=16000), condition_on_previous_text=False)[0]); R.append((difflib.SequenceMatcher(None, plain(l['xi']), plain(t)).ratio(), f, w, t))
        if not R: sys.exit(f'no take for section {n or 1}, line {i}')
        r, f, w, t = max(R, key=lambda x: x[0]); _, (a, b) = librosa.effects.trim(w, top_db=38); w = w[max(0, a - 960):b + 3400]
        iv = librosa.effects.split(w, top_db=26, frame_length=1440, hop_length=480); g, k = max([(b[0] - a[1], j) for j, (a, b) in enumerate(zip(iv, iv[1:]))] or [(0, -1)]); on = iv[k + 1][0]; cut = int(g - l.get('pause', .8) * 48000)
        if cut > 960: m = (iv[k][1] + iv[k + 1][0] - cut) // 2; x = np.linspace(0, 1, 480); w = np.concatenate([w[:m - 480], w[m - 480:m] * (1 - x) + w[m + cut - 480:m + cut] * x, w[m + cut:]]); on -= cut   # a long silence inside a line becomes shorter
        sf.write(f'{D}/voice{n}/{i:02d}.wav', w / np.abs(w).max() * .9, 48000, subtype='PCM_16'); du.append(round(len(w) / 48000, 3)); on_.append(round(on / 48000, 3)); print(n or 1, i, du[-1], f'{r:.2f}', '' if r > .99 else f"WANTED {' '.join(plain(l['xi']))} | HEARD {t}", flush=True)
    json.dump(du, open(f'{D}/voice{n}/dur.json', 'w')); json.dump(on_, open(f'{D}/voice{n}/word.json', 'w'))
