import { blood } from './blood.mjs'
import { mix } from './grid.mjs'

const ink = '#17132c', plum = '#38274f', lilac = '#ab9df2', rose = '#ff6188',
  ice = '#78dce8', gold = '#ffb86a', cream = '#fff7d9', slate = '#66517f'
const tau = 2 * Math.PI

// A late shift at the Blood desk. Keep the house keys and the coffee cup in view.
export function cli(g,t) {
  blood(g,t,({icon, rect:r, pixel:p, line:l})=>{
    icon('VampiricCLI',307,27,64)
    const alpha = {v:[7,8,16,8,7],a:[8,21,21,21,30],m:[31,1,6,1,30],p:[127,9,9,9,6],
      n:[31,1,1,1,30],e:[14,21,21,21,6],w:[15,16,12,16,15],' ':[0,0,0,0,0]}
    const phase=(t+.52)%1
    const line='vamp new'.slice(0,Math.min(8,Math.floor(phase*24)))
    l(309,89,312,92,rose);l(312,92,309,95,rose)
    for(const [i,ch] of [...line].entries()) for(const [j,bits] of alpha[ch].entries()){
      for(let n=0;n<7;n++)if(bits & (1<<n))p(316+i*6+j,90+n,i<4?cream:ice)
    }
    if(phase<.34 || Math.cos(t*tau*7)>0)r(316+line.length*6,95,5,2,gold)
    const glow = 1+Math.round(2*(1+Math.sin(t*tau*3)))
    r(338-glow,36,2*glow+2,1,cream);r(338,36-glow,2,2*glow+1,cream)
  },({pixel:p})=>{
    for(let y=0;y<115;y++)for(let x=0;x<480;x++)p(x,y,mix(g.get(x,y),"#141635",.29+y/500))
  })
}

function sky(g,t,high) {
  const { rect:r, disk:d, pixel:p, rnd, line:l }=g
  const colors=high?['#312359','#8759ac','#ef789a','#ffcd9e']:['#171531','#2f3263','#825696','#e6848b']
  for(let y=0;y<160;y+=4){
    const i=Math.floor(y/54)
    r(0,y,480,4,mix(colors[i],colors[i+1],(y%54)/54))
  }
  for(let i=0;i<174;i++){
    const x=rnd(1,479), y=rnd(1,96), power=Math.sin((i/31+2*t)*tau)
    const c=mix('#746ea2',cream,.55+.45*power)
    p(x,y,c)
    if(i%9===1&&power>.1){r(x-1,y,3,1,c);r(x,y-2,1,5,c)}
  }
  const x=high?106:153,y=high?53:47
  d(x,y,19,high?'#ffc684':'#9489cc');d(x,y,17,cream)
  if(!high)d(x+7,y-5,16,'#292855')
  else {r(x-15,y+8,29,2,'#ffaf8f');r(x-10,y+13,24,2,'#fb9e8b')}
  if(!high){
    const u=16+Math.round(t*240),v=78-Math.round(t*76)
    if(t>.11&&t<.42)for(let i=0;i<22;i++)p(u-i,v+Math.round(i/3),mix('#594770',cream,1-i/21))
  }
  for(const [x,y,w] of [[33,74,30],[142,68,44],[245,37,43],[438,73,35],[185,98,40]]){
    const cx=x+Math.round(5*Math.sin((t+x/137)*tau))
    for(let i=-w;i<w;i+=3){
      const h=2*Math.round((1-Math.abs(i)/w)*(rnd(1,4)+Math.sin(i/4)+1))
      r(cx+i,y-h,3,h,high?'#ac69a0':'#5c477e')
    }
    l(cx-w,y,cx+w,y,high?'#ffc48e':'#b57596')
    r(cx-12,y+3,w,1,high?'#e9949f':'#8b5c91')
  }
}

