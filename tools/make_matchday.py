#!/usr/bin/env python3
"""Writes the short Matchday pages, /matchday/ (NB) and /en/matchday/ (EN).

    python3 tools/make_matchday.py

Matchday's own site, matchday.sideline.no, is where Matchday is explained and where its football search words
(kampplan, laguttak, taktikktavle …) live, in nine languages. This page competed with it for the same searches
(SEO audit 12 Dec 2026, Stibra1/matchday task 1520 point 7), so it is now a short presentation: what Matchday is in
two or three sentences, the store links and the way to matchday.sideline.no. The Matchday app's demo links here
(Stibra1/matchday #79), so it stays a page rather than a redirect. The old long page's pictures and animations stay in
assets/ (tools/make_matchday_anim.py) but are not used.
"""

from __future__ import annotations

from pathlib import Path

from site_frame import MATCHDAY, MATCHDAY_PAGE, T, footer, header, page_head, protect_mail

ROOT = Path(__file__).resolve().parents[1]

APP_STORE = "https://apps.apple.com/app/id6840438183"
GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=no.sideline.matchday"

C = {
    "nb": {
        "title": "Sideline Matchday – appen for fotballtreneren",
        "desc": "Sideline Matchday er appen der fotballtreneren planlegger kamper og treninger og sender dem til spillerne. Last ned appen eller se matchday.sideline.no.",
        "kicker": "Sideline Matchday",
        "h1": "Sideline Matchday",
        "lead": "Matchday er appen der fotballtreneren planlegger kamper og treninger og publiserer dem til spillerne. Spillere og foreldre følger laget gratis med lagkoden. Alt om Matchday, pris og guider for trenere finner du på matchday.sideline.no.",
        "cta": "Gå til matchday.sideline.no",
        "note": "30 dager gratis for trenere, så 99 kr i året.",
        "stores": "Last ned appen",
        "store_alt": "Last ned i App Store",
        "gp_alt": "Tilgjengelig på Google Play",
        "support": "Spørsmål? Skriv til",
    },
    "en": {
        "title": "Sideline Matchday – the app for football coaches",
        "desc": "Sideline Matchday is the app where football coaches plan matches and training and send them to the players. Get the app or visit matchday.sideline.no.",
        "kicker": "Sideline Matchday",
        "h1": "Sideline Matchday",
        "lead": "Matchday is the app where a football coach plans matches and training sessions and publishes them to the players. Players and parents follow the team for free with the team code. Everything about Matchday, the price and guides for coaches is on matchday.sideline.no.",
        "cta": "Go to matchday.sideline.no",
        "note": "30 days free for coaches, then NOK 99 a year.",
        "stores": "Get the app",
        "store_alt": "Download on the App Store",
        "gp_alt": "Get it on Google Play",
        "support": "Questions? Write to",
    },
}


def head(lang: str, c: dict) -> str:
    url = f"https://sideline.no{MATCHDAY_PAGE[lang]}"
    app = {"@type": "MobileApplication", "@id": f"{url}#app", "name": "Sideline Matchday", "url": MATCHDAY,
           "description": c["desc"], "applicationCategory": "SportsApplication", "operatingSystem": "iOS, Android, Web",
           "inLanguage": lang, "installUrl": [APP_STORE, GOOGLE_PLAY], "sameAs": [MATCHDAY, APP_STORE, GOOGLE_PLAY],
           "offers": {"@type": "Offer", "price": "99", "priceCurrency": "NOK"},
           "publisher": {"@id": "https://sideline.no/#organization"}}
    return page_head(lang, MATCHDAY_PAGE["nb"], MATCHDAY_PAGE["en"], c["title"], c["desc"], [app])


def page(lang: str) -> str:
    c, t = C[lang], T[lang]
    here, there = MATCHDAY_PAGE[lang], MATCHDAY_PAGE[t["other"]]
    return f"""{head(lang, c)}
<body class="site">
{header(lang, here, there)}
<main id="innhold" tabindex="-1" class="md">
<section class="mdhero" aria-labelledby="md-title">
<div class="mdhero__text">
<p class="kicker">{c['kicker']}</p>
<h1 id="md-title" class="mdhero__title">{c['h1']}</h1>
<p class="mdhero__lead">{c['lead']}</p>
<p class="mdhero__actions"><a class="btn btn--primary btn--lg" href="{MATCHDAY}{'/' if lang == 'nb' else '/en/'}">{c['cta']}</a></p>
<p class="mdhero__note">{c['note']}</p>
<h2 class="mdprice__title">{c['stores']}</h2>
<p class="mdapps__badges"><a class="mdapps__badge" href="{APP_STORE}"><img src="/assets/badges/app-store-{lang}.svg" width="150" height="50" alt="{c['store_alt']}"></a><a class="mdapps__badge mdapps__badge--gp" href="{GOOGLE_PLAY}"><img src="/assets/badges/google-play-{lang}.png" width="168" height="65" alt="{c['gp_alt']}"></a></p>
<p class="mdfaq__mail">{c['support']} <a href="mailto:support@sideline.no">support@sideline.no</a>.</p>
</div>
</section>
</main>
{footer(lang, here, there)}
</body>
</html>
"""


def main():
    for lang in ("nb", "en"):
        out = ROOT / MATCHDAY_PAGE[lang].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(protect_mail(page(lang)))
    print("Matchday pages written.")


if __name__ == "__main__":
    main()
