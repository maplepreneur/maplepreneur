// Eight seconds in the OpenCode terminal. The shell is framed for the right-hand crop.
import { mix } from './grid.mjs'
import { twilight } from './twilight.mjs'

// Hand-lettered 5 × 7 cells. One column per number, top pixel in the low bit.
const font = {
  ' ': [0, 0, 0, 0, 0],
  '.': [0, 96, 96, 0, 0],
  ',': [0, 80, 48, 0, 0],
  '-': [8, 8, 8, 8, 8],
  '+': [8, 8, 62, 8, 8],
  '/': [32, 16, 8, 4, 2],
  '~': [8, 4, 8, 16, 8],
  '(': [0, 28, 34, 65, 0],
  ')': [0, 65, 34, 28, 0],
  $: [36, 42, 127, 42, 18],
  '·': [0, 0, 8, 0, 0],
  1: [0, 66, 127, 64, 0],
  2: [98, 81, 73, 73, 70],
  3: [34, 65, 73, 73, 54],
  8: [54, 73, 73, 73, 54],
  9: [6, 73, 73, 41, 30],
  A: [126, 9, 9, 9, 126],
  B: [127, 73, 73, 73, 54],
  E: [127, 73, 73, 73, 65],
  F: [127, 9, 9, 9, 1],
  K: [127, 8, 20, 34, 65],
  R: [127, 9, 25, 41, 70],
  a: [32, 84, 84, 84, 120],
  b: [127, 72, 68, 68, 56],
  c: [56, 68, 68, 68, 32],
  d: [56, 68, 68, 72, 127],
  e: [56, 84, 84, 84, 24],
  f: [8, 126, 9, 1, 2],
  g: [12, 82, 82, 82, 62],
  h: [127, 8, 4, 4, 120],
  i: [0, 68, 125, 64, 0],
  j: [32, 64, 68, 61, 0],
  k: [127, 16, 40, 68, 0],
  l: [0, 65, 127, 64, 0],
  m: [124, 4, 120, 4, 120],
  n: [124, 8, 4, 4, 120],
  o: [56, 68, 68, 68, 56],
  p: [126, 18, 18, 18, 12],
  q: [12, 18, 18, 18, 126],
  r: [124, 8, 4, 4, 8],
  s: [72, 84, 84, 84, 32],
  t: [4, 63, 68, 64, 32],
  u: [60, 64, 64, 32, 124],
  v: [28, 32, 64, 32, 28],
  w: [60, 64, 56, 64, 60],
  x: [68, 40, 16, 40, 68],
  y: [14, 80, 80, 80, 62],
  z: [68, 100, 84, 76, 68],
}
const paper = '#fcfcfa',
  blue = '#81a2ff',
  muted = '#b0a9be',
  gold = '#ffd866'
const green = '#a9dc76',
  pink = '#ff6188',
  ink = '#14131a',
  pane = '#2b2931'
const smooth = (n, a, b) => {
  const x = Math.max(0, Math.min(1, (n - a) / (b - a)))
  return x * x * (3 - 2 * x)
}

// OpenCode's two-tone terminal wordmark on its native 39 × 7 grid.
// Reference: https://opencode.ai/brand
function wordmark(rect, y, size) {
  const left = Math.round(346 - (39 * size) / 2)
  for (const [i, char] of [...'opencode'].entries()) {
    const x = left + i * 5 * size
    const paint = (u, v, w, h, color) => {
      const px = Math.round(x + u * size),
        py = Math.round(y + v * size)
      rect(px, py, Math.round(x + (u + w) * size) - px, Math.round(y + (v + h) * size) - py, color)
    }
    const color = i < 4 ? '#aeaeae' : '#eeeeee'
    paint(0, 1, char === 'n' ? 3 : 4, 1, color)
    paint(0, 2, 1, char === 'p' ? 5 : 4, color)
    if (char !== 'c') paint(3, char === 'd' ? 0 : 2, 1, char === 'd' ? 6 : char === 'e' ? 1 : 4, color)
    if (char === 'e') paint(1, 3, 3, 1, color)
    if (char !== 'n') paint(1, 5, 3, 1, color)
    const e = char === 'e'
    paint(1, e ? 4 : 3, e || char === 'c' ? 3 : 2, e ? 1 : char === 'n' ? 3 : 2, '#4b4b4b')
  }
}

