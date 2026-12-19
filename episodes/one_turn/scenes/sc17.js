// Scene 17 (15:04-15:54): F4, the bell. The family walks into the storm side by side. Brick takes two Keepers (10),
// a third ("Not sorry!"); Dot's bell BONG (18) jams Krell's HUD; Gramps trips a Keeper (23); Mina's FLASH (29);
// cornered, Krell fuses fire and gravity (40) and Fine drops into the puddle (41).
const L=require('./lib.js');
const sc=L.scene(17,{x:{ins:-20,vil:196}});const C=sc.C;
C.weather(0,{night:1,rain:1,storm:1});C.lamps(72,148,232);
C.add('min',-40,1,'angry');C.add('dot',-58,1,'angry');C.add('bri',-76,1,'angry');C.add('gra',-94,1,'angry');
['kp1','kp2','kp3','kp4'].forEach((k,i)=>C.add(k,[150,166,226,120][i],-1,'angry'));
C.go('ins',0.3,96);C.go('min',0.5,74);C.go('dot',0.7,54);C.go('bri',0.9,112);C.go('gra',1.1,34);
C.mood('vil',0,'angry');C.cores([[0,0xff5a2a]]);
C.dash('bri',9.4,144);C.scrap('kp1',10);C.scrap('kp2',10.2);C.mood('bri',10.5,'excited');
C.go('bri',13,200);C.scrap('kp3',15.6);C.mood('bri',16,'happy');
C.go('dot',15,236);C.scan('vil','ins',16.4,{dur:5,jam:[18.1,21.5]});C.bell(18,236,18);
C.go('gra',20,104);C.scrap('kp4',23);C.mood('gra',23.4,'happy');
C.go('min',26,150);const tf=C.flash('min',29);C.mood('vil',tf,'surprised');C.move('vil',tf+.05,'hurt');C.guard('vil',tf+1.2);
C.mood('vil',34,'angry');C.cores([[0,0xff5a2a],[37,0xff5a2a]]);
C.fused('vil','ins',39.9,1.6);C.move('ins',41,'fall',1);C.mood('ins',41,'sad');['min','pip','gra','dot'].forEach(id=>C.S[id]&&C.mood(id,41.5,'scared'));
// camera, from the shot list
C.shot(0,'wide');C.shot(9.2,'two',{a:'bri',b:'kp1',z:1.6,ok:1});C.shot(13.2,'two',{a:'bri',b:'kp3',z:1.6,ok:1});C.shot(17.4,'wide',{ok:1});C.shot(22.4,'two',{a:'gra',b:'kp4',z:1.7,ok:1});C.shot(28.5,'face',{who:'min',ok:1});C.shot(29.1,'wide',{ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',RUIN:L.ruin(2),HOLDS:[{who:'min',k:'camera',t0:0}],DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
