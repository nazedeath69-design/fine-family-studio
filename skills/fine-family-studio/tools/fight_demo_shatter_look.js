// ~27 s look test for One Turn: Fine, adapted, walks into the fused beam and punches the gauntlet; it shatters (6 brass shards, 4 core gems, one gem into the gutter).
// The sky crack seals into a scar and one light becomes ~300, splitting like cells and drifting (18 s).
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:60,vil:176}});
C.mood('ins',0,'determined').mood('vil',0,'angry');
C.sky(130,10,0,{w:70,t1:6.6});C.SKYCRACK.steps=0;   // no light stairs here: just the crack, which seals into the scar
C.cores([[0,0xff5a2a]]);
C.fused('vil','ins',.6,3.0,{adapt:true});C.go('ins',.8,141);
const tc=C.strike(4.3,'ins','cross',{spd:1.1,g:3});C.mood('vil',tc,'surprised');C.EV.push([tc,'gshatter',3,'vil',0]);C.EV.push([+(tc+3.2).toFixed(2),'stars',1,'ins',0]);C.mood('ins',tc+.6,'neutral');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'gauntlet shatter + sky scar look test',WINNER:'',VILSPEC:'krl',WATCH:1,start:{ins:60,vil:176},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 KCORES:C.KCORES,KFUSED:C.KFUSED,SKYCRACK:C.SKYCRACK,
 GSHATTER:{who:'vil',t:tc},DAMAGE:[[tc,'vil','-gauntlet']],STARS:{x:130,y:9,w:236,h:15,t0:+(tc+3.2).toFixed(2),dur:18,n:300},
 SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-14],FRAMES:810};
