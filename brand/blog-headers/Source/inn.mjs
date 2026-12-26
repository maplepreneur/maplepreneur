import { mix } from './grid.mjs'
import { dwarf } from './dwarf.mjs'
import { orc } from './orc.mjs'

const ink = '#1b1425',
  bark = '#532437',
  oak = '#8f4137',
  red = '#c05434',
  ember = '#ff842e',
  orange = '#fc9867',
  gold = '#ffd866',
  cream = '#fff7d9',
  blue = '#43559c',
  cyan = '#78dce8'
const tau = Math.PI * 2,
  sin = (t) => Math.sin(t * tau),
  cos = (t) => Math.cos(t * tau)
const ease = (n, a, b) => {
  const v = Math.max(0, Math.min(1, (n - a) / (b - a)))
  return v * v * (3 - 2 * v)
}
const hump = (n, a, b, c, d) => ease(n, a, b) - ease(n, c, d)
const round = Math.round
function background(g, t, fx) {
  const { rect: r, line: l, poly: p, pixel: d, disk: o, choose, rnd } = g
  const { bevel, glow, brassLamp, flame } = fx
  r(0, 0, 480, 160, '#311c32')
  for (let x = 0; x < 480; x += 13) {
    r(x, 0, 12, 108, choose(['#643043', '#58273b', '#77393a']))
    r(x, 2, 1, 105, oak)
  }
  // A wall of bottles, exposed oak beams and a leaded window.
  for (const x of [3, 64, 180]) {
    bevel(x, 0, 59, 108, oak, red, bark)
    for (let row = 0; row < 3; row++) {
      const y = 35 + row * 34
      r(x + 4, y - 31, 51, 30, ink)
      for (let j = 0; j < 5; j++) {
        const u = x + 6 + 10 * j,
          v = y - rnd(10, 19),
          c = choose(['#475278', '#306168', '#663050', '#a14f34'])
        r(u + 2, v - 6, 4, 8, c)
        r(u + 2, v - 7, 4, 2, oak)
        r(u + 1, v - 1, 6, 3, c)
        r(u, v, 8, y - v - 1, c)
        r(u + 1, v + 1, 1, 4, mix(c, cream, 0.6))
        r(u + 2, y - 7, 6, 4, mix(c, gold, 0.68))
      }
      r(x + 3, y - 1, 53, 1, orange)
    }
  }
  const window = (x, w) => {
    bevel(x, 6, w, 84, bark, red, ink)
    r(x + 4, 10, w - 8, 72, '#343265')
    for (let i = 0; i < 34; i++) d(rnd(x + 4, x + w - 5), rnd(11, 75), '#ababef')
    for (let i = 0; i < w - 8; i += 11) {
      const h = rnd(8, 32)
      p(
        [
          [x + i + 4, 81],
          [x + i + 8, 81 - h],
          [x + i + 14, 81],
        ],
        '#1c233f',
      )
    }
    for (let i = 0; i < w - 6; i += 14) r(x + 3 + i, 10, 3, 73, '#39213b')
    for (let i = 0; i < 3; i++) r(x + 3, 23 + i * 22, w - 6, 3, '#43243b')
    bevel(x - 3, 82, w + 6, 7, oak, orange, bark)
  }
  window(123, 55)
  window(382, 76)
  for (const x of [0, 58, 111, 172, 232, 375, 460]) bevel(x, -3, 10, 112, bark, red, ink)
  for (const x of [0, 179, 380]) {
    p(
      [
        [x, 0],
        [x + 50, 0],
        [x, 39],
      ],
      ink,
    )
    p(
      [
        [x, 0],
        [x + 46, 0],
        [x, 34],
      ],
      oak,
    )
    l(x, 33, x + 44, 0, red)
  }
  // Soot-dark stones around the vaulted hearth.
  for (let i = 0; i < 10; i++)
    for (let x = 270 - 10 * (i % 2); x < 396; x += 21)
      bevel(x, 11 * i - 2, 21, 11, choose(['#673039', '#754046', '#573046']), '#ab5946', '#432134')
  const cx = 339,
    cy = 82
  o(cx, cy, 47, ink)
  r(cx - 46, cy, 93, 31, ink)
  for (let i = 0; i < 15; i++) {
    const point = (k, r) => [cx - round(r * cos(k / 30)), cy - round(r * sin(k / 30))]
    const color = choose([oak, '#733238', '#984836'])
    p([point(i, 51), point(i + 0.93, 51), point(i + 0.93, 39), point(i, 39)], color)
    l(...point(i, 39), ...point(i + 0.95, 39), orange)
    l(...point(i, 40), ...point(i + 0.95, 40), ember)
    l(...point(i, 49), ...point(i, 41), red)
  }
  bevel(275, 20, 128, 10, oak, orange, bark)
  r(276, 30, 126, 2, ink)
  for (const x of [298, 315, 362, 378]) {
    const y = x % 3 === 0 ? 9 : 13
    r(x, y, 5, 20 - y, '#dd9d63')
    r(x, y, 2, 20 - y, cream)
    r(x + 2, y - 3, 1, 3, ink)
    o(x + 2, y - 3, 2, gold)
    d(x + 2, y - 4, cream)
    glow(x + 2, y, 15, 15, gold, 0.23 + 0.11 * sin(5 * t + x))
  }
  for (const [radius, color] of [
    [19, ink],
    [17, oak],
    [16, '#422339'],
  ])
    o(cx, 21, radius, color)
  g.icon('HearthstoneSpiral', cx - 16, 5, 32)
  for (let i = 0; i < 8; i++) flame(311 + 8 * i, 102, 8, 33 + round(9 * sin(i * 0.36)), i * 0.29)
  for (let i = 0; i < 6; i++) {
    const x = 309 + i * 11,
      y = 99 + rnd(-3, 4)
    o(x, y, 7, bark)
    o(x, y, 5, red)
    o(x, y, 3, ember)
    l(x - 3, y - 3, x + 1, y - 4, gold)
  }
  glow(339, 86, 53, 53, ember, 0.44 + 0.06 * sin(7 * t))
  glow(338, 79, 34, 25, gold, 0.29 + 0.11 * sin(4 * t))
  for (let i = 0; i < 22; i++) {
    const v = (t * 3 + i * 0.387) % 1,
      x = round(317 + 43 * ((i * 0.62) % 1) + 3 * sin(v + i)),
      y = round(94 - v * 45)
    r(x, y, 1, 2, mix(ember, cream, sin(v / 2)))
  }
  for (const x of [57, 198, 465]) brassLamp(x, 24)
}
function board(g, fx) {
  fx.timber(108, orange, '#87423f', bark)
  const { poly: p, line: l, disk: o, rect: r } = g
  // Foreshortened, brass-inlaid wooden board with a row of mana gems.
  for (const [s, dy, c] of [
    [1, 6, ink],
    [1, 3, bark],
    [1, 0, ink],
    [0.97, 0, '#c87a42'],
    [0.91, 0, bark],
    [0.82, 0, '#f1ae68'],
    [0.78, 0, '#d88d58'],
  ]) {
    p(
      [
        [-47, -18],
        [47, -18],
        [69, 5],
        [63, 19],
        [-63, 19],
        [-69, 5],
      ].map(([x, y]) => [339 + round(x * s), 128 + dy + round(y * s)]),
      c,
    )
  }
  for (const sign of [-1, 1]) {
    l(339 + sign * 58, 145, 339 + sign * 63, 134, gold)
    o(339 + sign * 57, 141, 5, bark)
    o(339 + sign * 57, 140, 3, gold)
    for (let i = 0; i < 2; i++) {
      const x = 339 + sign * (25 + i * 17)
      r(x - 7, 121, 15, 15, oak)
      r(x - 6, 122, 13, 13, '#75404c')
      r(x - 4, 124, 9, 9, i ? '#4d79a0' : '#b93651')
      o(x, 128, 3, i ? '#8af1ff' : '#ffd866')
    }
  }
  r(310, 143, 59, 6, ink)
  for (let i = 0; i < 10; i++) {
    const x = 312 + 6 * i
    r(x, 144, 4, 4, blue)
    r(x + 1, 144, 3, 2, cyan)
    r(x + 2, 144, 1, 1, cream)
  }
}

