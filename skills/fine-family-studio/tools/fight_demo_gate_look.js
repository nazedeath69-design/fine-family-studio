// ~13 s look test for One Turn (Scene 6, the gate master): townsfolk run out through the open iron gate past Brick while Dot counts;
// Brick swings the gate shut as two Keepers arrive, braces it through three blows (the leaves rattle), then it bursts open and throws him back.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:-40,vil:290}});
const GATE={x:118,open:[[0,.9],[6.4,.9],[7.1,0],[10.9,0],[11.15,1]],hits:[]};
C.add('dot',52,1,'neutral').add('bri',100,1,'angry');
[['cle',200,0],['stu',232,.4],['tou',262,1.0],['may',290,1.6],['che',320,2.3]].forEach(([id,x,t],i)=>{C.add(id,x,-1,'scared',{lane:i%2});C.go(id,t,-30,1);});
C.mood('dot',.5,'surprised');
C.go('bri',6.2,112);C.move('bri',6.5,'push');C.EV.push([6.6,'gcreak',1,'bri',0],[7.1,'gclang',2,'bri',0]);C.go('bri',7.3,104);
C.add('kp1',262,-1,'angry',{show:3.9}).add('kp2',282,-1,'angry',{show:4.4});C.go('kp1',4.0,150);C.go('kp2',4.5,176);
[8.0,8.8,9.6].forEach((t,i)=>{C.move('kp1',t,'punch');const th=+(t+.22).toFixed(3);GATE.hits.push(th);C.EV.push([th,'gclang',3,'kp1',0]);C.move('bri',+(th-.05).toFixed(3),'block');C.mood('dot',th,i<2?'scared':'angry');});
C.EV.push([10.95,'gclang',3,'kp1',0],[10.95,'gcreak',2,'kp1',0]);C.move('bri',10.95,'fall');GATE.hits.push(10.95);C.mood('bri',10.95,'surprised');
C.go('kp1',11.6,128);
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'gate look test',WINNER:'',VILSPEC:'krl',start:{ins:-40,vil:290},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,SHOW:C.SHOW,
 GATE,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-12],FRAMES:390};
