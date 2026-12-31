#!/usr/bin/env node
/*
Open a page at five widths and fail on what is broken. It finds breakage, not ugliness.

    node page_check.mjs PAGE [--out DIR] [--root DIR] [--widths 320,390,768,1024,1440] [--wait MS]
                       [--allow TEXT ...] [--drawing CSS] [--needs-picture THING]
    node page_check.mjs --self-test

PAGE is a web address or a local .html file. A local file is served from its own folder on this computer only.
Use --root when the page loads files from a folder above it. Page scripts run, so open only pages you trust.

Fails on, at any width:
    sideways   the page scrolls sideways, or was laid out wider than the screen
    cut        words cut off by their box or by the edge of the screen
    tiny       words shown smaller than 12 px
    script     an uncaught error, or an error written to the console
    file       a file the page asked for that did not load
    picture    an image that did not load
    blank      nothing to see
    nothing    only with --needs-picture: a first screen with no picture on it
Only listed, never a fail: fields under 16 px on a phone (iPhones zoom in), tap areas under 24 px, words shortened
with "..." on purpose, a sign-in check answered 401 or 403, and pages too tall to capture whole.

--allow TEXT accepts a problem whose printed line holds TEXT.
Words inside web components (shadow DOM) are not read, so a page built from them can be called blank: check it by hand.
--drawing CSS names a drawn product window or poster, such as ".app-window". Words cut or tiny inside it are accepted.
Words cut inside aria-hidden or role="img" are accepted without it. All of these stay in the output as allowed.
It also prints how much of each first screen is picture: images, canvas, video, large drawings and --drawing pieces,
80 px or more each way. A gradient is not a picture.
--needs-picture THING names what the picture shows, such as "the laptop's own screen". It also saves
WIDTH-nowords.png, the first screen with its words hidden, to check that claim by eye: lines, waves and textures fail it.
Pictures: WIDTH-first.png (the first screen) and WIDTH-full.png (the whole page) in --out, or in a new temporary
folder. report.json beside them holds the same findings.

Needs Node 18+ and Playwright with a browser. It looks in the project, the global packages and the npx cache, and
falls back to an installed Chrome or Edge.
Exit codes: 0 nothing broken, 1 something is broken, 2 the check did not run, which is never a pass.
*/
import { createRequire } from 'node:module';
import { createServer } from 'node:http';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, realpathSync, rmSync, statSync, writeFileSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const WIDTHS = [320, 390, 768, 1024, 1440];
const HEIGHTS = { 320: 640, 390: 844, 768: 1024, 1024: 768, 1440: 900 };
const TALLEST = 15000;
const CLOSING = 'This finds breakage. It cannot tell you whether the page looks good: open the pictures, then get the outside look.';
const TYPES = { html: 'text/html', htm: 'text/html', css: 'text/css', js: 'text/javascript', mjs: 'text/javascript',
  json: 'application/json', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif',
  webp: 'image/webp', avif: 'image/avif', ico: 'image/x-icon', woff2: 'font/woff2', woff: 'font/woff', ttf: 'font/ttf',
  otf: 'font/otf', mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg', wasm: 'application/wasm' };

class CannotRun extends Error {}

/* ---------- finding a browser ---------- */

function playwrightPlaces() {
  const places = [path.join(process.cwd(), 'package.json')];
  try {
    places.push(path.join(execFileSync('npm', ['root', '-g'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(), 'x.js'));
  } catch { /* no npm: the other places still count */ }
  const cache = path.join(os.homedir(), '.npm', '_npx');
  if (existsSync(cache)) {
    const found = readdirSync(cache).map(d => path.join(cache, d, 'node_modules')).filter(existsSync);
    found.sort((a, b) => statSync(b).mtimeMs - statSync(a).mtimeMs);
    places.push(...found.map(d => path.join(d, 'x.js')));
  }
  return places;
}

async function openBrowser() {
  const tried = [];
  const kits = new Map();
  for (const place of playwrightPlaces()) {
    for (const name of ['playwright', '@playwright/test', 'playwright-core']) {
      try {
        const require = createRequire(place);
        const file = require.resolve(name);
        if (!kits.has(file)) kits.set(file, require(name).chromium);
      } catch { /* not here */ }
    }
  }
  if (!kits.size) throw new CannotRun('Playwright was not found. Run: npm install -D playwright && npx playwright install chromium');
  for (const options of [{}, { channel: 'chrome' }, { channel: 'msedge' }]) {
    for (const [file, chromium] of kits) {
      try { return await chromium.launch(options); } catch (error) {
        tried.push(`${file} ${options.channel || 'own browser'}: ${String(error.message).split('\n')[0]}`);
      }
    }
  }
  throw new CannotRun('Playwright is here but no browser started. Run: npx playwright install chromium\n  ' + tried.join('\n  '));
}

/* ---------- serving a local file ---------- */

async function locate(target, root) {
  if (/^https?:\/\//i.test(target)) return { url: target, close() {} };
  const file = path.resolve(target);
  if (!existsSync(file) || !statSync(file).isFile()) throw new CannotRun(`No such page: ${target}`);
  const base = realpathSync(root ? path.resolve(root) : path.dirname(file));
  const relative = path.relative(base, realpathSync(file));
  if (relative.startsWith('..') || path.isAbsolute(relative)) throw new CannotRun('The page is outside --root.');
  const server = createServer((request, response) => {
    try {
      const wanted = realpathSync(path.join(base, decodeURIComponent(new URL(request.url, 'http://x').pathname)));
      const at = statSync(wanted).isDirectory() ? path.join(wanted, 'index.html') : wanted;
      if (at !== base && !at.startsWith(base + path.sep)) throw new Error('outside');
      const body = readFileSync(at);
      response.writeHead(200, { 'content-type': TYPES[path.extname(at).slice(1).toLowerCase()] || 'application/octet-stream' });
      response.end(body);
    } catch { response.writeHead(404); response.end(); }
  });
  await new Promise((done, fail) => { server.once('error', fail); server.listen(0, '127.0.0.1', done); });
  const where = relative.split(path.sep).map(encodeURIComponent).join('/');
  return { url: `http://127.0.0.1:${server.address().port}/${where}`, close: () => { server.closeAllConnections?.(); server.close(); } };
}

/* ---------- measured inside the page ---------- */

function measure({ width, drawing }) {
  const found = [], notes = [];
  const root = document.documentElement;
  const css = el => getComputedStyle(el);
  const name = el => {
    const one = e => e.localName + (e.id ? '#' + e.id : [...e.classList].slice(0, 2).map(c => '.' + c).join(''));
    const parent = el.parentElement;
    return (el.id || el.classList.length || !parent || parent === document.body ? '' : one(parent) + ' > ') + one(el);
  };
  const words = s => { const t = s.replace(/\s+/g, ' ').trim(); return t.length > 40 ? t.slice(0, 40) + '…' : t; };
  const shown = el => el.checkVisibility({ opacityProperty: true, visibilityProperty: true, contentVisibilityAuto: true });
  const add = (kind, el, what, drawn = false) => found.push({ kind, where: el ? name(el) : 'page', what, drawn });
  const screen = root.clientWidth;
  const rootCuts = [root, document.body].some(el => el && /hidden|clip/.test(css(el).overflowX));

  // Boxes that hold an element: an absolute or fixed child escapes the ones that do not position it.
  function* holders(el) {
    let escaping = '';
    for (let at = el; at && at !== document.body && at !== root; at = at.parentElement) {
      const s = css(at);
      if (escaping && (s.transform !== 'none' || (escaping === 'absolute' && s.position !== 'static'))) escaping = '';
      if (escaping) continue;
      yield [at, s];
      if (s.position === 'absolute' || s.position === 'fixed') escaping = s.position;
    }
  }

  if (screen > width + 1) add('sideways', null, `laid out ${screen}px wide on a ${width}px screen; check the viewport meta tag`);
  const extra = root.scrollWidth - screen;
  if (extra > 1) {
    let worst = null, reach = screen + 1;
    for (const el of document.body.querySelectorAll('*')) {
      const right = el.getBoundingClientRect().right + scrollX;
      if (right <= reach + 0.5 || !shown(el)) continue;
      let held = false;
      for (const [box, s] of holders(el)) if (box !== el && s.overflowX !== 'visible') { held = true; break; }
      if (!held) { worst = el; reach = right; }
    }
    add('sideways', worst, `page scrolls ${extra}px sideways`);
  }

  // Endless motion (a ticker) crosses edges on purpose.
  const moving = new Set(document.getAnimations().filter(a => a.playState === 'running' &&
    a.effect?.getComputedTiming().iterations === Infinity).map(a => a.effect.target));
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let anyWords = false, shortened = 0;
  for (let node; (node = walker.nextNode());) {
    const el = node.parentElement;
    if (!/[\p{L}\p{N}]/u.test(node.data) || el.closest('script,style,noscript,template,title,desc') || !shown(el)) continue;
    const range = document.createRange();
    range.selectNodeContents(node);
    const lines = [...range.getClientRects()].filter(r => r.width > 0.5 && r.height > 0.5);
    if (!lines.length) continue;
    const s = css(el);
    let size = parseFloat(s.fontSize);
    const inSvg = el.ownerSVGElement;
    if (inSvg) { const m = el.getScreenCTM?.(); if (m) size *= Math.hypot(m.a, m.b); }
    else {
      let block = el;
      while (block && !block.offsetWidth) block = block.parentElement;
      if (block) { const scale = block.getBoundingClientRect().width / block.offsetWidth; if (scale > 0 && scale < 0.98 && !/matrix3d/.test(css(block).transform)) size *= scale; }
    }

    let hiddenOnPurpose = s.clip.startsWith('rect') || /inset\((50|100)%/.test(s.clipPath);
    let cut = null, softened = false, scrollX_ = false, scrollY_ = false, ticker = false;
    let visible = lines.map(r => ({ l: r.left, r: r.right, t: r.top, b: r.bottom }));
    for (const [box, bs] of holders(el)) {
      if (moving.has(box)) ticker = true;
      if (bs.display === 'inline' || box.ownerSVGElement) continue;
      if (bs.overflowX === 'visible' && bs.overflowY === 'visible') continue;
      const b = box.getBoundingClientRect();
      if (b.width <= 2 || b.height <= 2) { hiddenOnPurpose = true; break; }
      const k = box.offsetWidth ? b.width / box.offsetWidth : 1;
      const edge = { l: b.left + box.clientLeft * k, t: b.top + box.clientTop * k };
      edge.r = edge.l + box.clientWidth * k; edge.b = edge.t + box.clientHeight * k;
      const cutsX = /hidden|clip/.test(bs.overflowX), cutsY = /hidden|clip/.test(bs.overflowY);
      if (cutsX && !scrollX_ && !ticker) {
        for (const v of visible) {
          const lost = Math.max(edge.l - v.l, v.r - edge.r), left = Math.min(v.r, edge.r) - Math.max(v.l, edge.l);
          if (left > 1 && lost > Math.max(2, size * 0.2)) {
            if (bs.textOverflow !== 'clip') softened = true; else cut ||= [box, `${Math.round(lost)}px of words cut off at the side`];
          }
        }
      }
      if (cutsY && !scrollY_ && !ticker) {
        // Line boxes are taller than their letters, so a small overhang cuts nothing.
        const seen = visible.filter(v => Math.min(v.b, edge.b) - Math.max(v.t, edge.t) > 1);
        const lost = Math.max(0, ...seen.map(v => Math.max(edge.t - v.t, v.b - edge.b)));
        if (seen.length && (lost > size * 0.35 || seen.length < visible.length)) {
          if (bs.webkitLineClamp !== 'none') softened = true; else cut ||= [box, 'words cut off at the top or bottom'];
        }
      }
      if (/auto|scroll/.test(bs.overflowX)) scrollX_ = true;
      if (/auto|scroll/.test(bs.overflowY)) scrollY_ = true;
      visible = visible.filter(v => (scrollX_ || Math.min(v.r, edge.r) - Math.max(v.l, edge.l) > 1) &&
        (scrollY_ || Math.min(v.b, edge.b) - Math.max(v.t, edge.t) > 1));
      if (!visible.length) { hiddenOnPurpose = true; break; }
      // What this box already trimmed cannot be cut again by the boxes around it.
      if (cutsX && !scrollX_) for (const v of visible) { v.l = Math.max(v.l, edge.l); v.r = Math.min(v.r, edge.r); }
      if (cutsY && !scrollY_) for (const v of visible) { v.t = Math.max(v.t, edge.t); v.b = Math.min(v.b, edge.b); }
    }
    if (hiddenOnPurpose) continue;
    anyWords = true;
    const named = !!drawing && !!el.closest(drawing), drawn = named || !!el.closest('[aria-hidden="true"],[role="img"]');
    // One character alone is a rolling digit or an initial.
    if (node.data.trim().length < 2) cut = null;
    const quoted = `"${words(node.data)}"`;
    if (size < 11.95 && !el.closest('sup,sub')) add('tiny', el, `${Math.round(size * 10) / 10}px: ${quoted}`, named);
    if (softened) shortened++;
    if (cut) add('cut', el, `${cut[1]} by ${name(cut[0])}: ${quoted}`, drawn);
    else if (!scrollX_ && !ticker) {
      for (const v of visible) {
        const l = v.l + scrollX, r = v.r + scrollX;
        const past = Math.max(-l, rootCuts ? r - screen : 0);
        if (r > 1 && l < screen - 1 && past > Math.max(2, size * 0.2)) { add('cut', el, `${Math.round(past)}px of words past the edge of the screen: ${quoted}`, drawn); break; }
      }
    }
  }

  const pictures = [...document.querySelectorAll('img,svg,canvas,video,picture,iframe')].some(el => shown(el) && el.getBoundingClientRect().height > 2);
  if (!anyWords && !pictures) add('blank', null, 'no visible words or pictures');

  // How much of the first screen is picture, counted on a grid so overlaps count once.
  const boxes = [document.body, ...document.body.querySelectorAll('*')].filter(el => {
    if (!shown(el)) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 80 || r.height < 80 || r.top >= innerHeight || r.bottom <= 0) return false;
    return /^(img|canvas|video)$/.test(el.localName) || (el.localName === 'svg' && el.querySelectorAll('*').length > 3) ||
      (drawing && el.matches(drawing)) || [null, '::before', '::after'].some(part => /url\(/.test(getComputedStyle(el, part).backgroundImage));
  }).map(el => el.getBoundingClientRect());
  let hit = 0, all = 0;
  for (let y = 4; y < innerHeight; y += 8) for (let x = 4; x < screen; x += 8) {
    all++;
    if (boxes.some(r => x >= r.left && x < r.right && y >= r.top && y < r.bottom)) hit++;
  }
  const share = Math.round(100 * hit / all);

  if (width <= 430) for (const el of document.querySelectorAll('input,select,textarea')) {
    if (/^(hidden|checkbox|radio|range|color|file|submit|button|image|reset)$/.test(el.type) || !shown(el)) continue;
    const size = parseFloat(css(el).fontSize);
    if (size < 16) notes.push({ kind: 'field', where: name(el), what: `${size}px, so iPhones zoom in on it` });
  }
  if (width <= 430) for (const el of document.querySelectorAll('button,a[href],summary,select,[role="button"],input:not([type="hidden"])')) {
    if (!shown(el)) continue;
    const r = (el.closest('label') || el).getBoundingClientRect();
    const inSentence = el.localName === 'a' && css(el).display === 'inline' && el.parentElement.textContent.trim().length > el.textContent.trim().length;
    if (r.width > 2 && r.height > 2 && Math.min(r.width, r.height) < 24 && !inSentence)
      notes.push({ kind: 'tap', where: name(el), what: `${Math.round(r.width)}×${Math.round(r.height)}px tap area` });
  }
  if (shortened) notes.push({ kind: 'short', where: 'page', what: 'some words are shortened with "…"; check the full text is reachable' });
  return { found, notes, share };
}

async function badPictures() {
  const bad = [];
  for (const img of document.images) {
    if (img.loading === 'lazy' && !img.complete) img.loading = 'eager';
    if (!img.getAttribute('src') && !img.getAttribute('srcset') && !img.closest('picture')) {
      if (img.checkVisibility()) bad.push('an <img> with no source');
      continue;
    }
    const loaded = await Promise.race([img.decode().then(() => true, () => img.complete && img.naturalWidth > 0),
      new Promise(done => setTimeout(() => done(img.complete && img.naturalWidth > 0), 4000))]);
    if (!loaded) bad.push((img.getAttribute('src') || img.currentSrc || 'picture source').slice(0, 120));
  }
  return bad;
}

/* ---------- one width ---------- */

async function look(browser, url, width, out, { wait, drawing, needsPicture }) {
  const height = HEIGHTS[width] || (width < 600 ? 844 : 900);
  const phone = width < 600;
  const context = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: phone ? 2 : 1, isMobile: phone, hasTouch: phone });
  try {
    const page = await context.newPage();
    const found = [], notes = [];
    const add = (kind, where, what) => found.push({ kind, where, what });
    const short = u => { try { const p = new URL(u); return p.origin === new URL(url).origin ? p.pathname + p.search : u.slice(0, 120); } catch { return u; } };
    const icon = u => /\/favicon\.ico$/.test(u.split('?')[0]);
    page.on('pageerror', e => add('script', 'page', String(e.message).split('\n')[0].slice(0, 200)));
    // The browser also logs each failed file here; the two listeners below name those better.
    page.on('console', m => { if (m.type() === 'error' && !/^Failed to load resource/.test(m.text())) add('script', 'console', m.text().split('\n')[0].slice(0, 200)); });
    page.on('response', r => {
      if (r.status() < 400 || icon(r.url())) return;
      const type = r.request().resourceType(), row = { kind: 'file', where: type, what: `${short(r.url())} answered ${r.status()}` };
      (/^(fetch|xhr)$/.test(type) && /^40[13]$/.test(r.status()) ? notes : found).push(row);
    });
    page.on('requestfailed', r => {
      const why = r.failure()?.errorText || 'failed';
      if (!/ERR_ABORTED/.test(why) && !icon(r.url())) add('file', r.resourceType(), `${short(r.url())} ${why}`);
    });
    try { await page.goto(url, { waitUntil: 'load', timeout: 30000 }); } catch (error) {
      throw new CannotRun(`Could not open ${url}: ${String(error.message).split('\n')[0]}`);
    }
    await page.waitForLoadState('networkidle', { timeout: 4000 }).catch(() => {});
    await page.evaluate(() => Promise.race([document.fonts.ready, new Promise(done => setTimeout(done, 3000))]).then(() => {}));
    if (wait) await page.waitForTimeout(wait);
    await page.screenshot({ path: path.join(out, `${width}-first.png`) });
    // Walk down the page so lazy pictures load and scroll reveals finish.
    await page.evaluate(async () => {
      const pause = ms => new Promise(done => setTimeout(done, ms));
      const step = Math.max(200, innerHeight * 0.7);
      for (let y = 0, n = 0; y < document.documentElement.scrollHeight && n < 120; y += step, n++) { scrollTo({ top: y, behavior: 'instant' }); await pause(70); }
      await pause(500);
      scrollTo({ top: 0, behavior: 'instant' });
      await pause(300);
    });
    for (const src of await page.evaluate(badPictures)) add('picture', 'img', src);
    const seen = await page.evaluate(measure, { width, drawing });
    found.push(...seen.found); notes.push(...seen.notes);
    if (needsPicture && !seen.share) add('nothing', 'first screen', 'no picture of the subject on it');
    const tall = await page.evaluate(() => document.documentElement.scrollHeight);
    const file = path.join(out, `${width}-full.png`);
    if (tall > TALLEST) {
      notes.push({ kind: 'tall', where: 'page', what: `${tall}px tall, so the picture stops at ${TALLEST}px` });
      await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y: 0, width, height: TALLEST } });
    } else await page.screenshot({ path: file, fullPage: true });
    if (needsPicture) {
      await page.addStyleTag({ content: '*,*::before,*::after,::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;transition:none!important}svg text{fill:transparent!important;stroke:none!important}' });
      await page.screenshot({ path: path.join(out, `${width}-nowords.png`) });
    }
    return { width, found, notes, share: seen.share };
  } finally { await context.close(); }
}

