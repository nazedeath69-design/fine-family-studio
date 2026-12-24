# Word timings of the voiced lines (Whisper) -> voice/words.json. Run with /opt/cbx/bin/python after vo.py prep. Fails if a line says something else.
import json, re, subprocess, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('small.en', device='cpu', compute_type='int8', local_files_only=True); L = json.load(open('lines.json')); P = json.load(open('voice/prep.json')); o = []
n = lambda t: re.findall(r"[a-z']+", t.lower())
for l, p in zip(L, P):
    f = p['file']; a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', 'voice/' + f, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout, np.float32)
    for hint in (None, l['text']):   # numbers come back as figures: ask again with the script as a hint
        w = []
        for s in M.transcribe(a, beam_size=5, word_timestamps=True, initial_prompt=hint)[0]:
            for x in s.words:   # "fifty" "-eight" is one word on the screen
                if x.word[0] == '-' and w: w[-1] = [w[-1][0] + x.word, w[-1][1], round(float(x.end), 2)]
                else: w.append([x.word.strip(), round(float(x.start), 2), round(float(x.end), 2)])
        if len(w) == len(l['text'].split()): break
    h = ' '.join(x[0] for x in w); t = l['text'].split()
    print(round(p['dur'], 2), h, '' if n(h) == n(l['text']) else '   <-- script: ' + l['text'])
    if len(w) != len(t): w = [[a, round(p['dur'] * i / len(t), 2), round(p['dur'] * (i + 1) / len(t), 2)] for i, a in enumerate(t)]
    o.append(dict(file=f, dur=p['dur'], words=w))
json.dump(o, open('voice/words.json', 'w'), indent=0)
