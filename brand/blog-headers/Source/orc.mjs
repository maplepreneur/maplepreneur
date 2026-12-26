// An old card shark. The head, jaw and topknot move independently of the cuirass.
const ink = '#1b1425',
  night = '#2b2039',
  braid = '#483454',
  sheen = '#815977'
const deep = '#293745',
  pine = '#34533e',
  moss = '#598039',
  leaf = '#90aa40',
  lime = '#cdcf59'
const rim = '#ffe283',
  ivory = '#fff7d9',
  bone = '#ffc87d',
  dusk = '#c58877'
const rust = '#923e3a',
  leather = '#562936',
  red = '#bc403c',
  coral = '#ff774c'
const gold = '#fca74c',
  copper = '#c96936',
  bronze = '#87422e'

function brush(g, x, y) {
  const { rect: r, line: l, pixel: d, disk: o, poly } = g.layer(x, y)
  function p(c, ...points) {
    const vertices = []
    for (let i = 0; i < points.length; i += 2) vertices.push([points[i], points[i + 1]])
    poly(vertices, c)
  }
  function chain(c, ...points) {
    for (let i = 2; i < points.length; i += 2) l(points[i - 2], points[i - 1], points[i], points[i + 1], c)
  }
  return { r, l, d, o, p, chain }
}

function shoulders(g, y) {
  const { p, r, chain, l, d, o } = brush(g, 0, y)
  // Deep red far shoulder, neck, then a diagonal harness.
  p(ink, 365, 116, 366, 95, 371, 82, 383, 76, 389, 66, 426, 54, 452, 73, 471, 94, 474, 116)
  p(leather, 367, 107, 368, 94, 372, 84, 383, 78, 401, 82, 413, 108)
  p(copper, 367, 101, 369, 90, 376, 81, 386, 78, 391, 82, 379, 87, 372, 96)
  chain(rim, 368, 94, 370, 87, 376, 81, 383, 79)
  p(rust, 371, 106, 374, 93, 380, 87, 387, 85, 398, 94, 397, 110)
  p(pine, 382, 83, 389, 69, 425, 56, 448, 76, 442, 116, 390, 115)
  p(moss, 390, 89, 411, 75, 434, 63, 415, 86, 404, 100)
  p(leaf, 403, 88, 425, 69, 410, 88, 406, 97)
  p(deep, 398, 84, 425, 60, 418, 72, 402, 90)
  p(ink, 453, 66, 435, 67, 414, 89, 403, 115, 461, 115)
  p(rust, 451, 68, 438, 68, 416, 91, 405, 115, 431, 115)
  p(leather, 450, 71, 438, 70, 421, 94, 411, 115, 428, 115)
  chain(gold, 409, 110, 418, 91, 429, 79)
  chain(ink, 403, 97, 412, 89, 417, 81, 425, 68)
  for (const [x, yy] of [
    [409, 92],
    [415, 86],
    [419, 80],
    [422, 74],
  ]) {
    o(x, yy, 3, ink)
    o(x, yy, 2, copper)
    r(x - 1, yy - 2, 2, 2, rim)
  }
  p(ink, 418, 90, 421, 93, 420, 100, 412, 106, 413, 99, 415, 91)
  p(dusk, 417, 92, 420, 92, 419, 99, 414, 104)
  p(ivory, 416, 92, 418, 92, 414, 102)
  // Curved pauldron. Broad warm bevels and cool steel below the lip.
  p(ink, 416, 116, 423, 89, 433, 74, 445, 69, 457, 72, 466, 81, 472, 98, 475, 116)
  p(braid, 420, 114, 425, 90, 435, 76, 447, 71, 458, 75, 467, 96, 473, 115)
  p(ink, 423, 111, 426, 99, 441, 94, 458, 96, 470, 105, 473, 114, 459, 106, 442, 105)
  p(night, 423, 107, 429, 98, 446, 97, 462, 99, 469, 106, 451, 102, 437, 103)
  chain(sheen, 423, 109, 437, 104, 454, 104, 468, 109)
  for (const [x, yy] of [
    [426, 110],
    [442, 108],
    [460, 110],
  ]) {
    o(x, yy, 2, ink)
    o(x, yy, 1, copper)
    d(x - 1, yy - 1, rim)
  }
  // Ivory spikes behind the red plate.
  p(ink, 450, 78, 462, 62, 462, 73, 458, 82)
  p(dusk, 452, 77, 461, 65, 460, 74, 458, 79)
  l(452, 77, 461, 65, ivory)
  p(ink, 461, 89, 473, 79, 469, 90, 465, 93)
  p(dusk, 463, 87, 471, 82, 468, 89, 465, 91)
  l(463, 88, 471, 82, bone)
  p(ink, 419, 107, 421, 94, 428, 78, 440, 69, 451, 69, 462, 75, 468, 86, 473, 106, 455, 100, 437, 100)
  p(bronze, 421, 104, 423, 93, 430, 78, 440, 71, 451, 71, 461, 76, 467, 90, 470, 102, 454, 98, 437, 98)
  p(copper, 422, 101, 424, 90, 432, 77, 442, 71, 455, 73, 458, 98, 444, 97)
  p(gold, 422, 102, 425, 89, 433, 77, 442, 72, 449, 72, 434, 83, 426, 98)
  p(leather, 426, 99, 430, 86, 436, 78, 444, 74, 455, 75, 462, 81, 467, 99, 458, 96, 442, 95)
  p(red, 428, 97, 432, 85, 441, 77, 451, 76, 461, 81, 453, 84, 446, 93)
  p(rust, 443, 94, 455, 81, 462, 83, 465, 95, 456, 92)
  chain(coral, 430, 90, 436, 81, 445, 76, 453, 76)
  chain(rim, 424, 91, 429, 81, 437, 74, 443, 72)
  chain(gold, 423, 102, 436, 97, 452, 97)
  chain(bone, 431, 99, 439, 97, 445, 97)
  p(ink, 439, 89, 444, 81, 451, 80, 455, 86, 451, 93, 445, 95)
  p(gold, 441, 88, 445, 82, 451, 81, 453, 86, 450, 92, 445, 93)
  p(bronze, 445, 92, 453, 85, 450, 92)
  p(ink, 444, 88, 446, 84, 450, 83, 451, 86, 448, 90)
  chain(red, 448, 78, 453, 79, 460, 83)
  l(454, 80, 457, 82, coral)
  p(dusk, 445, 88, 449, 84, 451, 86, 448, 89)
  p(ivory, 445, 87, 449, 84, 448, 87)
}

