// Run from this directory. Supply a folder containing the still and motion icon and a JSON brief.
import fs from 'node:fs'
import path from 'node:path'
import { execFileSync as run } from 'node:child_process'
const { lines, slug, icon, background, accent } = JSON.parse(fs.readFileSync(process.argv[3] || 'post.json'))
if (
  !/^[a-zA-Z0-9-]+$/.test(slug) ||
  !/^[a-zA-Z0-9]+$/.test(icon) ||
  ![background, accent].every((c) => /^#[a-f0-9]{6}$/i.test(c))
)
  throw Error('Check slug, icon and colours.')
if (lines.length > 4 || lines.length < 1) throw Error('Use one to four short title lines.')
const media = process.argv[2] || '.'
const esc = (s) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
const name = '../Maple-Post-' + slug
const still = path.join(media, 'Maple-' + icon + '.png'),
  gif = path.join(media, 'Maple-' + icon + '-Motion.gif')
for (const social of [false, true]) {
  const [w, h, x, ix, size, maxFont] = social ? [1200, 630, 65, 827, 320, 72] : [1920, 640, 92, 1328, 480, 114]
  const f = Math.floor(
    Math.min(
      maxFont,
      (ix - x - 32) / (0.61 * Math.max(...lines.map((s) => s.length))),
      (h * 0.84) / (1.17 * lines.length),
    ),
  )
  const text = lines
    .map(
      (s, i) =>
        '<text font-family="Dank Mono" font-weight="bold" font-size="' +
        f +
        '" x="' +
        x +
        '" y="' +
        Math.round(h * 0.5 + f * (0.34 + 1.15 * (i - (lines.length - 1) / 2))) +
        '" fill="' +
        (i === lines.length - 1 ? accent : '#FCFCFA') +
        '">' +
        esc(s) +
        '</text>',
    )
    .join('')
  const svg =
    '<svg xmlns="http://www.w3.org/2000/svg" width="' +
    w +
    '" height="' +
    h +
    '"><rect width="100%" height="100%" fill="' +
    background +
    '"/>' +
    text +
    '</svg>'
  const base = social ? 'social' : 'banner'
  fs.writeFileSync(base + '.svg', svg)
  run('rsvg-convert', ['-o', base + '.png', base + '.svg'])
  run('magick', [
    base + '.png',
    '(',
    still,
    '-sample',
    size + 'x' + size,
    ')',
    '-geometry',
    '+' + ix + '+' + (h - size) / 2,
    '-composite',
    '-strip',
    name + (social ? '-Social' : '') + '.png',
  ])
  if (!social) {
    run('ffmpeg', [
      '-v',
      'error',
      '-y',
      '-loop',
      '1',
      '-framerate',
      '25',
      '-t',
      '4',
      '-i',
      base + '.png',
      '-ignore_loop',
      '1',
      '-i',
      gif,
      '-filter_complex',
      '[1:v]fps=25,scale=' +
        size +
        ':' +
        size +
        ':flags=neighbor[icon];[0:v][icon]overlay=' +
        ix +
        ':' +
        (h - size) / 2 +
        ':format=rgb:eof_action=endall,format=yuv444p[art];[art]split=2[av][mp]',
      '-map',
      '[av]',
      '-an',
      '-c:v',
      'libaom-av1',
      '-crf',
      '14',
      '-cpu-used',
      '6',
      '-threads',
      '6',
      '-loop',
      '0',
      name + '-Loop.avif',
      '-map',
      '[mp]',
      '-an',
      '-c:v',
      'libx264',
      '-pix_fmt',
      'yuv420p',
      '-crf',
      '14',
      '-movflags',
      '+faststart',
      name + '-Loop.mp4',
    ])
  }
  fs.unlinkSync(base + '.png')
}
