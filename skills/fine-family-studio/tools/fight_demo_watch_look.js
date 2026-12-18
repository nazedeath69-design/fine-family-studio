// ~13 s look test for One Turn: the pocket-watch insert (CLICK, gold ring over the glass, the second hand runs backwards),
// then Krell's blast hurts Fine, Fine's CLICK (gold ring), and the same blast breaks harmlessly on him.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:70,vil:160}});
C.insert(0,5.5,{click:2.6,after:-1,s0:20,rain:true});      // shot 1.2: thumb on the crown, CLICK, the ring washes the glass
C.mood('ins',0,'angry').mood('vil',0,'angry');C.guard('ins',0).guard('vil',0);
C.blast(5.8,'vil',{launch:false});                          // he must take the hit first
C.guard('ins',7.6);C.mood('ins',7.4,'angry');
const tc=C.click('ins',8.0);                                // CLICK: adapted
C.guard('ins',9.5);C.mood('vil',tc+.3,'surprised');C.mood('vil',tc+1.4,'angry');
C.blast(10.0,'vil',{res:'adapt',launch:false});             // the same shot no longer hurts him
C.mood('vil',11.9,'surprised');C.guard('vil',11.4);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'watch look test',WINNER:'',VILSPEC:'krl',WATCH:1,RINGS:C.RINGS,INSERTS:C.INSERTS,start:{ins:70,vil:160},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-14],FRAMES:390};
