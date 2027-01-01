# VoxCPM2 with a real person's recording and its text, instead of our invented voices
import sys,types,json,glob,torch,os,numpy as np,librosa,soundfile as sf
from importlib.machinery import ModuleSpec
for m in ('torchaudio','modelscope','modelscope.pipelines','modelscope.utils','modelscope.utils.constant'): sys.modules[m]=types.ModuleType(m); sys.modules[m].__spec__=ModuleSpec(m,None)
sys.modules['modelscope.pipelines'].pipeline=sys.modules['modelscope.utils.constant'].Tasks=None
torch.jit.script=getattr(torch.jit,'script',lambda f:f); torch.set_num_threads(4); from voxcpm import VoxCPM
M=VoxCPM.from_pretrained('../vox/model',load_denoiser=False,optimize=False,device='cpu'); L=json.load(open('aud.json')); os.makedirs('V',exist_ok=True)
for who,ref in (('tobin','p258'),('elin','p236')):
    w=[];n=0
    for f in sorted(glob.glob(f'ref/{ref}_*.flac')):
        x,_=librosa.load(f,sr=48000); x,_=librosa.effects.trim(x,top_db=32); w+=[x/abs(x).max()*.7,np.zeros(9600)]; n+=len(x)
        if n>480000: break
    sf.write(f'ref/{ref}.wav',np.concatenate(w),48000)
    act={'tobin':'lively, playful, natural','elin':'warm, lively, smiling, natural'}[who]
    for i,(wh,t) in enumerate(L):
        if wh==who:
            torch.manual_seed(1); sf.write(f'V/{ref}_{i}.wav',M.generate(text=f'({act}){t}',reference_wav_path=f'ref/{ref}.wav',cfg_value=2.,inference_timesteps=12,max_len=300),48000); print(ref,i,flush=True)
