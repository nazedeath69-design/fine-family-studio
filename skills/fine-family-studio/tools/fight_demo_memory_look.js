// ~7 s look test for One Turn: the memory vignette (warm tint + cream oval edge). Young Gramps gives young Fine the pocket watch.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:-80,vil:340}});
C.add('ygr',100,1,'tender');C.add('yfi',130,-1,'happy');
// young Gramps holds the watch out, the boy reaches up and takes it (REACH poses + GIVE prop)
C.mood('yfi',2.2,'surprised');C.mood('yfi',3.4,'happy');C.mood('ygr',3.6,'happy');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'memory look test',WINNER:'',start:{ins:-80,vil:340},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 REACH:[{who:'ygr',t0:1.0,t1:3.6,hN:[16,-24],hd:'fist'},{who:'yfi',t0:2.6,t1:4.6,hN:[12,-21],hd:'fist'}],GIVE:[{k:'watch',from:'ygr',to:'yfi',t0:1.2,t1:3.2}],
 MEMORY:[[0,7.2]],SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'night_calm',-6]],AMBI:['amb_street',-20],FRAMES:216};
