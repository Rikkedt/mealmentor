"""Bygger landingssiden for mealmentorai.com på dansk, engelsk og spansk.

Kør:  python3 landing/build_landing.py
Laver public/l/da/index.html, public/l/en/index.html og public/l/es/index.html.
src/worker.js viser dem på mealmentorai.com/, /en/ og /es/. Selve appen ligger
fortsat på mealmentor.rikkedt.workers.dev, som app-skallen (Capacitor) åbner.

Når appen er udgivet: sæt IOS_URL og ANDROID_URL herunder og kør scriptet igen.
"""
import html
import json
import pathlib

IOS_URL = ""      # fx https://apps.apple.com/dk/app/meal-mentor-ai/id0000000000
ANDROID_URL = ""  # fx https://play.google.com/store/apps/details?id=dk.sableandmons.mealmentor

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "l"

T = {
    "da": {
        "lang": "da",
        "path": "/",
        "title": "Meal Mentor AI – støtte når du trapper ud af vægttabsmedicin",
        "desc": "Meal Mentor AI hjælper dig med mad og vaner, når du trapper ud af vægttabsmedicin. Log maden med et billede og få råd ud fra din egen dag.",
        "kicker": "Til dig, der trapper ud af vægttabsmedicin",
        "h1": "Hold fast i det, du har opnået.",
        "lead": "Når du trapper ud af GLP-1, vender appetitten tilbage. Meal Mentor AI hjælper dig med mad og vaner hver dag – ud fra det, du faktisk har spist, sovet og mærket.",
        "price": "Fra 29 kr./md. · Prøv gratis i 7 dage",
        "soon": "Kommer snart",
        "ios_small": "Hent i", "android_small": "Hent på",
        "phone_hello": "God morgen, Anne",
        "phone_mentor": "Meal Mentor AI",
        "phone_msg": "Det er dag 5 efter din dosis, og du blev sulten kl. 15 i går. Spis 30 g protein til frokost, så holder du bedre til aftensmaden.",
        "phone_meals": "Dagens måltider",
        "phone_m1": "Havregrød med skyr", "phone_m2": "Rugbrød med æg",
        "phone_kcal": "kcal", "phone_fat": "Fedt",
        "feat_h": "Det får du",
        "feats": [
            ("🍽️", "Støtte, mens du trapper ud", "Se hvordan appetit og vægt ændrer sig hen over ugen, og få hjælp, når sulten kommer tilbage."),
            ("📸", "Log maden med et billede", "Tag et billede af tallerkenen eller deklarationen, så foreslår appen kalorier og protein. Du retter bare mængden."),
            ("💬", "En mentor, der kender din dag", "Spørg om aftensmad, sult eller hvornår du skal spise. Svarene bygger på dine egne tal."),
            ("📈", "Se mønstrene", "Hvad sker der typisk, før vægten stiger? Analyserne bliver mere præcise, jo længere du logger."),
            ("⏱️", "Træning på 10 minutter", "Korte programmer med styrke og bevægelse, som du kan tage hjemme."),
        ],
        "oa": "Er du i overgangsalderen? Slå det til i appen, så tager mentoren også højde for hedeture, søvn og cyklus.",
        "price_h": "Ét abonnement med det hele",
        "plans": [("Månedlig", "49 kr.", "/md.", "Betal måned for måned"),
                  ("Årlig", "349 kr.", "/år", "Svarer til 29 kr./md. – spar 40 %")],
        "price_list": ["7 dage gratis, første gang", "AI-scanning af alle dine måltider", "Mentor med madforslag og påmindelser", "Alle træningsprogrammer og lydguider", "Opsig når som helst"],
        "safe": "Meal Mentor AI giver generelle råd om mad og vaner og erstatter ikke din læge. Tal med din læge, før du ændrer eller stopper din medicin.",
        "privacy": "Privatliv", "privacy_href": "/privatliv/",
        "terms": "Vilkår", "terms_href": "/vilkaar/",
        "data": "Dine data gemmes i EU. Vi sælger dem aldrig og bruger dem ikke til reklame.",
        "og_image": "/og-image.png",
        "oa_link": ("/overgangsalder-app/", "Se hvordan"),
        "also": ("Vil du bare tabe dig eller holde styr på din dag? Appen virker også uden medicin.", "/kalorie-app/", "Se hvordan"),
        "guides_h": "Hvad vil du bruge den til?",
        "guides": [
            ("/glp-1-app/", "Trappe ud af vægttabsmedicin", "Hold fast i det, du har opnået, når appetitten vender tilbage."),
            ("/kalorie-app/", "Tabe mig eller få overblik", "Tag et billede af maden, og følg din dag med en mentor."),
            ("/overgangsalder-app/", "Holde vægten i overgangsalderen", "Mentoren tager højde for hedeture, søvn og muskler."),
        ],
        "faq_h": "Spørgsmål og svar",
        "faq": [
            ("Hvem er Meal Mentor AI til?", "Først og fremmest til dig, der trapper ud af vægttabsmedicin (GLP-1) og vil holde fast i det, du har opnået. Men du kan også bare bruge den til at tabe dig eller holde styr på din dag – mad, søvn, træning og sult. Er du i overgangsalderen, kan du slå det til, så tager mentoren også højde for det."),
            ("Kan jeg bruge appen uden vægttabsmedicin?", "Ja. Du kan bruge Meal Mentor AI til at tabe dig, holde vægten eller bare få overblik over din dag. Medicin-delen er noget, du selv vælger at bruge."),
            ("Hjælper appen med selve medicinen?", "Nej. Meal Mentor AI giver generelle råd om mad og vaner og aldrig om medicin eller doser. Planen for din medicin lægger du med din læge."),
            ("Hvor præcis er det at logge maden med et billede?", "Tallene er estimater og kan afvige 20–30 %. Du retter bare mængden, og mad du har logget før, kan du vælge igen."),
            ("Hvad koster det?", "Fra 29 kr./md. Du kan prøve gratis i 7 dage første gang. Derefter 49 kr. om måneden eller 349 kr. om året."),
            ("Kan jeg bruge den på computeren?", "Nej, Meal Mentor AI er en app til iPhone og Android."),
        ],
    },
    "en": {
        "lang": "en",
        "path": "/en/",
        "title": "Meal Mentor AI – support while you taper off weight-loss medication",
        "desc": "Meal Mentor AI helps with food and habits while you taper off weight-loss medication. Log meals with a photo and get advice based on your own day.",
        "kicker": "For anyone tapering off weight-loss medication",
        "h1": "Keep the progress you have made.",
        "lead": "When you taper off GLP-1, your appetite comes back. Meal Mentor AI helps with food and habits every day – based on what you actually ate, how you slept and how you feel.",
        "price": "Try it free for 7 days",
        "soon": "Coming soon",
        "ios_small": "Download on the", "android_small": "Get it on",
        "phone_hello": "Good morning, Anne",
        "phone_mentor": "Meal Mentor AI",
        "phone_msg": "It is day 5 after your dose, and you got hungry at 3 pm yesterday. Have 30 g of protein at lunch to stay full until dinner.",
        "phone_meals": "Today's meals",
        "phone_m1": "Porridge with skyr", "phone_m2": "Rye bread with egg",
        "phone_kcal": "kcal", "phone_fat": "Fat",
        "feat_h": "What you get",
        "feats": [
            ("🍽️", "Support while you taper off", "See how your appetite and weight change through the week, and get help when hunger comes back."),
            ("📸", "Log food with a photo", "Snap your plate or the nutrition label, and the app suggests calories and protein. You just adjust the amount."),
            ("💬", "A mentor who knows your day", "Ask about dinner, hunger or when to eat. The answers are based on your own numbers."),
            ("📈", "See the patterns", "What usually happens before your weight goes up? The analyses get more precise the longer you log."),
            ("⏱️", "10-minute workouts", "Short strength and movement routines you can do at home."),
        ],
        "oa": "In menopause? Turn it on in the app, and the mentor also takes hot flushes, sleep and your cycle into account.",
        "price_h": "One subscription with everything",
        "plans": [],
        "price_list": ["Pay monthly or yearly – yearly is the best price", "7 days free, the first time", "AI scanning of all your meals", "Mentor with meal ideas and reminders", "All training programmes and audio guides", "Cancel any time"],
        "safe": "Meal Mentor AI gives general advice about food and habits and does not replace your doctor. Talk to your doctor before changing or stopping your medication.",
        "privacy": "Privacy", "privacy_href": "/en/privacy/",
        "terms": "Terms", "terms_href": "/en/terms/",
        "data": "Your data is stored in the EU. We never sell it or use it for ads.",
    },
    "es": {
        "lang": "es",
        "path": "/es/",
        "title": "Meal Mentor AI – apoyo mientras dejas la medicación para adelgazar",
        "desc": "Meal Mentor AI te ayuda con la comida y los hábitos mientras dejas la medicación para adelgazar. Registra la comida con una foto y recibe consejos según tu propio día.",
        "kicker": "Para quien está dejando la medicación para adelgazar",
        "h1": "Mantén lo que has logrado.",
        "lead": "Cuando dejas el GLP-1, el apetito vuelve. Meal Mentor AI te ayuda con la comida y los hábitos cada día, según lo que realmente has comido, cómo has dormido y cómo te sientes.",
        "price": "Pruébalo gratis 7 días",
        "soon": "Próximamente",
        "ios_small": "Descárgalo en", "android_small": "Disponible en",
        "phone_hello": "Buenos días, Ana",
        "phone_mentor": "Meal Mentor AI",
        "phone_msg": "Es el día 5 después de tu dosis y ayer tuviste hambre a las 15 h. Toma 30 g de proteína en la comida para aguantar hasta la cena.",
        "phone_meals": "Comidas de hoy",
        "phone_m1": "Avena con skyr", "phone_m2": "Pan de centeno con huevo",
        "phone_kcal": "kcal", "phone_fat": "Grasa",
        "feat_h": "Lo que obtienes",
        "feats": [
            ("🍽️", "Apoyo mientras dejas la medicación", "Mira cómo cambian tu apetito y tu peso a lo largo de la semana, y recibe ayuda cuando vuelve el hambre."),
            ("📸", "Registra la comida con una foto", "Haz una foto del plato o de la tabla nutricional y la app sugiere calorías y proteína. Solo ajustas la cantidad."),
            ("💬", "Un mentor que conoce tu día", "Pregunta por la cena, el hambre o cuándo comer. Las respuestas se basan en tus propios datos."),
            ("📈", "Descubre tus patrones", "¿Qué suele pasar antes de que suba tu peso? Los análisis son más precisos cuanto más registras."),
            ("⏱️", "Entrenamientos de 10 minutos", "Programas cortos de fuerza y movimiento para hacer en casa."),
        ],
        "oa": "¿Estás en la menopausia? Actívalo en la app y el mentor también tendrá en cuenta los sofocos, el sueño y tu ciclo.",
        "price_h": "Una suscripción con todo",
        "plans": [],
        "price_list": ["Paga al mes o al año: al año sale más barato", "7 días gratis, la primera vez", "Escaneo con IA de todas tus comidas", "Mentor con ideas de comidas y recordatorios", "Todos los entrenamientos y audioguías", "Cancela cuando quieras"],
        "safe": "Meal Mentor AI da consejos generales sobre alimentación y hábitos y no sustituye a tu médico. Habla con tu médico antes de cambiar o dejar tu medicación.",
        "privacy": "Privacidad", "privacy_href": "/es/privacidad/",
        "terms": "Términos", "terms_href": "/es/terminos/",
        "data": "Tus datos se guardan en la UE. Nunca los vendemos ni los usamos para publicidad.",
    },
}