function mane(g, x, y, swing) {
  const { p, chain, r } = brush(g, x, y)
  // A red leather hair tie and a swept-back plume.
  p(
    ink,
    411,
    27,
    414,
    14,
    420,
    9,
    429,
    7,
    438,
    10,
    444,
    15,
    444 + swing,
    21,
    449 + swing,
    27,
    439 + swing,
    25,
    441 + swing,
    31,
    433 + swing,
    27,
    425,
    23,
    420,
    24,
  )
  p(braid, 414, 24, 418, 14, 424, 10, 431, 9, 439, 12, 442, 18, 437, 16, 432, 14, 423, 17)
  p(night, 420, 19, 428, 13, 437, 15, 441, 18, 445 + swing, 25, 437 + swing, 21, 438 + swing, 27, 428, 20)
  chain(sheen, 416, 16, 420, 12, 425, 10, 432, 10)
  chain(copper, 414, 17, 417, 13, 423, 10)
  p(ink, 407, 20, 413, 14, 421, 18, 425, 25, 421, 31, 412, 27)
  p(rust, 410, 21, 413, 16, 418, 18, 423, 25, 418, 27)
  chain(coral, 411, 20, 414, 17, 419, 20, 421, 23)
  chain(gold, 409, 20, 414, 21, 420, 27)
  p(
    ink,
    385,
    42,
    391,
    28,
    395,
    25,
    393,
    22,
    399,
    22,
    405,
    19,
    419,
    22,
    429,
    29,
    435,
    42,
    438,
    55,
    443,
    66,
    437,
    64,
    441,
    74,
    430,
    71,
    430,
    76,
    419,
    72,
  )
  p(night, 396, 29, 402, 22, 414, 23, 425, 28, 432, 39, 428, 50, 435, 64, 428, 59, 433, 70, 418, 66)
  p(braid, 401, 25, 409, 22, 423, 27, 427, 32, 419, 29, 429, 37, 416, 32)
  chain(sheen, 402, 24, 409, 23, 416, 25)
  chain(gold, 392, 28, 398, 24, 404, 22)
  r(397, 24, 3, 1, bone)
}

