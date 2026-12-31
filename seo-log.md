# PandasWise SEO log

## 2026-10-08 Day 1 launch (no Search Console data yet)
Built v1: 21 indexable pages (home, 9 guides, where-to-see-pandas tool, 6 blog posts, blog index, about, contact, privacy) plus 404.
Pick for unique asset: where-to-see-pandas.html, because "where to see pandas / which zoos have pandas" results go stale fast
(Wikipedia was wrong for Malaysia, Belgium and France on launch day) and a dated, per row sourced table is genuinely more useful.

Flagship upgrade (11:42 steering): every row on where-to-see-pandas now links the zoo's own official page (or operator or government page) with "Last verified 8 Oct 2026"; 21 giant panda zoos, 2 China places, 6 red panda zoos. Nav item 2 and a featured home card.
Rebrand (11:55 steering): PandasWise, repo renamed to pandaswise, base URL https://joshuaofisrael.github.io/pandaswise/.
Live check 11:58 BST: all 22 sitemap URLs plus robots.txt, sitemap.xml, llms.txt, key file, og.png and style.css return 200; 404 page returns 404; GPTBot, ClaudeBot, PerplexityBot, Googlebot and Bingbot user agents get 200.
IndexNow 11:58 BST: POST api.indexnow.org with all 22 sitemap URLs (includes blog/why-are-red-pandas-red.html), host joshuaofisrael.github.io, keyLocation /pandaswise/3307b908c0c7e41a8ba7f9140b4756d5.txt: HTTP 202 (accepted, key validation pending).

Domain switch 12:27 to 12:38 BST: pandaswise.com live with HTTPS enforced (cert for apex and www). All 22 sitemap URLs return 200 on https://pandaswise.com/; www, http and the old github.io URL all 301 to https://pandaswise.com/.
IndexNow 12:38 BST: host pandaswise.com, 22 URLs, keyLocation https://pandaswise.com/3307b908c0c7e41a8ba7f9140b4756d5.txt: HTTP 202.
FormSubmit 12:28 BST: one activation test POST from pandaswise.com origin: HTTP 200, activation email sent.

## Scorecard
| Date | Window | Impressions | Clicks | CTR | Avg pos | Indexed pages | Top100/20/10/3 queries | Growing pages | Declining pages | Conversions |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-08 | 7d | n/a (no GSC yet) | n/a | n/a | n/a | 22 URLs in sitemap (pandaswise.com) | n/a | n/a | n/a | n/a |

Redesign + legal 14:30 BST: light cute redesign and Terms, Disclaimer, Privacy (LLC, governing law) live, all 200. IndexNow 24 URLs: HTTP 200.
LLC Florida fix 14:3x BST: Terms governing law and venue now Florida; llms.txt updated.
- 2026-10-11 00:3x: games hub launched (3 new URLs); IndexNow pinged.
- 2026-10-12 00:37: Published daily fact article /blog/do-pandas-have-thumbs.html (FAQPage JSON-LD, 3 verified DOIs, internal links); IndexNow HTTP 200 for article, blog index, sitemap. Next slot: Cite this page box plus last reviewed dates (EDU step 1).
- 2026-10-13 00:3x: Published daily fact article /blog/how-big-is-a-red-panda-home-range.html (FAQPage JSON-LD, 3 verified DOIs: 10.3354/esr01171, 10.1007/s10980-021-01357-w, 10.1371/journal.pone.0180978; IndexNow HTTP 200). Also shipped Cite this page (APA/MLA/Chicago) and Last reviewed on pillars and posts; LearningResource JSON-LD on /teachers/. Next: PDF printables.
- 13 Oct 2026 09:34 BST: IndexNow HTTP 200 for /teachers/ and 3 new printable PDFs.
- 2026-10-14 09:37 London: published daily fact /blog/why-are-baby-pandas-so-small.html (09:25 slot, 00:25 slot had failed); IndexNow HTTP 200 for article, blog index, sitemap.
- 2026-10-15 00:3x London: published daily fact /blog/how-do-red-pandas-stay-warm.html (FAQPage JSON-LD, DOIs 10.1371/journal.pone.0173274 and 10.1086/physzool.61.3.30161241 verified on Crossref, plus Smithsonian and Nie 2015); IndexNow HTTP 200 for article, blog index, sitemap. Drafted educator outreach plan and template at drafts/OUTREACH-PLAN.md (nothing sent); next: build verified research/outreach-targets.csv, then send plan to Personal assistant for Joshua's yes.
- 2026-10-16 00:3x London: published daily fact /blog/how-long-is-a-giant-panda-pregnancy.html (FAQPage JSON-LD; DOIs 10.1530/rep-09-0241, 10.1016/j.therwi.2023.100063, 10.1038/s41598-025-19067-7, 10.3390/ani15081182 verified on Crossref, plus Smithsonian); IndexNow HTTP 200 for article, blog index, sitemap (live URL verified after Pages rebuild; first Pages build errored then rebuilt OK). EDU extras skipped for time (hard stop 00:45). Cloudflare beacon still skipped.
- 2026-10-16 09:34 London (09:25 slot, item 6): internal linking pass. Pillars giant-panda, red-panda, behavior, diet, habitat and giant-vs-red-panda now link (Related guides) to the five newest fact articles (thumbs, red panda home range, red panda warmth, baby panda size, pregnancy), which previously had no pillar links; contextual link added on giant-vs-red-panda false thumb line. No modified dates changed (navigation only). Batch 1 outreach pitches still await Joshua's yes; nothing sent.
  Live verified 09:34; IndexNow HTTP 200 for the 6 pillar URLs.
