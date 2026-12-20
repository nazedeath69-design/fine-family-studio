// Scene 17 (15:04-15:54): F4, the bell. R10 rebuild: the family walks into the storm; on Krell's order ALL FOUR Keepers and
// Krell charge at once and everyone fights at the same time: Brick takes Keepers 1+2 ("Sorry! Sorry! ...Not sorry."), Keeper 3
// strafes from the air until Brick's pipe brings it down, Gramps fights Keeper 4 ("Mind the step."), and Fine trades blows with
// Krell in the middle. Dot's bell BONG (18) jams Krell's scan: Fine's flurry. When the last Keeper is scrap (21) it narrows
// to the 1v1: Krell catches a punch and hurls Fine; Mina's FLASH (29) opens him up; Fine's flying kick puts him through the
// cobbles; a missed bolt wrecks a facade; cornered, Krell fuses fire and gravity (39.9) and Fine drops into the puddle (41).
const L=require('./lib.js');
const sc=L.scene(17,{x:{ins:-20,vil:196}});const C=sc.C;
C.weather(0,{night:1,rain:1,storm:1});C.lamps(72,148,232);
C.add('min',-40,1,'angry');C.add('dot',-58,1,'angry');C.add('bri',-76,1,'angry');C.add('gra',-94,1,'angry');
['kp1','kp2','kp3','kp4'].forEach((k,i)=>C.add(k,[150,184,226,120][i],-1,'angry'));
C.go('ins',0,112);C.go('min',0.2,62);C.go('dot',0.4,48);C.go('bri',0.6,70);C.go('gra',0.8,22);   // R17: in stride from frame 0
C.lane('min',0.5,-1,1);C.lane('dot',0.7,-1,1);   // the two non-fighters keep to the back row, out of the melee line
C.mood('vil',0,'angry');C.cores([[0,0xff5a2a],[37,0xff5a2a]]);
C.beam('kp1',4.2,6.4,{len:70,sweep:.25});C.beam('kp3',5.6,7.8,{len:70,sweep:.2});   // lantern sweeps while the family walks in
// ---- 9.0 THE CHARGE: "Keepers. Bring me the watch." (8.0). Every Keeper and Krell run at once; the family runs to meet them ----
C.go('kp1',9.0,92,true);C.go('kp2',9.2,124,true);C.go('kp4',9.1,42,true);C.go('kp3',9.3,136,true);C.dash('vil',9.4,186);   // R10b: the duel takes the right third, Brick the middle, Gramps the left
C.go('bri',9.3,74,true);C.go('ins',9.5,162,true);C.mood('ins',9.5,'angry');
// Brick vs Keepers 1 + 2 (left of centre)
let t=sc.on(10,'tackle');C.strike(t,'bri','tackle',{to:'kp1',g:3,launch:true});   // shoulder-first into Keeper 1
// R13: Keeper 2 and Brick trade on the beat - its lantern flares point-blank between swings - until the uppercut
const B=(o,m='punch')=>+(sc.on(o,m)+L.lead(m)).toFixed(3);
C.trade(B(10.85),[['kp2','punch','block',1,'bri'],['bri','cross','hit',1,'kp2'],['kp2','haymaker','weave',1,'bri'],['bri','elbow','block',1,'kp2'],['kp2','kick','block',1,'bri']]);C.mood('bri',10.7,'angry');
t=sc.on(13.0,'uppercut');C.strike(t,'bri','uppercut',{to:'kp2',g:3,launch:true});   // uppercut lifts it off its feet
C.scrap('kp1',12.5);C.scrap('kp2',14.0);C.mood('bri',13.4,'excited');
// Fine vs Krell, at the same time (centre)
t=sc.on(10.5,'punch',1.3);C.clash(+(t+L.lead('punch',1.3)).toFixed(3),'punch',1.3);   // fists meet as the lines collide
t=sc.on(11.5,'haymaker');C.strike(t,'vil','haymaker',{res:'weave'});           // gauntlet swing, Fine bobs under it
t=sc.on(12.3,'cross');C.strike(t,'ins','cross',{res:'block'});
t=sc.on(13.1,'kick');C.strike(t,'vil','kick',{res:'block'});
t=sc.on(14.0,'highkick');C.strike(t,'ins','highkick',{g:2});C.mood('vil',14.3,'surprised');C.mood('vil',15,'angry');
t=sc.on(15.0,'punch');C.strike(t,'vil','punch',{res:'parry'});
t=sc.on(15.55,'elbow');C.strike(t,'ins','elbow',{g:2});   // in through the opened guard
// Keeper 3 strafes from the air; Brick's pipe brings it down
C.fly('kp3',12.6,'takeoff');C.move('kp3',13.05,'hover');C.go('bri',13.2,96);
t=sc.on(14.0,'laser');C.laser(t,'kp3',{to:'bri',res:'dodge',air:true});   // R13: first strafe - Brick side-steps it
t=sc.on(14.75,'laser');C.laser(t,'kp3',{to:'bri',g:1,air:true});C.fly('kp3',+(t+1.2).toFixed(2),'land');C.mood('bri',14.9,'surprised');   // the second one tags him
C.move('bri',15.3,'crouch',1.4);C.mood('bri',15.6,'angry');   // grabs a length of Keeper pipe off the cobbles
t=sc.on(16.2,'swing');C.strike(t,'bri','swing',{to:'kp3',g:3,launch:true});C.scrap('kp3',17.1);C.mood('bri',17.3,'happy');
// Gramps vs Keeper 4 (far left)
t=sc.on(12.0,'punch');C.strike(t,'kp4','punch',{to:'gra',res:'duck'});   // the Keeper swings over his hat
// R13: Gramps and Keeper 4 trade on the beat: cane, guard, cane - then the Keeper slams the cobbles and Gramps steps off the shockwave
C.trade(B(13.0,'swing'),[['gra','swing','hit',1,'kp4'],['kp4','punch','block',1,'gra'],['gra','swing','block',1,'kp4'],['kp4','kick','weave',1,'gra'],['gra','swing','hit',2,'kp4']]);
C.groundPound(sc.on(15.6,'punch'),'kp4',{res:'dodge',to:'gra',g:2});
t=sc.on(17.4,'punch');C.strike(t,'kp4','punch',{to:'gra',res:'block'});
t=sc.on(19.2,'sweep');C.strike(t,'gra','sweep',{to:'kp4',g:2,launch:true});   // "Mind the step."
t=sc.on(20.4,'swing');C.strike(t,'gra','swing',{to:'kp4',g:3});C.scrap('kp4',21.0);C.mood('gra',21.2,'happy');   // the last Keeper comes apart
// Dot runs the back row to the tower; the bell jams Krell's scan and Fine gets his flurry in
C.go('dot',15,236);C.scan('vil','ins',16.4,{dur:5,jam:[18.1,21.5]});C.bell(18,236,18);
t=sc.on(18.6,'punch');C.strike(t,'ins','punch',{g:1});
t=sc.on(19.1,'cross');C.strike(t,'ins','cross',{g:2});
t=sc.on(19.7,'uppercut');C.knockFly(t,'ins','uppercut',{dist:30,air:18,dur:.6,g:3,getup:.6});   // Krell lifted off the cobbles
// ---- 21.5 the Keepers are scrap: the 1v1. The family pulls back to the edges and watches ----
C.go('bri',21.4,40);C.mood('bri',21.6,'scared');C.mood('min',21.6,'scared');C.mood('gra',22,'scared');
C.dash('vil',22.0,186);C.mood('vil',22,'angry');   // scan back, adapted, straight back in
t=sc.on(22.7,'haymaker');C.strike(t,'vil','haymaker',{res:'block',rs:1.2});
C.grav('vil','ins',23.6,{dur:1.2});
t=sc.on(25.4,'flykick');C.strike(t,'ins','flykick',{res:'parry'});
t=sc.on(26.2,'punch');C.strike(t,'ins','punch',{res:'catch'});C.mood('ins',26.4,'scared');   // he catches Fine's fist...
t=sc.on(27.0,'haymaker');C.knockFly(t,'vil','haymaker',{dist:54,air:16,dur:.6,g:3,getup:.7,crash:{y:-8}});   // ...and hurls him across the square
C.mood('ins',28.4,'angry');C.go('vil',28.0,134);
const tf=C.flash('min',29);C.mood('vil',tf,'surprised');C.move('vil',tf+.05,'hurt');   // Mina's FLASH on Dot's signal
t=sc.on(30.4,'flykick');C.knockFly(t,'ins','flykick',{dist:58,air:20,dur:.65,g:3,getup:.9,crash:{y:-12,big:1}});   // through the cobbles
C.mood('vil',32,'angry');C.dash('ins',32.4,166);
C.bolt('vil','ins',33.8,.6);C.move('ins',33.75,'dodge',1);   // the bolt goes past him...
C.wreck('vil',34.6,{x:40,y:-60,power:.9,dir:-1});           // ...and into the bakery facade behind
const O=x=>+(x+sc.F(x)/30).toFixed(3);   // R12: scene time -> output time, so beat-snapped moves land AFTER the wreck cast (34.6), not on it
t=sc.on(O(35.3),'cross',1.3);C.clash(+(t+L.lead('cross',1.3)).toFixed(3),'cross',1.3);
// R12: out of the clash they stand toe to toe and trade on every beat until the knee breaks it
C.trade(sc.on(O(35.75),'punch')+L.lead('punch'),[['ins','punch','block'],['vil','cross','parry'],['ins','uppercut','hit',1],['vil','haymaker','weave'],['ins','elbow','block'],['vil','kick','block'],['ins','cross','hit',1],['vil','knee','hit',2]]);
C.mood('ins',38.6,'sad');C.mood('ins',39.3,'angry');
C.fused('vil','ins',39.9,1.6);C.move('ins',41,'fall',1);C.mood('ins',41,'sad');['min','pip','gra','dot','bri'].forEach(id=>C.S[id]&&C.mood(id,41.5,'scared'));
C.go('vil',43,196);   // back toward the steps (where 18 opens on him)
// camera: wide for the all-at-once melee, the two-shot for the 1v1, wide for the big throws and the wreck
C.shot(0,'wide');C.shot(21.6,'two',{a:'ins',b:'vil',z:1.45,ok:1});C.shot(26.8,'wide',{ok:1});C.shot(34.85,'two',{a:'ins',b:'vil',z:1.45,ok:1});C.shot(39.4,'wide',{ok:1});C.shot(41.35,'floor',{who:'ins',ok:1});C.shot(44.6,'wide',{ok:1});   // R15: curb-level on the knockdown, then wide again so Krell's walk to the steps stays in frame
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),HOLDS:[{who:'min',k:'camera',t0:0},{who:'bri',k:'pipe',t0:15.6,t1:17.6}],DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
