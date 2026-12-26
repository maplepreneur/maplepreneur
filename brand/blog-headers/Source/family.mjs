// A loop around the neighbourhood, seen through the exercise room window.
import { mix } from './grid.mjs'

const ink = '#1b1524',
  indigo = '#302340',
  violet = '#534269',
  lilac = '#b396c9'
const cream = '#fff7d9',
  gold = '#ffd866',
  peach = '#ffb66a',
  flame = '#f37350',
  red = '#ff456f'
const cyan = '#78dce8',
  teal = '#34889e',
  oak = '#965145',
  cherry = '#633645',
  shadow = '#46243b'
const sine = (angle) => Math.sin(2 * Math.PI * angle)
const cos = (angle) => Math.cos(2 * Math.PI * angle)
const round = Math.round

function brush(g, x = 0, y = 0) {
  const { rect: r, line: l, disk: o, pixel: d, poly } = g.layer(round(x), round(y))
  function p(color, ...xy) {
    const pts = []
    for (let i = 0; i < xy.length; i += 2) pts.push([xy[i], xy[i + 1]])
    poly(pts, color)
  }
  function stroke(color, ...xy) {
    for (let i = 2; i < xy.length; i += 2) l(xy[i - 2], xy[i - 1], xy[i], xy[i + 1], color)
  }
  function tube(x1, y1, x2, y2, radius, color) {
    const n = Math.max(1, Math.abs(x2 - x1), Math.abs(y2 - y1))
    for (let i = 0; i <= n; i++) o(x1 + ((x2 - x1) * i) / n, y1 + ((y2 - y1) * i) / n, radius, color)
  }
  return { r, l, o, d, p, stroke, tube }
}

