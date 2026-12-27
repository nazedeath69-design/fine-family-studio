# Character voices, offline (never ElevenLabs). Engine FF_VO_ENGINE: 'cbx' (default) = Chatterbox (MIT) performs each line with
# human pacing and emotion, in a timbre taken from a Kokoro reference clip of the character (synthetic, so no real person is cloned
# and Pip stays synthetic); 'kokoro' = Kokoro TTS alone (Apache-2.0; backend of the characteristic-voice skill), faster, flatter.
# Not ElevenLabs. Each character has a fixed voice blend, pace and pitch (the Voice Bible below) so voices stay identical across episodes.
#   vo.py say <char> <emotion> "<text>" out.wav     one line
#   vo.py prep lines.json out.json                  [{who,text,emo,take?}] (take N: a different performance) -> [{file,dur}] (cached in $FF_VO_CACHE)
#   vo.py reel out.wav                              audition reel: every character's signature line
# Performance marks inside the text (characteristic-voice skill: fillers + emotion; real breaths, never synthesized):
#   [breath] [gasp] [sigh]   real CC0 breath recordings (assets/sfx/vo_*.wav)
#   ...                      a held pause (longer when sad/tender, shorter when excited)
#   —  (at a segment's end)  cut off mid-word: no pause, hard stop
#   fillers are plain words: hmm, ah, oh, uh, heh, ha, whew (2-4 per line at most, at natural pauses)
# Models: ~/.cache/kokoro/kokoro-v1.0.onnx + voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0)
# Runs under the kokoro-tts tool's Python (uv tool install kokoro-tts); re-executes itself there if needed.
import sys, os, json, re, hashlib, subprocess, tempfile
KPY = os.environ.get('KOKORO_PY', os.path.expanduser('~/.local/share/uv/tools/kokoro-tts/bin/python'))
try:
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
except ImportError:
    if os.path.exists(KPY) and not os.environ.get('_VO_REEXEC'):
        os.environ['_VO_REEXEC'] = '1'; os.execv(KPY, [KPY] + sys.argv)
    raise
