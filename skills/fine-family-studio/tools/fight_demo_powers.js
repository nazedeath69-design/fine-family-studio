// ~16 s demo: telekinesis, fire breath, clones, beam clash.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:88,vil:152}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.telekinesis(.3,'vil',{g:2});                           // Tock hurls a crate with his mind
C.guard('ins',2.6);
C.breath(2.9,'ins');                                     // Fine answers with fire breath
C.mood('vil',3.5,'surprised').mood('vil',4.6,'angry');C.go('vil',4.7,152);
const tf=C.clones(5.0,'vil');                            // Tock splits into clones that rush Fine
C.mood('ins',tf,'surprised');C.move('ins',tf+1.3,'getup');C.go('ins',tf+2.6,82);C.guard('vil',6.7);
const tw=C.beamClash(tf+2.9,'ins');                      // both fire beams; Fine's pushes through
C.mood('vil',tw,'surprised');C.move('vil',tw+1.4,'getup');C.guard('vil',tw+2.7);C.guard('ins',tw+.6);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'POWERS',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:88,vil:152},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'fight_drums',0]],AMBI:['amb_street',-6],FRAMES:Math.round((tw+3.6)*30)};