function park(g, t) {
  const { r, l, o, d, p, stroke } = brush(g)
  const { rnd, choose } = g
  // The sun sits low between two banks of maples.
  const sky = ['#66579a', '#d77897', '#ffaf7c', '#ffe696']
  for (let y = 0; y < 60; y += 2) {
    const i = Math.floor(y / 20)
    r(140, y, 320, 2, mix(sky[i], sky[i + 1], (y % 20) / 20))
  }
  for (const [radius, c] of [
    [31, '#ffa574'],
    [23, '#ffb869'],
    [17, '#ffd977'],
    [13, '#fff3b6'],
  ])
    o(319, 41, radius, c)
  for (const [x, y, w] of [
    [188, 35, 61],
    [258, 26, 34],
    [308, 45, 22],
    [348, 31, 48],
    [315, 14, 17],
    [383, 17, 23],
  ]) {
    const u = x + round(sine(t + x / 15) * 5)
    for (let i = -w; i < w; i += 3) {
      const h = round((1 - Math.abs(i) / w) * rnd(3, 10))
      r(u + i, y - h, 3, h, mix('#da7c95', '#ffca75', y / 46))
    }
    r(u - w, y, w * 1.5, 1, '#ffda93')
    r(u - w - 6, y + 3, w, 1, '#ffd38c')
  }
  for (const [a, b] of [
    [0, 0],
    [12, 4],
    [23, -2],
  ]) {
    const x = round(163 + ((t + 0.8 + a / 275) % 1) * 275)
    const y = 19 + b + round(sine(2 * t + a) * 2)
    const h = round(cos(12 * t + b / 5) * 2)
    stroke('#9c5677', x - 3, y - h, x, y + 1, x + 3, y - h)
  }
  // Town, winding lawn and sunlit running track.
  for (let x = 158; x < 449; x += 8) {
    const y = rnd(48, 59)
    const wall = choose(['#d58778', '#d37a72', '#e29276'])
    r(x, y, 9, 23, wall)
    r(x + 3, y - 2, 4, 3, wall)
    for (let v = y + 2; v < 63; v += 4) r(x + 1, v, 3, 1, '#ffbc75')
  }
  for (let x = 160; x < 443; x += 5) o(x, rnd(60, 67), rnd(5, 9), choose(['#ab5b72', '#b95555', '#ce6947']))
  r(159, 64, 282, 14, '#e29048')
  r(159, 67, 282, 2, '#ffc657')
  r(159, 72, 282, 10, '#9b6942')
  for (let i = 0; i < 135; i++)
    r(rnd(168, 426), rnd(66, 77), rnd(2, 12), 1, choose(['#ef9d45', '#ffd05e', '#db8849']))
  r(160, 79, 290, 20, '#da835e')
  r(160, 79, 290, 3, '#ffc773')
  r(160, 82, 290, 1, '#ffdf92')
  r(160, 98, 290, 3, '#f6b358')
  for (let i = 0; i < 50; i++)
    r(rnd(160, 423), rnd(83, 96), rnd(3, 20), 1, choose(['#ee9c6c', '#cf7255', '#ffb679']))
  for (const [x, h] of [
    [184, 34],
    [233, 29],
    [361, 27],
    [423, 46],
    [198, 18],
  ]) {
    const y = 66 - h
    p(cherry, x - 5, 69, x - 1, y, x + 3, y, x + 1, 50, x + 5, 69)
    l(x, 53, x - 11, y, cherry)
    l(x + 2, 52, x + 14, y + 2, cherry)
    l(x + 1, 53, x + 2, 66, '#ff9956')
    for (let k = 0; k < 20; k++) {
      const u = x + rnd(-14, 14),
        v = y + rnd(-11, 8),
        rad = rnd(4, 10)
      o(u, v, rad, choose(['#ab404f', '#c34c47', '#bc4653']))
      o(u + 2, v - 2, rad - 2, choose(['#e35647', '#ff8450', '#f66942']))
      r(u, v - rad, rnd(2, 6), 2, '#ffac51')
      d(u + 4, v - rad + 2, gold)
    }
  }
  r(168, 70, 269, 2, '#9f5b55')
  r(168, 69, 269, 1, '#ffd17b')
  for (let x = 170; x < 437; x += 29) {
    r(x, 67, 3, 10, '#995150')
    r(x + 1, 67, 1, 10, '#ffbc6e')
  }
  for (let i = 0; i < 14; i++) {
    const u = (t + i / 14) % 1,
      x = round(209 + ((i * 53) % 173) + u * 20 + 6 * sine(2 * u)),
      y = round(-4 + 104 * u)
    r(x, y, 2, 2, i % 3 ? flame : gold)
    d(x + 2, y + (cos(5 * u) > 0 ? 0 : 1), red)
  }
}

function wheel(b, x, y, rad, travel) {
  const { o, l, d } = b
  o(x, y, rad, ink)
  o(x, y, rad - 2, lilac)
  for (let i = 0; i < 3; i++) {
    const a = travel / rad + (i * Math.PI) / 3,
      u = round((rad - 2) * Math.sin(a)),
      v = round((rad - 2) * Math.cos(a))
    l(x - u, y - v, x + u, y + v, violet)
  }
  d(x, y, cream)
}
function stroller(g, x, y, t) {
  const b = brush(g, x, y)
  const { l, r, o, p, stroke, tube, d } = b
  // Forward-facing jogger, folding hood and a tiny passenger.
  r(13, 0, 39, 2, '#a85651')
  wheel(b, 20, -4, 5, x)
  wheel(b, 44, -3, 4, x)
  tube(20, -5, 39, -17, 1, ink)
  tube(44, -4, 16, -24, 1, ink)
  stroke(lilac, 19, -6, 37, -19)
  stroke(cream, 43, -5, 15, -25)
  tube(14, -24, 19, -24, 1, ink)
  r(23, -8, 14, 2, indigo)
  p(ink, 19, -17, 23, -27, 29, -31, 35, -31, 40, -26, 33, -21, 33, -13)
  p(violet, 20, -18, 24, -27, 29, -30, 34, -30, 38, -27, 27, -20, 26, -16)
  p(lilac, 21, -20, 24, -27, 29, -30, 34, -30, 38, -27, 31, -27)
  stroke(cream, 25, -28, 30, -30, 34, -30, 37, -28)
  o(32, -22, 5, indigo)
  o(33, -22, 4, peach)
  r(29, -27, 7, 3, red)
  r(28, -25, 9, 2, '#ff98a4')
  o(32, -28, 2, cream)
  d(35, -22, ink)
  d(34, -20, oak)
  const wave = round(2 * sine(t * 4))
  l(35, -17, 39, -21 + wave, indigo)
  o(39, -21 + wave, 1, cream)
  p(ink, 21, -19, 32, -19, 42, -16, 42, -12, 38, -10, 26, -10)
  p(teal, 23, -18, 31, -18, 41, -15, 38, -12, 28, -12)
  p(cyan, 23, -18, 32, -18, 40, -16, 34, -15, 27, -16)
  r(24, -18, 5, 1, cream)
  o(29, -14, 2, ink)
  d(29, -15, gold)
}

