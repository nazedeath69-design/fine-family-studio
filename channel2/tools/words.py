# Word timings for captions: Whisper (faster-whisper small.en) on each recorded line.
#   /opt/cbx/bin/python words.py voice.json words.json   -> [[[word, start, end], ...] per line]
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
out = []
for v in json.load(open(sys.argv[1])):
    seg = m.transcribe(v['file'], word_timestamps=True)[0]
    out.append([[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in seg for w in (s.words or [])])
    print(v['file'].rsplit('/', 1)[-1], [w[0] for w in out[-1]])
json.dump(out, open(sys.argv[2], 'w'))
