#!/usr/bin/env python3
"""Writes a landing page for each Sideline coach app: /<app>/ (NB) and /en/<app>/ (EN).

    python3 tools/make_apps.py

Until Dec 2026 these apps were only App Store links (an SEO review counted 8 indexable pages). The
facts come from each app's README in Stibra1/coachboard (football-1.2, handball-1.1, insights-1.2,
basketball-1.0, playbook-0.1) and the front page; the pictures are the front page's screenshots.
"""

from __future__ import annotations

from pathlib import Path

from site_frame import (APP_NAMES, APP_PAGES, APP_STORE, MATCHDAY_PAGE, SUPPORT_PAGE, T, app_page, app_store,
                        faq_schema, footer, header, page_head, protect_mail)

ROOT = Path(__file__).resolve().parents[1]

# The coach apps share these: no account, the data stay on the phone, they work offline.
SHARED = {
    "nb": [
        ("Ingen konto", "Last ned og begynn. Ingen innlogging, ingen e-post."),
        ("Dataene blir på telefonen", "Ingenting sendes til oss eller andre. Du deler bare det du selv velger."),
        ("Virker uten nett", "Bruk appen på banen, også der dekningen er dårlig."),
    ],
    "en": [
        ("No account", "Download and start. No sign-in, no email."),
        ("Your data stay on the phone", "Nothing is sent to us or anyone else. You share only what you choose."),
        ("Works offline", "Use it at the pitch, even where the signal is poor."),
    ],
}

