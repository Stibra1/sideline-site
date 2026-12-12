# sideline.no

Static site for https://sideline.no (GitHub Pages, custom domain). Plain HTML/CSS, no build step, self-hosted fonts (Plus Jakarta Sans and Oswald, OFL, `assets/fonts/`). Since November 2026 in the design of spons.sideline.no: `assets/site.css` (the same tokens; light, dark on dark devices) and `assets/site.js` (header shadow, phone menu). The front pages are written by `tools/make_home.py` (head from `tools/home_head_{nb,en}.html`), the support and privacy pages by `tools/make_shared_pages.py`; the app pages by `tools/make_apps.py`, the guides by `tools/make_guides.py`; all use the shared head, header and footer in `tools/site_frame.py`. Edit those and re-run, not the HTML. Re-run all after a change to the frame, then `tools/make_sitemap.py` last: it builds `sitemap.xml` from every page without noindex.

English pages live under `/en/` (Dec 2026). Every `mailto:` link and the JSON-LD with the address are wrapped in Cloudflare's `email_off` comments (`protect_mail` in `site_frame.py`), so Email Obfuscation does not turn them into `/cdn-cgi/l/email-protection` links that crawlers see as 404s. The front page's film loads nothing until it is on screen (`assets/site.js`), and not at all with reduced motion or Save-Data. No cookies, no analytics or advertising tags (the Google tag was removed on 21 November 2026).

| Path | Content |
|---|---|
| `/` · `/en/` | Front page (NB · EN): photo hero with one message and «Prøv Spons gratis», a trust strip, Sideline Spons in depth (three steps, the 45-second film on the NB page, store badges, the Vipps band in NB), Sideline Matchday in a band of its own (screenshot, four points, a ghost button to matchday.sideline.no: more visible than the store apps, never above Spons), the other apps (Insights, Football, Handball, Basketball, Playbook), about, a last call. Matchday is also in the header and first in the footer's app column. Everything about Spons links to spons.sideline.no |
| `/matchday/` · `/en/matchday/` | Sideline Matchday: what it does (the demo's attacking move animated in the hero; Matchday's own marketing screenshots from Stibra1/matchday docs/marketing/2026-11, resized into `assets/img/md/`, PC shots in a browser frame and phone shots in a phone frame), facts, price, the apps coming soon (`#apper`, the badges are not links until the apps are out), questions. Written by `tools/make_matchday.py`; the animations (`assets/img/matchday-{attack,defend}-{nb,en}.svg`) by `tools/make_matchday_anim.py` from the demo's own positions in Stibra1/matchday |
| `/football/` `/handball/` `/insights/` `/basketball/` `/playbook/` · `/en/…` | A page per coach app: features, facts, questions, MobileApplication and FAQPage schema (`tools/make_apps.py`, facts from each app's README in Stibra1/coachboard) |
| `/guider/` | Norwegian guides for coaches (kampplan, spillformer, spilletid), Article schema (`tools/make_guides.py`). No links to the federation (Stian). |
| `/support/` · `/en/support/` (old `/support/en/` redirects) | Support for all Sideline apps |
| `/privacy/` · `/en/privacy/` (old `/privacy/en/` redirects) | Privacy policy for all Sideline apps |
| `/handball/support/…`, `/handball/privacy/…`, `/handball/` | Redirect to the shared pages |

Contact: support@sideline.no

## App Store links

The badges are the `<a class="badge" data-app="...">` elements in `index.html` and `en/index.html`:

- `spons`: https://apps.apple.com/no/app/sideline-spons/id6824289338 (Spons block; English page without /no/) and Google Play https://play.google.com/store/apps/details?id=no.braastad.sideline.spons
- `insights`: https://apps.apple.com/no/app/sideline-insights/id6818266063
- `handball`: https://apps.apple.com/no/app/sideline-handball/id6817756823
- `football`: https://apps.apple.com/no/app/sideline-football/id6816678735
- `basketball`: https://apps.apple.com/no/app/sideline-basketball/id6819058783
- `playbook`: https://apps.apple.com/no/app/sideline-playbook/id6820581905 (free; card image from the app's 1.0.4 store screenshots, 04-drill)

Badges are official Apple artwork from Apple Marketing Tools (`assets/badges/app-store-nb.svg` = NO, `app-store-en.svg` = US/UK).
`/b/` and `/b/en/` redirect to `/` and `/en/`.

Photos: `assets/photos/*-{800,1600}.{webp,jpg}` (WebP with JPEG fallback).


On wide screens the five app cards stand in one row; the text column runs to the card's foot so every badge sits at the same height.
