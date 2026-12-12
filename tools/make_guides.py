#!/usr/bin/env python3
"""Writes the Norwegian guides: /guider/ and one page per guide.

    python3 tools/make_guides.py

Content aimed at what coaches search for (SEO review, Dec 2026), each tied to the Sideline app that
helps. Formats by age follow Matchday's coaching notes (matchday://coaching/formats), which say the
rules differ between kretser; the guides say so too. Stian: no links to the federation (NFF).
"""

from __future__ import annotations

from pathlib import Path

from site_frame import MATCHDAY_PAGE, app_page, footer, header, page_head, protect_mail

ROOT = Path(__file__).resolve().parents[1]
PUBLISHED = "2026-12-12"

GUIDES = [
    {
        "slug": "kampplan-barnefotball",
        "title": "Slik lager du en kampplan for barne- og ungdomsfotball",
        "seo_title": "Kampplan for barne- og ungdomsfotball – slik gjør du det",
        "desc": "En enkel oppskrift på kampplanen: laguttak, bytter, ett eller to fokuspunkter, angrep og forsvar steg for steg, og korte beskjeder spillerne husker.",
        "lead": "En god kampplan er kort. Spillerne skal vite hvor de starter, hva laget skal få til og hva akkurat de skal gjøre. Her er en oppskrift som fungerer fra 5er til 11er.",
        "body": [
            ("1. Velg formasjon etter formatet",
             "<p>Start med formatet laget spiller, og velg en formasjon med tydelige roller. Noen som ofte fungerer:</p>"
             "<ul><li><strong>5er:</strong> 1-2-1 (rombe) eller 2-1-1. Romben gir både bredde og dybde med bare fire utespillere.</li>"
             "<li><strong>7er:</strong> 2-3-1 eller 3-2-1. 2-3-1 er en vanlig læringsformasjon med kanter og én spiss.</li>"
             "<li><strong>9er:</strong> 3-2-3, 3-3-2 eller 3-4-1. 3-2-3 leder naturlig over i 4-3-3 senere.</li>"
             "<li><strong>11er:</strong> 4-3-3 eller 4-4-2 det første året, fordi rollene er tydelige.</li></ul>"),
            ("2. Laguttak og bytter",
             "<p>Sett opp startelleveren (eller startfemmeren) og skriv ned byttene før kampen. Planlegg bytter med faste mellomrom, for eksempel midt i hver omgang, så slipper du å regne på sidelinjen. Lag gjerne en egen oppstilling for andre omgang, så flere får prøve flere plasser.</p>"),
            ("3. Ett eller to fokuspunkter",
             "<p>Velg ett eller to ting laget skal få til i denne kampen, ikke ti. For eksempel «vi spiller ut fra keeper» og «alle hjelper til forsvar når vi mister ballen». Det er det spillerne husker etterpå.</p>"),
            ("4. Angrep og forsvar steg for steg",
             "<p>Vis ideen i tre til fem steg: hvem har ballen, hvor går pasningen, hvem løper. Ett trekk i angrep og ett i forsvar holder lenge. Bruk roller i forklaringen, som «backen går høyt» eller «midtbanen faller ned», ikke draktnummer. En rolle forstår alle, et nummer gjelder bare én kamp.</p>"),
            ("5. Korte beskjeder",
             "<p>Skriv høyst tre hovedbudskap, positive og konkrete: «Snakk sammen», «Vinn ballen tilbake innen fem sekunder», «Ha det gøy». Det spillerne skal gjøre, ikke det de skal unngå.</p>"),
            ("6. Del planen før oppmøte",
             "<p>Send laguttaket og planen kvelden før eller på dagen, så spillerne og foreldrene vet hvem som starter og hva laget skal øve på. Da bruker dere oppvarmingen på fotball, ikke på forklaringer.</p>"),
            ("7. Etter kampen",
             "<p>Skriv resultatet og én eller to setninger om hva som fungerte. Over en sesong ser du hva laget har blitt bedre på, og om alle har fått spille.</p>"),
        ],
        "cta": ("Lag kampplanen i Matchday", "Matchday samler laguttak, bytter, angrep og forsvar steg for steg og korte beskjeder i én plan, og deler den med spillerne via app, lenke eller PDF.", MATCHDAY_PAGE["nb"], "Les om Sideline Matchday"),
    },
    {
        "slug": "spillformer-fotball",
        "title": "Spillformer i barne- og ungdomsfotball: 5er, 7er, 9er og 11er",
        "seo_title": "Spillformer i barnefotball: 5er, 7er, 9er og 11er",
        "desc": "Hvilken spillform spiller laget i hvilken alder, hvor lang er kampen og hva med offside? En oversikt over 5er, 7er, 9er og 11er, og formasjoner som passer.",
        "lead": "Banen, antall spillere og reglene vokser med barna. Her er en oversikt over de vanlige spillformene i Norge og hva som endrer seg fra én til den neste.",
        "body": [
            ("Reglene varierer",
             "<p>Spillformene følger alder, men kretsene har ulike tilpasninger, og reglene endres fra tid til annen. Bruk oversikten som et utgangspunkt, og sjekk med kretsen eller klubben din hva som gjelder for laget.</p>"),
            ("Oversikt",
             "<table class=\"guide__table\"><thead><tr><th>Alder</th><th>Spillform</th><th>Vanlig kamplengde</th><th>Verdt å vite</th></tr></thead><tbody>"
             "<tr><td>8–9 år</td><td>5er</td><td>2 × 25 min</td><td>Rundt 20 × 30 meter. Keeperen kan ikke sparke eller kaste rett over midten. Bytter underveis.</td></tr>"
             "<tr><td>10–11 år</td><td>7er</td><td>2 × 25–30 min</td><td>Rundt 30 × 50 meter. Ingen offside.</td></tr>"
             "<tr><td>12 år</td><td>9er</td><td>2 × 35 min</td><td>Offside bare på motstanderens halvdel. Tilbakespillsregelen gjelder.</td></tr>"
             "<tr><td>13–14 år</td><td>9er eller 11er</td><td>2 × 35 min</td><td>Varierer mellom kretsene.</td></tr>"
             "<tr><td>15–16 år</td><td>11er</td><td>2 × 40 min</td><td>Vanlige regler med tilpasninger for ungdom.</td></tr>"
             "</tbody></table>"
             "<p>De yngste, 6–7 år, spiller ofte 3er uten keeper på en liten bane.</p>"),
            ("Formasjoner som passer",
             "<ul><li><strong>5er:</strong> 1-2-1 (rombe) eller 2-1-1.</li>"
             "<li><strong>7er:</strong> 2-3-1 eller 3-2-1.</li>"
             "<li><strong>9er:</strong> 3-2-3, 3-3-2 eller 3-4-1.</li>"
             "<li><strong>11er:</strong> 4-3-3, 4-4-2, 4-2-3-1 eller 3-5-2.</li></ul>"
             "<p>Tallene teller utespillerne fra forsvar og fram, uten keeper.</p>"),
            ("Overgangen til en større spillform",
             "<p>Den store endringen fra 7er til 9er er offside og en mye større bane. Øv på å holde laget samlet og på løp i rommet bak forsvaret før sesongen starter. Fra 9er til 11er får hver spiller en tydeligere rolle, og det lønner seg å velge en formasjon med klare linjer det første året.</p>"),
        ],
        "cta": ("Formater og formasjoner er klare i appene", "Sideline: Football har 3er til 11er med formasjoner for hvert format, og i Matchday velger du formatet før du setter opp laget.", app_page("football", "nb"), "Les om Sideline: Football"),
    },
    {
        "slug": "spilletid-barneidrett",
        "title": "Spilletid i barneidrett: slik får alle spille like mye",
        "seo_title": "Lik spilletid i barnefotball og barnehåndball – slik gjør du det",
        "desc": "Alle skal spille tilnærmet like mye i barneidretten. Slik planlegger du byttene, roterer plassene og følger spilletiden uten å regne på sidelinjen.",
        "lead": "I barnefotball og barnehåndball er det et mål at alle skal spille tilnærmet like mye. Det er enkelt å si og vanskelig å få til midt i en kamp. Her er det som hjelper.",
        "body": [
            ("Planlegg byttene før kampen",
             "<p>Bestem på forhånd hvem som starter og når hver spiller byttes. Faste bytter, for eksempel hvert tiende minutt eller midt i hver omgang, gjør det lettere å holde planen når kampen blir spennende.</p>"),
            ("Bytt hele rekker eller par",
             "<p>Med mange på benken går det raskere å bytte to eller tre spillere samtidig, for eksempel begge kantene. Da slipper du at noen blir glemt.</p>"),
            ("Roter plassene",
             "<p>Lik spilletid handler også om å få prøve seg på flere plasser. Lag en egen oppstilling for andre omgang, og la spillerne prøve både forsvar og angrep over en sesong. I barnehåndballen kan alle også spille keeper i løpet av kampen.</p>"),
            ("Følg spilletiden, ikke magefølelsen",
             "<p>Det er lett å tro at alle har spilt like mye. Noter når spillerne går inn og ut, eller la en app gjøre det, så ser du hvem som har spilt minst før neste bytte. Ta en titt på totalen etter et par kamper også. Det er over tid skjevheten viser seg.</p>"),
            ("Si det til spillerne og foreldrene",
             "<p>Fortell før sesongen at alle skal spille tilnærmet like mye, og at det gjelder uansett resultat. Når alle vet hvordan byttene gjøres, blir det færre spørsmål på sidelinjen.</p>"),
        ],
        "cta": ("Spilletiden føres av appen", "Sideline: Football og Sideline: Handball holder styr på hvor lenge hver spiller har vært på banen, så du ser hvem som skal inn neste gang.", app_page("handball", "nb"), "Les om Sideline: Handball"),
        "more": [(app_page("football", "nb"), "Sideline: Football")],
    },
]