function face(g, x, y, look, raised, shut) {
  const { p, l, r, d, o, chain } = brush(g, x, y)
  // Ears, lit rim, lobe and earring.
  p(ink, 391, 48, 377, 39, 368, 36, 373, 48, 383, 57, 388, 57)
  p(leaf, 387, 48, 371, 38, 375, 47, 384, 55)
  p(rust, 381, 46, 374, 41, 376, 46, 384, 52)
  chain(rim, 372, 39, 375, 46, 381, 52)
  p(ink, 415, 44, 428, 41, 449, 31, 447, 40, 442, 47, 432, 57, 429, 62, 423, 63, 419, 58)
  p(pine, 418, 45, 429, 42, 447, 34, 442, 45, 432, 53, 428, 60, 422, 60)
  p(leaf, 420, 46, 430, 42, 446, 34, 441, 42, 430, 49, 425, 56)
  p(leather, 423, 48, 442, 38, 433, 47, 430, 48, 425, 54)
  p(rust, 429, 47, 438, 41, 433, 47)
  chain(lime, 424, 45, 431, 42, 445, 35)
  chain(rim, 439, 38, 446, 34)
  for (const [a, b, s] of [
    [433, 52, 2],
    [430, 58, 4],
  ]) {
    o(a, b, s + 1, ink)
    o(a, b, s, copper)
    o(a - 1, b - 1, s - 1, gold)
    o(a, b, s - 2, night)
    d(a - s + 1, b - 1, ivory)
    l(a, b + s, a + 1, b + s, bone)
  }
  // Brow ridge and temple.
  p(
    ink,
    381,
    59,
    381,
    43,
    384,
    36,
    390,
    29,
    399,
    25,
    411,
    26,
    420,
    31,
    423,
    40,
    422,
    49,
    426,
    57,
    424,
    66,
    414,
    75,
    387,
    72,
  )
  p(pine, 383, 57, 383, 42, 389, 33, 398, 27, 410, 28, 418, 32, 422, 40, 420, 48, 424, 57, 422, 65, 398, 69)
  p(moss, 384, 56, 383, 42, 388, 34, 395, 29, 404, 27, 416, 32, 419, 38, 416, 51, 419, 56, 413, 67, 390, 68)
  p(leaf, 384, 52, 384, 40, 390, 32, 398, 28, 407, 28, 413, 32, 415, 36, 409, 42, 402, 44, 402, 54, 392, 60)
  p(lime, 384, 47, 385, 39, 391, 32, 398, 29, 405, 29, 398, 32, 392, 41, 389, 52)
  chain(rim, 383, 44, 384, 39, 388, 34, 393, 30, 399, 28, 404, 28)
  p(deep, 415, 28, 421, 33, 424, 40, 420, 55, 417, 47, 419, 38, 414, 35)
  chain(moss, 418, 50, 415, 55, 416, 56, 412, 58)
  l(419, 52, 417, 55, leaf)
  p(ink, 417, 30, 424, 34, 425, 42, 421, 47, 422, 38)
  chain(moss, 392, 34, 397, 35, 404, 32)
  chain(lime, 396, 36, 403, 34)
  chain(moss, 404, 35, 409, 33, 413, 33)
  // High cheekbones and a pair of old scars.
  p(pine, 402, 51, 415, 42, 419, 46, 415, 54, 404, 60, 398, 57)
  p(leaf, 401, 51, 410, 48, 415, 44, 414, 50, 404, 55)
  p(lime, 404, 51, 414, 46, 411, 50)
  l(412, 53, 417, 47, moss)
  l(415, 53, 417, 51, lime)
  d(411, 52, rust)
  d(407, 53, rust)
  p(leaf, 383, 48, 391, 50, 387, 56, 382, 54)
  p(rim, 383, 47, 387, 50, 383, 52)
  // The pupils look towards the dealer, then follow the card down.
  for (const side of [-1, 1]) {
    const X = side < 0 ? 389 : 406
    const rise = side < 0 ? Math.floor(raised / 2) : raised
    const eye = (c, ...args) => p(c, ...args.map((a, i) => (i % 2 === 0 ? X + a * side : a)))
    if (!shut) {
      eye(deep, -7, 42 - rise, 4, 37 - rise, 8, 41, 6, 46, 2, 49, -6, 47)
      eye(ink, -6, 42 - rise, 5, 39 - rise, 6, 44, 3, 47, -3, 47, -6, 45)
      eye(gold, -5, 43 - rise, 4, 40 - rise, 4, 44, 2, 46, -3, 46, -5, 45)
      eye(ivory, -4, 43 - rise, 4, 40 - rise, 0, 45, -4, 45)
      const u = X - 3 + look
      r(u, 42 - Math.min(rise, 1) + look, 4, 4 + Math.min(rise, 1) - look, ink)
      r(u + 1, 45, 2, 1, bronze)
      d(u + 1, rise ? 42 + look : 43, ivory)
    } else {
      eye(ink, -6, 46, -3, 42, 2, 41, 6, 44, 2, 43, -2, 44)
      eye(lime, -3, 46, -1, 44, 3, 44, 1, 46)
    }
    eye(pine, -8, 44 - rise, -7, 39 - rise, 7, 35 - rise, 10, 39 - rise, -4, 43 - rise)
    eye(ink, -6, 43 - rise, -6, 40 - rise, 3, 36 - rise, 9, 36 - rise, 5, 40 - rise, 0, 41 - rise)
    eye(braid, -5, 40 - rise, 3, 36 - rise, 6, 36 - rise, 1, 38 - rise)
    chain(lime, X - 5 * side, 39 - rise, X + 2 * side, 35 - rise, X + 5 * side, 35 - rise)
  }
  // The projecting nose casts a deep triangular shadow over the grin.
  p(pine, 388, 54, 391, 45, 394, 41, 398, 44, 401, 49, 404, 52, 402, 56, 396, 58)
  p(moss, 394, 42, 398, 44, 396, 48, 402, 49, 403, 53, 397, 56, 387, 54, 388, 51)
  p(leaf, 393, 42, 396, 43, 394, 49, 400, 49, 395, 54, 387, 53, 388, 49)
  p(lime, 393, 44, 393, 49, 397, 50, 389, 53, 387, 52, 388, 49)
  chain(rim, 388, 51, 391, 47, 394, 46)
  p(deep, 388, 54, 390, 52, 392, 54)
  p(ink, 396, 53, 398, 51, 400, 51, 399, 53)
  chain(lime, 398, 50, 401, 51, 401, 52)
}

