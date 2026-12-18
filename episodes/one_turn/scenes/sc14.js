// Scene 14 (12:29-13:34): town hall plaza, 11:40 p.m., steady rain. 14.1 Fine walks in alone; Keepers at the edges,
// Krell on the steps: "You came alone." F3: lightning, frost, fire, all adapted; a flurry up the steps; the pin
// against the pillar (HERO); "It's over." "Look behind you." Contacts sit on the mix cues (output seconds).
const L=require('./lib.js');
const sc=L.scene(14,{x:{ins:-20,vil:190}});const C=sc.C,T=sc.at;
const hit=(o,m,opt={})=>C.strike(+(T(o)-L.lead(m,opt.spd||1)).toFixed(3),'ins',m,opt);
C.weather(0,{night:1,rain:1});
C.add('kp1',16,1,'angry');C.add('kp2',238,-1,'angry');
C.go('ins',0.5,100);C.mood('ins',0,'angry');C.mood('vil',0,'happy');C.guard('vil',8);C.guard('ins',10);
C.cores([[0,0xffe14a],[22.5,0x9fe6ff],[29.5,0xff5a2a]]);
C.bolt('vil','ins',T(17.95),.6,{adapt:true});
C.breath(T(25.6),'vil',{ice:true,res:'adapt'});C.breath(T(32.6),'vil',{res:'adapt'});
C.go('ins',T(34),160);C.mood('vil',T(35),'surprised');
hit(39,'punch',{res:'block'});hit(39.5,'cross',{res:'block'});hit(40,'punch',{g:2});hit(40.6,'cross',{g:2});hit(41.3,'punch',{g:1});
C.go('vil',T(42),206);C.go('ins',T(47),182);                  // up the steps after him
hit(51,'haymaker',{g:3});C.mood('vil',T(51.4),'angry');C.guard('ins',T(53));   // HERO: pinned to the pillar
C.mood('ins',T(56),'neutral');C.mood('vil',T(59.6),'happy');
sc.talk();
module.exports=L.out(sc,{LOC:'street',HALL:{x:172,w:96,dust:[[T(51.1),0]]},STAND:[{who:'vil',t0:0},{who:'ins',t0:T(37)}],
  SPECX:{ins:{x:['bbadge']}}});
