// ~12 s look test for One Turn's small props: Pip's slingshot, Fine's magnifying glass, Dot's compass (needle spins), the Clerk's white napkin flag,
// the Chef's soup pot, bowls and salt shakers, a fruit cart, the school sign, then the viewfinder overlay (9-12 s).
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:70,vil:340}});
C.add('pip',40,1,'happy');C.add('dot',100,-1,'neutral');C.add('cle',150,1,'scared');C.add('che',206,-1,'happy');
C.mood('ins',0,'neutral');C.S.ins.push([0,'idle',70,1]);
C.prop('fruitcart',178).prop('schoolsign',16).prop('soupot',222).prop('bowls',190,-1).prop('saltshakers',232,-1);
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'small props look test',WINNER:'',start:{ins:70,vil:340},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,PROPS:C.PROPS,
 HOLDS:[{who:'pip',k:'slingshot',t0:0},{who:'ins',k:'magnifier',t0:0},{who:'dot',k:'compass',t0:0},{who:'cle',k:'napkinflag',t0:0}],
 VIEWFINDER:[[9,12]],SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'street_day',-6]],AMBI:['amb_street',-14],FRAMES:360};
