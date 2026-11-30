# AppDev.in — Plan, price, build & launch your app

Independent platform for app builders: 10 free in-browser tools, 12 in-depth guides, 7 interactive learning roadmaps,
an 80-term glossary, auto-updated news / videos / framework-release hubs, a 5-step lead-generation brief, partner network,
monthly contests, careers & talent pool, supporter pledges and advertising pages. Monetised with Google AdSense (Auto ads).

"App dev" is used descriptively (application development). AppDev.in is not affiliated with Apple, Google, Meta,
JetBrains or any company using a similar name — see `trademark.html`.

The phase-wise build prompt is in [`BUILD-PROMPT.md`](BUILD-PROMPT.md).

## Structure

| Path | What it is |
| --- | --- |
| `index.html`, `*.html`, `tools/`, `guides/` | Generated static pages — edit the Python in `scripts/`, not the HTML |
| `assets/css/site.css` | Design tokens and components (light + dark) |
| `assets/js/site.js` | Theme, navigation, search (Ctrl/⌘ K or `/`), consent, feeds, roadmaps, glossary, countdowns |
| `assets/js/forms.js` | Multi-step briefs, choice cards, draft autosave, spam defence, private delivery |
| `assets/js/tools.js` | All 10 tools + the home quick estimator (incl. in-browser PNG + ZIP generation) |
| `data/` | `tips.json`, `search-index.json` (built); `news.json`, `videos.json`, `releases.json`, `meta.json` (auto-refreshed) |
| `scripts/build.py` | Builds every page, search index, sitemap, robots, ads.txt, manifest and icons |
| `scripts/content_guides.py`, `pages_tools.py`, `pages_site.py`, `glossary.py` | Page content |
| `scripts/refresh.py` | Pulls platform blog feeds, YouTube channel feeds and GitHub release feeds; keeps old data if a source fails |
| `.github/workflows/auto-refresh.yml` | Runs `refresh.py` four times a day and commits changes |

## Build locally

```bash
python3 scripts/build.py      # regenerate pages, data, sitemap, search index and icons (Pillow optional)
python3 scripts/refresh.py    # optional: pull live news, videos and releases
python3 -m http.server 8000   # preview at http://localhost:8000
```

## Hosting (GitHub Pages, free plan)

1. Repository **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**.
2. DNS for **appdev.in**: `A` records 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 and a `www` `CNAME` to `webworksa1.github.io`.
   The `CNAME` file already contains `appdev.in`. Tick **Enforce HTTPS** once the certificate is issued.
3. Submit `https://appdev.in/sitemap.xml` in Google Search Console.
4. Apply to AdSense once `https://appdev.in/ads.txt` resolves. In AdSense, enable **Auto ads** and a Google-certified CMP
   (**Privacy & messaging → European regulations**) for EEA/UK/Swiss visitors.

## Forms

All forms post to FormSubmit's AJAX endpoint. The destination inbox is assembled in JavaScript only at submit time from an
encoded list (`Q` in `assets/js/forms.js`) and never appears in page text, markup or this repository in readable form.
The first submission triggers a one-time FormSubmit activation email that must be confirmed. After activation FormSubmit
offers a random alias string; replacing the encoded list with that alias keeps the inbox out of network requests too.

Form types (subject prefix `[AppDev.in]`): project brief, contact, contest entry, job application, talent pool,
support pledge, advertising enquiry, partner application, newsletter.

## Lead routing playbook

1. Triage each brief within one business day (budget, platform, timeline, completeness).
2. Ask at most two clarifying questions by the client's preferred channel.
3. Introduce up to three partners whose specialism, minimum project size and time zone fit (consent is captured in the form).
4. Follow up at day 7 and day 30; record outcome for partner quality scores.

## Editable business settings

- Contest themes, prizes, rules: `contests` in `scripts/pages_site.py`
- Supporter tiers and allocation: `tiers`, `alloc` in `scripts/pages_site.py`
- Open roles: `roles` in `scripts/pages_site.py`
- Ad placements and rates: `places` in `scripts/pages_site.py`
- Cost model (base hours, feature hours, rates): `COST`, `FEATURES` in `assets/js/tools.js`
- News feeds, video channels, tracked repos: `FEEDS`, `CHANNELS`, `REPOS` in `scripts/refresh.py`

Rebuild with `python3 scripts/build.py` after edits.
