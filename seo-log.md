# MeowWise SEO log

## 2026-10-08: v1 launch
Built: home, 9 guides (breeds, care, health, behavior, nutrition, kittens, senior cats, myths, glossary), blog index + 5 answer first posts, About, Contact (mailto + FormSubmit form), Privacy, thanks (noindex), 404 (noindex).
Signature tool: /toxic-to-cats.html "Is this plant or household item toxic to cats?" checker (51 entries; lilies flagship; cut flowers, houseplants, garden plants, essential oils, household and medicines, small food section; per entry anchor, risk level, call line first, sources and reviewed date; FAQPage). Second asset: /breeds.html breed health checklist (15 breeds, inherited conditions with DNA tests per UC Davis VGL and Cornell HCM breed list), deep linkable rows (#maine-coon etc) and breeder questions.
SEO: unique titles/descriptions, canonicals, OG + og.png, JSON-LD (WebSite, Organization on home; Article/BlogPosting with dates, citations; BreadcrumbList; FAQPage only for visible FAQs), sitemap with lastmod, robots.txt allowing all search and AI crawlers, llms.txt, IndexNow key file.
Every page footer: visible "Contact us" (mailto joshuaofisrael@gmail.com + link to form) and "Operated by Joshua Israel Ventures LLC".
Pending: Cloudflare beacon token (API token lacks Web Analytics permission), GSC verification token from Joshua, FormSubmit activation click, custom domain.

## Scorecard
| Date | Window | Impressions | Clicks | CTR | Avg pos | Indexed pages | Top100/20/10/3 queries | Growing pages | Declining pages | Conversions |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-08 | 7d | n/a (no GSC yet) | n/a | n/a | n/a | 20 URLs in sitemap | n/a | n/a | n/a | n/a |

## 2026-10-08 launch checks
- Live: all 20 sitemap URLs plus robots.txt, sitemap.xml, llms.txt, key file, og.png return 200; unknown path returns 404 page.
- IndexNow (api.indexnow.org): HTTP 202 for 21 URLs (20 pages plus llms.txt).
- Crawler UA spot check (Googlebot, Bingbot, GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Claude-SearchBot, Applebot, DuckAssistBot, Amazonbot): 200.
- Open: Cloudflare beacon (token lacks RUM permission), GSC verification token, FormSubmit activation.

## 2026-10-08 rebrand to MeowWise
- Reason: the previous name failed the trademark check (an existing cat care app and a published book use it). Planned domain: meowwise.com (no CNAME yet).
- Repo renamed to joshuaofisrael/meowwise; base path now /meowwise/. Old project path URLs return 404 (GitHub does not redirect project Pages after a rename).
- Live check: all 20 sitemap URLs plus robots.txt, sitemap.xml, llms.txt, key file, og.png, favicon, style.css return 200; 404 page works.
- IndexNow (api.indexnow.org): HTTP 202 for 21 URLs at the new location.
- og.png regenerated with the MeowWise name.
- FormSubmit: one test submission sent; activation email requested (pending Joshua's click).

## 2026-10-08 custom domain meowwise.com
- DNS: four GitHub apex A records plus www CNAME (verified with dig). CNAME file added; Pages custom domain set via API.
- Certificate: Let's Encrypt, approved for meowwise.com and www.meowwise.com, expires 2027-01-06. Enforce HTTPS on.
- All canonicals, OG URLs, JSON-LD, sitemap.xml, robots.txt Sitemap line, llms.txt and indexnow.sh now use https://meowwise.com/. 0 github.io strings in site output.
- Live: all 20 sitemap URLs plus robots.txt, sitemap.xml, llms.txt, key file, og.png return 200 over HTTPS. www and the old github.io path redirect to https://meowwise.com/.
- IndexNow (api.indexnow.org, host meowwise.com): HTTP 202 for 21 URLs.
- FormSubmit: one test from meowwise.com; activation email requested.
- Next: Search Console (domain property or HTML tag) when Joshua is back.

## 2026-10-08 pastel restyle and LLC legal pages (commit 04d4488)
- Restyle: pastel pink background #fff5fa, lavender #f1eafb, mint #b8ecd7, plum headings #5b2a86, links #6a2c9e, ink #2b2236. Fredoka 600 headings from Google Fonts (preconnect, display=swap, one weight). Inline SVG paw and yarn doodles. style.css 3166 to 5461 bytes. All text pairs checked at WCAG AA or better (see /workspace/animal-sites/cats/contrast-2026-10-08.txt).
- Legal: footer "© 2026 Joshua Israel Ventures LLC. All rights reserved. MeowWise is owned and operated by Joshua Israel Ventures LLC." plus Terms, Privacy, Disclaimer, Contact links on every page. New /terms.html and /disclaimer.html; privacy rewritten (LLC is controller); About says MeowWise is a brand of the LLC. JSON-LD Organization is the LLC with MeowWise as Brand; WebSite and Article publisher point to the LLC.
- Sitemap now 22 pages plus llms.txt. IndexNow: HTTP 200 for 23 URLs (all pages changed by the footer).
- Deferred to after 19:45 London (box load rules): screenshots at 390x844 and 1280x800, full live crawl, games hub.

## 2026-10-08 education campaign step 1: teachers hub, research page, Cite this page
- Opportunity: teacher and student searches ("cat worksheet for 3rd grade", "cat adaptations lesson plan", "cat facts for kids printable") plus citation friendly pages that educators, librarians and AI answer engines can recommend.
- New pages (8): /teachers/ hub (LearningResource, 7 NGSS PEs verified on nextgenscience.org: K-LS1-1, 1-LS1-2, 3-LS3-1, 4-LS1-1, 4-LS1-2, MS-LS4-5, HS-LS3-1), /teachers/cat-fact-sheet.html, /teachers/cat-worksheet-3rd-grade.html, /teachers/cat-adaptations-lesson-plan.html, /teachers/cat-quiz.html, /teachers/vocabulary.html, /research/ (CollectionPage with 19 ScholarlyArticle DOIs, every DOI checked against Europe PMC, Crossref or the publisher).
- Site wide: "Cite this page" box (APA 7, MLA 9, Chicago) and "Published / Last reviewed" line on every article, blog post, teacher page and the research page. Teachers nav item; footer links For teachers and Research; home tile. Print CSS (black on white, menus and footer extras hidden, answer keys on a new page).
- llms.txt: new "For teachers, students and researchers" section. Sitemap 29 pages plus llms.txt.
- Games: hub shows a "coming soon" note; it switches to a /games/ link automatically on the next build once games/index.html exists.
- Outreach target CSV kept local only (outreach/ is in .gitignore) because the repo is public.

## 2026-10-08 daily run: cat communication cluster plus fact article
- Data: no Search Console or analytics yet (both pending), so no query data to act on. Light run only (weekday 14:00 to 19:45 box load window).
- Highest EV action: build out the behavior and communication cluster, which already has the slow blink post. New answer first post "Do cats know their names?" (high volume question query; top results are mostly news rewrites of the 2019 study, so a page with the actual study design, numbers, the 2022 follow up and the limits adds value).
- Internal links: behavior pillar gets a "Do cats know their names?" card, the Saito 2019 source and a related link; slow blink post links to it; /research/ gains Saito 2019 and Takagi 2022 entries and the Saito 2013 entry now lists the post under Used on. Blog index description updated.
- Article sources (all opened): Saito et al. 2019 Sci Rep 9:5394 (10.1038/s41598-019-40616-4); Takagi et al. 2022 Sci Rep 12:6155 (10.1038/s41598-022-10261-5); Saito and Shinozuka 2013 Anim Cogn 16:685-690 (10.1007/s10071-013-0620-4). Details confirmed on Crossref.
- Schema: BlogPosting (publisher Joshua Israel Ventures LLC), FAQPage with 4 questions, BreadcrumbList. Sitemap 30 pages plus llms.txt.
- Live: new post HTTP 200 on meowwise.com. IndexNow (api.indexnow.org): HTTP 200 for 8 URLs (new post, behavior, slow blink, blog index, research, home, sitemap.xml, llms.txt).

## 2026-10-11 00:45 slot: fact article plus honest page dates
- Data: still no Search Console or analytics, so no query data. Light run.
- Highest EV technical fix: every page without a published key in front matter was taking the build day as its datePublished, so each rebuild made the whole site look newly published (the 9 Oct build had already moved 30 pages to 9 Oct). Pinned published (first git commit) and updated (last real edit) in front matter for all 37 source pages. Sitemap lastmod now reflects real edits (16 pages 8 Oct, 14 pages 9 Oct, 6 pages 11 Oct).
- Article: "Do cats love their owners?" (question query in the behavior cluster). Sources opened: Vitale, Behnke and Udell 2019 Current Biology 29(18):R864 to R865 (10.1016/j.cub.2019.08.036, figures checked in the article text and OSU release); Potter and Mills 2015 PLOS ONE 10(9):e0135109 (10.1371/journal.pone.0135109); Vitale Shreve, Mehrkam and Udell 2017 Behav Processes 141:322 to 328 (10.1016/j.beproc.2017.03.016). Crossref and Europe PMC abstracts checked.
- Internal links: behavior pillar card plus source plus related, names post related, three new /research/ entries, blog index description.

## 2026-10-12 00:45 slot: purring article plus purring cluster links
- Data: still no Search Console or analytics, so no query data. Light run.
- Highest EV action: "why do cats purr" is one of the biggest cat question queries, and behavior and myths already mention purring with no deeper page. New answer first post, linked from the behavior pillar card, the myths purring card, related lists, /research/ (two new entries, now 24 papers) and the blog index description.
- Sources opened: Herbst et al. 2023 Current Biology 33(21):4727 to 4732.e4 (10.1016/j.cub.2023.09.014, Crossref plus Europe PMC abstract); McComb et al. 2009 Current Biology 19(13):R507 to R508 (10.1016/j.cub.2009.05.033, Crossref, ADS summary and article text figures); NC State CVM Q and A with Dr. Barbara Sherman (page opened).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated pinned to 2026-10-12; behavior, myths, research and blog index updated: bumped for real edits. Sitemap 36 URLs incl. llms.txt.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, behavior, myths, research, blog index, home, sitemap.xml, llms.txt). Commit 3788035.

## 2026-10-13 00:45 slot: sweet taste article plus nutrition cluster glue
- Data: still no Search Console or analytics (CF_BEACON_TOKEN empty, no token Joshua provided for Web Analytics found in notes or store), so no query data. Light run.
- Highest EV light action: the nutrition pillar was the only main pillar with zero links into the blog and no taste content, although "can cats taste sweet" and "why do cats love tuna" are common question queries and the site already cites Li 2005 on four teacher pages. Added a "What cats can taste" answer first card (anchor #taste), a new FAQ question (feeds the FAQPage schema), a Keep reading link to the new post and two peer reviewed sources on /nutrition.html. This opens a nutrition cluster alongside behavior.
- Article: "Can cats taste sweet?" https://meowwise.com/blog/can-cats-taste-sweet.html. Sources opened: Li et al. 2005 PLoS Genetics 1(1):e3 (10.1371/journal.pgen.0010003, Crossref plus Europe PMC abstract); Li et al. 2006 J Nutr 136(7):1932S to 1934S (10.1093/jn/136.7.1932S, Crossref plus PMC full text); McGrane et al. 2023 Chemical Senses 48:bjad026 (10.1093/chemse/bjad026, Crossref plus Europe PMC abstract); Lei et al. 2015 PLOS ONE 10(10):e0139670 (10.1371/journal.pone.0139670, Crossref plus Europe PMC abstract).
- /research/: three new entries (Lei 2015, Li 2006, McGrane 2023; now 27 papers), Li 2005 Used on now lists the post and nutrition. Blog index description updated.
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-13 on the new post; nutrition, research and blog index updated: bumped for real edits. Sitemap 37 URLs incl. llms.txt.
- Live: new post HTTP 200, nutrition #taste card live. IndexNow: HTTP 200 for 7 URLs (post, nutrition, research, blog index, home, sitemap.xml, llms.txt). Commit 797f1fc.

## 2026-10-14 00:45 slot: color vision article plus myths colorblind glue
- Data: still no Search Console or analytics (CF_BEACON_TOKEN empty), so no query data. Light run.
- Highest EV light action: myths page said cats are not aloof and linked slow blink / purr posts, but still carried the very common "cats are completely colorblind" claim gap. Added an 11th myth card (#colorblind), FAQ question and Clark 2016 source on /myths.html, plus a keep reading line on the teachers adaptations eyes section. That pulls the new answer first post into the myths and education clusters.
- Article: "Can cats see color?" https://meowwise.com/blog/can-cats-see-color.html (~1100 words source). Sources opened: Clark and Clark 2016 Exp Eye Res 153:23 to 26 (10.1016/j.exer.2016.10.002, Crossref plus PubMed abstract); Daw and Pearlman 1970 J Physiol 211:125 to 137 (10.1113/jphysiol.1970.sp009270, Crossref, PubMed, PMC full text); Loop et al. 1987 J Physiol 382:537 to 553 (10.1113/jphysiol.1987.sp016383, Crossref plus PubMed); Linberg et al. 2001 J Comp Neurol 430:343 to 356 (10.1002/1096-9861(20010212)430:3<343::AID-CNE1035>3.0.CO;2-U, Crossref plus PubMed).
- /research/: four new entries (now 31 unique papers listed as 33 rows including a pre-existing Vitale duplicate). Blog index description updated.
- News: no same day general audience cat news post. Mid October media covered an FIP MF-ICC diagnostic trial (primary JFMS paper April 2026); skipped rather than stretch into a NewsArticle without a dedicated news type.
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-14 on the new post; myths, research, blog index and adaptations updated: bumped. TODAY in _build.py is 2026-10-14. Sitemap 38 pages plus llms.txt (39 locs live).
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, myths, research, blog index, adaptations lesson, home, sitemap.xml, llms.txt). Commit 3a6f3db. CF_BEACON_TOKEN still empty. Expenses: none.

## 2026-10-15 00:45 slot: air righting article plus myths always-land glue
- Data: still no Search Console query data in use (GSC meta tag is live on home from prior commit d1a8bd1; CF_BEACON_TOKEN empty), so no query metrics. Light run.
- Highest EV light action: myths already covered colorblind and aloof myths but not the very common "cats always land on their feet" claim. Added a twelfth myth card (#always-land), FAQ question and Kane/Cremieux sources on /myths.html, plus an air-righting glossary term, so the new answer first post feeds the myths and glossary clusters.
- Article: "How do cats land on their feet?" https://meowwise.com/blog/how-do-cats-land-on-their-feet.html (~930 words body). Sources opened: Kane and Scher 1969 Int J Solids Struct 5(7):663 to 670 (10.1016/0020-7683(69)90086-9, Crossref plus PDF text); Arabyan and Tsai 1998 Biol Cybern 79:393 to 401 (10.1007/s004220050488, Crossref plus PubMed abstract); Cremieux, Veraart and Wanet 1984 Exp Brain Res 54:564 to 566 (10.1007/BF00235481, Crossref plus PubMed abstract); Windle and Fish 1932 J Comp Neurol 54:85 to 96 (10.1002/cne.900540107, Crossref).
- /research/: new Locomotion and reflexes section with four entries. Blog index description updated. TODAY in _build.py is 2026-10-15.
- News: no relevant same day NewsArticle (Urban Cat Coalition / doorstep kitten stories noted; skipped).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-15 on the new post; myths, research, glossary and blog index updated: bumped for real edits.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, myths, research, glossary, blog index, home, sitemap.xml, llms.txt). Commit b465ff5. CF_BEACON_TOKEN still empty. Expenses: none.

## 2026-10-16 00:45 slot: meow at humans article plus behavior/glossary glue
- Data: still no Search Console query metrics in use (CF_BEACON_TOKEN empty), so no query data. Light run.
- Highest EV light action: behavior already covered purr, names, love and kneading with no dedicated meow page, though "why do cats meow" is a high volume question query and the glossary had no meow term. Added a behavior pillar card, FAQ question and Nicastro 2004 source on /behavior.html, plus a glossary meow term, so the new answer first post feeds the behavior and glossary clusters.
- Article: "Why do cats meow at humans?" https://meowwise.com/blog/why-do-cats-meow-at-humans.html (~1100 words body). Sources opened: Nicastro 2004 J Comp Psychol 118(3):287 to 296 (10.1037/0735-7036.118.3.287, Crossref plus Europe PMC abstract); Nicastro and Owren 2003 J Comp Psychol 117(1):44 to 52 (10.1037/0735-7036.117.1.44, Crossref plus Europe PMC abstract); Yeon et al. 2011 Behav Processes 87(2):183 to 189 (10.1016/j.beproc.2011.03.003, Crossref plus Europe PMC abstract); Tavernier et al. 2020 J Vet Sci 21(1):e18 (10.4142/jvs.2020.21.e18, Crossref plus open access PDF).
- /research/: four new Behavior and cognition entries. Blog index description updated. TODAY in _build.py is 2026-10-16.
- News: no relevant same day NewsArticle (Global Cat Day / National Feral Cat Day PR and local rescue stories; skipped).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-16 on the new post; behavior, research, glossary and blog index updated: bumped for real edits.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, behavior, glossary, research, blog index, home, sitemap.xml, llms.txt). Commit 4a2cc3a. CF_BEACON_TOKEN still empty. Expenses: none.

## 2026-10-18 00:45 slot: why cats like boxes article plus behavior/care/research glue
- Data: still no Search Console query metrics in use (CF_BEACON_TOKEN empty), so no query data. Light run. 17 Oct slot skipped for Shabbat.
- Highest EV light action: "why do cats like boxes" is a high volume question query with no MeowWise answer; the care page already listed a safe place need but linked nowhere. Added a behavior pillar card, FAQ question and Vinke 2014 source on /behavior.html, linked the care page safe place line to the new post, and added three papers to /research/ (Behavior and cognition) plus the new post to Ellis 2013 Used on.
- Article: "Why do cats like boxes?" https://meowwise.com/blog/why-do-cats-like-boxes.html (~1000 words body). Sources opened: Vinke, Godijn and van der Leij 2014 Appl Anim Behav Sci 160:86 to 93 (10.1016/j.applanim.2014.09.002, Crossref plus abstract and results via Utrecht thesis PDF and archived ScienceDirect page); Kry and Casey 2007 Animal Welfare 16(3):375 to 383 (10.1017/S0962728600027196, Crossref abstract); Smith, Chouinard and Byosiere 2021 Appl Anim Behav Sci 240:105338 (10.1016/j.applanim.2021.105338, Crossref plus ScienceDirect highlights and results text); Ellis et al. 2013 JFMS 15(3):219 to 230 (Crossref plus Europe PMC abstract).
- News: no news post. Candidate noted: Wingerd et al. PLOS One Giardia duodenalis prevalence in 157,000+ North American cat stool samples (ScienceAlert 17 Oct 2026); not written this slot (primary paper not yet opened, IndexNow already used).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-18; behavior, care, research and blog index updated: bumped for real edits. TODAY in _build.py is 2026-10-18.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, behavior, care, research, blog index, home, sitemap.xml, llms.txt). Commit 1653e49. Sitemap 41 pages plus llms.txt. Expenses: none.

