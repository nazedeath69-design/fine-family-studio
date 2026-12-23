# rec2.py id[:take] ... -> takes/<id>_<take>.wav. Like vo.say, but the take is trimmed where the sound really ends (Whisper's word ends come early and cut off "first", "county").
import sys,json,re,os,tempfile,subprocess;sys.path.insert(0,'/home/user/fine-family-studio/skills/fine-family-studio/tools');sys.dont_write_bytecode=True;import vo,numpy as np,soundfile as sf
D='/tmp/claude-0/s/391580751063/scratchpad/op/voice/takes/'
W0=vo.words
def words(t):
    t=t.lower().replace('mom','mum'); t=re.sub(r'\bren\b','wren',t); t=re.sub(r'\bmr\b\.?','mister',t); t=re.sub(r'\bms\b\.?','miss',t); t=re.sub(r'\bgood night\b','goodnight',t); t=re.sub(r'\bnightdesk\b','night desk',t)
    t=re.sub(r'\b4,?100s?\b|\b41[- ]?hundreds?\b|\b41 100s\b','forty-one hundreds',t); t=re.sub(r'\b3[:. ]?13\b','three thirteen',t); return W0(t)
def cbx(text,ref,ex,cfg,seed):
    if vo._W is None:
        vo._W=subprocess.Popen([vo.CBX_PY,os.path.dirname(vo.__file__)+'/cbx_worker.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True); vo._W.stdout.readline()
    out=tempfile.mktemp(suffix='.wav'); want=words(text); best=None
    for k in range(4):
        vo._W.stdin.write(json.dumps(dict(text=text,ref=ref,ex=ex,cfg=cfg,seed=seed+k,out=out,check=1))+'\n'); vo._W.stdin.flush(); r=json.loads(vo._W.stdout.readline()); ws=r['words']; a,sr=sf.read(out); hw=words(r['heard'])
        miss=len(set(enumerate(want))^set(enumerate(hw))); H=sr//100; fr=a[:len(a)//H*H].reshape(-1,H); lv=20*np.log10(np.sqrt((fr**2).mean(1))+1e-7); lev=np.percentile(lv,90)
        if ws:
            q=int(ws[-1][2]*100); n=0; j=min(q,len(lv)-1)
            while j<min(len(lv),q+60) and n<10: n=n+1 if lv[j]<lev-34 else 0; j+=1
            s0=int(max(0,ws[0][1]-.1)*sr) if hw[:1]==want[:1] and ws[0][1]>.25 else 0
            a=a[s0:j*H]
        if best is None or miss<best[0]: best=(miss,a)
        if miss==0: break
        print(f'  retake {k+1}: heard "{r["heard"]}" for "{text}"',flush=True)
    os.remove(out); a=best[1]; return np.interp(np.arange(0,len(a),sr/vo.SR),np.arange(len(a)),a) if sr!=vo.SR else a
vo.cbx=cbx; L=json.load(open('lines.json'))
for a in sys.argv[1:]:
    i,_,k=a.partition(':'); k=k or '0'; f=f'{D}{int(i):02d}_{k}.wav'; l=L[int(i)]
    if not os.path.exists(f): vo.say(l['who'],l['emo'],l['text'].replace('hundreds. I','hundreds. ... I'),f+'.tmp.wav',take=int(k)); os.replace(f+'.tmp.wav',f)
    print('REC',a,round(sf.info(f).duration,2),flush=True)
print('DONE')
