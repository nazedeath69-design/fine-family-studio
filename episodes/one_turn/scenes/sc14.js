// Scene 14 (12:29-13:34): town hall plaza, 11:40 p.m., steady rain. 14.1 Fine walks in alone; Keepers at the edges,
// Krell on the steps: "You came alone." F3: lightning, frost, fire, all adapted; a flurry up the steps; the pin
// against the pillar (HERO); "It's over." "Look behind you." Contacts sit on the mix cues (output seconds).
const L=require('./lib.js');
const sc=L.scene(14,{x:{ins:-20,vil:190}});const C=sc.C,T=sc.at;
const hit=(o,m,opt={})=>C.strike(+(T(o)-L.lead(m,opt.spd||1)).toFixed(3),'ins',m,opt);
C.weather(0,{night:1,rain:1});
C.add('kp1',16,1,'angry');C.add('kp2',212,-1,'angry');C.fly('kp2',2,'takeoff');[3,4,5,6].forEach(t=>C.move('kp2',t,'hover'));C.fly('kp2',7,'land');C.go('kp2',8.2,46);C.lane('kp2',8.2,-1,.8);   /* R10: out of the duel's line: back lane, behind Fine's side */   // R7: a Keeper rises on its jets over the plaza and settles again - they can fly
C.go('ins',0.5,100);C.mood('ins',0,'angry');C.mood('vil',0,'happy');C.guard('vil',8);C.guard('ins',10);C.go('ins',12.4,112);   // R7: "Then let's finish this." (10.8) - a step in
C.cores([[0,0xffe14a],[22.5,0x9fe6ff],[29.5,0xff5a2a]]);
C.bolt('vil','ins',T(17.95),.6,{adapt:true});
C.dash('ins',T(19.4),172);hit(20.3,'punch',{res:'parry'});hit(20.9,'cross',{res:'weave'});   // R10: Fine rushes the steps through the smoke; Krell slaps the jab off line, slips the cross
C.knockFly(+(T(21.7)-L.lead('haymaker')).toFixed(3),'vil','haymaker',{dist:56,dur:.7,g:3,crash:{y:-6},getup:.6});C.mood('vil',T(22.4),'happy');   // ...and backhands him down the plaza
C.breath(T(25.6),'vil',{ice:true,res:'adapt'});C.dash('ins',T(27.4),174);   // R12: second rush, and this time they stand and trade on the beat
C.trade(sc.on(28.2,'punch')+L.lead('punch'),[['ins','punch','block'],['vil','cross','weave'],['ins','elbow','parry'],['vil','punch','block'],['ins','kick','hit',1],['vil','haymaker','weave'],['ins','uppercut','block'],['vil','knee','hit',2]]);
C.go('ins',T(31.6),120);   // the knee to the ribs ends it: Fine backs off before the fire
C.breath(T(32.6),'vil',{res:'adapt'});
C.go('ins',T(34),160);C.groundPound(T(36.0),'vil',{res:'flip'});C.dash('ins',T(37.7),160);   // R12: Krell slams the gauntlet into the steps, the shockwave rolls out, Fine backflips over it and dashes straight back in
C.mood('vil',T(35),'surprised');
hit(39,'punch',{res:'block'});hit(39.5,'kick',{res:'block'});hit(40,'uppercut',{g:2});hit(40.6,'cross',{g:2});hit(41.3,'elbow',{g:1});   // R6: jab, low kick, uppercut, cross, elbow (the mix's hit cues)
C.X.ins=171;C.X.vil=219;   // where the flurry's knockback left them (track), so the new rows do not snap
C.strike(+(T(41.9)-L.lead('haymaker')).toFixed(3),'vil','haymaker',{res:'parry'});   // Krell's answer, knocked high by the forearm
C.go('vil',T(42.7),206);C.strike(sc.on(44.6,'highkick'),'vil','highkick',{res:'duck'});C.go('ins',T(47),182);   // R6: Krell's high kick from the step, Fine ducks it                  // up the steps after him
hit(51,'haymaker',{g:3});C.mood('vil',T(51.4),'angry');C.guard('ins',T(53));   // HERO: pinned to the pillar
C.mood('ins',T(56),'neutral');C.mood('vil',T(59.6),'happy');
// camera (14.1, F3): plaza master, two at the stare-down, track through the adapting and up the steps, face on Fine for the pin, two held
C.shot(0,'wide');C.shot(T(15),'two',{a:'ins',b:'vil'});C.shot(T(17.4),'track',{a:'ins',b:'vil',ok:1});C.shot(T(50.0),'face',{who:'ins',ok:1});   // R8 strobe QC: the dark face insert starts 1 s before the hit, so dark->bright and the impact frame do not stack into 4 flashes in 1 s
C.shot(T(51.05),'two',{a:'ins',b:'vil',z:1.6,ok:1});
[22.5,29.5].forEach(t=>{C.shot(t-.05,'face',{who:'vil',ok:1});C.shot(t+.9,'track',{a:'ins',b:'vil',ok:1});});   // R15: tight insert on each core swap (the tell Dot called), then back to the track
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),HALL:{x:172,w:120,dust:[[T(51.1),0]]},STAND:[{who:'vil',t0:0},{who:'ins',t0:T(37)}],
  SPECX:{ins:{x:['bbadge']}}});