## 2026-10-19 00:45 slot: why cats like catnip article plus behavior/toxic checker/research glue
- Data: no Search Console query data in use yet; Cloudflare Web Analytics beacon now present on every page (commit 92185ae, added outside this slot). Light run.
- Highest EV light action: "why do cats like catnip" is a high volume question query with no MeowWise answer; the toxic checker catnip row and behavior pillar had no explanation. Added a behavior pillar card and FAQ question, linked the toxic checker catnip row to the post (also synced in _tools/gen_toxic.py so a regenerate keeps it), and added three papers to /research/ (Behavior and cognition).
- Article: "Why do cats like catnip?" https://meowwise.com/blog/why-do-cats-like-catnip.html (~1000 words body). Sources opened: Uenoyama et al. 2021 Sci Adv 7(4):eabd9135 (PMC7817105 full text); Uenoyama et al. 2022 iScience 25(7):104455 (PMC9308154 full text); Bol et al. 2017 BMC Vet Res 13:70 (PMC5356310 full text); Todd 1962 J Hered 53(2):54 to 56 (Crossref record; inheritance claim attributed via Uenoyama 2021); ASPCA catnip page.
- News: no news post (Giardia PLOS One candidate from 18 Oct not pursued; no time inside slot).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-19; behavior, toxic checker, research and blog index updated: bumped for real edits. TODAY in _build.py is 2026-10-19.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 8 URLs (post, behavior, toxic checker, research, blog index, home, sitemap.xml, llms.txt). Commit 3a3b29d. Sitemap 42 pages plus llms.txt. Expenses: none.

