# Character voices with Piper TTS (offline, free; voice set en_US-libritts_r-medium, dataset LibriTTS-R, CC BY 4.0).
# Not ElevenLabs. Each character has a fixed speaker, pace and pitch (the Voice Bible below) so voices stay identical across episodes.
#   python3 vo.py say <char> <emotion> "<text>" out.wav     one line
#   python3 vo.py prep lines.json out.json                  [{who,text,emo}] -> [{file,dur}] (cached in $FF_VO_CACHE)
#   python3 vo.py reel out.wav                               audition reel: every character's signature line
# Model: $PIPER_MODEL or ~/.cache/piper/en_US-libritts_r-medium.onnx
#   (download: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/libritts_r/medium)
import sys, os, json, wave, hashlib, subprocess, tempfile
MODEL = os.environ.get('PIPER_MODEL', os.path.expanduser('~/.cache/piper/en_US-libritts_r-medium.onnx'))
CACHE = os.environ.get('FF_VO_CACHE', os.path.expanduser('~/.cache/ff_vo'))
# speaker: libritts_r speaker index; ls: pace (length_scale, >1 slower); st: pitch shift in semitones; fx: extra ffmpeg filter
BIBLE = {
 'ins': dict(name='Inspector Fine', speaker=90,  ls=1.10, st=0,   fx=''),                    # calm dry baritone (106 Hz, dark)
 'min': dict(name='Mina',           speaker=864, ls=0.95, st=0,   fx=''),                    # warm mezzo (211 Hz)
 'pip': dict(name='Pip',            speaker=60,  ls=0.90, st=3,   fx=''),                    # synthetic kid: a 263 Hz adult voice raised 3 semitones
 'gra': dict(name='Gramps Otto',    speaker=870, ls=1.22, st=-1,  fx='lowpass=f=6500,vibrato=f=5.5:d=0.06'),   # slow, aged tremor (lowpass AFTER vibrato blows up: keep it first)
 'dot': dict(name='Dot',            speaker=894, ls=0.90, st=0,   fx=''),                    # even, clipped (202 Hz)
 'bri': dict(name='Brick',          speaker=186, ls=1.12, st=-1,  fx=''),                    # deep, heavy (93 Hz)
 'vil': dict(name='Sovereign Krell',speaker=36,  ls=1.06, st=-2,  fx='aecho=0.8:0.5:28|56:0.22|0.12,highpass=f=70,volume=9dB'),   # calm menace through a metal visor
 'nar': dict(name='Narrator',       speaker=228, ls=1.00, st=0,   fx=''),                    # warm female narrator (227 Hz), apart from the family
 'may': dict(name='Mayor',          speaker=822, ls=0.92, st=1,   fx=''),                    # NPC: flustered
}
BIBLE.update(
 cle=dict(name='Clerk',        speaker=642, ls=0.95, st=1,  fx=''),                     # NPC: nasal, rattled (113 Hz, bright)
 gua=dict(name='Guard',        speaker=132, ls=1.00, st=0,  fx=''),                     # NPC: deep, by-the-book (94 Hz)
 che=dict(name='Chef',         speaker=474, ls=1.05, st=0,  fx=''),                     # NPC: easy, warm (119 Hz)
 ygr=dict(name='Young Gramps', speaker=870, ls=1.08, st=0,  fx='lowpass=f=5000,aecho=0.8:0.6:60:0.15'))   # same man 25 years younger, memory-soft
BIBLE['krl'] = BIBLE['vil']
# emotion -> pace multiplier, extra semitones, gain dB, piper noise_scale (expressiveness)
EMO = {'neutral':(1,0,0,.667),'happy':(.94,.5,1,.75),'excited':(.88,1,2,.8),'sad':(1.15,-.5,-3,.55),'crying':(1.2,0,-3,.8),
       'angry':(.95,0,2,.7),'cold':(1.1,-.5,-1,.5),'scared':(.9,1,-1,.8),'surprised':(.92,1,1,.75),'tender':(1.1,0,-4,.55),
       'determined':(1.05,-.3,0,.6),'quiet':(1.08,0,-5,.6),'shout':(.92,.7,4,.75)}
_V = None
def voice():
    global _V
    if _V is None:
        from piper import PiperVoice
        _V = PiperVoice.load(MODEL)
    return _V
def say(who, emo, text, out):
    from piper.config import SynthesisConfig
    b = BIBLE[who]; m, st2, gain, ns = EMO.get(emo, EMO['neutral'])
    raw = tempfile.mktemp(suffix='.wav')
    with wave.open(raw, 'wb') as w:
        voice().synthesize_wav(text, w, syn_config=SynthesisConfig(speaker_id=b['speaker'], length_scale=b['ls'] * m, noise_scale=ns))
    st = b['st'] + st2; f = ['aformat=sample_fmts=fltp', 'volume=-6dB']  # float + headroom: raw piper peaks hit full scale
    if st: f.append(f'rubberband=pitch={2 ** (st / 12):.4f}')
    if b['fx']: f.append(b['fx'])
    f += [f'volume={gain + 6}dB', 'alimiter=limit=0.7:level=0:attack=2:release=40', 'afade=t=in:d=0.01', 'areverse,afade=t=in:d=0.04,areverse']
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', ','.join(f), '-ac', '1', '-ar', '48000', out], check=True)
    os.remove(raw)
    with wave.open(out) as w: return w.getnframes() / w.getframerate()
def cached(who, emo, text):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(json.dumps([who, emo, text, BIBLE[who], EMO.get(emo)], sort_keys=True).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, f'{who}_{key}.wav')
    if os.path.exists(fn):
        with wave.open(fn) as w: return fn, w.getnframes() / w.getframerate()
    return fn, say(who, emo, text, fn)
REEL = [('nar','neutral','Every family has a secret. This one fits in a pocket.'),
        ('ins','quiet','One turn is all I need.'),
        ('ins','determined','The job is to come home. Every day. That\'s the whole job.'),
        ('min','neutral','We were already a target. We\'re your family. That\'s what a target is.'),
        ('pip','excited','A case! A real case!'),
        ('gra','tender','That watch was never meant to make you strong, son. It was meant to keep you standing.'),
        ('dot','neutral','Two seconds. Brick, make him need them.'),
        ('bri','shout','Everybody out! Out! Sorry!'),
        ('vil','cold','Interesting. An anomaly.'),
        ('vil','cold','Citizens. Do not be afraid. I have come to save you.'),
        ('may','scared','Stop! Stop! The town hall is yours.')]
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'say': print(round(say(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]), 3))
    elif cmd == 'prep':
        L = json.load(open(sys.argv[2])); out = []
        for q in L:
            fn, d = cached(q['who'], q.get('emo', 'neutral'), q['text']); out.append({'file': fn, 'dur': round(d, 3)})
        json.dump(out, open(sys.argv[3], 'w'))
    elif cmd == 'reel':
        parts = []
        for who, emo, text in REEL:
            fn, d = cached(who, emo, text); parts.append(fn); print(f'{BIBLE[who]["name"]:16s} {emo:10s} {d:5.2f}s  {text}')
        lst = tempfile.mktemp(suffix='.txt'); gap = tempfile.mktemp(suffix='.wav')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', '0.7', gap], check=True)
        open(lst, 'w').write(''.join(f"file '{p}'\nfile '{gap}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'loudnorm=I=-16:TP=-2', '-ar', '48000', sys.argv[2]], check=True)
