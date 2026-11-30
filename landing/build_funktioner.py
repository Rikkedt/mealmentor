"""Bygger forklaringssiden /funktioner/ – alle funktioner i Meal Mentor AI med rigtige skærmbilleder.

Kør:  python3 landing/build_funktioner.py   (bygger også salgssiderne via build_sales)
Skærmbillederne ligger i public/img/app/*.webp (540 × 1169).
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build_sales as bs  # noqa: E402  (bygger også salgssiderne)

e, SITE, PUB = bs.e, bs.SITE, bs.PUB
PATH = "/funktioner/"
URL = SITE + PATH
TITLE = "Meal Mentor AI: alle funktioner – sådan virker appen"
DESC = ("Se alle funktioner i Meal Mentor AI: log maden med et billede, en AI-mentor, sult-log, mønstre, "
        "træning på 10 minutter og GLP-1-log. Fra 29 kr./md.")
IMG = '<figure class="phone"><div class="frame"><img src="/img/app/{f}.webp" width="540" height="1169" loading="{load}" alt="{alt}"></div><figcaption>{cap}</figcaption></figure>'

SECTIONS = [
    dict(id="mentor", col="ink", tag="Mentor", img="mentor", load="eager",
         h2="Din AI-mentor: råd ud fra din egen dag",
         alt="Meal Mentor AI's forside med kalorier og protein tilbage i dag og forslag til næste måltid",
         cap="Mentor-fanen: hvad du har tilbage i dag, og hvad du kan spise næste gang.",
         p="Når du åbner appen, ser du med det samme, hvor mange kalorier og hvor meget protein du har tilbage i dag – og hvad du kan spise til næste måltid. Mentoren kender din dag og giver korte, konkrete råd.",
         li=["Kalorier og protein tilbage i dag, med dit eget mål", "Forslag til næste måltid – tryk for at bytte det til noget andet",
             "Spørg mentoren om alt fra aftensmad til sult om aftenen", "En kort besked hver dag med det vigtigste",
             "Aftens-check-in: hvordan gik dagen?"]),
    dict(id="scan", col="kcal", tag="Scan", img="scan", load="lazy",
         h2="Log maden med et billede",
         alt="Scan-fanen i Meal Mentor AI, hvor du tager et billede af tallerkenen, pakken eller skriver selv",
         cap="Scan-fanen: tallerken, pakke eller skriv selv.",
         p="Tag et billede af tallerkenen, så foreslår appen kalorier, protein, fedt og kulhydrat. Du retter bare mængden. Tallene er estimater og kan afvige 20–30 %, især ved sammensatte retter – derfor bestemmer du altid selv den endelige mængde.",
         li=["Tallerken: tag et billede af maden", "Pakke: fotografér næringsdeklarationen, så aflæser appen tallene",
             "Skriv selv: beskriv maden med ord", "Vælg mad, du har spist før, og justér bare mængden",
             "Ret og slet måltider bagefter"]),
    dict(id="sult", col="prot", tag="Sult", img="sult", load="lazy",
         h2="Forstå din sult",
         alt="Sult-log i Meal Mentor AI med valg af lidt sulten, sulten eller meget sulten og mulige årsager",
         cap="Log sult med ét tryk – og hvad du tror, den skyldes.",
         p="Ikke al sult er sult. Tryk på \"Sulten?\" og vælg, hvor sulten du er, og hvad du tror, det skyldes. Mentoren ser sammenhængen med din søvn, træning, gårsdagens måltider og tiden siden sidste måltid.",
         li=["Lidt sulten, sulten eller meget sulten", "Årsager: rigtig sult, træt, stress, kedsomhed, trøst eller tørst",
             "Spørg mentoren, hvad du kan gøre lige nu", "Især nyttigt, når appetitten vender tilbage efter vægttabsmedicin"]),
    dict(id="indsigt", col="carb", tag="Indsigt", img="indsigt", load="lazy",
         h2="Se mønstrene i din mad, søvn og vægt",
         alt="Indsigt-fanen i Meal Mentor AI med gennemsnit for kalorier, protein og søvn de seneste 7 dage",
         cap="Indsigt-fanen: gennemsnit og mønstre fra dine egne data.",
         p="Indsigt viser, hvad appen har lært om dig. Du ser dine gennemsnit for de seneste 7 dage – og efterhånden mønstre i søvn, sult, dosisuge og vægt. Analyserne bliver mere præcise, jo længere du logger.",
         li=["Kalorier, protein og søvn i snit de seneste 7 dage", "Hvad sker der typisk, før vægten stiger?",
             "Hvor mange måltider passer bedst til dig?", "Hvor sikre analyserne er – ærligt, ud fra hvor meget du har logget"]),
    dict(id="traening", col="fat", tag="Træning", img="traening", load="lazy",
         h2="Træning på 10 minutter",
         alt="Træning-fanen i Meal Mentor AI med 10-minutters programmer som overkrop, core, ben, ryg og bedre søvn",
         cap="Træning-fanen: vælg et program og følg figuren.",
         p="Korte programmer med styrke og bevægelse, som du kan tage hjemme. Følg figuren, og lad uret holde tiden. Styrketræning hjælper dig med at bevare musklerne, når du taber dig eller trapper ud af vægttabsmedicin.",
         li=["Stræk og mobilitet, overkrop, core, mave, ben, ryg og hele kroppen", "Morgenrutine og bedre søvn",
             "Lydguider til ro og afspænding", "Træningen logges automatisk, så mentoren kan se den"]),
]
EXTRA = [
    ("glp1", "GLP-1-log: dosis og fase",
     "Tager du GLP-1-medicin, kan du logge dosisdage og fase – optrapning, stabil, nedtrapning eller stoppet. Så kan mentoren se, hvordan din appetit ændrer sig hen over ugen. Appen giver aldrig råd om medicin eller doser; planen lægger du med din læge."),
    ("overgangsalder", "Overgangsalder – hvis du slår det til",
     "Er du i overgangsalderen, slår du det til i appen. Så får søvn-loggen et felt til hedeture og nattesved, vægten et valgfrit taljemål, og du ser protein pr. måltid. Mentoren holder øje med styrketræning og viser, om hedeture hænger sammen med det, du spiser. Står den på \"Ikke relevant\", ser du intet af det."),
    ("maal", "Dit kalorie- og proteinmål",
     "Ud fra din alder, højde, vægt, aktivitet og dit mål beregner appen, hvor mange kalorier og hvor meget protein du skal have. Målet er sat, så du ikke spiser for lidt – for så taber man sig ikke. Mål: holde vægten, trappe ud af GLP-1, tabe dig eller blive stærkere."),
    ("paamindelser", "Påmindelser og vægt",
     "Få påmindelser om måltider, søvn, vejning, træning og dosis – og når der mangler noget i loggen. Vej dig, når det passer dig, og følg trenden frem for dagsudsving."),
    ("privatliv", "Dine data",
     "Du logger ind med Apple, Google eller e-mail. Dine data gemmes i EU. Vi sælger dem aldrig og bruger dem ikke til reklame."),
]
FAQ = [
    ("Hvad kan Meal Mentor AI?", "Du logger maden med et billede, logger sult, søvn, vægt, træning og eventuelt GLP-1-dosis, og en AI-mentor giver dig råd ud fra din egen dag. Appen har også 10-minutters træning og viser mønstre i dine data."),
    ("Hvordan logger jeg maden med et billede?", "Gå til Scan, og tag et billede af tallerkenen eller næringsdeklarationen. Appen foreslår kalorier og protein, og du retter mængden. Mad du har spist før, kan du vælge igen."),
    ("Skal jeg tage vægttabsmedicin for at bruge appen?", "Nej. Appen er bygget til dig, der trapper ud af vægttabsmedicin, men du kan også bruge den til at tabe dig eller bare holde styr på din dag."),
    ("Virker appen på computeren?", "Nej, Meal Mentor AI er en app til iPhone og Android."),
    ("Hvad koster det?", "Fra 29 kr./md. Prøv gratis i 7 dage første gang, derefter 49 kr. om måneden eller 349 kr. om året."),
]


def main():
    chips = "".join(f'<a href="#{s["id"]}" style="--c:var(--{s["col"]})"><i></i>{e(s["tag"])}</a>' for s in SECTIONS) + \
        "".join(f'<a href="#{i}">{e(h.split(":")[0].split(" –")[0])}</a>' for i, h, _ in EXTRA)
    rows = []
    for n, s in enumerate(SECTIONS):
        lis = "".join(f"<li>{e(x)}</li>" for x in s["li"])
        img = IMG.format(f=s["img"], load=s["load"], alt=e(s["alt"]), cap=e(s["cap"]))
        rows.append(f'<section class="fx{" flip" if n % 2 else ""}" id="{s["id"]}" style="--c:var(--{s["col"]})"><div><span class="tag"><i></i>{e(s["tag"])}</span>'
                    f'<h2>{e(s["h2"])}</h2><p>{e(s["p"])}</p><ul>{lis}</ul></div>{img}</section>')
    extra = "".join(f'<article id="{i}"><h3>{e(h)}</h3><p>{e(t)}</p></article>' for i, h, t in EXTRA)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    graph = [bs.ORG,
             {"@type": "MobileApplication", "name": "Meal Mentor AI", "operatingSystem": "iOS, Android",
              "applicationCategory": "HealthApplication", "inLanguage": "da", "url": SITE + "/", "description": DESC,
              "publisher": {"@id": SITE + "/#org"},
              "featureList": [s["h2"] for s in SECTIONS] + [h for _, h, _ in EXTRA],
              "screenshot": [f"{SITE}/img/app/{s['img']}.webp" for s in SECTIONS],
              "offers": [{"@type": "Offer", "price": "49", "priceCurrency": "DKK"},
                         {"@type": "Offer", "price": "349", "priceCurrency": "DKK"}]},
             {"@type": "WebPage", "name": TITLE, "url": URL, "inLanguage": "da-DK",
              "primaryImageOfPage": f"{SITE}/img/app/mentor.webp", "publisher": {"@id": SITE + "/#org"}},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Meal Mentor AI", "item": SITE + "/"},
                 {"@type": "ListItem", "position": 2, "name": "Funktioner", "item": URL}]}]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    html = f"""<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Meal Mentor AI"><meta property="og:locale" content="da_DK">
