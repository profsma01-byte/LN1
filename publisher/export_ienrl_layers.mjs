#!/usr/bin/env node
/** Export transparent typography and shaded photographic layers from deck.html. */
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const work = path.resolve(process.env.IENRL_WORK || '/tmp/ienrl-video-work');
const tools = process.env.IENRL_NODE_TOOLS || '/tmp/ienrl-tools/node_modules';
let chromium;
try {
  ({ chromium } = await import(pathToFileURL(path.join(tools, 'playwright-core/index.mjs'))));
} catch (_) {
  ({ chromium } = await import('playwright-core'));
}
let executable = process.env.CHROMIUM_PATH;
let args = ['--no-sandbox', '--disable-dev-shm-usage'];
if (!executable) {
  try {
    const binary = (await import(pathToFileURL(path.join(tools, '@sparticuz/chromium/build/index.js')))).default;
    executable = await binary.executablePath();
    args = binary.args;
  } catch (_) {
    executable = process.env.CHROME_PATH || '/usr/bin/chromium';
  }
}
const browser = await chromium.launch({ executablePath: executable, args, headless: true });
const page = await browser.newPage({ viewport: { width: 3840, height: 2242 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
const url = process.env.IENRL_DECK_URL || 'http://127.0.0.1:4173/deck.html';
await page.goto(url, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.addStyleTag({ content: `
  html,body,.app { background: transparent !important; }
  .stage { box-shadow:none !important; }
  .stage[data-export="overlay"] { background:transparent !important; }
  .stage[data-export="overlay"] .visuals,
  .stage[data-export="overlay"] .shade,
  .stage[data-export="overlay"] .grain { visibility:hidden !important; }
  .stage[data-export="base"] .masthead,
  .stage[data-export="base"] .content,
  .stage[data-export="base"] .diagram,
  .stage[data-export="base"] .scene-marker,
  .stage[data-export="base"] .institutional-footer,
  .stage[data-export="base"] .caption,
  .stage[data-export="base"] .frame,
  .stage[data-export="base"] .grain { visibility:hidden !important; }
` });
for (const layer of ['base', 'overlay']) fs.mkdirSync(path.join(work, layer), { recursive: true });
for (let i = 0; i < 16; i++) {
  if (i) await page.evaluate(n => window.IENRL_DECK.goTo(n, { autoplay: false }), i);
  await page.waitForFunction(n => document.querySelector('.visuals').dataset.ready === String(n + 1), i);
  const file = `scene-${String(i + 1).padStart(2, '0')}.png`;
  const beats = await page.evaluate(() => Math.max(1, document.querySelectorAll('.diagram-item').length));
  for (const layer of ['base', 'overlay']) {
    if (layer === 'base' && (process.env.IENRL_OVERLAYS_ONLY === '1' || (fs.existsSync(path.join(work, layer, file)) && process.env.IENRL_RECAPTURE_BASE !== '1'))) continue;
    await page.evaluate(value => document.querySelector('#stage').dataset.export = value, layer);
    if (layer === 'base') {
      await page.screenshot({ path: path.join(work, layer, file), type: 'png', clip: { x: 0, y: 0, width: 3840, height: 2160 }, timeout: 120000, animations: 'allow' });
      continue;
    }
    for (let beat = 0; beat < beats; beat++) {
      await page.evaluate(value => document.querySelectorAll('.diagram-item').forEach((item, index) => item.classList.toggle('is-current', index === value)), beat);
      const target = beat === 0 ? file : `scene-${String(i + 1).padStart(2, '0')}-beat-${String(beat + 1).padStart(2, '0')}.png`;
      if (process.env.IENRL_OVERLAYS_ONLY === '1' && fs.existsSync(path.join(work, layer, target))) continue;
      await page.screenshot({ path: path.join(work, layer, target), type: 'png', omitBackground: true, clip: { x: 0, y: 0, width: 3840, height: 2160 }, timeout: 120000, animations: 'allow' });
    }
  }
  console.log(`exported scene ${i + 1}/16 (${beats} diagram beat${beats === 1 ? '' : 's'})`);
}
await browser.close();
console.log(`Layers written to ${work}`);