## 2026-10-20 00:45 BST slot
- Highest EV light action: "how long do cats live" is a very high volume question query and MeowWise had no lifespan answer anywhere (senior page covered stages and diseases only). Added a "How long do cats live?" card and a lifespan FAQ question to the senior cat page with O'Neill 2015 and Teng 2024 as sources, three papers to /research/ (Genetics and health), and the topic to the blog index description.
- Article: "How long do cats live?" https://meowwise.com/blog/how-long-do-cats-live.html (~1030 words body, breed table). Sources opened: O'Neill et al. 2015 JFMS 17(2):125 to 133 (Europe PMC abstract, PMC10816413); Teng et al. 2024 JFMS 26(5):1098612X241234556 (PMC11156239 full text: breed table, odds ratios); Montoya et al. 2023 Front Vet Sci 10:1082102 (PMC9989186 abstract); Quimby et al. 2021 AAHA/AAFP Life Stage Guidelines (Crossref and abstract).
- News: none posted (no time inside slot).
- Schema: BlogPosting with LLC publisher, FAQPage (4 questions), BreadcrumbList. published and updated 2026-10-20; senior, research and blog index bumped for real edits. TODAY in _build.py is 2026-10-20. Sitemap 43 pages plus llms.txt. Expenses: none.
- Live: new post HTTP 200. IndexNow: HTTP 200 for 7 URLs (post, senior, research, blog index, home, sitemap.xml, llms.txt). Commit 0df25e2.

