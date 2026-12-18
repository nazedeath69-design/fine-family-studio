import json,os,subprocess,numpy as np
# sounds: assets/sfx in the skill (override with FF_SFX); events: fight_events.json in the working folder
SFX=os.environ.get('FF_SFX',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','sfx'))
SR=48000
def load(f):
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.float32).copy();return a/(np.abs(a).max()+1e-9)
S={k:load(f) for k,f in {k:os.path.join(SFX,f) for k,f in dict(wh='whoosh.mp3',b1='bodyhit1.mp3',b2='bodyhit2.mp3',fall='bodyfall.mp3',boom='boom.mp3',zap='zap.wav',charge='charge.wav',tp='teleport.mp3',fire='fire.wav',ice='ice.wav',water='water.wav',steam='steam.wav',alarm='alarm.wav',rain='rain.wav',siren='siren.wav',burst='burst.wav',door='door.wav',clank='clank.wav',cuffs='cuffs.wav',cheer='cheer.wav',popper='popper.wav',thunder='thunder.wav',highfive='highfive.wav',smash='smash.wav',skid='skid.wav',gust='gust.wav',bell='bell.wav',ring='ring.wav',mail='mail.wav',bark='bark.wav',horn='horn.wav',shopbell='shopbell.wav',bounce='bounce.wav',shutter='shutter.wav',xbeep='xbeep.wav',crumbs='crumbs.wav',page='page.wav',sweep='sweep.wav',doorbell='doorbell.wav',creak='creak.wav',sneeze='sneeze.wav',coin='coin.wav',guitar='guitar.wav',snowhit='snowhit.wav',dogshake='dogshake.wav',flutter='flutter.wav',rustle='rustle.wav',clink='clink.wav',skate='skate.wav').items()}.items()}
# real power sounds sourced from Freesound via Openverse (assets/sfx/CREDITS.md); layered over the older ones, see references/power-sound-design.md
S.update({k:load(os.path.join(SFX,k+'.wav')) for k in ('w_click','w_tick','k_bell','k_shutter','k_ping')});S.update({k:load(os.path.join(SFX,k+'.wav')) for k in ('pw_charge','pw_laser','pw_blast','pw_shieldon','pw_shieldhit','pw_slam','pw_hum','pw_whoosh','pw_tp','pw_spell') if os.path.exists(os.path.join(SFX,k+'.wav'))})
PW=lambda k:S.get(k,S['wh'])
ev=json.load(open('fight_events.json'));N=int(ev['frames']/30*SR)+SR;mix=np.zeros(N,np.float32);amb=np.zeros(N,np.float32)   # mix = sfx bus, amb = ambience bus (rain, hose, crowd beds)
VOICES=[]   # (start time, id of the source array) of every one-shot placed, for overlap control
RNG=np.random.default_rng(7)
def put(a,t,g,rate=1.0,cut=None,bus=None):
    """place a sound on a bus (sfx by default). Overlap control: the same source restarted within 60 ms is pulled
    down 6 dB (no flamming / phasing), and past 4 one-shots in 250 ms each extra one is pulled down 3 dB more.
    A short source repeated often (steps, scuffs) gets +-1.5 dB and +-3 % pitch so repeats never sound identical."""
    if t<0:a=a[int(-t*SR):];t=0
    src=id(a);bus=mix if bus is None else bus
    if bus is mix and len(a)<3*SR:
        same=[v for v in VOICES if v[1]==src and 0<=t-v[0]<.06]
        if same:g*=.5
        near=sum(1 for v in VOICES if 0<=t-v[0]<.25)
        if near>=4:g*=.7**(near-3)
        if sum(1 for v in VOICES if v[1]==src)>=2:g*=10**(RNG.uniform(-1.5,1.5)/20);rate*=RNG.uniform(.97,1.03)
        VOICES.append((t,src))
    if rate!=1.0:a=np.interp(np.arange(0,len(a),rate),np.arange(len(a)),a).astype(np.float32)
    if cut:a=a[:int(cut*SR)]*np.minimum(1,np.linspace(4,0,int(min(cut,len(a)/SR)*SR))[:len(a[:int(cut*SR)])])
    i=int(t*SR);n=min(len(a),N-i)
    if n>0:bus[i:i+n]+=a[:n]*g
