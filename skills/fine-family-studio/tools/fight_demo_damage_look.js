// ~12 s look test for One Turn: costume damage piling up on Fine (brass badge; scorched hem, dented bowler, bandaged hands, then he drops the burnt coat)
// next to Pip (paper hat, cardboard badge, arm in a sling).
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:96,vil:340}});
C.add('pip',56,1,'happy');
C.mood('ins',0,'neutral');
C.mood('ins',2.0,'sad');C.mood('ins',4.0,'tired');C.mood('ins',6.0,'determined');
C.go('ins',7.6,84);C.mood('pip',8.8,'happy');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'costume damage look test',WINNER:'',start:{ins:96,vil:340},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge','sling']}},
 DAMAGE:[[2.0,'ins','scorch'],[4.0,'ins','dent'],[5.0,'ins','bandage'],[7.0,'ins','outfit:shirt'],[7.0,'ins','shirt:0xd9d4c6']],
 GPROPS:[{k:'coat',x:104,t:7.0}],SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-6]],AMBI:['amb_street',-14],FRAMES:360};