// Key poses for one leg, starting at heel strike. The rear foot lifts as the
// weight leaves the front foot, then swings through underneath the knee.
const poses = [
  [5, 10, 9, -3],
  [5, 9, 6, -3],
  [4, 9, 2, -3],
  [3, 10, -1, -3],
  [1, 10, -4, -4],
  [-1, 10, -8, -6],
  [-3, 10, -11, -9],
  [-3, 10, -13, -12],
  [0, 10, -10, -14],
  [4, 9, -4, -12],
  [7, 8, 3, -9],
  [7, 9, 8, -6],
]
function runner(g, x, y, step, mom) {
  const { p, tube, r, o, l, d, stroke } = brush(g, x, y)
  const rise = [0, 1, 2, 2, 1, 0, -1, -2, -2, -1, 0, 0][step]
  const shirt = mom ? cyan : red,
    fold = mom ? teal : '#ab3659'
  const skin = '#e2774f'
  const cast = round(-4 * cos(step / 12))
  r(-12, 0, 26, 1, '#ae574b')
  // Hips move vertically twice each stride. Support feet stay on the path.
  const h = -23 + [0, 2, 2, 1, -1, -2][step % 6]
  function leg(near) {
    const [a, b, c, e] = poses[(step + (near ? 0 : 6)) % 12]
    const foot = e,
      knee = h + b
    const shade = near ? skin : '#934552'
    tube(-1, h, a, knee, 3, ink)
    tube(a, knee, c, foot, 2, ink)
    tube(-1, h, a, knee, 2, mom ? violet : shade)
    tube(a, knee, c, foot, 1, mom ? violet : shade)
    if (!mom) tube(-1, h, a * 0.65, h + b * 0.7, 3, near ? indigo : ink)
    if (near) l(a + 1, knee, c + 1, foot - 2, mom ? lilac : peach)
    r(c - 1, foot - 2, 3, 3, cream)
    r(c - 2, foot, 6, 3, ink)
    r(c, foot + 1, 6, 2, ink)
    r(c - 1, foot, 4, 2, mom ? red : teal)
    r(c - 1, foot + 2, 6, 1, cream)
    d(c + 3, foot + 1, mom ? peach : cyan)
  }
  leg(false)
  leg(true)
  const b = brush(g, x, y + h)
  function arm(near) {
    const swing = near ? cast : -cast
    const ex = near || mom ? 1 + swing * 2 : 8,
      ey = -8
    const hx = near || mom ? ex + 7 : 15,
      hy = near || mom ? ey - 4 - round(swing / 2) : -24 - h
    const shade = near ? skin : '#a7524b'
    b.tube(3, -15, ex, ey, 2, ink)
    b.tube(ex, ey, hx, hy, 2, ink)
    b.tube(3, -15, ex, ey, 1, shade)
    b.tube(ex, ey, hx, hy, 1, shade)
    b.o(hx, hy, 1, peach)
    b.l(ex + 1, ey - 1, hx, hy - 1, peach)
    b.tube(3, -15, (3 + ex) / 2, -12, 2, near ? shirt : fold)
  }
  arm(false)
  b.p(ink, -5, 2, -4, -6, -2, -16, 1, -19, 7, -18, 9, -13, 6, -5, 5, 1)
  b.p(fold, -4, -1, -1, -15, 2, -18, 6, -17, 8, -13, 4, -1)
  b.p(shirt, -3, -4, 0, -15, 3, -16, 7, -14, 5, -6)
  b.stroke(cream, 3, -17, 6, -16, 7, -13)
  b.l(-3, -3, 4, -4, shirt)
  b.r(-3, 0, 8, 2, indigo)
  b.r(2, -21, 5, 5, skin)
  b.p(ink, -1, -24, 0, -29, 6, -32, 10, -29, 10, -25, 12, -23, 10, -22, 10, -19, 6, -17, 1, -20)
  b.p(skin, 1, -25, 7, -29, 9, -27, 9, -24, 11, -23, 9, -22, 9, -20, 6, -19, 2, -21)
  b.r(8, -26, 2, 3, peach)
  b.d(8, -24, ink)
  b.l(7, -21, 9, -21, cream)
  b.p(indigo, -1, -24, 0, -29, 5, -31, 9, -29, 8, -27, 5, -26, 2, -21)
  b.o(3, -23, 1, peach)
  if (mom) {
    b.p(indigo, 1, -28, -4, -29, -9, -24 + rise, -14, -23 + rise, -10, -21 + rise, -4, -22 + rise)
    b.l(-4, -28, -9, -24 + rise, violet)
    b.r(0, -29, 2, 4, red)
    b.stroke(cream, 3, -24, 3, -29, 6, -31)
    b.o(3, -23, 2, ink)
    b.o(3, -23, 1, cyan)
  } else {
    b.r(-1, -31, 11, 5, ink)
    b.r(1, -32, 7, 4, ink)
    b.r(0, -30, 9, 3, teal)
    b.r(2, -31, 6, 3, cyan)
    b.r(4, -28, 9, 2, ink)
    b.r(5, -28, 8, 1, cream)
    b.r(6, -20, 3, 2, shadow)
  }
  arm(true)
}

