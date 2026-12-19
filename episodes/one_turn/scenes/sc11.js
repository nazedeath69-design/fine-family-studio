// Scene 11 (9:44-10:54): living room, evening. 11.1 Fine on the sofa with bandaged hands, Mina standing: "How long?"
// ... "That's what a target is." 11.2 Pip at the doorway, listening unseen; he takes off the paper hat.
const L=require('./lib.js');
const sc=L.scene(11,{x:{ins:104,vil:400}});const C=sc.C;
C.weather(0,{dusk:1});
C.add('min',150,-1,'sad');C.add('pip',262,-1,'neutral',{show:49});
C.sit('ins',0,104);C.mood('ins',0,'sad');C.mood('min',4,'angry');C.mood('min',11,'sad');C.mood('ins',15,'sad');
C.mood('min',21,'angry');C.mood('min',30,'sad');C.mood('ins',38,'neutral');
C.go('pip',50,226);C.mood('pip',52,'sad');C.mood('pip',60,'sad');
// camera, from the shot list
C.shot(0,'push',{who:'ins',z0:1.3,z1:1.43,d:50});C.shot(50,'single',{who:'pip',z:1.6});
sc.talk();
module.exports=L.out(sc,{LOC:'livingroom',DAMAGE:[[0,'ins','bandage'],[0,'ins','outfit:shirt'],[0,'ins','shirt:0xd9d4c6'],[60,'pip','hat:']],
  SPECX:{pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
