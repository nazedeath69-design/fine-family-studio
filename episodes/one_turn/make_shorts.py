# Two vertical Shorts (1080x1920) cut from part1_full.mp4 that tease the full episode.
# Layout: blurred backdrop, the 16:9 film frame in the middle, hook title on top, captions under the picture,
# a 3 s end card that points to the channel. Captions come from part1_subtitles.srt, re-timed per segment.
# usage: python3 make_shorts.py   (writes shorts/short1.mp4, shorts/short2.mp4)
import os, re, subprocess
EP = os.path.dirname(os.path.abspath(__file__))
SRC, SRT = f'{EP}/part1_full.mp4', f'{EP}/part1_subtitles.srt'
CLICK = f'{EP}/../../skills/fine-family-studio/assets/sfx/w_click.wav'
END = 3.0
SHORTS = [
    dict(name='short1', tag='THE FINE FAMILY  ·  PART 1 OF 2', hook='HE HID THIS POWER\\NFOR 25 YEARS',
         end='WATCH PART 2', end2='FULL EPISODE ON THE CHANNEL',
         segs=[(7.8, 15.2), (185.8, 193.4), (269.3, 287.6), (300.8, 305.8), (319.0, 333.0)]),
    dict(name='short2', tag='THE FINE FAMILY  ·  PART 2 OF 2', hook='THE VILLAIN FOUND\\NHIS WEAKNESS',
         end='HOW DOES IT END?', end2='FULL EPISODE ON THE CHANNEL',
         segs=[(429.8, 460.8), (632.6, 647.5), (766.0, 774.5)]),
]

def ts(s):
    h, m, x = s.split(':'); return int(h) * 3600 + int(m) * 60 + float(x.replace(',', '.'))
def ass_t(t):
    t = max(0, t); return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
SUBS = []
for b in open(SRT, encoding='utf-8').read().strip().split('\n\n'):
    L = b.strip().split('\n')
    if len(L) >= 3 and '-->' in L[1]:
        a, z = L[1].split(' --> '); SUBS.append((ts(a), ts(z), ' '.join(L[2:])))

def build(sh):
    segs, total = sh['segs'], sum(b - a for a, b in sh['segs'])
    ev, off = [], 0.0
    for a, b in segs:
        for s0, s1, txt in SUBS:
            if s1 <= a or s0 >= b: continue
            assert s0 >= a - .05 and s1 <= b + .6, f'{sh["name"]}: line cut by the segment {a}-{b}: {txt}'
            ev.append((off + s0 - a, off + min(s1, b) - a, txt))
        off += b - a
    head = ('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n[V4+ Styles]\n'
            'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
            'Style: Hook,Inter Display,92,&H0060E0FF,&H0,&H00160C09,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,8,60,60,0,1\n'
            'Style: Tag,Inter Display,40,&H00E8E8E8,&H0,&H00160C09,&H0,-1,0,0,0,100,100,2,0,1,4,0,8,60,60,0,1\n'
            'Style: Cap,Inter Display,62,&H00FFFFFF,&H0,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,8,90,90,0,1\n'
            'Style: End,Inter Display,104,&H0060E0FF,&H0,&H00160C09,&H0,-1,0,0,0,100,100,0,0,1,8,3,5,60,60,0,1\n'
            'Style: End2,Inter Display,52,&H00FFFFFF,&H0,&H00160C09,&H0,-1,0,0,0,100,100,0,0,1,5,0,5,60,60,0,1\n\n'
            '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    T = total + END
    lines = [f'Dialogue: 0,{ass_t(0)},{ass_t(total)},Tag,,0,0,0,,{{\\pos(540,250)}}{sh["tag"]}',
             f'Dialogue: 0,{ass_t(0)},{ass_t(total)},Hook,,0,0,0,,{{\\pos(540,320)}}{sh["hook"]}']
    lines += [f'Dialogue: 0,{ass_t(a)},{ass_t(b)},Cap,,0,0,0,,{{\\pos(540,1270)}}{t}' for a, b, t in ev]
    lines += [f'Dialogue: 1,{ass_t(total)},{ass_t(T)},End,,0,0,0,,{{\\pos(540,800)\\fad(150,0)}}{sh["end"]}',
              f'Dialogue: 1,{ass_t(total + .25)},{ass_t(T)},End2,,0,0,0,,{{\\pos(540,930)\\fad(200,0)}}\u25B6  {sh["end2"]}']
    os.makedirs(f'{EP}/shorts', exist_ok=True)
    ass = f'{EP}/shorts/{sh["name"]}.ass'; open(ass, 'w', encoding='utf-8').write(head + '\n'.join(lines) + '\n')
    # one seeked input per segment (trimming one input n times buffers the whole film in memory), short audio fades at joins
    fc, n, ins = [], len(segs), []
    for i, (a, b) in enumerate(segs):
        d = b - a
        ins += ['-ss', f'{a}', '-t', f'{d}', '-i', SRC]
        fc.append(f'[{i}:v]setpts=PTS-STARTPTS[v{i}]')
        fc.append(f'[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st={d - 0.15:.3f}:d=0.15[a{i}]')
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[cv][ca]')
    fc.append(f'[cv]tpad=stop_mode=clone:stop_duration={END},split[c1][c2]')
    fc.append('[c1]scale=854:480,crop=270:480,boxblur=6:2,scale=1080:1920,eq=brightness=-0.22:saturation=1.2[bg]')
    fc.append('[c2]scale=1080:608:flags=neighbor[fg]')
    fc.append(f"[bg][fg]overlay=0:620,drawbox=x=0:y=0:w=1080:h=1920:color=black@0.55:t=fill:enable='gte(t,{total:.3f})',subtitles='{ass}'[v]")
    fc.append(f'[ca]apad=pad_dur={END}[cp];[{n}:a]adelay={int(total * 1000)}|{int(total * 1000)},volume=0.8[ck];[cp][ck]amix=inputs=2:duration=first:normalize=0[a]')
    out = f'{EP}/shorts/{sh["name"]}.mp4'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *ins, '-i', CLICK, '-filter_complex', ';'.join(fc),
                    '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    print(sh['name'], f'{T:.1f} s', len(ev), 'captions ->', out)

for sh in SHORTS: build(sh)
