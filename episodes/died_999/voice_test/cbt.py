# CB: python cbt.py out who:ref:exag:cfg[:seed,seed] ...   lines from aud.json
import sys,json,glob,torch,numpy as np,librosa,soundfile as sf,os,time
torch.set_num_threads(4)
from chatterbox.tts import ChatterboxTTS
L=json.load(open('aud.json')); M=ChatterboxTTS.from_local('m','cpu'); os.makedirs(sys.argv[1],exist_ok=True)
for a in sys.argv[2:]:
    who,ref,ex,cf,seeds=a.split(':'); rp=f'ref/{ref}.wav'
    if not os.path.exists(rp):
        w=[];n=0
        for f in sorted(glob.glob(f'ref/{ref}_*.flac')):
            x,_=librosa.load(f,sr=48000); x,_=librosa.effects.trim(x,top_db=32); w+=[x/abs(x).max()*.7,np.zeros(9600)]; n+=len(x)
            if n>48000*11: break
        sf.write(rp,np.concatenate(w),48000)
    M.prepare_conditionals(rp,exaggeration=float(ex))
    for i,(wh,t) in enumerate(L):
        if wh!=who: continue
        for s in seeds.split(','):
            torch.manual_seed(int(s)); t0=time.time(); w=M.generate(t,exaggeration=float(ex),cfg_weight=float(cf),temperature=.8)[0].numpy(); sf.write(f'{sys.argv[1]}/{ref}_{i}_{s}.wav',w,M.sr); print(who,ref,i,s,round(len(w)/M.sr,2),'s in',round(time.time()-t0),flush=True)
