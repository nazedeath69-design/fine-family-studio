// Scene 8, part b (6:31-6:54): 8.3 Krell aims at Mina; Fine rises, CLICK, the gold ring; the fire breaks around him and
// he walks through it; Brick: "Since when...?" 8.4 Mina lowers the camera, hurt, not relieved.
const L=require('./lib.js');
const sc=L.scene(8,{x:{ins:58,vil:150},win:[17,40]});const C=sc.C;
C.weather(0,{fog:1});   // smoke
C.add('min',214,-1,'scared');C.add('bri',16,1,'surprised');
C.move('ins',0,'fall',8);C.mood('ins',0,'angry');C.mood('vil',0,'angry');C.guard('vil',0.2);   // aiming at Mina
C.standUp('ins',1);const tc=C.click('ins',3.2);C.guard('ins',tc+.6);
C.turn('vil',4.6);C.mood('vil',4.6,'surprised');C.mood('vil',5.8,'angry');
C.cores([[0,0xff5a2a]]);C.blast(6.2,'vil',{res:'adapt',launch:false});   // the fire breaks harmlessly on him
C.go('ins',8.4,104);C.mood('bri',9,'surprised');
C.mood('min',15,'sad');C.mood('ins',17,'neutral');
// camera, from the shot list
C.shot(0,'wide');C.shot(15,'single',{who:'min',z:2.4,ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',RUIN:L.ruin(2,[[44,-34,22],[38,-76,20],[48,-100,14]]),HOLDS:[{who:'min',k:'camera',t0:0,t1:16}],DAMAGE:[[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