/* ---------- the whole check ---------- */

function merge(views, key) {
  const rows = new Map();
  for (const view of views) for (const item of view[key]) {
    // The same fault measures differently at each width, so numbers do not make it a new one.
    const id = [item.kind, item.where, !!item.drawn, item.what.replace(/-?\d+(\.\d+)?px/g, '#')].join('|');
    if (!rows.has(id)) rows.set(id, { ...item, widths: [] });
    const row = rows.get(id);
    if (!row.widths.includes(view.width)) row.widths.push(view.width);
  }
  return [...rows.values()];
}

const line = (label, row) => `${label.padEnd(5)} ${row.kind.padEnd(9)} ${row.widths.join(',').padEnd(22)} ${row.where}: ${row.what}`;

async function check(browser, target, options) {
  const place = await locate(target, options.root);
  const out = options.out ? path.resolve(options.out) : mkdtempSync(path.join(os.tmpdir(), 'page-check-'));
  mkdirSync(out, { recursive: true });
  try {
    const settled = await Promise.allSettled(options.widths.map(width => look(browser, place.url, width, out, options)));
    const failed = settled.find(s => s.status === 'rejected');
    if (failed) throw failed.reason;
    const views = settled.map(s => s.value);
    const all = merge(views, 'found');
    const accepted = row => row.drawn || options.allow.some(text => line('', row).includes(text));
    const report = { page: target, widths: options.widths, problems: all.filter(r => !accepted(r)), allowed: all.filter(accepted), notes: merge(views, 'notes'), firstScreenPicture: Object.fromEntries(views.map(v => [v.width, v.share])), pictureShows: options.needsPicture, pictures: out };
    report.passed = !report.problems.length;
    writeFileSync(path.join(out, 'report.json'), JSON.stringify(report, null, 2));
    return report;
  } finally { place.close(); }
}

