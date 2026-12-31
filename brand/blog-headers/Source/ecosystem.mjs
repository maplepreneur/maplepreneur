import { blood } from './blood.mjs'
import { mix } from './grid.mjs'

const ink = '#17132c', plum = '#38274f', lilac = '#ab9df2', rose = '#ff6188',
  ice = '#78dce8', gold = '#ffb86a', cream = '#fff7d9', slate = '#66517f'
const tau = 2 * Math.PI

// Match the four-second icon loop twice on the eight-second desk scene.
// Keep the monitor scanlines behind the falling pendant.
function terminal({icon,rect:r,get},t) {
  const x=307, y=27, s=(t*8)%4
  const box=(u,v,w,h,c)=>r(x+u*2,y+v*2,w*2,h*2,c)
  const background=Array.from({length:18},(_,j)=>get(x,y+46+j))
  icon('VampiricCLI',x,y,64)
  const cell=(u,v)=>get(x+2*u,y+2*v)
  const dark=cell(15,12), coral=cell(7,11)
  if(s>=.32 && s<.92) {
    const pulse=1-Math.abs(s-.62)/.30
    const w=Math.floor(6*pulse), h=Math.floor(5*pulse)
    box(15-w,5,2*w+2,1,'#bef6ff')
    box(15,5-h,2,2*h+1,cream)
    if(pulse>.6)for(const u of [12,19])for(const v of [3,7])box(u,v,1,1,cream)
  }
  if(s>=.74 && s<1.52) {
    for(const u of [8,22])box(u,12,2,1,coral)
    for(const u of [8,23])box(u,12,1,1,cream)
  }
  if(s>=.98 && s<1.38) {
    box(19,11,6,4,dark)
    box(19,13,6,1,rose)
    if(s>=1.06 && s<1.30) {
      for(const u of [19,24])box(u,12,1,1,coral)
    } else {
      box(19,12,6,1,rose)
      box(19,14,2,1,cell(11,14))
    }
  }
  if(s>=1.64 && s<2.16) {
    const row=s<1.88?15:s<2.04?17:16
    const teeth=Array.from({length:30},(_,i)=>cell(11+i%10,16+Math.floor(i/10)))
    box(11,15,10,5,dark)
    teeth.forEach((c,i)=>box(11+i%10,row+Math.floor(i/10),1,1,c))
    if(s<1.88) {
      box(13,17,6,2,cell(16,29))
      box(14,18,4,1,rose)
      box(13,19,6,1,cream)
    } else if(s<2.04) {
      for(const u of [8,23])box(u,15,1,1,cream)
      for(const u of [9,22])box(u,17,1,1,cream)
    }
  }
  if(s>=2.04 && s<2.96) {
    const drop=Array.from({length:9},(_,j)=>Array.from({length:16},(_,i)=>cell(8+i,23+j)))
    background.forEach((c,j)=>r(x+16,y+46+j,32,1,c))
    const squash=s>=2.48 && s<2.72
    const shift=s<2.24?0:s<2.72?1:-1
    for(let j=squash?4:1;j<8;j++) {
      for(let i=0;i<16;i++) {
        const c=drop[j][i]
        if(c!==background[j*2])box(8+i,23+j+shift,1,1,c)
      }
    }
    if(squash) {
      box(11,28,10,2,drop[4][7])
      box(12,28,4,1,coral)
      for(const u of [9,22])box(u,27,1,1,rose)
      for(const u of [10,21])box(u,26,1,1,rose)
    } else if(s<2.32 || s>=2.72) {
      for(let i=7;i<=8;i++)box(8+i,23,1,Math.max(1,shift+1),drop[0][i])
    }
  }
}