KDIR = os.environ.get('KOKORO_DIR', os.path.expanduser('~/.cache/kokoro'))
CACHE = os.environ.get('FF_VO_CACHE', os.path.expanduser('~/.cache/ff_vo2'))
SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'sfx')
SR = 24000
# voice: Kokoro voice or blend "a:60,b:40"; sp: speed (>1 faster); st: pitch shift in semitones; fx: extra ffmpeg filter
BIBLE = {
 'ins': dict(name='Inspector Fine', voice='am_onyx:60,am_michael:40', sp=0.92, st=0,  fx=''),   # calm low baritone, dry
 'min': dict(name='Mina',           voice='af_heart',                 sp=1.00, st=0,  fx=''),   # warm, direct
 'pip': dict(name='Pip',            voice='am_puck:50,af_sky:50',     sp=1.06, st=4,  fx=''),   # synthetic kid: adult blend raised 4 st, not a child's recording
 'gra': dict(name='Gramps Otto',    voice='bm_daniel',                sp=0.93, st=-1, fx='lowpass=f=6500,vibrato=f=5:d=0.02'),  # aged, kind (lowpass BEFORE vibrato)
 'dot': dict(name='Dot',            voice='bf_emma',                  sp=1.06, st=0,  fx=''),   # even, clipped, precise
 'bri': dict(name='Brick',          voice='am_fenrir',                sp=0.92, st=-1, fx=''),   # deep, heavy, apologetic
 'vil': dict(name='Sovereign Krell',voice='bm_george:70,am_onyx:30',  sp=0.95, st=-2, fx='aecho=0.8:0.5:28|56:0.22|0.12,highpass=f=70,volume=6dB'),  # calm menace through a visor
 'nar': dict(name='Narrator',       voice='bf_isabella',              sp=0.96, st=0,  fx=''),   # warm storyteller, apart from the family
 'may': dict(name='Mayor',          voice='am_santa',                 sp=1.08, st=1,  fx=''),   # NPC: flustered
 'cle': dict(name='Clerk',          voice='am_echo',                  sp=1.04, st=1,  fx=''),   # NPC: rattled
 'gua': dict(name='Guard',          voice='am_eric',                  sp=1.00, st=-1, fx=''),   # NPC: by-the-book
 'che': dict(name='Chef',           voice='am_adam',                  sp=0.96, st=0,  fx=''),   # NPC: easy, warm
 'hor': dict(name='Horror teller',  voice='am_michael:70,am_liam:30',  sp=0.95, st=-.5, fx=''),  # horror Shorts: young man, tired, close to the mic
 'str': dict(name='The stranger',   voice='bm_george:60,am_onyx:40',  sp=0.86, st=-3, fx='lowpass=f=5200,aecho=0.8:0.4:40:0.12'),  # horror Shorts: too calm
 'tob': dict(name='Tobias Marsh',   voice='bm_george:60,am_onyx:40',  sp=0.93, st=-1.5, fx=''),  # the stranger as a man: same voice, warmer, no echo (horror long videos)
 'els': dict(name='Elsie',          voice='af_sky:60,af_bella:40',   sp=0.95, st=3,  fx=''),   # synthetic child of nine: adult blend raised, not a child's recording
 'edi': dict(name='Edith Crane',    voice='bf_alice:60,bf_lily:40',   sp=0.93, st=-2.5,fx=''),   # night operator, about 30: warm, calm, precise (horror long videos)
 'pel': dict(name='Mr Pell',        voice='bm_fable',                 sp=1.05, st=.5, fx=''),   # her supervisor: dry, in a hurry
 'old': dict(name='The old man',    voice='bm_lewis:60,bm_daniel:40', sp=0.90, st=-1.5, fx=''),  # The Whistler, film 1: about 70, warm, tired
 'wom': dict(name='The unseen woman',voice='bf_emma:50,af_kore:50',   sp=1.00, st=-1, fx=''),   # The Whistler, film 1: close to his ear, urgent
 'man': dict(name='A man in the sack',voice='am_eric:50,am_echo:50',  sp=0.95, st=-1, fx=''),   # The Whistler, film 1: stolen voice
 'boy': dict(name='A boy in the sack',voice='af_sky:50,am_puck:50',   sp=0.95, st=3.5, fx=''),  # synthetic child: adult blend raised, not a child's recording
 'gir': dict(name='The girl with the phone',voice='af_nova:60,af_kore:40', sp=1.02, st=1.5, fx=''),  # about 16: dry, awake
 'ygr': dict(name='Young Gramps',   voice='bm_lewis:50,bm_fable:50',  sp=0.92, st=0,  fx='lowpass=f=5000,aecho=0.8:0.6:60:0.15'),  # memory-soft
}
BIBLE['krl'] = BIBLE['vil']
# emotion -> speed mult, semitones, gain dB, pause mult, tremble depth (0 none), breath before the line
ENGINE = os.environ.get('FF_VO_ENGINE', 'cbx')
CBX_PY = os.environ.get('CBX_PY', '/opt/cbx/bin/python')
# Chatterbox: emotion -> exaggeration (expressiveness), cfg weight (lower = slower, steadier pacing when exaggeration is high)
CBX = {'neutral':(.5,.5), 'happy':(.6,.5), 'excited':(1.0,.3), 'sad':(.6,.4), 'crying':(1.1,.25), 'angry':(1.05,.3), 'cold':(.35,.5),
       'scared':(1.05,.3), 'surprised':(.95,.35), 'tender':(.5,.4), 'determined':(.6,.45), 'quiet':(.4,.4), 'shout':(1.2,.25),
       'amused':(.55,.45), 'tired':(.45,.4)}   # intense emotions pushed harder (director: "just the intense ones")
