// Scene 21 (17:49-18:19): the scar hums and splits into two lights, then more, until the sky fills.
// "How many people are in his world?" "All of them." Hard cut to the title card.
const L=require('./lib.js');
const sc=L.scene(21,{x:{ins:100,vil:400}});const C=sc.C;
C.weather(0,{dawn:1});C.hide('vil',0);
C.add('pip',84,1,'surprised');C.add('min',120,-1,'surprised');C.add('gra',140,-1,'neutral');C.add('dot',60,1,'surprised');C.add('bri',164,-1,'surprised');
C.mood('ins',2,'surprised');C.mood('ins',20,'neutral');C.mood('gra',22,'sad');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STARS:{x:130,y:24,w:200,t0:3,dur:24,n:300},DAMAGE:[[0,'pip','sling']],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
