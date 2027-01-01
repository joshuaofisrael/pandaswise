# Legal gate report — pandaswise.com (2027-01-01)

Branch: `legal-gate-2027-01` (draft PR only; do not merge or deploy).
Operator: Joshua Israel Ventures LLC.
Scope: P0 privacy/COPPA for child-directed games and classroom materials; photo/AI/zoo-logo rights check; consent, a11y, legal-pages and license manifest.

## Overlapping open PRs (do not merge this gate into them)

| PR | Title | Overlap note |
|----|-------|--------------|
| #19 | Rebrand: zoo entity lookups + question-shaped fact pages | Pending; content rebrand. Leaves analytics/ads alone. |
| #18 | Refresh zoo facts, diet answers, and trust pages | Content quality; may touch trust pages. |
| #17 | Add official panda cam directory… | New feature surface. |
| #16 | Expand About, editorial policy… | Content; AdSense-era naming. |
| #15 | Load GA4 on every page with Consent Mode v2 | **Conflicts with this hold** (re-enables GA4). |
| #14 | Refresh the panda zoo list… | Zoo list freshness. |

## Live vs repo

Live https://pandaswise.com/ (fetched 2027-01-01) is **ahead of `main`** for analytics: GA4 `G-8CJ6WK99BK` loads on every visit (gtag.js + google-analytics.com), Cloudflare beacon loads, cookie banner present; US default grants analytics_storage while EEA/UK/CH region defaults deny. Privacy text on live still describes GA4 loading and AdSense application state. **Live-only content; fix must be ported** by deploying this branch through the owner's safe script after approval. This PR updates the repo/build only. Deploy config was not touched.

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
|--------|-----------|----------------|----------|------------------|----------|--------------|-------------------|
| pandaswise.com | sitewide / build.py | Child-directed games + teachers promoted sitewide while GA4 + CF beacon load (live) / consent-gated GA4 in repo | P0 | Live homepage requests googletagmanager + google-analytics + cloudflareinsights before interaction; repo injects GA4 consent script + CF beacon; `/games/`, `/teachers/` marketed for kids/classrooms | `LEGAL_HOLD_NONESSENTIAL_TRACKING` (default true): do not emit GA4, AdSense or CF beacon scripts; IDs retained in `build.py`; privacy updated | Local consent test: **zero** matching nonessential requests before interaction (US, EEA-like, Sec-GPC) on `/`, `/games/`, `/teachers/`. Live still has tracking until deploy | Counsel: COPPA actual-audience classification; Joshua: deploy approval |
| pandaswise.com | /privacy.html | Policy claimed GA4-with-consent and AdSense; understated child-directed portions | P0 | content/privacy.html pre-change; live privacy 7 Dec 2026 text | Rewrote privacy: child-directed inventory, tracking/ads disabled, no child identifiers, adult-only contact | legal-pages check phrases OK | Counsel review of COPPA wording |
| pandaswise.com | /contact.html | Contact form could collect child identifiers | P0 | name/email required via FormSubmit | Adult/parent/guardian-only notice; labels say adult name/email; privacy cross-link | Manual content review; no form submission performed (house rule) | FormSubmit processor terms / retention — counsel |
| pandaswise.com | /games/, /teachers/ | Child-directed surfaces with GA4 on every page shell | P0 | teachers "K to 12"; games "kids and adults"; localStorage scores only | Hold disables tracking on all pages; lead copy points to privacy; games remain local-score only | Consent test on both hubs: zero nonessential requests | Specialist COPPA review — counsel |
| pandaswise.com | GA4 / AdSense / ads.txt | Nonessential ads/analytics | P0 | ads.txt empty; no ca-pub in repo; AdSense detached historically (#13); live still GA4 | Keep IDs + empty ads.txt; do not load ads/analytics while hold on | No adsbygoogle/pagead requests local | Certified CMP unresolved if ads ever return (Joshua); hold until then |
| pandaswise.com | Cloudflare Web Analytics | Cookieless but nonessential analytics | P0 | beacon token `5291cdd89aa34aebb1c001ba61b8a0e0` in build + live | Gated off under same hold; token retained | Local: no beacon request | Joshua: whether essential ops logging differs from RUM |
| pandaswise.com | img/photos/* | Third-party panda photos need asset licenses | P0 | credits/index.html Wikimedia rows | `license-manifest.csv` rows for each photo; no photos deleted | Manifest generated from credits | Spot-recheck Commons terms dates — Joshua/counsel if commercial use questioned |
| pandaswise.com | AI illustrations | Must be labelled in context | P0 | Most figures labelled; homepage card for giant-pandas-live lacked AI label | Added AI source line on that card; image-policy notes zoo logos unused | Scan: unlabeled AI figures = 0 after fix | no finding for remaining labelled AI figures |
| pandaswise.com | zoo logos | Risk of unlicensed logo use | P0 | where-to-see-pandas uses text + outbound links | Confirmed no zoo logo image assets; image-policy states logos not used | Repo image scan: no zoo logo files | no finding |
| pandaswise.com | /terms.html /disclaimer.html /about.html /editorial.html /credits/ | Legal page inventory | P1 | All present; LLC named; disclaimer already says no advertising | Left adequate pages alone; disclaimer still accurate under hold | legal-pages check: all 200, required phrases present | no finding (adequate for this sprint) |
| pandaswise.com | Accessibility WCAG 2.2 AA target | Automated gaps | P1 | axe target-size on games next-credit links | CSS min 24px touch target for `.next-credit a` | axe on `/`, `/games/`, `/privacy.html`: **0 violations** | Manual SR/keyboard pass unfinished — qualified engineer |
| pandaswise.com | Google Fonts | Third-party font request (IP to Google) | monitor | fonts.googleapis.com on every page | Left in place (delivery, not ad/analytics); disclosed in privacy | Present on local and live | Counsel: whether to self-host fonts |
| pandaswise.com | Hazardous DIY / clinical tools | N/A to this animal facts site | monitor | No brick/electrical/vet-dose tools found | none needed | Spot search | no finding |
| pandaswise.com | CoasterMap/RCDB-style copied datasets | N/A | monitor | Zoo list cites official zoo pages; no RCDB | none | License/rights focus on photos + facts citations | no finding for theme-park dataset pattern |

## Tests run

| Test | Command / method | Result |
|------|------------------|--------|
| Build | `LEGAL_GATE_NO_QUEUE=1 python3 build.py` | 57 pages + 404; legal_gate check OK; 0 held |
| Consent (local + live) | `node legal-gate-tests/consent-test.mjs` | Local branch: zero googletagmanager / google-analytics / pagead / doubleclick / fundingchoices / cloudflareinsights beacon requests before interaction (US, EEA-like locale, Sec-GPC). No Accept/Reject banner (hold). Live: nonessential requests still present (not yet deployed). Geo-IP not simulated. |
| axe-core | `node legal-gate-tests/a11y-scan.mjs` | `/`, `/games/`, `/privacy.html`: 0 violations after CSS fix |
| Legal pages + links | `node legal-gate-tests/legal-pages-check.mjs` | Inventory OK; 0 broken internal links on changed pages |
| License manifest | `license-manifest.csv` | 33 rows (photos, AI, originals, fonts, zoo-logo none) |

Artifacts: `legal-gate-tests/consent-test-results.json`, `legal-gate-tests/a11y-results.json`, `legal-gate-tests/legal-pages-results.json`.

## What remains unverified

- Formal COPPA “actual knowledge” / child-directed determination by counsel.
- Live production behavior after deploy (must re-run consent test on live post-deploy).
- FormSubmit retention, subprocessors and activation state (no external contact this sprint).
- Full manual WCAG keyboard/screen reader pass.
- Commons license re-fetch of every photo file page on 2027-01-01 (credits historically checked 2026-10-09).
- Trademark clearance for PandasWise brand (counsel).

This report does **not** claim zero risk or legal compliance.