// Draw small props in local coordinates so a hand can turn them about the grip.
function prop(g, x, y, angle, width, height, paint, scale = 1, tilt = 1) {
  const a = Math.sin(angle),
    b = Math.cos(angle),
    rows = new Map()
  const rect = (x, y, w, h, c) => {
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) rows.set((y + j) * 128 + x + i, c)
  }
  const dot = (x, y, c) => rect(x, y, 1, 1, c)
  const disk = (x, y, r, c) => {
    for (let v = -r; v <= r; v++) {
      const w = Math.floor(Math.sqrt(r * r - v * v))
      rect(x - w, y + v, w * 2 + 1, 1, c)
    }
  }
  paint(rect, dot, disk)
  const s = Math.ceil(Math.hypot(width, height) * scale)
  for (let v = -s; v <= s; v++)
    for (let u = -s; u <= s; u++) {
      const col = round((u * b + v * a) / scale),
        row = round((v * b - u * a) / scale / tilt)
      if (Math.abs(col) > width || Math.abs(row) > height) continue
      const color = rows.get(128 * row + col)
      if (color) g.pixel(x + u, y + v, color)
    }
}
function card(g, x, y, angle, s = 1, tilt = 1) {
  prop(
    g,
    x,
    y,
    angle,
    9,
    13,
    (r, d, o) => {
      r(-8, -12, 17, 25, ink)
      r(-7, -13, 15, 27, ink)
      r(-7, -12, 15, 25, '#c47d36')
      r(-6, -12, 13, 1, gold)
      r(-7, -11, 1, 20, cream)
      r(-6, -11, 13, 23, bark)
      r(-5, -10, 11, 21, '#424f84')
      r(-4, -8, 9, 17, '#6378b6')
      for (const k of [-1, 1]) {
        r(-2, 10 * k, 5, 1, gold)
        d(0, 9 * k, cream)
        r(-5, 6 * k, 2, 1, orange)
        r(4, 6 * k, 2, 1, orange)
      }
      r(-1, -8, 3, 17, gold)
      r(-7, -1, 15, 3, gold)
      o(0, 0, 6, '#a4622e')
      o(0, 0, 5, gold)
      o(0, 0, 4, '#132953')
      r(-2, -3, 4, 1, cyan)
      r(2, -2, 1, 4, cyan)
      r(-3, -2, 1, 3, cyan)
      r(-2, 1, 2, 1, cyan)
      r(0, -1, 1, 3, cyan)
      r(-1, 3, 3, 1, cyan)
      d(2, 2, cyan)
      d(-2, -2, cream)
    },
    s,
    tilt,
  )
}
function tankard(g, x, y, angle, side, foam) {
  prop(
    g,
    x,
    y,
    angle,
    21,
    24,
    (r, d, o) => {
      // A handle, curved oak staves and copper hoops.
      r(side === 1 ? 8 : -20, -10, 13, 21, ink)
      r(side === 1 ? 9 : -18, -8, 10, 17, '#bd6936')
      r(side === 1 ? 11 : -16, -5, 6, 11, '#4b2230')
      r(side === 1 ? 12 : -18, -8, 7, 2, gold)
      r(-12, -15, 25, 32, ink)
      r(-10, 16, 21, 2, ink)
      r(-11, -13, 23, 29, '#98472b')
      r(-8, -13, 16, 29, '#d76d26')
      r(-5, -13, 9, 29, '#ffac2f')
      r(-4, -13, 3, 29, '#ffd269')
      for (const k of [-9, -3, 4, 10]) r(k, -10, 1, 25, '#af5524')
      for (const v of [-13, 9]) {
        r(-12, v, 25, 6, ink)
        r(-11, v + 1, 23, 4, '#84484a')
        r(-9, v + 1, 16, 3, '#cb8050')
        r(-7, v + 1, 9, 3, gold)
        r(-4, v + 1, 4, 2, cream)
        for (const k of [-8, 4, 8]) d(k, v + 2, bark)
      }
      for (const [u, v, f] of [
        [-9, -14, 4],
        [-5, -16, 5],
        [0, -17, 5],
        [5, -15, 5],
        [9, -14, 4],
      ]) {
        o(u, v + 1, f, '#dda063')
        o(u, v, f, '#ffe9ae')
        o(u, v - 1, f - 1, cream)
      }
      r(-9, -14, 4, 6 + foam, '#ffe8a5')
      r(-9, -14, 2, 6 + foam, cream)
      r(5, -14, 3, 5, cream)
      d(1, -17, '#ffc572')
      r(-3, -15, 2, 1, '#ffe0a2')
    },
    1,
    1,
  )
}
function fist(g, x, y, green) {
  const { disk: o, rect: r } = g
  const [dark, mid, hi] = green ? ['#314336', '#65903b', '#c7cd58'] : ['#9a4542', '#e3774a', '#ffc57b']
  o(x, y, 9, ink)
  o(x, y, 8, dark)
  for (let k = 0; k < 3; k++) {
    const u = x + (green ? -1 : 1) * (4 - k),
      v = y + k * 4 - 5
    r(u - 4, v - 1, 9, 5, ink)
    r(u - 4, v, 9, 3, mid)
    r(u - 3, v, 6, 1, hi)
  }
}
function sleeve(g, x, y, tx, ty, green) {
  const { disk: o } = g
  const w = green ? '#34533e' : '#964239'
  const steps = Math.max(Math.abs(tx - x), Math.abs(ty - y), 1)
  for (let pass = 0; pass < 2; pass++)
    for (let i = 0; i <= steps; i++) {
      const k = i / steps,
        u = round(x + (tx - x) * k),
        v = round(y + (ty - y) * k),
        s = round(12 - 4 * k)
      if (!pass) o(u, v, s + 1, ink)
      else {
        o(u, v, s, w)
        o(u, v - 3, s - 3, k < 0.67 ? (green ? '#587937' : '#efab71') : k < 0.79 ? '#ffbf53' : oak)
      }
    }
}
function drinks(g, f, sip, fx) {
  for (const side of [-1, 1]) {
    const green = side === 1
    // Opposite wrists roll inward. Each rim reaches the mouth at full tilt.
    const k = green ? hump(f, 0, 9, 15, 24) : sip
    const x = round(green ? 441 - 35 * k : 238 + 31 * k),
      y = round(108 - (green ? 34 : 30) * k - 8 * sin(k / 2))
    const a = -side * k * 0.63
    const u = round(x + side * 17 * Math.cos(a)),
      v = round(y + side * 17 * Math.sin(a))
    fx.oval(green ? 441 : 238, 125, 18, 4, bark)
    sleeve(g, green ? 455 : 227, 100, u, v, green)
    tankard(g, x, y, a, side, round(2 + 2 * sin(f / 48 + side * 0.15)))
    fist(g, u, v, green)
    for (let i = 0; i < 3; i++) {
      const q = (i * 0.41 + f / 48) % 1
      if (q < 0.8) g.disk(x + round(9 * sin(q + i * 0.2)), y - 21 - round(q * 14), q < 0.45 ? 1 : 0, cream)
    }
  }
}
function play(g, f, fx) {
  const { rect: r } = g
  // Two small hands of cards. One leaves the fan, hovers in the firelight, then lands.
  for (const side of [-1, 1]) {
    const green = side === 1,
      u = green ? 389 : 299,
      v = green ? 91 : 94
    const move = green ? hump(f, 19, 26, 33, 41) : hump(f, 43, 50, 55, 62)
    const x = round(u - side * move * 14),
      y = round(v - move * 5 + sin(f / 48 + side * 0.2))
    sleeve(g, u + side * 14, 102, x + side * 3, y + 12, green)
    card(g, x + side * 9, y + 3, 0.37 * side, 0.85)
    card(g, x, y, 0.05 * side, 0.91)
    const release = green ? 27 : 50,
      deal = f - release
    if (deal < 0 || deal >= 40) card(g, x - side * 9, y + 2, -0.28 * side, 0.94)
    fist(g, x + side * 4, y + 13, green)
    if (deal < 0 || deal >= 40) continue
    const up = ease(deal, 0, 7),
      down = ease(deal, 8, 15),
      fade = ease(deal, 29, 40)
    const X = round((u - side * 23) * (1 - up) + (339 + side * 8) * up)
    const Y = round(v - 3 - 27 * up + 63 * down)
    if (deal < 15) {
      fx.oval(X, 129, 10, 3, oak)
      fx.glow(X, Y, 31, 37, cyan, up * 0.46)
    }
    card(
      g,
      X,
      Y,
      side * (0.09 * down - 0.28 * (1 - up)),
      (1 + up * 0.44 - down * 0.58) * (1 - fade * 0.82),
      1 - down * 0.51,
    )
    for (let j = 0; j < 12; j++) {
      const q = (deal / 16 + j * 0.381) % 1
      const a = j / 12 + deal * 0.008
      const radius = (down ? 12 : 20) + q * 12
      const xx = X + round(radius * sin(a)),
        yy = Y + round(radius * cos(a) * (1 - 0.6 * down) - q * 7)
      if (q < 0.72 && deal > 2) fx.sparkle(xx, yy, q < 0.3 ? 2 : 0, j % 2 ? cyan : cream)
    }
    if (deal >= 15 && deal < 21) fx.glow(X, Y, 28, 13, cyan, 0.85 - 0.14 * (deal - 15))
  }
  // A waiting deck and loose coins.
  for (let i = 0; i < 4; i++) card(g, 274, 137 - i * 2, -0.19, 0.97, 0.62)
  for (const [x, y] of [
    [413, 134],
    [420, 139],
    [409, 140],
    [257, 134],
    [404, 146],
  ]) {
    fx.oval(x, y, 4, 2, bark)
    fx.oval(x, y - 1, 3, 1, gold)
    r(x - 2, y - 2, 2, 1, cream)
  }
}
export function inn(g, t, fx) {
  const f = round(96 * t) % 96
  const sip = hump(f, 58, 69, 77, 88)
  background(g, t, fx)
  dwarf(g, f, sip)
  orc(g, t)
  board(g, fx)
  play(g, f, fx)
  drinks(g, f, sip, fx)
}
