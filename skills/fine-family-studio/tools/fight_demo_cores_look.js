// ~18 s look test for One Turn: the gauntlet's gravity and lightning cores and the fused fire+gravity beam.
// Gravity lifts the Guard gently off the ground (5.4); a gravity wave presses Fine down; the core swaps (2 s white tell) to lightning, which drops him;
// he CLICKs the watch and the next bolt splits around him; swap to fire, the fused red-violet beam knocks him down; adapted, he walks into it and it bends around him.
const {Choreo,D}=require('./fight_choreo.js');
const C=Choreo({x:{ins:66,vil:176}});
C.add('gua',26,1,'neutral');
C.mood('ins',0,'angry').mood('vil',0,'neutral');C.guard('ins',0);
C.cores([[0,0x9a5cff],[5.6,0xffe14a],[11.3,0xff5a2a]]);
C.mood('gua',.9,'surprised');C.lift('gua',[[1.0,0],[3.2,-26]],{by:'vil'});C.mood('gua',3.4,'neutral');   // the Guard floats up beside the lamppost
const tg=C.grav('vil','ins',3.8);C.move('ins',tg,'fall');C.move('ins',+(tg+1.5).toFixed(3),'getup');
C.mood('vil',4.6,'angry');
const tb=C.bolt('vil','ins',7.1,.6);C.move('ins',tb,'hurt',.7);C.mood('ins',tb,'sad');
const tc=C.click('ins',8.1);C.mood('ins',tc,'angry');
C.bolt('vil','ins',9.5,1.0,{adapt:true});C.go('ins',9.6,92);C.mood('vil',10.0,'surprised');
const tf=C.fused('vil','ins',12.4,1.2);C.move('ins',tf+.1,'fall');C.move('ins',14.0,'getup');C.mood('vil',12.4,'angry');
C.fused('vil','ins',15.4,2.2,{adapt:true});C.go('ins',15.6,120);C.mood('vil',16.4,'surprised');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'cores look test',WINNER:'',VILSPEC:'krl',WATCH:1,start:{ins:66,vil:176},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 KCORES:C.KCORES,RINGS:C.RINGS,KBOLT:C.KBOLT,KGRAV:C.KGRAV,KFUSED:C.KFUSED,KFLOAT:C.KFLOAT,LIFT:C.LIFT,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-14],FRAMES:540};
