#!/usr/bin/env node
// Screenshot every screen of a running web app with headless Chrome over the DevTools protocol.
// Needs Node 22+ (global WebSocket) and Google Chrome or Chromium. Nothing opens on screen.
//
//   node capture_app.mjs --url http://127.0.0.1:4747/ --out shots \
//     --tabs '[data-tab="inicio"]' '[data-tab="hoy"]' --themes light dark \
//     --frames 'http://127.0.0.1:4747/bienvenida.html?t=1.5'
//
// Options
//   --url <url>          page to open (required)
//   --out <dir>          output folder (default: shots)
//   --tabs <sel...>      CSS selectors to click, one screenshot after each (default: one shot, no clicks)
//   --themes <name...>   values for <html data-theme> (default: none)
//   --theme-js <js>      custom JS to set the theme, %s = theme name (default sets dataset.theme)
//   --frames <url...>    extra URLs to capture as they load (frozen intro frames, other pages)
//   --width 1440 --height 900 --dpr 2   viewport
//   --wait 1800          ms to wait after each click
//   --full               capture the full page, not just the viewport
//   --chrome <path>      Chrome binary
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const argv = process.argv.slice(2), opt = { tabs: [], themes: [], frames: [] };
for (let i = 0; i < argv.length; i++) {
  const k = argv[i];
  if (!k.startsWith('--')) continue;
  const name = k.slice(2);
  if (['tabs', 'themes', 'frames'].includes(name)) { while (argv[i + 1] && !argv[i + 1].startsWith('--')) opt[name].push(argv[++i]); }
  else if (name === 'full') opt.full = true;
  else opt[name] = argv[++i];
}
if (!opt.url) { console.error('usage: node capture_app.mjs --url <url> [--out dir] [--tabs sel...] [--themes light dark] [--frames url...]'); process.exit(1); }
const out = path.resolve(opt.out || 'shots'); fs.mkdirSync(out, { recursive: true });
const W = +(opt.width || 1440), Hh = +(opt.height || 900), DPR = +(opt.dpr || 2), WAIT = +(opt.wait || 1800);
const candidates = [opt.chrome, process.env.CHROME,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'].filter(Boolean);
const chromeBin = candidates.find(p => { try { return fs.existsSync(p); } catch { return false; } });
if (!chromeBin) { console.error('Chrome not found; pass --chrome <path>'); process.exit(1); }
if (typeof WebSocket === 'undefined') { console.error('Node 22+ needed (global WebSocket)'); process.exit(1); }

const port = 9300 + Math.floor(Math.random() * 500);
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'capture-app-'));
const chrome = spawn(chromeBin, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, '--hide-scrollbars', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const done = code => { try { chrome.kill(); } catch {} try { fs.rmSync(profile, { recursive: true, force: true }); } catch {} process.exit(code); };

let list = [];
for (let i = 0; i < 40 && !list.length; i++) { await sleep(250); try { list = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).filter(t => t.type === 'page'); } catch {} }
if (!list.length) { console.error('could not reach Chrome'); done(1); }
const ws = new WebSocket(list[0].webSocketDebuggerUrl);
await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
let id = 0; const pend = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => { const m = await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); return m.result && m.result.result && m.result.result.value; };
const slug = s => String(s).replace(/^\[data-[a-z]+="?|"?\]$/g, '').replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').toLowerCase() || 'shot';
async function shot(name) {
  const m = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: !!opt.full });
  if (!m.result) { console.error('screenshot failed:', name); return; }
  fs.writeFileSync(path.join(out, name + '.png'), Buffer.from(m.result.data, 'base64')); console.log(path.join(out, name + '.png'));
}
async function load(url) { await send('Page.navigate', { url }); await sleep(3000); }

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: Hh, deviceScaleFactor: DPR, mobile: false });
const themes = opt.themes.length ? opt.themes : [null];
for (const th of themes) {
  await load(opt.url);
  if (th) { await ev((opt['theme-js'] || "document.documentElement.dataset.theme='%s'").replace(/%s/g, th) + ';1'); await sleep(500); }
  const prefix = th ? th + '-' : '';
  if (!opt.tabs.length) { await shot(prefix + 'page'); continue; }
  for (const [n, sel] of opt.tabs.entries()) {
    const ok = await ev(`(function(){var e=document.querySelector(${JSON.stringify(sel)});if(!e)return false;e.click();return true;})()`);
    if (!ok) { console.error('not found:', sel); continue; }
    await sleep(WAIT); await ev('scrollTo(0,0);1');
    await shot(prefix + (slug(sel) || n));
  }
}
for (const [n, url] of opt.frames.entries()) { await load(url); await shot('frame-' + (n + 1)); }
done(0);
