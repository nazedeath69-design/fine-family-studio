# Elin speaks: Chatterbox (MIT) from voices/elin.wav. python elin.py <model folder> <out folder>   -> <out>/<section>_<line>_<s|f><seed>.wav   s = soft, f = full
import json,os,sys,torch,soundfile as sf
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); torch.set_num_threads(4)
from chatterbox.tts import ChatterboxTTS
M=ChatterboxTTS.from_local(sys.argv[1],'cpu'); O=sys.argv[2]; os.makedirs(O,exist_ok=True)
for k,ex,cf in (('s',.5,.5),('f',.75,.35)):
    M.prepare_conditionals(f'{D}/voices/elin.wav',exaggeration=ex)
    for n,f in enumerate(('lines.json','lines2.json','lines3.json'),1):
        for i,l in enumerate(json.load(open(f'{D}/{f}'))):
            if l['who']=='elin':
                for s in (1,2,3): torch.manual_seed(s); w=M.generate(l['say'],exaggeration=ex,cfg_weight=cf)[0].numpy(); sf.write(f'{O}/{n}_{i:02d}_{k}{s}.wav',w,M.sr); print(n,i,k,s,flush=True)
