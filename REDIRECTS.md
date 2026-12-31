# MeowWise redirects (rebrand 2026-12-31)

Thin posts consolidated into evergreen hubs or stronger guides. GitHub Pages cannot emit true HTTP 301s by itself. This repo ships:

1. HTML redirect stubs at the old URLs (`type: redirect` in `_src/`, noindex, meta refresh + destination canonical).
2. This list for Cloudflare Bulk Redirects / Single Redirects on `meowwise.com` (proxied). Apply these as **301** after merge; do not rely on meta refresh alone for SEO.

| From | To | Code | Reason |
| --- | --- | --- | --- |
| `https://meowwise.com/blog/why-do-cats-headbutt-you.html` | `https://meowwise.com/behavior.html` | 301 | Thin post (~400 words) |
| `https://meowwise.com/blog/what-are-cat-whiskers-for.html` | `https://meowwise.com/glossary.html` | 301 | Thin post (~500 words) |
| `https://meowwise.com/blog/why-do-cats-lie-in-the-sun.html` | `https://meowwise.com/care.html` | 301 | Thin post |
| `https://meowwise.com/blog/why-do-cats-bring-you-dead-animals.html` | `https://meowwise.com/blog/how-to-stop-cat-hunting.html` | 301 | Thin post; hunting cluster already covered |

## Ranking URLs kept (no redirect)

These keep their URLs, including pages that already answer a narrow question well:

- `/` (home rebranded to lookups; URL unchanged)
- `/breeds.html` (hub; new child lookups under `/breeds/*.html`)
- `/toxic-to-cats.html` (checker hub)
- `/blog/are-lilies-poisonous-to-cats.html`
- `/blog/why-do-cats-slow-blink.html` (sourced research post; kept)
- `/blog/can-cats-see-color.html`, `/blog/can-cats-taste-sweet.html`
- `/blog/do-cats-love-their-owners.html`, `/blog/do-cats-know-their-names.html`
- `/blog/how-many-litter-boxes-per-cat.html`, `/blog/why-do-cats-like-boxes.html`
- `/blog/why-do-cats-eat-grass.html`, `/blog/why-do-cats-meow-at-humans.html`
- `/blog/why-do-cats-purr.html`, `/blog/how-long-do-cats-live.html`
- Teacher and research URLs unchanged

## Cloudflare apply (after PR merge; not done in this PR)

Create Bulk Redirect list entries matching the table above (status 301, preserve query string optional). Do not change analytics, ads, or consent scripts when applying rules.