APPS = {
    "football": {
        "shot": "football_app.jpg",
        "nb": {
            "title": "Sideline: Football – kamptavle for fotballtreneren",
            "desc": "Laguttak, bytter, spilletid og kampstatistikk på én skjerm, for 3er- til 11er-fotball. Uten konto, og alt blir på telefonen.",
            "h1": "Kamptavle for fotballtreneren",
            "lead": "Sett formasjonen, still opp laget på banen og styr kampen fra sidelinjen: bytter, spilletid, mål, målgivende, redninger og kort, alt på én skjerm.",
            "alt": "Sideline: Football på iPhone: fotballbane med laguttak, kampklokke og benk",
            "features": [
                ("Fra 3er til 11er", "Velg kampformat og formasjon. Banen og formasjonene følger formatet."),
                ("Laguttak på banen", "Sett navn på spillerne der de skal stå, med sju innbyttere på benken."),
                ("Bytter med spilletid", "Bytt med et trykk. Appen holder styr på hvor lenge hver spiller har vært på banen."),
                ("Kampklokke", "Start, pause og omganger, slik at bytter og hendelser havner på riktig minutt."),
                ("Hendelser", "Logg mål, målgivende, redninger og kort mens kampen pågår."),
            ],
            "faq": [
                ("Hvilke kampformater støttes?", "Fotball med 3, 5, 7, 9 eller 11 spillere på banen, med sju innbyttere på benken."),
                ("Ser appen hvor mye hver spiller har spilt?", "Ja. Spilletiden følger hvem som er på banen, så du ser hvem som har spilt minst før neste bytte."),
                ("Trenger jeg konto?", "Nei. Appen har ingen konto, og kampene lagres bare på telefonen din."),
            ],
        },
        "en": {
            "title": "Sideline: Football – the match board for coaches",
            "desc": "Line-up, substitutions, playing time and match stats on one screen, from 3 to 11 a side. No account, and everything stays on the phone.",
            "h1": "The match board for the football coach",
            "lead": "Set the formation, put the line-up on the pitch and run the match from the sideline: substitutions, playing time, goals, assists, saves and cards, all on one screen.",
            "alt": "Sideline: Football on an iPhone: football pitch with the line-up, match clock and bench",
            "features": [
                ("From 3 to 11 a side", "Pick the match format and the formation. The pitch and formations follow the format."),
                ("Line-up on the pitch", "Name the players where they play, with seven substitutes on the bench."),
                ("Substitutions with playing time", "Swap with one tap. The app keeps track of how long each player has been on."),
                ("Match clock", "Start, pause and halves, so substitutions and events land on the right minute."),
                ("Events", "Log goals, assists, saves and cards as the match goes on."),
            ],
            "faq": [
                ("Which match formats are there?", "Football with 3, 5, 7, 9 or 11 players on the pitch, with seven substitutes on the bench."),
                ("Does the app show how much each player has played?", "Yes. Playing time follows who is on the pitch, so you see who has played least before the next change."),
                ("Do I need an account?", "No. The app has no account, and your matches are stored only on your phone."),
            ],
        },
    },
    "handball": {
        "shot": "handball_app.jpg",
        "nb": {
            "title": "Sideline: Handball – kamptavle for håndballtreneren",
            "desc": "Laguttak, bytter, spilletid, 2 minutters utvisninger og kampstatistikk for håndball, fra 3+1 til 6+1. Uten konto og uten nett.",
            "h1": "Kamptavle for håndballtreneren",
            "lead": "Still opp laget på halvbanen, bytt mellom angrep og forsvar med ett trykk og før skudd, redninger, 7-metere og utvisninger mens kampen går.",
            "alt": "Sideline: Handball på iPhone: håndballbane med spillere, kampklokke og benk",
            "features": [
                ("Fra 3+1 til 6+1", "Velg banestørrelse, forsvarsoppstilling og angrepsoppstilling."),
                ("Angrep og forsvar", "Ett trykk bytter hele laget mellom angrep og forsvar."),
                ("Bytter med spilletid", "Sju innbyttere på benken. Spilletiden følger den som er på banen."),
                ("Hendelser", "Mål, skudd utenfor, 7-metere, redninger, kort og 2 minutters utvisninger."),
                ("På ditt språk", "Appen finnes på 16 språk, blant dem norsk, svensk, dansk, engelsk og tysk."),
            ],
            "faq": [
                ("Hvilke banestørrelser støttes?", "3+1, 4+1, 5+1 og 6+1, med sju innbyttere på benken."),
                ("Holder appen styr på utvisninger?", "Ja. Du logger 2 minutters utvisninger og kort sammen med mål, skudd og redninger."),
                ("Trenger jeg konto?", "Nei. Appen har ingen konto, og kampene lagres bare på telefonen din."),
            ],
        },
        "en": {
            "title": "Sideline: Handball – the match board for coaches",
            "desc": "Line-up, substitutions, court time, 2-minute suspensions and match stats for handball, from 3+1 to 6+1. No account, works offline.",
            "h1": "The match board for the handball coach",
            "lead": "Put the line-up on the half court, switch the whole team between attack and defence with one tap, and log shots, saves, 7 m throws and suspensions as the match goes on.",
            "alt": "Sideline: Handball on an iPhone: handball court with players, match clock and bench",
            "features": [
                ("From 3+1 to 6+1", "Pick the court size, the defence shape and the attack shape."),
                ("Attack and defence", "One tap switches the whole team between attack and defence."),
                ("Substitutions with court time", "Seven substitutes on the bench. Court time follows whoever is on."),
                ("Events", "Goals, missed shots, 7 m throws, saves, cards and 2-minute suspensions."),
                ("In your language", "The app comes in 16 languages, among them English, German, Swedish, Danish and Norwegian."),
            ],
            "faq": [
                ("Which court sizes are there?", "3+1, 4+1, 5+1 and 6+1, with seven substitutes on the bench."),
                ("Does the app track suspensions?", "Yes. You log 2-minute suspensions and cards along with goals, shots and saves."),
                ("Do I need an account?", "No. The app has no account, and your matches are stored only on your phone."),
            ],
        },
    },
    "insights": {
        "shot": "football_overview.jpg",
        "nb": {
            "title": "Sideline: Insights – spillerstatistikk for fotball og håndball",
            "desc": "Kampstatistikk med heatmaps og spillerkort for fotball og håndball. Følg hele laget eller ditt eget barn, uten konto og uten GPS.",
            "h1": "Statistikk for hver spiller, kamp for kamp",
            "lead": "Trykk der det skjer på banen og velg hendelsen. Insights bygger spillerkort med heatmaps, skudd og utvikling over sesongen, for fotball og håndball.",
            "alt": "Sideline: Insights på iPhone: spillerkort med heatmap over skudd på fotballbanen",
            "features": [
                ("Fotball og håndball", "Fra 5er til 11er i fotball og fra 3+1 til 6+1 i håndball, i samme app."),
                ("Trykk på banen", "Trykk der det skjer, velg hendelsen og detaljen. En bom innenfor målet blir en redning."),
                ("Spillerkort", "Oversikt, skudd, feil og forsvar, og utvikling. Filtrer på kamp, de siste fem eller sesongen."),
                ("Lag eller én spiller", "Følg hele laget som trener, eller bare ditt eget barn som forelder."),
                ("Rapport", "Totaler per spiller og en kamprapport du kan eksportere som CSV."),
            ],
            "faq": [
                ("Kan jeg følge bare én spiller?", "Ja. Du velger om du vil følge hele laget eller én spiller når du lager kampen."),
                ("Bruker appen GPS?", "Nei. Du trykker selv der det skjer på banen. Appen har verken GPS, konto eller server."),
                ("Kan en spiller være på flere lag?", "Ja, og historikken følger spilleren selv om du endrer navnet."),
            ],
        },
        "en": {
            "title": "Sideline: Insights – player stats for football and handball",
            "desc": "Match stats with heat maps and player cards for football and handball. Follow the whole team or your own child, with no account and no GPS.",
            "h1": "Stats for every player, match by match",
            "lead": "Tap where it happens on the pitch and pick the event. Insights builds player cards with heat maps, shots and trends over the season, for football and handball.",
            "alt": "Sideline: Insights on an iPhone: player card with a shot heat map on the football pitch",
            "features": [
                ("Football and handball", "From 5 to 11 a side in football and from 3+1 to 6+1 in handball, in one app."),
                ("Tap the pitch", "Tap where it happens, pick the event and the detail. A miss inside the goal counts as a save."),
                ("Player cards", "Overview, shooting, faults and defence, and trends. Filter by match, the last five or the season."),
                ("Team or one player", "Follow the whole team as a coach, or just your own child as a parent."),
                ("Report", "Totals per player and a match report you can export as CSV."),
            ],
            "faq": [
                ("Can I follow just one player?", "Yes. When you set up the match, you choose the whole team or one player."),
                ("Does the app use GPS?", "No. You tap where it happens yourself. The app has no GPS, no account and no server."),
                ("Can a player be on more than one team?", "Yes, and their history stays with them even if you rename them."),
            ],
        },
    },
    "basketball": {
        "shot": "basketball_app.jpg",
        "nb": {
            "title": "Sideline: Basketball – skuddkart og statistikk",
            "desc": "Skuddkart, fouls og boksscore for basketballtrenere og foreldre. FIBA, NBA, ungdom og 3x3, uten konto og med alt lagret på telefonen.",
            "h1": "Skuddkart, fouls og boksscore fra benken",
            "lead": "Trykk der skuddet tas, så regner appen ut om det er to eller tre poeng. Fouls teller mot både spilleren og laget, med varsel før noen må av banen.",
            "alt": "Sideline: Basketball på iPhone: heatmap over skudd på basketballbanen",
            "features": [
                ("Alle formater", "FIBA 5 mot 5, NBA-stil, ungdom 5 mot 5, 3x3 og egendefinert."),
                ("Skudd på banen", "Trykk der skuddet tas. Verdien kommer fra avstanden til kurven, og bom registreres med hvor ballen gikk."),
                ("Fouls med varsel", "Personlige fouls og lagfouls per periode, med varsel før en spiller foules ut."),
                ("Ett trykk", "Returer, målgivende, steals, blokkeringer og balltap."),
                ("Boksscore", "Spillerkort med skuddkart, lagtotaler og en kamprapport som CSV."),
            ],
            "faq": [
                ("Hvilke regler støttes?", "FIBA 5 mot 5, NBA-stil, ungdom 5 mot 5 og 3x3, eller egne innstillinger for perioder, lengde, trepoengslinje og foulgrense."),
                ("Hvilke språk finnes appen på?", "Engelsk, tysk, fransk, spansk, italiensk, tyrkisk, kinesisk, japansk, koreansk og filippinsk. Appen er foreløpig ikke på norsk."),
                ("Trenger jeg konto?", "Nei. Appen har ingen konto, og statistikken lagres bare på telefonen din."),
            ],
        },
        "en": {
            "title": "Sideline: Basketball – shot charts and box scores",
            "desc": "Shot charts, fouls and box scores for basketball coaches and parents. FIBA, NBA style, youth and 3x3, no account, everything on the phone.",
            "h1": "Shot charts, fouls and box scores from the bench",
            "lead": "Tap where the shot is taken and the app works out whether it is two or three points. Fouls count for the player and the team, with a warning before anyone fouls out.",
            "alt": "Sideline: Basketball on an iPhone: shot heat map on the basketball court",
            "features": [
                ("Every format", "FIBA 5v5, NBA style, youth 5v5, 3x3 and custom."),
                ("Shots on the court", "Tap where the shot is taken. The value comes from the distance to the basket, and a miss records where it went."),
                ("Fouls with a warning", "Personal fouls and team fouls per period, with a warning before a player fouls out."),
                ("One tap", "Rebounds, assists, steals, blocks and turnovers."),
                ("Box score", "Player cards with a shot chart, team totals and a CSV match report."),
            ],
            "faq": [
                ("Which rules are there?", "FIBA 5v5, NBA style, youth 5v5 and 3x3, or your own periods, length, three-point line and foul-out limit."),
                ("Which languages?", "English, German, French, Spanish, Italian, Turkish, Chinese, Japanese, Korean and Filipino."),
                ("Do I need an account?", "No. The app has no account, and your stats are stored only on your phone."),
            ],
        },
    },
    "playbook": {
        "shot": "playbook_app.jpg",
        "nb": {
            "title": "Sideline: Playbook – taktikktavle og øvelser for fotball",
            "desc": "Tegn trekk og øvelser på fotballbanen, spill dem av steg for steg og del dem som bilder. Med øvelsesbank for barne- og ungdomsfotball.",
            "h1": "Taktikktavle og øvelsesbank for fotballtreneren",
            "lead": "Tegn pasninger, løp og driblinger, lag et nytt steg og spill av hele trekket. Eller hent en ferdig øvelse fra øvelsesbanken og tilpass den laget ditt.",
            "alt": "Sideline: Playbook på iPhone: animert fotballøvelse med overlapp på kanten, 2 mot 1",
            "features": [
                ("Tavla", "3er til 11er, halv eller hel bane, med egne spillere, motstandere, jokere, ball og kjegler."),
                ("Linjer som trenere kjenner", "Heltrukket er pasning, stiplet er løp og bølget er dribling."),
                ("Steg for steg", "Neste steg flytter alle langs linjene sine. Avspilling viser hele trekket."),
                ("Øvelsesbank", "Animerte øvelser i temaer som oppvarming, pasninger, avslutning og forsvar, for 6–9, 10–12 og 13+ år."),
                ("Del som bilder", "Ett bilde per steg med notat, via Meldinger, WhatsApp, Spond eller e-post."),
            ],
            "faq": [
                ("Hvordan deler jeg et trekk med spillerne?", "Del sender ett bilde per steg, med tittel, notat og fargeforklaring, gjennom delingsmenyen på telefonen."),
                ("Kan jeg endre øvelsene i øvelsesbanken?", "Ja. Legg en øvelse til i dine trekk og endre den på tavla."),
                ("Trenger jeg konto?", "Nei. Appen har ingen konto, og trekkene lagres bare på telefonen din."),
            ],
        },
        "en": {
            "title": "Sideline: Playbook – tactics board and football drills",
            "desc": "Draw plays and drills on the football pitch, play them step by step and share them as pictures. With a drill library for youth football.",
            "h1": "Tactics board and drill library for the football coach",
            "lead": "Draw passes, runs and dribbles, add a step and play the whole move. Or take a ready-made drill from the library and adapt it to your team.",
            "alt": "Sideline: Playbook on an iPhone: animated football drill, an overlap on the wing, 2 v 1",
            "features": [
                ("The board", "3 to 11 a side, half or full pitch, with your players, opponents, jokers, a ball and cones."),
                ("Lines coaches know", "Solid is a pass, dashed is a run and wavy is a dribble."),
                ("Step by step", "Next step moves everyone along their lines. Playback shows the whole move."),
                ("Drill library", "Animated drills in themes such as warm-up, passing, finishing and defending, for ages 6–9, 10–12 and 13+."),
                ("Share as pictures", "One picture per step with its note, through Messages, WhatsApp, Spond or email."),
            ],
            "faq": [
                ("How do I share a play with the players?", "Share sends one picture per step, with title, note and colour key, through the phone's share sheet."),
                ("Can I change the drills in the library?", "Yes. Add a drill to your plays and edit it on the board."),
                ("Do I need an account?", "No. The app has no account, and your plays are stored only on your phone."),
            ],
        },
    },
}