# Chatterbox performance layer per emotion: (semitones, tremble Hz, tremble depth, tempo, extra ffmpeg filter)
CBXFX = {'excited':(.6,0,0,1.04,'treble=g=2'), 'crying':(-.3,5.5,.05,.94,''),
         'angry':(-.4,0,0,1.0,'acompressor=threshold=-22dB:ratio=4:attack=3:release=60,treble=g=3'), 'scared':(.7,7,.04,1.05,''),
         'surprised':(.5,0,0,1.0,''), 'shout':(.3,0,0,1.0,'acompressor=threshold=-22dB:ratio=4:attack=3:release=60,treble=g=3')}
REFTXT = "Well, it's been a long day. I walked down to the square, the rain had stopped, and the whole town was quiet. Hmm. Funny how that happens."
_W = None
def cbx(text, ref, ex, cfg, seed):
    global _W
    if _W is None:
        _W = subprocess.Popen([CBX_PY, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cbx_worker.py')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        json.loads(_W.stdout.readline())
    out = tempfile.mktemp(suffix='.wav'); n = len(words(text))
    # take check: Whisper must hear the scripted words, else a new seed; a 1-2 word line that still flubs after 4 takes
    # is said twice ("Alone! Alone!": the model needs context for a lone word) and only the first saying is kept
    for k in range(8 if n <= 2 else 4):
        twice = n <= 2 and k >= 4; t = f'{text} {text}' if twice else text
        _W.stdin.write(json.dumps(dict(text=t, ref=ref, ex=ex, cfg=cfg, seed=seed + k, out=out, check=1)) + '\n'); _W.stdin.flush()
        r = json.loads(_W.stdout.readline()); h, ws = r['heard'], r['words']; a, sr = sf.read(out)
        hw = words(h); want = words(t)
        miss = len(set(enumerate(want)) ^ set(enumerate(hw)))
        if ws:  # cut stray sounds before the first and after the last scripted word ("um", yells); a skipped lead filler is kept
            e = ws[n - 1][2] if twice and len(ws) >= n else ws[-1][2]
            s0 = ws[0][1] - .1 if hw[:1] == want[:1] and ws[0][1] > .25 else 0
            a = a[int(max(0, s0) * sr):int((e + .18) * sr)]
        if k == 0 or miss < best[0]: best = (miss, a)
        if miss == 0: break
        print(f'  retake {k + 1}: heard "{h}" for "{t}"', file=sys.stderr)
    a = best[1]; os.remove(out)
    return np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a) if sr != SR else a
NUM = dict(zip('0 1 2 3 4 5 6 7 8 9 10 11 12 20 25 30 40 41 42 100'.split(), 'zero one two three four five six seven eight nine ten eleven twelve twenty twentyfive thirty forty fortyone fortytwo hundred'.split()))
def words(t):  # words as Whisper may spell them: digits -> words, hm/hmm/mm/mmm -> one filler, hyphenated numbers joined
    t = re.sub(r'(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)[- ](one|two|three|four|five|six|seven|eight|nine)', r'\1\2', t.lower())
    t = re.sub(r'\b(a|one) (hundred|100)\b', 'hundred', re.sub(r'(\d),(\d{3})', r'\1\2', t))
    w = [NUM.get(x, x) for x in re.findall(r"[a-z0-9']+", t.replace('-', ' '))]
    return ['hm' if re.fullmatch(r'h?m+|hm+', x) else x for x in w]
for _n, _w in {13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen', 18: 'eighteen', 19: 'nineteen', 50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty', 90: 'ninety'}.items(): NUM[str(_n)] = _w
for _t in (20, 30, 40, 50, 60, 70, 80, 90):
    for _u in range(1, 10): NUM[f'{_t + _u}'] = NUM[str(_t)] + NUM[str(_u)]
NUM |= {f'{n}th': w + 'th' for n, w in NUM.items() if n.isdigit() and 13 <= int(n) <= 19}
assert words('Hmm, 41 and Mm. forty-one') == ['hm', 'fortyone', 'and', 'hm', 'fortyone']
def ref(who):  # the character's timbre: a neutral Kokoro read in its Voice Bible voice (pitch included)
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(json.dumps([REFTXT, BIBLE[who]], sort_keys=True).encode()).hexdigest()[:10]
    fn = os.path.join(CACHE, f'ref_{who}_{key}.wav')
    if not os.path.exists(fn): say(who, 'neutral', REFTXT, fn, engine='kokoro')
    return fn
EMO = {'neutral':(1,0,0,1,0,''), 'happy':(1.05,.5,1,.9,0,''), 'excited':(1.04,1.2,2,.7,0,''), 'sad':(.92,-.6,-3,1.4,.02,'breath'),
       'crying':(.9,.3,-2,1.5,.045,'breath'), 'angry':(1.04,.3,3,.7,0,''), 'cold':(.97,-.4,0,1.2,0,''), 'scared':(1.12,1,-1,.6,.03,''),
       'surprised':(1.04,1,1,.8,0,''), 'tender':(.94,0,-3,1.3,0,''), 'determined':(.96,-.3,1,1.1,0,'breath'),
       'quiet':(.92,-.2,-5,1.4,0,''), 'shout':(1.06,1,4,.6,0,'breath'), 'amused':(1.0,.4,0,1,0,''), 'tired':(.92,-.6,-3,1.4,0,'sigh')}
# R8: no automatic gasp on scared/surprised lines: the same recording on every such line repeated audibly; write [gasp] where a line needs one
_K = None
def kok():
    global _K
    if _K is None: _K = Kokoro(os.path.join(KDIR, 'kokoro-v1.0.onnx'), os.path.join(KDIR, 'voices-v1.0.bin'))
    return _K
def style(v):
    parts = [p.split(':') for p in v.split(',')]
    if len(parts) == 1: return parts[0][0]
    w = np.array([float(p[1]) for p in parts], np.float32); w /= w.sum()
    return sum(wi * kok().get_voice_style(p[0]) for wi, p in zip(w, parts)).astype(np.float32)
def breath(kind):
    x, sr = sf.read(os.path.join(SFX, f'vo_{kind}.wav'))
    return np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x)   # to 24 kHz
