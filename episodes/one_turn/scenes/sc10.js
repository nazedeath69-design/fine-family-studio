// Scene 10 (8:44-9:44): 10.1 Krell stops; the teal HUD scan over Fine. 10.2 "You adapt to what wounds you." The gauntlet
// swings to the family: "Then I will wound what you love." 10.3 the Mayor's napkin flag, the surrender, the deadline;
// the tower clock restarts; the Keepers march off into the town hall.
const L=require('./lib.js');
const sc=L.scene(10,{x:{ins:96,vil:168}});const C=sc.C;
C.add('min',226,1,'scared');C.go('min',0.3,30,true);   // R8 continuity: she was at the shop door in 9; she runs to Pip
C.add('pip',46,1,'scared');C.add('may',290,-1,'scared');
C.add('kp1',282,-1,'angry',{show:44});C.add('kp2',300,-1,'angry',{show:44});
C.mood('ins',0,'angry');C.guard('ins',0);C.mood('vil',0,'neutral');
C.scan('vil','ins',0.6,{dur:5});C.cores([[0,0xb48cff]]);
C.mood('vil',20,'neutral');C.mood('vil',27.5,'angry');C.mood('ins',28,'scared');   // 10.2: aimed past him at the family
C.mood('min',28,'scared');C.mood('pip',28,'scared');C.guard('vil',28);
C.go('may',34,206);C.mood('may',36,'scared');                 // 10.3: the white napkin
C.mood('vil',42,'happy');C.mood('ins',44,'sad');
C.go('kp1',46,232);C.go('kp2',46.6,252);
C.turn('vil',53);C.go('vil',54,262);C.go('kp1',54.5,280);C.go('kp2',54.8,296);C.go('may',55.5,280);
C.mood('ins',55,'angry');C.mood('min',56,'sad');C.go('min',57,70);
// camera, from the shot list
C.shot(0,'wide');C.shot(20,'push',{who:'vil',z0:1.6,z1:1.9,d:12});C.shot(34,'wide');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',RUIN:L.ruin(2,[[44,-34,22],[38,-76,20],[48,-100,14]]),HOLDS:[{who:'may',k:'napkinflag',t0:0}],
  DAMAGE:[[0,'ins','outfit:shirt'],[0,'ins','shirt:0xd9d4c6']],SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
