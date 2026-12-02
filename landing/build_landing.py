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
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

IOS_URL = ""      # fx https://apps.apple.com/dk/app/meal-mentor-ai/id0000000000
ANDROID_URL = "https://play.google.com/store/apps/details?id=dk.sableandmons.mealmentor"  # fx https://play.google.com/store/apps/details?id=dk.sableandmons.mealmentor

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
        "price": "Fra 29 kr. om måneden. Prøv gratis i 7 dage.",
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

# Forsidens udseende ligger i public/landing.css. Salgssiderne og /funktioner/ bruger public/sales.css.


def store_button(url, svg, small, name, soon):
    if url:
        return (f'<a class="store" href="{html.escape(url)}" rel="noopener">{svg}'
                f'<span><small>{html.escape(small)}</small>{name}</span></a>')
    return (f'<span class="store soon" aria-disabled="true">{svg}'
            f'<span><small>{html.escape(soon)}</small>{name}</span></span>')


EXTRA = {  # ekstra tekster til det nye design
    "da": dict(alt="Meal Mentor AI's forside med kalorier og protein tilbage i dag og forslag til næste måltid", img="/img/app/mentor.webp",
               price_sub="Prøv alt gratis i 7 dage første gang. Derefter betaler du måned for måned eller for et år ad gangen, og du kan opsige når som helst.",
               nav=[("/glp-1-app/", "Efter GLP-1"), ("/kalorie-app/", "Vægttab"), ("/overgangsalder-app/", "Overgangsalder"), ("/funktioner/", "Funktioner")],
               cta="Prøv gratis", more="Se alle funktioner i appen", lang_label="Sprog"),
    "en": dict(alt="Meal Mentor AI home screen with calories and protein left today and a suggestion for the next meal", img="/img/app/mentor-en.webp",
               price_sub="Try everything free for 7 days the first time. Then pay monthly or yearly, and cancel any time.",
               nav=[], cta="Try it free", more="", lang_label="Language"),
    "es": dict(alt="Pantalla de inicio de Meal Mentor AI con las calorías y la proteína restantes y una sugerencia para la próxima comida", img="/img/app/mentor-es.webp",
               price_sub="Pruébalo todo gratis durante 7 días la primera vez. Después pagas al mes o al año, y puedes cancelar cuando quieras.",
               nav=[], cta="Pruébalo gratis", more="", lang_label="Idioma"),
}


import math