def segments(text):
    # -> list of ('say', text, cut) | ('pause',) | ('br', kind)
    out = []
    for tok in re.split(r'(\[(?:breath|gasp|sigh)\]|\.\.\.|…)', text):
        tok = tok.strip()
        if not tok: continue
        if tok in ('...', '…'): out.append(('pause',))
        elif tok.startswith('['): out.append(('br', tok[1:-1]))
        else: out.append(('say', tok.rstrip('—-').strip() or tok, tok.endswith(('—', '-'))))
    return out
def say(who, emo, text, out, engine=None, take=0):  # take: another performance of the same line (new seeds)
    engine = engine or ENGINE
    b = BIBLE[who]; m, st2, gain, pm, trem, pre = EMO.get(emo, EMO['neutral'])
    sty = style(b['voice']) if engine == 'kokoro' else None; x = []
    if engine == 'cbx': rf = ref(who); ex, cfg = CBX.get(emo, CBX['neutral'])
    if pre and not text.lstrip().startswith('['): x += [breath(pre), np.zeros(int(.06 * SR))]
    for s in segments(text):
        if s[0] == 'pause': x.append(np.zeros(int(.26 * pm * SR)))
        elif s[0] == 'br': x += [breath(s[1]), np.zeros(int(.05 * SR))]
        else:
            t = s[1] if s[1][-1] in '.!?,' or s[2] else s[1] + '.'
            if engine == 'cbx':
                a = cbx(t, rf, ex, cfg, int(hashlib.sha1((who + emo + t).encode()).hexdigest()[:8], 16) + 1000 * take)
            else: a, _ = kok().create(t, voice=sty, speed=max(.86, b['sp'] * m), lang='en-us')
            nz = np.nonzero(np.abs(a) > .01 * np.abs(a).max())[0]   # trim Kokoro's own lead/tail air, keep 25 ms
            a = a[max(0, nz[0] - 600):nz[-1] + 600]
            if s[2] and len(a) > SR * .2:   # cut off: drop the tail and stop hard
                a = a[:-int(.12 * SR)].copy(); a[-int(.015 * SR):] *= np.linspace(1, 0, int(.015 * SR))
            if t.endswith('!'): a = a * 10 ** (1.5 / 20)
            x += [a, np.zeros(int((.02 if s[2] else .09 * pm) * SR))]
    y = np.concatenate([np.zeros(int(.08 * SR))] + x)   # lead pad; the first 50 ms is trimmed after the limiter (start-up click)
    raw = tempfile.mktemp(suffix='.wav'); sf.write(raw, y, SR, subtype='FLOAT')
    st = (b['st'] + st2) if engine == 'kokoro' else 0; f = ['aformat=sample_fmts=fltp', 'volume=-6dB']   # float + headroom
    if st: f.append(f'rubberband=pitch={2 ** (st / 12):.4f}')
    if b['fx']: f.append(b['fx'])
    if trem and engine == 'kokoro': f.append(f'vibrato=f=6.5:d={trem}')
    if engine == 'cbx' and emo in CBXFX:   # the take's own emotion, pushed further: pitch, tremble (fear, tears), pace, edge
        cst, vf, vd, tp, xf = CBXFX[emo]
        if cst: f.append(f'rubberband=pitch={2 ** (cst / 12):.4f}')
        if vd: f.append(f'vibrato=f={vf}:d={vd}')
        if tp != 1: f.append(f'atempo={tp}')
        if xf: f.append(xf)
    f += [f'volume={gain + 6}dB', 'alimiter=limit=0.7:level=0:attack=2:release=40', 'atrim=start=0.05', 'asetpts=N/SR/TB', 'afade=t=in:d=0.01', 'areverse,afade=t=in:d=0.04,areverse']
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', ','.join(f), '-ac', '1', '-ar', '48000', out], check=True)
    os.remove(raw)
    return sf.info(out).duration
