// Scene 18 (15:54-16:34): 18.1 the cold open again, with full context: "One turn is all I need." 18.2 CLICK, the ring,
// ticking forward. F5: he walks into the fused beam; Pip: "The white light! He's switching!"; the punch on the gauntlet
// (HERO, 36.1): it shatters, the cores scatter, Krell drops to one knee.
const L=require('./lib.js');
const sc=L.scene(18,{x:{ins:96,vil:196}});const C=sc.C,T=sc.at;
C.weather(0,{night:1,rain:1,storm:1});
C.add('pip',22,1,'scared');C.add('min',62,1,'scared');C.go('min',0.3,40,true);   // R8/R10 continuity: from where 17 left her (x 62, back row), back to Pip

C.move('ins',0,'crouch',.22);C.mood('ins',0,'sad');C.mood('ins',4.6,'angry');C.guard('ins',6);
C.mood('vil',0,'angry');C.guard('vil',0);C.cores([[0,0xff5a2a],[31,0xffffff]]);
C.insert(13.6,19.6,{click:14,after:1,s0:20,rain:true});      // 18.2: forward this time
C.fused('vil','ins',20,9,{adapt:true});C.go('ins',20.4,150);  // the beam bends around him
C.mood('pip',30,'excited');C.mood('vil',30.5,'surprised');
// R10 1v1: the cores go white and for two seconds he has nothing, so it is fists: Krell steps in swinging, Fine answers
C.go('vil',30.8,172);C.mood('vil',31.4,'angry');
let t=+(31.7-L.lead('haymaker')).toFixed(3);C.strike(t,'vil','haymaker',{res:'weave'});
t=+(32.5-L.lead('punch')).toFixed(3);C.strike(t,'ins','punch',{g:2});
t=+(33.2-L.lead('kick')).toFixed(3);C.strike(t,'vil','kick',{res:'block'});
t=+(34.0-L.lead('elbow')).toFixed(3);C.strike(t,'ins','elbow',{g:2});
t=+(34.7-L.lead('punch')).toFixed(3);C.strike(t,'vil','punch',{res:'parry'});   // his last swing knocked off line: the opening
const tc=+(T(36.1)-.5*(1/.3-1)).toFixed(3);sc.slow=[+(tc-.5).toFixed(3),tc,.3];   // slow-motion ramp: the last 0.5 s before contact at 0.3x
C.strike(+(tc-L.lead('cross')).toFixed(3),'ins','cross',{g:3});   // HERO: the gauntlet shatters
C.move('vil',T(37.4),'crouch',.2);C.mood('vil',T(37.4),'sad');C.mood('ins',T(38),'neutral');
// camera (18.1, F5): the cold-open framing with a slow push, track as he walks into the beam, Pip's line, push through the slow-motion, wide after
C.shot(0,'push',{who:'ins',z0:1,z1:1.1,d:13});C.shot(20,'track',{a:'ins',b:'vil',ok:1});C.shot(26,'two',{a:'ins',b:'vil',ok:1});
C.shot(29.6,'single',{who:'pip',z:2,ok:1});C.shot(31.6,'two',{a:'ins',b:'vil',ok:1});C.shot(+(tc-.6).toFixed(2),'push',{x:170,z0:1.6,z1:2,d:3});C.shot(T(37),'wide',{ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),GSHATTER:{who:'vil',t:tc},DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