// A late shift at the Blood desk. Keep the house keys and the coffee cup in view.
export function cli(g,t) {
  blood(g,t,({rect:r, pixel:p, line:l})=>{
    terminal(g,t)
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
  r(x-a-2,56,2*a+4,2,ice);r(x-1,53-a,2,8+a*2,cream)
  for(const [u,v,phase] of [[391,22,.1],[211,42,.42],[417,65,.8]]){
    const h=2+Math.round(1.8*Math.cos(tau*(phase+2*t)))
    r(u-h,v,h*2+1,1,ice);r(u,v-h-1,1,h*2+3,cream)
  }
}

// The same six wing poses and glide as the four-second icon loop.
// Each row covers twelve cells from the left rim to the central fold.
const cloudWings = [
  [
    'eeikkoooossd', 'ook..koooosd', 'ok....koooos', 'ok.....koooo',
    'vok.....kooo', 'vook.....koo', 'ovookk....ko', 'vvveeek....k',
    'vvvvooek....', 'uvvvooek....', 'buvvvvvek.kk', 'kkbuvvvvekee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'okkkkkooooos', 'k.....kkoooo',
    'k.......kkoo', 'vk........ko', 'ovk........k', 'vvvkkkk.....',
    'vvvvooek....', 'uvvvooeok.kk', 'buvvvvveekee', 'kkbuvvvveeee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'ooooooooooos', 'okkkkkkkoooo',
    'k.......kkoo', 'k.........ko', 'ok.........k', 'vvkk........',
    'vvvvkkkk....', 'uvvvooeok.kk', 'buvvvvveekee', 'kkbuvvvveeee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'ooooooooooos', 'oooooooooooo',
    'voookkkkkkoo', 'vokk......ko', 'ok.........k', 'vk..........',
    'vk...kk.....', 'uvk.koekk.kk', 'buvkvvveekee', 'kkbuvvvveeee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'ooooooooooos', 'oooooooooooo',
    'voooookkkkoo', 'voookk....ko', 'ovok.......k', 'vvk.........',
    'vvk.........', 'uvk..kkk....', 'buvk.kvek.kk', 'kkbukvvvekee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'ooooooooooos', 'ooookkkkoooo',
    'vook....kkoo', 'vok.......ko', 'ovk........k', 'vvvk........',
    'vvvvk.......', 'uvvvokkk....', 'buvvvvvek.kk', 'kkbuvvvvekee',
  ],
  [
    'eeioooooossd', 'oooooooooosd', 'okkkkkooooos', 'k.....kkkooo',
    'k........koo', 'vk........ko', 'ovkkk......k', 'vvveekk.....',
    'vvvvooek....', 'uvvvooeok.kk', 'buvvvvveekee', 'kkbuvvvveeee',
  ],
]

function cloudInFlight(g,x,y,t) {
  const time=(t*8)%4
  let pose=0
  if(time>=.16 && time<2.32) {
    const beat=[1,1,0,2,3,4,5,5,6,6,2,0]
    pose=beat[Math.floor((time-.16)/.06)%beat.length]
  } else if(time>=2.32 && time<3.68) {
    pose=time<2.44 || time>=3.56 ? 2 : 7
  }
  // Sample the actual moving clouds and stars behind the cutout.
  const sky=pose && Array.from({length:24},(_,j)=>
    Array.from({length:48},(_,i)=>g.get(x+8+i,y+20+j)))
  g.icon('VampiricCloud',x,y,64)
  if(!pose)return
  const at=(u,v)=>g.get(x+u*2,y+v*2)
  const colors={
    e:at(15,2), k:at(15,1), v:at(4,14), o:at(14,14), s:at(14,11),
    d:at(15,11), b:at(6,21), u:at(7,21), i:at(6,10),
  }
  cloudWings[pose-1].forEach((row,j)=>{
    const cells=row+[...row].reverse().join('')
    for(let i=0;i<cells.length;i++) {
      for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++) {
        const u=i*2+dx, v=j*2+dy
        g.pixel(x+8+u,y+20+v,colors[cells[i]] ?? sky[v][u])
      }
    }
  })
}

export function skyCastle(g,t){
  const { rect:r,disk:d,line:l,poly,rnd }=g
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
  cloudInFlight(g,X-32,11+Math.round(2*Math.sin(tau*t*2)),t)
  for(const [x,y] of [[X,82],[X-9,91],[X+9,91]]){
    const h=y+Math.round(4*Math.cos(tau*(t*2+x/35)))
    d(x,h,2,rose);d(x,h,1,cream)
  }
  for(let i=0;i<5;i++)cloud(50+i*108+Math.round(5*Math.cos(tau*(t+i/5))),152,68,'#443968','#77518a')
}
