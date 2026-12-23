# clean.py: chosen take of every line -> silence in the pauses (no faint breath), same loudness (-23 dB active RMS, peak <= -1 dB) -> clean/NN.wav + voice/prep.json
import subprocess,json,os,sys,numpy as np,soundfile as sf
S='/tmp/claude-0/s/391580751063/scratchpad/op/voice/';os.makedirs(S+'clean',exist_ok=True);L=json.load(open('lines.json'));C=json.load(open(S+'part.json'));PICK=json.load(open(S+'pick.json')) if os.path.exists(S+'pick.json') else {}
SAME={69:7,89:75}  # 92 has its own take of 58
TRIM={18:.30}   # a soft breath before the first word
o=[]
for i,l in enumerate(L):
    j=SAME.get(i,i); k=PICK.get(str(j)); f=S+f'takes/{j:02d}_{k if k is not None else 0}.wav'
    if k=='c' or not os.path.exists(f): assert k in(None,'c'),f; f=C[j]['file'] if C[j] else None
    if f is None: print('missing',i); o.append(None); continue
    if l.get('fx')=='phone2':   # the second voice is soft and slow
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-af','rubberband=tempo=0.86',S+'slow.wav'],check=True); f=S+'slow.wav'
    a,sr=sf.read(f); a=a[int(TRIM.get(i,0)*sr):]; H=sr//100; n=len(a)//H; a=a[:n*H]; r=20*np.log10(np.sqrt((a.reshape(-1,H)**2).mean(1))+1e-7); lev=20*np.log10(np.sqrt((a.reshape(-1,H)[r>r.max()-30]**2).mean()))
    q=r<lev-28; g=np.ones(n); e=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])).reshape(-1,2)
    for x,y in e:
        x2=x+(7 if x else 0); y2=y-(5 if y<n else 0)
        if y2-x2>=4: g[x2:y2]=0
    for th,mn in ((36,11),(28.5,9)):
        k=r>lev-th; k=np.convolve(k,np.ones(3),'same')>0; b=np.flatnonzero(np.diff(np.r_[0,k.astype(int),0])).reshape(-1,2)
        for h,(x,y) in enumerate(b[:-1]):   # soft and apart from the words: the little breath before a phrase
            if r[x:y].max()<lev-16.5 and y-x>=mn and i!=67: z=b[h+1][0]-3; g[max(0,x-7):max(y,min(z,y+8))]=0; print(i,'breath out',x/100,y/100,round(r[x:y].max()-lev))
    G=np.interp(np.arange(n*H),np.arange(n)*H+H/2,np.convolve(np.r_[g[0],g,g[-1]],np.ones(3)/3,'valid')); a=a*G; a*=10**((-23-lev)/20); p=np.abs(a).max(); a*=min(1,.89/p)
    a=a[max(0,np.flatnonzero(np.abs(a)>1e-3)[0]-int(.06*sr)):np.flatnonzero(np.abs(a)>1e-4)[-1]+int(.04*sr)]   # .06 s of air before, .04 s after
    fo=int(.02*sr); a=np.r_[a[:-fo],a[-fo:]*np.linspace(1,0,fo)]
    if i==42: a[int(1.02*sr):int(1.145*sr)]=0   # breath too close to the next word for the rule
    c=f'{S}clean/{i:02d}.wav'; sf.write(c,a,sr,subtype='PCM_16'); o.append(dict(file=c,dur=round(len(a)/sr,3),src=f))
if None not in o: json.dump([{k:v for k,v in x.items() if k!='src'} for x in o],open('voice/prep.json','w')); print('prep ok',round(sum(x['dur'] for x in o),1),'s')
json.dump(o,open(S+'clean.json','w'))
