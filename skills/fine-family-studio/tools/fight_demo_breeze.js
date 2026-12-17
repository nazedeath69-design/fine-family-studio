// breezy afternoon: Fine leans on the shop wall, Brick sits on the kerb; a gust takes Fine's hat, he chases it, picks it up and puts it back on.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:50,vil:300}});
C.hide('vil',0);C.weather(0,{leaves:1});C.lean('ins',0,50);C.mood('ins',0,'happy');
C.add('bri',175,-1,'happy');C.kerb('bri',.2,175);C.look(2,175);
const hx=C.hatBlow('ins',4,1,null);C.mood('ins',4.1,'surprised');
const ta=+(4.6+Math.abs(hx-14-50)/80+.5).toFixed(2);C.go('ins',4.6,hx-14,true);C.move('ins',ta,'pickclue');C.mood('ins',ta+1.6,'happy');
C.HATS[0].back=+(ta+.55).toFixed(2);C.go('ins',ta+2.4,60);
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:50,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,WEATHER:C.WEATHER,PROPS:C.PROPS,GUSTS:C.GUSTS,HATS:C.HATS,
 CAM:[[0,'wide',{x:120}]],FRAMES:Math.round((ta+5)*30)};
console.error('hat lands',hx,'pick at',ta);
