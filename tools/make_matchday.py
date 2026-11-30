#!/usr/bin/env python3
"""Writes the Matchday info pages, /matchday/ (NB) and /en/matchday/ (EN).

    python3 tools/make_matchday.py

Stian, 30 Nov 2026: a larger page about Matchday with pictures, animations and text. The two
animations are the demo's own moves (tools/make_matchday_anim.py); the pictures are crops of the
demo (Fjordvik, fictional players) from Stibra1/matchday docs/screenshots/2026-11-29. The store
badges say «coming soon» until the apps are out; they are not links.
"""

from __future__ import annotations

from pathlib import Path

from site_frame import FONT_PRELOAD, MATCHDAY, MATCHDAY_PAGE, T, footer, header, modern_head

ROOT = Path(__file__).resolve().parents[1]

C = {
    "nb": {
        "title": "Sideline Matchday – kamptaktikk for fotballtreneren",
        "desc": "Bygg kamptaktikk og del med spillere via app, lenke eller PDF: laguttak, bytter, angrep, forsvar, dødballer og statistikk. 30 dager gratis, så 99 kr i året per trener.",
        "kicker": "Sideline Matchday",
        "h1": "Bygg kamptaktikk og del med spillere via app, lenke eller PDF",
        "lead": "Matchday er kampplanen for fotballtreneren: laguttak, bytter, hvordan laget angriper og forsvarer, dødballer og korte beskjeder. Spillerne får planen som lenke eller PDF, og hele trenerteamet jobber i samme plan.",
        "cta": "Prøv Matchday gratis", "how": "Se hvordan det virker",
        "note": "30 dager gratis, så 99 kr i året per trener. Ingen binding.",
        "hero_alt": "Animert angrep fra Matchday-demoen: backen går høyt, midtbanen faller ned, vingen går inn i halvrommet, backen løper bak forsvaret og slår cutback til spissen",
        "how_title": "Fra laguttak til statistikk",
        "how_lead": "Alt treneren trenger rundt en kamp, på ett sted. Bildene er fra demoen, som du kan prøve uten konto.",
        "rows": [
            ("lineup", "Laguttak og bytter",
             "Dra spillerne inn på banen og ut på benken. Lag egen oppstilling for andre omgang, og se spilletiden for hver spiller før kampen.",
             "Startoppstilling i Matchday på mobil: banen med spillerne og tre innbyttere"),
            ("defend", "Taktikk steg for steg",
             "Tegn løp og pasninger, ett steg om gangen, for når laget angriper og når dere forsvarer dere. Trykk på avspilling, så ser spillerne hvordan ideen henger sammen.",
             "Animert forsvar fra Matchday-demoen: kompakt lag, press på ballfører, alle skyver over og pressfelle mot linja"),
            ("corners", "Dødballer",
             "Offensive og defensive cornere med hvem som står hvor. Legg korte instruksjoner på hver side, så vet alle hva de skal gjøre.",
             "Offensiv corner i Matchday: spillerne rundt feltet og ballen ved første stolpe"),
            ("pdf", "Del med spillerne",
             "Last ned en ryddig PDF med laguttak, instruksjoner og hovedbudskap, eller send en lenke som åpnes rett i nettleseren. Spillerne trenger ingen konto.",
             "PDF-en fra Matchday: instruksjoner, hovedbudskap og startoppstillingen 4-3-3"),
            ("stats", "Etter kampen",
             "Før inn resultatet og en kommentar. Statistikken viser kamper, mål og spilletid per spiller gjennom sesongen, så du ser at alle får spille.",
             "Statistikk i Matchday: kamper, resultater og spilletid per spiller for sesongen"),
        ],
        "facts": [
            ("Laget for barnefotball", "En spiller er et fornavn, et draktnummer og posisjoner. Ingen fødselsdato, telefon eller e-post."),
            ("Hele trenerteamet", "Inviter de andre trenerne, så jobber dere i samme plan på hver deres telefon eller PC."),
            ("Ni språk", "Norsk, svensk, dansk, engelsk, tysk, nederlandsk, fransk, spansk og portugisisk."),
        ],
        "price_title": "Pris",
        "price_big": "99 kr", "price_unit": "i året per trener",
        "price_text": "Gratis i 30 dager fra du oppretter kontoen. Betal med kort eller Vipps, og avslutt når du vil.",
        "apps_title": "Appene kommer snart",
        "apps_text": "Matchday kommer til App Store og Google Play. Til da bruker du Matchday i nettleseren på PC, nettbrett og mobil, med samme konto.",
        "store_alt": "App Store", "gp_alt": "Google Play", "soon": "Kommer snart", "badge": "nb",
        "faq_title": "Spørsmål og svar",
        "faq": [
            ("Må spillerne ha konto?", "Nei. Bare trenerne har konto. Spillerne får planen som lenke eller PDF."),
            ("Kan flere trenere jobbe i samme plan?", "Ja. Inviter de andre trenerne til laget, så ser og endrer dere den samme planen."),
            ("Hva skjer når prøveperioden er over?", "Da trengs et abonnement for å fortsette. Uten abonnement kan du fortsatt eksportere alt, logge ut og slette kontoen. Ingenting slettes fordi prøveperioden er over."),
            ("Hvor lagres planene?", "I kontoen din, så du har dem på alle enhetene dine. Spillerne er bare fornavn, nummer og posisjoner."),
        ],
        "final_title": "Klar for neste kamp?",
        "final_text": "Se demoen eller opprett en konto. 30 dager gratis.",
        "support": "Spørsmål? Skriv til",
    },
    "en": {
        "title": "Sideline Matchday – match tactics for the football coach",
        "desc": "Build match tactics and share them with players by app, link or PDF: line-up, substitutions, attack, defence, set pieces and stats. 30 days free, then NOK 99 a year per coach.",
        "kicker": "Sideline Matchday",
        "h1": "Build match tactics and share them with players by app, link or PDF",
        "lead": "Matchday is the match plan for the football coach: line-up, substitutions, how the team attacks and defends, set pieces and short instructions. Players get the plan as a link or a PDF, and the whole coaching team works in the same plan.",
        "cta": "Try Matchday for free", "how": "See how it works",
        "note": "30 days free, then NOK 99 a year per coach. Cancel any time.",
        "hero_alt": "An animated attack from the Matchday demo: the full back goes high, the midfielder drops, the winger goes into the half-space, the full back runs in behind and cuts the ball back to the striker",
        "how_title": "From line-up to stats",
        "how_lead": "Everything a coach needs around a match, in one place. The pictures are from the demo, which you can try without an account.",
        "rows": [
            ("lineup", "Line-up and substitutions",
             "Drag players onto the pitch and onto the bench. Make a separate line-up for the second half, and see each player's playing time before the match.",
             "Starting line-up in Matchday on a phone: the pitch with the players and three substitutes"),
            ("defend", "Tactics step by step",
             "Draw runs and passes one step at a time, for when the team attacks and when you defend. Press play and the players see how the idea fits together.",
             "An animated defence from the Matchday demo: compact team, press the ball, everyone slides across and the trap on the touchline"),
            ("corners", "Set pieces",
             "Attacking and defending corners with who stands where. Add short instructions to each page so everyone knows their job.",
             "An attacking corner in Matchday: the players around the box and the ball at the near post"),
            ("pdf", "Share with the players",
             "Download a clean PDF with the line-up, instructions and key messages, or send a link that opens straight in the browser. Players need no account.",
             "The PDF from Matchday: instructions, key messages and the 4-3-3 starting line-up"),
            ("stats", "After the match",
             "Enter the result and a comment. The stats show matches, goals and playing time per player through the season, so you can see that everyone plays.",
             "Stats in Matchday: matches, results and playing time per player for the season"),
        ],
        "facts": [
            ("Made for youth football", "A player is a first name, a shirt number and positions. No date of birth, phone or email."),
            ("The whole coaching team", "Invite the other coaches and work in the same plan, each on your own phone or computer."),
            ("Nine languages", "Norwegian, Swedish, Danish, English, German, Dutch, French, Spanish and Portuguese."),
        ],
        "price_title": "Price",
        "price_big": "NOK 99", "price_unit": "a year per coach",
        "price_text": "Free for 30 days from when you create your account. Pay by card or Vipps, and cancel any time.",
        "apps_title": "The apps are coming soon",
        "apps_text": "Matchday is coming to the App Store and Google Play. Until then, use Matchday in the browser on computer, tablet and phone, with the same account.",
        "store_alt": "App Store", "gp_alt": "Google Play", "soon": "Coming soon", "badge": "en",
        "faq_title": "Questions and answers",
        "faq": [
            ("Do the players need an account?", "No. Only coaches have accounts. Players get the plan as a link or a PDF."),
            ("Can several coaches work in the same plan?", "Yes. Invite the other coaches to the team and you all see and edit the same plan."),
            ("What happens when the trial ends?", "You need a subscription to carry on. Without one you can still export everything, sign out and delete your account. Nothing is deleted because the trial ended."),
            ("Where are the plans kept?", "In your account, so you have them on all your devices. Players are only first names, numbers and positions."),
        ],
        "final_title": "Ready for the next match?",
        "final_text": "Try the demo or create an account. 30 days free.",
        "support": "Questions? Write to",
    },
}