- 2026-10-18 00:25 slot: published Why do giant pandas eat bamboo if they are carnivores? (Zhao 2010 MBE, Li 2010 Nature, Xue 2015 mBio, Nie 2015 Science); IndexNow 200; linked from diet and giant panda pillars.
- 2026-10-18 09:3x London (09:25 slot, item 6): technical check, all 36 sitemap URLs live 200 with self canonicals and no noindex; llms.txt lists every article. Reciprocal internal links: thumbs, hibernate, how much bamboo and red panda relatives posts now link to the new carnivore bamboo article (related list only, no modified dates changed).
- 2026-10-19 09:3x London (09:25 slot, item 6, light Monday): reciprocal internal links to the new nocturnal article from the red panda home range post (contextual, activity timing line) and the why are red pandas red and red panda relatives posts (related lists). No modified dates changed.
- 2026-10-19 09:4x Weekly zoo recheck: Beauval twins departure now 17 Dec 2026 (FAQ update Oct 2026); row + recent changes updated (d4609bb), IndexNow pinged. Macao/Atlanta unchanged; Atlanta 403 and SEDEMA timeout to curl (bot blocking), Atlanta confirmed via official FAQ in search.
- 2026-10-20 09:3x London (09:25 slot, item 6): reciprocal internal links to the new communication article from the black and white post (contextual, signalling line, plus related list) and the pregnancy post (related list). No modified dates changed.
- 2026-10-23 01:3x London (Joshua's 23 Oct rules): photo pass. 10 new WebP images (6 AI generated hyper realistic, labelled AI generated in captions and /credits/#ai; 4 CC0 Commons photos credited). Homepage (pair banner + strip), giant panda and red panda pillars, diet, habitat, conservation, behavior, where to see, FAQ, glossary and the 8 newest articles (plus red pandas red) each have at least one image; lazy, width/height, alt text. Neon polish (photo pairs, hover glow, gradient h2 underline, tile accents, AI badge). Contact: _next thanks page (noindex), honeypot kept, data use line; action URL untouched, no test submission. Footer text updated for AI images.
- 2026-10-25 09:3x London (09:25 slot, item 6): reciprocal internal links to the new red panda diet article from the red panda relatives, stay warm, how much bamboo and carnivore bamboo posts (related lists, commit 85726d7, live, IndexNow 200). No modified dates changed.
- 2026-10-26 (Joshua's SEO push via PA): new evergreen article how long do pandas live (Smithsonian, Guinness, 3 Crossref-verified DOIs, FAQ, existing photos); titles trimmed to <=60 and descriptions to <=155 on all indexable non-legal pages; removed inaccurate 'no ads' line on teachers page; contextual links from giant panda + red panda pillars and endangered post, related lists on 6 posts. Built after 19:45.
- 2026-11-06: evergreen how-do-red-pandas-climb-down-trees (AI mossy-branch + CC0 autumn-tree), sitemap/llms via build, IndexNow pending.
- 2026-11-09: evergreen why-do-red-pandas-have-bushy-tails (ChatGPT draft, light edits; 2 new AI images ai-red-panda-tail-branch, ai-red-panda-tail-curled-snow; homepage featured card, credits rows), sitemap/llms via build.

## 2026-11-13 — Evergreen: Where do giant pandas live in the wild?
- Published /blog/where-do-giant-pandas-live.html (written by Grok Bot; sources checked 13 Nov 2026: WWF UK, Smithsonian National Zoo, ESABII Data Portal) with 1 reused AI image (ai-giant-panda-bamboo-forest.webp, caption links /credits/#ai), blog index, homepage card, credits, sitemap, llms.txt via build.py.

## 2026-11-16 — Evergreen: How do scientists count wild giant pandas?
- Published /blog/how-do-scientists-count-wild-pandas.html (ChatGPT draft, sources checked 16 Nov 2026: San Diego Zoo fact sheet, PMC genetic sampling study, two journal DOIs verified on Crossref; unverified bamboo bite-size claim removed) with 1 reused photo (giant-panda-among-plants, source link to credits), blog index/homepage card, sitemap, llms.txt.

## 2026-11-18 — Image policy page (global rule, Joshua approved batch)
- Added /image-policy/ (content/image-policy/index.html): explains the two kinds of pictures on the site, real licensed Wikimedia Commons photos (credited on /credits/) and AI generated illustrations (labelled in their captions, listed on /credits/#ai); same header, nav, Cloudflare beacon and GA4 as every other page; self canonical; WebPage + BreadcrumbList JSON-LD. No new images added to this page, so it needs no /credits/ licence row.
- Footer (every page, via build.py): added an Image policy link next to Disclaimer, and a sentence pointing to it from the photo credits line. /credits/ page is unchanged and still linked.
- Every existing photo caption's Source, Photo credits and AI image credits link (36 content files, all pillars, blog posts and the homepage, plus the where do red pandas live blog index thumbnail) now points to /image-policy/ or /image-policy/#ai instead of /credits/ or /credits/#ai. The /credits/ page itself still has the full per-photo table and is linked from /image-policy/ and the footer.
- Added to sitemap.xml (lastmod 2026-11-18, self canonical) and llms.txt (Optional section). build.py and legal_gate.py --check both pass (56 pages, 0 held).

## 2026-11-20 — Compliance and engagement (no new article)
- Editorial policy at /editorial.html. Footer and the article byline ("PandasWise team") link to it.
- Related reading on posts and guides is now 3 to 4 thumbnail cards mid article and 3 to 4 at the end. AI images labelled, real photographs credited, both linking to the image policy. Blog index cards use the same pictures.
- Refreshed /blog/are-giant-pandas-still-endangered.html (sources checked 20 Nov 2026). Captive total in China updated from 808 at the end of 2025 to 830 on 3 November 2026 (Xinhua). IUCN mature count 500 to 1,000 kept distinct from the wild total. Same captive figure synced on conservation, FAQ and glossary.
- Quality pass on the two thinnest posts: /blog/are-giant-pandas-bears.html and /blog/where-do-giant-pandas-live.html.
- Homepage photo strip captions now link to the image policy.

## 2026-11-18 — Evergreen: Where do red pandas live?
- Published /blog/where-do-red-pandas-live.html (sources checked 18 Nov 2026, each HTTP 200: Smithsonian National Zoo species page, Smithsonian National Zoo red panda facts, WWF UK, San Diego Zoo Wildlife Alliance animals page, San Diego Zoo Wildlife Alliance Library distribution fact sheet) with 1 reused AI image (ai-red-panda-dusk.webp, caption links /credits/#ai), blog index, homepage card, credits, sitemap, llms.txt via build.py.

## 2026-12-31 — Rebrand: zoo entity lookups + question fact pages (PR only)
- Pattern from top portfolio sites: narrow questions + one structured lookup page per entity. Expanded the 15-click `/where-to-see-pandas` hub into `/zoos/` with one page per verified zoo or reserve (location, names from the official source only, viewing tips, official link, last verified). Existing hub URL kept; table rows now link into zoo pages.
- New evergreen Q pages: `/blog/how-much-do-pandas-weigh.html`, `/blog/how-big-are-pandas.html`, `/blog/how-many-giant-pandas-are-left.html` (Smithsonian, San Diego Zoo Wildlife Alliance, IUCN, Xinhua figures already used on pillars; no invented numbers).
- Homepage hero and tiles now lead with where-to-see, zoo lookups and common questions. Analytics, ads and consent markup left unchanged. Build + legal gate pass; deploy deferred (PR only, Pages serves `main`).