<meta property="og:title" content="{e(TITLE)}"><meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{SITE}/og-image.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3F4F7">
<link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="image" href="/img/app/mentor.webp" type="image/webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/sales.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="wrap">
<header class="top">
 <a class="brand" href="/"><img src="/icon-192.png" alt="" width="36" height="36">Meal Mentor AI</a>
 <nav class="nav" aria-label="Menu">{bs.NAV}<a class="btn sm" href="#pris">Prøv gratis</a></nav>
</header>
<main>
<nav class="crumbs" aria-label="Brødkrummer"><a href="/">Meal Mentor AI</a> › <a href="{PATH}">Funktioner</a></nav>
<section class="hero">
 <p class="kicker">Sådan virker appen</p>
 <h1>Alle funktioner i Meal Mentor AI</h1>
 <p class="lead">Meal Mentor AI er din mentor til mad, vægt og vaner. Du logger din dag på få sekunder – maden med et billede – og mentoren giver dig råd ud fra det, du faktisk har spist, sovet og mærket. Her er alt, hvad appen kan.</p>
 {bs.STORES}
 <p class="price">Fra 29 kr. om måneden. Prøv gratis i 7 dage.</p>
 <nav class="toc" aria-label="Funktioner">{chips}</nav>
</section>
{bs.DAY}
{''.join(rows)}
<section aria-labelledby="mere"><h2 id="mere">Og så er der også</h2><div class="more">{extra}</div></section>
<section aria-labelledby="hvem"><h2 id="hvem">Hvem er appen til?</h2><div class="others">
 <a href="/glp-1-app/"><h3>Trappe ud af vægttabsmedicin</h3><p>Hold fast i det, du har opnået, når appetitten vender tilbage.</p></a>
 <a href="/kalorie-app/"><h3>Tabe dig eller få overblik</h3><p>Tag et billede af maden, og følg din dag med en mentor.</p></a>
 <a href="/overgangsalder-app/"><h3>Holde vægten i overgangsalderen</h3><p>Mentoren tager højde for hedeture, søvn og muskler.</p></a>
</div></section>
{bs.PRICE}
<section aria-labelledby="q-h"><h2 id="q-h">Spørgsmål og svar</h2><div class="faq">{faq_html}</div></section>
<p class="safe">Meal Mentor AI giver generelle råd om mad og vaner og erstatter ikke din læge. Tal med din læge, før du ændrer eller stopper din medicin. Skærmbillederne viser eksempeldata.</p>
</main>
<footer>
 <span>© 2026 Sable &amp; Mons I/S, CVR 46888499, <a href="mailto:{bs.EMAIL}">{bs.EMAIL}</a></span>
 <nav><a href="/">Forside</a><a href="/glp-1-app/">Efter GLP-1</a><a href="/kalorie-app/">Vægttab</a><a href="/overgangsalder-app/">Overgangsalder</a><a href="/privatliv/">Privatliv</a><a href="/vilkaar/">Vilkår</a></nav>
 <span>Dine data gemmes i EU. Vi sælger dem aldrig og bruger dem ikke til reklame.</span>
</footer>
</div>
</body>
</html>
"""
    out = PUB / "funktioner" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("bygget:", PATH)


main()
