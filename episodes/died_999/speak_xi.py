"""python3 speak_xi.py FOLDER: looks through the saved answers of the ElevenLabs connector in FOLDER, fetches every finished take into voice_xi/SECTION_LINE_id.mp3 and says what is still missing (two per line)"""
import glob, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); O = f'{D}/voice_xi'; os.makedirs(O, exist_ok=True)
L = {l['xi']: (n or '1', i, l['who']) for n in ('', '2', '3', '3b', '4', '5', '6', '7', '8') for i, l in enumerate(json.load(open(f'{D}/lines{n}.json')))}
def find(x):   # the answers lie inside other JSON, sometimes as text
    if isinstance(x, str) and '"generation_links"' in x:
        try: yield from find(json.loads(x))
        except ValueError: pass
    elif isinstance(x, dict): yield from [x] if 'generation_links' in x else (z for v in x.values() for z in find(v))
    elif isinstance(x, list): yield from (z for v in x for z in find(v))
for f in glob.glob(sys.argv[1] + '/**/*', recursive=True):
    if not f.endswith(('.jsonl', '.txt')): continue
    for line in open(f, errors='ignore'):
        if 'generation_links' not in line: continue
        try: A = list(find(json.loads(line)))
        except ValueError: continue
        for a in A:
            U = {g['generation_id']: g['fallback_download_url'] for g in a['generation_links']}
            for g in a.get('generations', []):
                if g['status'] != 'completed' or g['id'] not in U or g['prompt'] not in L: continue
                n, i, _ = L[g['prompt']]; o = f'{O}/{n}_{i:02d}_{g["id"]}.mp3'
                if not os.path.exists(o) and subprocess.run(['curl', '-sf', '-o', o + '.part', U[g['id']]]).returncode == 0: os.replace(o + '.part', o)
n_ = {t: len(glob.glob(f'{O}/{n}_{i:02d}_*.mp3')) for t, (n, i, w) in L.items()}
print(sum(n_.values()), 'takes here'); [print('missing', 2 - k, L[t], t) for t, k in n_.items() if k < 2]
