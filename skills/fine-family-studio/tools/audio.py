import json,numpy as np,re
from scipy.signal import butter,lfilter
SR=44100;rng=np.random.default_rng(7)
D=json.load(open('map.json'));M=D['map'];total=D['frames']/30.0+0.5
N=int(total*SR);L=np.zeros(N);R=np.zeros(N)
sims=np.array([m[1] for m in M]);vids=np.array([m[0] for m in M])
def v(s):
    i=np.searchsorted(sims,s);i=min(i,len(vids)-1);return float(vids[i])
def bp(x,lo,hi):
    b,a=butter(2,[lo/(SR/2),min(hi,SR/2-100)/(SR/2)],'band');return lfilter(b,a,x)
def lp(x,f):
    b,a=butter(2,f/(SR/2));return lfilter(b,a,x)
def hp(x,f):
    b,a=butter(2,f/(SR/2),'high');return lfilter(b,a,x)
def noise(d):return rng.standard_normal(int(d*SR))
def t_(d):return np.arange(int(d*SR))/SR
def env(d,a=.003,dec=6):
    t=t_(d);return np.minimum(1,t/a)*np.exp(-t*dec)
def add(sig,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    n=min(len(sig),N-i);gl=g*(1-max(0,pan));gr=g*(1+min(0,pan))
    L[i:i+n]+=sig[:n]*gl;R[i:i+n]+=sig[:n]*gr
def sine(f,d):return np.sin(2*np.pi*f*t_(d))
def sweep(f0,f1,d):
    t=t_(d);f=f0+(f1-f0)*t/d;return np.sin(2*np.pi*np.cumsum(f)/SR)
def sq(f,d,duty=.5):
    return np.sign(np.sin(2*np.pi*f*t_(d))-np.cos(np.pi*duty))*1.0
def tri(f,d):
    t=t_(d);return 2*np.abs(2*((f*t)%1)-1)-1
def reverb(x,wet=.25,tail=.35):
    out=x.copy()
    for dly,g in [(.031,.45),(.047,.38),(.071,.3),(.113,.22),(.157,.15)]:
        k=int(dly*SR);out[k:]+=x[:-k]*g*wet*4*(1-dly/ (tail+.3))
    return out
# ---------- foley / fx ----------
def thunder(t,g=1):
    d=2.4;x=lp(noise(d),140)*env(d,.02,1.4)*(1+.6*np.sin(2*np.pi*7*t_(d)));x+=lp(noise(d),600)*env(d,.002,9)*.5;add(x*3,t,.5*g)
def bell(t,g=1):
    d=4;f0=174.6;x=sum(a*sine(f0*r,d)*np.exp(-t_(d)*dc) for r,a,dc in [(1,1,.9),(2.01,.6,1.3),(2.76,.5,1.6),(4.07,.35,2.2),(5.4,.25,2.8),(.5,.5,.6)]);add(x*.5,t,.55*g)
def clash(t,g=1,pan=0):
    x=hp(noise(.07),1800)*env(.07,.001,60);add(x,t,.9*g,pan);d=.5
    ring=sum(a*sine(f,d)*np.exp(-t_(d)*dc) for f,a,dc in [(2210,.5,9),(3140,.4,12),(4380,.3,16),(1480,.35,7)]);add(ring,t,.35*g,pan)
    add(sweep(180,60,.12)*env(.12,.001,22),t,.7*g,pan)
def thud(t,g=1):
    d=.35;add(sweep(150,40,d)*env(d,.002,10),t,1.1*g);add(lp(noise(.1),900)*env(.1,.001,40),t,.5*g)
def block(t,g=1):
    add(bp(noise(.08),500,1400)*env(.08,.001,45),t,.9*g);add(sine(330,.4)*env(.4,.002,8),t,.4*g);add(sine(760,.3)*env(.3,.002,10)*.5,t,.2*g);add(sweep(120,45,.2)*env(.2,.001,16),t,.7*g)
def whoosh(t,d=.45,g=1):
    x=noise(d);n=len(x);out=np.zeros(n);seg=n//6
    for i in range(6):
        lo=300+i*500;out[i*seg:(i+1)*seg if i<5 else n]=bp(x,lo,lo*2.2)[i*seg:(i+1)*seg if i<5 else n]
    w=np.sin(np.pi*np.linspace(0,1,n))**1.5;add(out*w*3,t,.4*g)
def boom(t,g=1):
    d=2.4;x=sweep(70,28,d)*env(d,.003,1.7)*1.1+lp(noise(d),500)*env(d,.002,2.2)*.9;x=reverb(x,.5);add(x,t,.95*g)
    add(hp(noise(.5),3000)*env(.5,.002,9),t,.45*g)
def shing(t,g=1):
    d=.8;x=hp(noise(d),3500)*env(d,.01,3.5)*.5+sweep(2600,5200,d)*env(d,.02,4)*.3;add(x,t,.45*g)
def footsteps(t0,t1,gap=.27,g=.5):
    t=t0;k=0
    while t<t1:
        add(lp(noise(.07),420+rng.integers(0,200))*env(.07,.001,45),t,g,pan=(-1)**k*.25);t+=gap*(0.92+.16*rng.random());k+=1
def rain(t0,t1,g=.25):
    d=t1-t0;x=hp(lp(noise(d),7000),1800);x*=0.7+.3*np.sin(2*np.pi*.25*t_(d));x*=np.minimum(1,t_(d)/.8)*np.minimum(1,(d-t_(d))/.8);add(x,t0,g)
def wind(t0,t1,g=.18):
    d=t1-t0;x=bp(noise(d),150,500)*(.6+.4*np.sin(2*np.pi*.15*t_(d)+1));x*=np.minimum(1,t_(d)/1.5)*np.minimum(1,(d-t_(d))/1.5);add(x*2,t0,g)
def birds(t0,t1):
    for tt in np.arange(t0,t1,.9):
        if rng.random()<.6:
            f=rng.uniform(2200,3800);add(sweep(f,f*rng.uniform(1.2,1.5),.09)*env(.09,.005,18),tt+rng.random()*.5,.07*rng.uniform(.5,1),rng.uniform(-1,1))
            if rng.random()<.5:add(sweep(f*1.2,f*.95,.08)*env(.08,.005,18),tt+.14+rng.random()*.3,.06,rng.uniform(-1,1))
def scratch(t):
    d=.55;f=np.concatenate([np.linspace(900,200,int(.18*SR)),np.linspace(200,1400,int(.12*SR)),np.linspace(1400,150,int(.25*SR))])[:int(d*SR)];x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6+noise(len(f)/SR)*.25;x=bp(x,300,5000)*np.minimum(1,(len(f)-np.arange(len(f)))/2000);add(x[:int(d*SR)],t,.55)
    d2=1.6;b=sweep(95,38,d2)*env(d2,.003,2.6)*1.2+lp(noise(d2),250)*env(d2,.002,3);add(b,t+.62,.9)
def flurry(t0,t1):
    n=int((t1-t0)/.085)
    for i in range(n):
        tt=t0+i*.085;add(lp(noise(.05),1800)*env(.05,.001,60)*1.0,tt,.7,pan=(-1)**i*.3);add(sweep(190,70,.09)*env(.09,.001,30),tt,.55)
        if i%3==0:add(hp(noise(.04),2500)*env(.04,.001,80),tt,.4)
def gasp(t):
    d=.3;x=bp(noise(d),600,3000)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**.7;add(x,t,.4)
def sniff(t,g=.35):
    d=.18;x=hp(noise(d),1500)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**2;add(x,t,g)
def stinger(t,g=1):
    d=2.2;x=sum(sq(f,d)*.18 for f in (55,58.3,82.4))*env(d,.01,1.6)+sweep(300,60,.6)[:int(d*SR)].tolist().__len__()*0 if False else 0
    x=sum(sq(f,d)*.18 for f in (55,58.3,82.4))*env(d,.01,1.6);x=lp(x,1200);add(x,t,.8*g);add(noise(.5)*env(.5,.001,10)*.3,t,.4)
def riser(t0,t1,g=.5):
    d=t1-t0;x=noise(d);f=np.linspace(300,6000,len(x));out=np.zeros_like(x)
    seg=len(x)//20
    for i in range(20):
        lo=300+i*i*13;out[i*seg:(i+1)*seg]=bp(x,lo,lo*1.8)[i*seg:(i+1)*seg]
    add(out*np.linspace(0,1,len(out))**2*3,t0,g)
def menace(t0,t1):
    d=t1-t0;x=lp(noise(d),130)*(.3+.7*(np.sin(2*np.pi*5.5*t_(d))>0))*2.2;x*=np.minimum(1,t_(d)/.6)*np.minimum(1,(d-t_(d))/.4);add(x,t0,.8)
    add(sum(sq(f,d)*.12 for f in (41.2,43.65))*np.minimum(1,t_(d)/1.2),t0,.5)
def tick(t,g=.4):
    add(bp(noise(.03),1600,3200)*env(.03,.0005,120),t,g)
# ---------- voices ----------
BASE={'ins':128,'min':330,'pip':520,'gra':150,'dot':250,'bri':92,'vil':80,'tou':300,'gua':140,'che':175}
def syl(word):
    return max(1,len(re.findall(r'[aeiouyAEIOUY]+',word)))
def voice(who,text,emo,t0,t1):
    base=BASE[who];words=re.findall(r"[A-Za-z']+",text);cnt=[syl(w) for w in words];tot=sum(cnt);dur=t1-t0
    # fit syllables: slot per syllable
    slot=dur/max(1,tot)*0.96;slot=min(slot,.17);slot=max(slot,.07)
    pm={'happy':1.18,'excited':1.28,'sad':.9,'cry':.97,'dry':1.0,'serious':.92,'determined':.95,'angry':1.08,'rage':1.1,'scared':1.2,'menace':.78}.get(emo,1)
    q='?' in text;ex='!' in text
    k=0;t=t0+(dur-tot*slot)/2*0
    for wi,w in enumerate(words):
        for s in range(cnt[wi]):
            prog=k/max(1,tot-1);f=base*pm*(1+rng.uniform(-.09,.12))
            if emo in('sad','cry','determined','menace','serious'):f*=1-.12*prog
            if q:f*=1+.28*prog
            if ex:f*=1+.12*np.sin(np.pi*prog)
            if emo in('happy','excited'):f*=1.0+.08*(k%2)
            d=slot*(0.85 if emo in('happy','excited','scared','angry','rage') else 1.0)
            if emo in('sad','cry'):d=min(slot*1.3,.2)
            n=int(d*SR);tt=t_(d)
            vib=0
            if emo=='cry':vib=.10*np.sin(2*np.pi*(6+k%3)*tt)
            if emo=='sad':vib=.03*np.sin(2*np.pi*5*tt)
            if emo=='scared':vib=.05*np.sin(2*np.pi*13*tt)
            ph=2*np.pi*np.cumsum(f*(1+vib)*np.ones(n))/SR
            x=np.sign(np.sin(ph))*.5+np.sin(ph)*.5
            if who in('gra',):x=x*.7+bp(noise(d),500,2500)*.35
            if who=='vil':x=x*.6+np.sign(np.sin(ph*.5))*.5
            if emo in('angry','rage'):x=np.tanh(x*3.2)
            fc=rng.choice([600,900,1300,1800,2400]);x=lp(x,fc*(1.4 if who in('min','pip') else 1))
            a=np.minimum(1,tt/.008)*np.minimum(1,(d-tt)/.02)
            x=x*a*(1.0 if emo not in('sad','dry','serious') else .8)
            if who=='vil':
                x=x+np.pad(x,(int(.11*SR),0))[:n]*.4
            gl=.42 if emo not in ('angry','rage','scared') else .55
            pan={'ins':0,'min':-.2,'pip':-.35,'gra':.3,'dot':.35,'bri':.15,'vil':.2,'tou':.4}.get(who,0)
            add(x,t,gl,pan);t+=slot;k+=1
    if emo=='cry':
        for tt in np.linspace(t0+.15*dur,t1+.5,4):sniff(tt,.3)
        add(lp(noise(.5),900)*np.sin(np.pi*np.linspace(0,1,int(.5*SR)))*.5,t1,.2)
# ---------- music ----------
def note(f):return 440*2**((f-69)/12)
def seq_notes(t0,t1,bpm,steps,fn,gain,wave):
    step=60/bpm/2;t=t0;i=0
    while t<t1:
        n=steps[i%len(steps)]
        if n is not None:
            d=step*.9;f=note(n);x={'sq':sq(f,d,.4),'tri':tri(f,d),'saw':2*((f*t_(d))%1)-1}[wave]*env(d,.004,fn);add(x,t,gain)
        t+=step;i+=1
def kick(t,g=.6):add(sweep(130,45,.18)*env(.18,.001,16),t,g)
def snare(t,g=.4):add(hp(noise(.14),1500)*env(.14,.001,26),t,g);add(sine(190,.1)*env(.1,.001,30)*.5,t,g)
def hat(t,g=.18):add(hp(noise(.04),6000)*env(.04,.0005,70),t,g)
def music():
    s=lambda x:v(x)
    # S0 dread
    t0,t1=0,s(6.0);d=t1-t0;dr=sum(tri(f,d) for f in (55,82.4,110))*.14*np.minimum(1,t_(d)/1.5)*np.minimum(1,(d-t_(d))/.5);add(dr,t0,.5)
    for i,(tt,n) in enumerate([(0.8,57),(2.4,60),(4.0,56)]):d=1.4;add(tri(note(n),d)*env(d,.01,2.2),tt,.22)
    # S1 bright
    seq_notes(s(6),s(17.5),130,[60,64,67,72,67,64,60,64,62,65,69,74,69,65,62,65],8,.16,'sq')
    seq_notes(s(6),s(17.5),130,[36,None,43,None,41,None,41,None],5,.3,'tri')
    for i in range(int((s(17.5)-s(6))/(60/130*.5))):hat(s(6)+i*60/130*.5+60/130*.25,.07)
    # S2 tense ostinato + ticks
    seq_notes(s(17.5),s(25),140,[45,45,57,45,45,56,45,55],10,.2,'sq')
    seq_notes(s(17.5),s(25),140,[33,None,None,None],3,.35,'tri')
    for tt in np.arange(s(17.6),s(25),.5):tick(tt,.28)
    # S3 menace
    seq_notes(s(25),s(34),90,[33,None,34,None,33,None,36,None],4,.3,'saw')
    # S4 fight
    bpm=165;b=60/bpm;ts=s(34);te=s(50)
    tt=ts;i=0
    while tt<te:
        if i%4 in(0,2):kick(tt,.6)
        if i%4 in(1,3):snare(tt,.38)
        hat(tt+b/2,.14);hat(tt,.1);tt+=b;i+=1
    seq_notes(ts,te,bpm,[45,45,57,45,48,48,60,48,43,43,55,43,47,47,59,47],7,.17,'saw')
    seq_notes(ts,te,bpm,[69,None,72,None,76,74,72,None,67,None,71,None,74,72,71,None],6,.12,'sq')
    # S5 sad
    for i,(tt,n,d) in enumerate([(50.4,69,1.4),(51.8,67,1.4),(53.2,64,1.6),(54.8,62,2.0)]):
        add(tri(note(n),d)*env(d,.02,1.6)*.9+tri(note(n-12),d)*env(d,.02,1.2)*.5,s(tt),.28)
    # end drone
    d=total-s(55.5);add(sum(tri(f,d) for f in (55,65.4))*.12*np.minimum(1,t_(d)/1.5)*np.minimum(1,(d-t_(d))/.8),s(55.5),.5)
music()
# ambience
rain(0,v(6),.30);rain(v(17.5),v(55.8),.30);birds(v(6),v(17.4));wind(0,v(6),.25);wind(v(17.5),v(34),.2)
# events
ev={e['k']+str(i):e for i,e in enumerate(D['log'])}
for e in D['log']:
    k=e['k'];t=e['v']
    if k=='thunder':thunder(t)
    elif k=='bell':bell(t)
    elif k=='stinger':stinger(t)
    elif k=='menace':menace(t,t+2.4)
    elif k=='draw':shing(t)
    elif k=='scratch':scratch(t)
    elif k=='whoosh':whoosh(t)
    elif k=='clash':clash(t,pan=rng.uniform(-.3,.3));thud(t+.01,.35)
    elif k=='hit':thud(t,1.1);clash(t,.6);add(hp(noise(.3),2000)*env(.3,.002,14),t,.3)
    elif k=='thud':thud(t,.6)
    elif k=='block':block(t)
    elif k=='boom':boom(t)
    elif k=='gasp':gasp(t-.12)
riser(v(21.8),v(22.5),.5);riser(v(45.4),v(46.1),.5)
flurry(v(43.2),v(44.6))
footsteps(v(14.6),v(16.4),.3,.35);footsteps(v(13.8),v(14.7),.15,.3);footsteps(v(47.62),v(48.5),.18,.3);footsteps(v(48.05),v(49.2),.15,.35);footsteps(v(48.1),v(49.6),.32,.25);footsteps(v(6),v(7.6),.17,.35);footsteps(v(26.2),v(28.4),.34,.55);footsteps(v(25.8),v(31),.2,.4)
footsteps(v(41.2),v(42),.2,.3);footsteps(v(44.8),v(46),.25,.4)
for tt in np.arange(v(57),total-.4,.5):tick(tt,.4)
add(sweep(60,30,2.5)*env(2.5,.01,1.2)*.8,v(56.2),.6)
# voices (mixed on their own bus; music + effects duck about 9 dB under every line so dialogue stays clear)
BL,BR=L.copy(),R.copy();L[:]=0;R[:]=0;SPANS=[]
DEEP={29.4:.18,41.3:.18}  # lines that sit on busy effects get a deeper duck (about -15 dB)
for l in [(3,5,"ins","I told him to walk.","sad"),(6.6,8.2,"pip","Race you to the clock shop!","excited"),(8.7,11.2,"ins","Walk, Pip. Disasters love people who run.","dry"),(11.4,13.8,"gra","Disasters love everyone, boy. Rules just make them wait.","happy"),(14,15.6,"min","Ha ha ha!","happy"),(16.45,18.3,"dot","Inspector. The bell tower is ticking backwards.","serious"),(18.5,19.7,"bri","Backwards... to what?","scared"),(19.9,22,"dot","Not a clock. A countdown.","serious"),(22.6,24.6,"ins","Then we stop it. Together.","determined"),(25.8,27.6,"vil","Time is up, Inspector.","menace"),(27.9,28.9,"ins","Not today.","angry"),(29.4,31,"tou","Is this part of the tour?!","scared"),(41.3,42.7,"vil","Tick... tock.","menace"),(43,44.6,"bri","Back off! Back off! Back off!","angry"),(44.9,46.1,"ins","Not on my watch!","rage"),(46.8,47.6,"vil","See you at midnight.","menace"),(49.2,49.95,"min","Pip!","cry"),(50,51.6,"gra","He's gone...","sad"),(52.6,55,"ins","I told him... to walk.","cry")]:
    voice(l[2],l[3],l[4],v(l[0]),v(l[1]));SPANS.append((v(l[0]),v(l[1]),DEEP.get(l[0],.35)))
# effort grunts
for tt in (37.1,38.7,40.3):add(lp(sq(110,.18),900)*env(.18,.01,8),v(tt)-.1,.35)
add(lp(sq(90,.5),700)*env(.5,.02,5),v(41.0),.4)
# mix: duck the bed under lines (80 ms ramps), then sum with the voice bus
DK=np.ones(N)
for a0,a1,dg in SPANS:
    i0,i1=max(0,int((a0-.08)*SR)),min(N,int((a1+.12)*SR));DK[i0:i1]=np.minimum(DK[i0:i1],dg)
k=int(.08*SR);DK=np.convolve(DK,np.ones(k)/k,mode='same')
L=BL*DK+L;R=BR*DK+R
M_=np.stack([L,R],1);pk=np.abs(M_).max();M_=M_/pk*.89
# duck music? (already low); soft clip
M_=np.tanh(M_*1.15)/np.tanh(1.15)
import wave
w=wave.open('audio.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((M_*32767).astype(np.int16).tobytes());w.close()
print('audio',total)
