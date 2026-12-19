// Scene 15 (13:34-14:34): 15.1 a Keeper's lantern catches Pip on the low roof; he slips; the gravity blast meant for Pip;
// Fine dives into it and is smashed into the fountain; Pip falls. 15.2 music out: "Pip. Look at me." "Sorry. I wanted
// to help." 15.3 Krell walks away: "Midnight, Inspector." Fine stays.
const L=require('./lib.js');
const sc=L.scene(15,{x:{ins:150,vil:196}});const C=sc.C;
C.weather(0,{night:1,rain:1});
C.add('pip',46,1,'scared');C.add('kp1',60,-1,'angry');
C.turn('kp1',1);C.beam('kp1',1.6,4.6,{sweep:.1});C.mood('pip',1.8,'scared');C.move('pip',2.1,'block',1.6);   // caught in the lantern: he throws his arms up against the light
C.mood('vil',2.3,'angry');C.go('vil',2.5,172);   // R8: Krell turns his attention from Fine to the boy and walks at him - the hostage beat
C.move('pip',3.9,'hurt',1);C.go('pip',4.5,40);C.move('pip',4.75,'crouch',1.6);   // backs to the roof edge, slips, cowers with nowhere to go
C.mood('ins',3,'scared');C.dash('ins',5.6,96);C.grav('vil','ins',6);C.move('ins',6.95,'fall',1);   // he takes the blast meant for Pip
sc.slow=[5.2,6.95,.35];   // R6: slow motion from the moment he sees Pip in the lantern until the blast smashes him down (+3.25 s)
C.move('pip',8,'fall',1);C.go('kp1',11,262);C.mood('pip',8.5,'sad');
C.mood('ins',14,'sad');C.move('ins',18.5,'getup',1);C.turn('ins',19.9);C.go('ins',20,58);C.move('ins',25,'crouch',.05);   // crawls to him, kneels - R10: turned toward Pip (he faced away)
C.mood('pip',36,'sad');C.mood('ins',41,'sad');
C.go('vil',46,262);C.mood('ins',50,'angry');C.mood('ins',54,'sad');
// camera, from the shot list
C.shot(0,'wide');C.shot(2.6,'push',{who:'pip',z0:1.2,z1:1.9,d:2.4});   // R8: his face fills the frame while Krell closes in (drama outranks the 10 s shot rule here)
C.shot(5.2,'push',{who:'ins',z0:1,z1:1.7,d:1.75});C.shot(8.6,'wide',{ok:1});C.shot(20,'push',{who:'ins',z0:1.25,z1:1.5,d:20});C.shot(48,'wide');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),HALL:{x:172,w:120,dust:[]},ROOF:{x:30,w:32,h:34},FOUNTAIN:{x:84,cx:6,crack:7.1,inside:[[7,20]]},
  STAND:[{who:'pip',t0:0,t1:8},{who:'vil',t0:0,t1:46}],DAMAGE:[[8,'pip','sling']],
  SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
