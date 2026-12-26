// Each dot is a note. A spark follows a backlink, then the new note fans out
// its own group of neighbours. Keep the same network for all 96 frames.
import { mix, W, H } from './grid.mjs'

const tau = 2 * Math.PI
const phase = (time) => time - Math.floor(time)
const bound = (x) => Math.min(1, Math.max(0, x))
const ease = (v) => bound(v) ** 2 * (3 - 2 * bound(v))
const colors = ['#71e1ed', '#ff5279', '#ffcc65', '#a993ff', '#85ebac', '#fa9368']
const cream = '#fff7d9'
const ink = '#191528'
const cx = 344,
  cy = 80
// Clockwise around the mark, then smaller groups taper off towards the title.
const hubs = [
  [262, 48, 0],
  [308, 22, 1],
  [366, 16, 3],
  [410, 37, 2],
  [448, 79, 0],
  [402, 120, 1],
  [346, 142, 4],
  [290, 125, 2],
  [243, 93, 3],
  [207, 40, 4],
  [178, 111, 1],
  [114, 69, 0],
  [68, 134, 3],
  [37, 26, 2],
]
export function graph(g, t) {
  t = phase(t)
  const { disk, line, pixel, rect, rnd, icon } = g
  const wave = Math.sin(2 * tau * t)
  rect(0, 0, W, H, ink)
  for (let i = 13; i > 0; i--) {
    const radius = i * 10 + 12 + Math.round(wave * 2)
    disk(cx, cy, radius, mix(ink, '#563e8d', (1 - i / 14) ** 1.6))
  }
  for (let i = 0; i < 470; i++) {
    const x = rnd(0, W - 1),
      y = rnd(0, H - 1),
      u = rnd(0, 95) / 96
    pixel(x, y, mix(g.get(x, y), '#c9c5fd', 0.12 + 0.16 * (1 + Math.sin(tau * (2 * t + u)))))
  }
  function spark(x, y, c, r) {
    line(x - r, y, x + r, y, c)
    line(x, y - r, x, y + r, c)
    pixel(x, y, cream)
  }
  // Stable anchors, with a few cross-links bridging the gaps between groups.
  const clusters = hubs.map(([x, y, c], i) => {
    const u = phase(t - i / 9 + 0.04)
    const age = phase(u + 0.1)
    const glow = Math.max(0, 1 - Math.abs(age - 0.1) * 8)
    return { x, y, i, u, glow, color: colors[c] }
  })
  for (const h of clusters) {
    const { x, y, i, color, glow } = h
    if (i < 9) {
      line(cx, cy, x, y, mix('#55457b', color, glow * 0.56))
      const v = ease((phase(h.u + 0.135) - 0.04) * 10)
      if (v > 0 && v < 1) spark(cx + v * (x - cx), cy + v * (y - cy), color, 2)
    }
    const bridges = { 8: [0, 9, 10], 9: [0, 10, 11], 10: [11, 12], 11: [12, 13], 13: [] }
    for (const j of bridges[i] ?? [i + 1]) {
      const b = clusters[j]
      line(x, y, b.x, b.y, mix('#463b65', color, glow * 0.44))
    }
  }
  // Generate the point layout before animating it so no branch changes the seed.
  const points = [...clusters]
  const dots = []
  const edges = []
  for (const h of clusters) {
    const turn = rnd(0, 359) / 360
    const count = h.i < 9 ? 20 : 10
    let children = 0
    for (let k = 0; k < count * 4 && children < count; k++) {
      const angle = (turn + k * 0.382) * tau
      const r = rnd(11, h.i < 9 ? 39 : 49)
      const x = h.x + Math.round(r * Math.cos(angle)),
        y = h.y + Math.round(r * Math.sin(angle))
      if (y < 1 || y > H - 2 || x < 1 || x > W - 2 || Math.hypot(x - cx, y - cy) < 54) continue
      const near = points.map((p) => ({ p, d: Math.hypot(p.x - x, p.y - y) })).sort((a, b) => a.d - b.d)
      if (near[0].d < 6) continue
      const c = rnd(0, 4) < 3 ? h.color : colors[rnd(0, 5)]
      const delay = 0.01 + r / 430 + rnd(0, 5) / 100
      const a = phase(h.u - delay)
      const growth = ease(a / 0.06) * ease((0.86 - a) / 0.11)
      const pop = Math.max(0, 1 - Math.abs(a - 0.062) * 22)
      const node = { x, y, color: c, growth, pop, r: rnd(1, 2), h }
      edges.push([h, node])
      for (const { p, d } of near.slice(0, 3)) if (d < 25 && p !== h) edges.push([p, node])
      points.push(node)
      dots.push(node)
      children++
    }
  }
  for (const [p, n] of edges) {
    const v = Math.min(p.growth ?? 1, n.growth)
    if (!v) continue
    const c = p === n.h ? mix('#594d82', n.color, n.pop * 0.65) : '#393551'
    line(p.x, p.y, p.x + v * (n.x - p.x), p.y + v * (n.y - p.y), c)
  }
  for (const { x, y, r, color, growth, pop } of dots) {
    if (growth === 0) continue
    const size = Math.round(growth * r + pop * 1.6)
    if (pop > 0.6) spark(x, y, mix('#604c88', color, pop * 0.8), size + 2)
    disk(x, y, size, mix('#44365c', color, growth))
    if (size > 1) pixel(x - 1, y - 1, mix(color, cream, 0.75))
  }
  for (const { x, y, glow, color, i } of clusters) {
    const r = (i < 9 ? 5 : 3) + Math.round(2 * glow)
    disk(x, y, r + 2, ink)
    disk(x, y, r + 1, mix('#47356b', color, 0.5 + glow * 0.5))
    disk(x, y, r, mix(color, ink, 0.45))
    disk(x, y - 1, r - 1, mix(color, cream, glow * 0.55))
    rect(x - 2, y - 3, 2, 2, cream)
  }
  const y = cy - 48 + Math.round(2 * wave)
  icon('Obsidian', cx - 48, y, 96)
  for (const [dx, dy, q] of [
    [37, 14, 0],
    [-34, 74, 0.31],
    [13, 1, 0.62],
  ]) {
    const length = Math.round(5 * Math.max(0, 1 - Math.abs(phase(t * 2 + q) - 0.5) * 6))
    if (length) spark(cx + dx, y + dy, '#a5f6ff', length)
  }
}
