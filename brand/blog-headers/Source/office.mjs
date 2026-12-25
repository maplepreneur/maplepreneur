// Dot's office. One eight-second shift. Motion is drawn on the same grid as the still.
import { mix } from './grid.mjs'
export function office(g, t) {
  const { rect: r, disk: d, pixel: b, line: l, poly: p, rnd: N, choose, icon: I } = g
  const ink = '#1b1524',
    blue = '#273354',
    lit = '#78dce8',
    dark = '#343250',
    edge = '#746c95',
    pink = '#ff6188',
    cream = '#fff7d9',
    gold = '#ffd866',
    wood = '#693948',
    orange = '#fc9867',
    white = '#fffefc'
  const wave = (phase = 0, freq = 1) => Math.sin(Math.PI * 2 * (t * freq + phase))
  const u = (n = 1, q = 0) => (t * n + q) % 1
  const px = (v) => Math.round(v)
  function panel(x, y, w, h, c) {
    r(x, y + 1, w, h - 2, ink)
    r(x + 1, y, w - 2, h, ink)
    r(x + 2, y + 2, w - 4, h - 4, c)
    r(x + 2, y + 2, w - 5, 1, mix(c, white, 0.32))
  }
  // A city at the end of the working day, seen through tall panes.
  for (let y = 0; y < 72; y++) r(0, y, 480, 1, mix('#3f4278', '#ff946c', Math.min(1, Math.floor(y / 3) / 18)))
  d(268, 32, 16, '#ffcf94')
  d(268, 32, 13, '#fff2b3')
  for (let j = 0; j < 2; j++) {
    for (let x = -4; x < 480;) {
      const h = N(14, 43) - j * 9,
        w = N(13, 27),
        c = j ? blue : '#675383'
      r(x, 65 - h, w, h, c)
      if (N(0, 2) === 1) {
        r(x + 3, 61 - h, w / 2, 5, c)
        r(x + 6, 54 - h, 1, 9, c)
        b(x + 6, 54 - h, pink)
      }
      for (let y = 69 - h; y < 65; y += 6)
        for (let a = x + 3; a < x + w - 2; a += 6) {
          r(a, y, 3, 3, choose([c, c, edge, '#fcb373']))
        }
      x += w + 2
    }
  }
  r(0, 63, 480, 97, blue)
  for (let x = 0; x < 480; x += 72) {
    r(x, 0, 6, 65, ink)
    r(x + 5, 0, 1, 65, edge)
    l(x + 12, 30, x + 32, 9, '#756797')
    l(x + 15, 32, x + 24, 22, '#756797')
  }
  r(0, 0, 480, 7, ink)
  r(0, 60, 480, 6, ink)
  r(0, 61, 480, 1, edge)
  for (let x = 20; x < 480; x += 119) {
    r(x + 10, 0, 2, 13, ink)
    r(x + 52, 0, 2, 13, ink)
    panel(x, 10, 63, 7, dark)
    r(x + 5, 15, 53, 2, cream)
    r(x + 7, 17, 49, 1, orange)
  }
  for (let i = 0; i < 8; i++) {
    const y = 91 + i * 9
    r(0, y, 480, 1, '#424467')
    l(157 + 53 * i, 91, 66 * i, 160, dark)
  }
  // The phone operator and client desk are visible above the courier lane.
  function desk(x, y, w) {
    r(x + 6, y + 4, 6, 14, ink)
    r(x + w - 12, y + 4, 6, 14, ink)
    r(x, y, w, 8, ink)
    r(x + 1, y + 1, w - 2, 4, wood)
    r(x + 1, y + 1, w - 2, 1, orange)
    r(x + 12, y + 8, w - 24, 8, dark)
    r(x + 12, y + 8, w - 24, 2, '#212035')
  }
  function screen(x, y, c) {
    panel(x, y, 33, 22, dark)
    r(x + 3, y + 3, 27, 16, ink)
    for (let i = 0; i < 4; i++) r(x + 5, y + 5 + i * 3, 8 + ((i * 7) % 14), 1, i % 2 ? c : gold)
    b(x + 24, y + 16, u(5) > 0.5 ? cream : lit)
    r(x + 13, y + 22, 7, 3, ink)
    r(x + 8, y + 25, 18, 2, ink)
  }
  for (const [x, who] of [
    [13, 'GrokBotMapleEditor'],
    [121, 'GrokBotBusinessAdmin'],
    [224, 'GrokBotMembaseCare'],
    [383, 'GrokBotClientDesk'],
  ]) {
    const offset = px(wave(x / 38, 3) * 1.5)
    I(who, x, 24 + offset, 64)
    screen(x + 51, 55, lit)
    desk(x - 4, 81, 98)
    if (x === 224)
      for (let i = 0; i < 3; i++) {
        const h = 2 + px((1 + wave(i * 0.14, 10)) * 3)
        r(x + 58 + i * 4, 44 - h, 2, h * 2, i % 2 ? lit : cream)
      }
    if (x === 383 || x === 121)
      for (let j = 0; j < 3; j++) r(x + 31 + j * 4, 79 - (Math.floor(t * 16 + j) % 2), 3, 1, gold)
  }
  // A lilac star and a tilted green square deliver envelopes in opposite directions.
  function runner(q, direction, color, star) {
    const x = px(direction === 1 ? -51 + 587 * q : 532 - 587 * q)
    const y = 108 + px(Math.sin(q * Math.PI * 18) * 2)
    for (let i = 0; i < 3; i++) r(x - direction * (30 + i * 3), y - 4 + 5 * i, 8, 1, mix(color, ink, 0.4))
    function shape(rad, c) {
      if (star) {
        for (let j = 0; j < 6; j++)
          d(x + 0.7 * rad * Math.cos(j * 1.047), y + 0.7 * rad * Math.sin(j * 1.047), Math.round(rad * 0.46), c)
        d(x, y, Math.round(0.75 * rad), c)
      } else
        p(
          [
            [x - rad, y - rad * 0.47],
            [x + rad * 0.47, y - rad],
            [x + rad, y + rad * 0.47],
            [x - rad * 0.47, y + rad],
          ],
          c,
        )
    }
    shape(15, ink)
    shape(13, color)
    for (let i = -4; i < 6; i += 8) for (let j = 0; j < 3; j++) l(x + i + j - 2, y - 5, x + i + j + 1, y + 1, ink)
    const m = x + direction * 9 - 9
    panel(m, y + 3, 20, 14, cream)
    l(m + 2, y + 5, m + 10, y + 10, wood)
    l(m + 17, y + 5, m + 10, y + 10, wood)
    r(m + 9, y + 9, 3, 3, pink)
  }
  runner(u(1, 0.577), 1, '#9b76ff', true)
  runner(u(1, 0.08), -1, '#15c798', false)
  // Front desk.
  for (let x = 0; x < 480; x += 79) {
    r(x, 130, 77, 30, wood)
    r(x, 130, 77, 2, '#c97452')
  }
  for (let i = 0; i < 58; i++) r(N(0, 479), N(133, 157), N(4, 32), 1, choose(['#93454a', '#583446']))
  r(0, 151, 480, 9, ink)
  r(0, 151, 480, 1, orange)
  // Eight seconds. Keys at the seam, pause, reach, take a sip, smile, and return to work.
  const time = (t % 1) * 8
  function step(start, end) {
    const v = Math.max(0, Math.min(1, (time - start) / (end - start)))
    return v * v * (3 - 2 * v)
  }
  const beat = (a, b, c, d) => step(a, b) - step(c, d)
  const reach = beat(2.1, 2.76, 5.87, 6.44)
  const lift = beat(2.78, 3.55, 5.21, 5.91)
  const sip = beat(3.44, 3.73, 4.02, 4.5)
  const joy = beat(3.79, 4.03, 5.24, 5.59)
  const turn = beat(2.04, 2.69, 5.75, 6.42)
  const type = 1 - beat(1.98, 2.21, 6.27, 6.56)
  const pause = beat(2.14, 2.38, 6.0, 6.28)
  const cycle = wave(0.14, 2)
  const X = 343 + px(turn * 9),
    Y = 79 + px(cycle * 1.6 + 2 * sip - joy * 2 + type * wave(0.5, 8))
  // Dot's ivory silhouette, plum slanted eyes and a lavender reflected edge.
  for (const [dx, dy, radius, c] of [
    [0, 0, 47, ink],
    [0, 0, 44, '#aaa3c7'],
    [0, -3, 43, '#e6e3f7'],
    [0, -6, 40, white],
  ])
    d(X + dx, Y + dy, radius, c)
  const look = X + px(-11 + 21 * turn - 7 * lift)
  const blink = beat(0.62, 0.7, 0.77, 0.87) + beat(6.79, 6.86, 6.94, 7.04)
  for (const offset of [-12, 11]) {
    const ex = look + offset,
      ey = Y + (offset > 0 ? -15 : -11) + px(6 * type)
    if (joy > 0.31 || sip > 0.18) {
      for (let i = 0; i < 4; i++) {
        l(ex - 7, ey + 7 + i, ex, ey + 2 + i, ink)
        l(ex, ey + 2 + i, ex + 7, ey + 7 + i, ink)
      }
    } else {
      for (let i = 0; i < 10; i++)
        r(ex + px((i - 5) * 0.72) - 4, ey + px((i - 5) * 2 * (1 - blink)) + 4, 9, 3, ink)
    }
  }
  if (joy > 0.1) {
    const w = Math.round(9 * joy)
    for (const a of [-1, 1]) r(look + a * 24 - 5, Y + 6, 11, 4, mix(white, '#ff939b', joy * 0.78))
    for (let j = 0; j <= 4; j++) {
      l(look - w, Y + 5 + j, look - w * 0.55, Y + 10 + j, ink)
      l(look - w * 0.55, Y + 10 + j, look + w * 0.55, Y + 10 + j, ink)
      l(look + w * 0.55, Y + 10 + j, look + w, Y + 5 + j, ink)
    }
    if (joy > 0.7)
      for (const [x, y] of [
        [391, 47],
        [312, 38],
      ]) {
        const m = 2 + px(1.45 * wave(x, 9))
        l(x - m, y, x + m, y, gold)
        l(x, y - m - 1, x, y + m + 1, gold)
        r(x - 1, y - 1, 3, 3, cream)
      }
  }
  // Low keyboard with a wedge of reflected light and a graphite screen back.
  p(
    [
      [237, 127],
      [344, 127],
      [358, 145],
      [246, 145],
    ],
    ink,
  )
  p(
    [
      [239, 128],
      [343, 128],
      [354, 141],
      [248, 141],
    ],
    edge,
  )
  r(248, 142, 107, 2, '#51435e')
  for (let j = 0; j < 3; j++)
    for (let i = 0; i < 10; i++) {
      const x = 285 + i * 6 + j * 2
      const active = type > 0.8 && i === Math.floor(10 * u(7)) && j === 1
      r(x, 129 + j * 4, 5, 3, active ? lit : '#292538')
    }
  const lower = beat(4.03, 4.61, 5.21, 5.91)
  const cupX = 407 - px(55 * lift - 42 * lower),
    cupY = 87 - px(lift * 4 + 7 * sip + 10 * Math.sin(Math.PI * lift) * (1 - lower))
  r(386, 145, 44, 3, '#512935')
  function hand(x, y) {
    d(x, y, 9, ink)
    d(x, y, 7, '#bcb3d5')
    d(x, y - 2, 6, white)
  }
  const a = px(4 * type * wave(0, 28)),
    bump = px(4 * type * wave(0.5, 28))
  hand(314 + px(6 * pause), 123 + a - px(4 * pause))
  const rx = 336 + px(3 * type * wave(0, 6)),
    ry = 124 + bump
  // The cup stays planted while Dot reaches. The same hand follows it all the way back.
  const hx = px(rx + (cupX - 17 - rx) * reach),
    hy = px(ry + (cupY + 41 - ry) * reach - 15 * Math.sin(reach * Math.PI))
  if (reach > 0.05) wireArm(X + 23, Y + 32, hx, hy)
  function wireArm(x, y, x2, y2) {
    for (let i = -4; i <= 4; i++) l(x, y + i, x2, y2 + i, ink)
    for (let i = -2; i <= 2; i++) l(x, y + i, x2, y2 + i, '#c3bdd9')
  }
  I('TimsCup', cupX - 32, cupY, 64)
  r(cupX - 23, cupY + 13, 48, 5, '#d4d3e5')
  r(cupX - 20, cupY + 9, 39, 4, cream)
  r(cupX - 17, cupY + 7, 33, 2, white)
  r(cupX + 13, cupY + 11, 7, 2, edge)
  r(cupX - 16, cupY + 10, 27, 1, white)
  hand(hx, hy)
  for (let i = 0; i < 2; i++)
    for (let j = 0; j < 15; j++) {
      const x = cupX - 11 + i * 10 + px(2.1 * wave(j * 0.062 + i * 0.5, 4))
      if ((j + px(t * 48)) % 8 < 5)
        r(x, cupY + 1 - j, 2, 1, mix(g.get(x, cupY + 1 - j), '#ffda9a', (1 - sip) * (0.84 - j / 22)))
    }
  // The screen overlaps the far edge of the keyboard and leaves both typing hands visible.
  p(
    [
      [218, 80],
      [289, 80],
      [304, 141],
      [232, 141],
    ],
    ink,
  )
  p(
    [
      [222, 83],
      [287, 83],
      [300, 137],
      [235, 137],
    ],
    '#585476',
  )
  p(
    [
      [225, 85],
      [285, 85],
      [297, 135],
      [237, 135],
    ],
    '#373854',
  )
  l(224, 83, 287, 83, '#c0b8cd')
  l(287, 83, 300, 136, lit)
  r(232, 140, 71, 4, ink)
  r(235, 140, 66, 1, edge)
  I('Leaf', 246, 93, 32)
  r(285, 130, 8, 2, type > 0.7 && wave(0.3, 10) > 0 ? lit : edge)
  for (let x = 0; x < 255; x++) {
    const amount = Math.min(0.84, (255 - x) * 0.005)
    for (let j = 0; j < 160; j++) b(x, j, mix(g.get(x, j), ink, amount))
  }
}