pr={'punch':1.25,'cross':1.15,'uppercut':1.05,'haymaker':.85,'kick':1.0,'highkick':.95,'spinkick':.9,'swing':.8}
k=0;duck=[]
for e in ev['log']:
    t,kd,g,who=e['t'],e['k'],e['g'],e['who'];k+=1
    if kd=='swish':put(S['wh'] if k%2 else PW('pw_whoosh'),t,.35,pr.get(g,1),.45)   # two real whoosh takes alternate
    elif kd=='hit':
        put(S['b1' if k%2 else 'b2'],t,.6+.15*g,1.05-.1*g)       # pitched down = bigger body
        put(S['b2' if k%2 else 'b1'],t+.004,.35*g,.7)              # low layer
        n=int((.22+.12*g)*SR);x=np.arange(n)/SR                    # sub thump: 110->38 Hz drop
        th=np.sin(2*np.pi*np.cumsum(38+72*np.exp(-x*18))/SR)*np.exp(-x*(9-1.5*g))*(.45+.2*g)
        put(th.astype(np.float32),t,1.0)
        if g>=2:put(S['boom'],t,.25+.2*(g-2),1.15-.1*g,.9+.4*(g-2))
        duck.append((t-(.06 if g>=3 else 0),t+e.get('fz',0)+.12))   # music drops out through the hit-stop
    elif kd=='clash':   # two fists meet: both body hits, a thump and a short boom; music drops out
        put(S['b1'],t,.8,.9);put(S['b2'],t+.006,.7,.75)
        n=int(.4*SR);x=np.arange(n)/SR;put((np.sin(2*np.pi*np.cumsum(40+80*np.exp(-x*20))/SR)*np.exp(-x*7)*.75).astype(np.float32),t,1.0)
        put(S['boom'],t,.35,1.2,.7);duck.append((t,t+e.get('fz',0)+.15))
    elif kd=='slow':    # slow-mo ramp: reversed whoosh rising into the finisher, music drops out
        L=e['fz'];r=S['wh'][::-1].copy();r=np.interp(np.linspace(0,len(r)-1,int(L*SR)),np.arange(len(r)),r).astype(np.float32)
        put(r*np.linspace(.2,1,len(r)).astype(np.float32),t,.7);duck.append((t,t+L))
    elif kd=='block':
        put(S['b2'],t,.35,1.5,.3)
        if e.get('h') is None and who in('ins','vil') and any(x['k']=='zap' and abs(x['t']-t)<.2 for x in ev['log']):put(PW('pw_shieldhit'),t,.4,1.0,.9)   # a shot stopped by the energy shield
    elif kd=='whiff':put(S['wh'],t-.05,.2,1.3,.3)
    elif kd=='fall':
        put(S['fall'],t,.8,1.0,1.4)
        if e.get('h')=='slam':put(PW('pw_slam'),t,.7,.85,1.6);put(PW('pw_blast'),t,.25,.6,1.0)   # ground pound: heavy fall + low burst
    elif kd=='zap':   # energy shot: transient (real laser) + body (old zap) + weight for big ones (low blast)
        put(PW('pw_laser'),t,.5,1.0,.8);put(S['zap'],t,.25,1.0,.6)
        put(PW('pw_blast'),t,.2+.12*g,1.0-.05*g,1.2)
    elif kd=='charge':put(PW('pw_charge'),t,.22,1.0,1.1);put(S['charge'],t,.14,1.0,1.3);put(PW('pw_hum'),t,.05,1.0,1.2)   # power-up: rising charge + old riser + low aura hum
    elif kd=='tp':put(PW('pw_tp'),t,.55,1.0,.6);put(S['tp'],t,.25,1.0,.8);put(PW('pw_spell'),t+.05,.15,1.0,.8)   # teleport: zap + old blink + sparkle tail
    elif kd=='whoosh':put(PW('pw_whoosh'),t,.75,.8,.9);put(S['wh'],t,.3,.7,.9)          # take-off, fly, thrown crate
    elif kd=='fire':put(S['fire'],t,.7,1.0,1.3)
    elif kd=='ice':put(S['ice'],t,.7,1.0,1.2)
    elif kd=='water':put(S['water'],t,.6,1.0,1.5)     # extinguisher spray
    elif kd=='alarm':  # fire alarm bell, looped for the sprinkler's run (height field = seconds)
        h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 5.0;a=np.tile(S['alarm'][:int(3.4*SR)],int(L/3.4)+1)[:int(L*SR)].copy();f=int(.3*SR);a[-f:]*=np.linspace(1,0,f);put(a,t,.3)
    elif kd=='hose' or kd=='rain':   # hose: the spray pitched down and looped for its run; rain: the ambience looped, faded in and out (tag = seconds)
        h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 3.0;src=S['water'][:int(3.2*SR)] if kd=='hose' else S['rain']
        if kd=='hose':src=np.interp(np.arange(0,len(src),.8),np.arange(len(src)),src).astype(np.float32)
        a=np.tile(src,int(L*SR/len(src))+1)[:int(L*SR)].copy();f=min(int(.8*SR),len(a)//3);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);RK=[(x['t'],float(x.get('h'))) for x in ev['log'] if x.get('k')=='rk' and isinstance(x.get('h'),(int,float))] if kd=='rain' else []
        if RK:kt,kv=zip(*sorted(RK));a*=np.clip(np.interp(t+np.arange(len(a))/SR,kt,kv),0,2.2).astype(np.float32)*.55+.08   # follows the rain intensity ramp
        put(a,t,.75 if kd=='hose' else .9,bus=None if kd=='hose' else amb)   # rain is a bed: ambience bus, no ducking trigger
    elif kd=='cuffs':c=S['cuffs'][:int(.62*SR)].copy();f=int(.12*SR);c[-f:]*=np.linspace(1,0,f);put(c,t-.3,.6)   # handcuffs ratchet (peak at .34 s)
    elif kd=='cheer':  # crowd cheering and clapping, looped for tag seconds with fades
        h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 4.0;a=np.tile(S['cheer'],int(L*SR/len(S['cheer']))+1)[:int(L*SR)].copy();f=min(int(.6*SR),len(a)//3);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);put(a,t,.55)
    elif kd=='thunder':th=S['thunder'];put(th[int(2.0*SR):],t,.7)   # flash at t, rumble peak ~1.2 s later
    elif kd=='highfive':put(S['highfive'],t,.9)
    elif kd=='pop':put(S['popper'],t,.6)                # confetti cannon
    elif kd=='engine':put(S['wh'],t,.25,.5,.6)       # van pulling in (low whoosh)
    elif kd=='talk':   # character blips while someone talks (tag = seconds); pitch from the speaker id
        h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 2.0;f0={'ins':150,'rep':230}.get(e.get('who') or e.get('id'),190);
        for k in range(int(L*5.5)):
            tb=t+k/5.5+(.04 if k%3==1 else 0);n=int(.07*SR);x=np.arange(n)/SR;fq=f0*(1+.12*((k*7)%5-2)/2);put((np.sign(np.sin(2*np.pi*fq*x))*.5+np.sin(2*np.pi*fq*2*x)*.3)*np.exp(-x*25)*.35,tb,.5)
    elif kd=='door':put(S['door'],t-.6,.5)           # ambulance side door (peak at .68 s)
    elif kd=='squeak':put(S['skid'][:int(.3*SR)],t,.025,1.6)   # rubber blade squeak on glass
    elif kd=='scuff':put(S['skid'][:int(.22*SR)],t,.06)   # shoe scuffs the kerb
    elif kd=='flutter':put(S['flutter'],t-.1,.3)   # sparrows burst off the roof
    elif kd=='dogshake':[put(S['dogshake'],t+o_-.3,.22) for o_ in (0,.45)];put(S['water'][int(.5*SR):int(1.6*SR)],t,.06)   # fur flaps + spray
    elif kd=='snowhit':put(S['snowhit'],t-.44,.45)   # powder crunch on the coat (peak .44 s)
    elif kd=='sbthrow':put(S['wh'][:int(.35*SR)],t-.05,.08)   # light snowball throw swish
    elif kd=='wclick':put(S['w_click'],t,1.0);duck.append((t-.05,t+.4))   # pocket-watch CLICK: the real lid click alone, music drops out under it (a shimmer layer made it read as a record scratch)
    elif kd=='wtick':put(S['w_tick'],t,.4)            # second hand tick
    elif kd=='adapted':put(PW('pw_shieldhit'),t,.25,1.3,.6);put(S['w_tick'],t+.05,.35)   # an adapted hit breaks harmlessly
    elif kd=='kbolt':h=e.get('h');L=float(h) if isinstance(h,(int,float)) else .6;put(S['zap'],t,.55 if e['g']>2 else .3);[put(S['zap'],t+x,.18,1.3+.2*(i%2),.12) for i,x in enumerate(np.arange(.12,L,.11))];(put(S['thunder'][:int(1.5*SR)],t+.05,.25,1.0) if e['g']>2 else None);duck.append((t,t+.12))   # lightning: crack + crackle (+ a thunder tail on a real hit)
    elif kd=='kgrav':put(S['boom'],t+.3,.35 if e['g']>2 else .18,.55);put(PW('pw_hum'),t,.08,.5,.5);duck.append((t+.3,t+.5))   # gravity: low pressure thump
    elif kd=='kfused':h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 1.6;put(PW('pw_blast'),t,.5,.8);put(S['fire'][:int(L*SR)],t,.25,.9,L);put(PW('pw_hum'),t,.12,.45,L);duck.append((t,t+.25))   # fused beam: blast + fire roar + low hum
    elif kd=='kfloat':put(PW('pw_hum'),t,.05,.7,1.2)   # gentle gravity lift
    elif kd=='gshatter':put(S['smash'],t,.5,1.15);put(S['clank'],t+.02,.3,1.3);[put(S['clink'],t+.35+i*.23,.22-.03*i,1.1+.15*i) for i in range(5)];duck.append((t,t+.25))   # gauntlet bursts: metal smash, then shards and gems tinkling as they land
    elif kd=='stars':[put(S['k_ping'],t+i*2.19,.10+.012*i,1.0+.06*i) for i in range(8)]   # one soft ping per doubling of the lights
    elif kd=='gclang':put(S['clank'],t,.7 if e['g']>2 else .45,.7);put(S['b1'],t,.35,.8);duck.append((t,t+.1))   # iron gate hit / slammed shut: heavy low clank
    elif kd=='gcreak':c=S['creak'][int(1.25*SR):int(2.25*SR)].copy();n=int(.15*SR);c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);put(c,t,.4,.8)   # gate hinge creak (lower than the sign)
    elif kd=='fcrack':put(S['smash'],t,.35,1.3)   # stone basin cracks
    elif kd=='fburst':put(S['burst'],t,.6);put(S['water'],t+.05,.45,1.0,1.8);duck.append((t,t+.2))   # fountain bursts: water blast + spray
    elif kd=='pillar':put(S['b2'],t,.6,.85);put(S['smash'],t+.01,.3,.75);put(S['crumbs'],t+.15,.35,.8)   # body into a stone pillar + dust and chips
    elif kd=='kphit':put(S['b1'],t,.6);put(S['clank'],t+.01,.5,1.1);duck.append((t,t+.1))   # fist on a brass Keeper
    elif kd=='scan':put(PW('pw_charge'),t,.07,1.5,.6)       # visor scan sweep: a thin rising whine
    elif kd=='ping':put(S['k_ping'],t,.35)                  # scan lock: real device beep
    elif kd=='jam':[put(S['k_ping'],t+k*.11,.12,.7+.3*((k*7)%3),.06) for k in range(int(e.get('h',1.5)/.11))]   # HUD static: broken beeps
    elif kd=='proj':put(PW('pw_hum'),t,.03,.7,min(4.0,e.get('h',3)))   # projection: a low unsteady hum
    elif kd=='kswap':put(PW('pw_shieldon'),t,.35,1.2);put(PW('pw_spell'),t+.3,.06,1.4,.6)   # core swap: crystalline hum
    elif kd=='bell':put(S['k_bell'],t,1.0);duck.append((t,t+.6))   # the tower bell: BONG
    elif kd=='flash':put(S['k_shutter'],t-.03,.8)            # camera shutter on the flash
    elif kd=='scrap':put(S['clank'],t,.7);put(S['smash'],t+.02,.35,1.2);put(S['clank'],t+.25,.35,.8);duck.append((t,t+.12))   # Keeper falls apart: metal clank + debris
    elif kd=='lantern':put(S['clink'],t,.18,.8)          # lantern eye switches on (a sped-up hum here made true-peak overs)
    elif kd=='skycrack':put(S['ice'],t,.32,.7);put(PW('pw_charge'),t+.2,.1,.6,1.2)   # the sky cracks like glass (ice crack slowed), low swell
    elif kd=='stairs':[put(PW('pw_spell'),t+k*.08,.04,1.0+k*.05,.15) for k in range(10)]   # each light step chimes as it folds down
    elif kd=='step':put(S['clink'],t,.12,.7)               # boot on a light step
    elif kd=='coin':put(S['coin'],t,.18)   # coin into the guitar case
    elif kd=='guitar':   # busker: C-G-Am-F strummed from one nylon-guitar note (A3) resampled per string, D-DU-UDU pattern at 96 bpm
        h=e.get('h');L=float(h) if isinstance(h,(int,float)) else 8.0;g0=S['guitar'];bt=60/96
        CH=[[130.8,164.8,196.0,261.6,329.6],[98.0,123.5,146.8,196.0,246.9],[110.0,164.8,220.0,261.6,329.6],[87.3,130.8,174.6,220.0,261.6]]
        def strum(fr,tt,amp,up):
            for j,f in enumerate(fr[::-1] if up else fr):
                r=f/220.0;n=int(len(g0)/r);x=np.interp(np.arange(n)*r,np.arange(len(g0)),g0);x=x[:int(1.6*SR)];x[-int(.2*SR):]*=np.linspace(1,0,int(.2*SR));put(x,tt+j*.012,amp)
        pat=[(0,1,0),(1,.8,0),(1.5,.45,1),(2.5,.45,1),(3,.8,0),(3.5,.45,1)];b=0
        while b*4*bt<L:
            for o_,a_,u_ in pat:
                tt=t+(b*4+o_)*bt
                if tt<t+L:strum(CH[b%4],tt,.035*a_,u_)
            b+=1
    elif kd=='carlock':[put(S['xbeep'][:int(.09*SR)],t+o,.1) for o in (0,.23)]   # lock chirp-chirp with the blinkers
    elif kd=='carroll':put(S['skid'][:int(.5*SR)],t+2.4,.05)   # soft tyre squeak as it stops
    elif kd=='cardflip':put(S['page'],t,.12);put(S['highfive'],t+.5,.04)   # card turned, taps the glass
    elif kd=='grip':put(S['highfive'],t,.07)   # palms meet in a handshake
    elif kd=='pat':[put(S['highfive'],t+k*.44,.12) for k in (0,1)]   # two soft back pats in a hug
    elif kd=='ring':put(S['ring'],t,.3)             # phone ringing before a call
    elif kd=='slipfx':put(S['skid'][:int(.35*SR)],t,.25);put(S['fall'],t+.42,.5)   # slip squeak then body thump
    elif kd=='bounce':[put(S['bounce'],t+o,.35*g) for o,g in ((0,1),(.33,.7),(.62,.45))]   # ball bouncing away
    elif kd=='splash':put(S['water'][:int(.7*SR)],t,.45)   # car splash through a puddle
    elif kd=='sneeze':put(S['sneeze'],t-.03,.3)   # extra sneezes
    elif kd=='creak':c=S['creak'][int(1.25*SR):int(2.25*SR)].copy();n=int(.15*SR);c[:n]*=np.linspace(0,1,n);c[-n:]*=np.linspace(1,0,n);put(c,t,.18)   # hanging sign creak (peak of the hinge take)
    elif kd=='doorbell':put(S['doorbell'],t,.25)   # ding dong
    elif kd=='sweep':put(S['sweep'],t,.2)   # broom stroke
    elif kd=='page':put(S['page'],t,.16)   # newspaper page turn
    elif kd=='crumbs':put(S['crumbs'],t,.12)   # crumbs from a paper bag
    elif kd=='xbeep':put(S['xbeep'][:int(.2*SR)],t,.12)   # crossing signal tick
    elif kd=='shutter':x=S['shutter'][:int(2.7*SR)].copy();n=int(.25*SR);x[-n:]*=np.linspace(1,0,n);put(x,t,.35)   # roller shutter
    elif kd=='horn':put(S['horn'],t,.4)             # car horn
    elif kd=='shopbell':put(S['shopbell'],t,.3)     # shop door bell
    elif kd=='bark':put(S['bark'],t,.35)             # small dog bark
    elif kd=='mail':put(S['mail'],t,.4)             # letter into the post-box slot
    elif kd=='bell':put(S['bell'][:int(1.2*SR)],t,.35)   # bicycle bell (first ring)
    elif kd=='skate':
        h=e.get('h');L=int(SR*(float(h) if isinstance(h,(int,float)) else 3));a=np.tile(S['skate'],L//len(S['skate'])+1)[:L].copy();f=min(len(a),int(.4*SR));a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);put(a,t,.22)   # wheels roll for the ride
    elif kd=='cloth':put(S['dogshake'][:int(.25*SR)],t,.12)   # small fabric rustle (hat set straight)
    elif kd=='clink':put(S['clink'],t,.35)   # cup set down on its saucer
    elif kd=='rustle':put(S['rustle'],t,.4)   # leaves lifted in a whirl
    elif kd=='gust':put(S['gust'],t-.3,.5)          # wind gust (paper tumbles)
    elif kd=='skid':put(S['skid'],t,.22)          # vehicle braking (page pushes it when the skid starts)
    elif kd=='smash':put(S['smash'],t,.4)         # plant pot smashed
    elif kd=='clank':put(S['clank'],t,.35)          # ladder set against the wall
    elif kd=='siren':put(S['siren'],t,.45)            # fire truck arriving
    elif kd=='burst':put(S['burst'],t,.8);put(S['b2'],t+.02,.4,.7)   # hydrant cap pops off
    elif kd=='steam':put(S['steam'],t,.6,1.0,1.2)    # fire going out
    elif kd=='beamclash':put(S['boom'],t,.5,.8,1.2);put(S['zap'],t,.4,.8,1.0);duck.append((t,t+e.get('fz',0)+.3))
# ---- music bus: real licensed tracks named by the demo (MUSIC=[[t, name, gain dB], ...] -> assets/music/<name>.*),
# looped with 1.5 s crossfades and faded out over the last 2.4 s; a fight demo with no MUSIC falls back to the old
# kick/hat bed (temporary, until its track is sourced); calm demos get no music rather than a fight beat.
MUSDIR=os.environ.get('FF_MUSIC',os.path.join(SFX,'..','music'));L=ev['frames']/30
def music_track(name):
    for ext in ('.mp3','.ogg','.wav','.flac'):
        f=os.path.join(MUSDIR,name+ext)
        if os.path.exists(f):return load(f)
    print('music: missing',name,'in',MUSDIR);return None
def loop_to(a,n,xf):
    """a looped to n samples with xf-sample crossfades at each seam"""
    if len(a)>=n:return a[:n].copy()
    xf=min(xf,len(a)//3);out=a.copy()
    while len(out)<n:out=np.concatenate([out[:-xf],out[-xf:]*np.linspace(1,0,xf)+a[:xf]*np.linspace(0,1,xf),a[xf:]])
    return out[:n].astype(np.float32)
assert len(loop_to(np.ones(100,np.float32),350,10))==350 and abs(loop_to(np.ones(100,np.float32),350,10)-1).max()<1e-6   # seams sum to unity
mus=np.zeros(N,np.float32);plan=ev.get('music') or []
for j,(t0,name,gdb) in enumerate(plan):
    t1=plan[j+1][0] if j+1<len(plan) else L;a=music_track(name)
    if a is None or name=='none':continue
    xf=int(1.5*SR);n=min(int((t1-t0+(1.5 if j+1<len(plan) else 0))*SR),N-int(t0*SR));out=loop_to(a,n,xf)
    rms=np.sqrt(np.mean(out**2))+1e-9;out=out*(.056/rms)*10**(gdb/20)   # every track to the same bed level (5 dB under the old .1: effects must stand clear of it), then the demo's trim (dB)
    fi=min(int(.8*SR),n);out[:fi]*=np.linspace(0,1,fi)
    if j+1<len(plan) and n>xf:out[-xf:]*=np.linspace(1,0,xf)   # crossfade into the next cue
    i0=int(t0*SR);mus[i0:i0+n]+=out
if not plan and any(e['k'] in ('hit','clash','swish') for e in ev['log']):   # temporary fight fallback
    for b in np.arange(0.0,L-2.5,.375):
        i=int(b*SR);n=int(.18*SR);x=np.arange(n)/SR
        mus[i:i+n]+=np.sin(2*np.pi*(55+60*np.exp(-x*30))*x)*np.exp(-x*18)*.3
        j=int((b+.1875)*SR);h=np.random.default_rng(int(b*10)).standard_normal(int(.04*SR))*np.exp(-np.arange(int(.04*SR))/SR*90)*.05;mus[j:j+len(h)]+=h
fs=int((L-2.4)*SR);mus[fs:]*=np.linspace(1,0,N-fs)
# ---- ambience bed: AMBI=[name, gain dB] from the demo (a real street recording under the whole scene, never ducked)
ab=ev.get('ambi')
if ab:
    a=music_track(ab[0])
    if a is not None:
        b=loop_to(a,N,int(2*SR));b=b*(.03/(np.sqrt(np.mean(b**2))+1e-9))*10**(ab[1]/20);f=int(1.0*SR);b[:f]*=np.linspace(0,1,f);b[-f:]*=np.linspace(1,0,f);amb+=b
# ---- ducking: hard drop through hit-stops (duck list) + sidechain: music follows the sfx bus down by up to 8 dB
env=np.ones(N,np.float32)
for a,b in duck:
    i,j=int(a*SR),int(b*SR);env[i:j]=0.08;r=int(.15*SR);env[j:j+r]=np.minimum(env[j:j+r],np.linspace(.08,1,len(env[j:j+r])))
hop=int(.01*SR);fr=np.sqrt(np.convolve(mix**2,np.ones(int(.05*SR))/int(.05*SR),'same')[::hop])+1e-9
db=20*np.log10(fr);red=np.clip((db+30)/12,0,1)*10   # sfx above -30 dBFS starts pulling the music, full 10 dB at -18
sm=np.zeros_like(red);g=0
for i,v in enumerate(red):g=v if v>g else g+(v-g)*(hop/SR)/.3;sm[i]=g   # instant attack, 300 ms release
sc=10**(-np.repeat(sm,hop)[:N]/20);sc=np.pad(sc,(0,max(0,N-len(sc))),constant_values=1)
mix=mix+amb*.9+mus*env*sc
# ---- master: gain to -14 LUFS integrated (YouTube's reference), true-peak limiter at -1.5 dBTP, re-measure and trim
# twice (sparse street mixes are peaky: plain normalisation would stop at the peak ceiling, several LU short)
import tempfile
def meas(path):
    m=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i',path,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=float(m[m.rfind('I:'):].split()[1]);P=float(m[m.rfind('Peak:'):].split()[1]);return I,P
tmp=tempfile.mkdtemp();raw=os.path.join(tmp,'raw.f32');mix.astype(np.float32).tofile(raw);cur=raw
if np.abs(mix).max()>0:
    I0,P0=meas(raw);gain=-14-I0
    for k in range(5):
        nxt=os.path.join(tmp,f'm{k}.f32')
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',raw,'-af',f'volume={gain:.2f}dB,alimiter=limit={10**(-3.0/20):.4f}:attack=1:release=60:level=disabled:asc=1','-f','f32le','-ar',str(SR),'-ac','1',nxt],check=True)
        I,Pk=meas(nxt);cur=nxt
        if abs(I+14)<=.4:break
        gain+=-14-I
    print(f'master: in {I0:.1f} LUFS -> {I:.1f} LUFS, true peak {Pk:.1f} dBTP')
import shutil;shutil.copy(cur,'fight.f32')