function print(report) {
  const group = (label, rows, most) => {
    const kinds = new Map();
    for (const row of rows) kinds.set(row.kind, [...(kinds.get(row.kind) || []), row]);
    for (const [kind, list] of kinds) {
      for (const row of list.slice(0, most)) console.log(line(label, row));
      if (list.length > most) console.log(`      ${kind}: ${list.length - most} more in report.json`);
    }
  };
  group('FAIL', report.problems, 8);
  group('ok\'d', report.allowed, 8);
  group('note', report.notes, 3);
  console.log(`${report.passed ? 'PASS' : 'BROKEN'}: ${report.problems.length} problem(s), ${report.allowed.length} allowed, at ${report.widths.join(', ')} px`);
  console.log(`Picture on the first screen: ${Object.entries(report.firstScreenPicture).map(([w, s]) => `${s}% at ${w}`).join(', ')}`);
  if (report.pictureShows) console.log(`Claimed, not checked: it shows ${report.pictureShows}. Open the nowords pictures. If they do not show that, the page has no picture yet.`);
  console.log(`Pictures: ${report.pictures}`);
  console.log(CLOSING);
}

/* ---------- self-test ---------- */

const PIXEL = 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%2240%22 height=%2230%22%3E%3Crect width=%2240%22 height=%2230%22/%3E%3C/svg%3E';
const HEAD = '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>T</title>';
// The good page is full of things that look like faults and are not.
const GOOD = `${HEAD}<style>body{margin:0;font:16px/1.5 sans-serif}main{padding:16px}h1{font-size:40px;line-height:.9;overflow:hidden;margin:0}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.dots{width:120px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.clamp{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;width:200px}
.table{overflow-x:auto}.table p{width:1800px;margin:0;white-space:nowrap}.shut{height:0;overflow:hidden}
.stage{overflow:hidden;display:flex}.stage p{flex:0 0 100%;margin:0}
.tick{overflow:hidden;white-space:nowrap}.tick span{display:inline-block;animation:t 9s linear infinite}@keyframes t{to{transform:translateX(-50%)}}
.skip{position:absolute;left:-999px}.roll{height:24px;overflow:hidden;width:20px}.roll p{margin:-12px 0 0}.low{height:20px;overflow:hidden}.low b{position:absolute}.late{opacity:0}.late.on{opacity:1}</style>
<a class="skip" href="#m">Skip to the page</a><main id="m"><h1>Glazed by hand, fired twice</h1><p class="sr">Words for screen readers only, kept very long on purpose</p>
<div style="overflow:hidden;width:130px"><p class="dots">A long file name that is shortened</p></div><p class="clamp">Several lines of words that are held to two lines on purpose so that the card keeps its height in the row.</p>
<div style="overflow:hidden"><div class="table"><p>A wide table that scrolls inside its own box, which is fine on a phone, however long its rows are and however many columns it has</p></div></div>
<div class="shut"><p>A closed answer</p></div><div class="stage"><p>Slide one</p><p>Slide two</p></div>
<div class="tick"><span>Words that run past the edge for ever and ever and ever and ever and ever and ever and ever and ever</span></div>
<div class="roll"><p>7</p></div><div class="low"><b style="width:120px">A menu that hangs below its low box</b></div><p style="margin-top:80px">H<sub style="font-size:10px">2</sub>O</p><div style="height:2400px"></div><p class="late">Shown on scroll</p><img loading="lazy" alt="" src="${PIXEL}"></main>
<script>new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&x.target.classList.add('on'))).observe(document.querySelector('.late'))</script></html>`;
// The broken page holds each fault once.
const BROKEN = `${HEAD}<style>body{margin:0;font:16px/1.5 sans-serif}.wide{width:900px;background:#ddd}
.box{height:30px;width:200px;overflow:hidden}.side{width:90px;overflow:hidden;white-space:nowrap}.small{font-size:9px}.out{margin-left:-30px}</style>
<div class="wide">Too wide</div><p class="box">These words need more than one line and their box is one line tall</p>
<p class="side">Saved searches</p><p class="small">Terms apply</p><p class="out">Starts off the screen</p>
<img alt="" src="missing.png"><script>console.error('basket failed');setTimeout(()=>{throw new Error('no total')})</script></html>`;

