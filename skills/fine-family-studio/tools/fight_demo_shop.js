// interactions: the handcuff clue skids across the pavement; Fine walks over, picks it up and studies it, then walks into the
// clock shop (middle door). Pip waits outside, glances around; Fine comes back out a few seconds later.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:40,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.add('pip',150,-1,'happy');C.prop('bench',170);
C.clue(.6,-10,82);
const tp=C.pickClue('ins',2.2);
C.phone('pip',+(tp-.5).toFixed(2),4);const tin=C.enterDoor('ins',tp+.6,117);
C.shot(0,'wide',{x:120}).shot(2.4,'push',{who:'ins',z0:1,z1:1.7,d:4,from:120});
const tout=C.exitDoor('ins',tin+3,117);C.DIR.ins=1;C.go('ins',tout+.2,128);C.look(tout+.4,150);C.shot(+(tout+.2).toFixed(2),'two',{a:'ins',b:'pip'});
module.exports={TITLE:'THE SHOP',SUB:null,WINNER:'',SLOW:null,start:{ins:40,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,AWAY:C.AWAY,CLUE:C.CLUE,
 CAM:C.CAM,PROPS:C.PROPS,FRAMES:Math.round((tout+3)*30)};
console.error('pick',tp,'in',tin,'out',tout);
