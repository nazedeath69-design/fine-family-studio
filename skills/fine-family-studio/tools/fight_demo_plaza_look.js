// ~15 s look test for One Turn (Scene 15 + the 9.x pillar hit): the town hall plaza with its pillars and steps, the fountain and a low roof with an awning.
// Krell on the top step blasts Fine into the fountain (the basin cracks and bursts); the shock throws Pip off the roof;
// Fine climbs out, walks up the steps and slams Krell into a pillar (stone dust).
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:110,vil:178}});
const ROOF={x:-4,w:32,h:34},FOUNTAIN={x:60,w:56,cx:10,inside:[]},HALL={x:172,w:96,dust:[]};
C.add('pip',12,1,'scared');
C.mood('ins',0,'angry').mood('vil',0,'neutral');C.guard('ins',0);
const tb=C.blast(1.4,'vil');                                    // gravity blast: Fine is launched back into the basin
FOUNTAIN.inside=[[tb+.2,7.2]];FOUNTAIN.crack=+(tb+.28).toFixed(3);FOUNTAIN.burst=+(tb+.36).toFixed(3);
C.EV.push([FOUNTAIN.crack,'fcrack',2,'vil',0],[FOUNTAIN.burst,'fburst',3,'vil',0]);
const tp=+(FOUNTAIN.burst+.25).toFixed(3);C.mood('pip',tp-.3,'surprised');C.move('pip',tp+.42,'hurt');C.EV.push([+(tp+.44).toFixed(3),'fall',1,'pip',0]);
C.mood('vil',tb+.6,'happy');
C.move('ins',6.0,'getup');C.mood('ins',6.0,'angry');
C.go('ins',7.6,134);                                             // out of the basin, up the steps
const th=C.strike(10.2,'ins','haymaker',{g:3});HALL.dust.push([th,2]);C.EV.push([+(th+.01).toFixed(3),'pillar',3,'ins',0]);
C.mood('vil',th,'surprised');C.guard('ins',th+1.2);
['ins','vil','pip'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'plaza look test',WINNER:'',VILSPEC:'krl',WATCH:1,start:{ins:110,vil:178},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 ROOF,FOUNTAIN,HALL,STAND:[{who:'vil',t0:0},{who:'pip',t0:0,t1:tp},{who:'ins',t0:7.6}],SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-12],FRAMES:450};
