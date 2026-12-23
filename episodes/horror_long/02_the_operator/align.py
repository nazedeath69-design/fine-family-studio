# Copies the recorded lines into voice/ and finds the word times (Whisper) -> voice/words.json. Run with /opt/cbx/bin/python after vo.py prep. Prints every line that sounds different from the script.
import json, re, os, shutil, subprocess, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('small.en', device='cpu', compute_type='int8', local_files_only=True, cpu_threads=2); L = json.load(open('lines.json')); P = json.load(open('voice/prep.json')); o = []
n = lambda t: re.findall(r"[a-z']+", t.lower().replace('-', ' '))
for i, (l, p) in enumerate(zip(L, P)):
    f = f'{i:02d}_{l["who"]}.wav'; shutil.copy(p['file'], 'voice/' + f)
    a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'voice/' + f, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout, np.float32)
    w = [[x.word.strip(), round(x.start, 2), round(x.end, 2)] for s in M.transcribe(a, beam_size=5, word_timestamps=True)[0] for x in s.words]; h = ' '.join(x[0] for x in w); t = l['text'].split()
    if n(h) != n(l['text']): print(f'{i} heard: {h}\n   script: {l["text"]}', flush=True)
    if len(w) != len(t):   # spelled differently: spread the script's words over the heard stretch, anchored on words both have
        a0, b0 = (w[0][1], w[-1][2]) if w else (0, p['dur']); w = [[x, round(a0 + (b0 - a0) * k / len(t), 2), round(a0 + (b0 - a0) * (k + 1) / len(t), 2)] for k, x in enumerate(t)]
    o.append(dict(file=f, dur=p['dur'], words=w))
json.dump(o, open('voice/words.tmp', 'w'), indent=0); os.replace('voice/words.tmp', 'voice/words.json')