function pup(g, x, y, t) {
  const { r, o, l, d, tube, p } = brush(g, x, y)
  const lift = round(1.4 * sine(16 * t)),
    reach = round(4 * cos(16 * t))
  r(-12, 0, 25, 1, '#ac534c')
  for (const s of [-1, 1])
    for (const k of [-1, 1]) {
      const side = s * 6
      const v = Math.min(0, lift + k * 2 - 1)
      tube(side, -6 + lift, side + k * reach, v, 1, shadow)
      r(side + k * reach, v, 3, 1, cream)
    }
  tube(-6, -6 + lift, -12, -8 + lift, 1, ink)
  tube(-12, -8 + lift, -15, -12 + lift + reach, 1, oak)
  o(-15, -12 + lift + reach, 1, cream)
  tube(-6, -7 + lift, 6, -7 + lift, 4, ink)
  tube(-6, -7 + lift, 6, -7 + lift, 3, peach)
  r(-7, -9 + lift, 11, 4, oak)
  r(-5, -11 + lift, 9, 1, gold)
  o(6, -8 + lift, 4, cream)
  r(4, -10 + lift, 6, 2, red)
  o(8, -13 + lift, 5, ink)
  o(8, -13 + lift, 4, peach)
  r(10, -13 + lift, 6, 4, ink)
  r(10, -12 + lift, 5, 3, cream)
  r(14, -13 + lift, 2, 2, ink)
  r(12, -9 + lift, 2, 2, red)
  d(10, -14 + lift, ink)
  p(cherry, 7, -16 + lift, 1, -15, 3, -11 + lift, 6, -10 + lift)
}

