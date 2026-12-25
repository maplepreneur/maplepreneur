import { W, H, mix } from './grid.mjs'

// The terminal sits in front of the skyline. Keep the sunset to its left.
export function twilight(g, t) {
  const { rect, pixel, rnd, choose, disk } = g
  const wave = (phase, speed = 1) => Math.cos(Math.PI * 2 * (t * speed + phase))
  const gold = '#ffd866',
    pink = '#ff6188',
    cream = '#fff7d9'
  const sky = ['#201937', '#433269', '#98508b', '#fa786f', '#ffb86a']
  for (let y = 0; y < 100; y += 4) {
    const i = Math.floor(y / 25)
    rect(0, y, W, 4, mix(sky[i], sky[i + 1], (y % 25) / 25))
  }
  for (let i = 0; i < 119; i++) {
    const x = rnd(0, W - 1),
      y = rnd(2, 42)
    const pulse = (wave(i * 0.183, 2) + 1) / 2
    const light = mix('#635083', i % 2 ? '#ab9df2' : cream, pulse)
    if (i % 9 === 0 && pulse > 0.7) {
      rect(x - 1, y, 3, 1, light)
      rect(x, y - 2, 1, 5, light)
    }
    pixel(x, y, light)
  }
  for (const [radius, color] of [
    [25, '#f17977'],
    [18, '#ff8a64'],
    [14, '#ffad6b'],
    [11, '#ffec9b'],
  ])
    disk(195, 77, radius, color)
  rect(175, 79, 40, 1, '#ffa164')
  rect(179, 82, 32, 2, '#ff936b')

  // Long banks of stepped, coral-edged evening cloud.
  for (const [x, y, w] of [
    [0, 46, 68],
    [91, 28, 38],
    [129, 59, 46],
    [211, 43, 33],
    [258, 65, 70],
    [366, 42, 91],
    [438, 64, 49],
    [215, 72, 22],
  ]) {
    const u = x + Math.round(3 * wave(x * 0.03))
    const base = mix('#433264', '#c25979', y / 90)
    for (let i = -w; i < w; i += 4) {
      const height = 2 * Math.round((1 - Math.abs(i) / w) * (4 + 2 * Math.sin(i / 7) + rnd(0, 2)))
      rect(u + i, y - height, 4, height, base)
      if (i % 3) rect(u + i, y, 4, 1, mix(base, '#ffab77', 0.64))
    }
    rect(u - w - 14, y + 4, w, 1, base)
    rect(u - w - 21, y + 4, 4, 1, base)
  }

  function beacon(x, y) {
    const on = wave(x / 23, 4) > 0.45
    rect(x - 1, y, 3, 1, on ? pink : '#a54764')
    pixel(x, y - 1, on ? cream : '#d85466')
  }
  // Distant towers in the haze.
  for (let x = -1; x < W; x += 8) {
    const y = rnd(85, 98)
    rect(x, y, rnd(6, 13), H - y, choose(['#a95879', '#a5577f', '#c76778']))
    rect(x + 3, y - 3, 4, 5, '#a95879')
  }
  // The narrow observation deck and antenna break the silhouette.
  const tower = '#49315c'
  rect(155, 28, 1, 77, tower)
  rect(154, 43, 3, 70, tower)
  rect(153, 68, 5, 42, tower)
  rect(150, 57, 11, 6, tower)
  rect(148, 59, 15, 3, tower)
  rect(149, 59, 13, 1, gold)
  rect(152, 52, 7, 4, tower)
  beacon(155, 28)

  function building(x, y, w, wall, close = false) {
    const shade = mix(wall, '#150f24', 0.45)
    const side = Math.floor(w / 4)
    const rim = mix(wall, '#ff8975', 0.46)
    rect(x, y, w, H - y, wall)
    rect(x + w - side, y, side, H - y, shade)
    rect(x, y, w - side, 1, rim)
    rect(x, y + 1, 1, 15, rim)
    rect(x + 2, y - 3, w >> 1, 3, shade)
    const step = close ? 7 : 5
    for (let v = y + 4; v < H; v += step) {
      const row = choose(['#ffaf83', gold, '#e99380', '#93c6de'])
      for (let u = x + 3; u < x + w - side - 1; u += step) {
        const color = rnd(0, 5) < 2 ? row : mix(wall, '#9785cd', 0.18)
        rect(u, v, step - 2, step - 3, color)
        pixel(u, v, mix(color, wall, 0.3))
      }
      rect(x + w - side + 1, v, side - 2, step - 3, rnd(0, 6) ? wall : row)
    }
    if (w >= 22 && y < 106 && x % 5) {
      rect(x + 6, y - 16, 1, 14, shade)
      rect(x + 10, y - 9, 1, 7, shade)
      beacon(x + 6, y - 16)
    }
  }
  for (let x = 0; x < W; x += 14)
    building(x, rnd(89, 112), rnd(13, 20), choose(['#593861', '#77446b', '#68416d']))
  for (const [x, y, w] of [
    [-5, 65, 33],
    [25, 109, 39],
    [63, 79, 25],
    [88, 110, 27],
    [113, 83, 28],
    [140, 116, 38],
    [173, 106, 23],
    [209, 68, 30],
    [233, 85, 29],
    [262, 106, 39],
    [299, 92, 41],
    [339, 76, 29],
    [366, 102, 41],
    [405, 97, 34],
    [437, 103, 31],
    [464, 73, 27],
  ])
    building(x, y, w, choose(['#362849', '#2c2545', '#302a51']), true)
  for (let x = -7; x < W; x += 34) building(x, rnd(128, 153), 36, '#1b172e', true)
}