INDEX = {
    "title": "Guider for trenere og lagledere – Sideline",
    "desc": "Praktiske guider for trenere i barne- og ungdomsidrett: kampplan, spillformer fra 5er til 11er og lik spilletid. Fra Sideline, som lager appene til sidelinjen.",
    "h1": "Guider for trenere",
    "lead": "Korte, praktiske guider til det trenere i barne- og ungdomsidretten lurer på.",
}


def article_schema(g: dict) -> list:
    url = f"https://sideline.no/guider/{g['slug']}/"
    return [{"@type": "Article", "@id": f"{url}#article", "headline": g["title"], "description": g["desc"],
             "inLanguage": "nb", "datePublished": PUBLISHED, "dateModified": PUBLISHED, "mainEntityOfPage": url,
             "author": {"@id": "https://sideline.no/#organization"}, "publisher": {"@id": "https://sideline.no/#organization"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Sideline", "item": "https://sideline.no/"},
                {"@type": "ListItem", "position": 2, "name": "Guider", "item": "https://sideline.no/guider/"},
                {"@type": "ListItem", "position": 3, "name": g["title"], "item": url}]}]


def shell(path: str, title: str, desc: str, schema: list | None, body: str) -> str:
    return f"""{page_head('nb', path, None, title, desc, schema)}
<body class="site">
{header('nb', path, '/en/')}
<main id="innhold" tabindex="-1" class="guide">
{body}
</main>
{footer('nb', path, '/en/')}
</body>
</html>
"""


