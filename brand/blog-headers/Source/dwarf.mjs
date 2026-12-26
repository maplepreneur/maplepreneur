// A red-bearded regular, facing the fire. Local origin is the bridge of his nose.
const ink = '#1b1425',
  wine = '#482034',
  copper = '#973331',
  red = '#cd4424',
  ginger = '#f67532',
  honey = '#ffae4e',
  rim = '#ffdd85',
  cream = '#fff7da'
const shadow = '#984041',
  blush = '#de5540',
  peach = '#ff9961',
  warm = '#ffc57f'
export function dwarf(g, f, sip) {
  const { poly, line, rect, disk } = g
  const breath = Math.round(Math.sin((f * Math.PI) / 24))
  const laugh = f > 36 && f < 55 ? Math.sin((Math.PI * (f - 36)) / 19) ** 2 : 0
  const dy = breath + Math.round(sip * 2 - laugh * (3 + 2 * Math.sin((f * Math.PI) / 3)))
  const dx = Math.round(sip * 3)
  const { rect: r, line: l, pixel: d, disk: o, poly: shape } = g.layer(276 + dx, 53 + dy)
  function p(c, ...xy) {
    const a = []
    for (let i = 0; i < xy.length; i += 2) a.push([xy[i], xy[i + 1]])
    shape(a, c)
  }
  function stroke(c, ...xy) {
    for (let i = 2; i < xy.length; i += 2) l(...xy.slice(i - 2, i + 2), c)
  }
  function oval(x, y, w, h, c) {
    for (let v = -h; v <= h; v++) {
      const s = Math.round(w * Math.sqrt(1 - (v * v) / h / h))
      r(x - s, y + v, s * 2 + 1, 1, c)
    }
  }
  // The cream sleeves and indigo waistcoat.
  poly(
    [
      [212, 116],
      [217, 91 + breath],
      [229, 77],
      [248, 69],
      [297, 71],
      [313, 81],
      [323, 117],
    ],
    ink,
  )
  poly(
    [
      [214, 113],
      [219, 91 + breath],
      [230, 78],
      [265, 70],
      [298, 73],
      [312, 82],
      [320, 112],
    ],
    '#3f3154',
  )
  poly(
    [
      [215, 111],
      [220, 92],
      [230, 80],
      [242, 78],
      [235, 92],
      [238, 110],
    ],
    '#a26469',
  )
  poly(
    [
      [219, 102],
      [222, 91],
      [231, 81],
      [240, 79],
      [232, 85],
      [228, 98],
      [223, 94],
    ],
    '#df9674',
  )
  poly(
    [
      [237, 108],
      [239, 86],
      [247, 73],
      [256, 71],
      [259, 100],
      [269, 113],
    ],
    '#624268',
  )
  line(233, 107, 241, 81, '#b98565')
  for (const x of [242, 306]) {
    disk(x, 91 + breath, 6, ink)
    disk(x, 91 + breath, 5, '#c36838')
    disk(x + 1, 90 + breath, 3, rim)
    rect(x, 88 + breath, 3, 2, cream)
  }
  // Tousled outer curls, tied into a brass-bound plait below the ear.
  p(
    ink,
    -35,
    24,
    -44,
    20,
    -38,
    17,
    -46,
    15,
    -40,
    7,
    -46,
    5,
    -39,
    -3,
    -44,
    -10,
    -36,
    -14,
    -34,
    -24,
    -27,
    -27,
    -23,
    -33,
    -11,
    -36,
    0,
    -33,
    15,
    -34,
    24,
    -24,
    27,
    -14,
    24,
    0,
    29,
    12,
    23,
    37,
    11,
    46,
    -13,
    50,
    -33,
    33,
  )
  p(
    wine,
    -35,
    23,
    -41,
    20,
    -36,
    16,
    -43,
    14,
    -36,
    7,
    -43,
    5,
    -35,
    -3,
    -41,
    -9,
    -34,
    -12,
    -32,
    -23,
    -23,
    -26,
    -20,
    -32,
    -7,
    -34,
    1,
    -31,
    15,
    -32,
    22,
    -22,
    26,
    -10,
    21,
    7,
    25,
    17,
    12,
    42,
    -9,
    47,
  )
  p(
    copper,
    -35,
    15,
    -41,
    14,
    -34,
    8,
    -41,
    5,
    -35,
    0,
    -31,
    -18,
    -18,
    -29,
    -5,
    -30,
    11,
    -28,
    22,
    -21,
    20,
    -6,
    -23,
    3,
  )
  p(red, -34, -5, -38, -9, -30, -12, -31, -19, -17, -26, -24, -16, -9, -25, -13, -11, -22, 2)
  stroke(ginger, -30, -17, -20, -25, -12, -27, -18, -24)
  // Brow, lit cheek and the far side of his face.
  p(shadow, -25, 3, -26, -10, -16, -22, 10, -25, 22, -17, 24, 0, 20, 13, 11, 22, -18, 20)
  p(peach, -20, -12, -7, -22, 11, -22, 21, -16, 23, 2, 18, 12, -11, 12, -21, 4)
  p(warm, -13, -13, 4, -20, 15, -20, 19, -14, 22, 0, 20, 7, 7, 1, -7, -2)
  p(rim, 13, -19, 18, -18, 22, -10, 23, -1, 19, 5, 19, -8)
  p(blush, -25, 0, -13, -1, -7, 4, -16, 9, -25, 8)
  p('#ff7951', -21, 2, -16, 0, -10, 4, -15, 6, -19, 5)
  l(-18, 1, -15, 1, warm)
  for (const [x, y] of [
    [-17, 4],
    [-12, 3],
    [-13, 5],
    [20, 4],
  ])
    d(x, y, shadow)
  // Ear and earring.
  p(ink, -23, -6, -30, -10, -35, -8, -36, -2, -31, 9, -25, 11, -21, 6)
  p(shadow, -23, -4, -30, -8, -34, -6, -34, -2, -30, 7, -25, 9, -23, 5)
  stroke(peach, -33, -2, -32, -6, -29, -6, -26, -4)
  stroke(wine, -31, -1, -29, -3, -27, 0, -28, 3)
  o(-28, 9, 4, ink)
  o(-28, 9, 3, honey)
  o(-28, 9, 2, copper)
  d(-26, 8, cream)
  // Red fringe, golden side light.
  p(
    wine,
    -28,
    -4,
    -30,
    -17,
    -18,
    -30,
    -2,
    -33,
    10,
    -29,
    16,
    -31,
    22,
    -22,
    23,
    -16,
    12,
    -21,
    7,
    -18,
    -3,
    -19,
    -15,
    -13,
    -22,
    -10,
    -23,
    -4,
  )
  p(
    red,
    -27,
    -10,
    -23,
    -23,
    -12,
    -30,
    -4,
    -32,
    5,
    -27,
    15,
    -30,
    20,
    -24,
    22,
    -18,
    15,
    -23,
    9,
    -22,
    0,
    -24,
    -11,
    -18,
    -17,
    -19,
  )
  p(ginger, -13, -26, -5, -31, 4, -26, -5, -27, -18, -21)
  p(ginger, 3, -25, 15, -30, 19, -24, 17, -25, 14, -24, 9, -25)
  stroke(honey, 9, -26, 15, -30, 19, -26, 22, -19)
  stroke(rim, 15, -30, 18, -27)
  // A sleepy blink and a bright-eyed laugh, directed at the other player.
  const shut = sip > 0.63 || laugh > 0.32 || f === 13 || f === 14 || f === 90
  for (const [x, dir] of [
    [-9, -1],
    [15, 1],
  ]) {
    const b = Math.round(laugh * 2) + (f > 23 && f < 37 ? 2 : 0)
    if (shut) {
      stroke(wine, x - 4, -1, x - 1, -4, x + 2, -4, x + 4, -2)
      l(x - 2, -3, x + 2, -3, ink)
      l(x - 3, 0, x + 1, 1, warm)
    } else {
      oval(x, -3, 5, 4, wine)
      oval(x, -3, 4, 3, cream)
      o(x + 2, -3, 3, '#243041')
      r(x + 1, -3, 3, 2, '#138a8e')
      r(x + 1, -4, 2, 2, ink)
      d(x + 1, -5, cream)
      l(x - 4, 0, x - 2, 0, shadow)
    }
    const brow = g.layer(276 + dx + x, 53 + dy - b)
    const points = [
      [-6, -7],
      [-5, -11],
      [1, -13],
      [8, -10],
      [5, -10],
      [7, -8],
      [3, -9],
      [-1, -8],
    ]
    brow.poly(
      points.map(([u, v]) => [dir * u, v]),
      wine,
    )
    brow.poly(
      [
        [-5, -9],
        [-4, -11],
        [2, -12],
        [5, -10],
        [1, -11],
      ].map(([u, v]) => [dir * u, v]),
      red,
    )
    brow.line(-4 * dir, -11, 1 * dir, -12, honey)
  }
  // Forked ginger beard.
  p(
    wine,
    -25,
    4,
    -16,
    10,
    -7,
    12,
    15,
    10,
    21,
    4,
    26,
    8,
    25,
    17,
    30,
    25,
    26,
    24,
    22,
    38,
    18,
    36,
    13,
    46,
    8,
    44,
    2,
    52,
    -6,
    45,
    -11,
    48,
    -18,
    36,
    -25,
    29,
  )
  p(
    copper,
    -21,
    13,
    -10,
    14,
    19,
    10,
    24,
    9,
    23,
    16,
    27,
    23,
    22,
    21,
    21,
    34,
    17,
    31,
    14,
    41,
    9,
    39,
    2,
    48,
    -8,
    40,
    -12,
    43,
    -19,
    28,
  )
  p(red, -17, 20, 2, 23, 19, 17, 21, 28, 18, 25, 16, 35, 12, 32, 5, 43, -3, 39, -4, 31, -9, 37, -14, 31)
  p(ginger, -10, 25, 1, 27, 14, 23, 9, 32, 10, 29, 4, 38, 1, 30, -1, 33)
  stroke(honey, 22, 19, 23, 25, 20, 32, 20, 28)
  stroke(ginger, -15, 23, -12, 28, -12, 25, -6, 32)
  const j = Math.round(laugh * 4)
  oval(6, 16, 13, 7 + j, ink)
  oval(6, 19 + j, 7, 2, '#c54354')
  p(cream, -4, 14, 17, 13, 13, 17, 1, 18)
  r(6, 16, 1, 2, '#cc6c53')
  // Two sweeping moustache curls and the round nose.
  for (const side of [-1, 1]) {
    const curl = (c, ...coords) => {
      for (let i = 0; i < coords.length; i += 2)
        coords[i] = 7 + Math.round(side * coords[i] * (side < 0 ? 1 : 0.81))
      p(c, ...coords)
    }
    curl(wine, 0, 7, 8, 5, 17, 10, 23, 9, 20, 7, 25, 8, 25, 14, 18, 19, 10, 17, 0, 12)
    curl(red, 1, 8, 8, 7, 17, 12, 23, 11, 21, 15, 16, 17, 10, 15, 2, 11)
    curl(ginger, 2, 9, 8, 7, 17, 12, 22, 12, 18, 14, 12, 14, 8, 11)
    curl(honey, 6, 8, 10, 8, 16, 12, 11, 11)
  }
  oval(7, 5, 10, 7, wine)
  oval(7, 4, 10, 6, blush)
  oval(9, 2, 8, 5, '#ff8755')
  oval(11, 1, 5, 3, peach)
  r(10, -1, 5, 2, rim)
  r(13, -1, 2, 1, cream)
  l(2, 7, 4, 8, shadow)
  l(12, 8, 14, 7, copper)
  // Thick side braid.
  for (let i = 0; i < 4; i++) {
    const x = -23 + Math.round(i * 0.9),
      y = 13 + i * 6
    oval(x, y, 6, 6, wine)
    oval(x, y - 1, 5, 4, copper)
    p(red, x - 4, y - 2, x, y - 4, x + 4, y - 3, x + 2, y + 2, x - 1, y + 3)
    l(x - 2, y + 1, x + 3, y - 3, ginger)
    l(x + 1, y - 2, x + 2, y - 3, honey)
  }
  p(wine, -24, 36, -16, 36, -14, 48, -17, 45, -19, 49, -24, 46, -26, 42)
  p(red, -22, 37, -17, 39, -17, 44, -19, 43, -20, 46, -23, 42)
  r(-25, 33, 12, 6, ink)
  r(-24, 34, 10, 4, '#d88436')
  r(-21, 34, 5, 3, '#ffcd5b')
  r(-19, 34, 2, 2, cream)
}
