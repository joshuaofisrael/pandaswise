#!/usr/bin/env node
/**
 * Legal pages inventory + link check for changed / core legal URLs.
 */
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');

const LEGAL_PAGES = [
  '/privacy.html',
  '/terms.html',
  '/disclaimer.html',
  '/contact.html',
  '/image-policy/',
  '/editorial.html',
  '/credits/',
  '/about.html',
];

function contentType(p) {
  if (p.endsWith('.html')) return 'text/html; charset=utf-8';
  if (p.endsWith('.css')) return 'text/css; charset=utf-8';
  return 'application/octet-stream';
}

function startLocalServer() {
  const server = http.createServer((req, res) => {
    let urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
    if (urlPath.endsWith('/')) urlPath += 'index.html';
    if (urlPath === '/') urlPath = '/index.html';
    const filePath = path.join(ROOT, urlPath.replace(/^\//, ''));
    if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404); res.end('not found'); return;
    }
    res.writeHead(200, { 'Content-Type': contentType(filePath) });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => {
    server.listen(0, '127.0.0.1', () => resolve({ server, base: `http://127.0.0.1:${server.address().port}` }));
  });
}

function readPage(rel) {
  const p = rel.endsWith('/') ? path.join(ROOT, rel, 'index.html') : path.join(ROOT, rel.replace(/^\//, ''));
  return fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null;
}

const requiredPhrases = {
  '/privacy.html': [
    'Joshua Israel Ventures LLC',
    'child-directed',
    'LEGAL_HOLD_NONESSENTIAL_TRACKING',
    'Google Analytics 4',
    'AdSense',
    'do not knowingly collect personal information from children',
  ],
  '/terms.html': ['Joshua Israel Ventures LLC', 'Florida'],
  '/disclaimer.html': ['Joshua Israel Ventures LLC', 'affiliate'],
  '/contact.html': ['Adults, parents or guardians only', 'formsubmit.co'],
  '/image-policy/': ['AI generated', 'zoo', 'Wikimedia Commons'],
};

const { server, base } = await startLocalServer();
const inventory = [];
const missing = [];
for (const rel of LEGAL_PAGES) {
  const html = readPage(rel);
  const exists = !!html;
  const phrases = requiredPhrases[rel] || [];
  const phraseHits = phrases.map(ph => ({ phrase: ph, found: exists && html.includes(ph) }));
  const status = await fetch(base + rel).then(r => r.status).catch(e => String(e));
  inventory.push({ path: rel, exists, http_status: status, phraseHits });
  if (!exists || status !== 200) missing.push(rel);
  for (const h of phraseHits) if (!h.found) missing.push(`${rel} missing phrase: ${h.phrase}`);
}

// Link check on changed pages
const changed = ['/privacy.html', '/contact.html', '/games/', '/teachers/', '/image-policy/', '/'];
const broken = [];
for (const rel of changed) {
  const html = readPage(rel);
  if (!html) { broken.push({ page: rel, error: 'missing page' }); continue; }
  const hrefs = [...html.matchAll(/href="([^"]+)"/g)].map(m => m[1]);
  for (const href of hrefs) {
    if (href.startsWith('mailto:') || href.startsWith('http') || href.startsWith('#') || href.startsWith('data:')) continue;
    let target = href.split('#')[0];
    if (!target) continue;
    if (target.startsWith('/')) {
      // absolute from site root in some templates; local built pages use relative
    }
    // resolve relative to page dir
    const pageDir = rel.endsWith('/') ? rel : path.posix.dirname(rel) + '/';
    const resolved = path.posix.normalize(path.posix.join(pageDir, target));
    const file = resolved.endsWith('/') ? path.join(ROOT, resolved, 'index.html') : path.join(ROOT, resolved.replace(/^\//, ''));
    const alt = path.join(ROOT, resolved.replace(/^\//, ''), 'index.html');
    if (!fs.existsSync(file) && !fs.existsSync(alt) && !fs.existsSync(path.join(ROOT, resolved.replace(/^\//, '') + '.html'))) {
      // try as-is under ROOT
      const direct = path.join(ROOT, target);
      if (!fs.existsSync(direct) && !fs.existsSync(path.join(direct, 'index.html'))) {
        broken.push({ page: rel, href, resolved });
      }
    }
  }
}

server.close();
const out = {
  ran_at: new Date().toISOString(),
  inventory,
  broken_internal_links: broken,
  ok: missing.length === 0 && broken.length === 0,
  problems: missing,
};
fs.writeFileSync(path.join(__dirname, 'legal-pages-results.json'), JSON.stringify(out, null, 2));
console.log(JSON.stringify({
  ok: out.ok,
  problems: out.problems,
  broken_internal_links_count: broken.length,
  broken_sample: broken.slice(0, 20),
  inventory: inventory.map(i => ({ path: i.path, status: i.http_status, phrases_ok: i.phraseHits.every(p => p.found) })),
}, null, 2));
process.exit(out.ok ? 0 : 1);