function grin(g, x, y, drop) {
  const { p, chain, r, l, d } = brush(g, x, y)
  // Pointed chin and chin braid swing with the lower jaw.
  const j = drop
  p(
    ink,
    381,
    61,
    382,
    70 + j,
    390,
    79 + j,
    394,
    80 + j,
    396,
    86 + j,
    400,
    84 + j,
    401,
    90 + j,
    411,
    85 + j,
    417,
    76 + j,
    424,
    68 + j,
    424,
    56,
  )
  p(
    braid,
    388,
    72 + j,
    400,
    80 + j,
    401,
    83 + j,
    405,
    79 + j,
    404,
    87 + j,
    414,
    78 + j,
    410,
    80 + j,
    420,
    69 + j,
  )
  p(night, 404, 86 + j, 414, 76 + j, 410, 77 + j, 420, 69 + j, 413, 79 + j)
  p(pine, 383, 63, 408, 57, 422, 56, 422, 65 + j, 413, 74 + j, 400, 78 + j, 389, 75 + j, 383, 69 + j)
  p(moss, 383, 62, 410, 59, 415, 66 + j, 409, 72 + j, 392, 76 + j, 385, 71 + j)
  p(leaf, 382, 66, 409, 62, 403, 71 + j, 390, 74 + j, 384, 70 + j)
  p(lime, 384, 66, 389, 68 + j, 402, 69 + j, 395, 72 + j, 388, 72 + j, 384, 69 + j)
  chain(rim, 383, 65, 384, 70 + j, 390, 74 + j)
  p(ink, 382, 57, 394, 58, 405, 56, 412, 54, 407, 61 + j, 402, 65 + j, 395, 67 + j, 386, 65 + j, 382, 62)
  p(leather, 386, 60, 406, 58, 401, 64 + j, 393, 66 + j, 386, 63 + j)
  p(red, 388, 64 + j, 394, 62 + j, 400, 63 + j, 397, 65 + j, 390, 65 + j)
  r(392, 63 + j, 5, 1, coral)
  for (let i = 0; i < 6; i++) {
    const u = 384 + i * 4,
      v = [58, 59, 59, 59, 58, 57][i]
    p(dusk, u, v, u + 3, v, u + 2, v + 4, u, v + 4)
    r(u, v, 3, 3, i === 4 ? gold : ivory)
  }
  chain(ink, 388, 57, 394, 58, 401, 57, 410, 54, 413, 55)
  // The far tusk catches firelight and the near tusk has a brass cuff.
  p(ink, 386, 67 + j, 381, 65 + j, 378, 58 + j, 378, 50 + j, 382, 55 + j, 387, 59 + j)
  p(bone, 385, 65 + j, 381, 63 + j, 379, 53 + j, 385, 59 + j)
  p(ivory, 381, 61 + j, 379, 52 + j, 384, 59 + j, 384, 63 + j)
  p(ink, 403, 65 + j, 407, 55 + j, 414, 48 + j, 414, 53 + j, 412, 64 + j, 408, 68 + j)
  p(dusk, 405, 64 + j, 408, 55 + j, 413, 50 + j, 411, 63 + j, 408, 66 + j)
  p(bone, 405, 63 + j, 408, 55 + j, 413, 50 + j, 409, 64 + j)
  p(ivory, 405, 63 + j, 408, 55 + j, 413, 50 + j, 408, 62 + j)
  chain(bronze, 403, 63 + j, 408, 65 + j, 412, 64 + j)
  chain(gold, 404, 62 + j, 408, 64 + j, 412, 63 + j)
  l(404, 62 + j, 406, 63 + j, rim)
  d(407, 70 + j, lime)
}

export function orc(g, t) {
  const f = Math.round(t * 96) % 96
  const envelope = (a, b, c, d) => Math.max(0, Math.min(1, (f - a) / (b - a), (d - f) / (d - c)))
  const cast = envelope(22, 28, 39, 47)
  const laugh = envelope(64, 69, 82, 91)
  const bounce = 0.5 + 0.5 * Math.cos(((f - 69) * Math.PI) / 4)
  const breath = Math.sin((f * Math.PI) / 24)
  const x = Math.round(-2 * cast + 3 * laugh)
  const y = Math.round(breath - 2 * cast - laugh * (1 + 3 * bounce))
  shoulders(g, Math.round(breath - laugh * bounce))
  mane(g, x, y, Math.round(2 * Math.cos(((f + 6) * Math.PI) / 24) - laugh * bounce))
  const blink = (f >= 11 && f <= 12) || (f >= 53 && f <= 54)
  face(g, x, y, Number(f >= 34 && f < 53), Math.round(cast * 4 + laugh), blink || laugh > 0.4)
  grin(g, x, y, Math.round(laugh * (1 + 4 * bounce)))
}