NEW = {
    "da": dict(
        legend=[("kcal", "Måltider"), ("prot", "Sult"), ("fat", "Træning"), ("sleep", "Søvn")],
        ev=[("Havregrød", "07:30"), ("Sulten", "15:00"), ("Styrke", "17:00"), ("Søvn", "22:45")],
        day_h="Mentoren læser din dag",
        day_intro="Du logger mad, sult, træning og søvn. Mentoren ser, hvordan det hænger sammen, og siger det kort.",
        moments=[
            ("07:30", "kcal", "Havregrød med skyr, 330 kcal", "God start. Lidt mere protein til frokost holder sulten væk i eftermiddag."),
            ("15:00", "prot", "Du trykker ”Sulten”", "Du blev også sulten kl. 15 i går. Spis 30 g protein til frokost i morgen, så holder du bedre til aftensmaden."),
            ("22:45", "sleep", "Søvn, 7 t 50 m", "Efter nætter med under 7 timers søvn har du været mere sulten dagen efter. Godt at du går tidligt i seng."),
        ],
        mentor="Mentoren",
        uses_h="Hvad vil du bruge den til?",
    ),
    "en": dict(
        legend=[("kcal", "Meals"), ("prot", "Hunger"), ("fat", "Training"), ("sleep", "Sleep")],
        ev=[("Porridge", "7:30"), ("Hungry", "15:00"), ("Strength", "17:00"), ("Sleep", "22:45")],
        day_h="The mentor reads your day",
        day_intro="You log food, hunger, training and sleep. The mentor sees how they connect and tells you in a sentence or two.",
        moments=[
            ("7:30", "kcal", "Porridge with skyr, 330 kcal", "Good start. A little more protein at lunch keeps hunger away this afternoon."),
            ("15:00", "prot", "You tap “Hungry”", "You also got hungry at 3 pm yesterday. Have 30 g of protein at lunch tomorrow to stay full until dinner."),
            ("22:45", "sleep", "Sleep, 7 h 50 m", "After nights with less than 7 hours of sleep, you have been hungrier the next day. Good call going to bed early."),
        ],
        mentor="Mentor",
        uses_h="",
    ),
    "es": dict(
        legend=[("kcal", "Comidas"), ("prot", "Hambre"), ("fat", "Entreno"), ("sleep", "Sueño")],
        ev=[("Avena", "7:30"), ("Hambre", "15:00"), ("Fuerza", "17:00"), ("Sueño", "22:45")],
        day_h="El mentor lee tu día",
        day_intro="Registras comida, hambre, entreno y sueño. El mentor ve cómo se relacionan y te lo dice en pocas palabras.",
        moments=[
            ("7:30", "kcal", "Avena con skyr, 330 kcal", "Buen comienzo. Un poco más de proteína en la comida mantiene el hambre a raya por la tarde."),
            ("15:00", "prot", "Pulsas “Hambre”", "Ayer también tuviste hambre a las 15 h. Toma 30 g de proteína en la comida de mañana para aguantar hasta la cena."),
            ("22:45", "sleep", "Sueño, 7 h 50 min", "Después de noches con menos de 7 horas de sueño has tenido más hambre al día siguiente. Bien hecho acostarte temprano."),
        ],
        mentor="Mentor",
        uses_h="",
    ),
}
FEAT_C = ["prot", "kcal", "prot", "fat", "fat"]
COL = {"kcal": "#E8603F", "prot": "#7B57F0", "fat": "#E9A30F", "sleep": "#252A36"}


