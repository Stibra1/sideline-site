"""The site's frame (Nov 2026), shared by the front pages (make_home.py) and the support and privacy
pages (make_shared_pages.py): skip link, header with a short menu and a menu button on phones, the
phone menu, and the footer in columns. The same design rules as spons.sideline.no; styles in
assets/site.css, behaviour in assets/site.js."""

from __future__ import annotations

SPONS = "https://spons.sideline.no"
MATCHDAY = "https://matchday.sideline.no"
MATCHDAY_PAGE = {"nb": "/matchday/", "en": "/en/matchday/"}  # the info page (tools/make_matchday.py)
# English pages live under /en/ (Dec 2026); /support/en/ and /privacy/en/ redirect there, the stores link to them.
SUPPORT_PAGE = {"nb": "/support/", "en": "/en/support/"}
PRIVACY_PAGE = {"nb": "/privacy/", "en": "/en/privacy/"}
YEAR = 2026
COMPANY = "Braastad Software &amp; App Utvikling"
ORG_NO = "938 698 503"
ADDRESS = "Brokvollveien 12, 3032 Drammen"

APP_STORE = {
    "spons": "6824289338",
    "insights": "6818266063",
    "handball": "6817756823",
    "football": "6816678735",
    "basketball": "6819058783",
    "playbook": "6820581905",
}
GOOGLE_PLAY_SPONS = "https://play.google.com/store/apps/details?id=no.braastad.sideline.spons"

T = {
    "nb": {
        "home": "/", "other": "en", "other_home": "/en/", "other_label": "English", "here_label": "Norsk",
        "spons": SPONS, "spons_how": f"{SPONS}/slik-fungerer-det", "spons_price": f"{SPONS}/pris",
        "spons_join": f"{SPONS}/bli-med", "spons_login": f"{SPONS}/login", "spons_new": f"{SPONS}/new",
        "spons_vipps": f"{SPONS}/spons-og-vipps",
        "skip": "Hopp til innhold", "menu": "Meny", "close": "Lukk meny", "main_nav": "Hovedmeny",
        "nav_spons": "Spons", "nav_apps": "Appene", "nav_about": "Om oss", "nav_support": "Støtte",
        "have_code": "Har du lagkode?", "login": "Logg inn", "start": "Prøv Spons gratis",
        "tagline": "Apper for trenere, lagledere og foreldre. Fra benken til lagkassa.",
        "col_spons": "Sideline Spons", "col_apps": "Apper", "col_company": "Sideline",
        "how": "Slik fungerer det", "pricing": "Pris", "vipps": "Spons og Vipps",
        "support": "Støtte", "privacy": "Personvern", "contact": "Kontakt", "cookies": "Informasjonskapsler",
        "langs": "Språk", "org": "Org.nr.", "store_country": "no",
    },
    "en": {
        "home": "/en/", "other": "nb", "other_home": "/", "other_label": "Norsk", "here_label": "English",
        "spons": f"{SPONS}/en", "spons_how": f"{SPONS}/en/how-it-works", "spons_price": f"{SPONS}/en/pricing",
        "spons_join": f"{SPONS}/en/join-a-team", "spons_login": f"{SPONS}/login", "spons_new": f"{SPONS}/new",
        "spons_vipps": None,
        "skip": "Skip to content", "menu": "Menu", "close": "Close menu", "main_nav": "Main menu",
        "nav_spons": "Spons", "nav_apps": "Apps", "nav_about": "About us", "nav_support": "Support",
        "have_code": "Got a team code?", "login": "Sign in", "start": "Try Spons for free",
        "tagline": "Apps for coaches, team managers and parents. From the bench to the team kitty.",
        "col_spons": "Sideline Spons", "col_apps": "Apps", "col_company": "Sideline",
        "how": "How it works", "pricing": "Pricing", "vipps": None,
        "support": "Support", "privacy": "Privacy", "contact": "Contact", "cookies": "Cookies",
        "langs": "Language", "org": "Org. no.", "store_country": "gb",
    },
}

MENU_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
CLOSE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'


