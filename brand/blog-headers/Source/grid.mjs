// Wide companion to the 128-cell Night Posts scenes. Each mark is a hard grid cell.
// Keep SVG rows editable by palette. No image interpolation, fonts or external resources.
import fs from 'node:fs'
import path from 'node:path'
import { execFileSync as run } from 'node:child_process'
const marks = new Map()
export const W = 480,
  H = 160
export const mix = (a, b, t) => {
  t = Math.max(0, Math.min(t, 1))
  let color = '#'
  for (let i = 1; i <= 5; i += 2)
    color += Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t)
      .toString(16)
      .padStart(2, '0')
  return color
}

export function grid(seed, sprites) {
  const rows = Array.from({ length: H }, () => Array(W).fill('#1b1524'))
  function rnd(lo, hi) {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0
    return lo + Math.floor(((hi - lo + 1) * seed) / 4294967296)
  }
  const choose = (arr) => arr[rnd(0, arr.length - 1)]
  const get = (x, y) => rows[Math.round(y)]?.[Math.round(x)] ?? '#1B1524'
  const layer = (ox = 0, oy = 0) => {
    function pixel(x, y, color) {
      x = Math.round(x) + ox
      y = Math.round(y) + oy
      if (x >= 0 && x < W && y >= 0 && y < H) rows[y][x] = color
    }
    function rect(x, y, w, h, c) {
      x = Math.round(x) + ox
      y = Math.round(y) + oy
      for (let j = Math.max(0, y); j < Math.min(H, y + Math.round(h)); j++)
        if (x < W && x + w > 0) rows[j].fill(c, Math.max(0, x), Math.min(W, x + Math.round(w)))
    }
    function line(x, y, X, Y, c) {
      const n = Math.max(Math.ceil(Math.abs(X - x)), Math.ceil(Math.abs(Y - y)), 1)
      for (let i = 0; i <= n; i++) pixel(x + ((X - x) * i) / n, y + ((Y - y) * i) / n, c)
    }
    function poly(pts, c) {
      const ys = pts.map((p) => p[1])
      for (let y = Math.ceil(Math.min(...ys)); y <= Math.max(...ys); y++) {
        const cuts = []
        pts.forEach(([x1, y1], i) => {
          const [x2, y2] = pts[(i + 1) % pts.length]
          if (y1 > y != y2 > y) cuts.push(x1 + ((x2 - x1) * (y - y1)) / (y2 - y1))
        })
        cuts.sort((a, b) => a - b)
        for (let i = 0; i < cuts.length; i += 2) line(cuts[i], y, cuts[i + 1], y, c)
      }
      pts.forEach(([x, y], i) => line(x, y, ...pts[(i + 1) % pts.length], c))
    }
    function disk(x, y, r, c) {
      for (let dy = -r; dy <= r; dy++) {
        const span = Math.floor(Math.sqrt(r * r - dy * dy))
        line(x - span, y + dy, x + span, y + dy, c)
      }
    }
    function icon(name, x, y, size) {
      const svg = path.join(sprites, 'Maple-' + name + '.svg')
      const data = fs.readFileSync(svg, 'utf8')
      const scale = Number(data.match(/viewBox="0 0 (\d+)/)[1])
      const factor = size / scale
      if (!Number.isInteger(factor)) throw new Error('Use an integer scale for ' + name)
      if (name === 'Leaf' || name === 'AllisonHealth') {
        // These brand marks use curves and compound paths. Sample each one once at grid size.
        if (!marks.has(name)) {
          // Strengthen only the monogram's hairlines when rasterising at 32 cells.
          const source = name === 'AllisonHealth'
            ? data.replace('stroke="none" fill="#006e68"', 'stroke="#006e68" stroke-width="3.5" stroke-linejoin="round" fill="#006e68"')
            : data
          const png = run('rsvg-convert', ['-w', '32', '-h', '32'], { input: source })
          marks.set(name, run('magick', ['png:-', '-depth', '8', 'rgba:-'], { input: png }))
        }
        const rgba = marks.get(name)
        for (let i = 0; i < 1024; i++)
          if (rgba[4 * i + 3])
            rect(
              x + (i % 32) * factor,
              y + Math.floor(i / 32) * factor,
              factor,
              factor,
              '#' + rgba.toString('hex', 4 * i, 4 * i + 3),
            )
        return
      }
      let count = 0
      for (const [, color, commands] of data.matchAll(/<path fill="(#[\da-f]{6})" d="([^"]+)"/gi)) {
        let cells = 0
        for (const [, u, v, w, h] of commands.matchAll(/M(\d+) (\d+)h(\d+)v(\d+)h-\d+z/g)) {
          rect(x + u * factor, y + v * factor, w * factor, h * factor, color)
          cells++
        }
        if (cells !== commands.split('M').length - 1) throw Error('Unexpected SVG path: ' + name)
        count += cells
      }
      if (!count) throw Error('Missing artwork: ' + name)
    }
    return { rect, line, poly, pixel, icon, disk, choose, rnd }
  }
  function exportScene(root, name, alt) {
    const paths = new Map()
    rows.forEach((row, y) => {
      for (let x = 0; x < W;) {
        const col = row[x].toLowerCase()
        if (!/^#[0-9a-f]{6}$/.test(col)) throw Error('Bad colour: ' + col)
        let end = x + 1
        while (end < W && row[end] === row[x]) end++
        paths.set(col, (paths.get(col) || '') + 'M' + x + ' ' + y + 'h' + (end - x) + 'v1H' + x + 'z')
        x = end
      }
    })
    const svg = path.join(root, 'SVG', name + '.svg'),
      png = path.join(root, 'PNG', name + '.png')
    const vectors = Array.from(paths, ([color, d]) => '<path fill="' + color + '" d="' + d + '"/>').join('\n')
    fs.writeFileSync(
      svg,
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 160" width="1920" height="640" shape-rendering="crispEdges"><title>' +
        alt +
        '</title>\n' +
        vectors +
        '\n</svg>\n',
    )
    run('rsvg-convert', ['-o', png, svg])
    run('magick', [
      png,
      '-define',
      'webp:lossless=true',
      '-quality',
      '100',
      path.join(root, 'WebP', name + '.webp'),
    ])
  }
  return { get, layer, exportScene, ...layer() }
}
export function rgb(g) {
  const buf = Buffer.alloc(W * H * 3),
    colors = new Map()
  let offset = 0
  for (let y = 0; y < H; y++)
    for (let x = 0; x < W; x++) {
      const c = g.get(x, y)
      if (!colors.has(c)) colors.set(c, parseInt(c.slice(1), 16))
      buf.writeUIntBE(colors.get(c), offset, 3)
      offset += 3
    }
  return buf
}