function room(g, t) {
  const { p, r, l, o, d, stroke } = brush(g)
  const { rnd, choose } = g
  r(0, 0, 188, 116, shadow)
  r(432, 0, 48, 116, oak)
  for (const x of [153, 166, 176, 443, 454, 465, 476]) {
    r(x, 0, 1, 115, cherry)
    r(x + 1, 0, 1, 115, '#bf7252')
  }
  // Bookcase, woven storage baskets and a camera.
  for (let i = 0; i < 2; i++) {
    const x = 4 + 72 * i
    r(x, 0, 72, 108, cherry)
    r(x + 4, 0, 64, 108, indigo)
    for (let j = 0; j < 3; j++) {
      const y = 31 + 35 * j
      if ((i + j) % 3 === 2) {
        r(x + 11, y - 20, 50, 20, oak)
        for (let n = 0; n < 4; n++)
          for (let k = 0; k < 6; k++) r(x + 12 + (n % 2) * 3 + k * 8, y - 18 + n * 4, 5, 3, '#b77256')
        r(x + 9, y - 20, 54, 3, peach)
        r(x + 30, y - 15, 12, 4, cherry)
      } else if (i === 1 && j === 0) {
        g.icon('Camera', x + 20, y - 30, 32)
      } else {
        for (let u = x + 8; u < x + 57; u += 8) {
          const h = rnd(15, 29)
          r(u, y - h, 7, h, choose(['#b75355', teal, violet, oak, red]))
          r(u + 1, y - h + 2, 5, 2, peach)
          r(u + 1, y - 5, 5, 1, lilac)
        }
      }
      r(x, y, 72, 6, cherry)
      r(x, y, 72, 1, '#d88359')
      r(x, y + 5, 72, 2, ink)
    }
  }
  // Window frame and wooden sill.
  for (const x of [184, 434]) {
    r(x - 2, 0, 9, 101, shadow)
    r(x, 0, 5, 101, oak)
    r(x + 3, 0, 1, 101, peach)
  }
  for (const x of [215, 372]) {
    r(x, 0, 4, 103, cherry)
    r(x + 1, 0, 2, 103, oak)
    r(x + 3, 0, 1, 103, peach)
  }
  r(182, 0, 257, 5, cherry)
  r(186, 4, 249, 1, peach)
  r(186, 10, 250, 4, shadow)
  r(186, 13, 250, 1, peach)
  r(167, 99, 280, 10, shadow)
  r(169, 99, 276, 2, '#ffe09b')
  r(170, 101, 274, 4, '#dc7650')
  r(176, 105, 262, 2, oak)
  // Folded curtains tied above the sill.
  for (const [x, dir] of [
    [172, 1],
    [454, -1],
  ]) {
    for (const [k, c] of [
      [33, shadow],
      [30, '#8c435d'],
      [25, '#b15861'],
      [19, '#994357'],
      [10, '#643853'],
    ]) {
      p(
        c,
        x,
        0,
        x + dir * k,
        0,
        x + dir * k * 0.8,
        36,
        x + dir * k * 0.5,
        64,
        x + dir * k * 0.85,
        104,
        x,
        106,
      )
    }
    stroke(peach, x + dir * 30, 0, x + dir * 23, 35, x + dir * 14, 64, x + dir * 24, 103)
    r(x + (dir === 1 ? -2 : -19), 60, 23, 5, oak)
    r(x + (dir === 1 ? -2 : -19), 61, 23, 2, gold)
  }
  // Maple floor and a shaft of evening sunlight.
  r(0, 108, 480, 52, oak)
  p('#c66c50', 181, 109, 430, 109, 460, 159, 85, 159)
  p('#ed905a', 201, 109, 358, 109, 326, 159, 154, 159)
  p('#ffae61', 241, 109, 301, 109, 229, 159, 183, 159)
  for (const y of [108, 115, 125, 139, 155]) {
    r(0, y, 480, 1, cherry)
    r(0, y + 1, 480, 1, '#e58e5c')
    for (let j = 0; j < 30; j++)
      r(rnd(0, 479), rnd(y + 2, y + 6), rnd(3, 35), 1, choose(['#f1995e', '#bd6851', '#dc8254']))
  }
  // Hanging plant.
  for (const x of [156, 468]) {
    l(x, 0, x - 12, 31, ink)
    l(x, 0, x + 12, 31, ink)
    p(indigo, x - 12, 30, x + 12, 30, x + 7, 42, x - 7, 42)
    r(x - 13, 31, 27, 3, teal)
    r(x - 8, 34, 17, 6, violet)
    for (let i = 0; i < 18; i++) {
      const u = x + rnd(-15, 15),
        v = rnd(20, 34)
      p('#385852', u - 4, v, u, v - 4, u + 4, v + 2, u, v + 4)
      l(u - 2, v - 2, u + 2, v + 1, choose(['#8ac659', '#c2d15f']))
    }
    for (let i = 0; i < 5; i++) o(x + 9 + (i % 2) * 4, 35 + i * 4, 2, i % 2 ? '#52834d' : '#a9dc76')
  }
}

