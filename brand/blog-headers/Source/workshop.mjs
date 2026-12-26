// Eight little businesses at work. The original grid is 480 x 160 cells.
// All environmental motion uses integer periods over one eight-second loop.
import { mix, W, H } from './grid.mjs'

const ink = '#1B1524',
  grape = '#30203f',
  mauve = '#553457',
  violet = '#8d71af'
const midnight = '#1d2340',
  steel = '#3e4270',
  slate = '#747ba4',
  frost = '#b6cae0'
const wood = '#612d40',
  brick = '#a54b47',
  clay = '#d7704b',
  honey = '#fc9867'
const jam = '#8e2147',
  ruby = '#cf324f',
  coral = '#ff6188',
  pink = '#ffa1aa'
const gold = '#ffd866',
  cream = '#fff7d9',
  white = '#fffefa',
  mint = '#a9dc76'
const pine = '#1b393f',
  bark = '#195961',
  leaf = '#38906d',
  cyan = '#78dce8',
  ice = '#caffff'
const turn = (t) => t - Math.floor(t)
const tau = 2 * Math.PI
const wave = (t) => Math.sin(tau * t)
const ease = (t) => 0.5 - 0.5 * Math.cos(tau * t)

export function workshop(g, kind, t) {
  const { rect, line, disk, pixel, poly, icon, get, rnd, choose } = g
  t = turn(t)
  function frame(x, y, w, h, c, rim = ink) {
    rect(x, y, w, h, rim)
    rect(x + 1, y + 1, w - 2, h - 2, c)
  }
  function bevel(x, y, w, h, c, light, shadow) {
    frame(x, y, w, h, c)
    rect(x + 1, y + 1, w - 2, 1, light)
    rect(x + 1, y + 2, 1, h - 3, light)
    rect(x + w - 3, y + 2, 2, h - 3, shadow)
    rect(x + 2, y + h - 3, w - 3, 2, shadow)
  }
  function floor(y, high, low) {
    for (let i = y; i < H; i++) rect(0, i, W, 1, mix(high, low, (Math.floor((i - y) / 4) * 4) / (H - y)))
    for (let i = 0; i < 260; i++) {
      const x = rnd(0, W - 1),
        v = rnd(y, H - 1)
      rect(x, v, rnd(1, 18), 1, mix(get(x, v), i % 3 ? ink : high, 0.3))
    }
  }
  function spark(x, y, size, c) {
    line(x - size + 1, y, x + size - 1, y, c)
    line(x, y - size, x, y + size, c)
    pixel(x, y, white)
  }
  function stripes(x, y, w, h) {
    rect(x, y, w, h, ink)
    for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) if ((i + j) % 10 < 5) pixel(x + i, y + j, gold)
  }
  function tick(x, y, c) {
    for (let j = 0; j < 4; j++) {
      line(x - 7, y - 2 + j, x - 2, y + 3 + j, c)
      line(x - 2, y + 3 + j, x + 7, y - 6 + j, c)
    }
  }
  function haze(x, y, rx, ry, c, opacity) {
    for (let i = -ry; i <= ry; i++) {
      const cap = Math.floor(rx * Math.sqrt(1 - (i / ry) ** 2))
      for (let j = -cap; j <= cap; j++) {
        const amount = Math.round((1 - Math.hypot(j / rx, i / ry)) * 12) / 12
        if (amount > 0) pixel(x + j, y + i, mix(get(x + j, y + i), c, amount * opacity))
      }
    }
  }
  function strip(y, w, h, c, edge) {
    frame(0, y, w, h, c)
    rect(0, y + 1, w, 1, edge)
  }
  function conveyor() {
    // Between the casting floor and the inspection bay.
    rect(0, 0, W, H, midnight)
    for (let x = 2; x < W; x += 48) {
      frame(x, 13, 47, 99, '#302d50')
      rect(x + 2, 16, 41, 65, '#433958')
      for (let k = 0; k < 4; k++) {
        const v = x + 3 + 10 * k
        rect(v, 24, 9, 36, '#5f4364')
        rect(v, 35, 9, 25, '#8c5365')
        rect(v, 49, 9, 11, '#c47866')
        rect(v, 26, 1, 28, '#a1697d')
      }
      for (let j = 28; j < 60; j += 13) rect(x + 3, j, 39, 2, midnight)
      frame(x, 63, 40, 17, midnight)
      for (let k = 0; k < 5; k++) rect(x + 3, 65 + 3 * k, 34, 1, steel)
      rect(x + 43, 15, 4, 85, ink)
      rect(x + 43, 22, 1, 64, slate)
    }
    for (const y of [4, 12, 68]) strip(y, W, 6, grape, y === 4 ? slate : mauve)
    for (let x = 8; x < W; x += 64) {
      line(x, 2, x + 20, 20, ink)
      line(x + 20, 20, x + 48, 2, ink)
      rect(x, 2, 3, 16, ink)
      frame(x + 4, 17, 30, 5, bark)
      rect(x + 6, 19, 26, 2, cyan)
      rect(x + 8, 19, 20, 1, white)
      rect(x, 65, 4, 14, ink)
    }
    for (const x of [30, 174, 231, 452]) {
      bevel(x, 0, 15, 120, steel, slate, midnight)
      for (const y of [21, 58, 81]) bevel(x - 2, y, 19, 7, steel, frost, midnight)
      stripes(x + 2, 73, 10, 8)
    }
    strip(79, W, 10, steel, slate)
    for (let x = 7; x < W; x += 18) rect(x, 81, 8, 2, mauve)
    for (let x = 4; x < W; x += 27) rect(x, 91, 15, 1, '#645979')
    floor(121, '#564567', ink)
    for (let x = 9; x < W; x += 65) {
      bevel(x, 126, 15, 40, steel, slate, midnight)
      line(x + 14, 157, x + 36, 134, ink)
      stripes(x + 2, 140, 11, 7)
    }
    // The line moves two task pitches each loop. Cards leave with a green tick.
    strip(112, W, 23, steel, frost)
    rect(0, 115, W, 16, ink)
    rect(0, 132, W, 1, honey)
    for (let x = -20 + (Math.floor(128 * t) % 16); x < W + 10; x += 16) {
      disk(x, 122, 7, midnight)
      disk(x, 122, 6, slate)
      disk(x + 1, 123, 5, steel)
      disk(x, 122, 3, ink)
      pixel(x, 121, cyan)
      rect(x - 5, 115, 11, 1, slate)
    }
    for (let x = -64 + (Math.floor(128 * t) % 64); x < W + 40; x += 64) {
      rect(x - 14, 135, 26, 1, steel)
      for (let i = 0; i < 3; i++) {
        line(x + i * 5, 123, x + 4 + i * 5, 127, cyan)
        line(x + i * 5, 131, x + 4 + i * 5, 127, cyan)
      }
    }
    function bot(x, z, hi, mid, low) {
      const y = 52 + Math.round(2 * wave(2 * t + z * 0.16))
      const p = ease(2 * t + z * 0.14)
      haze(x, 56, 58, 51, mid, 0.26)
      // Base, bellows and illuminated chest.
      bevel(x - 20, 95, 41, 10, steel, slate, midnight)
      for (let j = 0; j < 4; j++) bevel(x - 10, 80 + j * 4, 21, 5, slate, frost, steel)
      bevel(x - 16, y + 15, 33, 19, mid, hi, low)
      frame(x - 9, y + 21, 19, 8, midnight)
      for (let i = 0; i < 5; i++) rect(x - 7 + 3 * i, y + 23, 2, 4, i < 2 + 3 * p ? mint : steel)
      // Two hinged manipulators with a pivot bearing at each end.
      for (const dir of [-1, 1]) {
        const reach = dir === z ? p : 1 - p
        const elbowX = x + dir * 33,
          elbowY = y + 18 + Math.round(6 * reach)
        const tipX = x + dir * (29 + Math.round(5 * reach)),
          tipY = 82 + Math.round(12 * reach)
        for (const [ax, ay, bx, by] of [
          [x + dir * 14, y + 21, elbowX, elbowY],
          [elbowX, elbowY, tipX, tipY],
        ]) {
          for (let r = 0; r < 4; r++)
            for (let i = 0; i <= 16; i++) {
              const u = ax + ((bx - ax) * i) / 16,
                v = ay + ((by - ay) * i) / 16
              disk(Math.round(u), Math.round(v) - Math.floor(r / 2), 4 - r, [ink, low, mid, hi][r])
            }
        }
        disk(elbowX, elbowY, 6, ink)
        disk(elbowX, elbowY, 4, slate)
        disk(elbowX, elbowY, 2, midnight)
        pixel(elbowX - 1, elbowY - 1, white)
        frame(tipX - 6, tipY - 2, 13, 5, slate)
        for (const s of [-1, 1]) {
          const u = tipX + s * (4 + Math.round(2 * (1 - reach)))
          rect(u - 1, tipY + 2, 3, 5, ink)
          rect(u, tipY + 2, 1, 4, frost)
        }
      }
      // Enamel head with a radio aerial and a low-resolution LED smile.
      rect(x - 2, y - 28, 4, 14, ink)
      rect(x - 1, y - 28, 1, 12, frost)
      disk(x, y - 29, 5, ink)
      disk(x, y - 29, 3, ease(t * 6) > 0.45 ? gold : coral)
      pixel(x - 1, y - 30, white)
      for (const s of [-1, 1]) bevel(x + s * 23 - 4, y - 7, 9, 17, slate, frost, steel)
      bevel(x - 23, y - 12, 47, 27, mid, hi, low)
      bevel(x - 20, y - 16, 41, 33, mid, hi, low)
      rect(x - 21, y - 10, 40, 21, mid)
      rect(x - 15, y - 13, 20, 1, hi)
      frame(x - 17, y - 9, 35, 21, steel)
      rect(x - 16, y - 8, 33, 18, ink)
      rect(x - 13, y - 6, 14, 1, midnight)
      for (const s of [-1, 1]) {
        const u = x + s * 9 - z
        const blink = turn(2 * t + z * 0.19) < 0.042
        rect(u - 2, y + (blink ? 1 : -3), 5, blink ? 1 : 6, hi)
        if (!blink) rect(u - 1, y - 3, 2, 2, white)
      }
      rect(x - 3, y + 6, 7, 1, hi)
      pixel(x - 4, y + 5, hi)
      pixel(x + 4, y + 5, hi)
    }
    bot(297, -1, cream, gold, clay)
    bot(395, 1, ice, cyan, bark)
    // Articulated overhead reader. A task changes state under the sweep.
    const z = 20 + Math.round(7 * ease(2 * t))
    bevel(336, -2, 20, z + 6, steel, slate, midnight)
    for (let i = 0; i < z; i += 4) rect(339, i, 14, 1, ink)
    bevel(325, z, 42, 15, steel, frost, midnight)
    stripes(328, z + 3, 36, 6)
    rect(332, z + 12, 28, 3, cyan)
    rect(334, z + 13, 24, 1, white)
    for (let x = -32 + (Math.floor(t * 128) % 64); x < W + 25; x += 64) {
      const done = x >= 346
      bevel(x - 16, 85, 33, 27, done ? '#dff8be' : '#e5e4f6', white, done ? '#81ba71' : slate)
      rect(x - 15, 86, 31, 6, done ? leaf : violet)
      for (let j = 0; j < 3; j++) rect(x - 13 + 4 * j, 88, 2, 2, cream)
      if (done) tick(x, 100, bark)
      else {
        for (const side of [-1, 1])
          for (let i = 0; i < 2; i++) {
            line(x + side * (5 + i), 96, x + side * (10 + i), 101, steel)
            line(x + side * (10 + i), 101, x + side * (5 + i), 106, steel)
          }
        line(x - 2, 106, x + 2, 96, ruby)
        line(x - 1, 106, x + 3, 96, ruby)
      }
    }
    const scan = turn(2 * t + 0.094)
    for (let y = z + 15; y <= 110; y++) {
      const w = 8 + Math.round((y - z - 15) * 0.094)
      for (let x = 346 - w; x <= 346 + w; x++) pixel(x, y, mix(get(x, y), cyan, 0.065 + 0.12 * ease(scan)))
    }
    const y = 88 + Math.round(20 * scan)
    if (scan > 0.08 && scan < 0.9) {
      rect(330, y, 33, 1, ice)
      spark(331, y, 2, cyan)
    }
  }

  function brickwork(y, height, base, faces) {
    rect(0, y, W, height, base)
    for (let v = y; v < y + height; v += 7) {
      for (let x = v % 2 ? -11 : 0; x < W; x += 22) {
        rect(x, v, 21, 6, choose(faces))
        rect(x, v, rnd(6, 17), 1, mix(get(x + 11, v + 1), cream, 0.09))
      }
    }
  }
  function clock(x, y, r) {
    disk(x, y, r + 3, ink)
    disk(x, y, r + 2, clay)
    disk(x, y, r, wood)
    disk(x, y, r - 1, cream)
    for (let a = 0; a < 12; a++) {
      pixel(x + Math.round((r - 3) * wave(a / 12)), y + Math.round((r - 3) * wave(a / 12 + 0.25)), wood)
    }
    line(x, y, x - 4, y - 4, ink)
    line(x, y, x + 6, y - 3, ink)
    line(x, y, x + Math.round((r - 4) * wave(t)), y - Math.round((r - 4) * wave(t + 0.25)), ruby)
    disk(x, y, 1, ink)
  }
  function lamp(x, y, color = gold, r = 4) {
    rect(x - 1, 0, 3, y, ink)
    frame(x - r - 2, y - r - 1, 2 * r + 5, 2 * r + 7, wood)
    rect(x - r, y - r + 1, 2 * r + 1, 2 * r + 3, color)
    rect(x - r + 1, y - r + 2, r, 2 * r + 1, cream)
    rect(x - 2, y - 2, 5, 5, white)
    poly(
      [
        [x - r - 5, y - r],
        [x - 2, y - r - 8],
        [x + 2, y - r - 8],
        [x + r + 5, y - r],
      ],
      ink,
    )
    rect(x - r - 2, y - r - 2, r + 2, 1, clay)
    rect(x - r - 3, y + r + 4, 2 * r + 7, 3, ink)
    haze(x, y, 24, 26, color, 0.24 + 0.06 * wave(4 * t + x))
  }
  function puff(x, y, r, c, opacity) {
    for (let j = -r; j <= r; j++) {
      const width = Math.floor(Math.sqrt(r * r - j * j))
      const fill = j < 2 - r ? cream : j < 0 ? c : mix(c, slate, 0.45)
      for (let i = -width; i <= width; i++) pixel(x + i, y + j, mix(get(x + i, y + j), fill, opacity))
    }
  }
  function railway() {
    // A vaulted station at dusk. The ruby engine is just pulling away.
    brickwork(0, 120, grape, [mauve, wood, '#67374e'])
    for (let x = 4; x < W; x += 100) {
      disk(x + 45, 55, 46, ink)
      disk(x + 45, 55, 43, steel)
      rect(x, 55, 91, 61, ink)
      for (let i = 0; i < 92; i++) {
        const a = 20 + Math.max(0, 35 - i)
        rect(x + 3, 55 + i, 85, 1, mix('#845880', honey, (i + 5) / a))
      }
      disk(x + 45, 56, 39, '#845880')
      for (let k = -3; k <= 3; k++) {
        line(
          x + 45,
          55,
          x + 45 + Math.round(39 * wave(k / 12)),
          55 - Math.round(39 * wave(0.25 + k / 12)),
          midnight,
        )
        rect(x + 44 + 13 * k, 55, 2, 61, midnight)
      }
      for (let j = 0; j < 3; j++) rect(x + 2, 53 + j * 22, 85, 3, midnight)
      bevel(x + 89, 42, 13, 78, steel, slate, midnight)
      bevel(x + 86, 32, 19, 12, wood, honey, grape)
    }
    strip(0, W, 9, grape, mauve)
    for (let x = 8; x < W; x += 39) {
      line(x, 0, x + 28, 12, ink)
      line(x + 28, 12, x + 39, 0, ink)
    }
    strip(11, W, 3, mauve, brick)
    for (const x of [76, 174, 263, 457]) lamp(x, 35, gold, 4)
    clock(201, 50, 19)
    floor(119, '#70404f', ink)
    for (let x = 0; x < W; x += 18) {
      poly(
        [
          [x, 120],
          [x + 7, 120],
          [x - 13, 144],
          [x - 24, 144],
        ],
        ink,
      )
      line(x, 122, x - 16, 141, clay)
    }
    for (const y of [120, 134]) strip(y, W, 5, midnight, honey)
    // Wooden passenger car. Gold mullions and step lights.
    for (const x of [-9, 116, 421]) {
      bevel(x, 66, 127, 43, brick, honey, wood)
      bevel(x - 2, 61, 127, 8, steel, frost, ink)
      for (let a = x + 6; a < x + 119; a += 16) {
        frame(a, 71, 12, 18, gold)
        rect(a + 1, 73, 4, 15, cream)
        rect(a + 1, 76, 10, 1, clay)
      }
      rect(x + 2, 94, 122, 2, gold)
      for (const a of [x + 15, x + 35, x + 95, x + 111]) disk(a, 111, 9, ink)
    }
    for (let j = 0; j < 16; j++) {
      const p = turn(2 * t + j / 16)
      puff(
        291 + Math.round(132 * p),
        45 - Math.round(30 * Math.sqrt(p) + 3 * wave(p * 2)),
        5 + Math.floor(10 * p),
        frost,
        Math.min(0.92, 8 * p, (1 - p) * 3),
      )
    }
    // Buffer beam, tender and cab.
    bevel(263, 97, 161, 14, ruby, gold, jam)
    poly(
      [
        [248, 118],
        [270, 96],
        [286, 96],
        [288, 118],
      ],
      ink,
    )
    poly(
      [
        [252, 117],
        [270, 99],
        [283, 99],
        [283, 117],
      ],
      ruby,
    )
    for (let x = 268; x <= 283; x += 5) line(x, 102, x - 11, 116, jam)
    bevel(370, 55, 43, 46, ruby, honey, jam)
    bevel(364, 50, 54, 9, steel, frost, midnight)
    rect(364, 57, 52, 1, gold)
    for (const x of [376, 392]) {
      frame(x, 62, 14, 23, gold)
      rect(x + 2, 64, 6, 19, cream)
      rect(x + 1, 70, 12, 2, brick)
      rect(x + 6, 63, 2, 20, wood)
    }
    bevel(381, 90, 22, 6, jam, gold, wood)
    // Boiler, chimney and the big set ruby in its brass mount.
    bevel(284, 46, 15, 27, midnight, slate, ink)
    bevel(279, 41, 25, 9, steel, frost, ink)
    rect(280, 47, 23, 2, gold)
    bevel(314, 57, 18, 17, brick, gold, wood)
    rect(316, 56, 14, 2, gold)
    bevel(277, 66, 96, 32, ruby, coral, jam)
    rect(283, 70, 85, 3, coral)
    rect(282, 90, 86, 4, jam)
    for (const x of [286, 308, 365]) bevel(x, 65, 6, 34, clay, gold, wood)
    bevel(270, 65, 14, 34, steel, slate, ink)
    disk(268, 78, 11, ink)
    disk(268, 78, 9, clay)
    disk(268, 78, 7, gold)
    disk(266, 77, 5, cream)
    haze(264, 78, 34, 23, gold, 0.45 + 0.08 * wave(4 * t))
    disk(339, 78, 22, ink)
    disk(339, 78, 20, gold)
    disk(339, 78, 18, wood)
    icon('Ruby', 323, 62, 32)
    spark(329, 68, 2 + Math.round(ease(3 * t) * 3), cream)
    for (const x of [295, 322, 349, 376, 402]) {
      disk(x, 107, 13, ink)
      disk(x, 107, 11, clay)
      disk(x, 107, 10, jam)
      for (let k = 0; k < 8; k++)
        line(
          x,
          107,
          x + Math.round(9 * wave(k / 8 - 2 * t)),
          107 + Math.round(9 * wave(k / 8 - 2 * t + 0.25)),
          ruby,
        )
      disk(x, 107, 5, ink)
      disk(x, 107, 3, slate)
      pixel(x - 1, 106, white)
    }
    const dx = Math.round(6 * wave(2 * t)),
      dy = Math.round(6 * wave(2 * t + 0.25))
    bevel(292 + dx, 105 + dy, 114, 5, slate, frost, steel)
    for (let k = 0; k < 5; k++) disk(295 + 27 * k + dx, 107 + dy, 2, cream)
    for (let j = 0; j < 10; j++) {
      const p = turn(j / 10 + t * 3)
      pixel(283 + Math.floor(145 * p), 119 - Math.floor(5 * wave(p * 0.5)), p > 0.52 ? honey : gold)
    }
  }

  function planter(x, y, size) {
    // Pot with stems in three shades, lit from a high window.
    rect(x - size, y - 3, 2 * size + 3, 4, ink)
    const h = size * 2
    for (let j = 0; j < 7; j++) {
      const side = j % 2 ? -1 : 1
      const u = x + side * (2 + Math.floor(size * (j % 4) * 0.37))
      const v = y - h - Math.round((1 + 0.6 * wave(j * 0.19)) * size)
      line(x, y - size, u, v, pine)
      poly(
        [
          [x, y - size],
          [u - 3, v + 4],
          [u + side * 4, v - 5],
          [u + 4, v + 4],
        ],
        j % 3 ? leaf : bark,
      )
      line(x, y - size, u + side * 3, v - 4, j % 3 ? mint : leaf)
    }
    bevel(x - size, y - size - 1, 2 * size, size + 2, brick, honey, wood)
    bevel(x - size - 2, y - size - 3, 2 * size + 4, 6, clay, gold, brick)
  }
  function bulbs(x, y, width, n, dip) {
    const v = (j) => y + Math.round(dip * wave((j / width) * 0.5))
    for (let j = 0; j < width; j++) rect(x + j, v(j), 1, 2, ink)
    for (let i = 0; i < n; i++) {
      const j = Math.round(((i + 0.5) * width) / n)
      rect(x + j - 1, v(j), 3, 5, ink)
      const c = mix(honey, cream, ease(t * 2 - i * 0.12))
      disk(x + j, v(j) + 5, 2, c)
      pixel(x + j, v(j) + 5, white)
      haze(x + j, v(j) + 5, 8, 8, c, 0.24)
    }
  }
  function parcel(x, y, w, h, tape = cream) {
    bevel(x, y - h, w, h, clay, gold, brick)
    rect(x + Math.floor(w * 0.31), y - h + 1, Math.floor(w * 0.2), h - 2, tape)
    rect(x + 1, y - h + 3, w - 2, 1, wood)
    rect(x + 1, y - h + 4, w - 2, 1, honey)
    rect(x + w - 9, y - 9, 7, 6, cream)
    rect(x + w - 8, y - 8, 5, 1, wood)
    rect(x + w - 8, y - 6, 3, 1, wood)
  }
  function market() {
    // Corner storefront with a striped canvas awning and shipping parcels.
    brickwork(0, 132, wood, [brick, '#894047', '#6f354b'])
    for (let x = -12; x < W; x += 78) {
      for (let y = 0; y < 115; y += 54) {
        bevel(x, y - 6, 60, 47, grape, honey, wood)
        for (let i = 0; i < 3; i++) frame(x + 5 + 17 * i, y - 3, 16, 39, i === 2 ? slate : steel)
        rect(x + 4, y + 9, 51, 2, midnight)
        rect(x + 4, y + 24, 51, 1, midnight)
      }
    }
    strip(118, W, 14, grape, mauve)
    floor(132, '#865a67', ink)
    for (let y = 133; y < 160; y += 8)
      for (let x = 0; x < 480; x += 39) frame(x + (y % 3) * 9, y, 39, 8, mix(grape, slate, (160 - y) / 63), grape)
    bevel(242, 17, 212, 116, bark, mint, pine)
    bevel(249, 26, 198, 94, wood, clay, grape)
    for (let x = 251; x < 447; x += 16) {
      rect(x, 53, 14, 66, clay)
      rect(x, 56, 13, 27, honey)
      rect(x, 57, 12, 15, gold)
      rect(x, 60, 9, 8, cream)
    }
    for (let x = 252; x < 443; x += 33) rect(x, 54, 3, 67, wood)
    for (let y = 77; y < 116; y += 20) {
      for (let x = 256; x < 430; x += 15) {
        const h = rnd(4, 13)
        bevel(x, y - h, 12, h, choose([mint, frost, coral, clay]), cream, wood)
      }
      rect(253, y, 190, 4, wood)
      rect(253, y, 188, 1, clay)
    }
    bevel(263, 50, 44, 80, leaf, mint, pine)
    frame(269, 59, 32, 53, pine)
    rect(271, 61, 28, 47, bark)
    for (let i = 0; i < 8; i++) line(271, 81 + i, 292, 61 + i, leaf)
    rect(284, 60, 2, 51, pine)
    rect(270, 78, 30, 2, pine)
    rect(270, 95, 30, 2, pine)
    bevel(297, 95, 6, 13, gold, cream, clay)
    // A small roll of alternating canvas stripes.
    for (let i = 0; i < 15; i++) {
      const x = 242 + i * 14,
        c = i % 2 ? cream : mint,
        shadow = i % 2 ? '#eaac66' : leaf
      poly(
        [
          [x + 8, 24],
          [x + 22, 24],
          [x + 14, 49],
          [x, 49],
        ],
        c,
      )
      poly(
        [
          [x + 1, 46],
          [x + 15, 46],
          [x + 14, 50],
          [x, 50],
        ],
        shadow,
      )
      rect(x, 49, 14, 8, shadow)
      disk(x + 7, 55, 6, shadow)
      rect(x + 1, 49, 12, 2, c)
      rect(x + 2, 54, 10, 2, c)
    }
    bevel(243, 18, 216, 7, leaf, mint, pine)
    for (const x of [227, 465]) lamp(x, 56, gold, 4)
    bulbs(207, 0, 266, 20, 11)
    planter(252, 131, 9)
    planter(446, 134, 11)
    // The lit storefront keeps the shop's bag readable behind the stacks.
    const y = 57 + Math.round(3 * wave(t * 2))
    haze(369, 86, 57, 49, gold, 0.43)
    icon('Shopify', 336, y, 64)
    for (const [x, v] of [
      [330, 73],
      [319, 89],
      [406, 69],
      [402, 104],
      [356, 51],
    ]) {
      spark(x, v, 1 + Math.floor(3.3 * ease(3 * t + x * 0.014)), cream)
    }
    parcel(293, 139, 35, 23)
    parcel(318, 139, 31, 21, mint)
    parcel(301, 116, 24, 17)
    parcel(403, 138, 31, 24)
    parcel(389, 143, 24, 16, gold)
  }

  function counter(y, c, light, deep) {
    floor(y, c, deep)
    strip(y, W, 5, c, light)
    strip(y + 21, W, 6, c, light)
    for (let x = 0; x < W; x += 43) {
      frame(x, y + 26, 42, 30, deep)
      rect(x + 1, y + 27, 39, 1, c)
      rect(x + 14, y + 30, 14, 1, light)
    }
  }
  function coffeeBar() {
    // A small neighbourhood coffee bar, newly open for business.
    brickwork(0, 127, '#492b40', [wood, '#753542', '#713442', '#593143'])
    for (let y = 28; y < 100; y += 31) {
      for (let x = 3; x < 297; x += 14) {
        const h = rnd(8, 22)
        bevel(x, y - h, 11, h, choose([brick, grape, slate, leaf, honey]), cream, wood)
        rect(x + 2, y - h + 3, 7, 3, gold)
      }
      strip(y, 305, 6, wood, clay)
    }
    for (const x of [42, 166, 270, 447]) lamp(x, 34, gold, 6)
    for (let j = 0; j < 3; j++) {
      const x = 307 + 33 * j
      line(x, 0, x, 23, ink)
      line(x + 1, 0, x + 1, 23, brick)
    }
    bevel(298, 18, 122, 51, grape, gold, wood)
    frame(302, 22, 114, 42, ink, coral)
    const neon = [
      ['01110', '10001', '10001', '10001', '10001', '10001', '01110'],
      ['11110', '10001', '10001', '11110', '10000', '10000', '10000'],
      ['11111', '10000', '10000', '11110', '10000', '10000', '11111'],
      ['10001', '11001', '11001', '10101', '10011', '10011', '10001'],
    ]
    for (let n = 0; n < 4; n++) {
      const c = mix(coral, pink, 0.45 + 0.38 * wave(2 * t - 0.09 * n))
      const x = 307 + 27 * n
      haze(x + 10, 44, 30, 31, coral, 0.24)
      neon[n].forEach((row, j) => {
        for (let i = 0; i < row.length; i++)
          if (row[i] === '1') {
            rect(x + i * 4, 29 + j * 4, 4, 4, c)
            rect(x + i * 4, 29 + j * 4, 3, 2, cream)
          }
      })
    }
    counter(112, brick, honey, wood)
    icon('CoffeeGrinder', 225, 67, 64)
    icon('EspressoMachine', 266, 63, 64)
    icon('CoffeeBag', 413, 85, 32)
    icon('Coffee', 323, 91, 32)
    icon('LatteArt', 356, 68, 64)
    planter(464, 121, 12)
    for (const x of [339, 380, 392]) {
      for (let j = 0; j < 19; j++) {
        const y = (x === 339 ? 93 : 81) - j
        const u = x + Math.round(2 * wave(t * 3 + j / 13 + x))
        pixel(u, y, mix(get(u, y), cream, 0.9 * (1 - j / 19)))
        pixel(u + 1, y, mix(get(u + 1, y), cream, 0.5 * (1 - j / 19)))
      }
    }
    for (const x of [342, 351, 423, 431, 438]) {
      disk(x, 127, 3, ink)
      disk(x, 126, 2, wood)
      line(x - 1, 125, x + 1, 127, clay)
    }
  }

  function clinic() {
    // The desk at Allison Health. Sunlight filters between the slats.
    rect(0, 0, W, H, bark)
    for (let x = 4; x < 480; x += 55) {
      frame(x, 3, 53, 108, leaf, pine)
      rect(x + 3, 10, 47, 95, '#77c5a5')
      for (let i = 0; i < 11; i++) {
        rect(x + 3, 10 + 9 * i, 47, 3, '#e7edb5')
        rect(x + 3, 13 + 9 * i, 47, 1, '#68ab94')
      }
      rect(x + 21, 10, 1, 95, '#ffeca4')
    }
    for (let x = 0; x < W; x += 73) bevel(x, 4, 9, 111, bark, leaf, pine)
    for (const x of [66, 189, 278, 440]) {
      rect(x, 0, 2, 27, pine)
      rect(x + 17, 0, 2, 27, pine)
      planter(x + 9, 35, 9)
      for (let i = 0; i < 14; i++) {
        const u = x + Math.round(2 * wave(i * 0.14)) + i
        const y = 34 + i * 3
        rect(u - 2, y, 5, 2, bark)
        rect(u + 1, y + 2, 4, 3, i % 2 ? leaf : mint)
      }
    }
    counter(111, slate, frost, steel)
    planter(213, 119, 20)
    planter(455, 117, 19)
    // Portable monitor, pulse and travelling ECG trace.
    bevel(301, 35, 114, 74, frost, white, slate)
    frame(306, 40, 95, 59, midnight)
    for (let i = 0; i < 12; i++) rect(308 + 8 * i, 41, 1, 57, '#2b3a54')
    for (let j = 0; j < 7; j++) rect(307, 42 + 8 * j, 93, 1, '#2b3a54')
    for (let i = 0; i < 3; i++) {
      disk(407, 48 + i * 15, 5, steel)
      disk(407, 48 + i * 15, 3, [cyan, mint, coral][i])
      pixel(406, 47 + i * 15, white)
    }
    rect(405, 87, 5, 9, bark)
    rect(406, 89, 3, 5, gold)
    for (const x of [310, 392]) bevel(x, 108, 16, 6, slate, frost, steel)
    const beat = turn(4 * t)
    const points = [
      [309, 74],
      [319, 74],
      [323, 69],
      [327, 74],
      [334, 74],
      [339, 82],
      [344, 48],
      [349, 91],
      [353, 74],
      [354, 74],
      [358, 67],
      [362, 74],
      [395, 74],
    ]
    for (let i = 1; i < points.length; i++) {
      const [x, y] = points[i - 1],
        [u, v] = points[i]
      for (let k = x; k < u; k++) {
        const q = turn(beat - (k - 309) / 86)
        const c = mix('#448372', mint, 1 - q)
        const b = Math.round(y + ((v - y) * (k - x)) / (u - x)),
          e = Math.round(y + ((v - y) * (k - x + 1)) / (u - x))
        line(k, b, k, e + 1, c)
        line(k + 1, b, k + 1, e, c)
        if (q < 0.018) spark(k, b, 3, cream)
      }
    }
    // Stethoscope and tubing.
    const path = [
      [262, 61],
      [258, 58],
      [248, 65],
      [248, 83],
      [255, 91],
      [275, 91],
      [284, 82],
      [284, 65],
      [277, 58],
      [273, 61],
    ]
    function tube(pts, c, radius) {
      for (let i = 1; i < pts.length; i++) {
        const [x, y] = pts[i - 1],
          [u, v] = pts[i]
        const length = Math.max(Math.abs(u - x), Math.abs(v - y))
        for (let a = 0; a <= length; a++)
          disk(Math.round(x + ((u - x) * a) / length), Math.round(y + ((v - y) * a) / length), radius, c)
      }
    }
    const tail = [
      [266, 91],
      [266, 113],
      [274, 121],
      [306, 121],
      [314, 113],
      [314, 107],
      [307, 102],
      [296, 104],
    ]
    for (const [c, r] of [
      [ink, 4],
      [bark, 3],
      [cyan, 1],
    ])
      tube(tail, c, r)
    for (const [c, r] of [
      [ink, 4],
      [steel, 3],
      [frost, 1],
    ])
      tube(path, c, r)
    for (const x of [261, 274]) disk(x, 61, 4, ink)
    disk(296, 104, 9, ink)
    disk(296, 104, 7, frost)
    disk(296, 104, 5, slate)
    disk(296, 104, 3, cream)
    // The AH tile lifts as the scan crosses beneath it. Keep the light behind the lettering.
    const pulse = ease(beat - 0.28)
    const top = 42 - Math.round(2 * pulse)
    haze(377, top + 16, 29, 26, cyan, 0.46 * pulse ** 3)
    icon('AllisonHealth', 361, top, 32)
    for (const x of [335, 341, 347]) rect(x, 103, 4, 2, mint)
    bevel(375, 112, 28, 17, cream, white, slate)
    rect(385, 114, 7, 13, coral)
    rect(381, 117, 15, 7, coral)
    for (const x of [411, 425]) {
      bevel(x, 105, 12, 20, cream, white, slate)
      bevel(x - 1, 102, 14, 8, bark, cyan, pine)
      rect(x + 2, 114, 8, 5, coral)
    }
  }

  function club() {
    // Members arriving at a check-in desk. The scanner traces each badge.
    rect(0, 0, W, H, grape)
    for (let x = 4; x < W; x += 61) {
      bevel(x, 0, 60, 114, mauve, violet, grape)
      for (let i = 0; i < 7; i++) rect(x + 4 + 8 * i, 5, 1, 104, '#744a68')
      rect(x + 5, 15, 50, 5, wood)
    }
    strip(11, W, 6, wood, clay)
    bulbs(156, 11, 326, 21, 24)
    lamp(233, 56, gold, 5)
    lamp(457, 56, gold, 5)
    // Photo wall and pennants.
    for (let x = 20; x < 223; x += 60) {
      bevel(x, 29, 42, 52, wood, gold, ink)
      rect(x + 5, 34, 32, 42, cream)
      rect(x + 7, 36, 28, 33, steel)
      disk(x + 20, 47, 7, frost)
      disk(x + 20, 64, 10, frost)
      rect(x + 6, 68, 30, 7, cream)
    }
    for (let i = 0; i < 8; i++) {
      const x = 276 + i * 20
      const y = 43 - Math.round(Math.pow((i - 3.5) / 3.5, 2) * 7)
      poly(
        [
          [x, y],
          [x + 17, y],
          [x + 9, y + 15],
        ],
        [coral, gold, cyan, mint][i % 4],
      )
      rect(x, y, 17, 1, cream)
    }
    floor(125, '#716087', grape)
    counter(104, clay, gold, wood)
    planter(204, 118, 17)
    planter(454, 121, 11)
    // The brass service bell and visitor sticker dispenser.
    disk(246, 109, 13, wood)
    disk(246, 108, 11, gold)
    disk(242, 104, 3, cream)
    disk(246, 95, 3, ink)
    bevel(231, 111, 31, 8, steel, frost, ink)
    bevel(395, 78, 42, 40, steel, frost, midnight)
    frame(398, 81, 36, 23, pine)
    tick(416, 92, mint)
    rect(401, 108, 28, 5, ink)
    rect(402, 109, 26, 1, cyan)
    rect(407, 110, 14, 10, cream)
    for (let i = 0; i < 5; i++) rect(408 + i * 2, 113, 1, 4, ink)
    icon('Membase', 398, 47, 32)
    const q = Math.round(3 * wave(2 * t))
    // Lanyard and two cards.
    for (const a of [-1, 1]) {
      for (let j = -4; j <= 4; j++)
        line(331 + 29 * a + j, -1, 331 + a * 3 + j, 63 + q, Math.abs(j) === 4 ? ink : j === -3 ? pink : coral)
    }
    bevel(270, 62 - q, 73, 50, honey, gold, wood)
    frame(275, 67 - q, 63, 40, wood)
    bevel(284, 56 + q, 102, 64, frost, cream, slate)
    frame(287, 59 + q, 96, 58, cream)
    rect(288, 60 + q, 94, 12, steel)
    rect(291, 64 + q, 28, 3, cyan)
    rect(364, 64 + q, 14, 3, gold)
    bevel(323, 49 + q, 18, 15, slate, frost, midnight)
    rect(327, 53 + q, 10, 4, ink)
    frame(292, 75 + q, 31, 35, cyan, bark)
    disk(307, 88 + q, 11, ink)
    rect(296, 87 + q, 23, 21, ink)
    rect(300, 84 + q, 15, 14, honey)
    rect(299, 82 + q, 11, 5, ink)
    rect(299, 84 + q, 6, 5, ink)
    rect(313, 84 + q, 4, 4, ink)
    rect(301, 80 + q, 7, 1, slate)
    for (const x of [303, 311]) rect(x, 90 + q, 2, turn(t * 2 + 0.23) < 0.048 ? 1 : 3, ink)
    rect(306, 95 + q, 4, 1, wood)
    pixel(305, 94 + q, wood)
    pixel(310, 94 + q, wood)
    rect(305, 98 + q, 5, 5, clay)
    poly(
      [
        [294, 108 + q],
        [298, 101 + q],
        [304, 100 + q],
        [307, 104 + q],
        [311, 100 + q],
        [317, 101 + q],
        [321, 108 + q],
      ],
      coral,
    )
    for (let i = 0; i < 3; i++) rect(327, 77 + 6 * i + q, [47, 38, 43][i], 3, i ? slate : steel)
    for (let i = 0; i < 22; i++) rect(327 + i * 2, 97 + q, rnd(1, 2), 12, ink)
    disk(379, 109 + q, 16, ink)
    disk(379, 109 + q, 14, mint)
    tick(379, 109 + q, pine)
    const u = turn(2 * t)
    const y = 60 + q + Math.round(u * 53)
    for (let i = 288; i < 381; i++) pixel(i, y, mix(get(i, y), cyan, Math.min(1, 8 * u, 8 - 8 * u)))
    spark(373, 101 + q, 2 + Math.round(3 * ease(2 * t)), cream)
  }

  function stars(count, tint) {
    for (let j = 0; j < count; j++) {
      const x = rnd(0, W - 1),
        y = rnd(1, 145)
      const c = mix(steel, tint, 0.6 + 0.38 * wave(t * ((j % 2) + 1) + x * 0.035 + y * 0.034))
      if (j % 15 === 0) spark(x, y, 2, c)
      else pixel(x, y, c)
    }
  }
  function server(x, y, w, light = cyan) {
    bevel(x, y, w, 16, steel, frost, midnight)
    frame(x + 3, y + 4, w - 6, 8, ink, midnight)
    for (let j = 0; j < 5; j++) rect(x + 6 + j * 4, y + 5, 2, 5, slate)
    for (let j = 0; j < 3; j++) {
      const on = wave(j * 0.3 + x * 0.014 + y * 0.03 + 5 * t) > -0.32
      rect(x + w - 22 + j * 6, y + 6, 4, 4, on ? (j === 2 ? mint : light) : steel)
    }
  }
  function cloudDepot() {
    // Floating droplets over a blue datacentre. Lines carry packets to the racks.
    for (let y = 0; y < H; y++) rect(0, y, W, 1, mix('#0d102c', '#2c4179', Math.floor(y / 5) / 32))
    for (let x = 0; x < W; x += 26) {
      line(x, 0, x, 143, '#33345b')
      for (let y = 5; y < 119; y += 23) rect(x, y, 24, 1, '#263260')
    }
    haze(347, 67, 119, 85, '#347de2', 0.45)
    stars(146, ice)
    for (let x = 0; x < W; x += 21) {
      const y = rnd(79, 136)
      rect(x, y, 22, 145 - y, midnight)
      rect(x, y, 21, 1, slate)
      for (let u = 2; u < 20; u += 4)
        for (let v = y + 4; v < 140; v += 6) {
          rect(x + u, v, 2, 2, rnd(0, 4) === 0 ? '#70a8ce' : steel)
        }
    }
    floor(138, '#475c9e', midnight)
    for (const dir of [-1, 1]) {
      const x = 347 + dir * 75
      const y = 37 + Math.round(3 * wave(t * 2 + dir * 0.25))
      // Thick stepped cloud contour.
      for (const [i, c] of [
        [0, midnight],
        [2, frost],
        [4, steel],
      ]) {
        for (const [dx, dy, r] of [
          [-20, 1, 12],
          [-8, -7, 15],
          [9, -3, 12],
          [19, 3, 10],
        ])
          disk(x + dx, y + dy, r - i, c)
        rect(x - 20, y, 39, 14 - i, c)
      }
      line(x - 20, y + 11, x + 18, y + 11, ice)
      spark(x - 7, y - 12, 3, ice)
      for (let n = -1; n <= 1; n++) {
        const u = x + n * 10
        rect(u - 1, y + 13, 3, 80 - y, midnight)
        rect(u, y + 13, 1, 79 - y, '#4385c5')
        const z = Math.round((83 - y) * turn(3 * t + n * 0.31 + dir * 0.13))
        rect(u, y + 13 + z, 1, 6, ice)
        pixel(u + 1, y + 16 + z, cyan)
      }
      bevel(x - 29, 83, 58, 53, midnight, steel, ink)
      for (let j = 0; j < 3; j++) server(x - 26, 86 + 15 * j, 52)
    }
    const v = Math.round(3 * wave(2 * t))
    function drop(x, y, r) {
      const blue = '#2874da'
      for (const [i, c] of [
        [0, ink],
        [2, cyan],
        [4, blue],
      ]) {
        disk(x, y, r - i, c)
        poly(
          [
            [x - r + i + 1, y - Math.floor(r * 0.29)],
            [x, y - 2 * r + 2 * i],
            [x + r - i - 1, y - Math.floor(r * 0.29)],
          ],
          c,
        )
      }
      disk(x - Math.round(0.45 * r), y - Math.round(0.27 * r), Math.max(1, Math.round(r * 0.15)), ice)
    }
    for (const [x, y] of [
      [222, 64],
      [462, 55],
      [304, 54],
      [393, 66],
    ])
      drop(x, y - v, 7)
    for (let j = 0; j < 7; j++) {
      const u = turn(2 * t + j * 0.14)
      const z = 100 + Math.floor(27 * u)
      const w = 10 + Math.floor(14 * u)
      const c = mix(steel, cyan, 1 - u)
      line(347 - w, z, 347 + w, z, c)
      line(347 - w - 3, z + 1, 348 - w, z + 1, c)
    }
    drop(347, 72 + v, 32)
    disk(349, 73 + v, 18, '#163877')
    disk(349, 73 + v, 17, ice)
    icon('DigitalOcean', 333, 57 + v, 32)
    spark(332, 49 + v, 3 + Math.round(3 * ease(2 * t)), white)
    // Octagonal receiving pad.
    poly(
      [
        [317, 121],
        [379, 121],
        [395, 131],
        [395, 141],
        [300, 141],
        [300, 131],
      ],
      ink,
    )
    poly(
      [
        [319, 123],
        [377, 123],
        [391, 131],
        [304, 131],
      ],
      slate,
    )
    rect(306, 132, 84, 3, cyan)
    rect(317, 130, 62, 2, ice)
    rect(317, 137, 62, 2, steel)
    for (let j = 0; j < 11; j++) rect(321 + 5 * j, 137, 3, 2, mix(steel, cyan, ease(3 * t - j * 0.09)))
  }

  function hatch() {
    // A deployment rocket firing up over an open shipping crate.
    for (let y = 0; y < H; y++) rect(0, y, W, 1, mix('#201734', '#7a3562', Math.floor(y / 4) / 40))
    haze(352, 106, 132, 114, honey, 0.43)
    stars(247, pink)
    for (let x = -10; x < W; x += 52) {
      const height = rnd(16, 47)
      const y = 133 - height
      rect(x, y, 53, height, grape)
      for (let i = 2; i < 49; i += 7) rect(x + i, y + 3, 4, 4, choose([brick, mauve, clay]))
    }
    for (const x of [11, 156, 247, 428]) {
      rect(x + 6, 17, 2, 115, ink)
      rect(x + 18, 33, 2, 105, ink)
      rect(x, 38, 26, 100, midnight)
      for (let y = 38; y < 128; y += 14) {
        line(x + 2, y, x + 23, y + 13, slate)
        line(x + 23, y, x + 2, y + 13, steel)
        rect(x - 2, y, 30, 2, grape)
      }
      rect(x + 1, 37, 2, 100, mauve)
      rect(x + 22, 37, 2, 100, brick)
      disk(x + 7, 17, 3, coral)
      spark(x + 7, 17, 2 + Math.round(3 * ease(t * 4)), cream)
      stripes(x - 1, 33, 28, 5)
    }
    floor(132, steel, ink)
    // Service modules on either side of the unpacked central server.
    for (const x of [237, 407]) {
      bevel(x, 92, 57, 47, steel, slate, midnight)
      for (let j = 0; j < 2; j++) server(x + 2, 95 + j * 16, 53, gold)
      stripes(x + 3, 129, 51, 6)
      parcel(x + 8, 92, 38, 26)
    }
    const u = 350,
      v = Math.round(3 * wave(t * 2))
    for (const side of [-1, 1]) {
      poly(
        [
          [u + side * 32, 107],
          [u + side * 44, 86],
          [u + side * 72, 73],
          [u + side * 65, 96],
        ],
        wood,
      )
      line(u + side * 44, 86, u + side * 72, 73, gold)
      line(u + side * 47, 88, u + side * 71, 78, clay)
      for (let j = 0; j < 12; j++) {
        const q = turn(t * 2 + j / 12)
        const x = u + side * Math.floor(9 + 55 * q)
        const y = 106 - Math.round(8 * wave(q * 0.5) + 3 * wave(q * 2))
        puff(x, y, 8 + Math.floor(8 * q), pink, Math.min(0.94, 8 * q, 6 - 6 * q))
      }
    }
    const tail = 106 + Math.round(5 * wave(t * 8))
    for (const [dx, offset, c] of [
      [14, 7, coral],
      [11, 3, gold],
      [7, 0, cream],
    ]) {
      poly(
        [
          [u - dx, 70 + v],
          [u + dx, 70 + v],
          [u + dx - 3, 89 + v],
          [u, tail + offset],
          [u - dx + 3, 89 + v],
        ],
        c,
      )
    }
    for (let j = 0; j < 21; j++) {
      const q = turn(4 * t + j * 0.618)
      const x = u + (j % 2 ? 1 : -1) * Math.round(q * (12 + 2 * (j % 4)))
      rect(x, 75 + v + Math.round(27 * q), 1, 3, j % 3 ? honey : cream)
    }
    for (const side of [-1, 1]) {
      poly(
        [
          [u + side * 12, 39 + v],
          [u + side * 31, 61 + v],
          [u + side * 31, 78 + v],
          [u + side * 11, 66 + v],
        ],
        ink,
      )
      poly(
        [
          [u + side * 16, 46 + v],
          [u + side * 29, 62 + v],
          [u + side * 29, 74 + v],
          [u + side * 16, 64 + v],
        ],
        ruby,
      )
      line(u + side * 17, 49 + v, u + side * 29, 62 + v, coral)
    }
    bevel(337, 68 + v, 27, 10, steel, frost, ink)
    for (let i = 0; i < 5; i++) rect(340 + i * 5, 72 + v, 3, 6, ink)
    poly(
      [
        [350, 9 + v],
        [363, 25 + v],
        [369, 40 + v],
        [366, 69 + v],
        [334, 69 + v],
        [331, 40 + v],
        [337, 25 + v],
      ],
      ink,
    )
    poly(
      [
        [350, 12 + v],
        [361, 26 + v],
        [367, 40 + v],
        [364, 68 + v],
        [336, 68 + v],
        [333, 40 + v],
        [339, 26 + v],
      ],
      slate,
    )
    poly(
      [
        [350, 12 + v],
        [357, 27 + v],
        [361, 40 + v],
        [356, 68 + v],
        [336, 68 + v],
        [333, 40 + v],
        [339, 26 + v],
      ],
      cream,
    )
    poly(
      [
        [350, 12 + v],
        [362, 28 + v],
        [338, 28 + v],
      ],
      ruby,
    )
    line(350, 13 + v, 340, 27 + v, coral)
    rect(336, 61 + v, 29, 5, ruby)
    rect(336, 61 + v, 20, 2, coral)
    disk(350, 44 + v, 12, ink)
    disk(350, 44 + v, 10, steel)
    disk(350, 44 + v, 8, cyan)
    disk(347, 41 + v, 3, white)
    haze(350, 88, 38, 27, gold, 0.3 + 0.11 * wave(t * 8))
    bevel(304, 105, 92, 39, clay, gold, wood)
    for (let j = 0; j < 5; j++) rect(307, 111 + j * 6, 85, 1, brick)
    for (const x of [308, 381]) bevel(x, 102, 10, 43, brick, honey, wood)
    for (const x of [311, 384]) for (const y of [108, 137]) disk(x, y, 2, ink)
    bevel(329, 104, 42, 38, grape, gold, wood)
    icon('Hatchbox', 334, 107, 32)
    spark(371, 104, 2 + Math.round(ease(t * 2) * 3), cream)
  }

  switch (kind) {
    case 'hatch':
      hatch()
      break
    case 'lighthouse':
      cloudDepot()
      break
    case 'library':
      club()
      break
    case 'clinic':
      clinic()
      break
    case 'launch':
      coffeeBar()
      break
    case 'market':
      market()
      break
    case 'rails':
      railway()
      break
    case 'factory':
      conveyor()
      break
  }
  // Preserve the left side as a quiet title zone, even without website CSS.
  const shade = new Map()
  for (let x = 0; x < W; x++) {
    const q = Math.round(20 * Math.max(0, Math.min(1, (288 - x) / 148)))
    if (!q) break
    for (let y = 0; y < H; y++) {
      const c = get(x, y),
        key = c + q
      if (!shade.has(key)) shade.set(key, mix(c, ink, q * 0.042))
      pixel(x, y, shade.get(key))
    }
  }
}