APPLE_SVG = '<svg viewBox="0 0 384 512" aria-hidden="true"><path fill="currentColor" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3.6 2.3c-.2.2-.3.6-.3 1v17.4c0 .4.1.8.3 1l9.7-9.7-9.7-9.7zm10.8 10.8 2.8 2.8-11.4 6.5 8.6-9.3zm3.9-3.9 3 1.7c.9.5.9 1.3 0 1.8l-3 1.7-3.1-3.1 3.1-3.1zM5.8 1.6l11.4 6.5-2.8 2.8-8.6-9.3z"/></svg>'

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#F1F1F4,#16181C);--g1:light-dark(#FAFAFB,#1C1E23);--g2:light-dark(#E2E3E8,#121317);
--ink:light-dark(#111111,#F2F3F5);--mute:light-dark(#6B6E76,#9BA1AB);--line:light-dark(#E4E5EA,#30333B);--card:light-dark(#FFFFFF,#22252B);
--soft:light-dark(#F1F1F4,#2A2D34);--tomato:#E8735A;--prot:#8E6CF0;--fat:#E0A526;--carb:#5B7CFA;--acc:light-dark(#111111,#F2F3F5);
--sh:0 10px 40px light-dark(rgba(17,17,17,.08),rgba(0,0,0,.4))}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
html{min-height:100%;background:var(--bg) linear-gradient(180deg,var(--g1) 0%,var(--g2) 100%)}
body{margin:0;font-family:'Inter Tight',system-ui,sans-serif;color:var(--ink);letter-spacing:-.1px;line-height:1.5}
a{color:inherit}
.wrap{width:min(1080px,100% - 40px);margin:0 auto}
header.top{display:flex;align-items:center;justify-content:space-between;padding:18px 0}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:18px;text-decoration:none}
.brand img{width:36px;height:36px;border-radius:10px}
.langs{display:flex;gap:4px;font-size:14px;font-weight:600}
.langs a{padding:6px 10px;border-radius:999px;text-decoration:none;color:var(--mute)}
.langs a[aria-current]{background:var(--card);color:var(--ink);box-shadow:var(--sh)}
.hero{display:grid;gap:40px;align-items:center;padding:28px 0 56px}
@media(min-width:880px){.hero{grid-template-columns:1.1fr .9fr;padding:56px 0 80px}}
.kicker{display:inline-block;font-weight:700;font-size:14px;padding:7px 14px;border-radius:999px;background:var(--card);box-shadow:var(--sh)}
h1{font-size:clamp(40px,7vw,68px);line-height:1.02;font-weight:800;letter-spacing:-2px;margin:18px 0 16px;text-wrap:balance}
.lead{font-size:clamp(17px,2.2vw,20px);color:var(--mute);max-width:34em;margin:0 0 28px}
.stores{display:flex;flex-wrap:wrap;gap:12px}
.store{display:inline-flex;align-items:center;gap:12px;min-height:58px;padding:0 20px 0 16px;border-radius:16px;background:var(--acc);color:light-dark(#fff,#111);text-decoration:none;font-weight:800;font-size:19px;line-height:1.1;transition:transform .15s ease}
.store:hover{transform:translateY(-2px)}
.store svg{width:26px;height:26px;flex:none}
.store small{display:block;font-size:11px;font-weight:500;opacity:.75}
.store.soon{background:var(--card);color:var(--ink);box-shadow:var(--sh);cursor:default}
.store.soon:hover{transform:none}
.store.soon small{color:var(--tomato);opacity:1;font-weight:700}
.price{margin:16px 0 0;font-size:15px;font-weight:600;color:var(--mute)}
.phone{justify-self:center;width:min(330px,100%);border-radius:44px;padding:12px;background:light-dark(#111,#000);box-shadow:0 30px 80px light-dark(rgba(17,17,17,.25),rgba(0,0,0,.6))}
.screen{border-radius:34px;padding:22px 16px 18px;background:var(--bg) linear-gradient(180deg,var(--g1),var(--g2));min-height:560px}
.screen .hi{font-size:24px;font-weight:800;margin:14px 4px 16px;letter-spacing:-.6px}
.card{background:var(--card);border-radius:22px;padding:16px;box-shadow:var(--sh);margin-bottom:12px}
.mentor b{display:flex;align-items:center;gap:8px;font-size:14px}
.mentor b i{width:22px;height:22px;border-radius:7px;background:var(--acc)}
.mentor p{margin:8px 0 0;font-size:14px;line-height:1.45}
.rings{display:flex;justify-content:space-between;gap:8px}
.ring{flex:1;text-align:center;font-size:11px;color:var(--mute);font-weight:600}
.ring span{display:grid;place-items:center;width:58px;height:58px;margin:0 auto 6px;border-radius:50%;font-size:13px;font-weight:800;color:var(--ink);background:conic-gradient(var(--c) calc(var(--p)*1%),var(--soft) 0);position:relative}
.ring span::before{content:"";position:absolute;inset:6px;border-radius:50%;background:var(--card)}
.ring span em{position:relative;font-style:normal}
.meal{display:flex;justify-content:space-between;font-size:14px;padding:8px 0;border-top:1px solid var(--line)}
.meal:first-of-type{border-top:0}
.meal span{color:var(--mute)}
.mh{font-size:13px;font-weight:700;color:var(--mute);margin:0 0 4px}
section.feats{padding:24px 0 40px}
h2{font-size:clamp(30px,4.5vw,44px);font-weight:800;letter-spacing:-1.2px;margin:0 0 24px;line-height:1.08}
.grid{display:grid;gap:14px}
@media(min-width:720px){.grid{grid-template-columns:repeat(2,1fr)}}
@media(min-width:1000px){.grid{grid-template-columns:repeat(3,1fr)}}
.feat{background:var(--card);border-radius:24px;padding:24px;box-shadow:var(--sh)}
.feat .ic{font-size:28px}
.feat h3{font-size:19px;margin:10px 0 6px;letter-spacing:-.3px}
.feat p{margin:0;color:var(--mute);font-size:15px}
.feat.first{background:var(--acc);color:light-dark(#fff,#111)}
.feat.first p{color:light-dark(rgba(255,255,255,.75),rgba(17,17,17,.7))}
.oa{margin:18px 0 0;font-size:15px;color:var(--mute)}
section.pricing{padding:24px 0 56px}
.pcard{background:var(--card);border-radius:28px;padding:clamp(18px,5vw,32px);box-shadow:var(--sh);max-width:520px}
.plans{display:grid;gap:10px;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.plan{border:2px solid var(--line);border-radius:20px;padding:14px;min-width:0}
.plan b{font-size:15px}
.plan span{display:block;font-size:13px;color:var(--mute);margin-top:2px}
.plan.best{border-color:var(--acc)}
.pcard .plan .big{font-size:clamp(24px,7.5vw,32px);letter-spacing:-1px;margin-top:4px;white-space:nowrap}
@media(max-width:380px){.plans{grid-template-columns:1fr}}
.pcard .big{font-size:54px;font-weight:800;letter-spacing:-2px}
.pcard .big small{font-size:16px;color:var(--mute);font-weight:600;letter-spacing:0}
.pcard ul{list-style:none;padding:0;margin:16px 0 24px;display:grid;gap:10px;font-size:16px}
.pcard li::before{content:"✓";display:inline-grid;place-items:center;width:22px;height:22px;margin-right:10px;border-radius:50%;background:var(--soft);font-size:12px;font-weight:800}
.safe{font-size:14px;color:var(--mute);border-left:3px solid var(--tomato);padding:4px 0 4px 14px;max-width:46em;margin:0 0 40px}
footer{padding:28px 0 40px;border-top:1px solid var(--line);font-size:14px;color:var(--mute);display:flex;flex-wrap:wrap;gap:8px 18px;justify-content:space-between}
footer nav{display:flex;gap:16px;flex-wrap:wrap}
a:focus-visible,.store:focus-visible{outline:3px solid var(--tomato);outline-offset:3px;border-radius:12px}
"""


def store_button(url, svg, small, name, soon):
    if url:
        return (f'<a class="store" href="{html.escape(url)}" rel="noopener">{svg}'
                f'<span><small>{html.escape(small)}</small>{name}</span></a>')
    return (f'<span class="store soon" aria-disabled="true">{svg}'
            f'<span><small>{html.escape(soon)}</small>{name}</span></span>')


def page(code):
    t = T[code]
    e = html.escape
    langs = "".join(
        f'<a href="{T[c]["path"]}" hreflang="{c}"{" aria-current=page" if c == code else ""}>{c.upper()}</a>'
        for c in ("da", "en", "es"))
    alternates = "".join(
        f'<link rel="alternate" hreflang="{c}" href="https://mealmentorai.com{T[c]["path"]}">' for c in ("da", "en", "es"))
    stores = (store_button(IOS_URL, APPLE_SVG, t["ios_small"], "App Store", t["soon"])
              + store_button(ANDROID_URL, PLAY_SVG, t["android_small"], "Google Play", t["soon"]))
    feats = "".join(
        f'<article class="feat{" first" if i == 0 else ""}"><div class="ic" aria-hidden="true">{ic}</div>'
        f'<h3>{e(h)}</h3><p>{e(p)}</p></article>'
        for i, (ic, h, p) in enumerate(t["feats"]))
    plist = "".join(f"<li>{e(x)}</li>" for x in t["price_list"])
    big = "".join(
        f'<div class="plan{" best" if i == len(t["plans"]) - 1 else ""}"><b>{e(n)}</b>'
        f'<div class="big">{e(pr)}<small>{e(per)}</small></div><span>{e(note)}</span></div>'
        for i, (n, pr, per, note) in enumerate(t["plans"]))
    big = f'<div class="plans">{big}</div>' if big else ""
    graph = [
        {"@type": "Organization", "@id": "https://mealmentorai.com/#org", "name": "Sable & Mons I/S",
         "url": "https://mealmentorai.com/", "email": "info@mealmentorai.com", "taxID": "46888499"},
        {"@type": "WebSite", "url": "https://mealmentorai.com" + t["path"], "name": "Meal Mentor AI",
         "inLanguage": t["lang"], "publisher": {"@id": "https://mealmentorai.com/#org"}},
        {"@type": "MobileApplication", "name": "Meal Mentor AI", "operatingSystem": "iOS, Android",
         "applicationCategory": "HealthApplication", "inLanguage": t["lang"], "description": t["desc"],
         "publisher": {"@id": "https://mealmentorai.com/#org"},
         "offers": [{"@type": "Offer", "price": "49", "priceCurrency": "DKK"},
                    {"@type": "Offer", "price": "349", "priceCurrency": "DKK"}]},
    ]
    if t.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    oa_link = (f' <a href="{t["oa_link"][0]}">{e(t["oa_link"][1])}</a>' if t.get("oa_link") else "")
    also_p = (f'<p class="oa">{e(t["also"][0])} <a href="{t["also"][1]}">{e(t["also"][2])}</a></p>' if t.get("also") else "")
    guides = ""
    if t.get("guides"):
        cards = "".join(f'<a class="feat" href="{u}" style="text-decoration:none"><h3>{e(h)}</h3><p>{e(d)}</p></a>'
                        for u, h, d in t["guides"])
        guides = (f'<section class="feats" aria-labelledby="g-h"><h2 id="g-h">{e(t["guides_h"])}</h2>'
                  f'<div class="grid">{cards}</div><p class="oa"><a href="/funktioner/">Se alle funktioner i appen →</a></p></section>')
    faq = ""
    if t.get("faq"):
        qs = "".join(f'<details class="feat" style="margin-bottom:10px"><summary style="cursor:pointer;font-weight:700">{e(q)}</summary>'
                     f'<p style="margin-top:10px">{e(a)}</p></details>' for q, a in t["faq"])
        faq = f'<section class="feats" aria-labelledby="f-h"><h2 id="f-h">{e(t["faq_h"])}</h2>{qs}</section>'
    flinks = "".join(f'<a href="{u}">{e(h)}</a>' for u, h, d in t.get("guides", []))
    if t.get("guides"): flinks = '<a href="/funktioner/">Funktioner</a>' + flinks
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="https://mealmentorai.com{t['path']}">
{alternates}
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Meal Mentor AI">
<meta property="og:url" content="https://mealmentorai.com{t['path']}">
<meta property="og:image" content="https://mealmentorai.com{t.get('og_image', '/icon-512.png')}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{schema}</script>
<meta name="theme-color" content="#F1F1F4">
<link rel="icon" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script>/* Login-links med token i adressen hører til appen */
if(/access_token=|error_description=/.test(location.hash))location.replace('https://mealmentor.rikkedt.workers.dev'+location.pathname+location.hash);</script>
</head>
<body>
<div class="wrap">
<header class="top">
  <a class="brand" href="{t['path']}"><img src="/icon-192.png" alt="" width="36" height="36">Meal Mentor AI</a>
  <nav class="langs" aria-label="Sprog · Language">{langs}</nav>
</header>

<main>
<section class="hero">
  <div>
    <span class="kicker">{e(t['kicker'])}</span>
    <h1>{e(t['h1'])}</h1>
    <p class="lead">{e(t['lead'])}</p>
    <div class="stores">{stores}</div>
    <p class="price">{e(t['price'])}</p>
  </div>
  <div class="phone" aria-hidden="true">
    <div class="screen">
      <div class="hi">{e(t['phone_hello'])}</div>
      <div class="card mentor"><b><i></i>{e(t['phone_mentor'])}</b><p>{e(t['phone_msg'])}</p></div>
      <div class="card rings">
        <div class="ring"><span style="--c:var(--tomato);--p:62"><em>730</em></span>{e(t['phone_kcal'])}</div>
        <div class="ring"><span style="--c:var(--prot);--p:70"><em>63 g</em></span>Protein</div>
        <div class="ring"><span style="--c:var(--fat);--p:48"><em>38 g</em></span>{e(t['phone_fat'])}</div>
      </div>
      <div class="card">
        <p class="mh">{e(t['phone_meals'])}</p>
        <div class="meal">{e(t['phone_m1'])}<span>420 kcal</span></div>
        <div class="meal">{e(t['phone_m2'])}<span>310 kcal</span></div>
      </div>
    </div>
  </div>
</section>

<section class="feats" aria-labelledby="feat-h">
  <h2 id="feat-h">{e(t['feat_h'])}</h2>
  <div class="grid">{feats}</div>
  <p class="oa">{e(t['oa'])}{oa_link}</p>
  {also_p}
</section>

<section class="pricing" aria-labelledby="price-h">
  <h2 id="price-h">{e(t['price_h'])}</h2>
  <div class="pcard">
    {big}
    <ul>{plist}</ul>
    <div class="stores">{stores}</div>
  </div>
</section>

{guides}
{faq}
<p class="safe">{e(t['safe'])}</p>
</main>

<footer>
  <span>© 2026 Sable &amp; Mons I/S · CVR 46888499 · <a href="mailto:info@mealmentorai.com">info@mealmentorai.com</a></span>
  <nav>{flinks}<a href="{t['privacy_href']}">{e(t['privacy'])}</a><a href="{t['terms_href']}">{e(t['terms'])}</a></nav>
  <span>{e(t['data'])}</span>
</footer>
</div>
</body>
</html>
"""


for code in T:
    d = OUT / code
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page(code))
    print("bygget", d / "index.html")
