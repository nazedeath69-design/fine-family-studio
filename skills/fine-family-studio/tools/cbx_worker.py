# Chatterbox TTS worker (Resemble AI, MIT, offline; https://github.com/resemble-ai/chatterbox), used by vo.py.
# Runs in its own venv (CBX_PY, default /opt/cbx/bin/python: pip install chatterbox-tts faster-whisper "setuptools<81").
# stdin: one JSON per line {"text","ref","ex","cfg","seed","out"} ["check"] -> writes a 24 kHz wav, prints {"ok":1,"sr":24000,"heard": Whisper transcript, "words": [[word, start, end]] if check}
# Output carries Resemble's inaudible Perth watermark (marks it as AI speech).
import sys, json, os, warnings, contextlib
warnings.filterwarnings('ignore')
with contextlib.redirect_stdout(sys.stderr):
    import torch, torchaudio as ta
    from chatterbox.tts import ChatterboxTTS
    torch.set_num_threads(int(os.environ.get('FF_VO_THREADS', os.cpu_count() or 4)))   # fewer when other work shares the machine: preempted threads stall all the others
    M = ChatterboxTTS.from_pretrained(device='cpu')
_A = None
def heard(w, sr):  # Whisper (faster-whisper small.en, MIT) transcript, used to reject takes with added or missing words
    global _A
    import numpy as np
    from faster_whisper import WhisperModel
    if _A is None: _A = WhisperModel('small.en', device='cpu', compute_type='int8')
    a = ta.functional.resample(w, sr, 16000)[0].numpy().astype(np.float32)
    seg = list(_A.transcribe(a, beam_size=5, word_timestamps=True)[0])
    return ' '.join(x.text.strip() for x in seg), [[w.word.strip(), w.start, w.end] for x in seg for w in (x.words or [])]
print(json.dumps({'ready': 1}), flush=True)
for line in sys.stdin:
    q = json.loads(line)
    with contextlib.redirect_stdout(sys.stderr):
        torch.manual_seed(q.get('seed', 0))
        w = M.generate(q['text'], audio_prompt_path=q['ref'], exaggeration=q.get('ex', .5), cfg_weight=q.get('cfg', .5), temperature=q.get('temp', .8))
        ta.save(q['out'], w, M.sr)
        h, ws = heard(w, M.sr) if q.get('check') else ('', [])
    print(json.dumps({'ok': 1, 'sr': M.sr, 'heard': h, 'words': ws}), flush=True)
