// Scene 20 (17:14-17:49): morning, clear, puddles. 20.1 townsfolk sweep, the Mayor, the Guard still on the lamppost:
// "Can someone get me down?" Brick lifts him down: "Sorry." 20.2 "So... partners?" The magnifying glass. "Partners."
// 20.3 Gramps with the watch: the second hand ticks backwards once. He says nothing.
const L=require('./lib.js');
const sc=L.scene(20,{x:{ins:60,vil:400}});const C=sc.C;
C.weather(0,{dawn:1});C.hide('vil',0);
C.add('gua',148,-1,'embarrassed');C.add('may',204,-1,'happy');C.add('stu',226,-1,'neutral');C.lane('may',0,-.5,.01);C.lane('stu',0,-1,.01);/* R9: NPC depth lanes */C.add('bri',112,1,'happy');
C.add('pip',80,-1,'happy');C.add('min',22,1,'neutral');C.add('gra',36,1,'neutral');
C.lift('gua',[[0,-52],[10.6,-52],[12,0]],{glow:false});C.go('bri',9.6,136);C.mood('bri',12,'embarrassed');   // R14: the Guard stands on the lamppost cap (LAMPS)
C.mood('pip',17,'happy');C.mood('ins',22,'happy');C.mood('min',24,'happy');
C.insert(27,35,{after:-1,s0:20});                             // 20.3 the watch: one tick backwards
// camera, from the shot list
C.shot(0,'wide');C.shot(15,'two',{a:'ins',b:'pip',z:1.8});C.shot(27,'single',{who:'gra',z:2.4,ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'home',LAMPS:[[147,52]],RUIN:L.ruin(1),HOLDS:[{who:'ins',k:'magnifier',t0:18}],DAMAGE:[[0,'ins','bandage'],[0,'pip','sling']],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