## 2026-10-21
- Published /blog/why-do-cats-eat-grass.html (Hart et al. 2021 Animals main paper). Internal links from behavior pillar (card + FAQ), toxic checker houseplant FAQ, research page (3 papers), blog index. IndexNow HTTP 200 for 8 URLs. Commits dc8c762, a2f453d.

## 2026-10-24
- Slot skipped for Shabbat.

## 2026-10-25
- Joshua's copyright order: LLC line and mailto removed from sitewide footer and non legal pages; Organization JSON-LD now MeowWise with parentOrganization Joshua Israel Ventures LLC; trade name copyright line added to terms, privacy, disclaimer. Commits 90ef01c, 96a364a.
- Published /blog/are-cats-left-or-right-pawed.html (McDowell et al. 2018 Animal Behaviour main paper). Internal links from behavior pillar (card + FAQ), research page (3 papers), blog index. IndexNow HTTP 200 for 13 URLs. Commit dd088e8.
## 2026-10-26
- Published /blog/why-are-orange-cats-usually-male.html (Kaelin et al. 2025 Current Biology main paper; Toh et al. 2025; Szczerbal et al. 2026). Internal links from breeds page (coat color card + related), glossary (calico and tortoiseshell), research page (3 papers), blog index. IndexNow HTTP 200 for 8 URLs. Commit 313273d.
- 2026-10-27: Published /blog/how-to-stop-cat-hunting.html (Cecchetti et al. 2021 Current Biology main paper; Ruxton et al. 2002; Lockwood et al. 2025; Loss et al. 2013). Internal links from behavior pillar (hunting card + FAQ), research page (4 papers), blog index. IndexNow HTTP 200 for 7 URLs. Commit d716d50.

