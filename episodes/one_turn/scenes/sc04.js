// Scene 4 (2:00-3:14): walk to school. 4.1 Brick and the sofa bump the lamppost ("Sorry. Sorry."),
// 4.2 Dot jogs in with the spinning compass ("A case!"), 4.3 Fine kneels to Pip, 4.4 school gate, Pip watches them go.
const L=require('./lib.js');
const sc=L.scene(4,{x:{ins:-20,vil:400}});const C=sc.C;
C.weather(0,{leaves:1});C.pigeons(200);
C.add('pip',-40,1,'happy');C.add('bri',290,-1,'neutral');C.add('dot',300,-1,'excited');
C.go('ins',0,96);C.go('pip',0,76);                           // Fine and Pip walk in (R17 match cut: in stride from frame 0, picking up sc03's exit)
C.prop('streetlamp',112);C.go('bri',6.5,140);   /* R17: Fine and Pip arrive .5 s sooner */ C.move('bri',12.9,'hurt',1.2);C.mood('bri',13.2,'embarrassed');   // the sofa clips the lamppost (x 148) on 'Sorry. Sorry.'
C.go('bri',17,-60);C.mood('pip',12.5,'surprised');C.mood('pip',15,'happy');
C.go('dot',25,140,true);C.mood('dot',25,'excited');C.mood('pip',27,'excited');   // "A case! A real case!"
C.mood('ins',36,'neutral');C.move('ins',38.6,'crouch',.3);  // kneels to Pip's level
C.mood('ins',42,'happy');C.mood('pip',42,'sad');C.mood('ins',51,'neutral');
C.prop('schoolsign',40);   // shortcut: the sign is up for the whole scene (props have no show time)C.mood('pip',58,'neutral');
C.move('ins',58.9,'wave',1);C.move('pip',59.4,'wave',1);C.go('ins',60.2,280);C.go('dot',60.6,295);   // R7: "See you after school, partner." (57.3), a wave each, then offC.go('pip',63,52);C.mood('pip',64,'sad'); // Pip watches them go
// camera, from the shot list
C.shot(0,'dolly',{who:'ins',z:1.5});C.shot(25,'wide');C.shot(50,'two',{a:'ins',b:'pip',z:2});C.shot(62,'wide');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'school',HOLDS:[{who:'dot',k:'compass',t0:0},{who:'bri',k:'sofa',t0:0,big:1}],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
