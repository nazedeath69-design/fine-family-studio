// Scene 9 (6:54-8:44): F2, round two. Contacts sit on the mix's SFX cues (output seconds in the comments); at() moves each
// one earlier by the hit-stop frames before it. Coat drop 0, fire parts 6, blocks 12/12.4, body 13, HERO hook 13.6,
// swap tell 20, frost 23, CLICK 28, clash 38, lightning to one knee 46, Mina's rule 51, CLICK 64, visor glow 86.
const L=require('./lib.js');
const sc=L.scene(9,{x:{ins:72,vil:168}});const C=sc.C,T=sc.at;
C.weather(0,{fog:1});C.weather(60,{leaves:1});   // smoke, then the afternoon wind clears it
const hit=(o,m,opt={})=>C.strike(+(T(o)-L.lead(m,opt.spd||1)).toFixed(3),'ins',m,opt);
C.add('min',226,-1,'scared');                                 // at cover by the shop door
C.mood('ins',0,'angry');C.mood('vil',0,'neutral');C.guard('vil',0);C.guard('ins',1.2);
C.S.vil=C.S.vil.filter(r=>r[0]>0);C.S.vil.push([0,'idle',168,1],[0.5,'guard',168,-1]);   // R8 continuity: Krell still faces Mina from 8b, then turns on Fine
C.cores([[0,0xff5a2a],[21,0x9fe6ff],[37,0xfff07a],[80,0xb48cff]]);   // fire, frost, lightning, gravity (each swap: the 2 s white tell)
C.breath(T(5.4),'vil',{res:'adapt'});C.go('ins',T(6.4),130);  // fire parts around him; he keeps walking
hit(12,'punch',{res:'block'});hit(12.4,'cross',{res:'block'});hit(13,'punch',{g:2});hit(13.6,'haymaker',{g:3});   // HERO: the helm turns
C.mood('vil',T(14),'surprised');C.go('vil',T(16),190);C.mood('vil',T(17.5),'angry');C.guard('vil',T(18.5));   // he steps back, first time
C.X.ins=146.8;   // where the flurry left him (track), so the frost rows do not snap
// R6: Krell answers at once - a cross Fine slips, and Fine's body kick lands in the opening (on the beat)
C.go('vil',T(18.6),178);C.strike(sc.on(19.4,'cross'),'vil','cross',{res:'weave'});C.strike(sc.on(19.85,'kick'),'ins','kick',{g:2});C.go('vil',T(20.6),190);C.guard('vil',T(21.2));
C.breath(T(22.6),'vil',{ice:true,g:2});C.mood('ins',T(23.4),'angry');   // frost locks his legs
C.click('ins',T(27.7));C.guard('ins',T(29));
// exchange after the frost: Krell comes to him now - Fine weaves under the cross, parries the haymaker and answers into the opening
C.X.ins=136;C.go('vil',T(29.6),176);C.guard('vil',T(30.6));
C.strike(+(T(31.2)-L.lead('cross')).toFixed(3),'vil','cross',{res:'weave'});C.strike(+(T(32.4)-L.lead('haymaker')).toFixed(3),'vil','haymaker',{res:'parry'});
hit(33.1,'punch',{g:1});C.X.ins=112;C.go('vil',T(34.2),190);C.guard('vil',T(35.2));
C.dash('ins',T(36.4),150);C.clash(T(38),'punch');C.go('ins',T(39),128);C.go('vil',T(39),196);   // fist vs gauntlet, both slide apart
// R6: Krell presses: spinning kick over Fine's head, Fine's uppercut, Krell's elbow back - then they part for the lightning
C.go('vil',T(39.6),164);C.strike(sc.on(41.2,'spinkick'),'vil','spinkick',{res:'duck'});C.strike(sc.on(41.9,'uppercut'),'ins','uppercut',{g:2});
C.strike(sc.on(42.6,'elbow'),'vil','elbow',{g:2});C.trade(sc.on(43.0,'punch')+L.lead('punch'),[['ins','punch','block'],['vil','cross','weave'],['ins','kick','hit',1],['vil','punch','parry']]);C.go('vil',T(44.8),196);C.go('ins',T(44.9),128);   // R12: they keep trading on the beat before parting for the lightningC.guard('ins',T(45.6));
C.bolt('vil','ins',T(45.95),.6);C.move('ins',T(46.4),'crouch',.25);C.mood('ins',T(46.2),'sad');   // lightning drops him to one knee
C.mood('min',T(50),'sad');C.mood('min',T(58),'neutral');
C.mood('ins',T(62),'angry');C.click('ins',T(63.7));C.guard('ins',T(65));   // CLICK; he stands
C.bolt('vil','ins',T(70),.6,{adapt:true});C.go('ins',T(71),150);   // the same bolt, adapted: he walks through it
hit(75,'punch',{res:'block'});hit(76,'cross',{g:2});C.go('vil',T(76.8),188);C.guard('vil',T(77.6));
// he catches Krell's answer, and the haymaker sends Krell into the clockmaker's wall: the shopfront breaks (no building falls)
C.strike(+(T(78.4)-L.lead('cross')).toFixed(3),'vil','cross',{res:'catch'});
const fly=C.throwInto(+(T(79.3)-L.lead('haymaker')).toFixed(3),'ins','haymaker',{bx:216,bw:22,bh:60,power:.9,air:10,dur:.45,iy:-20});
C.X.vil=230;C.move('vil',+(fly.land+1.2).toFixed(2),'getup',1);C.guard('vil',+(fly.land+2.2).toFixed(2));   // the slam bounces him ~8 px further: get up from there
C.mood('min',+(fly.land).toFixed(2),'scared');C.mood('min',+(fly.land+3).toFixed(2),'neutral');C.go('vil',+(fly.land+2.4).toFixed(2),196);C.guard('vil',+(fly.land+3.4).toFixed(2));
C.mood('vil',T(81),'surprised');C.go('ins',T(82),132);C.guard('ins',T(83));   // Krell, interested, stops fighting
C.mood('vil',T(84),'neutral');C.scan('vil','ins',T(86),{dur:6});C.mood('ins',T(95),'neutral');
// camera (F2): two at the stare-down, a face beat on Fine, track through the flurry, face on Fine for the hook, wide for the frost,
// floor on the frozen feet, track for the clash, face on Krell before the lightning, wide, Mina's line single, hero on the CLICK, wide after
C.shot(0,'two',{a:'ins',b:'vil'});C.shot(T(3.6),'face',{who:'ins',ok:1});C.shot(T(4.4),'track',{a:'ins',b:'vil',ok:1});
C.shot(T(13.1),'face',{who:'ins',ok:1});C.shot(T(13.55),'two',{a:'ins',b:'vil',ok:1});C.shot(T(21.5),'wide',{ok:1});C.shot(T(24.2),'floor',{who:'ins',ok:1});
C.shot(T(26.4),'push',{who:'ins',z0:1.3,z1:1.6,d:4});C.shot(T(30.4),'track',{a:'ins',b:'vil',ok:1});C.shot(T(45.3),'face',{who:'vil',ok:1});C.shot(T(45.9),'wide',{ok:1});
C.shot(T(50.6),'single',{who:'min',ok:1});C.shot(T(56),'wide',{ok:1});C.shot(T(62.6),'hero',{who:'ins',ok:1});C.shot(T(66),'wide',{ok:1});
C.shot(T(74.4),'track',{a:'ins',b:'vil',ok:1});C.shot(+(fly.tc-.2).toFixed(2),'wide',{ok:1});C.shot(T(86),'two',{a:'ins',b:'vil',ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',RUIN:L.ruin(2,[[44,-34,22],[38,-76,20],[48,-100,14]]),GPROPS:[{k:'coat',x:66,t:0.2}],
  DAMAGE:[[0.2,'ins','outfit:shirt'],[0.2,'ins','shirt:0xd9d4c6']],SPECX:{ins:{x:['bbadge']}}});