## 27 Oct 2026 (evening): legal-hold gate
- Added _tools/legal_gate.py, the build integration and a pre-push hook, plus images/ai-assets.json. All 47 live pages and the 27 Oct post how-to-stop-cat-hunting passed. Nothing is held. How-to: /workspace/animal-sites/cats/HOLD_GATE.md

## 2026-11-02: why do cats knead article plus first blog thumbnails
- Highest EV action: the brief's gap list flagged kneading as covered only by a behavior card and a glossary line, with no dedicated post, while "why do cats knead" is a common question query. Wrote the post, expanded the behavior kneading card (id anchor, 2024 ethogram cite, link) and its FAQ answer, added a myths card plus FAQ entry on overinterpreting kneading as always calm, a kittens weaning mention, and a glossary link.
- Article: "Why Do Cats Knead? The Science Behind Making Biscuits" https://meowwise.com/blog/why-do-cats-knead.html (1199 words body). Sources opened and checked on Crossref: Kappel, Riedel, Becker, Hicks, Warlich-Zach and Ganslosser 2024 Pets 1(3):284 to 314, domestic cat ethogram (10.3390/pets1030021); Turner and Bateson (Eds.) 2013 The Domestic Cat 3rd ed, Cambridge University Press (10.1017/CBO9781139177177); Bradshaw, Neville and Sawyer 1997 Appl Anim Behav Sci 52(3 to 4):373 to 379, pica and oral behaviour (10.1016/S0168-1591(96)01136-7); International Cat Care "Why do cats..?" guidance. Europe PMC had no hits for the Kappel 2024 and Bradshaw 1997 DOIs (new MDPI title, older pre-PMC paper); Crossref metadata was a full match for all three so no claim rests on an unverified source.
- Images: owner's standing rule (photorealistic AI thumbnail doubling as the front page card image, plus a second body image, no faces, no logos, no text) took priority over any older image instruction on the site. Generated and added images/ai-cat-kneading-blanket.webp (hero, also the new blog index thumbnail) and images/ai-cat-kneading-cushion-windowseat.webp (mid body), both 1152x864 WebP, both logged in images/ai-assets.json and on /photo-credits.html. Added a thumb/thumb_alt front-matter field and a {{BLOG_LIST}} template change (_build.py, style.css) so blog index and home cards can show a post thumbnail; existing posts without the field are unaffected.
- Schema: BlogPosting with publisher MeowWise (parentOrganization Joshua Israel Ventures LLC), FAQPage (5 questions), BreadcrumbList. published and updated 2026-11-02 on the new post; behavior, kittens, myths, glossary, research and blog index bumped for real edits. TODAY in _build.py is 2026-11-02. Sitemap 52 pages plus llms.txt.
- Found and fixed in passing: /blog/ index description was already 162 characters, over the sitewide 155 character limit, before this run touched it; rewritten to 137 characters while adding kneading to the topic list.
- Legal gate: `python3 _tools/legal_gate.py --check` passed clean (held=none) before push; pre-push hook was missing on this checkout and was reinstalled from _tools/pre-push.
- PR: https://github.com/joshuaofisrael/meowwise/pull/1, merged (fast-forward of main, no squash/rebase available through the PR tooling in this environment). Live: new post plus all five updated pillar pages, blog index/home thumbnails, both new images and photo-credits.html all HTTP 200 (GitHub Pages took about 30 seconds to rebuild from main). IndexNow: HTTP 200 for 8 URLs (post, behavior, myths, kittens, glossary, research, blog index, sitemap.xml). Commit 15e42fc. Expenses: none (image generation via the existing agent toolset).

