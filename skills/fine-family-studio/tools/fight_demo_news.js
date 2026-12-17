// ~17 s demo: Tock has been taken away. A TV news van pulls in and raises its dish; a reporter interviews Inspector Fine on
// camera (mic, shoulder camera with a REC light), the crowd fires confetti and cheers - then an open handcuff skids back
// into frame. Fine turns round, surprised: a Part 2 hook.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:116,vil:300}});
C.hide('vil',0);C.mood('ins',0,'happy');C.idle('ins',0);C.pigeons(100,172,214);
['stu','tou','che'].forEach((id,i)=>C.add(id,[14,40,66][i],1,'happy'));
const tp=C.newsVan(.4,330,204,{dir:-1});
C.add('rep',190,-1,'neutral',{show:+(tp+.5).toFixed(2)}).add('crw',200,-1,'neutral',{show:+(tp+.8).toFixed(2)});
C.go('rep',+(tp+.6).toFixed(2),150).go('crw',+(tp+.9).toFixed(2),184);
const ti=+(tp+3.4).toFixed(2),te=C.interview('rep','crw','ins',ti,{ask:1.6,answer:3.2});
C.confetti(+(te+.2).toFixed(2),40,{n:90}).confetti(+(te+.35).toFixed(2),92,{n:90});
C.crowd(['stu','tou','che'],+(te+.2).toFixed(2),+(te+3.4).toFixed(2));C.move('ins',+(te+.3).toFixed(2),'victory');
const tc=+(te+4.0).toFixed(2);C.clue(tc,-12,90);
C.DIR.ins=-1;C.idle('ins',+(tc+.9).toFixed(2));C.mood('ins',+(tc+.9).toFixed(2),'surprised');
['stu','tou','che'].forEach(id=>C.mood(id,+(tc+1).toFixed(2),'surprised'));
module.exports={TITLE:'ON AIR',SUB:null,WINNER:'TO BE CONTINUED',SLOW:null,start:{ins:116,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,
 PIGEONS:C.PIGEONS,NEWS:C.NEWS,CONFETTI:C.CONFETTI,CLUE:C.CLUE,CAM:[[0,'wide',{x:120}]],PROPS:[],FRAMES:Math.round((tc+3.2)*30)};
console.error('interview',ti,'answer end',te,'clue',tc);
