# Everybody speaks: Chatterbox (MIT) from voices/<who>.wav, the director's choice (voice A, 1 Jan 2027). python speak_a.py <model folder> <out folder> [who ...]   -> <out>/<section>/<line>_<seed>.wav   seeds 1 and 2 calm, 11 and 12 with more feeling; what is there already is kept; then SEC=n speak9.py pick <out>/<section>
import json,os,sys,torch,librosa,soundfile as sf
D=os.path.dirname(os.path.abspath(__file__)); torch.set_num_threads(4)
from chatterbox.tts import ChatterboxTTS
M=ChatterboxTTS.from_local(sys.argv[1],'cpu'); O=sys.argv[2]
L=[(n,i,l) for n in os.environ.get('SECS','1 2 3 3b 4 5 6 7 8').split() for i,l in enumerate(json.load(open(f"{D}/lines{'' if n=='1' else n}.json")))]
for who in sys.argv[3:] or ['corvin','tobin','elin','sweeper','boy','ember','garrick']:
    for a,ex,cf in ((0,.6,.4),(10,.85,.3)):
        M.prepare_conditionals(f'{D}/voices/{who}.wav',exaggeration=ex)
        for n,i,l in L:
            if l['who']==who:
                os.makedirs(f'{O}/{n}',exist_ok=True)
                for s in (1,2):
                    if os.path.exists(f'{O}/{n}/{i:02d}_{a+s}.wav'): continue
                    torch.manual_seed(s); w=M.generate(l['say'],exaggeration=ex,cfg_weight=cf)[0].numpy(); sf.write(f'{O}/{n}/{i:02d}_{a+s}.wav',librosa.resample(w,orig_sr=M.sr,target_sr=48000),48000); print(who,n,i,a+s,flush=True)
