#!/usr/bin/env python3
"""make_srt.py cues.json out.srt: one subtitle per dialogue line (DLG cues), timed to the voice file, wrapped at 42 characters, two lines max."""
import json, os, subprocess, sys, textwrap
cues_path, out = sys.argv[1], sys.argv[2]
root = os.path.dirname(os.path.abspath(cues_path))
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
ts = lambda t: '%02d:%02d:%02d,%03d' % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)
L = sorted((c for c in json.load(open(cues_path))['cues'] if c['layer'] == 'DLG' and not c.get('mute')), key=lambda c: c['t'])
rows = []
for i, c in enumerate(L):
    who, text = c['desc'].split(': ', 1)
    a = c['t']; b = a + dur(os.path.join(root, c['snd'])) + .3
    b = max(b, a + 1.0)                                    # at least a second on screen
    if i + 1 < len(L): b = min(b, L[i + 1]['t'] - .05)   # but never overlap the next line
    lines = textwrap.wrap(text, 42)
    if len(lines) > 2: lines = textwrap.wrap(text, (len(text) + 1) // 2 + 1)
    rows.append((a, b, '\n'.join(lines)))
assert all(r[0] < r[1] for r in rows) and all(rows[i][1] <= rows[i + 1][0] for i in range(len(rows) - 1)), 'overlap'
open(out, 'w').write(''.join(f'{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n\n' for i, (a, b, t) in enumerate(rows)))
print(len(rows), 'subtitles ->', out)
