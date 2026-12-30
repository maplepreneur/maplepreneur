import { observatory, skyCastle, cli } from './ecosystem.mjs'
import { hemocortex } from './hemocortex.mjs'
import { vampiric } from './vampiric.mjs'
import { blood } from './blood.mjs'
import { family } from './family.mjs'
import { graph } from './graph.mjs'
import { pastimes } from './pastimes.mjs'
import { office } from './office.mjs'
import { openCode } from './opencode.mjs'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { execFileSync as run } from 'node:child_process'
import { grid, W, H, rgb } from './grid.mjs'
import { story } from './stories.mjs'
import { workshop } from './workshop.mjs'
const here = path.dirname(fileURLToPath(import.meta.url))
const output = path.dirname(here)
const tags = JSON.parse(fs.readFileSync(path.join(here, 'tags.json')))
const sprites = path.resolve(process.env.MAPLE_SVG || path.join(here, 'SVG'))
const crafted = ['factory', 'rails', 'market', 'library', 'clinic', 'hatch', 'lighthouse', 'launch']
// Accept the original OpenCode scene key in existing build commands.
const selected = process.argv.slice(2).map((key) => (key === 'hex' ? 'opencode' : key))
for (const dir of ['PNG', 'WebP', 'SVG', 'Desktop', 'Loops', 'Wallpapers', 'Motion'])
  fs.mkdirSync(path.join(output, dir), { recursive: true })
for (const [i, [title, , kind, , alt]] of tags.entries()) {
  if (selected.length && !selected.includes(kind)) continue
  const name = 'Maple-Tag-' + title.replaceAll(' ', '').replace('RubyonRails', 'RubyOnRails')
  console.log(name)
  function draw(t) {
    // The original Vampiric clock tower moved to Web. Keep its exact skyline.
    const seedIndex = kind === "vampiric-web" ? 30 : i
    const g = grid(228 + seedIndex * 611, sprites)
    if (['hearthstone', 'cooking', 'chess', 'poker', 'starcraft'].includes(kind)) pastimes(g, kind, t)
    else if (kind === 'vampiric-web') vampiric(g, t)
    else if (kind === 'vampiric') observatory(g, t)
    else if (kind === 'vampiric-cloud') skyCastle(g, t)
    else if (kind === 'vampiric-cli') cli(g, t)
    else if (kind === 'hemocortex') hemocortex(g, t)
    else if (kind === 'blood') blood(g, t)
    else if (kind === 'bots') office(g, t)
    else if (kind === 'opencode') openCode(g, t)
    else if (crafted.includes(kind)) workshop(g, kind, t)
    else if (kind === 'home') family(g, t)
    else if (kind === 'crystal') graph(g, t)
    else story(g, kind, t)
    return g
  }
  const g = draw(0)
  g.exportScene(output, name, alt)
  if (process.env.STILLS_ONLY) continue
  const raw = rgb(g)
  if (!raw.equals(rgb(draw(1)))) throw Error('Loop seam error in ' + name)
  const fps = 12
  const frames = [raw]
  for (let j = 1; j < 8 * fps; j++) frames.push(rgb(draw(j / (8 * fps))))
  if (!frames.some((f) => !f.equals(raw))) throw Error('Missing animation: ' + name)
  // 3:1 web loop and editing master, plus a subject-centred 16:9 crop.
  const file = (dir, ext) => path.join(output, dir, name + ext)
  const movie = [
    '-an',
    '-c:v',
    'libx264',
    '-preset',
    'veryfast',
    '-crf',
    '15',
    '-threads',
    '3',
    '-pix_fmt',
    'yuv420p',
    '-movflags',
    '+faststart',
  ]
  run(
    'ffmpeg',
    [
      '-loglevel',
      'error',
      '-y',
      '-f',
      'rawvideo',
      '-pix_fmt',
      'rgb24',
      '-s',
      '480x160',
      '-r',
      String(fps),
      '-i',
      'pipe:0',
      '-filter_threads',
      '2',
      '-vf',
      'scale=1440:480:flags=neighbor,setsar=1',
      '-an',
      '-c:v',
      'libaom-av1',
      '-threads',
      '3',
      '-row-mt',
      '1',
      '-cpu-used',
      '7',
      '-crf',
      '20',
      '-pix_fmt',
      'yuv444p',
      '-loop',
      '0',
      file('Motion', '-Loop.avif'),
      '-vf',
      'scale=1920:640:flags=neighbor,setsar=1',
      ...movie,
      file('Loops', '-Loop.mp4'),
      '-vf',
      'crop=284:160:186:0,scale=1920:1080:flags=neighbor,setsar=1',
      ...movie,
      file('Wallpapers', '-Desktop.mp4'),
      '-vf',
      'crop=284:160:186:0,scale=3840:2160:flags=neighbor,setsar=1',
      '-frames:v',
      '1',
      '-threads',
      '1',
      '-update',
      '1',
      file('Desktop', '-Desktop.png'),
    ],
    { input: Buffer.concat(frames) },
  )
}