def app_store(app: str, lang: str) -> str:
    return f"https://apps.apple.com/{T[lang]['store_country']}/app/id{APP_STORE[app]}"


def logo(lang: str) -> str:
    return f'<a class="mark" href="{T[lang]["home"]}"><span class="mark__sideline">Sideline</span></a>'


def nav_items(lang: str) -> list[tuple[str, str]]:
    t = T[lang]
    return [
        (t["spons"], t["nav_spons"]),
        (MATCHDAY_PAGE[lang], "Matchday"),
        (f"{t['home']}#apper", t["nav_apps"]),
        (f"{t['home']}#om", t["nav_about"]),
        (SUPPORT_PAGE[lang], t["nav_support"]),
    ]


def langs(lang: str, here: str, there: str) -> str:
    t = T[lang]
    a = f'<a href="{there}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a>'
    s = f"<span>{t['here_label']}</span>"
    return f'<nav class="langs" aria-label="{t["langs"]}">' + (s + a if lang == "nb" else a + s) + "</nav>"


def header(lang: str, here: str, there: str) -> str:
    """Skip link, header and phone menu. `here`/`there`: this page and the same page in the other language."""
    t = T[lang]
    items = nav_items(lang)
    nav = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in items)
    menu = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in items)
    menu += f'<li><a href="{t["spons_join"]}">{t["have_code"]}</a></li><li><a href="{t["spons_login"]}">{t["login"]}</a></li>'
    return f"""<a class="skiplink" href="#innhold">{t['skip']}</a>
<header class="sitebar"><div class="sitebar__inner">
{logo(lang)}
<nav class="sitebar__nav" aria-label="{t['main_nav']}"><ul>{nav}</ul></nav>
<div class="sitebar__end">
<a class="sitebar__text" href="{t['spons_join']}">{t['have_code']}</a>
<a class="sitebar__text" href="{t['spons_login']}">{t['login']}</a>
<a class="btn btn--primary sitebar__cta" href="{t['spons_new']}">{t['start']}</a>
<button type="button" class="sitebar__menu" aria-expanded="false" aria-controls="sitemenu" aria-label="{t['menu']}" data-menu-toggle>{MENU_ICON}</button>
</div>
</div></header>
<div class="sitemenu" id="sitemenu-wrap" hidden>
<div class="sitemenu__panel" id="sitemenu" role="dialog" aria-modal="true" aria-label="{t['menu']}">
<div class="sitemenu__head">{logo(lang)}<button type="button" class="sitebar__menu" aria-label="{t['close']}" data-menu-close>{CLOSE_ICON}</button></div>
<nav aria-label="{t['main_nav']}"><ul class="sitemenu__list">{menu}</ul></nav>
<a class="btn btn--primary btn--block" href="{t['spons_new']}">{t['start']}</a>
<div class="sitemenu__lang">{langs(lang, here, there)}</div>
</div>
</div>"""


def footer(lang: str, here: str, there: str) -> str:
    t = T[lang]
    spons = [(t["spons_how"], t["how"]), (t["spons_price"], t["pricing"]), (t["spons_join"], t["have_code"])]
    if t["spons_vipps"]:
        spons.append((t["spons_vipps"], t["vipps"]))
    apps = [(MATCHDAY_PAGE[lang], "Sideline Matchday")] + [(app_page(a, lang), APP_NAMES[a]) for a in ("insights", "football", "handball", "basketball", "playbook")]
    support, privacy = SUPPORT_PAGE[lang], PRIVACY_PAGE[lang]
    company = [(support, t["support"]), (privacy, t["privacy"]), ("mailto:support@sideline.no", t["contact"])]
    if lang == "nb":  # the guides are in Norwegian only (tools/make_guides.py)
        company.insert(0, ("/guider/", "Guider for trenere"))

    def col(title, links, extra=""):
        lis = "".join(f'<li><a href="{h}">{label}</a></li>' for h, label in links)
        return f'<nav class="sitefoot__col" aria-label="{title}"><h2 class="sitefoot__title">{title}</h2><ul>{lis}{extra}</ul></nav>'

    return f"""<footer class="sitefoot">
<div class="sitefoot__grid">
<div class="sitefoot__brand">{logo(lang)}<p>{t['tagline']}</p></div>
{col(t['col_spons'], spons)}
{col(t['col_apps'], apps)}
{col(t['col_company'], company)}
</div>
<div class="sitefoot__bottom">
{langs(lang, here, there)}
<p>© {YEAR} {COMPANY} · {t['org']} {ORG_NO} · {ADDRESS} · <a href="mailto:support@sideline.no">support@sideline.no</a></p>
</div>
</footer>
<script src="/assets/site.js" defer></script>"""


