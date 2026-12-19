// Scene 17 (15:04-15:54): F4, the bell. The family walks into the storm side by side. Brick takes two Keepers (10),
// a third ("Not sorry!"); Dot's bell BONG (18) jams Krell's HUD; Gramps trips a Keeper (23); Mina's FLASH (29);
// cornered, Krell fuses fire and gravity (40) and Fine drops into the puddle (41).
const L=require('./lib.js');
const sc=L.scene(17,{x:{ins:-20,vil:196}});const C=sc.C;
C.weather(0,{night:1,rain:1,storm:1});C.lamps(72,148,232);
C.add('min',-40,1,'angry');C.add('dot',-58,1,'angry');C.add('bri',-76,1,'angry');C.add('gra',-94,1,'angry');
['kp1','kp2','kp3','kp4'].forEach((k,i)=>C.add(k,[150,184,226,120][i],-1,'angry'));
C.go('ins',0.3,96);C.go('min',0.5,74);C.go('dot',0.7,54);C.go('bri',0.9,90);C.go('gra',1.1,20);
C.mood('vil',0,'angry');C.cores([[0,0xff5a2a]]);
// R6: real exchanges, every contact on a beat of the fight score (sc.on); a Keeper only breaks after it has been beaten
C.beam('kp1',4.2,6.4,{len:70,sweep:.25});C.beam('kp3',5.6,7.8,{len:70,sweep:.2});   // lantern sweeps while the family walks in
C.go('kp2',9.4,170);let t=sc.on(10,'tackle');C.strike(t,'bri','tackle',{to:'kp1',g:3,launch:true});   // shoulder-first into Keeper 1
t=sc.on(10.85,'punch');C.strike(t,'kp2','punch',{to:'bri',res:'block'});C.mood('bri',t,'angry');   // Keeper 2 swings back, forearms up
t=sc.on(11.3,'cross',1.2);C.strike(t,'bri','cross',{to:'kp2',g:2,spd:1.2});   // hook
t=sc.on(11.75,'uppercut');C.strike(t,'bri','uppercut',{to:'kp2',g:3,launch:true});   // uppercut lifts it off its feet
C.scrap('kp1',12.5);C.scrap('kp2',13.1);C.mood('bri',12.6,'excited');
C.go('bri',13.2,196);C.fly('kp3',12.6,'takeoff');C.move('kp3',13.6,'hover');t=sc.on(14.6,'laser');C.laser(t,'kp3',{to:'bri',g:1,air:true});C.fly('kp3',+(t+1.4).toFixed(2),'land');   // R7: Keeper 3 lifts off on its boot jets and fires from the air; Brick's pipe meets it on the way downC.mood('bri',14.8,'surprised');   // Keeper 3 fires: Brick takes it on the chest
C.move('bri',15.3,'crouch',1.4);C.mood('bri',15.6,'angry');   // grabs a length of Keeper pipe off the cobbles
t=sc.on(16.2,'swing');C.strike(t,'bri','swing',{to:'kp3',g:3,launch:true});C.scrap('kp3',17.1);C.mood('bri',17.3,'happy');
C.go('dot',15,236);C.scan('vil','ins',16.4,{dur:5,jam:[18.1,21.5]});C.bell(18,236,18);
C.go('kp4',18.4,56);t=sc.on(21.3,'punch');C.strike(t,'kp4','punch',{to:'gra',res:'duck'});   // the Keeper swings over his hat
t=sc.on(21.95,'swing');C.strike(t,'gra','swing',{to:'kp4',g:2});   // cane across the faceplate
t=sc.on(23.05,'sweep');C.strike(t,'gra','sweep',{to:'kp4',g:2,launch:true});   // "Mind the step."
t=sc.on(24.3,'swing');C.strike(t,'gra','swing',{to:'kp4',g:3});C.scrap('kp4',24.9);C.mood('gra',25.2,'happy');   // cane smash, it comes apart

C.go('min',26,150);const tf=C.flash('min',29);C.mood('vil',tf,'surprised');C.move('vil',tf+.05,'hurt');C.guard('vil',tf+1.2);
C.mood('vil',34,'angry');C.cores([[0,0xff5a2a],[37,0xff5a2a]]);
C.fused('vil','ins',39.9,1.6);C.move('ins',41,'fall',1);C.mood('ins',41,'sad');['min','pip','gra','dot'].forEach(id=>C.S[id]&&C.mood(id,41.5,'scared'));
// camera, from the shot list
C.shot(0,'wide');C.shot(9.2,'two',{a:'bri',b:'kp2',z:1.45,ok:1});C.shot(13.4,'wide',{ok:1});   // R7: wide so the airborne Keeper and its laser stay in frameC.shot(17.6,'wide',{ok:1});C.shot(20.8,'two',{a:'gra',b:'kp4',z:1.45,ok:1});C.shot(28.5,'face',{who:'min',ok:1});C.shot(29.1,'wide',{ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),HOLDS:[{who:'min',k:'camera',t0:0},{who:'bri',k:'pipe',t0:15.6,t1:17.6}],DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
