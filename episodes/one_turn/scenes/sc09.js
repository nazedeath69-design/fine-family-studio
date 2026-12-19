// Scene 9 (6:54-8:44): F2, round two. Contacts sit on the mix's SFX cues (output seconds in the comments); at() moves each
// one earlier by the hit-stop frames before it. Coat drop 0, fire parts 6, blocks 12/12.4, body 13, HERO hook 13.6,
// swap tell 20, frost 23, CLICK 28, clash 38, lightning to one knee 46, Mina's rule 51, CLICK 64, visor glow 86.
const L=require('./lib.js');
const sc=L.scene(9,{x:{ins:72,vil:168}});const C=sc.C,T=sc.at;
C.weather(0,{fog:1});C.weather(60,{leaves:1});   // smoke, then the afternoon wind clears it
const hit=(o,m,opt={})=>C.strike(+(T(o)-L.lead(m,opt.spd||1)).toFixed(3),'ins',m,opt);
C.add('min',226,-1,'scared');                                 // at cover by the shop door
C.mood('ins',0,'angry');C.mood('vil',0,'neutral');C.guard('vil',0);C.guard('ins',1.2);
C.cores([[0,0xff5a2a],[21,0x9fe6ff],[37,0xfff07a],[80,0xb48cff]]);   // fire, frost, lightning, gravity (each swap: the 2 s white tell)
C.breath(T(5.4),'vil',{res:'adapt'});C.go('ins',T(6.4),130);  // fire parts around him; he keeps walking
hit(12,'punch',{res:'block'});hit(12.4,'cross',{res:'block'});hit(13,'punch',{g:2});hit(13.6,'haymaker',{g:3});   // HERO: the helm turns
C.mood('vil',T(14),'surprised');C.go('vil',T(16),190);C.mood('vil',T(17.5),'angry');C.guard('vil',T(18.5));   // he steps back, first time
C.breath(T(22.6),'vil',{ice:true,g:2});C.mood('ins',T(23.4),'angry');   // frost locks his legs
C.click('ins',T(27.7));C.guard('ins',T(29));
C.dash('ins',T(36.4),150);C.clash(T(38),'punch');C.go('ins',T(39),128);C.go('vil',T(39),196);   // fist vs gauntlet, both slide apart
C.bolt('vil','ins',T(45.95),.6);C.move('ins',T(46.4),'crouch',.25);C.mood('ins',T(46.2),'sad');   // lightning drops him to one knee
C.mood('min',T(50),'sad');C.mood('min',T(58),'neutral');
C.mood('ins',T(62),'angry');C.click('ins',T(63.7));C.guard('ins',T(65));   // CLICK; he stands
C.bolt('vil','ins',T(70),.6,{adapt:true});C.go('ins',T(71),150);   // the same bolt, adapted: he walks through it
hit(75,'punch',{res:'block'});hit(76,'cross',{g:2});C.go('vil',T(77),200);C.guard('vil',T(78));
C.mood('vil',T(80),'surprised');C.go('ins',T(82),132);C.guard('ins',T(83));   // Krell, interested, stops fighting
C.mood('vil',T(84),'neutral');C.scan('vil','ins',T(86),{dur:6});C.mood('ins',T(95),'neutral');
sc.talk();
module.exports=L.out(sc,{LOC:'street',GPROPS:[{k:'coat',x:66,t:0.2}],
  DAMAGE:[[0.2,'ins','outfit:shirt'],[0.2,'ins','shirt:0xd9d4c6']],SPECX:{ins:{x:['bbadge']}}});