LABELS = {
    "nb": {"features": "Dette kan appen", "faq": "Spørsmål og svar", "more": "Flere apper fra Sideline",
           "store_alt": "Last ned i App Store", "badge": "nb", "support": "Spørsmål? Se <a href=\"{s}\">støttesiden</a> eller skriv til",
           "matchday": "Sideline Matchday", "matchday_text": "Kampplan og taktikk på nett, delt med spillerne"},
    "en": {"features": "What the app does", "faq": "Questions and answers", "more": "More apps from Sideline",
           "store_alt": "Download on the App Store", "badge": "en", "support": "Questions? See the <a href=\"{s}\">support page</a> or write to",
           "matchday": "Sideline Matchday", "matchday_text": "Match plans and tactics on the web, shared with the players"},
}


def schema(app: str, lang: str, c: dict) -> list:
    url = f"https://sideline.no{app_page(app, lang)}"
    return [
        {"@type": "MobileApplication", "@id": f"{url}#app", "name": APP_NAMES[app], "description": c["desc"],
         "operatingSystem": "iOS", "applicationCategory": "SportsApplication", "url": url,
         "downloadUrl": app_store(app, lang), "inLanguage": lang,
         "image": f"https://sideline.no/assets/img/{lang}-{APPS[app]['shot']}",
         "publisher": {"@id": "https://sideline.no/#organization"}},
        faq_schema(c["faq"]),
    ]


