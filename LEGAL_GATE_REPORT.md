# Legal gate report — meowwise.com (MeowWise)

Branch: `legal-gate-2027-01`  
Operator: Joshua Israel Ventures LLC (Florida LLC)  
Date: 2027-01-01  
Scope: P0 toxic-checker safe-verdict hold; P0 COPPA / nonessential tracking disable; license manifest; tests. **Do not merge or deploy without owner approval.** This report does not claim zero risk or legal compliance.

## Overlapping open PRs (do not assume merge order)

| PR | Title | Overlap with this gate |
|---|---|---|
| [#20](https://github.com/joshuaofisrael/meowwise/pull/20) | Rebrand MeowWise to breed and toxicity lookup pages | **Pending** — likely conflicts on toxic checker / IA |
| [#19](https://github.com/joshuaofisrael/meowwise/pull/19) | Improve sourced cat guides and add a chocolate toxicity page | Toxic / health content paths |
| [#18](https://github.com/joshuaofisrael/meowwise/pull/18) | Add original long guides and expand thin MeowWise pages | Content depth / AdSense-era pages |
| [#17](https://github.com/joshuaofisrael/meowwise/pull/17) | Load GA4 with Consent Mode v2 so visits are counted | Directly conflicts with animal-site tracking hold (live already loads GA4) |

## Live vs repo

Fetched live `https://meowwise.com/` during this sprint. **Live is ahead of `main` on tracking:** live loads `gtag/js?id=G-R5TMVXKZHJ` on every visit (Consent Mode with regional defaults; analytics granted outside EEA/UK/CH by default) plus Cloudflare Web Analytics beacon. Repo `main` previously gated GA4 behind Accept only. Privacy text on live also differs (Cloudflare Pages hosting; GA4 always loads). **Live-only content / config: fix must be ported to the live build after approval; this PR remediates the repo build.**

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved requirement / owner |
|---|---|---|---|---|---|---|---|
| meowwise.com | https://meowwise.com/toxic-to-cats.html | Checker presented **Non toxic** / safe-style verdicts (rose, spider plant, Boston fern, African violet, areca palm) and FAQ “which houseplants are safe”; unknown search returned silence (no fail-closed referral) | P0 | Live + repo rows with `class="h">Non toxic`; FAQ safe-plant list; search JS only filtered rows | Reversible `LEGAL_HOLD_TOXIC_SAFE_VERDICTS=true` in `_tools/gen_toxic.py` / `_build.py` docs; Non toxic display → **Not cleared** + poison-control referral (ASPCA APCC 888-426-4435, Pet Poison Helpline 855-764-7661; fees may apply); unknown search shows same fail-closed message; lilies remain **Emergency**; hold banner on page; `_legal_hold/README.md` | Local build shows no user-facing “Non toxic” label; unknown query surfaces referral; lily rows still Emergency | Qualified vet review before restoring non-toxic verdicts — **owner / vet** |
| meowwise.com | https://meowwise.com/ (sitewide) | Animal site with games + K–12 teachers materials; GA4 / CF beacon / AdSense policy language active or reserved; live loads GA4 + beacon before/without adequate COPPA classification | P0 | Live HTML loads gtag + beacon; `_build.py` `GA4_ID` / `CF_BEACON_TOKEN`; privacy + teachers claimed ads/analytics inconsistently | `LEGAL_HOLD_NONESSENTIAL_TRACKING=true`: do not inject GA4, CF beacon, AdSense, or Google Fonts; IDs kept in `_build.py` + HTML comment; `ads.txt` left intact (empty / detached); privacy rewritten for child-directed portions + disabled tracking; teachers/disclaimer/editorial/about/contact updated; adults-only contact notice | Consent test **local branch**: zero nonessential tracker requests in US + EEA-like, with and without `Sec-GPC:1` (`_legal_hold/consent-test-results.json`). Live still has trackers until deploy | COPPA classification + counsel; certified CMP if personalized ads return; port hold to live Cloudflare Pages — **counsel / Joshua** |
| meowwise.com | https://meowwise.com/privacy.html | Policy described consent-gated GA4 and possible AdSense; teachers page said “no analytics” while ads “may show”; child-directed portions not documented | P0 | `_src/privacy.html` (repo); live privacy (GA4 always loads); `_src/teachers/index.html` safety list | Document `/games/` + `/teachers/` as child-directed; state GA4/AdSense/CF analytics/personalized ads disabled; no child identifiers via contact; align disclosure pages | Legal-pages check: privacy/terms/disclaimer/contact/about present with LLC naming (`_legal_hold/legal-pages-check.json`) | Formal COPPA opinion — **counsel** |
| meowwise.com | photo / AI assets sitewide | Need asset-level license manifest; attribution ≠ permission | P0 / P1 | `images/credits.json`, `images/ai-assets.json`, `games/CREDITS.md`, `photo-credits.html` | Added `license-manifest.csv` (all image files covered; CC0 Commons photos + original AI/game/logo assets; Fredoka OFL noted as not fetched under hold) | Manifest covers every `images/*.{webp,png,jpg}`; no missing credit files | Independent confirmation of each Commons file license snapshot — **Joshua** (spot-check); no fabricated licenses |
| meowwise.com | https://meowwise.com/toxic-to-cats.html table headers | axe color-contrast serious on `th` (plum on dark `--lav` after neon restyle) | P1 | axe-core wcag2/2.1/2.2 AA on local build | `style.css` table header → dark text on light purple background | Re-scan: home, toxic, privacy = **0 violations** (`_legal_hold/a11y-scan-results.json`) | Manual WCAG 2.2 AA audit remaining — **qualified engineer**; automation ≠ conformance |
| meowwise.com | legal pages inventory | Need crawl of legal/contact surfaces | P1 | Site map + footer links | Ran `_tools/legal_pages_check.py`; all listed legal pages present; changed-page local links OK; live URLs 200 | See JSON evidence | Full sitemap crawl of every blog URL not re-audited line-by-line this sprint — **monitor** |
| meowwise.com | https://meowwise.com/terms.html | Terms present; LLC named | monitor | `terms.html` | no finding — left alone as adequate for this sprint | Present; LLC named | Counsel review of terms vs nonwaivable rights — **counsel** |
| meowwise.com | https://meowwise.com/games/ | Games original; localStorage scores only; no accounts | monitor | `games/CREDITS.md`, privacy | no finding on data collection design; tracking disabled sitewide strengthens posture | Local consent zero trackers includes game shell when loaded from same build | Keep no child identifiers if features expand — **Joshua** |
| meowwise.com | https://meowwise.com/teachers/ | Classroom printables; NGSS; no student accounts | monitor | teachers index + printables | Documented as child-directed; removed contradictory “may show AdSense” / “no analytics” claims | Legal-pages + privacy section | Classroom use still depends on teacher judgment — **monitor** |
| meowwise.com | datasets / scraping (portfolio P0 #1) | MeowWise not CoasterMap/WhichCabin/etc.; no RCDB/CruiseMapper/F1 imports found | monitor | Repo search / site purpose | no finding for third-party commercial dataset republication in this repo | N/A | If future import scripts added, rights check required — **Joshua** |
| meowwise.com | paid checkout / TaxDeedPack-style | No paid reports / checkout on MeowWise | monitor | No `/order` commerce flow | no finding | N/A | — |
| meowwise.com | Google Fonts | Third-party font request (IP to Google) | P0 adjacent | `_build.py` `FONT_LINKS` | Omitted while tracking hold true (system font stack) | Consent test local: no `fonts.googleapis` / `fonts.gstatic` | Self-host Fredoka under OFL if brand font required while hold remains — **Joshua** |

## Tests actually run

| Test | Result |
|---|---|
| `python3 _tools/gen_toxic.py` | 51 entries; safe-verdict hold on |
| `python3 _build.py` | 64 pages built |
| `python3 _tools/legal_gate.py --check` | held=none (repo content-review gate) |
| Consent test Playwright US + EEA-like, ±GPC, live + local | **Local branch: zero nonessential tracker requests** all stages. **Live: still fires gtag/beacon/fonts** (not yet deployed). Real geo-IP not simulated. Evidence: `_legal_hold/consent-test-results.json` |
| axe-core on `/`, `/toxic-to-cats.html`, `/privacy.html` | After th contrast fix: **0 violations**. Evidence: `_legal_hold/a11y-scan-results.json` |
| Legal pages + link check | Legal pages present; 0 local link issues on changed pages; live sample URLs HTTP 200. Evidence: `_legal_hold/legal-pages-check.json` |
| License manifest | `license-manifest.csv` written |

## Unresolved (owners)

1. **Counsel / Joshua:** COPPA actual-audience classification; whether games/teachers make the whole site child-directed; when (if ever) to re-enable analytics/ads; Google-certified CMP if personalized AdSense returns in EEA/UK/CH.
2. **Qualified vet review:** Restore of Non toxic / safe checker verdicts after hold.
3. **Joshua / ops:** Port this branch’s tracking hold to the live Cloudflare Pages build (live currently loads GA4); reconcile privacy hosting wording with live.
4. **Qualified engineer:** Manual WCAG 2.2 AA pass beyond axe; keyboard/consent flows if analytics return.
5. **Joshua:** Spot-verify Commons CC0 proof dates in `license-manifest.csv` (attribution is not extra permission).

## Flags to reverse later

See `_legal_hold/README.md`: `LEGAL_HOLD_TOXIC_SAFE_VERDICTS`, `LEGAL_HOLD_NONESSENTIAL_TRACKING`.