export function openCode(g, t) {
  twilight(g, t)
  const { rect, line, pixel } = g
  const frame = Math.round((t % 1) * 96)
  const enter = smooth(frame, 28, 35),
    reset = smooth(frame, 90, 96)
  const session = enter - reset
  const prompt = 'Add tag search'
  function type(x, y, str, color = paper, scale = 1) {
    for (const char of str) {
      if (!font[char]) throw new Error('Missing terminal glyph ' + char)
      const baseline = y + ('gpqy'.includes(char) ? scale : 0)
      font[char].forEach((column, i) => {
        for (let j = 0; j < 7; j++)
          if (column & (1 << j)) rect(x + i * scale, baseline + j * scale, scale, scale, color)
      })
      x += 6 * scale
    }
    return x
  }
  function shell(x, y, w, h, color) {
    rect(x + 3, y, w - 6, h, color)
    rect(x + 1, y + 1, w - 2, h - 2, color)
    rect(x, y + 3, w, h - 6, color)
  }
  shell(240, 13, 217, 132, '#171123')
  shell(237, 9, 218, 132, '#100e18')
  shell(238, 10, 216, 129, '#79647f')
  shell(239, 11, 214, 127, ink)
  rect(240, 13, 212, 14, '#302939')
  rect(242, 12, 208, 1, '#514352')
  rect(240, 27, 212, 1, '#403849')
  for (const [i, color] of [pink, gold, green].entries()) {
    const x = 246 + i * 8
    rect(x, 18, 5, 3, color)
    rect(x + 1, 17, 3, 5, color)
    pixel(x + 1, 18, paper)
  }
  if (session < 0.32) type(304, 16, '~/maplepreneur', mix('#e7dde9', '#302939', session * 3))
  // Branch icon and branch name.
  line(413, 17, 413, 22, muted)
  line(413, 21, 417, 17, muted)
  for (const [x, y] of [
    [413, 17],
    [417, 17],
    [413, 22],
  ])
    rect(x - 1, y - 1, 3, 2, muted)
  type(422, 16, 'main', muted)
  wordmark(rect, 33 - 20 * session, 4 - 2 * session)

  // The prompt becomes the first user message as the tool log opens below it.
  const top = Math.round(68 - 35 * session)
  const height = Math.round(44 - 20 * session)
  rect(249, top, 194, height, pane)
  rect(249, top, 3, height, blue)
  rect(249, top + height, 194, 1, '#3c3746')
  if (frame < 5 || frame >= 92) {
    type(259, top + 7, 'Ask anything...', '#a39caf', 2)
    rect(257, top + 6, 2, 16, blue)
  } else {
    const keys = [5, 6, 7, 9, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22]
    const count = keys.filter((f) => f <= frame).length
    const x = type(259, top + 7 - Math.round(2 * session), prompt.slice(0, count), paper, 2)
    if (frame < 24 || (frame >= 28 && frame < 30)) rect(x, top + 6, 4, 16, blue)
  }
  // Keep the current agent and model visible throughout the build.
  const footer = Math.round(98 + 25 * session)
  if (session > 0.3) {
    rect(249, footer - 5, 194, 15, pane)
    rect(249, footer - 5, 3, 15, blue)
  }
  type(259, footer, 'Build', blue)
  type(291, footer, '·', muted)
  type(299, footer, 'Kimi K3.2 Flash', paper)
  if (!session) {
    type(249, 121, 'shift+tab')
    type(309, 121, 'agents', muted)
    type(355, 121, 'ctrl+p')
    type(397, 121, 'commands', muted)
  }
  if (frame < 35 || frame > 90) return
  const finished = frame >= 78
  if (finished) {
    line(427, footer + 3, 430, footer + 6, green)
    line(430, footer + 6, 436, footer, green)
  } else {
    for (let i = 0; i < 8; i++) {
      const intensity = (1 + Math.cos((frame / 12 - i / 8) * 2 * Math.PI)) / 2
      rect(402 + 5 * i, footer + 1, 3, 5, mix('#41384f', blue, intensity))
    }
  }

  // Scroll the patch up as the build and test commands arrive.
  const scroll = Math.round(62 * smooth(frame, 58, 64))
  function tool(y, label, sign, color) {
    if (y < 60 || y > 108) return
    type(274, y, label)
    line(259, y + 3, 268, y + 3, color)
    const tip = sign === 1 ? 268 : 259
    for (const dy of [-3, 3]) line(tip, y + 3, tip - sign * 3, y + 3 + dy, color)
  }
  tool(62 - scroll, 'Read tags.js', 1, '#78dce8')
  if (frame >= 41) {
    tool(75 - scroll, 'Edit tags.js', -1, '#ab9df2')
    if (scroll <= 15) {
      type(400, 75 - scroll, '+1', green)
      type(420, 75 - scroll, '-1', pink)
    }
  }
  const lines = ['- show(tags)', '+ show(filter(tags, query))']
  lines.forEach((str, i) => {
    const y = 86 + 14 * i - scroll
    if (frame < 45 + i * 3 || y < 58) return
    rect(254, y, 189, 13, i ? '#22362b' : '#3a222f')
    type(259, y + 3, str, i ? green : '#ff809b')
  })
  function command(y, label, passed) {
    type(259, y, '$', gold)
    type(274, y, label)
    if (passed) {
      line(426, y + 3, 429, y + 6, green)
      line(429, y + 6, 435, y, green)
    } else {
      rect(425 + (frame % 4) * 3, y + 2, 3, 3, blue)
    }
  }
  if (scroll >= 20) command(124 - scroll, 'npm run build', frame >= 70)
  if (frame >= 70) command(75, 'npm test', finished)
  if (finished) {
    const y = 87
    rect(250, y - 4, 193, 28, '#20352a')
    for (let k = 0; k < 3; k++) {
      line(256, y + 8 + k, 260, y + 12 + k, green)
      line(260, y + 12 + k, 268, y + 4 + k, green)
    }
    type(274, y + 3, '8 tests passed', green, 2)
  }
}