function photo(g, t) {
  const { p, r, o, d, l } = brush(g, 196, 59)
  // Family portrait on the low ledge.
  r(-62, 46, 105, 55, shadow)
  r(-60, 47, 100, 54, oak)
  r(-62, 43, 106, 7, cherry)
  r(-62, 43, 106, 2, peach)
  for (const y of [52, 76]) {
    r(-56, y, 91, 22, cherry)
    r(-54, y + 1, 87, 18, '#aa5a45')
    r(-54, y + 1, 87, 1, peach)
    o(-11, y + 9, 3, shadow)
    o(-11, y + 8, 2, gold)
    d(-12, y + 7, cream)
  }
  r(0, 0, 43, 44, ink)
  r(1, 1, 41, 42, '#bd623c')
  r(2, 2, 39, 39, gold)
  r(3, 3, 37, 37, cream)
  r(5, 5, 33, 32, '#86c8d9')
  p(teal, 5, 21, 14, 10, 24, 20, 34, 12, 37, 21, 37, 36, 5, 36)
  for (const [x, y, shirt, hair] of [
    [14, 17, indigo, oak],
    [28, 18, red, shadow],
    [21, 26, teal, oak],
  ]) {
    o(x, y + 13, 7, shirt)
    r(x - 7, y + 12, 15, 7, shirt)
    o(x, y, 6, hair)
    o(x, y + 2, 5, '#ffb36b')
    r(x - 4, y - 3, 6, 2, hair)
    d(x - 2, y + 2, ink)
    d(x + 2, y + 2, ink)
    r(x - 1, y + 4, 3, 1, cream)
  }
  r(3, 37, 37, 4, cream)
  r(3, 41, 37, 2, '#bd623c')
  r(4, 43, 31, 2, cherry)
  // Coffee on the dresser.
  r(-35, 28, 18, 15, ink)
  r(-34, 30, 16, 12, teal)
  r(-34, 30, 13, 10, cyan)
  r(-34, 29, 16, 2, cream)
  r(-32, 29, 12, 1, oak)
  r(-33, 31, 2, 6, cream)
  l(-17, 31, -13, 31, cyan)
  l(-13, 31, -13, 37, cyan)
  l(-17, 37, -13, 37, cyan)
  for (const x of [-30, -25])
    for (let i = 0; i < 13; i++) d(x + round(1.4 * sine(3 * t + i / 12)), 26 - i, mix(cream, cherry, i / 15))
}