def dial_svg(code):
    n = NEW[code]
    C, R = 300, 262
    def pt(h, r=R):
        a = math.radians(h / 24 * 360 - 90)
        return C + r * math.cos(a), C + r * math.sin(a)
    def arc(h1, h2, col, d):
        x1, y1 = pt(h1); x2, y2 = pt(h2)
        span = (h2 - h1) % 24
        large = 1 if span > 12 else 0
        return (f'<path class="arc seq" style="--d:{d}s" stroke="{col}" '
                f'd="M{x1:.1f},{y1:.1f} A{R},{R} 0 {large} 1 {x2:.1f},{y2:.1f}"/>')
    ticks = ""
    for h in range(24):
        x1, y1 = pt(h, R - 28); x2, y2 = pt(h, R - (40 if h % 6 == 0 else 34))
        ticks += f'<line class="tick{" q" if h % 6 == 0 else ""}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    labs = ""
    for h, t in ((0, "24"), (6, "06"), (12, "12"), (18, "18")):
        x, y = pt(h, R - 60)
        labs += f'<text class="hl" x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle">{t}</text>'
    # søvn 22:45 → 06:45, træning 17:00–17:40
    body = arc(22.75, 6.75, COL["sleep"], 0.15) + arc(17.0, 17.66, COL["fat"], 0.9)
    dots = ""
    for h, col, d in ((7.5, COL["kcal"], .35), (12.25, COL["kcal"], .55), (18.75, COL["kcal"], 1.0)):
        x, y = pt(h)
        dots += f'<circle class="seq" style="--d:{d}s" cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{col}" stroke="#fff" stroke-width="4"/>'
    x, y = pt(15.0)
    dots += (f'<g class="seq" style="--d:.75s"><circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="{COL["prot"]}" opacity=".18"/>'
             f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{COL["prot"]}" stroke="#fff" stroke-width="4"/></g>')
    # etiketter uden for ringen
    lab = ""
    for (name, t), h in zip(n["ev"], (7.5, 15.0, 17.33, 22.75)):
        x, y = pt(h, R + 34)
        anchor = "start" if h < 12 else "end"
        lab += (f'<g class="ev seq" style="--d:{1.1 + h / 40:.2f}s"><text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="{anchor}">{name}'
                f' <tspan class="t">{t}</tspan></text></g>')
    return (f'<svg viewBox="0 0 600 600" aria-hidden="true"><circle class="track" cx="{C}" cy="{C}" r="{R}"/>'
            f'{ticks}{labs}{body}{dots}{lab}</svg>')


def page(code):
    t, x, n = T[code], EXTRA[code], NEW[code]
    e = html.escape
    langs = "".join(
        f'<a href="{T[c]["path"]}" hreflang="{c}"{" aria-current=page" if c == code else ""}>{c.upper()}</a>'
        for c in ("da", "en", "es"))
    alternates = "".join(
        f'<link rel="alternate" hreflang="{c}" href="https://mealmentorai.com{T[c]["path"]}">' for c in ("da", "en", "es"))
    alternates += '<link rel="alternate" hreflang="x-default" href="https://mealmentorai.com/">'
    stores = ('<div class="stores">' + store_button(IOS_URL, APPLE_SVG, t["ios_small"], "App Store", t["soon"])
              + store_button(ANDROID_URL, PLAY_SVG, t["android_small"], "Google Play", t["soon"]) + '</div>')
    legend = "".join(f'<span><i style="background:{COL[k]}"></i>{e(v)}</span>' for k, v in n["legend"])
    moments = "".join(
        f'<li style="--c:{COL[c]}"><time>{e(tm)}</time><p class="what">{e(w)}</p>'
        f'<blockquote><b>{e(n["mentor"])}</b>{e(q)}</blockquote></li>' for tm, c, w, q in n["moments"])
    feats = "".join(f'<div><dt><i style="--c:{COL[FEAT_C[i]]}"></i>{e(h)}</dt><dd>{e(p)}</dd></div>'
                    for i, (_, h, p) in enumerate(t["feats"]))
    more = f'<p>{e(t["oa"])}' + (f' <a href="{t["oa_link"][0]}">{e(t["oa_link"][1])}</a>' if t.get("oa_link") else "") + '</p>'
    if t.get("also"):
        more += f'<p>{e(t["also"][0])} <a href="{t["also"][1]}">{e(t["also"][2])}</a></p>'
    plans = "".join(
        f'<div class="plan{" best" if i == len(t["plans"]) - 1 else ""}"><b>{e(nm)}</b>'
        f'<div class="amt">{e(pr)}<small> {e(per)}</small></div><span>{e(note)}</span></div>'
        for i, (nm, pr, per, note) in enumerate(t["plans"]))
    plans = f'<div class="plans">{plans}</div>' if plans else ""
    plist = "".join(f"<li>{e(i)}</li>" for i in t["price_list"])
    graph = [
        {"@type": "Organization", "@id": "https://mealmentorai.com/#org", "name": "Sable & Mons I/S",
         "url": "https://mealmentorai.com/", "email": "info@mealmentorai.com", "taxID": "46888499"},
        {"@type": "WebSite", "url": "https://mealmentorai.com" + t["path"], "name": "Meal Mentor AI",
         "inLanguage": t["lang"], "publisher": {"@id": "https://mealmentorai.com/#org"}},
        {"@type": "MobileApplication", "name": "Meal Mentor AI", "operatingSystem": "iOS, Android",
         "applicationCategory": "HealthApplication", "inLanguage": t["lang"], "description": t["desc"],
         "screenshot": "https://mealmentorai.com" + x["img"], "publisher": {"@id": "https://mealmentorai.com/#org"},
         "offers": [{"@type": "Offer", "price": "49", "priceCurrency": "DKK"},
                    {"@type": "Offer", "price": "349", "priceCurrency": "DKK"}]},
    ]
    if t.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]})
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    uses = ""
    if t.get("guides"):
        rows = "".join(f'<li><a href="{u}"><h3>{e(h)}</h3><p>{e(d)}</p></a></li>' for u, h, d in t["guides"])
        uses = (f'<section class="sec wrap" aria-labelledby="g-h"><h2 id="g-h">{e(t["guides_h"])}</h2><ul class="uses">{rows}</ul>'
                f'<p class="after"><a href="/funktioner/">{e(x["more"])}</a></p></section>')
    faq = ""
    if t.get("faq"):
        qs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
        faq = f'<section class="sec wrap" aria-labelledby="q-h" style="padding-top:0"><h2 id="q-h">{e(t["faq_h"])}</h2><div class="faq">{qs}</div></section>'
    nav = "".join(f'<a class="hide-sm" href="{u}">{e(nm)}</a>' for u, nm in x["nav"])
    flinks = ('<a href="/funktioner/">Funktioner</a>' + "".join(f'<a href="{u}">{e(nm)}</a>' for u, nm in x["nav"][:3])) if x["nav"] else ""
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="https://mealmentorai.com{t['path']}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Meal Mentor AI">
<meta property="og:url" content="https://mealmentorai.com{t['path']}">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://mealmentorai.com{t.get('og_image', '/icon-512.png')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F2F3F6">
<link rel="icon" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="image" href="{x['img']}" type="image/webp">
<link rel="preload" as="font" href="/fonts/schibsted-grotesk-latin-wght-normal.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/landing.css?v=1">
<script type="application/ld+json">{schema}</script>
<script>/* Login-links med token i adressen hører til appen */
if(/access_token=|error_description=/.test(location.hash))location.replace('https://mealmentor.rikkedt.workers.dev'+location.pathname+location.hash);</script>
</head>
<body>
<header class="top wrap">
  <a class="brand" href="{t['path']}"><img src="/icon-192.png" alt="" width="32" height="32">Meal Mentor AI</a>
  <nav class="nav" aria-label="Menu">{nav}<span class="langs" role="group" aria-label="{x['lang_label']}">{langs}</span></nav>
