// Scene 16 (14:34-15:04): 16.1 Mina, Dot, Brick and Gramps run in; Mina kneels to Pip. "I can't do this alone." "You
// never had to." 16.2 Gramps and Fine, both hands on the watch: "Then don't."
const L=require('./lib.js');
const sc=L.scene(16,{x:{ins:54,vil:400},dir:{ins:-1}})   /* R10: Fine faces Pip */;const C=sc.C;
C.weather(0,{night:1,rain:1});
C.add('pip',34,1,'sad');C.move('pip',0,'fall',8);C.move('ins',0,'crouch',.12);C.mood('ins',0,'sad');
C.add('min',262,-1,'scared');C.add('dot',280,-1,'scared');C.add('bri',300,-1,'scared');C.add('gra',320,-1,'sad');
C.go('min',0.3,18,true);C.go('dot',0.6,84,true);C.go('bri',0.9,104,true);C.go('gra',1.6,72);
C.turn('min',3.9);C.move('min',4,'crouch',.15);C.mood('min',11,'sad');C.mood('ins',12,'sad');C.mood('gra',18.4,'neutral');
C.insert(18.8,30,{after:-1,s0:20});   // R16: sooner, so "Then don't." follows Mina without a 5 s hold
                           // 16.2: the watch under both their hands
// camera, from the shot list
C.shot(0,'wide');C.shot(18,'two',{a:'gra',b:'ins',z:2});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),HALL:{x:172,w:120,dust:[]},FOUNTAIN:{x:84,cx:6,crack:0},
  DAMAGE:[[0,'pip','sling'],[0,'ins','dent']],SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
