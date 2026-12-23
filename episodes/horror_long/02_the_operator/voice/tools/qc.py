# qc.py file... | qc over lines: per take: heard words, noise outside words, ending, level, pace, f0
import sys,json,re,subprocess,os,glob; import numpy as np
from faster_whisper import WhisperModel
sys.path.insert(0,'/home/user/fine-family-studio/skills/fine-family-studio/tools')
M=WhisperModel('small.en',device='cpu',compute_type='int8',local_files_only=True,cpu_threads=3)
SR=16000; H=160
NUM={'13':'thirteen','3':'three','313':'three thirteen','68':'sixty eight','41':'forty one','100':'hundred','98':'ninety eight','99':'ninety nine','1':'one','2':'two'}
def n(t):
    t=t.lower().replace('mom','mum').replace('ren,','wren,').replace('nightdesk','night desk').replace('good night','goodnight').replace('4100s','forty one hundreds').replace('3.13','three thirteen').replace('-',' ').replace(':',''); t=re.sub(r"\bmr\b\.?",'mister',t); t=re.sub(r'\b\d+(?:s)?\b',lambda m:NUM.get(m[0].rstrip('s'),m[0])+('s' if m[0][-1]=='s' else ''),t)
    return re.findall(r"[a-z0-9']+",t)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
def qc(f,text):
    a=load(f); seg=list(M.transcribe(a,beam_size=5,word_timestamps=True)[0]); w=[(x.word.strip(),x.start,x.end,x.probability) for s in seg for x in s.words]
    heard=' '.join(x[0] for x in w); fl=[]
    if n(heard)!=n(text): fl.append('WORDS "'+heard+'"')
    fr=a[:len(a)//H*H].reshape(-1,H); r=20*np.log10(np.sqrt((fr**2).mean(1))+1e-7); zc=(np.abs(np.diff(np.sign(fr),axis=1))>0).mean(1)
    act=r>r.max()-30; lev=20*np.log10(np.sqrt((fr[act]**2).mean())); on=r>lev-26   # sound at all
    # islands of sound
    k=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0])); isl=[(x*.01,y*.01) for x,y in k.reshape(-1,2)]; m=[]
    for x,y in isl:
        if m and x-m[-1][1]<.05: m[-1][1]=y
        else: m.append([x,y])
    for x,y in m:
        i=slice(int(x*100),max(int(y*100),int(x*100)+1)); cov=np.zeros(len(r)+50,bool)
        for _,s0,e0,_ in w: cov[max(0,int((s0-.12)*100)):int((e0+.12)*100)]=1
        un=(~cov[i]).sum()/100
        if un>.05: fl.append(f'stray {x:.2f}-{y:.2f} outside {un:.2f}s {r[i][~cov[i]].max()-lev:.0f}dB zc{zc[i][~cov[i]].mean():.2f}')
        elif len(w) and y-x>.5 and zc[i].mean()>.35: fl.append(f'hiss {x:.2f}-{y:.2f}')
    # quiet hiss in gaps (breath): between islands, -26..-45 below, longer than .12 s
    for (a0,b0),(a1,b1) in zip(m,m[1:]):
        g=r[int(b0*100)+4:int(a1*100)-4]
        if len(g)>12 and np.median(g)>lev-42: fl.append(f'gapnoise {b0:.2f}-{a1:.2f} {np.median(g)-lev:.0f}dB')
        if a1-b0>1.1: fl.append(f'longgap {b0:.2f} {a1-b0:.2f}s')
    T=len(a)/SR
    if w and w[0][1]>.35 and m[0][0]<w[0][1]-.25: fl.append(f'lead {m[0][0]:.2f}<{w[0][1]:.2f}')
    if w and m[-1][1]>w[-1][2]+.3: fl.append(f'tail {m[-1][1]:.2f}>{w[-1][2]:.2f}')
    e=r[-9:-5].max()-lev
    if e>-14: fl.append(f'cut end {e:.0f}dB')
    syl=sum(max(1,len(re.findall(r'[aeiouy]+',x))) for x in n(text)); sp=sum(y-x for x,y in m); rate=syl/max(sp,.1)
    if rate>7 or rate<2.6: fl.append(f'pace {rate:.1f}')
    lp=min([x[3] for x in w] or [0]);
    if lp<.35: fl.append(f'unsure "{min(w,key=lambda x:x[3])[0]}" {lp:.2f}' if w else 'none')
    return dict(dur=round(T,2),lev=round(float(lev),1),rate=round(rate,1),fl=fl,avgp=round(float(np.mean([x[3] for x in w])) if w else 0,2),ends=round(float(e),0))
if __name__=='__main__':
    L=json.load(open('lines.json')); P=json.load(open(sys.argv[1])); ids=[int(x) for x in sys.argv[2:]] or range(len(L)); seen={}
    for i in ids:
        if P[i]['file'] in seen: print(i,'same as',seen[P[i]['file']]); continue
        seen[P[i]['file']]=i; q=qc(P[i]['file'],L[i]['text']); print(i,L[i]['who'],L[i]['emo'],q['dur'],q['lev'],q['rate'],q['avgp'],'; '.join(q['fl']),flush=True)
