#!/usr/bin/env node
/** axe-core scan: home + toxic checker + privacy (local branch build). */
import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';
import { chromium } from 'playwright';

const require = createRequire(import.meta.url);
const axeSource = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

function startServer() {
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    const file = path.join(ROOT, urlPath.replace(/^\//, ''));
    if (!file.startsWith(ROOT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    const ext = path.extname(file);
    const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json' };
    res.writeHead(200, { 'Content-Type': types[ext] || 'application/octet-stream' });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((resolve) => server.listen(8766, '127.0.0.1', () => resolve(server)));
}

const pages = ['/', '/toxic-to-cats.html', '/privacy.html'];

const server = await startServer();
const browser = await chromium.launch({ headless: true });
const results = [];
for (const p of pages) {
  const page = await browser.newPage();
  await page.goto('http://127.0.0.1:8766' + p, { waitUntil: 'networkidle' });
  await page.addScriptTag({ content: axeSource });
  const axe = await page.evaluate(async () => await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] }));
  results.push({
    page: p,
    violations: axe.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length })),
    passes: axe.passes.length,
    incomplete: axe.incomplete.length,
  });
  await page.close();
}
await browser.close();
server.close();
const out = path.join(ROOT, '_legal_hold', 'a11y-scan-results.json');
fs.writeFileSync(out, JSON.stringify({ scanned: pages, results }, null, 2));
const serious = results.flatMap(r => r.violations.filter(v => ['critical', 'serious'].includes(v.impact)).map(v => ({ page: r.page, ...v })));
console.log(JSON.stringify({ wrote: out, serious_or_critical: serious, summary: results.map(r => ({ page: r.page, violations: r.violations.length })) }, null, 2));
process.exit(0);
