#!/usr/bin/env python3
"""Review video for an audio draft with no picture yet: the current shot (from the Shot List) at the top,
each spoken line as a subtitle, each cue's label while it plays below, [MEME]/[ANIME] cues highlighted, and a running clock.

usage: cue_review.py shotlist.md cues.json audio.wav out.mp4
"""
import json, os, re, subprocess, sys

shotlist, cues, audio, out = sys.argv[1:5]
cfg = json.load(open(cues)); L = cfg['length']

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def esc(s): return s.replace('{', '(').replace('}', ')').replace('\n', ' ')

# shots: | Sc | Shot | Start | Dur | Camera | ... | Action | ... rows of the main table
shots = []
for line in open(shotlist):
    c = [x.strip() for x in line.split('|')]
    if len(c) > 12 and re.match(r'^\d+:\d\d$', c[3] or ''):
        m, s = c[3].split(':'); shots.append((int(m) * 60 + int(s), c[1], c[2], c[5], c[12]))
shots.sort()
ev = []
for i, (t, sc, sh, cam, act) in enumerate(shots):
    e = shots[i + 1][0] if i + 1 < len(shots) else L
    ev.append(f"Dialogue: 0,{ts(t)},{ts(e)},Shot,,0,0,0,,Sc {sc}  |  {sh}  |  {esc(cam)}\\N{{\\fs26\\c&HBBBBBB&}}{esc(act)[:110]}")
# cue labels: beds show for their length (max 8 s), one-shots for 2.5 s; stacked by layer
row = {'MUS': 0, 'AMB': 1, 'SFX': 2, 'MEME': 3, 'ANIME': 3}
col = {'MUS': '&H88DDFF&', 'AMB': '&HAAFFAA&', 'SFX': '&HFFFFFF&', 'MEME': '&H00CCFF&', 'ANIME': '&HFF66FF&'}
for c in cfg['cues']:
    if c.get('mute'): continue
    if c['layer'] == 'DLG':  # the spoken line, as a subtitle under the shot row, for as long as it plays
        f = os.path.join(os.path.dirname(os.path.abspath(cues)), c['snd'])
        n = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 3)
        ev.append(f"Dialogue: 5,{ts(c['t'])},{ts(c['t'] + n)},Dlg,,0,0,0,,{esc(c['desc'])}"); continue
    d = min(c.get('d') or 2.5, 8 if c['layer'] in ('MUS', 'AMB') else 2.5)
    flag = f"[{c['layer']}] " if c['layer'] in ('MEME', 'ANIME') else f"{c['layer']}  "
    ev.append(f"Dialogue: {row[c['layer']] + 1},{ts(c['t'])},{ts(c['t'] + d)},Cue{row[c['layer']]},,0,0,0,,{{\\c{col[c['layer']]}}}{flag}{esc(c['desc'])}")
styles = ['Style: Dlg,DejaVu Sans,36,&H66FFFF&,&H000000&,&H000000&,&H000000&,1,0,0,0,100,100,0,0,1,2,0,8,80,80,190,1',
          'Style: Shot,DejaVu Sans,34,&HFFFFFF&,&H000000&,&H000000&,&H000000&,1,0,0,0,100,100,0,0,1,2,0,8,40,40,40,1']
for r in range(4):
    styles.append(f'Style: Cue{r},DejaVu Sans,30,&HFFFFFF&,&H000000&,&H000000&,&H000000&,0,0,0,0,100,100,0,0,1,2,0,1,60,40,{330 - r * 60},1')
ass = out + '.ass'
open(ass, 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\n\n[V4+ Styles]\n'
                     'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
                     + '\n'.join(styles) + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(ev) + '\n')
vf = (f"ass={ass},drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf:text='%{{pts\\:hms}}':x=w-tw-30:y=h-50:fontsize=28:fontcolor=white@0.8,"
      "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='DLG (yellow)  MUS  AMB  SFX  [MEME]  [ANIME]   (audio mix, pass B - with voice-over)':x=60:y=h-50:fontsize=22:fontcolor=gray")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x15171f:s=1280x720:r=10:d={L}', '-i', audio,
                '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
print('wrote', out, len(ev), 'events')