# Picture sources: (file stem, widths in the srcset, intrinsic width, height of the largest).
PICS = {
    "lineup": ([(560, 560)], 560, 926),
    "corners": ([(800, 800), (1200, 915)], 915, 725),
    "pdf": ([(800, 800), (1200, 1068)], 1068, 733),
    "stats": ([(800, 800), (1200, 1200)], 1200, 663),
}


def visual(key: str, alt: str, lang: str) -> str:
    if key == "defend":
        return f'<img class="mdrow__anim" src="/assets/img/matchday-defend-{lang}.svg" width="728" height="1182" alt="{alt}" loading="lazy">'
    files, w, h = PICS[key]
    webp = ", ".join(f"/assets/img/matchday-{key}-{name}.webp {real}w" for name, real in files)
    largest = files[-1][0]
    cls = "mdrow__phone" if key == "lineup" else "mdrow__shot"
    return (f'<picture><source type="image/webp" srcset="{webp}" sizes="(min-width: 900px) 560px, 100vw">'
            f'<img class="{cls}" src="/assets/img/matchday-{key}-{largest}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy"></picture>')


def head(lang: str, c: dict) -> str:
    url = f"https://sideline.no{MATCHDAY_PAGE[lang]}"
    og = "sideline-og.jpg" if lang == "nb" else "sideline-og-en.jpg"
    return modern_head(f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta name="referrer" content="no-referrer">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="nb" href="https://sideline.no{MATCHDAY_PAGE['nb']}">
<link rel="alternate" hreflang="en" href="https://sideline.no{MATCHDAY_PAGE['en']}">
<link rel="alternate" hreflang="x-default" href="https://sideline.no{MATCHDAY_PAGE['nb']}">
<meta property="og:site_name" content="Sideline">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://sideline.no/assets/og/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONT_PRELOAD}
<link rel="stylesheet" href="/assets/site.css">
</head>""")


def page(lang: str) -> str:
    c, t = C[lang], T[lang]
    here, there = MATCHDAY_PAGE[lang], MATCHDAY_PAGE[t["other"]]
    narrow = {"lineup", "defend"}  # tall pictures: two equal columns, the picture against the text
    rows = "".join(f"""<article class="mdrow{' mdrow--flip' if i % 2 else ''}{' mdrow--narrow' if key in narrow else ''}">
<figure class="mdrow__visual">{visual(key, alt, lang)}</figure>
<div class="mdrow__text"><h3>{title}</h3><p>{text}</p></div>
</article>""" for i, (key, title, text, alt) in enumerate(c["rows"]))
    facts = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in c["facts"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in c["faq"])
    b = c["badge"]
    return f"""{head(lang, c)}
<body class="site">
{header(lang, here, there)}
<main id="innhold" tabindex="-1" class="md">
<section class="mdhero" aria-labelledby="md-title">
<div class="mdhero__text">
<p class="kicker">{c['kicker']}</p>
<h1 id="md-title" class="mdhero__title">{c['h1']}</h1>
<p class="mdhero__lead">{c['lead']}</p>
<p class="mdhero__actions"><a class="btn btn--primary btn--lg" href="{MATCHDAY}">{c['cta']}</a><a class="btn btn--ghost btn--lg" href="#slik">{c['how']}</a></p>
<p class="mdhero__note">{c['note']}</p>
</div>
<figure class="mdhero__visual"><img src="/assets/img/matchday-attack-{lang}.svg" width="728" height="1182" alt="{c['hero_alt']}" fetchpriority="high"></figure>
</section>
<div class="home">
<section id="slik" aria-labelledby="how-title">
<h2 id="how-title" class="section-title">{c['how_title']}</h2>
<p class="section-lead">{c['how_lead']}</p>
<div class="mdrows">{rows}</div>
</section>
<ul class="mdfacts">{facts}</ul>
<section class="mdbuy" aria-label="{c['price_title']}">
<div class="mdprice">
<h2 class="mdprice__title">{c['price_title']}</h2>
<p class="mdprice__big">{c['price_big']} <span>{c['price_unit']}</span></p>
<p>{c['price_text']}</p>
<a class="btn btn--primary" href="{MATCHDAY}">{c['cta']}</a>
</div>
<div id="apper" class="mdapps">
<h2 class="mdprice__title">{c['apps_title']}</h2>
<p>{c['apps_text']}</p>
<p class="mdapps__badges"><span class="mdapps__badge"><img src="/assets/badges/app-store-{b}.svg" width="150" height="50" alt="{c['store_alt']}: {c['soon'].lower()}"></span><span class="mdapps__badge mdapps__badge--gp"><img src="/assets/badges/google-play-{b}.png" width="168" height="65" alt="{c['gp_alt']}: {c['soon'].lower()}"></span><span class="mdapps__soon">{c['soon']}</span></p>
</div>
</section>
<section class="mdfaq" aria-labelledby="faq-title">
<h2 id="faq-title" class="section-title">{c['faq_title']}</h2>
{faq}
<p class="mdfaq__mail">{c['support']} <a href="mailto:support@sideline.no">support@sideline.no</a>.</p>
</section>
<section class="finalcta" aria-labelledby="final-title">
<h2 id="final-title">{c['final_title']}</h2>
<p>{c['final_text']}</p>
<a class="btn btn--primary btn--lg" href="{MATCHDAY}">{c['cta']}</a>
</section>
</div>
</main>
{footer(lang, here, there)}
</body>
</html>
"""


def main():
    for lang in ("nb", "en"):
        out = ROOT / MATCHDAY_PAGE[lang].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang))
    print("Matchday pages written.")


if __name__ == "__main__":
    main()
