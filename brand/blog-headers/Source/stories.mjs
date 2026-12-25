// 16 little rooms and other worlds. All time-varying marks use periodic paths.
import { W, H, mix } from './grid.mjs'
const ink = '#171321',
  plum = '#281f34',
  navy = '#292640',
  chalk = '#fff7d9',
  steel = '#645879',
  coal = '#382941',
  lilac = '#ab9df2',
  lake = '#78dce8',
  peach = '#fc9867',
  gold = '#ffd866',
  green = '#a9dc76',
  pink = '#ff6188',
  wood = '#824343'
const TAU = 2 * Math.PI
export function story(g, k, t) {
  const { rect: r, line: l, poly: p, pixel: dot, rnd: n, disk: d, choose: pick, icon: I } = g
  const wave = (offset = 0, speed = 1) => Math.sin(TAU * (speed * t + offset))
  const bob = (phase = 0, amp = 2) => Math.round(amp * wave(phase, 2))
  const themes = {
    network: ['#0e0d22', '#3f386d', lake],
    printer: ['#241d32', '#875164', peach],
    coffee: ['#18152f', '#634472', lilac],
    screens: ['#151323', '#694070', pink],
    hex: ['#0e171f', '#376365', green],
    gem: ['#1f1124', '#732849', pink],
    web: ['#161731', '#4957ac', lake],
    arcade: ['#140e2a', '#683970', pink],
    home: ['#271628', '#aa514a', peach],
    chat: ['#101726', '#206064', green],
    claude: ['#27172b', '#704146', peach],
    editor: ['#19132b', '#57376d', pink],
    crystal: ['#180e27', '#67459b', lilac],
    watch: ['#101523', '#334965', lake],
    voxel: ['#11152a', '#304c76', lake],
  }
  const [paper, lit, a] = themes[k]
  const tone = (f) => mix(paper, lit, f)
  function trim(x, y, w, h, c, border = ink) {
    r(x + 1, y, w - 2, h, border)
    r(x, y + 1, w, h - 2, border)
    r(x + 2, y + 2, w - 4, h - 4, c)
    r(x + 2, y + 2, w - 4, 1, mix(c, chalk, 0.29))
  }
  function glint(x, y, q = 0, color = chalk) {
    const v = Math.round(Math.pow(Math.max(0, wave(q, 2)), 3) * 3)
    if (v) {
      l(x - v, y, x + v, y, color)
      l(x, y - v - 1, x, y + v + 1, color)
      dot(x, y, '#ffffff')
    } else dot(x, y, mix(color, lit, 0.45))
  }
  function bulb(x, y, color, offset = 0) {
    d(x, y, 4, mix(color, ink, 0.21 + wave(offset, 2) * 0.09))
    d(x, y, 2, color)
    dot(x - 1, y - 1, chalk)
  }
  function wire(points, color, width = 2) {
    for (let i = 1; i < points.length; i++) {
      const [x, y] = points[i - 1],
        [X, Y] = points[i]
      for (let o = 0; o < width; o++) l(x, y + o, X, Y + o, color)
    }
  }
  function stars(from, to, count) {
    for (let i = 0; i < count; i++) {
      const x = n(from, to),
        y = n(2, 147)
      if (i % 7 === 0) glint(x, y, i * 0.012, i % 2 ? chalk : a)
      else dot(x, y, mix(lit, a, n(10, 64) / 100))
    }
  }
  function desk(y = 122, materials = [wood, '#ae6050', '#533044']) {
    const [f, light, shade] = materials
    r(0, y, W, H - y, shade)
    r(0, y, W, 2, ink)
    for (let j = 0; j < 4; j++) {
      const v = y + 2 + j * 9
      r(0, v, W, 8, mix(f, ink, j * 0.125))
      r(0, v, W, 1, mix(light, ink, j * 0.15))
      for (let i = 0; i < 30; i++)
        r(n(0, W), v + n(1, 7), n(3, 24), 1, pick([mix(f, shade, 0.7), mix(f, light, 0.35)]))
    }
    r(0, y + 22, W, 4, ink)
    r(0, y + 22, W, 1, light)
    r(0, y + 26, W, 8, shade)
    for (let x = 38; x < 480; x += 74) {
      d(x, y + 29, 2, ink)
      dot(x - 1, y + 28, light)
    }
  }
  function screens(x, y, w, h, color) {
    r(x + w / 2 - 6, y + h, 12, 10, ink)
    r(x + w / 2 - 5, y + h, 9, 9, steel)
    trim(x + w / 2 - 18, y + h + 7, 36, 5, steel)
    trim(x, y, w, h, coal)
    r(x + 4, y + 4, w - 8, h - 9, mix(ink, color, 0.055))
    r(x + 4, y + 4, w - 8, 7, mix(ink, color, 0.26))
    for (let i = 0; i < 3; i++) r(x + 7 + i * 4, y + 6, 2, 2, [pink, gold, green][i])
    dot(x + w - 6, y + h - 3, green)
  }
  function code(x, y, w, count, phase) {
    for (let j = 0; j < count; j++) {
      const v = y + j * 5
      r(x, v, 3, 2, steel)
      let u = x + 7 + (j % 4 === 0 ? 0 : 6)
      const len = n(1, 5)
      for (let i = 0; i < len; i++) {
        const ww = Math.min(n(5, 16), x + w - u)
        const c = pick([pink, lake, peach, lilac, green, chalk])
        if (ww > 0) r(u, v, ww, 2, c)
        u += ww + 3
      }
    }
    const row = Math.floor(((t * 2 + phase) % 1) * (count + 1))
    if (row < count) r(x + 5, y + row * 5 - 1, 1, 4, gold)
  }
  function cube(x, y, w, A, B, C) {
    const h = Math.round(w / 2)
    p(
      [
        [x - w, y],
        [x, y - h],
        [x + w, y],
        [x, y + h],
      ],
      A,
    )
    p(
      [
        [x - w, y],
        [x, y + h],
        [x, y + 3 * h],
        [x - w, y + 2 * h],
      ],
      B,
    )
    p(
      [
        [x, y + h],
        [x + w, y],
        [x + w, y + 2 * h],
        [x, y + 3 * h],
      ],
      C,
    )
    l(x - w, y, x, y + h, mix(A, chalk, 0.6))
    l(x, y + h, x + w, y, A)
  }
  // Backlit, stepped fields give each panel a quiet title area.
  for (let y = 0; y < H; y++)
    for (let x = 0; x < W; x += 2) {
      const glow = Math.max(0, 1 - Math.hypot((x - 351) / 242, (y - 79) / 135))
      r(x, y, 2, 1, tone(0.04 + Math.round(glow * 18) / 18))
    }
  if (['printer', 'editor', 'screens', 'watch'].includes(k)) {
    for (let i = 0; i < 14; i++) {
      const x = i * 40 - 8
      r(x, 0, 2, 125, tone(0.22))
      for (let y = 0; y < 126; y += 39) {
        r(x, y, 40, 1, tone(0.13))
        r(x + 4, y + 3, 2, 2, tone(0.64))
      }
    }
    for (let x = 40; x < 435; x += 128) {
      wire(
        [
          [x, 0],
          [x + 18, 24],
          [x + 56, 29],
          [x + 115, 13],
          [x + 128, 0],
        ],
        ink,
        3,
      )
      trim(x, 0, 69, 11, coal)
      r(x + 6, 8, 57, 4, a)
      r(x + 9, 9, 51, 2, chalk)
    }
  }
  if (k === 'network') {
    // A neural processor suspended inside an active inference chamber.
    stars(14, 479, 180)
    const rings = []
    for (let j = 0; j < 3; j++) {
      const nodes = 6 + j * 4
      for (let i = 0; i < nodes; i++) {
        const u = (i / nodes + (j % 2) * 0.04) * TAU
        rings.push([351 + Math.cos(u) * (64 + 44 * j), 78 + Math.sin(u) * (44 + 22 * j), j])
      }
    }
    for (const [x, y, j] of rings)
      for (const [X, Y, J] of rings) {
        if (J === j + 1 && Math.hypot(X - x, Y - y) < 85) {
          l(x, y, X, Y, mix(lit, lake, 0.32))
          const f = (t * 2 + j * 0.31 + Math.abs(x * 0.06)) % 1
          r(x + (X - x) * f, y + (Y - y) * f, 2, 2, lake)
        }
      }
    for (const [x, y, j] of rings) bulb(x, y, [lake, lilac, pink][j], y / 40)
    for (let k = 0; k < 3; k++) {
      const y = 134 + k * 5,
        w = 43 + k * 11
      r(350 - w, y, w * 2, 4, ink)
      r(350 - w, y, w * 2, 1, k === 1 ? lake : steel)
    }
    I('AI', 303, 29 + bob(), 96)
  } else if (k === 'printer') {
    // Filament spool, feed tube, moving extruder carriage and a stepped bench test.
    desk()
    for (let i = 0; i < 3; i++) {
      const x = 219 + i * 19
      r(x, 49, 14, 46, ink)
      r(x + 2, 51, 10, 42, [green, lilac, lake][i])
      for (let j = 0; j < 10; j++) r(x + 2, 53 + j * 4, 9, 1, tone(0.65))
    }
    r(182, 95, 99, 5, coal)
    r(182, 95, 99, 1, peach)
    trim(290, 114, 136, 20, steel)
    trim(309, 121, 25, 11, ink)
    r(312, 124, 16, 3, lake)
    bulb(410, 127, green)
    trim(300, 26, 12, 92, steel)
    trim(403, 26, 12, 92, steel)
    trim(295, 24, 126, 13, navy)
    for (let i = 0; i < 10; i++) r(319 + i * 8, 27, 4, 2, steel)
    wire(
      [
        [373, 24],
        [381, 11],
        [428, 11],
        [438, 45],
        [438, 55],
      ],
      ink,
      4,
    )
    d(433, 65, 23, ink)
    d(433, 65, 19, peach)
    d(433, 65, 13, wood)
    d(433, 65, 7, ink)
    d(433, 65, 4, steel)
    const u = TAU * t
    for (let i = 0; i < 3; i++)
      l(433, 65, 433 + 17 * Math.cos(u + i * 2.094), 65 + 17 * Math.sin(u + i * 2.094), ink)
    r(315, 109, 85, 6, ink)
    r(319, 109, 77, 2, lake)
    cube(357, 77, 21, '#ffab83', pink, '#ab345c')
    for (let j = 0; j < 5; j++) {
      l(337, 81 + j * 5, 357, 91 + j * 5, '#e8496d')
      l(357, 91 + j * 5, 377, 81 + j * 5, '#751e4b')
    }
    const bx = 357 + Math.round(16 * wave(0, 4))
    trim(297, 46, 122, 9, steel)
    trim(bx - 12, 39, 24, 22, navy)
    r(bx - 8, 42, 16, 4, peach)
    r(bx - 5, 60, 10, 4, gold)
    r(bx - 1, 64, 3, 6, peach)
    glint(bx, 69, t, peach)
  } else if (k === 'screens' || k === 'web' || k === 'editor' || k === 'hex') {
    const coder = k === 'screens',
      dev = k === 'editor'
    desk(122, k === 'hex' ? [navy, steel, ink] : undefined)
    if (coder) {
      for (let i = 0; i < 3; i++) {
        const x = 230 + i * 79,
          y = i === 1 ? 23 : 40,
          w = 86,
          h = 112 - y
        screens(x, y, w, h, [lilac, pink, lake][i])
        code(x + 7, y + 17, 70, i === 1 ? 12 : 9, i / 3)
      }
      I('T3Code', 311, 57, 64)
    } else if (dev) {
      screens(263, 25, 148, 87, pink)
      r(269, 37, 39, 68, navy)
      for (let y = 43; y < 102; y += 6) {
        r(273, y, 4, 3, peach)
        r(280, y, n(7, 25), 2, lilac)
      }
      code(312, 41, 88, 12, 0.2)
      r(312, 72, 77, 1, pink)
      I('RubyMine', 392, 62 + bob(0, 1), 64)
      I('CodeSearch', 225, 68, 64)
    } else if (k === 'web') {
      for (let i = 0; i < 19; i++) for (let j = 0; j < 9; j++) dot(179 + i * 16, 6 + j * 14, lake)
      screens(273, 15, 148, 99, lake)
      r(282, 30, 128, 73, '#c3e3f4')
      r(286, 34, 120, 8, navy)
      r(293, 37, 13, 2, lake)
      r(367, 37, 16, 2, chalk)
      r(388, 37, 11, 2, chalk)
      r(288, 46, 116, 29, '#5064c7')
      r(295, 54, 60, 4, chalk)
      r(295, 61, 46, 2, lake)
      r(295, 66, 24, 5, pink)
      for (let i = 0; i < 3; i++) {
        r(288 + i * 40, 79, 36, 19, [lilac, peach, lake][i])
        r(292 + i * 40, 93, 18, 2, ink)
      }
      const b = wave(0.3) * 7
      p(
        [
          [370 + b, 63],
          [375 + b, 84],
          [379 + b, 76],
          [388 + b, 75],
        ],
        ink,
      )
      I('Webflow', 389, 70, 64)
    } else {
      stars(60, 476, 128)
      screens(247, 33, 123, 81, green)
      code(256, 55, 104, 10, 0.2)
      I('OpenCode', 364, 23 + bob(0, 2), 96)
    }
    I('Keyboard', 314, 99, 64)
    if (coder) I('Mug', 244, 100, 32)
    else if (!dev) I('Coffee', k === 'hex' ? 283 : 267, 99, 32)
  } else if (k === 'coffee' || k === 'claude' || k === 'home') {
    // Bookshelves, a reading light, family photographs and a cat at the desk.
    const personal = k === 'home'
    for (const x of [30, 118, 206, 399]) {
      r(x, 0, 88, 122, wood)
      for (let y = 0; y <= 82; y += 41) {
        r(x + 4, y, 80, 36, ink)
        for (let u = x + 7; u < x + 76;) {
          const c = pick([steel, lilac, wood, pink, '#387177', '#c76a54']),
            w = n(5, 11),
            h = n(18, 33)
          r(u, y + 36 - h, w - 1, h, mix(c, ink, 0.32))
          r(u + 1, y + 39 - h, w - 3, 2, mix(c, gold, 0.45))
          r(u + 1, y + 30, w - 3, 1, peach)
          u += w
        }
        r(x, y + 36, 88, 2, '#c37854')
      }
    }
    if (!personal) {
      r(296, 14, 97, 89, ink)
      r(299, 17, 91, 83, tone(0.3))
      stars(299, 387, 48)
      for (let j = 0; j < 3; j++) r(300 + j * 30, 16, 3, 85, wood)
      r(296, 52, 97, 4, wood)
      r(288, 102, 113, 5, wood)
      d(370, 34, 12, chalk)
      d(375, 31, 10, tone(0.3))
    }
    desk(120)
    if (personal) {
      trim(293, 8, 102, 80, wood)
      r(299, 15, 90, 66, '#ffd89c')
      I('Married', 311, 14, 64)
      I('Camera', 216, 73, 64)
      I('TeddyBear', 376, 62, 64)
      I('Dog', 298, 72 + bob(0.1, 1), 64)
      I('Heart', 356, 48 + bob(0.1), 32)
    } else {
      I(k === 'coffee' ? 'KimiCoffee' : 'ClaudeCodeRead', 297, 38 + bob(0.5, 1), 96)
      I('Books', 233, 70, 64)
      I(k === 'coffee' ? 'FireflyJar' : 'Lantern', 390, 65, 64)
      for (let j = 0; j < 5; j++) glint(297 + j * 29, 30 + (j % 2) * 17, j * 0.24, gold)
    }
  } else if (k === 'arcade') {
    stars(140, 478, 163)
    for (let x = 90; x < 510; x += 110) {
      p(
        [
          [x - 13, 21],
          [x + 59, 21],
          [x + 69, 34],
          [x + 59, 79],
          [x + 71, 93],
          [x + 71, 154],
          [x - 13, 154],
          [x - 9, 90],
          [x - 3, 79],
          [x - 15, 34],
        ],
        ink,
      )
      trim(x - 9, 24, 70, 15, pink)
      trim(x - 4, 42, 60, 39, navy)
      for (let i = 0; i < 5; i++) r(x + 1 + i * 10, 47, 6, 4, pick([lake, gold, green, lilac]))
      r(x, 83, 62, 2, steel)
      r(x + 5, 66, 7, 8, lake)
    }
    desk(119, [navy, lit, ink])
    I('Headphones', 238, 67, 64)
    I('MapleHandheld', 299, 33 + bob(), 96)
    I('Gamepad', 389, 69, 64)
    for (let i = 0; i < 8; i++) glint(234 + i * 30, 18 + (i % 3) * 16, i * 0.25, gold)
  } else if (k === 'gem' || k === 'crystal') {
    const ruby = k === 'gem'
    // Stone seams, a timbered mine and a jewel cart or a backlinked vault of violet quartz.
    function jewel(x, y, s, q) {
      const hi = ruby ? '#ff89a0' : '#dbcbff',
        lo = ruby ? '#9c2146' : '#4e3683',
        red = ruby ? '#fa2652' : '#9260e9'
      const X = (f) => x + Math.round(s * f),
        Y = (f) => y + Math.round(s * f)
      const f = (arr, c) =>
        p(
          arr.map(([u, v]) => [X(u), Y(v)]),
          c,
        )
      f(
        [
          [-1, -0.16],
          [-0.55, -0.64],
          [0.48, -0.64],
          [1, -0.16],
          [0, 0.95],
        ],
        ink,
      )
      f(
        [
          [-0.88, -0.16],
          [-0.49, -0.55],
          [0.43, -0.55],
          [0.88, -0.16],
          [0, 0.81],
        ],
        red,
      )
      f(
        [
          [-0.88, -0.16],
          [-0.49, -0.55],
          [-0.31, -0.17],
        ],
        hi,
      )
      f(
        [
          [-0.31, -0.17],
          [0.43, -0.55],
          [0.26, -0.17],
        ],
        hi,
      )
      f(
        [
          [-0.88, -0.16],
          [-0.31, -0.16],
          [0, 0.81],
        ],
        lo,
      )
      f(
        [
          [0.88, -0.16],
          [0.26, -0.16],
          [0, 0.81],
        ],
        lo,
      )
      l(X(-0.87), Y(-0.16), X(0.88), Y(-0.16), hi)
      l(X(-0.49), Y(-0.55), X(0.43), Y(-0.55), chalk)
      glint(X(-0.49), Y(-0.54), q)
    }
    for (let i = 0; i < 185; i++) {
      const x = n(0, 484),
        y = n(0, 162),
        w = n(5, 28),
        h = n(6, 18)
      if (y > 23 && y < 125 && x > 283 && x < 394) continue
      const shade = tone(n(4, 70) / 100)
      p(
        [
          [x - w, y + 1],
          [x - w / 2, y - h],
          [x + w, y - h + 3],
          [x + w * 0.65, y + 5],
          [x, y + h],
        ],
        shade,
      )
      l(x - w, y + 1, x - w / 2, y - h, mix(shade, a, 0.22))
      l(x - w / 2, y - h, x + w, y - h + 3, mix(shade, a, 0.22))
    }
    if (ruby) {
      for (let j = 0; j < 3; j++) {
        const x = 311 - j * 29,
          y = 50 - j * 17,
          w = 72 + j * 58
        for (const u of [x, x + w - 14]) {
          trim(u, y, 14, 133 - y, wood)
          l(u + 3, y + 3, u + 3, 126, peach)
          r(u, 88, 14, 5, steel)
        }
        trim(x - 5, y, w + 9, 14, wood)
        r(x - 2, y + 4, w - 7, 2, '#b6584c')
        for (const u of [x + 6, x + w - 8]) d(u, y + 7, 2, steel)
      }
      for (let x = 0; x < W; x += 25)
        p(
          [
            [x, 127],
            [x + 11, 127],
            [x + 2, 153],
            [x - 18, 153],
          ],
          wood,
        )
      r(0, 126, W, 4, ink)
      r(0, 127, W, 1, steel)
      r(0, 143, W, 5, ink)
      r(0, 143, W, 2, steel)
      for (const x of [311, 375]) {
        d(x, 123, 13, ink)
        d(x, 123, 10, steel)
        d(x, 123, 6, coal)
        d(x, 123, 3, peach)
      }
      for (let j = 0; j < 6; j++) jewel(300 + j * 17, 81 - (j % 2) * 11, 16, j * 0.42)
      jewel(344, 61, 34, 0.19)
      p(
        [
          [283, 81],
          [405, 81],
          [389, 120],
          [298, 120],
        ],
        ink,
      )
      p(
        [
          [287, 84],
          [401, 84],
          [387, 115],
          [300, 115],
        ],
        steel,
      )
      p(
        [
          [311, 84],
          [376, 84],
          [372, 115],
          [317, 115],
        ],
        coal,
      )
      trim(279, 78, 128, 10, navy)
      for (const x of [298, 310, 383, 394]) d(x, 83, 2, peach)
      jewel(345, 99, 12, 0.1)
      for (const [x, y, q] of [
        [228, 38, 0.2],
        [195, 87, 0.3],
        [453, 62, 0.7],
        [423, 103, 0.6],
        [427, 43, 0.12],
        [252, 105, 0.54],
        [466, 120, 0.44],
      ])
        jewel(x, y, n(8, 19), q)
      I('Lantern', 208, 51 + bob(), 32)
    } else {
      for (let j = 0; j < 5; j++) {
        const x = 227 + j * 58,
          y = 136 - Math.abs(j - 2) * 8
        const h = n(23, 66)
        p(
          [
            [x - 19, y],
            [x - 15, y - h],
            [x + 4, y - h - 17],
            [x + 17, y - h],
            [x + 23, y],
          ],
          '#5a367c',
        )
        p(
          [
            [x - 19, y],
            [x - 15, y - h],
            [x + 4, y - h - 17],
            [x + 2, y],
          ],
          lilac,
        )
        l(x - 15, y - h, x + 4, y - h - 17, chalk)
        glint(x + 4, y - h - 17, j * 0.21)
      }
      for (let i = 0; i < 8; i++) {
        const x = 351 + Math.cos(i * 0.7854) * 90,
          y = 66 + Math.sin(i * 0.7854) * 49
        l(351, 66, x, y, lilac)
        bulb(x, y, lake, 0.1 * i)
      }
      I('Obsidian', 303, 13 + bob(), 96)
      I('Notebook', 313, 92, 64)
      I('Books', 386, 91, 64)
    }
  } else if (k === 'voxel') {
    // Stepped isometric skyline, a voxel maple and a crane.
    stars(110, 468, 141)
    for (let j = 0; j < 8; j++)
      for (let i = 0; i < 18; i++) {
        const x = i * 32 + (j % 2) * 16,
          y = 111 + j * 8 - Math.round(Math.cos(i) * 12) - n(0, 2) * 8
        cube(x, y, 16, tone(0.87), tone(0.55), tone(0.3))
      }
    for (const x of [202, 443]) {
      for (let y = 19; y < 142; y += 15) {
        r(x, y, 2, 15, peach)
        r(x + 13, y, 2, 15, peach)
        l(x, y, x + 13, y + 15, wood)
        l(x + 13, y, x, y + 15, wood)
      }
      r(x - 48, 19, 92, 5, wood)
      r(x - 48, 19, 92, 1, peach)
      l(x - 48, 19, x + 7, 3, peach)
      l(x + 7, 3, x + 43, 19, peach)
      r(x - 37, 24, 1, 24 + bob(0, 5), peach)
      cube(x - 37, 49 + bob(0, 5), 9, chalk, peach, wood)
    }
    for (let j = 0; j < 3; j++)
      for (let i = 0; i < 3; i++) {
        const x = 337 + (i - j) * 28,
          y = 66 + (i + j) * 14
        cube(x, y, 28, lake, '#428fb1', '#364579')
      }
    cube(337, 46 + bob(0, 5), 28, chalk, pink, '#a13e63')
    I('VoxelNorth', 320, 31 + bob(0, 5), 32)
    for (let i = 0; i < 4; i++) glint(255 + i * 41, 24 + 22 * (i % 2), 0.2 * i)
  } else if (k === 'chat') {
    stars(0, 472, 96)
    for (const [x, y, w, h, c, side] of [
      [193, 15, 87, 32, steel, 0],
      [397, 98, 70, 42, navy, 1],
      [248, 45, 105, 53, green, 0],
      [324, 75, 97, 51, lake, 1],
    ]) {
      const b = bob(side * 0.3, 2),
        v = y + b,
        u = side ? x + w - 18 : x + 18
      trim(x, v, w, h, c)
      p(
        [
          [u - 8, v + h - 3],
          [u + 7, v + h - 3],
          [u + (side ? 7 : -8), v + h + 9],
        ],
        c,
      )
      for (let i = 0; i < 3; i++) d(x + w / 2 + (i - 1) * 15, v + h / 2 + Math.round(wave(i * 0.2, 3) * 2), 4, ink)
    }
    I('ChatGPT', 353, 7 + bob(0.3), 64)
    I('Notebook', 225, 91, 64)
  } else if (k === 'watch') {
    // A SOC console with a scanning radar and an event pipeline.
    desk(128, [navy, steel, coal])
    screens(222, 24, 229, 94, lake)
    const X = 302,
      Y = 74
    for (let i = 0; i < 4; i++) {
      d(X, Y, 36 - i * 9, '#47767b')
      d(X, Y, 35 - i * 9, '#132d35')
    }
    l(X - 37, Y, X + 37, Y, '#377980')
    l(X, Y - 37, X, Y + 37, '#377980')
    for (let i = 0; i < 18; i++) {
      const phi = t * TAU * 2 + i * 0.03
      l(X, Y, X + 34 * Math.cos(phi), Y + 34 * Math.sin(phi), mix('#14383e', green, i / 19))
    }
    for (let i = 0; i < 6; i++) bulb(n(281, 321), n(55, 92), i === 0 ? pink : lake, i * 0.1)
    I('Tracecat', 354, 41, 64)
    for (let i = 0; i < 6; i++) r(234, 44 + i * 9, n(9, 24), 3, i % 2 ? green : lake)
    I('Keyboard', 285, 103, 64)
  }
  // Limit the contrast underneath the live title without covering the illustration.
  for (let x = 0; x < 258; x++) {
    const strength = Math.min(0.74, ((258 - x) / 133) * 0.71)
    for (let y = 0; y < H; y++) dot(x, y, mix(g.get(x, y), paper, strength))
  }
}
