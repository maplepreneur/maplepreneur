// Moonlit archive. The left window stays open for a title, the vault fits the desktop crop.
import { mix } from './grid.mjs'

// Beacon. Two four-second beats in the eight-second scene.
// Cell positions and timing match the 32-pixel sprite in tools/icon-motion/keep.py.
const wall = [
  "................",
  "................",
  "...............q",
  "...............q",
  "..............qp",
  "..............qp",
  ".............qpp",
  ".............qpp",
  "............qp..",
  "............qp..",
  ".......i...qp...",
  "......il...qp...",
  "......il...qp...",
  ".....ill...qp...",
  "....illlv..qp...",
  "....llllv..qp...",
  "...........qpmmm",
  ".....illlv.qpppp",
  ".....ilklv.qpppp",
  ".....idkdv.qppp.",
  ".....idkdv.qpp..",
  ".....illlv.qp...",
  ".....illv.qpp...",
  ".....ill.qpp....",
  "....vilv.qpp....",
  "...lvilv.qpp....",
  "...lvilv.qpp....",
  "...lvilv.qpp....",
  "...lvilv.qpp....",
  "..llvilv.qpp....",
  "................",
  "................",
]
const stars = [
  ["..cc..", "..cc..", ".cccc.", "ccwwcc", ".cccc.", "..cc..", "..cc.."],
  ["......", "..cc..", "..cc..", "ccwwcc", "..cc..", "..cc..", "......"],
  ["..cc..", "..ww..", ".cwwc.", "cwwwwc", ".cwwc.", "..ww..", "..cc.."],
]
const drops = [
  [".pp.", ".pp.", "qppm", "qppm", ".pm."],
  [".pp.", ".pp.", ".pp.", "qppm", "qppm", ".pm."],
  [".pp.", "qppm", ".pm."],
]
const palette = {"k": "#1B1524", "d": "#372B55", "p": "#FF79C6", "q": "#FFB8E2", "m": "#C34C9D", "v": "#9063D4", "l": "#BD93F9", "i": "#DCC2FF", "c": "#8BE9FD", "w": "#FFF7D9"}
// Centisecond, star shape, drop top, drop shape, window light, wave height.
const poses = [
  [0, 0, 23, 0, 0, -1],
  [20, 1, 22, 0, 0, -1],
  [36, 0, 22, 1, 0, -1],
  [52, 0, 23, 1, 0, -1],
  [60, 0, 24, 1, 0, -1],
  [68, 1, 27, 2, 0, 29],
  [76, 1, 26, 2, 0, 27],
  [84, 1, 24, 0, 0, 25],
  [92, 0, 23, 0, 0, 23],
  [100, 0, 22, 0, 1, 21],
  [108, 0, 22, 0, 2, 19],
  [116, 0, 22, 0, 3, 17],
  [124, 0, 23, 0, 3, 15],
  [132, 0, 23, 0, 3, 13],
  [140, 2, 23, 0, 3, 11],
  [148, 2, 23, 0, 3, 9],
  [156, 2, 23, 0, 3, 7],
  [164, 2, 23, 0, 3, 5],
  [172, 2, 23, 0, 3, 3],
  [184, 2, 23, 0, 3, -1],
  [204, 0, 23, 0, 3, -1],
  [228, 1, 24, 0, 3, -1],
  [244, 0, 23, 0, 3, -1],
  [260, 2, 22, 0, 3, -1],
  [284, 0, 22, 0, 3, -1],
  [308, 0, 23, 0, 2, -1],
  [320, 0, 23, 0, 1, -1],
  [332, 0, 24, 0, 0, -1],
  [344, 1, 24, 0, 0, -1],
  [364, 0, 23, 0, 0, -1],
]

export function beacon(g, x, y, t) {
  const tick = Math.round(t * 800) % 400
  const [, star, top, drop, windows, wave] = poses.findLast(([start]) => start <= tick)
  const cells = []
  wall.forEach((row,j) => [...row].forEach((key,i) => {
    if (key === '.') return
    let shadow = ({q:'m',i:'v'})[key] || key
    if (i === 7 && j >= 21-windows && j <= 20) key = shadow = j < 20 ? 'c' : 'w'
    if (j === wave && 'ilvpqm'.includes(key)) key = shadow = i >= 11 ? 'w' : 'c'
    cells.push([i,j,key], [31-i,j,shadow])
  }))
  for (const [left, y0, sprite] of [[13,9,stars[star]], [14,top,drops[drop]]]) {
    sprite.forEach((row,j) => [...row].forEach((key,i) => {
      if (key !== '.') cells.push([left+i,y0+j,key])
    }))
  }
  for (const [i,j,peak] of [[7,6,168],[24,5,192],[26,8,256]]) {
    if (Math.abs(tick-peak) <= 20) cells.push([i,j,'w'])
    if (Math.abs(tick-peak) <= 8) cells.push([i+1,j,'c'],[i-1,j,'c'],[i,j+1,'c'],[i,j-1,'c'])
  }
  const pixel = (i,j,key) => g.rect(x+i*2,y+j*2,2,2,palette[key])
  for (const [i,j] of cells) {
    pixel(i-1,j,'k')
    pixel(i+1,j,'k')
    pixel(i,j-1,'k')
    pixel(i,j+1,'k')
  }
  for (const [i,j,key] of cells) pixel(i,j,key)
}

