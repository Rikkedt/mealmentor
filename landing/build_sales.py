"""Bygger salgssiderne til mealmentorai.com + 404, robots.txt og sitemap.xml.

Kør:  python3 landing/build_sales.py   (efter landing/build_landing.py)
Tre sider, én pr. måde at bruge appen på – hver side sælger appen:
  /glp-1-app/            trapper ud af vægttabsmedicin (hovedbudskab)
  /kalorie-app/          tabe sig / holde styr på dagen
  /overgangsalder-app/   vægten i overgangsalderen
Ordvalg som i appen: ingen mærkenavne på medicin, intet "ubegrænset", appen hjælper
med mad og vaner – aldrig med medicin eller doser. Butikslinks hentes fra build_landing.py.
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
SITE = "https://mealmentorai.com"
EMAIL = "info@mealmentorai.com"
src = (ROOT / "landing" / "build_landing.py").read_text(encoding="utf-8")
IOS_URL = re.search(r'^IOS_URL = "(.*?)"', src, re.M).group(1)
ANDROID_URL = re.search(r'^ANDROID_URL = "(.*?)"', src, re.M).group(1)
APPLE_SVG = re.search(r"^APPLE_SVG = '(.*?)'$", src, re.M).group(1)
PLAY_SVG = re.search(r"^PLAY_SVG = '(.*?)'$", src, re.M).group(1)
e = html.escape

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Sable & Mons I/S", "url": SITE + "/",
       "email": EMAIL, "taxID": "46888499"}


def store(url, svg, small, name):
    if url:
        return f'<a class="store" href="{e(url)}" rel="noopener">{svg}<span><small>{small}</small>{name}</span></a>'
    return f'<span class="store soon" aria-disabled="true">{svg}<span><small>Kommer snart</small>{name}</span></span>'


STORES = '<div class="stores">' + store(IOS_URL, APPLE_SVG, "Hent i", "App Store") + \
         store(ANDROID_URL, PLAY_SVG, "Hent på", "Google Play") + '</div>'
PRICE = """<section class="pricing" id="pris" aria-labelledby="pris-h"><h2 id="pris-h">Ét abonnement med det hele</h2>
<p>Prøv alt gratis i 7 dage første gang. Derefter betaler du måned for måned eller for et år ad gangen, og du kan opsige når som helst.</p>
<div class="plans"><div class="plan"><b>Månedlig</b><div class="big">49 kr.<small> /md.</small></div><span>Betal måned for måned</span></div>
<div class="plan best"><b>Årlig</b><div class="big">349 kr.<small> /år</small></div><span>Svarer til 29 kr. om måneden, spar 40&nbsp;%</span></div></div>
<ul><li>AI-scanning af alle dine måltider</li><li>Mentor med madforslag og påmindelser</li><li>Alle træningsprogrammer og lydguider</li><li>Mønstre i mad, sult, søvn og vægt</li></ul>
""" + STORES + "</section>"

# Dagsbåndet: en eksempeldag i appen (samme tal som skærmbillederne)
H0, H1 = 5, 24


def _x(hhmm):
    h, m = map(int, hhmm.split(":"))
    return round((h + m / 60 - H0) / (H1 - H0) * 100, 2)


def _ev(t, color, label, sub=""):
    sub = f" <em>{sub}</em>" if sub else ""
    return f'<span class="ev" style="left:{_x(t)}%;--c:var(--{color})"><i></i>{label}{sub}</span>'


DAY = f"""<figure class="day" role="img" aria-label="Eksempel på en dag i Meal Mentor AI: morgenmad kl. 8, frokost kl. 12.30, sult kl. 15.10, træning kl. 17, aftensmad kl. 18.30 og søvn fra 22.50 til 06.40">
<div class="day-head"><b>En dag i appen</b><span>Det, du logger, og det mentoren ser</span></div>
<div class="day-scroll"><div class="day-grid">
<span class="lab">Mad</span><div class="lane">{_ev("08:00","kcal","Havregrød","330 kcal")}{_ev("12:30","kcal","Rugbrød med laks","420 kcal")}{_ev("18:30","kcal","Laks og broccoli","520 kcal")}</div>
<span class="lab">Sult</span><div class="lane">{_ev("15:10","prot","Sulten","træt")}</div>
<span class="lab">Træning</span><div class="lane">{_ev("17:00","fat","Styrke","10 min")}</div>
<span class="lab">Søvn</span><div class="lane"><span class="band" style="left:0;width:{_x("06:40")}%;--c:var(--sleep)"></span><span class="band" style="left:{_x("22:50")}%;right:0;--c:var(--sleep)"></span>{_ev("08:20","carb","Søvn","7 t 50 m")}</div>
<span class="hours">{"".join(f'<span style="left:{_x(f"{h:02d}:00")}%">{h:02d}</span>' for h in (6, 9, 12, 15, 18, 21))}</span>
</div></div>
<ol class="day-list">{"".join(f'<li style="--c:var(--{c})"><time>{t}</time><i></i><b>{n}</b> <em>{x}</em></li>' for t, c, n, x in [("08.00","kcal","Havregrød","330 kcal"),("12.30","kcal","Rugbrød med laks","420 kcal"),("15.10","prot","Sulten","træt"),("17.00","fat","Styrke","10 min"),("18.30","kcal","Laks og broccoli","520 kcal"),("22.50","carb","Søvn","7 t 50 m")])}</ol>
<p class="day-note">Mentoren: Du bliver tit sulten ved 15-tiden. Spis 30 g protein til frokost, så holder du bedre til aftensmaden.</p>
</figure>"""

PAGES = {
    "/glp-1-app/": dict(
        nav="Efter GLP-1",
        title="GLP-1 app – når du trapper ud af vægttabsmedicin | Meal Mentor AI",
        desc="Dansk app til dig, der trapper ud af vægttabsmedicin. Hold fast i det, du har opnået, når appetitten vender tilbage. Fra 29 kr./md. · 7 dage gratis.",
        kicker="Til dig, der trapper ud af vægttabsmedicin",
        h1="Hold fast i det, du har opnået – også når medicinen stopper.",
        lead="Når du trapper ud af GLP-1, vender appetitten tilbage. Meal Mentor AI hjælper dig med mad og vaner hver dag, så kiloene ikke sniger sig på igen.",
        steps=[("Log din dag", "Tag et billede af maden, og log sult, søvn, vægt, træning og dosis på få sekunder."),
               ("Se mønstrene", "Se hvordan appetit og vægt ændrer sig hen over ugen – og hvad der typisk sker, før vægten stiger."),
               ("Få råd hver dag", "Mentoren giver korte råd ud fra din egen dag: protein, måltider, søvn og træning.")],
        feats=[("🍽️", "Støtte, mens du trapper ud", "Mentoren holder øje med din appetit og hjælper dig, når sulten kommer tilbage."),
               ("📸", "Log maden med et billede", "Appen foreslår kalorier og protein. Du retter bare mængden."),
               ("💪", "Bevar musklerne", "Proteinmål ud fra dig og korte styrkeprogrammer på 10 minutter."),
               ("📈", "Se hvad der virker", "Analyser af sult, søvn og vægt, der bliver bedre, jo længere du logger.")],
        faq=[("Hjælper appen med selve medicinen?", "Nej. Meal Mentor AI hjælper med mad og vaner og giver aldrig råd om medicin eller doser. Planen for din medicin lægger du med din læge."),
             ("Kan jeg begynde, mens jeg stadig tager medicinen?", "Ja, og det er en god idé. Det er lettest at bygge vanerne op, mens appetitten stadig er lav."),
             ("Hvad koster det?", "Fra 29 kr./md. Prøv gratis i 7 dage første gang, derefter 49 kr. om måneden eller 349 kr. om året.")]),
    "/kalorie-app/": dict(
        nav="Vægttab",
        title="Kalorie-app med billede – tab dig og få overblik | Meal Mentor AI",
        desc="Dansk kalorie-app: tag et billede af maden, og få kalorier og protein. Tab dig eller hold styr på din dag med en AI-mentor. Fra 29 kr./md. · 7 dage gratis.",
        kicker="Tab dig – eller bare få overblik",
        h1="Tag et billede af maden. Resten klarer appen.",
        lead="Meal Mentor AI er kalorie-appen, der også forstår din dag. Log mad, søvn, træning og sult – og få en mentor, der hjælper dig med at tabe dig uden at spise for lidt.",
        steps=[("Tag et billede", "Af tallerkenen eller deklarationen. Appen foreslår kalorier og protein."),
               ("Ret mængden", "Tallene er estimater, så du justerer portionen. Mad du har spist før, vælger du bare igen."),
               ("Følg din dag", "Se kalorier, protein, søvn og træning samlet – og få råd fra mentoren.")],
        feats=[("📸", "Ingen lange søgninger", "Et billede i stedet for at taste alt ind. Mad du har logget før, vælger du igen."),
               ("🎯", "Dit kalorie- og proteinmål", "Beregnet ud fra dig og dit aktivitetsniveau – så du ikke spiser for lidt."),
               ("💬", "En mentor, der kender din dag", "Spørg om aftensmad, sult eller hvornår du skal spise. Svarene bygger på dine egne tal."),
               ("⏱️", "Træning på 10 minutter", "Korte programmer med styrke og bevægelse, du kan tage hjemme.")],
        faq=[("Skal jeg tage vægttabsmedicin for at bruge appen?", "Nej. Du kan bruge Meal Mentor AI til at tabe dig, holde vægten eller bare få overblik over din dag."),
             ("Hvor præcis er det at logge med et billede?", "Tallene er estimater og kan afvige 20–30 %, især ved sammensatte retter. Derfor retter du altid selv mængden."),
             ("Hvad koster det?", "Fra 29 kr./md. Prøv gratis i 7 dage første gang, derefter 49 kr. om måneden eller 349 kr. om året.")]),
    "/overgangsalder-app/": dict(
        nav="Overgangsalder",
        title="App til vægten i overgangsalderen | Meal Mentor AI",
        desc="Tager du på i overgangsalderen? Meal Mentor AI tager højde for hedeture, søvn og muskler, når den hjælper dig med mad og vaner. Fra 29 kr./md. · 7 dage gratis.",
        kicker="Vægten i overgangsalderen",
        h1="Når vægten sniger sig op – uden at du har ændret noget.",
        lead="I overgangsalderen sætter fedtet sig om maven, musklerne bliver færre, og søvnen bliver dårligere. Slå overgangsalder til i Meal Mentor AI, så tager mentoren højde for det.",
        steps=[("Slå det til", "Vælg overgangsalder i appen – før, under eller efter."),
               ("Log din dag", "Mad med et billede, søvn med hedeture og nattesved, vægt og taljemål."),
               ("Få råd der passer", "Mentoren tager højde for protein, styrketræning, søvn og hedeture.")],
        feats=[("🥚", "Mere protein, fordelt rigtigt", "Se protein pr. måltid, så du bevarer musklerne."),
               ("💪", "Styrke 2–3 gange om ugen", "Mentoren holder øje med, om du får styrketræning nok."),
               ("🌙", "Søvn og hedeture", "Se om hedeture hænger sammen med sen aftensmad – eller om du spiser mere dagen efter."),
               ("📏", "Taljemål", "Følg maven, ikke kun vægten.")],
        faq=[("Skal jeg tage vægttabsmedicin for at bruge appen?", "Nej. Overgangsalder er en indstilling, du selv slår til, og den virker med og uden medicin."),
             ("Er det medicinsk rådgivning?", "Nej. Meal Mentor AI giver generelle råd om mad og vaner. Tal med din læge om dine symptomer."),
             ("Hvad koster det?", "Fra 29 kr./md. Prøv gratis i 7 dage første gang, derefter 49 kr. om måneden eller 349 kr. om året.")]),
}


NAV = "".join(f'<a class="hide-sm" href="{op}">{e(o["nav"])}</a>' for op, o in PAGES.items()) + \
      '<a class="hide-sm" href="/funktioner/">Funktioner</a>'


def build(path, p):
    url = SITE + path
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    graph = [ORG,
             {"@type": "MobileApplication", "name": "Meal Mentor AI", "operatingSystem": "iOS, Android",
              "applicationCategory": "HealthApplication", "inLanguage": "da", "url": url, "description": p["desc"],
              "publisher": {"@id": SITE + "/#org"},
              "offers": [{"@type": "Offer", "price": "49", "priceCurrency": "DKK"},
                         {"@type": "Offer", "price": "349", "priceCurrency": "DKK"}]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Meal Mentor AI", "item": SITE + "/"},
                 {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url}]}]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    steps = "".join(f'<div><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in p["steps"])
    feats = "".join(f'<article><span class="ic" aria-hidden="true">{ic}</span><h3>{e(h)}</h3><p>{e(t)}</p></article>'
                    for ic, h, t in p["feats"])
    others = "".join(f'<a href="{op}"><h3>{e(o["kicker"])}</h3><p>{e(o["h1"])}</p></a>'
                     for op, o in PAGES.items() if op != path)
    nav = NAV
    page = f"""<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Meal Mentor AI"><meta property="og:locale" content="da_DK">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og-image.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3F4F7">