def page(app: str, lang: str) -> str:
    a, l, t = APPS[app], LABELS[lang], T[lang]
    c = a[lang]
    here, there = app_page(app, lang), app_page(app, t["other"])
    features = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in c["features"])
    facts = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in SHARED[lang])
    faq = "".join(f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in c["faq"])
    others = "".join(f'<li><a href="{app_page(o, lang)}">{APP_NAMES[o]}</a></li>' for o in APP_PAGES if o != app)
    others += f'<li><a href="{MATCHDAY_PAGE[lang]}">{l["matchday"]}</a> – {l["matchday_text"]}</li>'
    store = app_store(app, lang)
    return f"""{page_head(lang, app_page(app, 'nb'), app_page(app, 'en'), c['title'], c['desc'], schema(app, lang, c))}
<body class="site">
{header(lang, here, there)}
<main id="innhold" tabindex="-1" class="md">
<section class="mdhero" aria-labelledby="app-title">
<div class="mdhero__text">
<p class="kicker">{APP_NAMES[app]}</p>
<h1 id="app-title" class="mdhero__title">{c['h1']}</h1>
<p class="mdhero__lead">{c['lead']}</p>
<p class="badges"><a class="badge" href="{store}"><img src="/assets/badges/app-store-{l['badge']}.svg" width="150" height="50" alt="{l['store_alt']}"></a></p>
</div>
<figure class="mdhero__visual"><div class="mdphone"><img src="/assets/img/{lang}-{a['shot']}" width="600" height="1298" alt="{c['alt']}" fetchpriority="high"></div></figure>
</section>
<div class="home">
<section aria-labelledby="features-title">
<h2 id="features-title" class="section-title">{l['features']}</h2>
<ul class="mdfacts mdfacts--five">{features}</ul>
</section>
<ul class="mdfacts">{facts}</ul>
<section class="mdfaq" aria-labelledby="faq-title">
<h2 id="faq-title" class="section-title">{l['faq']}</h2>
{faq}
<p class="mdfaq__mail">{l['support'].format(s=SUPPORT_PAGE[lang])} <a href="mailto:support@sideline.no">support@sideline.no</a>.</p>
</section>
<section class="mdmore" aria-labelledby="more-title">
<h2 id="more-title" class="section-title">{l['more']}</h2>
<ul class="mdmore__list">{others}</ul>
</section>
</div>
</main>
{footer(lang, here, there)}
</body>
</html>
"""


def main():
    for app in APP_PAGES:
        for lang in ("nb", "en"):
            out = ROOT / app_page(app, lang).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(protect_mail(page(app, lang)))
    print("App pages written.")


if __name__ == "__main__":
    main()