def cached(who, emo, text, take=0):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(json.dumps([who, emo, text, BIBLE[who], EMO.get(emo), 2] + ([ENGINE, CBX.get(emo)] + ([CBXFX[emo]] if emo in CBXFX else []) + ['chk2'] if ENGINE != 'kokoro' else []) + ([take] if take else []), sort_keys=True).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, f'{who}_{key}.wav')
    return (fn, sf.info(fn).duration) if os.path.exists(fn) else (fn, say(who, emo, text, fn, take=take))
REEL = [('nar','neutral','Every family has a secret... This one fits in a pocket.'),
        ('ins','quiet','[breath] One turn... is all I need.'),
        ('ins','tender','Hey. Hey... The job is to come home. Every day. That\'s the whole job.'),
        ('min','angry','We were already a target. We\'re your family... That\'s what a target is.'),
        ('pip','excited','Oh! A case! A real case!'),
        ('gra','tender','Hmm. That watch was never meant to make you strong, son... It was meant to keep you standing.'),
        ('dot','determined','Two seconds. Brick... make him need them.'),
        ('bri','shout','Everybody out! Out! Oh— sorry! Sorry!'),
        ('krl','cold','Hm. Interesting... An anomaly.'),
        ('krl','cold','Citizens. Do not be afraid... I have come to save you.'),
        ('may','scared','Stop! Stop! The town hall is yours. Just... stop.')]
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'say': print(round(say(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]), 3))
    elif cmd == 'prep':
        out = []
        for q in json.load(open(sys.argv[2])):
            fn, d = cached(q['who'], q.get('emo', 'neutral'), q['text'], q.get('take', 0)); out.append({'file': fn, 'dur': round(d, 3)})
        json.dump(out, open(sys.argv[3], 'w'))
    elif cmd == 'reel':
        parts = []
        for who, emo, text in REEL:
            fn, d = cached(who, emo, text); parts.append(fn); print(f'{BIBLE[who]["name"]:16s} {emo:10s} {d:5.2f}s  {text}')
        lst = tempfile.mktemp(suffix='.txt'); gap = tempfile.mktemp(suffix='.wav')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', '0.7', gap], check=True)
        open(lst, 'w').write(''.join(f"file '{p}'\nfile '{gap}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'loudnorm=I=-16:TP=-2', '-ar', '48000', sys.argv[2]], check=True)
