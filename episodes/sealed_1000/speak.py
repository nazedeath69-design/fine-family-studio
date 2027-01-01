# The people of this film speak: VoxCPM2 (Apache-2.0, free, local) acts every line after a direction. Setup: see ../horror_shorts/cast/act.py.
#   VOX_MODEL=<folder> python3 speak.py design <who> <seed> out.wav | takes <folder> [line ...] | pick <folder> (the chosen seeds -> voice/, dur.json; `pause` = longest silence kept inside a line)    lines.json: who, text (| = new subtitle), say (what is really spoken), act, seed. Voices are invented, nobody real: voices/<who>.wav
import sys, os, json, types, torch, librosa, numpy as np, soundfile as sf
from importlib.machinery import ModuleSpec
for m in ('torchaudio', 'modelscope', 'modelscope.pipelines', 'modelscope.utils', 'modelscope.utils.constant'): sys.modules[m] = types.ModuleType(m); sys.modules[m].__spec__ = ModuleSpec(m, None)   # only for the denoiser, not used here
sys.modules['modelscope.pipelines'].pipeline = sys.modules['modelscope.utils.constant'].Tasks = None; torch.jit.script = getattr(torch.jit, 'script', lambda f: f)
D = os.path.dirname(os.path.abspath(__file__))
WHO = dict(dain=('A man of about thirty-five with a warm, low, slightly rough voice. Relaxed and dry, a little tired, telling an old story to one friend by a fire, close to the microphone, natural pauses', "So, here is the thing nobody ever asks me. You spend a thousand years in the dark, and you'd think you would come out angry. I didn't, really. I came out... hungry, mostly. And a bit worried about the garden."),
           aldric=('An older man with a very deep bass voice, slow and heavy, chest resonance, calm and sure of himself, a smile in the voice', "Listen to me, my friends. We have walked a long road together, the five of us. Tomorrow they will write songs about this place. And I will make sure they spell my name right."),
           king=('A very old giant with an extremely deep, gravelly, soft bass voice. Slow, tired, gentle and very polite, a grandfather, close to the microphone, natural pauses', "Ah. A guest. Do come in, and mind the step. It has been a very long time since anybody knocked. Sit down, please. The tea is nearly ready."),
           puppet=('A jolly man of about fifty, a street puppet player with a bright, raspy, theatrical tenor voice, loud and playful', "Ladies and gentlemen, boys and girls, come closer, come closer! Four brave heroes, one terrible king, and I promise you, nobody gets hurt. Well. Almost nobody!"),
           boy=('A cheeky boy of about ten with a bright, clear, high voice, lively and laughing', "Come on, hurry up, they are already at the gate! I want to stand in the front this time. If you are slow again, I'm going without you!"),
           pim=('A bright girl of about nine with a clear, high, natural voice, lively, stubborn and very sure of herself', "He did so sweep up a mountain, I saw it! Nobody ever believes me. I was standing right behind him, and the whole yard was shaking, and then it was gone."),
           boy=('A small boy of about six with a bright, clear, slightly husky natural voice, brave and very proud', "I'm not scared of any dog! You stay behind me, and I'll stand right here, and then nothing can happen to you. See? It's only a little one."),
           runa=('A woman of about thirty with a low, warm, slightly husky voice, dry humour, relaxed and curious, a smile in the voice, close to the microphone, natural', "You know what I like about broken things? They have stopped pretending. Hand me that brush, would you? No, the small one. And don't look so worried, I've dropped this one twice myself."),
           gao=('A boastful young man of about twenty-five with a strong, chesty baritone voice, a show-off who tries to sound dangerous, loud', "Out of the way, out of the way! Do you know who I am? I have won eleven fights this winter, and tomorrow I will win the twelfth. You may carry my coat if you like!"),
           voss=('A calm man of about thirty-five with a deep, dark, quiet, smooth voice, vain and clever, a little amused, very close to the microphone, natural', "Did you see that? Of course you did. Everybody did. Two hundred steps, in the wind, through a ring. I would say it was luck, but I have never needed any."),
           seris=('A woman of about thirty-five with a rich, dark, smoky alto voice, proud once, very tired now, close to the microphone, natural', "I used to light a whole street with one hand. They came from three valleys to see it. Now I sit in the dark and I count the candles, and I leave every one of them alone."),
           mirelle=('A woman of about thirty with a warm, clear, gentle alto voice, kind and serious, close to the microphone, natural', "Hold still, this will only take a moment. There. You never tell anyone when it hurts, do you? One day you will have to let somebody carry the shield for you."))
