#!/usr/bin/env node
/**
 * Consent / nonessential-tracking network test for legal-gate-2027-01.
 * Runs against LIVE pandaswise.com and a local static server of this branch.
 * Contexts: US (en-US, America/New_York) and EEA-like (de-DE, Europe/Berlin).
 * Note: real geo-IP cannot be simulated; locale/timezone only.
 */
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const TRACKING_HOST_RE = /googletagmanager|google-analytics|google\.com\/ccm|pagead2|adsbygoogle|doubleclick|fundingchoices|cloudflareinsights\.com\/beacon|googlesyndication|googleadservices/i;

const contexts = [
  { name: 'US', locale: 'en-US', timezoneId: 'America/New_York', extraHTTPHeaders: {} },
  { name: 'EEA-like', locale: 'de-DE', timezoneId: 'Europe/Berlin', extraHTTPHeaders: {} },
  { name: 'US+GPC', locale: 'en-US', timezoneId: 'America/New_York', extraHTTPHeaders: { 'Sec-GPC': '1' } },
];

function contentType(p) {
  if (p.endsWith('.html')) return 'text/html; charset=utf-8';
  if (p.endsWith('.css')) return 'text/css; charset=utf-8';
  if (p.endsWith('.js')) return 'text/javascript; charset=utf-8';
  if (p.endsWith('.svg')) return 'image/svg+xml';
  if (p.endsWith('.webp')) return 'image/webp';
  if (p.endsWith('.png')) return 'image/png';
  if (p.endsWith('.pdf')) return 'application/pdf';
  if (p.endsWith('.xml')) return 'application/xml';
  if (p.endsWith('.txt')) return 'text/plain; charset=utf-8';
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
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      resolve({ server, base: `http://127.0.0.1:${port}` });
    });
  });
}

async function snapshot(page, label) {
  const cookies = await page.context().cookies();
  let localStorage = {};
  try {
    localStorage = await page.evaluate(() => {
      const o = {};
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        o[k] = localStorage.getItem(k);
      }
      return o;
    });
  } catch {
    localStorage = { error: 'inaccessible' };
  }
  return { label, cookies: cookies.map(c => ({ name: c.name, domain: c.domain })), localStorage };
}

async function runAgainst(base, originLabel, pagePath = '/') {
  const results = [];
  const browser = await chromium.launch({ headless: true });
  for (const ctx of contexts) {
    const context = await browser.newContext({
      locale: ctx.locale,
      timezoneId: ctx.timezoneId,
      extraHTTPHeaders: ctx.extraHTTPHeaders,
    });
    const page = await context.newPage();
    const hits = [];
    page.on('request', (req) => {
      const u = req.url();
      if (TRACKING_HOST_RE.test(u)) hits.push(u);
    });

    await page.goto(base + pagePath, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForTimeout(1500);
    const before = await snapshot(page, 'before_interaction');
    const beforeHits = [...hits];

    // Reject / withdraw / accept only if controls exist (branch hold has none).
    const hasBanner = await page.locator('#mtm-consent').count();
    let afterReject = null, afterWithdraw = null, afterAccept = null;
    let rejectHits = null, withdrawHits = null, acceptHits = null;

    if (hasBanner) {
      hits.length = 0;
      const rej = page.locator('#mtm-consent .rej');
      if (await rej.count()) {
        await rej.click();
        await page.waitForTimeout(1000);
        afterReject = await snapshot(page, 'after_reject');
        rejectHits = [...hits];
      }
      hits.length = 0;
      const open = page.locator('[data-consent-open]');
      if (await open.count()) {
        await open.first().click();
        await page.waitForTimeout(300);
        const rej2 = page.locator('#mtm-consent .rej');
        if (await rej2.count()) {
          await rej2.click();
          await page.waitForTimeout(1000);
          afterWithdraw = await snapshot(page, 'after_withdraw');
          withdrawHits = [...hits];
        }
      }
      hits.length = 0;
      const open2 = page.locator('[data-consent-open]');
      if (await open2.count()) await open2.first().click();
      await page.waitForTimeout(300);
      const acc = page.locator('#mtm-consent .acc');
      if (await acc.count()) {
        await acc.click();
        await page.waitForTimeout(2000);
        afterAccept = await snapshot(page, 'after_accept');
        acceptHits = [...hits];
      }
    }

    results.push({
      origin: originLabel,
      context: ctx.name,
      path: pagePath,
      tracking_requests_before_interaction: beforeHits,
      tracking_requests_after_reject: rejectHits,
      tracking_requests_after_withdraw: withdrawHits,
      tracking_requests_after_accept: acceptHits,
      banner_present: !!hasBanner,
      snapshots: { before, afterReject, afterWithdraw, afterAccept },
      zero_nonessential_before_or_reject:
        beforeHits.length === 0 && (!rejectHits || rejectHits.length === 0),
    });
    await context.close();
  }
  await browser.close();
  return results;
}

const { server, base } = await startLocalServer();
const out = {
  ran_at: new Date().toISOString(),
  note: 'EEA-like uses de-DE + Europe/Berlin only; real geo-IP cannot be simulated.',
  live: await runAgainst('https://pandaswise.com', 'live', '/'),
  local_branch: await runAgainst(base, 'local-branch', '/'),
  local_games: await runAgainst(base, 'local-branch-games', '/games/'),
  local_teachers: await runAgainst(base, 'local-branch-teachers', '/teachers/'),
};
server.close();

const reportPath = path.join(__dirname, 'consent-test-results.json');
fs.writeFileSync(reportPath, JSON.stringify(out, null, 2));

const localOk = [...out.local_branch, ...out.local_games, ...out.local_teachers]
  .every(r => r.tracking_requests_before_interaction.length === 0);
const liveHasTracking = out.live.some(r => r.tracking_requests_before_interaction.length > 0);

console.log(JSON.stringify({
  report: reportPath,
  local_branch_zero_nonessential_requests: localOk,
  live_has_nonessential_before_consent: liveHasTracking,
  local_sample: out.local_branch.map(r => ({
    context: r.context,
    before: r.tracking_requests_before_interaction,
    banner: r.banner_present,
  })),
  live_sample: out.live.map(r => ({
    context: r.context,
    before_count: r.tracking_requests_before_interaction.length,
    before_hosts: [...new Set(r.tracking_requests_before_interaction.map(u => new URL(u).host))],
    banner: r.banner_present,
  })),
}, null, 2));

process.exit(localOk ? 0 : 1);
