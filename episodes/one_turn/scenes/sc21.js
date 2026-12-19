// Scene 21 (17:49-18:19): the scar hums and splits into two lights, then more, until the sky fills.
// "How many people are in his world?" "All of them." Hard cut to the title card.
const L=require('./lib.js');
const sc=L.scene(21,{x:{ins:100,vil:400}});const C=sc.C;
C.weather(0,{dawn:1});   // same morning as scene 20
C.hide('vil',0);
C.add('dot',36,1,'surprised');C.add('pip',68,1,'surprised');C.add('min',132,-1,'surprised');C.add('gra',162,-1,'neutral');C.add('bri',196,-1,'surprised');
C.mood('ins',2,'surprised');C.mood('ins',20,'neutral');C.mood('gra',22,'sad');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'home',RUIN:L.ruin(1),OVERLOOK:{t0:12,t1:30.5,dawn:1,calm:1,stars:1},STARS:{x:120,y:30,w:236,h:46,t0:3,dur:24,n:300,big:1},DAMAGE:[[0,'pip','sling']],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