</header>
<main>
<section class="hero wrap">
  <div>
    <h1>{e(t['h1'])}</h1>
    <p class="who">{e(t['kicker'])}.</p>
    <p class="lead">{e(t['lead'])}</p>
    {stores}
    <p class="price">{e(t['price'])}</p>
  </div>
  <div>
    <div class="dial">{dial_svg(code)}<div class="phone"><img src="{x['img']}" width="540" height="1169" alt="{e(x['alt'])}" fetchpriority="high"></div></div>
    <p class="legend">{legend}</p>
  </div>
</section>
<section class="day wrap" aria-labelledby="d-h">
  <h2 id="d-h">{e(n['day_h'])}</h2>
  <p class="intro">{e(n['day_intro'])}</p>
  <ol class="moments">{moments}</ol>
</section>
<section class="get" aria-labelledby="feat-h">
  <div class="wrap">
    <h2 id="feat-h">{e(t['feat_h'])}</h2>
    <dl>{feats}</dl>
    <div class="more">{more}</div>
  </div>
</section>
{uses}
<div class="wrap">
<section class="pricing" id="pris" aria-labelledby="price-h">
  <h2 id="price-h" style="font-size:clamp(30px,4vw,46px);font-weight:800;letter-spacing:-.03em;line-height:1.05">{e(t['price_h'])}</h2>
  <p class="sub">{e(x['price_sub'])}</p>
  {plans}
  <ul class="checks">{plist}</ul>
  {stores}
</section>
</div>
{faq}
<div class="wrap"><p class="safe">{e(t['safe'])}</p></div>
</main>
<footer class="wrap">
  <span>© 2026 Sable &amp; Mons I/S, CVR 46888499, <a href="mailto:info@mealmentorai.com">info@mealmentorai.com</a></span>
  <nav>{flinks}<a href="{t['privacy_href']}">{e(t['privacy'])}</a><a href="{t['terms_href']}">{e(t['terms'])}</a></nav>
  <span>{e(t['data'])}</span>
</footer>
</body>
</html>
"""


for code in T:
    d = OUT / code
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page(code))
    print("bygget", d / "index.html")