async function selfTest(browser) {
  const dir = mkdtempSync(path.join(os.tmpdir(), 'page-check-test-'));
  let bad = 0;
  const expect = (what, ok, detail) => { if (!ok) bad++; console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}${ok ? '' : ': ' + detail}`); };
  const base = { widths: WIDTHS, wait: 0, allow: [] };
  try {
    const write = (file, body) => { const at = path.join(dir, file); writeFileSync(at, body); return at; };
    const [good, broken, allowed, blank, fixed, late, plain, drawn] = await Promise.all([
      check(browser, write('good.html', GOOD), { ...base, out: path.join(dir, 'good') }),
      check(browser, write('broken.html', BROKEN), { ...base, out: path.join(dir, 'broken') }),
      check(browser, write('allowed.html', `${HEAD}<p style="font-size:9px">Terms apply</p></html>`), { ...base, widths: [390], allow: ['Terms apply'], out: path.join(dir, 'allowed') }),
      check(browser, write('blank.html', `${HEAD}<p style="opacity:0">Never shown</p></html>`), { ...base, widths: [390], out: path.join(dir, 'blank') }),
      check(browser, write('fixed.html', '<!doctype html><title>T</title><p>No viewport tag</p>'), { ...base, widths: [390], out: path.join(dir, 'fixed') }),
      check(browser, write('late.html', `${HEAD}<div style="height:3000px">Top</div><p id="p" style="opacity:0;font-size:9px">Late words</p>
<script>new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting)x.target.style.opacity=1})).observe(p)</script></html>`), { ...base, widths: [390], out: path.join(dir, 'late') }),
      ...['', '.win'].map((drawing, i) => check(browser, write(`win${i}.html`, `${HEAD}<div class="win" style="width:90px;overflow:hidden;white-space:nowrap;font-size:9px">Improve app performance</div>
