// A tavern, a chess study, a card table, an orbital mining outpost and a kitchen.
// New drawings on the same integer grid. No game artwork or game assets are used.
import { mix, W, H } from './grid.mjs'

const ink = '#1B1524',
  plum = '#311E39',
  grape = '#513152',
  bark = '#582638'
const teak = '#87423F',
  clay = '#BB5949',
  orange = '#FC9867',
  gold = '#FFD866'
const ivory = '#FFF7D9',
  white = '#FFFCF6',
  cherry = '#BA2B53',
  coral = '#FF6188'
const indigo = '#231F46',
  night = '#35335B',
  slate = '#5F6090',
  blue = '#7164BC'
const steel = '#9395B9',
  lilac = '#AB9DF2',
  cyan = '#78DCE8',
  ice = '#D5FFFF'
const pine = '#15343A',
  darkGreen = '#18534F',
  green = '#30836A',
  spring = '#A9DC76'
const tau = 2 * Math.PI
const turn = (t) => t - Math.floor(t)
const wave = (t) => Math.sin(t * tau)
const ease = (t) => 0.5 - 0.5 * Math.cos(t * tau)
const integer = Math.round

export function pastimes(g, kind, t) {
  const { rect, line, pixel, poly, disk, icon, rnd, get, choose } = g
  t = turn(t)
  function frame(x, y, w, h, fill, border = ink) {
    rect(x, y, w, h, border)
    rect(x + 1, y + 1, w - 2, h - 2, fill)
  }
  function bevel(x, y, w, h, fill, light, shadow) {
    frame(x, y, w, h, fill)
    rect(x + 1, y + 1, w - 3, 1, light)
    rect(x + 1, y + 1, 1, h - 3, light)
    rect(x + w - 3, y + 2, 2, h - 3, shadow)
    rect(x + 2, y + h - 3, w - 3, 2, shadow)
  }
  function oval(x, y, rx, ry, c) {
    for (let i = -ry; i <= ry; i++) {
      const span = Math.floor(rx * Math.sqrt(1 - (i / ry) ** 2))
      rect(x - span, y + i, span * 2 + 1, 1, c)
    }
  }
  function sparkle(x, y, r, c) {
    line(x - r, y, x + r, y, c)
    line(x, y - r - 1, x, y + r + 1, c)
    if (r > 3) rect(x - 1, y - 1, 3, 3, c)
    pixel(x, y, white)
  }
  function glow(x, y, rx, ry, c, strength) {
    for (let j = -ry; j <= ry; j++) {
      const w = Math.floor(rx * Math.sqrt(1 - (j / ry) ** 2))
      for (let i = -w; i <= w; i++) {
        const k = integer((1 - Math.hypot(i / rx, j / ry)) * 15) / 15
        if (k > 0) pixel(x + i, y + j, mix(get(x + i, y + j), c, k * strength))
      }
    }
  }
  function timber(y, light, base, shadow) {
    rect(0, y, W, H - y, shadow)
    for (let v = y; v < H; v += 10) {
      rect(0, v, W, 9, base)
      rect(0, v, W, 1, light)
      for (let i = 0; i < 54; i++)
        rect(rnd(0, W - 1), v + rnd(1, 8), rnd(3, 22), 1, mix(base, i % 5 ? shadow : light, 0.52))
    }
  }
  function flame(x, y, w, h, flicker) {
    const p = wave(t * 6 + flicker),
      u = integer(p * w * 0.36),
      top = y - h + integer(0.16 * h * wave(7 * t + flicker))
    poly(
      [
        [x - w, y],
        [x - w, top + integer(0.44 * h)],
        [x - 4, top + integer(0.54 * h)],
        [x + u, top],
        [x + w, y - 4],
        [x + w - 3, y],
      ],
      clay,
    )
    poly(
      [
        [x - w + 2, y],
        [x + u, top + 5],
        [x + 2, y - integer(0.41 * h)],
        [x + w - 1, y - 9],
        [x + w - 4, y],
      ],
      orange,
    )
    poly(
      [
        [x - w + 3, y],
        [x + 2, y - integer(h * 0.56)],
        [x + w - 3, y],
      ],
      gold,
    )
    poly(
      [
        [x - 3, y],
        [x - u, y - 9],
        [x + 2, y],
      ],
      ivory,
    )
  }
  function brassLamp(x, y) {
    rect(x - 1, 0, 3, y, ink)
    rect(x, 0, 1, y, clay)
    bevel(x - 11, y, 23, 24, orange, gold, clay)
    rect(x - 8, y + 2, 17, 19, gold)
    rect(x - 4, y + 3, 8, 16, ivory)
    for (const dx of [-6, 6]) rect(x + dx, y, 2, 24, teak)
    poly(
      [
        [x - 16, y],
        [x - 6, y - 8],
        [x + 6, y - 8],
        [x + 16, y],
      ],
      ink,
    )
    poly(
      [
        [x - 13, y - 1],
        [x - 5, y - 7],
        [x + 5, y - 7],
        [x + 12, y - 1],
      ],
      teak,
    )
    line(x - 11, y - 2, x - 5, y - 7, orange)
    bevel(x - 13, y + 21, 27, 6, bark, orange, ink)
    glow(x, y + 10, 33, 39, gold, 0.29 + 0.055 * wave(4 * t + x))
  }
  function tavern() {
    // Tile hearth and the glowing upper tips of the fire are visible between cards.
    rect(0, 0, W, H, bark)
    for (let x = 0; x < W; x += 14) {
      rect(x, 0, 13, 117, choose([teak, '#6c3242', '#763440']))
      rect(x + 1, 0, 1, 117, '#994344')
    }
    for (let x = 0; x < 216; x += 57) {
      bevel(x, 0, 56, 115, plum, orange, bark)
      for (let y = 30; y < 101; y += 34) {
        for (let j = 0; j < 4; j++) {
          const u = x + j * 12 + 6,
            h = rnd(9, 19)
          frame(u + 2, y - h - 6, 6, 10, clay)
          bevel(u, y - h, 10, h, choose([grape, darkGreen, clay, night]), ivory, ink)
          rect(u + 2, y - h + 4, 5, 4, gold)
        }
        bevel(x, y, 56, 6, teak, orange, bark)
      }
    }
    for (let y = -5; y < 118; y += 11) {
      for (let x = 215 + (y % 2 === 0 ? 0 : 10); x < 421; x += 21)
        bevel(x, y, 21, 11, choose([grape, teak, bark]), clay, plum)
    }
    // The fire.
    disk(270, 81, 47, ink)
    rect(224, 81, 94, 36, ink)
    for (let i = 0; i < 16; i++) {
      const block = (j, r) => [270 + integer(r * wave(j / 32 + 0.75)), 81 - integer(r * wave(j / 32))]
      poly([block(i, 51), block(i + 0.94, 51), block(i + 0.94, 41), block(i, 41)], i % 3 ? teak : clay)
      line(...block(i, 41), ...block(i + 0.94, 41), orange)
    }
    for (let i = 0; i < 8; i++) flame(241 + i * 8, 109, 9, 42 + integer(9 * wave(i * 0.27)), i * 0.24)
    glow(270, 78, 83, 55, orange, 0.24 + 0.05 * wave(t * 7))
    bevel(213, 12, 224, 13, teak, orange, bark)
    for (const x of [201, 452]) brassLamp(x, 32)
    timber(109, clay, teak, bark)
    for (let i = 0; i < 4; i++) bevel(259, 131 - i * 3, 44, 5, grape, orange, ink)
    bevel(259, 117, 44, 9, blue, lilac, indigo)
    rect(272, 120, 19, 2, gold)
    icon('BeerMug', 416, 87, 64)
    icon('Lantern', 205, 96, 32)
    // Three independent talismans on embossed cards. The hero card floats highest.
    function card(x, y, color, face) {
      const w = face === 1 ? 26 : 22,
        h = face === 1 ? 37 : 32
      oval(x, 139, w - 1, 3, bark)
      bevel(x - w, y - h, w * 2 + 1, h * 2 + 1, teak, gold, bark)
      frame(x - w + 3, y - h + 3, w * 2 - 5, h * 2 - 5, ink, orange)
      frame(x - w + 5, y - h + 5, w * 2 - 9, h * 2 - 9, mix(color, ink, 0.63), color)
      for (const dx of [-1, 1])
        for (const dy of [-1, 1]) {
          const u = x + dx * (w - 5),
            v = y + dy * (h - 5)
          disk(u, v, 3, bark)
          disk(u, v, 2, gold)
          pixel(u - 1, v - 1, white)
        }
      for (let j = 0; j < 12; j++) {
        const a = j / 12
        pixel(x + integer((w - 7) * wave(a)), y + integer((h - 7) * wave(a + 0.25)), ivory)
      }
      if (face === 0) {
        disk(x, y, 13, ink)
        disk(x - 1, y - 1, 12, lilac)
        disk(x + 4, y - 5, 10, indigo)
        sparkle(x + 6, y - 6, 3, gold)
      } else if (face === 1) {
        disk(x, y, 18, ink)
        disk(x, y, 17, cyan)
        disk(x, y, 15, darkGreen)
        for (let j = 0; j < 8; j++) {
          const a = j / 8,
            r = j % 2 ? 10 : 20
          poly(
            [
              [x + integer(r * wave(a)), y + integer(r * wave(0.25 + a))],
              [x + integer(5 * wave(a - 0.07)), y + integer(5 * wave(0.18 + a))],
              [x + integer(5 * wave(a + 0.07)), y + integer(5 * wave(0.32 + a))],
            ],
            j % 2 ? cyan : ivory,
          )
        }
        disk(x, y, 6, ink)
        disk(x, y, 4, gold)
        sparkle(x, y, 3, ivory)
      } else {
        disk(x, y + 4, 12, cherry)
        flame(x, y + 10, 10, 26, 0.45)
      }
      sparkle(x - 12, y - h + 4, 2 + integer(2 * ease(3 * t + x * 0.01)), ivory)
    }
    card(311, 86 + integer(3 * wave(t * 2 + 0.34)), lilac, 0)
    card(407, 84 + integer(3 * wave(t * 2 + 0.59)), coral, 2)
    card(359, 73 + integer(4 * wave(t * 2)), cyan, 1)
    for (let j = 0; j < 23; j++) {
      const p = turn(2 * t + j * 0.617)
      const x = integer(359 + 72 * wave(j * 0.194) + 5 * wave(p)),
        y = integer(126 - 99 * p)
      const c = mix(get(x, y), gold, Math.min(1, 6 * p, 6 - 6 * p))
      if (j % 5 === 0 && p > 0.14 && p < 0.86) sparkle(x, y, integer(2 * ease(p)), c)
      else pixel(x, y, c)
    }
  }

  function chessStudy() {
    // Brass dial clock against damask wallpaper.
    rect(0, 0, W, H, indigo)
    for (let x = -6; x < W + 15; x += 26) {
      for (let y = -2; y < 104; y += 30) {
        const c = night
        line(x - 13, y, x, y + 15, c)
        line(x + 13, y, x, y + 15, c)
        line(x - 13, y, x, y - 15, c)
        line(x + 13, y, x, y - 15, c)
        rect(x - 1, y - 4, 3, 9, c)
        rect(x - 3, y - 1, 7, 3, c)
      }
    }
    for (const x of [20, 119, 202, 446]) {
      bevel(x, 0, 15, 102, bark, teak, plum)
      bevel(x - 4, 58, 23, 14, teak, orange, bark)
    }
    for (const x of [74, 171, 428]) brassLamp(x, 19)
    glow(334, 70, 127, 83, orange, 0.36)
    timber(83, teak, '#6b3540', bark)
    bevel(229, 24, 98, 56, teak, orange, bark)
    bevel(225, 78, 106, 6, bark, orange, plum)
    for (const x of [254, 301]) {
      const p = x === 254
      bevel(x - 9, p ? 18 : 14, 19, 10, clay, gold, bark)
      disk(x, 51, 22, ink)
      disk(x, 51, 20, orange)
      disk(x, 51, 19, bark)
      disk(x, 51, 17, ivory)
      for (let i = 0; i < 12; i++) {
        const a = i / 12,
          u = x + integer(14 * wave(a)),
          v = 51 + integer(14 * wave(a + 0.25))
        rect(u, v, i % 3 ? 1 : 2, i % 3 ? 1 : 2, teak)
      }
      line(x, 51, x + (p ? 5 : -6), 45, ink)
      line(x, 51, x + (p ? 1 : -2), 62, ink)
      const a = p ? 0.31 : t + 0.34
      line(x, 51, x + integer(13 * wave(a)), 51 - integer(13 * wave(a + 0.25)), cherry)
      disk(x, 51, 2, teak)
    }
    // Perspective along eight files and eight ranks.
    bevel(195, 143, 281, 10, bark, orange, ink)
    poly(
      [
        [233, 80],
        [436, 80],
        [476, 144],
        [195, 144],
      ],
      ink,
    )
    poly(
      [
        [235, 81],
        [434, 81],
        [473, 142],
        [198, 142],
      ],
      clay,
    )
    function corner(i, j) {
      return [335 + integer((i - 4) * (23 + 1.2 * j)), 84 + integer(j * 5 + j * j * 0.22)]
    }
    for (let j = 0; j < 8; j++)
      for (let i = 0; i < 8; i++) {
        const fill = (i + j) % 2 ? teak : '#f6bc85'
        const square = [corner(i, j), corner(i + 1, j), corner(i + 1, j + 1), corner(i, j + 1)]
        poly(square, fill)
        if (i === 3 && j === 4) poly(square, mix(fill, gold, 0.6 + 0.38 * wave(2 * t)))
      }
    // Carved ebony men have a narrow lilac rim on the lit side.
    function darkPiece(x, y, type) {
      oval(x + 2, y, 18, 3, bark)
      const body = [
        [x - 17, y - 1],
        [x - 15, y - 8],
        [x - 9, y - 10],
        [x - 5, y - 29],
        [x + 5, y - 29],
        [x + 10, y - 10],
        [x + 16, y - 8],
        [x + 17, y - 1],
      ]
      poly(body, ink)
      poly(
        [
          [x - 13, y - 8],
          [x - 7, y - 10],
          [x - 3, y - 28],
          [x + 3, y - 28],
          [x + 6, y - 11],
          [x + 10, y - 8],
        ],
        night,
      )
      line(x - 4, y - 26, x - 8, y - 11, lilac)
      bevel(x - 16, y - 7, 33, 6, night, steel, ink)
      bevel(x - 10, y - 31, 21, 6, night, lilac, ink)
      if (type === 'rook') {
        bevel(x - 13, y - 46, 27, 16, night, steel, ink)
        for (const d of [-10, 0, 10]) bevel(x + d - 3, y - 51, 7, 10, night, lilac, ink)
        rect(x - 11, y - 37, 23, 1, slate)
        rect(x - 2, y - 41, 4, 9, ink)
      } else {
        disk(x, y - 41, 14, ink)
        disk(x - 1, y - 42, 12, night)
        disk(x + 4, y - 39, 8, indigo)
        rect(x - 8, y - 49, 3, 5, steel)
        rect(x - 5, y - 51, 3, 3, lilac)
        bevel(x - 3, y - 68, 7, 17, steel, ivory, night)
        bevel(x - 8, y - 63, 17, 7, slate, ivory, night)
      }
    }
    darkPiece(374, 97, 'king')
    darkPiece(413, 111, 'rook')
    oval(318, 121, 36, 4, bark)
    icon('ChessKnight', 270, 34, 96)
    for (const x of [251, 366]) {
      oval(x, 131, 14, 3, bark)
      icon('ChessPawn', x - 16, 102, 32)
    }
    const p = turn(2 * t)
    if (p < 0.42) sparkle(307 + integer(22 * p), 47 - integer(6 * p), integer(4 * wave(p / 0.84)), ivory)
    if (p > 0.52) sparkle(410, 62, integer(3 * wave((p - 0.52) / 0.96)), gold)
  }

  function pokerNight() {
    // Deep marine felt, a stitched rail and a pair of aces under the table light.
    rect(0, 0, W, H, grape)
    for (let j = 0; j < 53; j++) {
      const x = rnd(0, W - 1),
        y = rnd(0, 41)
      const c = mix(grape, choose([gold, coral, lilac, cyan]), 0.17 + 0.19 * ease(t * 2 + j * 0.1))
      disk(x, y, rnd(2, 10), c)
    }
    for (const [r, c] of [
      [118, ink],
      [115, teak],
      [106, bark],
      [101, orange],
      [99, pine],
      [96, '#175749'],
      [84, '#21705B'],
      [83, '#175749'],
    ])
      oval(226, 127, 391, r, c)
    for (let i = 0; i < 300; i++) {
      const x = rnd(0, W - 1),
        y = rnd(49, 159)
      pixel(x, y, mix(get(x, y), spring, 0.14))
    }
    for (let x = 0; x < W; x += 8) {
      const y = 127 - integer(102 * Math.sqrt(1 - ((x - 226) / 391) ** 2))
      rect(x, y, 4, 1, gold)
    }
    glow(343, 93, 147, 106, spring, 0.27)
    function suit(x, y, r, heart) {
      const half = integer(r * 0.52),
        a = heart ? 1 : -1
      const c = heart ? cherry : indigo
      for (const d of [-1, 1]) disk(x + half * d, y - a * half, half, c)
      poly(
        [
          [x - 2 * half, y - half * a],
          [x + 2 * half, y - half * a],
          [x, y + integer(1.45 * r) * a],
        ],
        c,
      )
      if (!heart)
        poly(
          [
            [x, y],
            [x + half, y + integer(1.38 * r)],
            [x - half, y + integer(1.38 * r)],
          ],
          c,
        )
    }
    function ace(x, y, heart) {
      const c = heart ? cherry : indigo
      bevel(x, y, 60, 85, ivory, white, '#e0b787')
      for (let i = 0; i < 2; i++) {
        const dir = i ? -1 : 1,
          u = x + (i ? 48 : 11),
          v = y + (i ? 77 : 7)
        for (let j = 0; j < 3; j++) {
          line(u - 5 + j * dir, v + 11 * dir, u + (j - 1) * dir, v, c)
          line(u + 5 - j * dir, v + 11 * dir, u - (j - 1) * dir, v, c)
        }
        rect(u - 4, v + integer(7 * dir), 9, 2, c)
        rect(u, v + 4 * dir, 1, 2, ivory)
        suit(u, v + 19 * dir, 3, heart)
      }
      suit(x + 29, y + 41, 13, heart)
      rect(x + 4, y + 4, 4, 1, white)
    }
    ace(276, 29 + integer(2 * wave(2 * t)), false)
    ace(335, 25 + integer(3 * wave(2 * t + 0.32)), true)
    function chips(x, y, n, c, light) {
      oval(x + 2, y + 6, 20, 8, pine)
      for (let i = 0; i < n; i++) {
        const h = y - i * 6
        oval(x, h, 19, 8, ink)
        oval(x, h - 2, 18, 7, mix(c, ink, 0.4))
        for (const dx of [-14, -3, 9]) rect(x + dx, h - 3, 5, dx === -3 ? 9 : 7, ivory)
        oval(x, h - 5, 18, 7, c)
        if (i === n - 1) {
          for (let j = 0; j < 8; j++) {
            const u = x + integer(15 * wave(j / 8)),
              v = h - 5 + integer(5 * wave(0.25 + j / 8))
            rect(u - 2, v - 1, 5, 3, ivory)
          }
          oval(x, h - 5, 12, 5, light)
          oval(x, h - 5, 10, 4, c)
          oval(x, h - 5, 7, 3, ivory)
          oval(x, h - 5, 3, 1, light)
          const p = turn(2 * t + x * 0.02)
          if (p < 0.5) sparkle(x - 11 + integer(33 * p), h - 11, integer(4 * wave(p)), white)
        }
      }
    }
    chips(261, 101, 8, blue, lilac)
    chips(238, 114, 4, cherry, coral)
    chips(283, 126, 4, '#246888', cyan)
    chips(414, 105, 11, cherry, coral)
    chips(448, 115, 5, blue, lilac)
    chips(394, 125, 5, '#226d64', spring)
    chips(423, 136, 2, cherry, coral)
    chips(335 + integer(12 * wave(t)), 133 + integer(3 * wave(2 * t)), 1, clay, gold)
    for (const [x, y] of [
      [275, 22],
      [383, 18],
      [457, 61],
      [356, 120],
    ]) {
      const f = turn(3 * t + x * 0.05)
      if (f < 0.5) sparkle(x, y, integer(3 * wave(f)), gold)
    }
  }

  function station() {
    // Original low-orbit crystal mine. Crescent planet, survey craft and loaders.
    for (let j = 0; j < H; j += 4) rect(0, j, W, 4, mix('#130e24', '#3d337a', j / H))
    glow(306, 71, 172, 94, blue, 0.47)
    for (let j = 0; j < 260; j++) {
      const x = rnd(0, W - 1),
        y = rnd(0, 122)
      const c = mix(slate, choose([cyan, ivory, lilac]), 0.53 + 0.43 * wave(t * 2 + j * 0.076))
      if (j % 22 === 0) sparkle(x, y, integer(1 + ease(t * 3 + j * 0.19)), c)
      else pixel(x, y, c)
    }
    // Banded world with an inclined ring.
    const px = 264,
      py = 48
    for (let j = 0; j < 4; j++) line(px - 58, py + 15 + j, px + 59, py - 17 + j, j % 2 ? lilac : blue)
    disk(px, py, 29, lilac)
    for (let y = -27; y <= 27; y++) {
      const dx = Math.floor(Math.sqrt(28 * 28 - y * y))
      const c = [blue, '#554090', '#4c3874', '#655294'][Math.floor((y + 27) / 5) % 4]
      line(px - dx, py + y, px + dx, py + y, c)
      const x = integer(dx * 0.5)
      line(px - dx, py + y, px - x, py + y, mix(c, lilac, 0.6))
    }
    for (let j = 0; j < 4; j++) line(px - 57, py + 18 + j, px + 55, py - 10 + j, j === 2 ? ivory : orange)
    disk(297, 19, 4, orange)
    disk(298, 20, 3, clay)
    // Angular strata in the foreground.
    for (let j = 0; j < 3; j++) {
      const tone = [slate, night, ink][j]
      for (let i = -16; i < W + 25; i += 14) {
        const v = rnd(81, 106) + j * 16
        poly(
          [
            [i - 9, v + 13],
            [i + 3, v],
            [i + 18, v + 5],
            [i + 26, 160],
            [i - 6, 160],
          ],
          tone,
        )
        line(i - 9, v + 13, i + 3, v, mix(tone, steel, 0.34))
      }
    }
    function shard(x, y, w, h, lean, c) {
      poly(
        [
          [x - w, y],
          [x - w + lean, y - h + 14],
          [x + lean, y - h],
          [x + lean + w, y - h + 13],
          [x + w, y],
        ],
        ink,
      )
      poly(
        [
          [x - w + 1, y - 1],
          [x - w + lean + 1, y - h + 14],
          [x + lean, y - h + 2],
          [x + lean + w - 1, y - h + 13],
          [x + w - 1, y - 1],
        ],
        blue,
      )
      poly(
        [
          [x - w + 1, y - 1],
          [x - w + lean + 1, y - h + 14],
          [x + lean, y - h + 2],
          [x + 1, y - 3],
        ],
        c,
      )
      poly(
        [
          [x - w + lean + 1, y - h + 14],
          [x + lean, y - h + 2],
          [x + lean + w - 1, y - h + 13],
          [x + lean, y - h + 17],
        ],
        ice,
      )
      line(x + lean, y - h + 17, x + 1, y - 3, cyan)
      line(x - w + 2, y - 1, x + lean - w + 2, y - h + 14, white)
      sparkle(x + lean, y - h + 2, 1 + integer(2 * ease(2 * t + x * 0.039)), ice)
    }
    // Octagonal command hub and cylindrical power cells.
    for (const x of [225, 391, 448]) {
      bevel(x, 75, 22, 52, steel, ice, night)
      rect(x + 9, 41, 2, 39, ink)
      for (let j = 0; j < 5; j++) rect(x + 4, 48 + j * 5, 12, 2, slate)
      disk(x + 10, 40, 2, coral)
      sparkle(x + 10, 40, integer(2 * ease(5 * t)), orange)
      for (let k = 0; k < 3; k++) rect(x + 3, 83 + k * 13, 15, 5, night)
    }
    bevel(351, 75, 91, 51, slate, steel, ink)
    bevel(359, 56, 74, 27, night, lilac, indigo)
    for (let j = 0; j < 7; j++) {
      const c = mix(blue, cyan, ease(t * 3 - j * 0.09))
      frame(364 + j * 9, 62, 8, 15, c)
    }
    poly(
      [
        [359, 58],
        [376, 43],
        [413, 43],
        [432, 58],
      ],
      ink,
    )
    poly(
      [
        [364, 56],
        [377, 45],
        [412, 45],
        [427, 56],
      ],
      slate,
    )
    rect(376, 45, 36, 2, ice)
    rect(383, 48, 23, 3, indigo)
    bevel(365, 88, 63, 38, indigo, steel, ink)
    for (let j = 0; j < 5; j++) rect(369, 91 + j * 6, 55, 2, night)
    for (const x of [359, 431]) {
      bevel(x - 5, 79, 10, 48, clay, gold, bark)
      for (let i = 0; i < 4; i++) rect(x - 3, 87 + i * 8, 6, 3, orange)
    }
    // A cluster of prismatic ore.
    for (const params of [
      [253, 122, 9, 39, -6, lilac],
      [275, 117, 12, 54, -5, cyan],
      [301, 116, 14, 70, 6, cyan],
      [322, 119, 10, 47, 8, lilac],
      [286, 127, 9, 37, 2, cyan],
      [262, 133, 10, 34, -4, cyan],
    ])
      shard(...params)
    glow(290, 96, 58, 52, cyan, 0.21)
    for (let i = 0; i < 30; i++) {
      const x = rnd(229, 355),
        y = rnd(120, 140)
      oval(x, y, rnd(3, 9), rnd(2, 5), choose([indigo, night, ink]))
      rect(x - 2, y - 3, 4, 1, slate)
    }
    // Two articulated ore collectors on tracks.
    function miner(x, y, phase) {
      const tip = integer(3 * wave(t * 3 + phase)),
        beam = integer(6 * wave(t * 2 + phase))
      const p = turn(t * 4 + phase)
      line(x - 18, y - 14 - tip, x - 58, y - 20 + beam, p > 0.8 ? cherry : gold)
      if (p < 0.81) line(x - 20, y - 15 - tip, x - 58, y - 21 + beam, ivory)
      sparkle(x - 58, y - 20 + beam, integer(3 * ease(7 * t + phase)), gold)
      bevel(x - 22, y - 12, 44, 14, night, slate, ink)
      for (let n = 0; n < 5; n++) {
        const u = x - 16 + n * 8
        disk(u, y - 6, 4, ink)
        disk(u, y - 6, 2, steel)
      }
      bevel(x - 17, y - 22, 34, 13, clay, orange, bark)
      bevel(x - 8, y - 32, 20, 15, orange, gold, teak)
      frame(x - 5, y - 30, 13, 7, cyan)
      rect(x - 4, y - 29, 5, 2, ice)
      bevel(x - 24, y - 19 - tip, 14, 8, slate, steel, ink)
      disk(x - 10, y - 15, 5, ink)
      disk(x - 10, y - 15, 3, gold)
      rect(x + 9, y - 38, 2, 7, ink)
      pixel(x + 9, y - 39, coral)
    }
    miner(356, 128, 0)
    shard(342, 145, 7, 22, 5, lilac)
    miner(406, 150, 0.32)
    for (const k of [0, 0.5]) {
      const x = integer(359 + 64 * wave(t + k)),
        y = integer(25 + 12 * wave(t + 0.25 + k)),
        d = Math.max(-1, Math.min(1, 4 * wave(t + 0.25 + k)))
      line(x, y, x - 15 * d, y, cyan)
      line(x, y + 1, x - 10 * d, y + 1, blue)
      poly(
        [
          [x - 7 * d, y - 6],
          [x + 11 * d, y],
          [x - 7 * d, y + 5],
          [x - 3 * d, y],
        ],
        ink,
      )
      poly(
        [
          [x - 4 * d, y - 4],
          [x + 9 * d, y],
          [x - 4 * d, y + 3],
          [x - 1 * d, y],
        ],
        steel,
      )
      rect(x - 1, y - 1, 4, 2, ice)
    }
  }

  function kitchen() {
    // Tiled splashback, wooden utensil rail and a bubbling enamel stockpot.
    rect(0, 0, W, H, pine)
    for (let y = 0; y < 118; y += 14) {
      for (let x = y % 4 === 0 ? -13 : 0; x < W; x += 27) {
        rect(x, y, 26, 13, choose([darkGreen, '#24565a', '#275c59']))
        rect(x + 1, y + 1, 24, 1, '#3c7370')
        rect(x + 25, y + 1, 1, 11, pine)
      }
    }
    for (const x of [-5, 81, 169]) {
      bevel(x, -2, 88, 110, teak, orange, bark)
      frame(x + 5, 5, 77, 94, grape)
      for (let j = 0; j < 2; j++) {
        for (let i = 0; i < 4; i++) {
          const h = rnd(19, 33),
            u = x + 8 + i * 18,
            v = 45 + j * 46
          frame(u, v - h, 15, h, choose([green, clay, cherry, slate, blue]))
          bevel(u - 1, v - h - 4, 17, 7, orange, gold, teak)
          rect(u + 2, v - 14, 11, 7, ivory)
          rect(u + 4, v - 12, 7, 2, bark)
        }
        bevel(x + 1, 45 + j * 46, 85, 6, teak, orange, bark)
      }
    }
    bevel(248, 6, 239, 9, teak, orange, bark)
    for (const x of [266, 305, 417, 453]) {
      disk(x, 14, 4, ink)
      disk(x, 14, 2, gold)
      rect(x - 2, 15, 5, 23, ink)
      rect(x - 1, 16, 2, 20, orange)
      if (x === 305 || x === 453) {
        disk(x, 47, 16, ink)
        disk(x, 47, 14, teak)
        disk(x, 47, 11, clay)
        disk(x + 2, 49, 9, teak)
        rect(x - 10, 40, 4, 3, gold)
      } else {
        oval(x, 43, 7, 11, ink)
        oval(x, 43, 6, 10, clay)
        oval(x + 1, 45, 4, 7, teak)
      }
    }
    glow(343, 65, 98, 71, gold, 0.25)
    timber(104, orange, teak, bark)
    // Gas ring and cast iron hob.
    bevel(276, 118, 146, 32, night, slate, indigo)
    rect(279, 122, 139, 4, steel)
    for (let j = 0; j < 4; j++) {
      const x = 292 + 36 * j
      disk(x, 137, 7, ink)
      disk(x, 137, 5, slate)
      rect(x - 1, 132, 2, 6, ivory)
      rect(x + 9, 136, 3, 3, j === 1 ? coral : darkGreen)
    }
    for (let j = 0; j < 13; j++) {
      const h = integer(6 + 4 * ease(6 * t + j * 0.38))
      const x = 306 + j * 7
      poly(
        [
          [x - 4, 118],
          [x, 118 - h],
          [x + 4, 118],
        ],
        cyan,
      )
      rect(x - 1, 116, 3, 3, ice)
    }
    // The two handles, warm reflected stripe and enamel highlights.
    for (const x of [283, 386]) {
      bevel(x, 78, 27, 14, night, steel, ink)
      frame(x + 5, 82, 17, 5, ink)
    }
    rect(300, 69, 95, 32, ink)
    oval(347, 100, 47, 13, ink)
    rect(302, 69, 91, 30, cherry)
    oval(347, 99, 45, 12, cherry)
    oval(347, 100, 42, 10, '#86233f')
    rect(302, 74, 67, 22, coral)
    oval(335, 95, 33, 8, coral)
    rect(308, 79, 5, 17, '#ffb09c')
    rect(315, 81, 3, 9, ivory)
    rect(302, 78, 91, 3, '#86233f')
    oval(347, 69, 49, 12, ink)
    oval(347, 68, 47, 11, steel)
    oval(347, 68, 45, 10, ivory)
    oval(347, 68, 43, 8, bark)
    oval(347, 69, 41, 7, clay)
    for (let j = 0; j < 23; j++) {
      const x = rnd(314, 379),
        v = rnd(66, 72)
      rect(x, v, 4, 2, choose([gold, green, spring, orange, ivory]))
    }
    for (let j = 0; j < 8; j++) {
      const x = 319 + 8 * j,
        p = turn(t * 4 + j * 0.186)
      const y = 71 - integer(7 * p)
      const r = integer(3 * ease(p))
      if (r > 0) {
        disk(x, y, r, gold)
        pixel(x - 1, y - 1, ivory)
      }
    }
    // A wooden spoon turns gently as ribbons of steam unwind.
    const end = 393 + integer(6 * wave(2 * t))
    for (let i = -3; i <= 3; i++)
      line(361 + i, 67, end + i, 26, Math.abs(i) === 3 ? bark : i === -2 ? gold : orange)
    disk(end, 25, 5, bark)
    disk(end, 25, 4, orange)
    disk(end, 25, 2, bark)
    for (const base of [319, 334, 350]) {
      const h = 32 + integer(7 * wave(base * 0.11 + 3 * t))
      for (let j = 0; j < h; j++) {
        const x = base + integer((2 + (3 * j) / h) * wave(t * 3 + j / 28 + base * 0.03))
        const y = 64 - j
        for (let i = 0; i < 3; i++) pixel(x + i, y, mix(get(x + i, y), ivory, (1 - j / h) * 0.74))
      }
    }
    bevel(204, 118, 80, 19, clay, gold, bark)
    icon('Tomato', 212, 98, 32)
    icon('Carrot', 229, 106, 32)
    icon('Garlic', 257, 98, 32)
    icon('Bread', 407, 79, 64)
    icon('Broccoli', 411, 112, 32)
    icon('SaltShaker', 441, 111, 32)
  }

  switch (kind) {
    case 'cooking':
      kitchen()
      break
    case 'starcraft':
      station()
      break
    case 'poker':
      pokerNight()
      break
    case 'chess':
      chessStudy()
      break
    case 'hearthstone':
      tavern()
      break
  }
  // Preserve space for a live, responsive headline.
  const tones = new Map()
  for (let x = 0; x < W; x++) {
    const n = integer(20 * Math.max(0, Math.min(1, (285 - x) / 143)))
    if (!n) break
    for (let y = 0; y < H; y++) {
      const c = get(x, y),
        key = c + n
      if (!tones.has(key)) tones.set(key, mix(c, ink, n * 0.042))
      pixel(x, y, tones.get(key))
    }
  }
}