## 2026-11-05: AdSense prep
- Added root ads.txt with the Google publisher line. No AdSense script.
- Privacy Advertising section now discloses Google AdSense, cookies and third-party ad vendors, and the opt-out at https://adssettings.google.com. About and disclaimer no longer say the site has no advertising.
- New /editorial-disclosure.html (editorial process, labelled AI images, ads separate from guides), linked in the footer with About, Contact, Privacy and Terms.
- robots.txt allows Mediapartners-Google. Legal gate passed. No AdSense application and no spend.

## 2026-11-12 — Evergreen: Why do cats bring you dead animals?
- Published /blog/why-do-cats-bring-you-dead-animals.html (written by Grok Bot; PetMD, Tufts Catnip, Live Science, Loss et al. 2013 DOI checked on Crossref and abstract read on Europe PMC) with 1 reused AI image (ai-cat-eating-grass-outdoors.webp), blog index/homepage card, sitemap, llms.txt. Links to how-to-stop-cat-hunting for prevention.

## 2026-11-13 — Evergreen: Why do cats lie in the sun?
- Published /blog/why-do-cats-lie-in-the-sun.html (written by Grok Bot; The Cat Vet, Reader's Digest, Catster, Veterinary Ireland Journal, all loaded 13 Nov 2026) with 1 reused AI image (ai-cat-windowsill-sunlight.webp), blog index/homepage card, sitemap, llms.txt, _src copy.

## 2026-11-16 — Evergreen: How to introduce two cats safely
- Published /blog/how-to-introduce-two-cats-safely.html (ChatGPT draft, sources checked 16 Nov 2026: Cats Protection page loaded and claims matched; unsupported claim removed) with 1 reused image (a-black-and-an-orange-kitten-3.webp, source link to photo credits), blog index/homepage card, sitemap, llms.txt, _src copy.

## 2026-11-18 — Evergreen: Why do cats get the zoomies?
- Published /blog/why-do-cats-get-the-zoomies.html (Cats Protection, VCA Animal Hospitals kitten and general zoomies pages, and Hazel, Goncalves Costa and Henning in The Conversation, all loaded 18 Nov 2026) with 1 reused AI image (ai-kittens-playing-with-yarn.webp, source link to photo credits), blog index/homepage card, sitemap, llms.txt, _src copy.

## 2026-11-18 — Image policy page (global rule, Joshua's 10:03 AM ET batch)
- Added /image-policy/ (new `_src/image-policy/index.html`, type page, no sources required): states MeowWise uses two kinds of photo-style images (AI generated photorealistic illustrations, and real CC0-licensed cat photographs from Wikimedia Commons), labelling for each, and points to the existing /photo-credits.html for the full per-image list (kept as is, not replaced). No new images generated or added; no facts/figures invented.
- Linked /image-policy/ in the sitewide footer (`_build.py`, next to Photo credits) and added it to llms.txt's Optional section (also added photo-credits.html there, previously missing).
- Repointed every photo caption's Source/Credits link from `/photo-credits.html` to `/image-policy/` across the site (43 `<figcaption>` links in 27 `_src` pages: home, breeds, care, health, behavior, nutrition, kittens, senior-cats, teachers/index, and 18 blog posts). `/photo-credits.html` itself is unchanged and still reachable from /image-policy/ and the footer. Bumped `updated` to 2026-11-18 on exactly those 27 pages (figcaption content materially changed); left pages that only picked up the new sitewide footer link untouched, matching the 5 Nov 2026 editorial-disclosure.html precedent of not treating a footer nav addition alone as a lastmod-worthy change.
- Legal gate (`python3 _tools/legal_gate.py --check`) passed clean, held=none, before push. Cloudflare beacon and GA4 untouched (same tokens) on every page, including the new one.
- Covered now: https://meowwise.com/image-policy/ | Image policy (new).

## 2026-11-20 — Thumbnail next-reads and three health refreshes
- Compliance gap: related links were plain text. The template now places 3 to 4 "Read next" cards in the middle of articles and guides and 3 to 4 "Keep reading" cards at the end. A card uses the destination page's existing photo when that page has one. Each photo is labelled Photo or AI-generated and links to /image-policy/. The cards are underlined titles, not buttons.
- Home and blog index cards use the same photo (front matter thumb, otherwise the first photo already in the post) and the same label.
- Refreshed on 20 Nov 2026. datePublished stays 2026-10-08. Sitemap lastmod is 2026-11-20 only on these three posts and on llms.txt:
  - /blog/are-lilies-poisonous-to-cats.html. Re-read the FDA lily page, the UC Davis lily page (dated 12 February 2020) and the ASPCA lily entry. Added gloriosa (flame) lily and Peruvian lily from the FDA table, the FDA 24 to 72 hour clock beside the UC Davis 36 to 72 hour clock, and a compare box into the toxic checker.
  - /blog/cat-straining-to-pee.html. Re-read Cornell's feline lower urinary tract page (page says updated October 2016) and the PubMed abstract of Taylor and colleagues, 2025 iCatCare consensus guidelines (39935081). Hospitalization is a few days to several weeks, matching Cornell. Reused images/ai-cat-vet-examination-table.webp. No new image.
  - /blog/how-often-should-a-cat-see-the-vet.html. Re-read the AAHA/AAFP life stage page, AVMA News on the 2021 AAFP senior guidelines (28 July 2021), Cornell chronic kidney disease (updated January 2025, including the 60% hypertension figure) and Cornell dental disease (updated June 2017). Reused images/ai-senior-tabby-cat-resting-on-blanket.webp. No new image.
- Legal gate held=none. AdSense head tag, ads.txt, GA4 and the Cloudflare beacon were not changed.

## 2026-12-31 — Lookup rebrand (breed + toxic pages)
- Pivot: home and hubs emphasize narrow evergreen lookups (one page per breed; is-[item]-toxic-to-cats pages) instead of a broad cat-care blog pitch. Homepage GSC avg position was ~65.
- Added 15 `/breeds/*.html` lookup pages from the existing breeds table + Cornell/UC Davis/iCatCare sources already on the hub. Consistent Field/Detail table on every breed page. Hub `/breeds.html` URL kept; rows link to lookups.
- Added 38 `/blog/is-*-toxic-to-cats.html` pages from `_tools/gen_toxic.py` ENTRIES only (no invented symptoms). Each page uses front-matter `vetbox: yes` (vet disclaimer box). Lily ranking URL `/blog/are-lilies-poisonous-to-cats.html` kept. Checker rows link to lookup pages.
- Thin posts turned into redirect stubs (noindex + meta refresh + destination canonical). True HTTP 301 list in `REDIRECTS.md` for Cloudflare after merge:
  - `/blog/why-do-cats-headbutt-you.html` → `/behavior.html`
  - `/blog/what-are-cat-whiskers-for.html` → `/glossary.html`
  - `/blog/why-do-cats-lie-in-the-sun.html` → `/care.html`
  - `/blog/why-do-cats-bring-you-dead-animals.html` → `/blog/how-to-stop-cat-hunting.html`
  - Kept `/blog/why-do-cats-slow-blink.html` (sourced research post with many internal links)
- Ranking URLs kept (boxes, litter boxes, color vision, sweet taste, love, meow, grass, lilies, teachers, toxic checker, breeds hub, etc.).
- GA4, Cloudflare beacon, consent banner and ads.txt untouched. Legal gate held=none. PR only; no merge/deploy.
