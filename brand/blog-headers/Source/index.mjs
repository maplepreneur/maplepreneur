import fs from 'node:fs'
import { execFileSync as run } from 'node:child_process'
const entries = JSON.parse(fs.readFileSync('Source/tags.json')).sort(([a], [b]) => a.localeCompare(b, 'en-CA'))
const sheet = [
  '<svg width="1600" height="2684" viewBox="0 0 1600 2684" xmlns="http://www.w3.org/2000/svg"><title>Maplepreneur blog headers</title><rect width="1600" height="2684" fill="#221F22"/>',
]
const rect = (x, y, w, h, c) =>
  sheet.push('<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + c + '"/>')
const text = (x, y, size, value, color = '#FCFCFA', weight = 'bold', align = 'start') =>
  sheet.push(
    '<text x="' +
      x +
      '" y="' +
      y +
      '" fill="' +
      color +
      '" font-size="' +
      size +
      '" font-family="Dank Mono" text-anchor="' +
      align +
      '" font-weight="' +
      weight +
      '">' +
      value +
      '</text>',
  )
function place(f, x, y, scale = 1) {
  const data = fs.readFileSync(f, 'utf8')
  const content = data
    .replace(/^.*?<svg[^>]*>/s, '')
    .replaceAll(/<title>.*?<\/title>/gs, '')
    .replace(/<\/svg>.*$/s, '')
  sheet.push(
    '<g shape-rendering="crispEdges" transform="translate(' +
      x +
      ',' +
      y +
      ') scale(' +
      scale +
      ')">' +
      content +
      '</g>',
  )
}
place('Source/SVG/Maple-Leaf.svg', 46, 20, 2)
text(126, 66, 40, 'Maplepreneur')
text(458, 65, 35, '//', '#FFD866')
text(518, 65, 35, 'Blog headers')
text(1552, 63, 24, entries.length + ' tags', '#C1C0C0', 'normal', 'end')
rect(48, 99, 1504, 2, '#454146')
for (const [i, [name, icon]] of entries.entries()) {
  const x = 48 + (i % 3) * 512,
    y = 124 + Math.floor(i / 3) * 228
  const file = 'SVG/Maple-Tag-' + name.replaceAll(' ', '').replace('RubyonRails', 'RubyOnRails') + '.svg'
  rect(x - 1, y - 1, 482, 162, '#454146')
  place(file, x, y)
  place('Source/SVG/Maple-' + icon + '.svg', x, y + 171)
  text(x + 44, y + 196, 25, name)
}
rect(48, 2627, 1504, 2, '#454146')
text(48, 2664, 19, '© 2026 Maplepreneur™', '#C1C0C0', 'normal')
for (const [i, c] of ['#FF6188', '#FC9867', '#FFD866', '#A9DC76', '#78DCE8', '#AB9DF2'].entries())
  rect(1432 + 21 * i, 2649, 15, 15, c)
sheet.push('</svg>')
run('rsvg-convert', ['-o', 'Header-Index.png'], { input: sheet.join('\n') })
