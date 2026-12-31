#!/usr/bin/env node
/*
Turn one photo into a two-colour picture, so an ordinary free photo looks chosen. Needs ImageMagick (magick).

    node treat_photo.mjs IN OUT.png engrave|halftone|dither INK PAPER [WIDTH]
    node treat_photo.mjs house.jpg house.png engrave '#17324d' '#f3efe4' 1600

engrave: wavy lines that thicken in the shade. halftone: print dots. dither: old-screen squares.
Pick a photo with a clear outline and a plain background. Keep small text off the result.
*/
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const [src, out, kind, ink, paper, wide = '1600'] = process.argv.slice(2);
const colour = /^#[0-9a-f]{6}$/i, w = Number(wide);
if (!/^(engrave|halftone|dither)$/.test(kind) || !colour.test(ink) || !colour.test(paper) || !(w >= 100 && w <= 4000)) {
  console.error(readFileSync(fileURLToPath(import.meta.url), 'utf8').match(/\/\*\n([\s\S]*?)\*\//)[1]);
  process.exit(2);
}
const magick = (args, input) => execFileSync('magick', args, { input, maxBuffer: 1 << 30 });
const S = 2, h = Math.round(w * Number(magick([`${src}[0]`, '-auto-orient', '-format', '%[fx:h/w]', 'info:'])));
const W = w * S, H = h * S;
const grey = magick([`${src}[0]`, '-auto-orient', '-background', paper, '-alpha', 'remove', '-colorspace', 'Gray', '-resize', `${W}x${H}!`, '-auto-level', '-sigmoidal-contrast', '4x50%', '-depth', '8', 'gray:-']);
const mark = Buffer.alloc(grey.length), step = (kind === 'engrave' ? 9 : 7) * S;
const wrap = v => ((v % step) + step) % step - step / 2;
const light = c => [1, 3, 5].reduce((sum, i, n) => sum + parseInt(c.slice(i, i + 2), 16) * [0.299, 0.587, 0.114][n], 0);
const negative = light(ink) > light(paper); // light ink on a dark ground draws the light parts
const grid = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const at = y * W + x, dark = negative ? grey[at] / 255 : 1 - grey[at] / 255;
  let on;
  if (kind === 'engrave') {
    const bent = y + Math.sin(x / (70 * S) + y / (260 * S)) * 6 * S + dark * 5 * S;
    on = Math.abs(wrap(bent)) / (step / 2) < Math.max(0.06, dark * 1.05);
  } else if (kind === 'halftone') {
    on = dark > 0.06 && Math.hypot(wrap((x + y) * Math.SQRT1_2), wrap((x - y) * Math.SQRT1_2)) < Math.sqrt(dark) * step * 0.72;
  } else {
    const c = 3 * S;
    on = dark > (grid[(Math.floor(y / c) % 4) * 4 + Math.floor(x / c) % 4] + 0.5) / 16;
  }
  mark[at] = on ? 0 : 255;
}
magick(['-size', `${W}x${H}`, '-depth', '8', 'gray:-', '-resize', `${w}x${h}`, '+level-colors', `${ink},${paper}`, out], mark);
console.log(`${out} ${w}x${h}`);