<link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/sales.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="wrap">
<header class="top">
 <a class="brand" href="/"><img src="/icon-192.png" alt="" width="36" height="36">Meal Mentor AI</a>
 <nav class="nav" aria-label="Menu">{nav}<a class="btn sm" href="#pris">Prøv gratis</a></nav>
</header>
<main>
<section class="hero">
 <p class="kicker">{e(p['kicker'])}</p>
 <h1>{e(p['h1'])}</h1>
 <p class="lead">{e(p['lead'])}</p>
 {STORES}
 <p class="price">Fra 29 kr. om måneden. Prøv gratis i 7 dage.</p>
</section>
{DAY}
<section aria-labelledby="s-h"><h2 id="s-h">Sådan virker det</h2><div class="steps">{steps}</div>
<p style="margin-top:22px"><a href="/funktioner/">Se alle funktioner i appen</a></p></section>
<section aria-labelledby="f-h"><h2 id="f-h">Det får du</h2><div class="feats">{feats}</div></section>
{PRICE}
<section aria-labelledby="q-h"><h2 id="q-h">Spørgsmål og svar</h2><div class="faq">{faq_html}</div></section>
<p class="safe">Meal Mentor AI giver generelle råd om mad og vaner og erstatter ikke din læge. Tal med din læge, før du ændrer eller stopper din medicin.</p>
<section aria-labelledby="o-h"><h2 id="o-h">Bruger du den til noget andet?</h2><div class="others">{others}</div></section>
</main>
<footer>
 <span>© 2026 Sable &amp; Mons I/S, CVR 46888499, <a href="mailto:{EMAIL}">{EMAIL}</a></span>
 <nav><a href="/">Forside</a><a href="/funktioner/">Funktioner</a><a href="/privatliv/">Privatliv</a><a href="/vilkaar/">Vilkår</a></nav>
 <span>Dine data gemmes i EU. Vi sælger dem aldrig og bruger dem ikke til reklame.</span>
</footer>
</div>
</body>
</html>
"""
    out = PUB / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")


for path, p in PAGES.items():
    build(path, p)

(PUB / "404.html").write_text("""<!doctype html><html lang="da"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Siden findes ikke | Meal Mentor AI</title>
<meta name="robots" content="noindex"><link rel="stylesheet" href="/sales.css"></head>
<body><main class="narrow" style="padding:80px 0"><h1>Siden findes ikke</h1>
<p class="lead">Den side, du leder efter, findes ikke.</p><p><a class="btn" href="/">Se Meal Mentor AI</a></p>
</main></body></html>
""", encoding="utf-8")
(PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /app-login/\n\nSitemap: {SITE}/sitemap.xml\n")
urls = [("/", "1.0")] + [(p, "0.9") for p in PAGES] + [("/funktioner/", "0.9")] + [("/en/", "0.6"), ("/es/", "0.6"), ("/privatliv/", "0.2"), ("/vilkaar/", "0.2")]
(PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-11-30</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n")
print("bygget:", list(PAGES))