def trim(w): _, (a, b) = librosa.effects.trim(w, top_db=38); return w[max(0, a - 960):b + 3400]   # 48 kHz
def pick(folder, only=()):   # word.json: where the word after the longest pause begins, so a called blow can land on it
    L = json.load(open(f'{D}/lines.json')); du, w2 = [], []; os.makedirs(f'{D}/voice', exist_ok=True)
    if only: du, w2 = (json.load(open(f'{D}/voice/{n}.json')) for n in ('dur', 'word'))   # only these lines are changed or added
    for i, l in enumerate(L):
        if only and i not in only: continue
        w, _ = librosa.load(f"{folder}/{i:02d}_{l['seed']}.wav", sr=48000); iv = librosa.effects.split(w, top_db=26, frame_length=1440, hop_length=480); g, k = max([(b[0] - a[1], j) for j, (a, b) in enumerate(zip(iv, iv[1:]))] or [(0, -1)]); on = iv[k + 1][0]; cut = int(g - l.get('pause', 9) * 48000)
        if cut > 0:   # silence out of the middle of the gap, with a 10 ms crossfade
            m = (iv[k][1] + iv[k + 1][0] - cut) // 2; f = np.linspace(0, 1, 480); w = np.concatenate([w[:m - 480], w[m - 480:m] * (1 - f) + w[m + cut - 480:m + cut] * f, w[m + cut:]]); on -= cut
        sf.write(f'{D}/voice/{i:02d}.wav', w / np.abs(w).max() * .9, 48000, subtype='PCM_16'); du[i:i + 1], w2[i:i + 1] = [round(len(w) / 48000, 3)], [round(on / 48000, 3)]
    json.dump(du, open(f'{D}/voice/dur.json', 'w')); json.dump(w2, open(f'{D}/voice/word.json', 'w')); print(du, w2, sep='\n')
if __name__ == '__main__':
    if sys.argv[1] == 'pick': pick(sys.argv[2], [int(x) for x in sys.argv[3:]]); sys.exit()
    torch.set_num_threads(4); from voxcpm import VoxCPM
    M = VoxCPM.from_pretrained(os.environ['VOX_MODEL'], load_denoiser=False, optimize=False, device='cpu'); c, A_ = sys.argv[1], sys.argv[2:]
    if c == 'design':
        who, out = A_[0], A_[-1]; d, t = WHO[who]
        for s in A_[1:-1]: torch.manual_seed(int(s)); sf.write(out.replace('.wav', f'_{s}.wav'), trim(M.generate(text=f'({d}){t}', cfg_value=2., inference_timesteps=10, max_len=500)), 48000, subtype='PCM_16'); print(who, s, flush=True)
    if c == 'takes':
        L = json.load(open(f'{D}/lines.json')); os.makedirs(A_[0], exist_ok=True)
        for i in [int(x) for x in A_[1:]] or range(len(L)):
            l = L[i]
            for s in l.get('seeds', [l['seed']] if 'seed' in l else [1, 2, 3]): torch.manual_seed(s); sf.write(f'{A_[0]}/{i:02d}_{s}.wav', trim(M.generate(text=f"({l['act']}){l['say']}", **(dict(reference_wav_path=f"{D}/voices/{l['voice']}.wav") if l['voice'] else {}), cfg_value=l.get('cfg', 2.), inference_timesteps=10, max_len=300)), 48000, subtype='PCM_16'); print(i, s, flush=True)
