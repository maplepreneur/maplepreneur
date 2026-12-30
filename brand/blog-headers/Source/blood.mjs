// A little test run above the city. Draw at 480 × 160, with the desk in the phone crop.
import { twilight } from './twilight.mjs'
import { mix } from './grid.mjs'

export function blood(g, t, display, night) {
  const { rect: r, pixel: p, line: l, disk: d, poly, icon, rnd } = g
  const ink = '#191429', plum = '#382643', shell = '#cc8290', cream = '#fff3cb'
  const gold = '#ffd866', pink = '#ff6188', green = '#a9dc76', blue = '#78dce8'
  const wave = (phase, n = 1) => Math.sin(Math.PI * 2 * (phase + n * t))
  const phase = (t + .68) % 1
  twilight(g, t)
  if (night) night(g)
  // The window, a sliver of reflected light and a walnut sill.
  for (const x of [57, 241, 452]) {
    r(x, 0, 8, 129, ink)
    r(x + 6, 0, 2, 129, '#664768')
    r(x - 1, 0, 1, 129, '#392849')
  }
  r(0, 115, 480, 9, ink)
  r(0, 116, 480, 2, '#724767')
  r(0, 124, 480, 36, '#542e49')
  r(0, 124, 480, 2, '#c96967')
  for (let i = 0; i < 145; i++)
    r(rnd(0, 480), rnd(126, 160), rnd(2, 36), 1, g.choose(['#764053', '#472742', '#65324b']))
  // A short stack of reference manuals catches the last light.
  for (const [x,y,w,c] of [[219,122,64,'#9461ac'],[216,115,57,'#d46568'],[224,108,56,'#558c9f']]) {
    r(x-1,y-1,w+2,9,ink); r(x,y,w,7,c); r(x+4,y+1,w-5,5,'#d69279')
    r(x+5,y+1,w-6,2,'#ffcf8f'); r(x+12,y+4,17,1,'#b97064')
  }
  // A tiny jade plant on the books.
  for (const [dx,dy] of [[-13,-13],[10,-20],[15,-8],[-5,-24],[-7,-6]]) {
    l(249,94,249+dx,94+dy,'#74ad7a')
    d(249+dx,94+dy,5,ink); d(249+dx,94+dy,4,'#327279')
    d(248+dx,92+dy,3,'#60977d'); r(247+dx,90+dy,3,1,green)
  }
  r(239,92,21,3,ink); r(240,92,19,2,'#ffac72')
  poly([[240,95],[258,95],[255,107],[243,107]],'#b54f60')
  r(243,95,5,11,'#ee765c'); r(251,95,6,3,'#713851')
  // Monitor with a stepped plastic bezel, power light and ventilation slots.
  r(274,128,144,7,'#301b36')
  r(324,104,36,25,ink); r(329,117,26,11,'#84506a'); r(330,123,22,5,shell)
  r(311,127,61,6,ink); r(314,127,54,3,'#d27b79')
  r(274,15,134,104,ink); r(270,19,142,96,ink)
  r(275,17,130,98,'#935875'); r(272,20,134,92,'#b97586')
  r(275,17,127,2,'#ffd09b'); r(273,20,2,86,'#f99a87'); r(406,20,3,91,'#543659')
  r(280,23,119,83,plum); r(278,25,123,79,plum)
  r(281,26,117,76,'#161326')
  for (let y = 0; y < 76; y += 2) r(281,26+y,117,1,mix('#211a33','#302043',1-y/76))
  for (let x=285;x<310;x+=4) r(x,109,2,4,plum)
  r(381,109,13,4,plum); r(383,110,4,2,green)
  if (display) display(g, t)
  else bloodTest()
  function bloodTest() {
    // Two checks sweep through in order, like a build status panel.
    icon('Blood', 285, 47 + Math.round(wave(0,2)), 32)
    const letters = {
      b:[127,72,68,68,56], l:[0,65,127,64,0], o:[56,68,68,68,56], d:[56,68,68,72,127],
      t:[4,63,68,64,32], e:[56,84,84,84,24], s:[72,84,84,84,32], ' ':[0,0,0,0,0]
  }
  const label = (text,x,y,c) => [...text].forEach((ch,i) => letters[ch].forEach((col,j) => {
    for(let k=0;k<7;k++) if(col & (1<<k)) p(x+i*6+j,y+k,c)
  }))
  l(319,43,322,46,pink); l(322,46,319,49,pink)
  label('blood test'.slice(0,Math.min(10,Math.floor(phase*50))),327,43,cream)
  if (phase<.21 || wave(0,6)>0) r(327+6*Math.min(10,Math.floor(phase*50)),50,4,1,gold)
  for (const [i,y] of [60,73].entries()) {
    const done = Math.min(1,Math.max(0,(phase-.22-i*.2)*5.5))
    r(330,y,56,3,plum); r(330,y,Math.round(56*done),3,done===1?green:blue)
    if (done===1) for (const v of [0,1]) {
      l(318,y+v,321,y+3+v,green); l(321,y+3+v,326,y-2+v,green)
    }
  }
  }
  // Keyboard with a coral return key and space bar.
  poly([[293,134],[378,134],[391,153],[282,153]],ink)
  poly([[294,135],[377,135],[386,149],[286,149]],shell)
  for(let j=0;j<3;j++) for(let i=0;i<12;i++) {
    const x=295-2*j+i*7, y=136+j*4
    r(x,y,6,3,plum); r(x,y,5,2,i===11?pink:'#ffd6ad')
  }
  r(316,144,34,3,plum); r(316,144,33,2,cream)
  // Hot enamel mug, with three wisps of steam curling up over the rim.
  r(407,144,47,3,'#341d38'); r(435,119,13,18,ink); r(436,121,10,14,'#ba6671')
  r(437,124,6,8,ink); r(408,114,31,31,ink); r(410,116,27,26,'#aa4a63')
  r(410,118,21,22,'#ed625e'); r(412,119,3,19,'#ff9568')
  r(408,114,31,4,'#ffe1a9'); r(411,114,25,2,'#5f3240')
  l(419,126,423,130,cream); l(423,130,419,134,cream); r(425,134,6,1,cream)
  for(let i=0;i<3;i++) for(let j=0;j<20;j++) {
    const y=111-j, x=417+i*6+Math.round(2*wave(i/3+j/14,2))
    const bright=(1-j/20)*(.55+.23*wave(i/3-j/17,2))
    r(x,y,2,1,mix(g.get(x,y),cream,bright))
  }
}