<div aria-hidden="true" style="width:90px;overflow:hidden;white-space:nowrap">Improve app performance</div></html>`), { ...base, widths: [390], drawing, out: path.join(dir, `win${i}`) })),
    ]);
    const has = (report, kind, text, widths) => report.problems.some(r => r.kind === kind && line('', r).includes(text) && (!widths || r.widths.join() === widths));
    const dump = report => JSON.stringify(report.problems);
    expect('the good page passes', good.passed, dump(good));
    expect('a picture of every width is saved', WIDTHS.every(w => ['first', 'full'].every(k => statSync(path.join(dir, 'good', `${w}-${k}.png`)).size > 500)), 'a file is missing');
    expect('the broken page fails', !broken.passed, 'it passed');
    expect('sideways scroll, only where the page is too narrow', has(broken, 'sideways', '.wide', '320,390,768'), dump(broken));
    expect('words cut at the bottom', has(broken, 'cut', '.box', WIDTHS.join()), dump(broken));
    expect('words cut at the side', has(broken, 'cut', '.side', WIDTHS.join()), dump(broken));
    expect('words past the screen edge', has(broken, 'cut', '.out', WIDTHS.join()), dump(broken));
    expect('tiny words', has(broken, 'tiny', '9px', WIDTHS.join()), dump(broken));
    expect('console error', has(broken, 'script', 'basket failed', WIDTHS.join()), dump(broken));
    expect('uncaught error', has(broken, 'script', 'no total', WIDTHS.join()), dump(broken));
    expect('missing picture', has(broken, 'picture', 'missing.png', WIDTHS.join()), dump(broken));
    expect('file that did not load', has(broken, 'file', 'answered 404', WIDTHS.join()), dump(broken));
    expect('no fault beyond the nine planted', broken.problems.length === 9, dump(broken));
    expect('--allow passes and stays listed', allowed.passed && allowed.allowed.length === 1, JSON.stringify(allowed));
    expect('a page that never appears', has(blank, 'blank', 'no visible'), dump(blank));
    expect('no viewport tag', has(fixed, 'sideways', 'viewport meta'), dump(fixed));
    expect('words that appear on scroll are checked too', has(late, 'tiny', 'Late words'), dump(late));
    expect('a cropped window fails until it is named a drawing', plain.problems.length === 2 && plain.allowed.length === 1, dump(plain));
    expect('--drawing passes and stays listed', drawn.passed && drawn.allowed.length === 3, JSON.stringify(drawn));
    const shares = await Promise.all([['none', '<p>Words only</p>', ''], ['half', `<img alt="" src="${PIXEL}" style="display:block;width:100%;height:422px"><p>Words</p>`, ''],
      ['drawn', '<div class="win" style="height:422px">Words</div>', '.win']].map(([name, body, drawing]) =>
      check(browser, write(`${name}.html`, `${HEAD}<style>body{margin:0}</style>${body}</html>`), { ...base, widths: [390], needsPicture: 'a test shape', drawing, out: path.join(dir, name) })));
    expect('--needs-picture fails a page of words', has(shares[0], 'nothing', 'no picture') && shares[0].problems.length === 1, dump(shares[0]));
    expect('the first screen is saved without its words', statSync(path.join(dir, 'half', '390-nowords.png')).size > 500, 'no file');
    expect('--needs-picture passes a photo and a named drawing, and measures them', shares.slice(1).every(r => r.passed && Math.abs(r.firstScreenPicture[390] - 50) < 3), JSON.stringify(shares.map(r => r.firstScreenPicture)));
    const [hidden, onBody, before] = await Promise.all([['hidden', 'html{overflow-x:hidden}.b{margin-left:900px;width:200px}', '<div class="b">Buy</div>'],
      ['onbody', `body{min-height:844px;background:url("${PIXEL}") 0 0/cover}`, '<p>Words</p>'], ['before', `.h{position:relative;height:844px}.h::before{content:"";position:absolute;inset:0;background:url("${PIXEL}")}`, '<div class="h">Words</div>']].map(([name, css, body]) =>
      check(browser, write(`${name}.html`, `${HEAD}<style>body{margin:0}${css}</style>${body}</html>`), { ...base, widths: [390], needsPicture: name === 'hidden' ? undefined : 'a test shape', out: path.join(dir, name) })));
    expect('a page too wide fails even when html hides it', has(hidden, 'sideways', '.b'), dump(hidden));
    expect('a picture on body or ::before counts', [onBody, before].every(r => r.passed && r.firstScreenPicture[390] > 90), JSON.stringify([onBody.firstScreenPicture, before.firstScreenPicture, onBody.problems, before.problems]));
  } finally { rmSync(dir, { recursive: true, force: true }); }
  console.log(bad ? `self-test: ${bad} failed` : 'self-test passed');
  return bad ? 1 : 0;
}

function read(argv) {
  const options = { widths: WIDTHS, wait: 0, allow: [] };
  let target;
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (!arg.startsWith('--')) { if (target) throw new CannotRun('Give one page.'); target = arg; continue; }
    if (arg === '--self-test') { options.selfTest = true; continue; }
    const value = argv[++i];
    if (value === undefined) throw new CannotRun(`${arg} needs a value, or is not an option. See --help.`);
    if (arg === '--out') options.out = value;
    else if (arg === '--root') options.root = value;
    else if (arg === '--allow' && value.trim()) options.allow.push(value);
    else if (arg === '--drawing' && value.trim()) options.drawing = value;
    else if (arg === '--needs-picture' && value.trim() && !value.startsWith('--')) options.needsPicture = value.trim();
    else if (arg === '--wait' && /^\d{1,5}$/.test(value)) options.wait = Number(value);
    else if (arg === '--widths' && value.split(',').every(w => /^\d{3,4}$/.test(w) && w >= 240)) options.widths = [...new Set(value.split(',').map(Number))];
    else throw new CannotRun(`Cannot use ${arg} ${value}. See --help.`);
  }
  if (!target && !options.selfTest) throw new CannotRun('Give a page: node page_check.mjs index.html (or --help).');
  return { target, options };
}

async function main() {
  const argv = process.argv.slice(2);
  if (argv.includes('--help') || argv.includes('-h')) {
    console.log(readFileSync(fileURLToPath(import.meta.url), 'utf8').match(/\/\*\n([\s\S]*?)\*\//)[1]);
    return 0;
  }
  let browser;
  try {
    const { target, options } = read(argv);
    browser = await openBrowser();
    if (options.selfTest) return await selfTest(browser);
    const report = await check(browser, target, options);
    print(report);
    return report.passed ? 0 : 1;
  } catch (error) {
    console.error(`NOT CHECKED: ${error instanceof CannotRun ? error.message : error.stack}`);
    console.error('This is not a pass. Say the page check did not run, and look at the page by hand at 320, 390, 768, 1024 and 1440 px.');
    return 2;
  } finally { await browser?.close().catch(() => {}); }
}

process.exitCode = await main();