function toys(g) {
  const { p, r, o, d, stroke } = brush(g)
  // Tufted oval play rug.
  for (const [w, h, c] of [
    [64, 13, shadow],
    [61, 12, '#ac5755'],
    [55, 10, '#ffae6e'],
    [51, 9, '#d05f5d'],
  ])
    for (let k = -h; k <= h; k++) {
      const half = round(w * Math.sqrt(1 - (k * k) / (h * h)))
      r(249 - half, 133 + k, 2 * half, 1, c)
    }
  r(229, 130, 25, 3, oak)
  g.icon('TeddyBear', 230, 100, 32)
  for (const [x, y, c] of [
    [212, 122, teal],
    [222, 132, red],
    [232, 132, violet],
    [213, 132, gold],
  ]) {
    r(x, y, 10, 10, ink)
    r(x + 1, y + 1, 8, 8, c)
    r(x + 1, y + 1, 8, 1, cream)
    o(x + 5, y + 5, 2, mix(c, cream, 0.75))
  }
  // Fluorescent laces and aqua rubber under two running shoes.
  for (const [x, y] of [
    [283, 129],
    [272, 136],
  ]) {
    const { p, r, l } = brush(g, x, y)
    p(ink, -8, 0, -7, -11, -1, -9, 4, -15, 9, -9, 13, -6, 21, -4, 22, 0, 17, 3, -7, 3)
    p('#b52b54', -6, -9, -1, -7, 5, -13, 10, -6, 20, -3, 18, 0, -6, 0)
    p(red, -5, -8, 1, -5, 5, -12, 9, -6, 14, -4, 20, -3, 15, -1, -6, -2)
    l(4, -10, 8, -12, cream)
    l(6, -8, 10, -10, cream)
    l(8, -6, 12, -8, cream)
    r(-6, 0, 25, 2, cyan)
    r(-6, 0, 19, 1, cream)
    r(17, -1, 4, 1, cream)
  }
}

