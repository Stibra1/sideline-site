#!/usr/bin/env python3
"""Writes the Matchday info pages, /matchday/ (NB) and /en/matchday/ (EN).

    python3 tools/make_matchday.py

Stian, 30 Nov 2026: a larger page about Matchday with pictures, animations and text. The hero
animation is the demo's own attacking move (tools/make_matchday_anim.py); the pictures are Matchday's
marketing screenshots (Stibra1/matchday docs/marketing/2026-11). The store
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
            ("build", "Bygg taktikken på PC",
             "Taktikktavla på nett gir deg hele banen og alle verktøyene: velg formasjon, dra spillerne på plass, tegn løp, pasninger og skudd, skriv på tavla, og bygg angrep, forsvar og dødballer steg for steg. Når planen er klar, deler du lagoppstillingen og kampplanen med spillerne via en lenke eller rett i appen.",
             "Taktikktavla i Matchday på PC: verktøy for spillere, linjer, tekst og formasjoner til venstre, banen med løp og pasninger tegnet inn, og en valgt spiller med farge og størrelse"),
            ("lineup", "Laguttak og bytter",
             "Dra spillerne inn på banen og ut på benken. Lag egen oppstilling for andre omgang, og se spilletiden for hver spiller før kampen.",
             "Laguttaket i Matchday på nettbrett: banen med spillerne, og treneren som drar innbytter nummer 14 inn på topp"),
            ("defend", "Steg for steg på mobilen",
             "Planen følger med på mobilen. Trykk på avspilling, så går angrepet eller forsvaret steg for steg, og alle ser hvordan ideen henger sammen.",
             "Angrepet i Matchday-appen, steg 3 av 5: «Inn i halvrommet» med pasning og løp tegnet inn, og avspillingsknappen under"),
            ("corners", "Dødballer",
             "Offensive og defensive cornere med hvem som står hvor. Legg korte instruksjoner på hver side, så vet alle hva de skal gjøre.",
             "Offensive cornere i Matchday på PC: spillerne rundt feltet og ballen ved første stolpe"),
            ("pdf", "Del med spillerne",
             "Last ned en ryddig PDF med laguttak, instruksjoner og hovedbudskap, eller send lagoppstillingen og kampplanen som en lenke. Den åpnes rett i nettleseren eller i appen, og spillerne trenger ingen konto.",
             "PDF-en fra Matchday med instruksjoner, hovedbudskap og startoppstillingen, og lagoppstillingen med innbyttere slik spillerne ser den i appen"),
            ("stats", "Etter kampen",
             "Før inn resultatet og en kommentar. Statistikken viser kamper, mål og spilletid per spiller gjennom sesongen, så du ser at alle får spille.",
             "Statistikk i Matchday på PC og mobil: kamper, resultater og spilletid per spiller for sesongen"),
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
            ("build", "Build the tactics on a computer",
             "The tactics board on the web gives you the whole pitch and every tool: pick a formation, drag players into place, draw runs, passes and shots, write on the board, and build the attack, the defence and set pieces step by step. When the plan is ready, share the line-up and the match plan with the players by link or straight in the app.",
             "The tactics board in Matchday on a computer: tools for players, lines, text and formations on the left, the pitch with runs and passes drawn in, and a selected player with colour and size"),
            ("lineup", "Line-up and substitutions",
             "Drag players onto the pitch and onto the bench. Make a separate line-up for the second half, and see each player's playing time before the match.",
             "The line-up in Matchday on a tablet: the pitch with the players, and the coach dragging substitute number 14 on up front"),
            ("defend", "Step by step on the phone",
             "The plan comes along on the phone. Press play and the attack or the defence runs step by step, so everyone sees how the idea fits together.",
             "The attack in the Matchday app, step 3 of 5: «Into the half-space» with a pass and a run drawn in, and the play button below"),
            ("corners", "Set pieces",
             "Attacking and defending corners with who stands where. Add short instructions to each page so everyone knows their job.",
             "Attacking corners in Matchday on a computer: the players around the box and the ball at the near post"),
            ("pdf", "Share with the players",
             "Download a clean PDF with the line-up, instructions and key messages, or send the line-up and the match plan as a link. It opens straight in the browser or in the app, and players need no account.",
             "The PDF from Matchday with instructions, key messages and the starting line-up, and the line-up with substitutes as players see it in the app"),
            ("stats", "After the match",
             "Enter the result and a comment. The stats show matches, goals and playing time per player through the season, so you can see that everyone plays.",
             "Stats in Matchday on a computer and a phone: matches, results and playing time per player for the season"),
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

# Pictures: Matchday's own marketing screenshots (Stibra1/matchday docs/marketing/2026-11, Fjordvik demo,
# fictional players), resized into assets/img/md/. PC shots are 2880x1800, phone shots 1170x2532.
# Each row: the main picture, and for some a phone laid over a PC shot.
VISUALS = {
    "build": ("pc", "pc-taktikk-verktoy", None),  # the board with its tools open
    "lineup": ("tablet", "tab-laguttak-bytter", None),  # the coach dragging a substitute on
    "defend": ("phone", "mob-steg-for-steg", None),  # a step of «Når vi angriper» in the app
    "corners": ("pc", "pc-cornere", None),
    "pdf": ("pc", "pc-pdf", "mob-oppstilling-innbyttere"),  # the PDF and the line-up in the players' app
    "stats": ("pc", "pc-statistikk", "mob-statistikk"),
}
EN = {"tab-laguttak-bytter", "mob-steg-for-steg", "mob-oppstilling-innbyttere", "pc-taktikk-verktoy", "pc-kampplan-angrep", "pc-pdf", "mob-laguttak", "mob-delt-lenke"}  # also taken in English


def stem(name: str, lang: str) -> str:
    return f"{name}-en" if lang == "en" and name in EN else name


def pc(name: str, alt: str, lang: str) -> str:
    n = stem(name, lang)
    return (f'<div class="mdbrowser"><div class="mdbrowser__bar" aria-hidden="true"><i></i><i></i><i></i><span>matchday.sideline.no</span></div>'
            f'<picture><source type="image/webp" srcset="/assets/img/md/{n}-900.webp 900w, /assets/img/md/{n}-1600.webp 1600w" sizes="(min-width: 900px) 620px, 100vw">'
            f'<img src="/assets/img/md/{n}-1600.jpg" width="1600" height="1000" alt="{alt}" loading="lazy"></picture></div>')


def phone(name: str, alt: str, lang: str, extra: str = "") -> str:
    n = stem(name, lang)
    return (f'<div class="mdphone{extra}"><picture><source type="image/webp" srcset="/assets/img/md/{n}-400.webp 400w, /assets/img/md/{n}-700.webp 700w" sizes="300px">'
            f'<img src="/assets/img/md/{n}-700.jpg" width="700" height="1515" alt="{alt}" loading="lazy"></picture></div>')


def tablet(name: str, alt: str, lang: str) -> str:
    n = stem(name, lang)
    return (f'<div class="mdphone mdphone--tablet"><picture><source type="image/webp" srcset="/assets/img/md/{n}-600.webp 600w, /assets/img/md/{n}-1000.webp 1000w" sizes="380px">'
            f'<img src="/assets/img/md/{n}-1000.jpg" width="1000" height="1439" alt="{alt}" loading="lazy"></picture></div>')


def visual(key: str, alt: str, lang: str) -> str:
    kind, main, over = VISUALS[key]
    if kind == "tablet":
        return tablet(main, alt, lang)
    if kind == "phone":
        return phone(main, alt, lang)
    shot = pc(main, alt, lang)
    if not over:
        return shot
    return f'<div class="mdcombo">{shot}{phone(over, "", lang, " mdphone--float")}</div>'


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
    # The tactics board first and full width (Stian: show the builder as step 1), then alternating rows.
    rows = "".join(f"""<article class="mdrow{' mdrow--flip' if i % 2 else ''}{' mdrow--narrow' if key in narrow else ''}{' mdrow--wide' if key == 'build' else ''}">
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
