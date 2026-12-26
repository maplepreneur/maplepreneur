// One rule, two reader windows. Both lamps visit the same clock face.
import { twilight } from './twilight.mjs'
import { mix } from './grid.mjs'
export function vampiric(g,t) {
  const {rect:r, disk:d, pixel:p, line:l, poly, icon, rnd}=g
  const k='#161228',wall='#483660',trim='#9878af',cream='#fff7d9',hot='#ff6188',gold='#ffd866'
  twilight(g,t)
  const s=Math.sin, tau=2*Math.PI
  const wave=q=>s(t*tau+q)
  // The new moon, with a tiny companion star
  d(408,34,20,'#ffd497'); d(408,33,18,cream)
  d(415,27,17,'#47336b')
  for(const [x,y] of [[396,11],[434,43],[266,32],[331,14]]){
    let a=2+Math.round(wave(x))
    r(x-a,y,a*2+1,1,gold);r(x,y-a-1,1,a*2+3,cream)
  }
  // Roofs and narrow lit dormers.
  for(let x=0;x<510;x+=rnd(18,35)){
    const h=rnd(115,151), w=rnd(22,36)
    r(x+4,h-20,4,21,k);r(x+3,h-21,6,3,k)
    poly([[x-3,h],[x+w/2,h-18],[x+w+3,h]],k);r(x,h,w,44,k)
    l(x-3,h,x+w/2,h-18,trim)
    for(let i=5;i<w-2;i+=8){r(x+i,h+6,4,8,'#55384e');r(x+i,h+6,3,4,rnd(0,1)?'#fb9978':'#875177')}
  }
  const X=348
  // The two turrets share a stepped slate roof with the central tower.
  for(const sign of [-1,1]){
    const x=X+sign*67
    r(x-29,97,58,63,k);r(x-26,106,52,54,wall)
    poly([[x-32,98],[x,51],[x+32,98]],k)
    poly([[x-27,95],[x,56],[x+4,95]],'#77508d')
    for(let j=0;j<6;j++)r(x-4-4*j,62+6*j,6+4*j,2,'#503568')
    r(x-1,43,3,16,k);d(x,43,2,gold)
    r(x-28,98,56,4,trim);r(x-28,99,56,2,'#694d83')
    for(let j=-1;j<=1;j++){
      const wx=x+j*16
      d(wx,126,5,k);r(wx-5,126,11,19,k);r(wx-3,126,7,17,'#cc6072')
      r(wx-3,126,6,12,'#ffb86a');r(wx-3,126,2,11,cream)
      r(wx-4,131,9,2,k);r(wx,126,1,20,k)
    }
  }
  r(309,54,78,106,k);r(313,55,70,104,wall);r(315,55,3,98,trim);r(373,55,9,105,'#302747')
  for(let i=0;i<72;i++)r(rnd(319,368),rnd(68,155),rnd(4,8),2,'#593d6d')
  poly([[302,57],[318,44],[348,12],[378,44],[394,57]],k)
  poly([[309,54],[348,17],[339,54]],'#8460a0');poly([[339,54],[348,17],[385,54]],'#543875')
  for(let j=0;j<6;j++)r(342-j*5,24+5*j,j*10+12,2,'#32284d')
  l(311,52,348,16,'#ffc89a');r(347,6,3,13,k);d(348,6,2,hot)
  for(const y of [55,117,148]){r(305,y,86,8,k);r(306,y,84,2,'#bb82a0');r(309,y+2,77,2,'#805987')}
  for(let j=0;j<5;j++){let x=322+j*13; r(x-3,129,7,18,k); r(x-2,130,4,13,'#e5737a');r(x-2,130,3,8,gold)}
  // Gilded clock face and hour markers.
  for(const [size,c] of [[37,k],[35,'#9e5f78'],[33,'#f4ac79'],[31,k],[29,'#32284d'],[25,'#21192f']]) d(X,85,size,c)
  for(let i=0;i<12;i++){
    const x=Math.cos(tau*i/12),y=s(tau*i/12)
    l(X+26*x,85+26*y,X+29*x,85+29*y,cream)
  }
  icon('Vampiric',332,68+Math.round(s(t*tau*2)),32)
  for(const sign of [-1,1]){
    const cx=X+sign*69, y=88
    // Small floating browser window with a header and two lines of type.
    r(cx-21,y-16,42,33,k);r(cx-19,y-14,38,29,trim);r(cx-17,y-8,34,21,'#271c3c')
    for(let j=0;j<3;j++)r(cx-16+4*j,y-12,2,2,[hot,gold,cream][j])
    r(cx-13,y-4,17,3,'#ccb9ff');r(cx-13,y+2,26,2,'#8be9fd');r(cx-13,y+7,20,2,'#8be9fd')
    const step=(2*t+(sign===1?.5:0))%1
    r(Math.min(cx-sign*20,X+sign*34),y-2,16,4,k)
    for(let i=0;i<15;i++){const x=cx-sign*(20+i);r(x,y-1,1,2,mix('#8d5069',hot,1-Math.abs(step*15-i)/6))}
    const x=cx-sign*(21+Math.round(step*13)); d(x,y,3,hot);d(x,y,1,cream)
  }
  // A pair of small bats crossing the sunset.
  for(const [x,y,ph] of [[237,55,0],[222,66,2],[448,68,4]]){
    const a=x+Math.round(6*wave(ph)),b=y+Math.round(4*wave(ph+1))
    d(a,b,1,k)
    for(const f of [-1,1]){
      let h=Math.round(3*s(4*t*tau+ph))
      l(a,b,a+f*4,b+h-1,k);l(a,b+1,a+f*4,b+h,k);l(a+f*4,b+h-1,a+f*7,b+h,k)
    }
  }
}