function peloton(g, t) {
  const { r, o, d, p, l, tube, stroke } = brush(g)
  p(ink, 318, 119, 451, 119, 470, 136, 302, 136)
  p(indigo, 319, 120, 450, 120, 466, 134, 306, 134)
  r(309, 134, 151, 1, violet)
  for (const x of [331, 431]) {
    r(x - 11, 125, 27, 6, ink)
    r(x - 9, 125, 23, 2, violet)
    r(x - 10, 130, 6, 2, ink)
    r(x + 8, 130, 6, 2, ink)
  }
  // Seatpost, adjustment pin and a narrow racing saddle.
  tube(340, 59, 365, 110, 5, ink)
  tube(340, 59, 365, 110, 3, indigo)
  tube(340, 59, 348, 76, 2, lilac)
  l(340, 61, 346, 73, cream)
  tube(348, 76, 365, 110, 3, indigo)
  r(342, 71, 12, 7, ink)
  r(343, 73, 10, 2, violet)
  r(338, 72, 6, 6, ink)
  r(338, 73, 4, 4, red)
  p(ink, 322, 54, 339, 54, 344, 56, 357, 56, 362, 58, 360, 61, 346, 61, 339, 65, 327, 64, 322, 61)
  p(violet, 324, 55, 337, 55, 343, 57, 358, 57, 359, 58, 343, 59, 333, 62, 325, 61)
  stroke(lilac, 325, 55, 337, 55, 344, 57, 355, 57)
  r(325, 61, 11, 1, red)
  // Front stem and stabiliser.
  tube(405, 52, 418, 86, 5, ink)
  tube(405, 52, 413, 73, 2, lilac)
  tube(412, 68, 434, 124, 6, ink)
  tube(412, 68, 434, 124, 3, indigo)
  tube(427, 107, 439, 123, 1, violet)
  tube(333, 122, 430, 122, 5, ink)
  r(335, 119, 94, 3, indigo)
  // Heavy red flywheel, polished lip and the P cut into its hub.
  o(417, 97, 26, ink)
  o(417, 97, 24, '#b3334c')
  o(417, 96, 23, red)
  o(417, 97, 21, ink)
  o(417, 97, 18, indigo)
  o(417, 97, 16, '#272237')
  for (let i = -16; i < 1; i++) d(417 + i, 96 - round(Math.sqrt(23 * 23 - i * i)), peach)
  o(417, 97, 9, red)
  o(417, 97, 5, ink)
  tube(411, 107, 418, 95, 2, red)
  tube(422, 89, 424, 85, 2, red)
  p('#272237', 407, 99, 410, 101, 415, 94, 414, 101, 407, 106)
  // Welded frame, cranks and pedals.
  tube(330, 122, 409, 65, 6, ink)
  tube(330, 122, 409, 65, 4, indigo)
  tube(330, 119, 407, 63, 1, violet)
  l(332, 117, 408, 62, lilac)
  tube(332, 124, 363, 103, 2, ink)
  tube(376, 90, 402, 71, 1, red)
  tube(374, 84, 371, 77, 2, ink)
  r(363, 73, 12, 5, ink)
  r(364, 74, 10, 3, red)
  r(365, 74, 7, 1, '#ff9b85')
  o(369, 102, 12, ink)
  o(369, 102, 10, violet)
  o(369, 102, 8, indigo)
  tube(369, 102, 355, 112, 3, ink)
  l(367, 101, 354, 110, lilac)
  o(369, 102, 3, ink)
  o(369, 102, 1, cream)
  r(348, 110, 16, 5, ink)
  r(349, 111, 13, 1, violet)
  // Handlebars and console with a looping climb profile.
  tube(383, 46, 391, 57, 3, ink)
  tube(391, 57, 411, 54, 3, ink)
  tube(385, 44, 398, 49, 3, ink)
  tube(398, 49, 411, 45, 3, ink)
  tube(411, 45, 411, 54, 3, ink)
  stroke(lilac, 383, 44, 397, 47, 410, 43)
  stroke(violet, 384, 49, 391, 58, 409, 55)
  tube(408, 52, 426, 36, 3, ink)
  l(412, 46, 425, 35, violet)
  r(408, 15, 44, 30, ink)
  r(409, 16, 42, 28, violet)
  r(410, 17, 40, 26, ink)
  r(412, 19, 36, 22, indigo)
  r(413, 20, 34, 1, lilac)
  const pulse = sine(8 * t) > 0 ? 1 : 0
  for (const dx of [-1, 1]) o(419 + dx * 2, 25, 1 + pulse, red)
  p(red, 415, 25, 423, 25, 419, 29 + pulse)
  for (let i = 0; i < 7; i++) {
    const h = 2 + round(2 * (1 + sine(i / 8 + 2 * t)))
    r(426 + i * 3, 30 - h, 2, h, i < 3 ? gold : cyan)
  }
  for (let i = 0; i < 34; i++) {
    const v = round(36 + 2 * sine(2 * t + i / 18) + sine(t + i / 7))
    d(413 + i, v, cyan)
    d(413 + i, v + 1, teal)
  }
  r(428, 43, 4, 1, cream)
  // Bottle with strap beside the mat.
  r(448, 106, 13, 24, ink)
  r(449, 107, 11, 21, teal)
  r(449, 107, 7, 20, cyan)
  r(451, 109, 2, 13, cream)
  r(448, 115, 13, 5, indigo)
  r(451, 116, 6, 1, red)
  r(450, 102, 9, 5, ink)
  r(451, 103, 7, 3, red)
  r(452, 99, 5, 3, ink)
  r(452, 99, 3, 2, lilac)
}

export function family(g, t) {
  const f = round(t * 96) % 96
  t = f / 96
  park(g, t)
  for (const offset of [-320, 0, 320]) {
    const x = 282 + round(320 * t) + offset
    if (x > 105 && x < 490) {
      stroller(g, x, 93, t)
      runner(g, x, 93, f % 12, false)
      pup(g, x - 30 + round(3 * sine(t * 2)), 93, t)
    }
    const second = x - 154
    if (second > 145 && second < 480) runner(g, second, 89, (f + 4) % 12, true)
  }
  room(g, t)
  photo(g, t)
  toys(g)
  peloton(g, t)
}