FONT_PRELOAD = ('<link rel="preload" href="/assets/fonts/plus-jakarta-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
                '<link rel="preload" href="/assets/fonts/oswald-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>')


APP_PAGES = ("football", "handball", "insights", "basketball", "playbook")  # tools/make_apps.py
APP_NAMES = {"football": "Sideline: Football", "handball": "Sideline: Handball", "insights": "Sideline: Insights",
             "basketball": "Sideline: Basketball", "playbook": "Sideline: Playbook"}


def app_page(app: str, lang: str) -> str:
    return f"/{app}/" if lang == "nb" else f"/en/{app}/"


def page_head(lang: str, path_nb: str, path_en: str | None, title: str, desc: str, schema: list | None = None,
              og_image: str | None = None) -> str:
    """The <head> of a page under the site frame: canonical, hreflang, Open Graph, fonts, site.css and
    optional JSON-LD (a list of schema.org objects, joined into one @graph)."""
    import json
    here = path_nb if lang == "nb" else path_en
    url = f"https://sideline.no{here}"
    # A page in one language only (path_en None: the Norwegian guides) has no alternates.
    alternates = "" if not path_en else (
        f'<link rel="alternate" hreflang="nb" href="https://sideline.no{path_nb}">\n'
        f'<link rel="alternate" hreflang="en" href="https://sideline.no{path_en}">\n'
        f'<link rel="alternate" hreflang="x-default" href="https://sideline.no{path_nb}">')
    og = og_image or ("https://sideline.no/assets/og/sideline-og.jpg" if lang == "nb" else "https://sideline.no/assets/og/sideline-og-en.jpg")
    ld = ""
    if schema:
        graph = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=1)
        ld = f'\n<script type="application/ld+json">\n{graph}\n</script>'
    return modern_head(f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta name="referrer" content="no-referrer">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:site_name" content="Sideline">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONT_PRELOAD}
<link rel="stylesheet" href="/assets/site.css">{ld}
</head>""")


def faq_schema(pairs: list[tuple[str, str]]) -> dict:
    """FAQPage from (question, answer) pairs; tags are stripped from the answers."""
    import re
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in pairs]}


def protect_mail(html: str) -> str:
    """Wrap every mailto link in Cloudflare's email_off comments. With Email Obfuscation on, Cloudflare
    otherwise rewrites them into /cdn-cgi/l/email-protection links, which crawlers see as 404s."""
    import re
    html = re.sub(r'(?<!<!--email_off-->)(<a [^>]*href="mailto:[^"]*"[^>]*>.*?</a>)', r'<!--email_off-->\1<!--/email_off-->', html)
    # The address in JSON-LD too (Organization email).
    return re.sub(r'(?<!<!--email_off-->)(<script type="application/ld\+json">(?:(?!</script>).)*@sideline\.no(?:(?!</script>).)*</script>)',
                  r'<!--email_off-->\1<!--/email_off-->', html, flags=re.S)


def modern_head(html_head: str) -> str:
    """Light by default, dark on dark devices; the fonts early."""
    return (html_head
            .replace('<meta name="theme-color" content="#000000">',
                     '<meta name="theme-color" content="#F3F2EE" media="(prefers-color-scheme: light)">\n'
                     '<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">')
            .replace('<meta name="color-scheme" content="dark">', '<meta name="color-scheme" content="light dark">'))