// A reflecting telescope under the northern sky.
export function observatory(g,t) {
  const { rect:r, disk:d, line:l, poly, rnd, icon }=g
  sky(g,t,false)
  for(let i=0;i<3;i++) for(let x=-25;x<520;x+=rnd(25,60)){
    const y=rnd(79,106)+i*15
    const c=['#64457f','#453467','#2f264d'][i]
    poly([[x-65,160],[x-22,y+14],[x,y],[x+25,y+19],[x+65,160]],c)
    poly([[x-22,y+14],[x,y],[x-5,y+9],[x-12,y+11]],['#a86998','#744f91','#503566'][i])
  }
  poly([[98,160],[216,132],[284,112],[394,113],[445,136],[486,144],[486,160]],ink)
  for(let i=0;i<80;i++){
    const x=rnd(0,480), y=Math.round(156-35*Math.exp(-(((x-343)/116)**2))), h=rnd(10,35)
    for(let j=0;j<3;j++)poly([[x,y-h+j*h/5],[x-h/5,y-h/2+j*h/4],[x+h/5,y-h/2+j*h/4]],ink)
    r(x-1,y,3,24,ink)
  }
  r(0,152,480,12,ink)
  const x=337
  for(const [rad,c] of [[61,ink],[58,'#bc819b'],[56,slate],[45,'#42375e']])d(x,75,rad,c)
  for(let i=-2;i<=2;i++){
    const dx=i*21
    l(x+dx,76,x+dx*.56,28+Math.abs(i)*3,ink)
    l(x+dx-2,76,x+dx*.56-2,28+Math.abs(i)*3,lilac)
  }
  r(276,76,122,55,ink); r(280,78,114,48,slate)
  for(let i=0;i<8;i++){
    const xx=282+i*14
    r(xx,85,11,32,plum); r(xx+2,87,7,26,gold); r(xx+3,88,2,24,cream)
    r(xx,100,11,2,ink)
  }
  for(const y of [73,121,133]) {r(270,y,134,9,ink);r(272,y+1,130,2,'#d08d95');r(275,y+3,124,3,slate)}
  // The tube and brass objective aim at the moon.
  for(const [w,y,c] of [[17,0,ink],[14,0,'#756090'],[8,-5,'#a589bf'],[3,-9,'#e6c5bc']]){
    for(let i=0;i<79;i++)r(232+i,29+Math.floor(i*.5)+y-w/2,1,w,c)
  }
  for(const i of [233,241,267,294]){
    const h=27+Math.floor((i-232)*.5)
    for(let j=0;j<7;j++)l(i+j+5,h-12,i+j-5,h+13,[ink,gold,gold,'#bf6971','#bf6971',plum,ink][j])
  }
  for (const [rad,c] of [[44,ink],[41,'#c06a85'],[39,gold],[38,ink],[35,'#27203f']])d(x,70,rad,c)
  icon('VampiricTech',x-32,38,64)
  const peak=Math.max(0,Math.sin(tau*(2*t+.16)))
  const a=Math.round(6*peak)
  r(x-a-2,50,2*a+4,2,ice);r(x-1,46-a,2,10+a*2,cream)
  for(const [u,v,phase] of [[391,22,.1],[211,42,.42],[417,65,.8]]){
    const h=2+Math.round(1.8*Math.cos(tau*(phase+2*t)))
    r(u-h,v,h*2+1,1,ice);r(u,v-h-1,1,h*2+3,cream)
  }
}

export function skyCastle(g,t){
  const { rect:r,disk:d,line:l,poly,icon,rnd }=g
  sky(g,t,true)
  function cloud(cx,y,size,c,top) {
    const lobes=[]
    for(let i=-size;i<size;i+=13){
      const radius=8+Math.round(Math.abs(Math.cos(i/size*1.5))*rnd(6,16))
      lobes.push([cx+i,radius])
    }
    for(const [x,radius] of lobes)d(x,y,radius,top)
    for(const [x,radius] of lobes)d(x,y+3,radius,c)
    r(cx-size,y,2*size,17,c)
  }
  for(let j=0;j<2;j++){
    for(let i=0;i<5;i++)cloud(52+i*108+Math.round(7*Math.sin(tau*(t+i/5))),110+j*23,62,j?'#925e97':'#d783a6',j?'#ffb19e':'#ffd4ad')
  }
  const X=329
  for(const [dx,w,y] of [[-92,22,103],[92,22,103],[-65,33,76],[65,33,76],[0,104,99]]){
    const x=X+dx, left=x-Math.floor(w/2)
    r(left,y,w,53,ink);r(left+2,y+2,w-4,44,slate);r(left+3,y+2,4,44,lilac)
    if(dx){
      poly([[left-4,y],[x,y-25],[left+w+4,y]],ink)
      poly([[left,y-2],[x,y-22],[x+3,y-2]],'#916fbe')
      r(x-1,y-29,3,11,ink);d(x,y-30,2,gold)
    }
    for(let j=left+7;j<left+w-4;j+=10){
      d(j,y+10,3,ink);r(j-3,y+10,7,13,ink);r(j-2,y+10,5,10,gold);r(j-2,y+10,2,9,cream)
    }
    r(left-3,y,w+6,5,ink);r(left-2,y+1,w+4,2,'#d58c9a')
    r(left-1,y+24,w+2,4,ink);r(left,y+24,w,2,'#c78297')
  }
  for(const s of [-1,1]){
    for(let j=0;j<8;j++) r(X+s*(34+j*4),43,2,1,'#fee0b2')
    for(let j=0;j<5;j++)r(X+s*65,43+j*2,1,2,gold)
    const u=(t*3+(s===1?.5:0))%1, x=X+s*(65-Math.max(0,Math.round(45*u)-9)), y=52-Math.min(9,Math.round(45*u))
    d(x,y,3,rose);d(x,y,1,cream)
  }
  icon('VampiricCloud',X-32,11+Math.round(2*Math.sin(tau*t*2)),64)
  for(const [x,y] of [[X,82],[X-9,91],[X+9,91]]){
    const h=y+Math.round(4*Math.cos(tau*(t*2+x/35)))
    d(x,h,2,rose);d(x,h,1,cream)
  }
  for(let i=0;i<5;i++)cloud(50+i*108+Math.round(5*Math.cos(tau*(t+i/5))),152,68,'#443968','#77518a')
}
