# Wren acts his lines: VoxCPM2 (Apache-2.0, free, local) speaks them in his own voice (wren_voice.wav: 18 s of The Whistler, Part 1) after a direction per line.
#   act.py <episode folder> [line numbers]     lines.json: {"text", "act": "sudden panic, fast, shouting", "seed": 11, "cfg": 2.0} -> voice/lineNN.wav, voice/prep.json. Then align.py checks the words.
# Directions: feeling + pace + "high tense voice" or "hushed but clearly voiced". Never "whispering" (his voice is lost) and no gasps. Another take = another seed; compare three.
# Setup: python3 -m venv --system-site-packages env; pip install --no-deps voxcpm; pip install einops inflect simplejson sortedcontainers addict argbind librosa soundfile; model files of huggingface.co/openbmb/VoxCPM2 in $VOX_MODEL (5 GB)
import sys, os, json, types, torch, librosa, soundfile as sf
from importlib.machinery import ModuleSpec
for m in ('torchaudio', 'modelscope', 'modelscope.pipelines', 'modelscope.utils', 'modelscope.utils.constant'):   # only for the denoiser, not used here
    sys.modules[m] = types.ModuleType(m); sys.modules[m].__spec__ = ModuleSpec(m, None)
sys.modules['modelscope.pipelines'].pipeline = sys.modules['modelscope.utils.constant'].Tasks = None; torch.jit.script = getattr(torch.jit, 'script', lambda f: f)
from voxcpm import VoxCPM
D = sys.argv[1]; L = json.load(open(f'{D}/lines.json')); only = [int(x) for x in sys.argv[2:]] or range(1, len(L) + 1); REF = os.path.dirname(os.path.abspath(__file__)) + '/wren_voice.wav'
M = VoxCPM.from_pretrained(os.environ['VOX_MODEL'], load_denoiser=False, optimize=False, device='cpu')
def trim(w): _, (a, b) = librosa.effects.trim(w, top_db=38); return w[max(0, a - 960):b + 2400]   # 48 kHz: 20 ms before, 50 ms after
if __name__ == '__main__':
    for i in only:
        l = L[i - 1]; torch.manual_seed(l['seed']); sf.write(f'{D}/voice/line{i:02d}.wav', trim(M.generate(text=f"({l['act']}){l['text']}", reference_wav_path=REF, cfg_value=l.get('cfg', 2.), inference_timesteps=10)), 48000); print(i, l['text'], flush=True)
    json.dump([dict(file=f'line{i + 1:02d}.wav', dur=round(sf.info(f'{D}/voice/line{i + 1:02d}.wav').duration, 3)) for i in range(len(L))], open(f'{D}/voice/prep.json', 'w'), indent=0)