def guide(g: dict) -> str:
    path = f"/guider/{g['slug']}/"
    sections = "".join(f"<h2>{h}</h2>\n{html}\n" for h, html in g["body"])
    cta_title, cta_text, cta_href, cta_link = g["cta"]
    more = "".join(f' · <a href="{h}">{t}</a>' for h, t in g.get("more", []))
    others = "".join(f'<li><a href="/guider/{o["slug"]}/">{o["title"]}</a></li>' for o in GUIDES if o is not g)
    body = f"""<article class="guide__article">
<nav class="guide__crumbs" aria-label="Brødsmuler"><a href="/">Sideline</a> › <a href="/guider/">Guider</a></nav>
<h1 class="guide__title">{g['title']}</h1>
<p class="guide__lead">{g['lead']}</p>
{sections}<aside class="guide__cta"><h2>{cta_title}</h2><p>{cta_text}</p><p><a class="homelink" href="{cta_href}">{cta_link} →</a>{more}</p></aside>
<section class="guide__more"><h2>Flere guider</h2><ul>{others}</ul></section>
</article>"""
    return shell(path, g["seo_title"], g["desc"], article_schema(g), body)


def index() -> str:
    items = "".join(f'<li><a href="/guider/{g["slug"]}/"><h2>{g["title"]}</h2><p>{g["desc"]}</p></a></li>' for g in GUIDES)
    body = f"""<article class="guide__article">
<h1 class="guide__title">{INDEX['h1']}</h1>
<p class="guide__lead">{INDEX['lead']}</p>
<ul class="guide__list">{items}</ul>
</article>"""
    schema = [{"@type": "CollectionPage", "@id": "https://sideline.no/guider/#page", "name": INDEX["h1"], "inLanguage": "nb",
               "hasPart": [{"@id": f"https://sideline.no/guider/{g['slug']}/#article"} for g in GUIDES]}]
    return shell("/guider/", INDEX["title"], INDEX["desc"], schema, body)


def main():
    (ROOT / "guider").mkdir(exist_ok=True)
    (ROOT / "guider" / "index.html").write_text(protect_mail(index()))
    for g in GUIDES:
        out = ROOT / "guider" / g["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(protect_mail(guide(g)))
    print("Guides written.")


if __name__ == "__main__":
    main()