export function hemocortex(g, t) {
  const { rect:r, disk:d, pixel:p, line:l, poly, rnd } = g
  const ink = '#141125', stone = '#38294e', lilac = '#ab9df2', rose = '#ff6188',
    ice = '#78dce8', gold = '#ffc888', cream = '#fff7d9', brass = '#99526b'
  const X = 328, tau = 2 * Math.PI
  const wave = (phase, speed = 1) => Math.sin((t * speed + phase) * tau)
  function spark(x, y, a, color) {
    r(x-a,y,2*a+1,1,color)
    r(x,y-a-1,1,2*a+3,color)
    p(x,y,cream)
  }

  // An alpine lake beneath the arched lookout.
  for (let y=0;y<122;y+=4) {
    const c = y<64 ? mix('#171630','#52438b',y/64) : mix('#52438b','#ec7f95',(y-64)/49)
    r(0,y,217,4,c)
  }
  for (let i=0;i<98;i++) {
    const x=rnd(4,199), y=rnd(2,78), glow = wave(i/13,2)
    p(x,y,mix('#655887',cream,.55+.4*glow))
    if (i%18===1 && glow>.25) spark(x,y,1,lilac)
  }
  d(153,43,18,'#9288ce')
  d(153,43,16,'#c4d9f4')
  d(153,43,14,cream)
  for(const [x,y,a] of [[148,38,3],[158,51,2],[143,47,1]]) d(x,y,a,'#e8e5fa')
  for (const [x,y,w] of [[105,70,39],[165,51,24],[18,55,43],[72,81,17]]) {
    const dx=x+Math.round(4*wave(x/27))
    for(let i=-w;i<=w;i+=4){
      const h=2*Math.round((1-Math.abs(i)/w)*(rnd(1,3)+2))
      r(dx+i,y-h,4,h,'#684b8c')
    }
    r(dx-w-6,y,2*w+4,1,'#bc79ab')
    r(dx+2,y+3,w,1,'#b870a5')
  }
  for (let i=0;i<3;i++) {
    for(let x=-10;x<239;x+=rnd(18,41)) {
      const top=rnd(70,93)+i*9
      poly([[x-46,122],[x-9,top+7],[x,top],[x+26,top+18],[x+48,122]],['#694d88','#493c72','#292449'][i])
    }
  }
  r(0,117,209,18,'#52417a')
  for(let j=0;j<90;j++) {
    const x=rnd(0,203), y=rnd(117,132)
    r(x+Math.round(2*wave(x/227,2)),y,rnd(2,10),1,Math.abs(150-x)<9 ? '#ef96a9' : '#846598')
  }
  // Warm slit windows catch the last light in a distant castle.
  for(const [x,w,y] of [[25,12,89],[36,20,97],[48,17,84],[64,10,95],[37,8,80]]) {
    r(x,y,w,119-y,'#251f42')
    poly([[x-2,y],[x+w/2,y-w-3],[x+w+1,y]],'#251f42')
    l(x+w/2,y-w-3,x+w+1,y,'#916195')
    for(let n=x+3;n<x+w-2;n+=5) for(let j=y+3;j<113;j+=7) r(n,j,2,3,rnd(0,2)?'#e68479':'#664779')
  }
  for(let i=0;i<55;i++){
    const x=rnd(-4,210), h=(x<37||x>170)?rnd(17,42):rnd(4,12)
    for(let j=0;j<3;j++) poly([[x,134-h+j*h/5],[x-h/6,134-h/2+j*h/4],[x+h/6,134-h/2+j*h/4]],ink)
  }
  for (let x=0;x<213;x++){
    const h=61-Math.floor(Math.sqrt(Math.max(0,114*114-(x-97)**2))*.7)
    r(x,0,1,h+7,ink); r(x,0,1,h+3,'#684e7d'); r(x,0,1,h,stone)
  }
  r(0,131,206,29,ink);r(0,132,206,3,'#85628e');r(0,135,206,4,stone)

  // Stone ribs and dark recesses behind the brass and amethyst mechanism.
  r(201,0,279,160,stone)
  for(let y=0;y<132;y+=9) for(let x=189+(y%2)*11;x<480;x+=23){
    r(x,y,22,8,rnd(0,1)?'#443559':'#48365e')
    r(x,y,22,1,'#544169')
  }
  for (const [radius,c] of [[73,ink],[70,'#73517a'],[67,stone],[63,'#a66882'],[62,ink],[60,'#211834']]) {
    d(X,68,radius,c);r(X-radius,68,radius*2+1,66,c)
  }
  for(let y=0;y<48;y++){
    const w=Math.floor(Math.sqrt(48*48-y*y))
    r(X-w,69-y,2*w+1,1,mix('#754065','#32234e',y/48))
    r(X-w,69+y,2*w+1,1,mix('#754065','#32234e',y/48))
  }
  for (const [radius,c] of [[54,brass],[52,ink],[49,gold],[48,'#44315d'],[46,'#96658c'],[45,'#312345']]){
    d(X,69,radius,c)
  }
  for(let j=0;j<32;j++){
    const angle=tau*j/32
    const x=Math.round(X+51*Math.cos(angle)), y=Math.round(69+51*Math.sin(angle))
    d(x,y,j%4===0?3:1,j%4===0?'#83435f':'#cf836f')
    if(j%4===0)d(x,y,1,wave(j/32,2)>0?cream:gold)
  }
  for(let j=0;j<16;j++){
    const a=tau*(j+0.5)/16
    l(X+42*Math.cos(a),69+42*Math.sin(a),X+45*Math.cos(a),69+45*Math.sin(a),'#765085')
  }
  // A pair of racked storage spires. Status lamps brighten in sequence.
  for(const side of [-1,1]){
    const x=X+side*94
    for(const cx of [x-side*24,x+side*24,x+side*39]){
      r(cx-5,0,11,135,ink);r(cx-3,0,7,134,'#533c69');r(cx-2,0,2,133,'#80608e')
      for(const y of [0,8,117,125]){r(cx-8,y,17,7,ink);r(cx-7,y,15,3,'#956385');r(cx-6,y+3,13,2,stone)}
    }
    for(const [rad,c] of [[23,ink],[20,'#70537e'],[18,'#27203f']]){
      d(x,38,rad,c);r(x-rad,38,2*rad+1,90,c)
    }
    for(const [rad,c] of [[9,ink],[7,brass],[6,'#201933']]) d(x,32,rad,c)
    spark(x,32,3,side<0?ice:rose)
    for(let j=0;j<7;j++){
      const y=45+j*11
      r(x-16,y,33,10,ink);r(x-14,y+1,29,7,'#49365d')
      r(x-14,y+1,29,1,'#856594');r(x-13,y+3,18,4,'#241d3a')
      for(let a=0;a<5;a++)r(x-12+a*3,y+4,2,2,'#715887')
      const on=wave(j/7,2)>.42
      r(x+7,y+3,2,3,on?cream:'#ba6076');r(x+11,y+3,2,3,on?ice:'#5e7498')
    }
  }

  // The two conduits meet at the plinth. Packets return through a second circuit.
  r(0,138,480,22,ink);r(193,133,287,27,'#27203a')
  for(const y of [133,140,151])r(193,y,287,1,'#4d3a5e')
  for(let j=-5;j<7;j++)l(X+j*23,133,X+j*27,159,'#483957')
  for(const side of [-1,1]){
    const color=side<0?ice:rose
    for(let j=0;j<2;j++){
      const y=82+j*18, width=21-j*8
      const xy=i=>[X+side*(75-Math.min(i,width)-Math.max(0,i-width-(125-y))),Math.min(125+j*4,y+Math.max(0,i-width))]
      const count=75-36+125-y
      for(const [size,c] of [[4,ink],[2,'#6e4776'],[1,'#b87897']]) {
        for(let i=0;i<=count;i++) d(...xy(i),size,c)
      }
      for(let n=0;n<2;n++){
        const phase=(2*t+n*.5+.11+j*.21+side*.08)%1
        const pos=Math.round((j===0?phase:1-phase)*count)
        for(let k=7;k>=0;k--){
          const z=pos+(j===0?-k:k)
          if(z<0||z>count)continue
          d(...xy(z),k===0?3:1,mix('#824170',color,1-k/9))
        }
        d(...xy(pos),1,cream)
      }
    }
  }
  for(const [y,w,h,c] of [[120,39,12,ink],[121,37,4,brass],[122,34,1,gold],[127,41,12,ink],[128,39,3,'#70507a'],[134,46,7,ink],[135,44,2,'#ac7088']]) r(X-w,y,2*w+1,h,c)
  for(let j=-6;j<=6;j++)r(X+j*5-1,131,3,2,wave(j/15,2)>.2?gold:'#844f73')
  for(let j=0;j<14;j++){
    const x=X+rnd(-33,33), y=142+rnd(0,16)
    r(x+Math.round(2*wave(j/14,2)),y,rnd(4,11),1,Math.abs(x-X)<14?'#954360':'#5f416b')
  }
  // A floating keep, with motes rising from the console.
  for(let j=0;j<28;j++){
    const x=X+rnd(-43,43), y=113-Math.floor(82*((t+j/28)%1))
    if(Math.hypot(x-X,y-69)<42)p(x,y,j%2?gold:lilac)
  }
  for(const [x,y,phase] of [[299,47,0],[357,83,.3],[351,39,.7],[306,96,.9]]) {
    spark(x,y,1+Math.round(1+wave(phase,2)),phase>.4?ice:gold)
  }
  beacon(g,X-32,36+Math.round(2*wave(0,2)),t)
}
