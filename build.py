# -*- coding: utf-8 -*-
"""Generates the GALOP website (English at /, Spanish at /es/).

Edit the texts here and run:  python build.py
Do not edit the .html files by hand: they are overwritten.
"""
import html
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://josebarbajeeg-cyber.github.io/galop/"
PHONE_E164 = "17026199069"
PHONE_SHOW = "+1 (702) 619-9069"
# Where the contact forms send the messages (Nativa's mailbox for now), through formsubmit.co
FORM_EMAIL = "ventas@nativaresidences.com"

PAGES = {
    "home":    ("index.html",               "es/index.html"),
    "about":   ("about.html",               "es/nosotros.html"),
    "nativa":  ("nativa-residences.html",   "es/nativa-residences.html"),
    "mirador": ("el-mirador-vallarta.html", "es/el-mirador-vallarta.html"),
    "contact": ("contact.html",             "es/contacto.html"),
}


class Ctx:
    def __init__(self, lang, page):
        self.lang, self.page = lang, page
        self.up = "" if lang == "en" else "../"

    def t(self, en, es):
        return en if self.lang == "en" else es

    def url(self, page):
        f = PAGES[page][0 if self.lang == "en" else 1]
        return f.split("/")[-1]

    def other(self):
        if self.lang == "en":
            return PAGES[self.page][1]
        return "../" + PAGES[self.page][0]

    def img(self, name):
        if "." not in name:
            name += ".webp"
        return f"{self.up}assets/img/{name}"

    def wa(self, text):
        return f"https://wa.me/{PHONE_E164}?text={quote(text)}"


WA_ICON = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.02 8.82 3.02 15.99c0 2.29.6 4.52 1.74 6.49L3 29l6.68-1.75a13 13 0 0 0 6.36 1.66h.01c7.17 0 13.01-5.83 13.01-13S23.22 3 16.04 3zm0 23.72h-.01a10.8 10.8 0 0 1-5.5-1.51l-.39-.23-3.96 1.04 1.06-3.86-.26-.4a10.76 10.76 0 0 1-1.66-5.76c0-5.96 4.86-10.81 10.83-10.81 2.89 0 5.61 1.13 7.65 3.17a10.74 10.74 0 0 1 3.17 7.65c0 5.96-4.87 10.71-10.93 10.71zm5.94-8.1c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.52-.16-.73.16-.22.33-.84 1.06-1.03 1.28-.19.22-.38.24-.71.08-.33-.16-1.37-.51-2.62-1.62-.97-.86-1.62-1.93-1.81-2.25-.19-.33-.02-.5.14-.66.15-.15.33-.38.49-.57.16-.19.22-.33.33-.54.11-.22.05-.41-.03-.57-.08-.16-.73-1.77-1-2.42-.27-.64-.54-.55-.73-.56h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.72s1.17 3.15 1.33 3.37c.16.22 2.3 3.51 5.57 4.92.78.34 1.39.54 1.86.69.78.25 1.49.21 2.05.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38z"/></svg>')


# ---------------------------------------------------------------- building blocks

def head(c, title, desc):
    en_url = BASE_URL + PAGES[c.page][0].replace("index.html", "")
    es_url = BASE_URL + PAGES[c.page][1].replace("index.html", "")
    me = en_url if c.lang == "en" else es_url
    return f"""<!DOCTYPE html>
<html lang="{c.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{me}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="es" href="{es_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{me}">
<meta property="og:image" content="{BASE_URL}assets/img/og.jpg">
<meta name="theme-color" content="#550417">
<link rel="icon" href="{c.img('favicon.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{c.up}assets/css/style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="page-{c.page}">
<a class="skip" href="#main">{c.t('Skip to content', 'Saltar al contenido')}</a>
"""


def header(c):
    items = [("home", c.t("Home", "Inicio")), ("about", c.t("About us", "Nosotros")),
             ("nativa", "Nativa Residences"), ("mirador", "El Mirador Vallarta"),
             ("contact", c.t("Contact", "Contacto"))]
    current = ' aria-current="page"'
    nav = "".join(
        f'<a href="{c.url(p)}"{current if p == c.page else ""}>{label}</a>'
        for p, label in items)
    en_on = ' class="on" aria-current="true"' if c.lang == "en" else f' href="{c.other()}"'
    es_on = ' class="on" aria-current="true"' if c.lang == "es" else f' href="{c.other()}"'
    return f"""<header class="top">
  <a class="brand" href="{c.url('home')}"><img src="{c.img('logo.png')}" alt="GALOP Real Estate Group" width="720" height="210"></a>
  <nav class="menu" id="menu" aria-label="{c.t('Main menu', 'Menú principal')}">{nav}</nav>
  <div class="tools">
    <div class="lang" role="group" aria-label="{c.t('Language', 'Idioma')}"><a lang="en"{en_on}>EN</a><a lang="es"{es_on}>ES</a></div>
    <a class="btn small hide-s" href="{c.wa(c.t('Hello GALOP, I would like information.', 'Hola GALOP, quiero información.'))}" target="_blank" rel="noopener">WhatsApp</a>
    <button class="burger" aria-controls="menu" aria-expanded="false" aria-label="{c.t('Open menu', 'Abrir menú')}"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
"""


def footer(c):
    return f"""</main>
<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <img src="{c.img('logo-white.png')}" alt="GALOP Real Estate Group" width="720" height="210" loading="lazy">
      <p>{c.t('Mexican real estate for buyers in the United States, Canada and Mexico.', 'Bienes raíces mexicanos para compradores en Estados Unidos, Canadá y México.')}</p>
    </div>
    <div>
      <h3>{c.t('Projects', 'Proyectos')}</h3>
      <a href="{c.url('nativa')}">Nativa Eco Jungle Residences</a>
      <a href="{c.url('mirador')}">El Mirador Vallarta</a>
    </div>
    <div>
      <h3>{c.t('Company', 'Empresa')}</h3>
      <a href="{c.url('about')}">{c.t('About us', 'Nosotros')}</a>
      <a href="{c.url('contact')}">{c.t('Contact', 'Contacto')}</a>
    </div>
    <div>
      <h3>{c.t('Where we are', 'Dónde estamos')}</h3>
      <p>Guadalajara, Jalisco, México<br>Las Vegas, Nevada, USA</p>
      <a href="https://wa.me/{PHONE_E164}" target="_blank" rel="noopener">WhatsApp {PHONE_SHOW}</a>
    </div>
  </div>
  <div class="wrap legal">
    <p>© <span data-year>2026</span> GALOP Real Estate Group. {c.t('All rights reserved.', 'Todos los derechos reservados.')}</p>
    <p>{c.t('Renders are illustrative. Prices, availability, amenities and terms may change without notice and are confirmed only in a signed contract. Nothing on this site is a guarantee of returns.', 'Los renders son ilustrativos. Precios, disponibilidad, amenidades y condiciones pueden cambiar sin previo aviso y solo se confirman en contrato firmado. Nada en este sitio garantiza rendimientos.')}</p>
  </div>
</footer>
<div class="float">
  <button class="to-top" aria-label="{c.t('Back to top', 'Volver arriba')}">↑</button>
  <a class="wa" href="{c.wa(c.t('Hello GALOP, I would like information about your projects.', 'Hola GALOP, quiero información sobre sus proyectos.'))}" target="_blank" rel="noopener" aria-label="WhatsApp {PHONE_SHOW}">{WA_ICON}</a>
</div>
<dialog class="lightbox" aria-label="{c.t('Photo viewer', 'Visor de fotos')}">
  <button class="lb-close" aria-label="{c.t('Close', 'Cerrar')}">×</button>
  <button class="lb-prev" aria-label="{c.t('Previous', 'Anterior')}">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="{c.t('Next', 'Siguiente')}">›</button>
</dialog>
<script src="{c.up}assets/js/main.js"></script>
</body>
</html>
"""


def row(c, img, alt, title, body, link=None, flip=False, tag=None):
    more = f'<a class="more" href="{link[0]}">{link[1]}</a>' if link else ""
    tg = f'<p class="status">{tag}</p>' if tag else ""
    return f"""<div class="row{' flip' if flip else ''}">
  <figure class="wipe"><img src="{c.img(img)}" alt="{html.escape(alt)}" loading="lazy"></figure>
  <div class="row-text rv">{tg}<h2>{title}</h2>{body}{more}</div>
</div>"""


def numbers(c, bg, title, items):
    cells = "".join(
        f'<li><p class="num">{pre}<span data-count="{n}">{n}</span>{suf}</p><p>{label}</p></li>'
        for pre, n, suf, label in items)
    return f"""<section class="figures" style="--bg:url('../img/{bg}.webp')">
  <div class="wrap"><div class="figures-box rv"><h2>{title}</h2><ul>{cells}</ul></div></div>
</section>"""


GALOP_NUMBERS = lambda c: [
    ("+", 15, "", c.t("years in real estate", "años en el ramo inmobiliario")),
    ("", 180, " ha", c.t("of jungle at Nativa", "de selva en Nativa")),
    ("", 950, "", c.t("lots in Nativa's master plan", "lotes en el plan maestro de Nativa")),
    ("", 158, "", c.t("lots at El Mirador Vallarta", "lotes en El Mirador Vallarta")),
]


def team(c):
    data = [
        (c.t("Legal counsel", "Asesoría legal"),
         c.t("A first-class legal team reviews titles, contracts and, for foreign buyers, the bank trust required on the coast.",
             "Un equipo legal de primer nivel revisa escrituras, contratos y, para compradores extranjeros, el fideicomiso que exige la costa.")),
        (c.t("Architects", "Arquitectos"),
         c.t("They turn your lot into a project that respects the land, the climate and the local rules.",
             "Convierten tu lote en un proyecto que respeta el terreno, el clima y la normativa local.")),
        (c.t("Interior designers", "Diseñadores de interiores"),
         c.t("Spaces furnished and finished to match the way you live, or ready to rent.",
             "Espacios amueblados y terminados a tu forma de vivir, o listos para rentar.")),
        ("Live concierge",
         c.t("Someone who keeps solving the details of your lifestyle once the paperwork is done.",
             "Alguien que sigue resolviendo los detalles de tu estilo de vida cuando termina el papeleo.")),
        (c.t("Your account executive", "Tu ejecutivo"),
         c.t("One person who knows your case, answers your questions and follows it to delivery.",
             "Una persona que conoce tu caso, responde tus dudas y lo acompaña hasta la entrega.")),
    ]
    lis = "".join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a, b in data)
    return f'<ul class="rules">{lis}</ul>'


def maps_section(c):
    return f"""<section class="sec mist" id="location">
  <div class="wrap split-map">
    <div class="rv">
      <h2>{c.t('In Guadalajara and in Las Vegas', 'En Guadalajara y en Las Vegas')}</h2>
      <p>{c.t('Our team works from Guadalajara, close to the developments, and from Las Vegas, close to our buyers in the United States.',
              'Nuestro equipo trabaja desde Guadalajara, cerca de los desarrollos, y desde Las Vegas, cerca de nuestros compradores en Estados Unidos.')}</p>
      <ul class="offices">
        <li><strong>Guadalajara</strong><span>Jalisco, México</span></li>
        <li><strong>Las Vegas</strong><span>Nevada, USA</span></li>
      </ul>
      <a class="btn" href="{c.wa(c.t('Hello GALOP, I would like to schedule a meeting.', 'Hola GALOP, quiero agendar una cita.'))}" target="_blank" rel="noopener">{c.t('Schedule a meeting', 'Agendar una cita')}</a>
    </div>
    <div class="map rv"><iframe title="{c.t('Map of Guadalajara', 'Mapa de Guadalajara')}" src="https://www.google.com/maps?q=Guadalajara,+Jalisco,+Mexico&z=11&output=embed&hl={c.lang}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>"""


def contact_form(c, preselect="other"):
    opts = [("nativa", c.t("Nativa Residences (pre-sale, Cancún)", "Nativa Residences (preventa, Cancún)")),
            ("mirador", c.t("El Mirador Vallarta (immediate delivery)", "El Mirador Vallarta (entrega inmediata)")),
            ("other", c.t("I want advice", "Quiero asesoría"))]
    o = "".join(f'<option{" selected" if k == preselect else ""}>{v}</option>' for k, v in opts)
    return f"""<form class="form rv" action="https://formsubmit.co/{FORM_EMAIL}" method="post" data-ajax="https://formsubmit.co/ajax/{FORM_EMAIL}" data-wa="{PHONE_E164}" data-hello="{c.t('Hello GALOP, my name is', 'Hola GALOP, mi nombre es')}" data-int="{c.t('I am interested in', 'Me interesa')}" data-mail="{c.t('My email', 'Mi correo')}" data-sending="{c.t('Sending…', 'Enviando…')}" data-ok="{c.t('Thank you. Your message was sent and we will reply soon.', 'Gracias. Tu mensaje se envió y te responderemos pronto.')}" data-fail="{c.t('Your message could not be sent. Please try again or send it by WhatsApp.', 'No se pudo enviar tu mensaje. Inténtalo de nuevo o mándalo por WhatsApp.')}">
  <input type="hidden" name="_subject" value="{c.t('New message from the GALOP website', 'Nuevo mensaje desde el sitio GALOP')}">
  <input type="hidden" name="_template" value="table">
  <input type="text" name="_honey" class="honey" tabindex="-1" autocomplete="off" aria-hidden="true">
  <label>{c.t('Your name', 'Tu nombre')}<input name="name" required autocomplete="name"></label>
  <label>{c.t('Email', 'Correo')}<input name="email" type="email" required autocomplete="email"></label>
  <label>{c.t('Phone (optional)', 'Teléfono (opcional)')}<input name="phone" type="tel" autocomplete="tel"></label>
  <label>{c.t('Project', 'Proyecto')}<select name="interest">{o}</select></label>
  <label class="full">{c.t('Message (optional)', 'Mensaje (opcional)')}<textarea name="message" rows="3"></textarea></label>
  <div class="full">
    <div class="form-actions"><button class="btn" type="submit">{c.t('Send message', 'Enviar mensaje')}</button>
    <button class="by-wa" type="button">{c.t('Send by WhatsApp', 'Enviar por WhatsApp')}</button></div>
    <p class="form-status" role="status"></p>
    <p class="hint">{c.t('Your details are used only to answer you. Email delivery is handled by FormSubmit.', 'Usamos tus datos solo para responderte. El envío por correo lo procesa el servicio FormSubmit.')}</p>
  </div>
</form>"""


def contact_section(c, title, text, preselect="other"):
    return f"""<section class="sec" id="contact">
  <div class="wrap contact-grid">
    <div class="rv"><h2>{title}</h2><p>{text}</p>
      <p class="phone"><a href="https://wa.me/{PHONE_E164}" target="_blank" rel="noopener">{PHONE_SHOW}</a></p></div>
    {contact_form(c, preselect)}
  </div>
</section>"""


def band(c, img, title, text, href, label):
    return f"""<section class="band" style="--bg:url('../img/{img}.webp')">
  <div class="wrap rv"><h2>{title}</h2><p>{text}</p><a class="btn" href="{href}">{label}</a></div>
</section>"""


def page_hero(c, img, title, sub, status=None, logo=None):
    st = f'<p class="status">{status}</p>' if status else ""
    return f"""<section class="phero">
  <img class="phero-bg" src="{c.img(img)}" alt="" fetchpriority="high">
  <div class="wrap">{st}<h1>{title}</h1><p>{sub}</p></div>
</section>"""


def subnav(c, items):
    return ('<nav class="subnav" aria-label="' + c.t("On this page", "En esta página") + '"><div>'
            + "".join(f'<a href="#{i}">{l}</a>' for i, l in items) + "</div></nav>")


def gallery(c, items):
    out = []
    for img, cap, real in items:
        kind = c.t("Photo", "Fotografía") if real else "Render"
        full = f"{cap} · {kind}"
        out.append(f'<button class="shot rv" data-full="{c.img(img)}" data-cap="{html.escape(full)}">'
                   f'<img src="{c.img(img)}" alt="{html.escape(full)}" loading="lazy"><span>{kind}</span></button>')
    return f'<div class="gallery">{"".join(out)}</div>'


def zoomable(c, img, cap):
    return (f'<button class="shot plan rv" data-full="{c.img(img)}" data-cap="{html.escape(cap)}">'
            f'<img src="{c.img(img)}" alt="{html.escape(cap)}" loading="lazy">'
            f'<span>{c.t("Enlarge", "Ampliar")}</span></button>')


def facts(items):
    return '<ul class="facts">' + "".join(f'<li class="rv"><strong>{a}</strong><span>{b}</span></li>' for a, b in items) + "</ul>"


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def tiles(c, items):
    return '<div class="tiles">' + "".join(
        f'<article class="rv"><figure><img src="{c.img(i)}" alt="{html.escape(t)}" loading="lazy"></figure>'
        f"<h3>{t}</h3><p>{d}</p></article>" for i, t, d in items) + "</div>"


def video(c, name):
    return (f'<video muted loop playsinline preload="none" poster="{c.img("v-" + name)}" '
            f'data-src="{c.up}assets/video/{name}.mp4" aria-hidden="true" tabindex="-1"></video>')


def vband(c, name, title, text):
    return f"""<section class="vband">
  {video(c, name)}
  <div class="wrap rv"><h2>{title}</h2><p>{text}</p></div>
  <button class="vtoggle" aria-pressed="false" aria-label="{c.t('Pause video', 'Pausar video')}">❚❚</button>
</section>"""


def mosaic(c, items):
    out = []
    for img, cap in items:
        out.append(f'<button class="shot rv" data-full="{c.img(img)}" data-cap="{html.escape(cap)}">'
                   f'<img src="{c.img(img)}" alt="{html.escape(cap)}" loading="lazy"><span>{cap}</span></button>')
    return f'<div class="mosaic">{"".join(out)}</div>'


def vallarta_photos(c):
    return [("d-pv-pier", c.t("Los Muertos pier and beach", "Muelle y playa de Los Muertos")),
            ("d-pv-church", c.t("Our Lady of Guadalupe church", "Parroquia de Guadalupe")),
            ("d-pv-malecon", c.t("The malecón", "El malecón")),
            ("d-pv-sunset", c.t("Sunset on the bay", "Atardecer en la bahía")),
            ("d-pv-town", c.t("Downtown by the sea", "El centro frente al mar"))]


def cancun_photos(c):
    return [("d-cun-beach", c.t("White sand beach", "Playa de arena blanca")),
            ("d-cun-lagoon", c.t("Lagoon and sea", "Laguna y mar")),
            ("d-cun-resort", c.t("Hotel zone and Maya ruins", "Zona hotelera y ruinas mayas")),
            ("d-cun-ocean", c.t("Caribbean turquoise", "Turquesa del Caribe")),
            ("d-cun-zone", c.t("Hotel zone from the air", "Zona hotelera desde el aire"))]


def strip(c):
    top = [("n-casa-ceiba", "nativa"), ("m-pool-deck", "mirador"), ("n-lagoon", "nativa"), ("m-drone-golf", "mirador"),
           ("n-clubhouse", "nativa"), ("m-entrance", "mirador"), ("n-cave-0", "nativa")]
    bottom = [("m-pool-render", "mirador"), ("n-cenote", "nativa"), ("m-lounge", "mirador"), ("n-campfire", "nativa"),
              ("m-drone-entrance", "mirador"), ("n-villa-aluxes", "nativa"), ("m-clubhouse-render", "mirador")]
    names = {"nativa": "Nativa Residences", "mirador": "El Mirador Vallarta"}
    rows = ""
    for k, items in enumerate((top, bottom)):
        cells = ""
        for copy in range(2):
            hide = ' tabindex="-1" aria-hidden="true"' if copy else ""
            cells += "".join(
                f'<a href="{c.url(p)}"{hide}><img src="{c.img(i)}" alt="{names[p]}" loading="lazy"><span>{names[p]}</span></a>'
                for i, p in items)
        rows += f'<div class="track{" back" if k else ""}"><div>{cells}</div></div>'
    return f"""<section class="sec strip">
  <div class="center rv wrap"><h2 class="big">{c.t('Take a look around', 'Date una vuelta')}</h2>
  <p class="lead">{c.t('Photographs and renders of our two projects.', 'Fotografías y renders de nuestros dos proyectos.')}</p></div>
  {rows}
</section>"""


def mirador_slides(c):
    return [("m-entrance", c.t("Main entrance", "Acceso principal"), False),
            ("m-drone-golf", c.t("Lots beside the golf course", "Lotes junto al campo de golf"), True),
            ("m-pool-deck", c.t("Pool and deck", "Alberca y deck"), True),
            ("m-clubhouse-render", c.t("Clubhouse", "Casa club"), False),
            ("m-drone-entrance", c.t("Entrance seen from the air", "Acceso visto desde el aire"), True),
            ("m-terrace-render", c.t("Poolside terrace", "Terraza junto a la alberca"), False)]


def nativa_slides(c):
    return [("n-casa-ceiba", c.t("Home concept", "Concepto de casa"), False),
            ("n-lagoon", c.t("Natural pool", "Alberca natural"), False),
            ("n-cave-0", c.t("Cenote water inside the cave", "Espejo de agua en la gruta"), True),
            ("n-clubhouse", c.t("Clubhouse", "Casa club"), False),
            ("n-cenote", c.t("Open cenote", "Cenote abierto"), False),
            ("n-real-6", c.t("Trail on the land", "Sendero en el terreno"), True)]


def door(c, page, logo, project, photos, status, title, place, text):
    imgs = ""
    for i, (img, cap, real) in enumerate(photos):
        kind = c.t("Photo", "Fotografía") if real else "Render"
        src = f'src="{c.img(img)}"' if i == 0 else f'data-src="{c.img(img)}"'
        on = ' class="on"' if i == 0 else ""
        imgs += f'<img {src} alt="{html.escape(cap)}" data-kind="{kind}" loading="lazy"{on}>'
    first = c.t("Photo", "Fotografía") if photos[0][2] else "Render"
    return f"""<article class="door door-{page}" aria-roledescription="carousel" aria-label="{project}">
      <div class="door-slides">{imgs}</div>
      <a class="door-link" href="{c.url(page)}" tabindex="-1" aria-hidden="true"></a>
      <img class="door-logo" src="{c.img(logo)}" alt="{project}">
      <div class="door-nav">
        <span class="door-kind">{first}</span>
        <button data-dir="-1" aria-label="{c.t('Previous picture', 'Imagen anterior')}">‹</button>
        <button class="door-pause" aria-pressed="false" aria-label="{c.t('Pause slideshow', 'Pausar presentación')}">❚❚</button>
        <button data-dir="1" aria-label="{c.t('Next picture', 'Imagen siguiente')}">›</button>
      </div>
      <div class="door-text">
        <p class="status">{status}</p>
        <h3>{title}</h3>
        <p class="name">{place}</p>
        <p class="desc">{text}</p>
        <a class="go" href="{c.url(page)}">{c.t('See the project', 'Ver el proyecto')}</a>
      </div>
    </article>"""


# ---------------------------------------------------------------- pages

def page_home(c):
    slides = [
        ("mexico", c.t("Mexico", "México"),
         c.t("Your place in Mexico starts here", "Tu lugar en México empieza aquí"),
         c.t("Exclusive properties and high-impact developments for buyers in the United States, Canada and Mexico.",
             "Propiedades exclusivas y desarrollos de alto impacto para compradores en Estados Unidos, Canadá y México."),
         "#projects", c.t("See our projects", "Ver proyectos")),
        ("vallarta", "Puerto Vallarta",
         c.t("Puerto Vallarta, ready for you", "Puerto Vallarta ya te espera"),
         c.t("Residential lots with immediate delivery in a private, gated community.",
             "Lotes residenciales con entrega inmediata en un condominio privado."),
         c.url("mirador"), c.t("Discover El Mirador", "Conoce El Mirador")),
        ("cancun", "Cancún",
         c.t("Invest where the jungle meets the Caribbean", "Invierte donde la selva se encuentra con el Caribe"),
         c.t("Nativa Eco Jungle Residences, now in pre-sale near Cancún.",
             "Nativa Eco Jungle Residences, en preventa cerca de Cancún."),
         c.url("nativa"), c.t("Discover Nativa", "Conoce Nativa")),
    ]
    sl, tabs = "", ""
    for i, (clip, name, h, p, href, label) in enumerate(slides):
        tag = "h1" if i == 0 else "h2"
        sl += f"""<div class="slide{' on' if i == 0 else ''}"{'' if i == 0 else ' inert'}>
  {video(c, clip)}
  <div class="slide-text"><{tag} class="display">{h}</{tag}><p>{p}</p><a class="btn" href="{href}">{label}</a></div>
</div>"""
        tabs += f'<button class="tab{" on" if i == 0 else ""}" aria-label="{c.t("Show", "Mostrar")} {name}"><i></i>{name}</button>'

    body = f"""<section class="hero" aria-roledescription="carousel">
{sl}
  <div class="tabs">{tabs}<button class="pause" aria-pressed="false" aria-label="{c.t('Pause slideshow', 'Pausar presentación')}">❚❚</button></div>
</section>

<section class="sec" id="projects">
  <div class="wrap center rv">
    <h2 class="big">{c.t('Projects within your reach', 'Proyectos a tu alcance')}</h2>
    <p class="lead">{c.t('What are you looking for? Move in on your plans today, or get in early on the next great destination.',
                         '¿Qué estás buscando? Empezar tu proyecto hoy mismo, o entrar temprano al próximo gran destino.')}</p>
  </div>
  <div class="doors">
    {door(c, "mirador", "m-logo", "El Mirador Vallarta", mirador_slides(c),
          c.t("Immediate delivery", "Entrega inmediata"), c.t("I want to start now", "Quiero empezar ya"),
          "El Mirador Vallarta · Puerto Vallarta, Jalisco",
          c.t("158 residential lots with perimeter wall, controlled access and heated pool.",
              "158 lotes residenciales con barda perimetral, acceso controlado y alberca con calefacción."))}
    {door(c, "nativa", "n-logo", "Nativa Eco Jungle Residences", nativa_slides(c),
          c.t("Pre-sale", "Preventa"), c.t("I want the best appreciation", "Quiero la mejor plusvalía"),
          "Nativa Eco Jungle Residences · Cancún, Quintana Roo",
          c.t("1,000 m² lots in a 180-hectare jungle reserve with cenotes and resort amenities.",
              "Lotes de 1,000 m² en 180 hectáreas de selva con cenotes y amenidades de resort."))}
  </div>
</section>

<section class="sec mist" id="destinations">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Two coasts to fall in love with', 'Dos costas para enamorarte')}</h2>
    <p class="lead">{c.t('The Pacific in Puerto Vallarta and the Caribbean in Cancún.', 'El Pacífico en Puerto Vallarta y el Caribe en Cancún.')}</p></div>
    <div class="dest-head rv"><div><h3>Puerto Vallarta</h3><p>{c.t('Beaches, mountains and a town full of life. El Mirador Vallarta has lots ready now.', 'Playa, montaña y un pueblo lleno de vida. El Mirador Vallarta tiene lotes listos hoy.')}</p></div>
      <a class="more" href="{c.url('mirador')}">El Mirador Vallarta</a></div>
    {mosaic(c, vallarta_photos(c))}
    <div class="dest-head rv"><div><h3>Cancún</h3><p>{c.t('Turquoise sea and jungle with cenotes. Nativa is in the jungle, about 1 hour away.', 'Mar turquesa y selva con cenotes. Nativa está en la selva, a 1 hora aproximadamente.')}</p></div>
      <a class="more" href="{c.url('nativa')}">Nativa Residences</a></div>
    {mosaic(c, cancun_photos(c))}
  </div>
</section>

<section class="sec">
  <div class="wrap">
  {row(c, "n-terrace", c.t("Terrace with pool (render)", "Terraza con alberca (render)"),
       c.t("Your strong partner for real estate in Mexico", "Tu aliado fuerte en bienes raíces en México"),
       "<p>" + c.t("For more than 15 years we have developed and marketed real estate in Mexico. We deal directly with allied developers and build developments of our own, so you get the best price without unnecessary middlemen.",
                   "Desde hace más de 15 años desarrollamos y comercializamos bienes raíces en México. Tratamos directo con desarrolladores aliados y creamos desarrollos propios, para darte el mejor precio sin intermediarios innecesarios.") + "</p>",
       (c.url("about"), c.t("Our story", "Nuestra historia")))}
  {row(c, "m-drone-golf", c.t("Aerial photo of El Mirador Vallarta beside the golf course", "Foto aérea de El Mirador Vallarta junto al campo de golf"),
       c.t("El Mirador Vallarta: build your home now", "El Mirador Vallarta: construye tu casa ya"),
       "<p>" + c.t("A private horizontal condominium of 158 residential lots, designed for comfort and privacy, with hidden utilities, concrete streets and fiber optics.",
                   "Un condominio horizontal privado de 158 lotes residenciales, pensado para tu confort y privacidad, con servicios ocultos, calles de concreto y fibra óptica.") + "</p>",
       (c.url("mirador"), c.t("Learn more", "Saber más")), flip=True, tag=c.t("Immediate delivery", "Entrega inmediata"))}
  {row(c, "n-cenote", c.t("Cenote at Nativa (render)", "Cenote en Nativa (render)"),
       c.t("Nativa: a refuge where nature and investment meet", "Nativa: donde la naturaleza y la inversión se encuentran"),
       "<p>" + c.t("Low-density eco-residences near Cancún, in one of Mexico's strongest zones for property appreciation. 58% of the land is preserved as green areas and amenities.",
                   "Eco-residencias de baja densidad cerca de Cancún, en una de las zonas de más alta plusvalía de México. El 58% del territorio se conserva como áreas verdes y amenidades.") + "</p>",
       (c.url("nativa"), c.t("Learn more", "Saber más")), tag=c.t("Pre-sale", "Preventa"))}
  </div>
</section>

{strip(c)}

{numbers(c, "m-drone-wide", c.t("GALOP in figures", "GALOP en cifras"), GALOP_NUMBERS(c))}

<section class="sec">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('A team for every detail', 'Un equipo para cada detalle')}</h2>
    <p class="lead">{c.t('Buying land is the beginning. We stay with you to design, protect and enjoy it.',
                         'Comprar el terreno es el comienzo. Te acompañamos para diseñarlo, protegerlo y disfrutarlo.')}</p></div>
    {team(c)}
  </div>
</section>

{band(c, "d-cun-coast", c.t("Curious already?", "¿Ya te dio curiosidad?"),
      c.t("Tell us what you are looking for and we will show you the options that fit.",
          "Cuéntanos qué buscas y te mostramos las opciones que van contigo."),
      c.url("contact"), c.t("Get in touch", "Contáctanos"))}

{maps_section(c)}
{contact_section(c, c.t("Write to us", "Escríbenos"),
                 c.t("Leave us your details and tell us which project interests you.", "Déjanos tus datos y cuéntanos qué proyecto te interesa."))}
"""
    return (c.t("GALOP Real Estate Group | Exclusive properties in Mexico",
                "GALOP Real Estate Group | Propiedades exclusivas en México"),
            c.t("Developments in Puerto Vallarta and Cancún for buyers in the U.S., Canada and Mexico. 15+ years of experience, direct developer pricing.",
                "Desarrollos en Puerto Vallarta y Cancún para compradores en EE. UU., Canadá y México. Más de 15 años de experiencia y trato directo."),
            body)


def page_about(c):
    values = [
        (c.t("Legal certainty", "Certeza jurídica"), c.t("We want you to understand every document before you sign it.", "Queremos que entiendas cada documento antes de firmarlo.")),
        (c.t("Honest pricing", "Precio justo"), c.t("Direct deals with developers, clear terms and no surprises.", "Trato directo con desarrolladores, condiciones claras y sin sorpresas.")),
        (c.t("Respect for nature", "Respeto por la naturaleza"), c.t("The landscape is the reason people come. We protect it.", "El paisaje es la razón por la que la gente llega. Lo cuidamos.")),
        (c.t("Excellence", "Excelencia"), c.t("Projects with design and infrastructure we would choose for our own families.", "Proyectos con diseño e infraestructura que elegiríamos para nuestra propia familia.")),
        (c.t("Closeness", "Cercanía"), c.t("We speak your language and answer on your schedule.", "Hablamos tu idioma y respondemos a tu ritmo.")),
        (c.t("Long-term commitment", "Compromiso a largo plazo"), c.t("A sale is the start of the relationship, not the end.", "La venta es el inicio de la relación, no el final.")),
    ]
    vals = "".join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a, b in values)
    steps = [
        (c.t("Conversation", "Conversación"), c.t("Your executive learns your goal, budget and timing.", "Tu ejecutivo conoce tu meta, presupuesto y tiempos.")),
        (c.t("Choose and reserve", "Elige y aparta"), c.t("We compare lots and payment plans and you reserve yours.", "Comparamos lotes y planes de pago, y apartas el tuyo.")),
        (c.t("Legal review", "Revisión legal"), c.t("Contract, title and, if you are a foreign buyer near the coast, your bank trust (fideicomiso).", "Contrato, escritura y, si eres extranjero y compras cerca de la costa, tu fideicomiso bancario.")),
        (c.t("Build and enjoy", "Construye y disfruta"), c.t("Architects, designers and concierge help you with what comes next.", "Arquitectos, diseñadores y concierge te ayudan con lo que sigue.")),
    ]
    st = "".join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a, b in steps)
    body = f"""{page_hero(c, "n-casa-chukum", c.t("Fifteen years connecting people with their place", "Más de 15 años conectando personas con su lugar"),
                c.t("We are GALOP Real Estate Group.", "Somos GALOP Real Estate Group."))}

<section class="sec">
  <div class="wrap story">
    <h2 class="rv">{c.t('Who we are', 'Quiénes somos')}</h2>
    <div class="rv">
      <p class="lead">{c.t('Every great property begins with the same question: where do you want to wake up?',
                           'Toda gran propiedad empieza con la misma pregunta: ¿dónde quieres despertar?')}</p>
      <p>{c.t('For more than 15 years we have answered it in Mexico. We built a professional track record learning the land, the paperwork and the people behind each development, until finding a good property stopped being a matter of luck.',
              'Desde hace más de 15 años la respondemos en México. Construimos una sólida trayectoria profesional aprendiendo del terreno, de los trámites y de la gente detrás de cada desarrollo, hasta que encontrar una buena propiedad dejó de ser cuestión de suerte.')}</p>
      <p>{c.t('Today we bring together some of the most innovative real estate projects in the country: our own developments and those of allied developers we deal with directly. That direct relationship is why we can guarantee the best prices.',
              'Hoy reunimos algunos de los proyectos inmobiliarios más innovadores del país: desarrollos propios y de aliados con quienes tratamos directamente. Ese trato directo es la razón por la que garantizamos los mejores precios.')}</p>
      <p>{c.t('We connect you with nature, with remarkable spaces and with exclusive properties. And we do it with a first-class legal team, architects, interior designers, a live concierge and an executive who looks after every detail of your lifestyle.',
              'Te conectamos con la naturaleza, con espacios increíbles y con propiedades exclusivas. Y lo hacemos con un equipo legal de primer nivel, arquitectos, diseñadores de interiores, live concierge y un ejecutivo que cuida cada detalle de tu estilo de vida.')}</p>
    </div>
  </div>
</section>

<section class="sec pt0">
  <div class="wrap">{mosaic(c, [("d-pv-church", "Puerto Vallarta"), ("n-cave-0", c.t("Cenote at Nativa", "Cenote en Nativa")), ("d-cun-beach", "Cancún"), ("m-drone-golf", "El Mirador Vallarta"), ("n-casa-ceiba", c.t("Nativa (render)", "Nativa (render)"))])}</div>
</section>

<section class="sec mist" id="mission">
  <div class="wrap mv">
    <article class="rv"><h2>{c.t('Mission', 'Misión')}</h2>
      <p>{c.t('To offer the best selection at the best price, developing and marketing high-impact real estate that connects people with nature, with legal certainty and personal attention from the first call to long after delivery.',
              'Dar la mejor oferta al mejor precio, desarrollando y comercializando proyectos inmobiliarios de alto impacto que conectan a las personas con la naturaleza, con certeza jurídica y atención personal desde la primera llamada hasta mucho después de la entrega.')}</p></article>
    <article class="rv"><h2>{c.t('Vision', 'Visión')}</h2>
      <p>{c.t('To be the leading real estate group in the United States for Mexican developments: the first name that American, Mexican-American and Canadian buyers think of when they want to own in Mexico.',
              'Consolidarnos como el grupo inmobiliario de referencia en Estados Unidos para proyectos en México: el primer nombre en el que piensen compradores estadounidenses, mexicoamericanos y canadienses cuando quieran ser dueños en México.')}</p></article>
  </div>
</section>

<section class="sec" id="values">
  <div class="wrap"><div class="center rv"><h2 class="big">{c.t('Our values', 'Nuestros valores')}</h2></div>
  <ul class="rules three">{vals}</ul></div>
</section>

{numbers(c, "n-clubhouse", c.t("Our track record and portfolio", "Trayectoria y portafolio"), GALOP_NUMBERS(c))}

<section class="sec" id="team">
  <div class="wrap"><div class="center rv"><h2 class="big">{c.t('Who looks after you', 'Quién te acompaña')}</h2></div>
  {team(c)}</div>
</section>

<section class="sec mist" id="buying">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Buying from the United States or Canada', 'Comprar desde Estados Unidos o Canadá')}</h2>
    <p class="lead">{c.t('Foreigners can own property in Mexico. Within the restricted zone along the coasts and borders it is done through a bank trust, and our legal team guides you through it.',
                         'Los extranjeros pueden ser propietarios en México. En la zona restringida de costas y fronteras se hace mediante un fideicomiso bancario, y nuestro equipo legal te guía.')}</p></div>
    <ol class="steps">{st}</ol>
  </div>
</section>

{maps_section(c)}
"""
    return (c.t("About us | GALOP Real Estate Group", "Nosotros | GALOP Real Estate Group"),
            c.t("15+ years developing and marketing real estate in Mexico. Mission, vision, values and team.",
                "Más de 15 años desarrollando y comercializando bienes raíces en México. Misión, visión, valores y equipo."),
            body)


def page_nativa(c):
    nav = [("overview", c.t("Project", "Proyecto")), ("location", c.t("Location", "Ubicación")),
           ("cenotes", "Cenotes"), ("amenities", c.t("Amenities", "Amenidades")),
           ("homes", c.t("Homes", "Casas")), ("plan", c.t("Master plan", "Plano")),
           ("investment", c.t("Investment", "Inversión")), ("gallery", c.t("Gallery", "Galería")),
           ("contact", c.t("Contact", "Contacto"))]
    amen = c.t(
        ["Clubhouse", "Recreational green areas", "Family gyms", "Pools with splash areas",
         "Tennis, basketball and beach volleyball courts", "High-tech golf practice bays", "Mini golf",
         "Bike paths", "Yoga and meditation areas", "Ecological trails", "Ancestral temazcal",
         "Campfire area and observatory"],
        ["Casa club", "Áreas verdes recreativas", "Gimnasios familiares", "Albercas con chapoteaderos",
         "Canchas de tenis, básquetbol y voleibol playero", "Cabinas de práctica de golf de alta tecnología", "Minigolf",
         "Ciclovías", "Zonas de yoga y meditación", "Senderos ecológicos", "Temazcal ancestral",
         "Área de fogatas y observatorio"])
    am_tiles = [
        ("n-clubhouse", c.t("Clubhouse", "Casa club"), c.t("A grand conical palapa with restaurant, lounges and teak terrace.", "Una gran palapa cónica con restaurante, salas y terraza de teca.")),
        ("n-lagoon", c.t("Natural pool", "Alberca natural"), c.t("A swimming lagoon with waterfall, palm island and timber bridge.", "Laguna de nado con cascada, isla de palmeras y pasarela de madera.")),
        ("n-campfire", c.t("Campfire and observatory", "Fogata y observatorio"), c.t("Stone seating around the fire and a tower to watch the night sky.", "Gradas de piedra alrededor del fuego y una torre para mirar las estrellas.")),
        ("n-cenote", "Cenote", c.t("Timber platforms and stairs down to turquoise water.", "Plataformas y escaleras de madera hasta el agua turquesa.")),
        ("n-terrace", c.t("Terraces and water", "Terrazas y agua"), c.t("Outdoor living open to the jungle.", "Vida al aire libre abierta a la selva.")),
        ("n-stone-palapa", c.t("Local architecture", "Arquitectura local"), c.t("Limestone and palapa that belong to the landscape.", "Piedra caliza y palapa que pertenecen al paisaje.")),
    ]
    homes = [
        ("n-casa-chukum", "Casa Chukum", c.t("120 m² · 2 bedrooms · 2 baths. A timber stilt house under a palapa, open to the jungle.", "120 m² · 2 recámaras · 2 baños. Palafito de madera bajo palapa, abierto a la selva.")),
        ("n-casa-ceiba", "Casa Ceiba", c.t("180 m² · 3 bedrooms · 2 baths. Two pavilions, a Mayan courtyard and a plunge pool.", "180 m² · 3 recámaras · 2 baños. Dos pabellones, patio maya y alberca de inmersión.")),
        ("n-villa-aluxes", "Villa Aluxes", c.t("260 m² · 3 bedrooms · 3 baths. Infinity pool on a limestone podium under a grand palapa.", "260 m² · 3 recámaras · 3 baños. Alberca infinita sobre podio de caliza y gran palapa.")),
    ]
    times = [
        (c.t("Valladolid Nuevo", "Valladolid Nuevo"), "5 min"),
        (c.t("Cancún International Airport", "Aeropuerto de Cancún"), "1 h"),
        (c.t("Downtown Cancún", "Centro de Cancún"), "1 h"),
        ("Playa Delfines", "1 h"), ("Puerto Morelos", "1 h"), ("Playa del Carmen", "1 h"),
    ]
    tl = "".join(f"<li><span>{a}</span><strong>{b}</strong></li>" for a, b in times)
    pillars = [
        (c.t("Buy in pre-sale", "Compra en preventa"), c.t("Lots from 1,000 m² at the entry price, with appreciation as the development is built out.", "Lotes desde 1,000 m² al precio de entrada, con plusvalía conforme avanza la urbanización.")),
        (c.t("Build eco-cabins", "Construye eco cabañas"), c.t("Pre-designed, low-impact sustainable homes.", "Casas sustentables de bajo impacto con diseños preaprobados.")),
        (c.t("Rent with management", "Renta administrada"), c.t("A turnkey vacation-rental model with centralized administration.", "Modelo llave en mano de renta vacacional con administración central.")),
        (c.t("Grow with the region", "Crece con la región"), c.t("Mexican Caribbean connectivity and major infrastructure projects support long-term value.", "La conectividad del Caribe Mexicano y los grandes proyectos de la región impulsan el valor a largo plazo.")),
    ]
    pl = "".join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a, b in pillars)
    gal = [
        ("n-cenote", c.t("Open cenote", "Cenote abierto"), False),
        ("n-cave-0", c.t("Cenote water inside the cave", "Espejo de agua en la gruta"), True),
        ("n-real-0", c.t("Access road", "Camino de acceso"), True),
        ("n-lagoon", c.t("Natural pool", "Alberca natural"), False),
        ("n-real-6", c.t("Trail on the land", "Sendero en el terreno"), True),
        ("n-cave-1", c.t("Cave and water", "Gruta y agua"), True),
        ("n-clubhouse", c.t("Clubhouse", "Casa club"), False),
        ("n-real-1", c.t("Native vegetation", "Vegetación nativa"), True),
        ("n-cave-2", c.t("Stalactites over still water", "Estalactitas sobre agua en calma"), True),
        ("n-terrace", c.t("Terrace and pool", "Terraza y alberca"), False),
        ("n-real-5", c.t("Jungle light", "Luz en la selva"), True),
        ("n-cave-4", c.t("Cenote reflections", "Reflejos del cenote"), True),
        ("n-stone-palapa", c.t("Limestone and palapa architecture", "Arquitectura de piedra y palapa"), False),
        ("n-real-3", c.t("Virgin jungle", "Selva virgen"), True),
        ("n-cave-3", c.t("Limestone chamber", "Sala de caliza"), True),
        ("n-real-7", c.t("Path through the trees", "Camino entre árboles"), True),
    ]
    plan_img = c.t("n-plan-en", "n-plan-es")
    coords = "20°53'51.4\"N 87°19'38.4\"W"

    body = f"""{page_hero(c, "n-cenote", "Nativa Eco Jungle Residences",
                c.t("A refuge where nature and investment meet.", "Un refugio donde la naturaleza y la inversión se encuentran."),
                status=c.t("Pre-sale near Cancún", "Preventa cerca de Cancún"))}
{subnav(c, nav)}

<section class="sec" id="overview">
  <div class="wrap">
    <div class="story">
      <h2 class="rv"><img class="leaf" src="{c.img('n-leaf.png')}" alt="">{c.t('The project', 'El proyecto')}</h2>
      <div class="rv">
        <p class="lead">{c.t('An exclusive, low-density development of 950 lots on 180 hectares of jungle.',
                             'Un desarrollo exclusivo de baja densidad: 950 lotes en 180 hectáreas de selva.')}</p>
        <p>{c.t('Each lot measures 1,000 m² and is separated from the next by a 5-meter easement, so that your immediate surroundings stay untouched and protected.',
                'Cada lote mide 1,000 m² y está separado del siguiente por 5 metros de servidumbre, para que tu entorno inmediato permanezca inalterado y protegido.')}</p>
        <p>{c.t('It is designed for people who value the protection of virgin jungle without giving up comfort and sustainable elegance: endemic flora and fauna are preserved through forward-looking architecture, with privacy and comfort in ecological balance.',
                'Diseñado para quienes valoran la protección de la selva virgen sin renunciar a la comodidad y la elegancia sustentable: la flora y fauna endémicas se preservan con arquitectura de vanguardia, en balance entre privacidad y confort.')}</p>
        <p>{c.t('Environmental sustainability certified under the local regulations of Quintana Roo. High-end sports facilities, freshwater reserves and generous social spaces complete the lifestyle.',
                'Sustentabilidad ambiental certificada bajo la normativa local de Quintana Roo. Instalaciones deportivas de alta gama, reservas de agua dulce y amplios espacios sociales completan tu estilo de vida.')}</p>
      </div>
    </div>
    {facts([("180 ha", c.t("total area", "superficie total")), ("950", c.t("lots", "lotes")),
            ("1,000 m²", c.t("per lot (10,764 sq ft)", "por lote")), ("58%", c.t("green areas and amenities", "áreas verdes y amenidades")),
            ("5 m", c.t("easement between lots", "de servidumbre entre lotes")), ("20%", c.t("maximum land clearing", "desmonte máximo"))])}
  </div>
</section>

<section class="sec mist" id="location">
  <div class="wrap">
    <div class="split-map">
      <div class="rv"><h2>{c.t('Location', 'Ubicación')}</h2>
        <p>{c.t('In the jungle near Cancún, an area of high national and international tourist demand with quick access to the Mexican Caribbean. Nativa is in the municipality of Lázaro Cárdenas, bordering Benito Juárez (Cancún), Quintana Roo.',
                'En la selva cercana a Cancún, zona de amplia demanda turística nacional e internacional con rápido acceso al Caribe Mexicano. Nativa está en el municipio de Lázaro Cárdenas, colindante con Benito Juárez (Cancún), Quintana Roo.')}</p>
        <h3>{c.t('Approximate travel times', 'Tiempos de traslado aproximados')}</h3>
        <ul class="times">{tl}</ul>
        <p class="hint">{coords}</p>
      </div>
      <div class="map rv"><iframe title="{c.t('Map of Nativa location', 'Mapa de la ubicación de Nativa')}" src="https://www.google.com/maps?q=20.89761,-87.32733&z=9&output=embed&hl={c.lang}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    </div>
    {zoomable(c, "n-travel", c.t("Travel times to points of interest (map in Spanish)", "Tiempos de traslado a puntos de interés"))}
  </div>
</section>

<section class="sec" id="cenotes">
  <div class="wrap">
  {row(c, "n-cave-0", c.t("Real photo of the cenote water inside the cave", "Foto real del agua del cenote en la gruta"),
       c.t("Cenotes: the heart of Nativa", "Cenotes: el corazón de Nativa"),
       "<p>" + c.t("Two private water mirrors for a one-of-a-kind experience. The project preserves 58% of the territory as green areas and amenities, protecting its exclusivity and long-term appeal.",
                   "Dos espejos de agua privados para una experiencia única. El proyecto preserva el 58% del territorio como áreas verdes y amenidades, cuidando su exclusividad y atractivo a largo plazo.") + "</p><p class='hint'>"
       + c.t("Real photograph of the cenote.", "Fotografía real del cenote.") + "</p>")}
  </div>
</section>

{vband(c, "cancun", c.t("Cancún and the Mexican Caribbean", "Cancún y el Caribe Mexicano"),
       c.t("About 1 hour from Nativa: airport, beaches and the hotel zone.", "A 1 hora aproximadamente de Nativa: aeropuerto, playas y zona hotelera."))}
<section class="sec">
  <div class="wrap">{mosaic(c, cancun_photos(c))}</div>
</section>

<section class="sec mist" id="amenities">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Amenities', 'Amenidades')}</h2>
    <p class="lead">{c.t('Sport, wellness and community, in harmony with the surroundings.', 'Deporte, bienestar y convivencia, en armonía con el entorno.')}</p></div>
    {tiles(c, am_tiles)}
    {checks(amen)}
  </div>
</section>

<section class="sec" id="homes">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Home concepts', 'Conceptos de casa')}</h2>
    <p class="lead">{c.t('Three ideas to imagine your lot. Construction is quoted separately from the land.',
                         'Tres propuestas para imaginar tu lote. La construcción se cotiza aparte del terreno.')}</p></div>
    {tiles(c, homes)}
  </div>
</section>

<section class="sec mist" id="plan">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Master plan', 'Plano general')}</h2>
    <p class="lead">{c.t('Illustrative plan: 950 lots of 1,000 m², cenote and green areas, controlled entrance and commercial area.',
                         'Plano ilustrativo: 950 lotes de 1,000 m², cenote y áreas verdes, acceso controlado y área comercial.')}</p></div>
    {zoomable(c, plan_img, c.t("Nativa illustrative master plan", "Plano general ilustrativo de Nativa"))}
  </div>
</section>

<section class="sec" id="investment">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Investment', 'Inversión')}</h2>
    <p class="lead">{c.t('100 lots at preferential value for investors. Each 1,000 m² lot:', '100 terrenos con valor preferencial para inversionistas. Cada lote de 1,000 m²:')}</p>
    <p class="price">US$75,000</p>
    <p class="hint">{c.t('Equivalent to about MXN $1,275,000 at a reference rate of 17.00 pesos per dollar.', 'Equivale a $1,275,000 MXN tomando como referencia el dólar a $17.00.')}</p></div>
    <div class="plans">
      <article class="rv"><h3>{c.t('48 months, interest-free', '48 meses sin intereses')}</h3>
        <dl><div><dt>{c.t('Down payment (20%)', 'Enganche (20%)')}</dt><dd>US$15,000</dd></div>
        <div><dt>{c.t('Balance', 'Saldo')}</dt><dd>US$60,000</dd></div>
        <div class="main"><dt>{c.t('Monthly payment', 'Mensualidad')}</dt><dd>US$1,250</dd></div></dl>
        <p>{c.t("Direct financing from the developer.", "Crédito directo del desarrollador.")}</p></article>
      <article class="rv"><h3>{c.t('60 months, 5% annual', '60 meses, 5% anual')}</h3>
        <dl><div><dt>{c.t('Down payment (10%)', 'Enganche (10%)')}</dt><dd>US$7,500</dd></div>
        <div><dt>{c.t('Balance', 'Saldo')}</dt><dd>US$67,500</dd></div>
        <div class="main"><dt>{c.t('Approx. monthly payment', 'Mensualidad aproximada')}</dt><dd>US$1,274</dd></div></dl>
        <p>{c.t("A smaller down payment to get started.", "Un enganche menor para empezar.")}</p></article>
    </div>
    <p class="center hint">{c.t('Prices and plans are subject to change and availability. Ask for the current quote.', 'Precios y planes sujetos a cambio y disponibilidad. Pide la cotización vigente.')}</p>
    <div class="center rv gap"><h2>{c.t('How the investment can work', 'Cómo puede trabajar tu inversión')}</h2></div>
    <ol class="steps">{pl}</ol>
  </div>
</section>

<section class="sec mist" id="gallery">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Gallery', 'Galería')}</h2>
    <p class="lead">{c.t('Real photographs of the land and cenote, and renders of the project.', 'Fotografías reales del terreno y el cenote, y renders del proyecto.')}</p></div>
    {gallery(c, gal)}
  </div>
</section>

{contact_section(c, c.t("Start your story in Nativa", "Empieza tu historia en Nativa"),
                 c.t("Ask for the master plan, available lots and the current price list.", "Pide el plano, los lotes disponibles y la lista de precios vigente."), "nativa")}
"""
    return (c.t("Nativa Eco Jungle Residences | Pre-sale near Cancún | GALOP",
                "Nativa Eco Jungle Residences | Preventa cerca de Cancún | GALOP"),
            c.t("1,000 m² lots near Cancún with cenotes and resort amenities. US$75,000 with developer financing.",
                "Lotes de 1,000 m² cerca de Cancún con cenotes y amenidades de resort. US$75,000 con financiamiento."),
            body)


def page_mirador(c):
    nav = [("overview", c.t("Project", "Proyecto")), ("amenities", c.t("Amenities", "Amenidades")),
           ("plan", c.t("Lot plan", "Lotificación")), ("location", c.t("Location", "Ubicación")),
           ("gallery", c.t("Gallery", "Galería")), ("contact", c.t("Contact", "Contacto"))]
    amen = c.t(["Perimeter wall", "Access control gatehouse", "Heated pool", "Children's playground", "Pet park", "Park of more than 1 hectare"],
               ["Barda perimetral", "Caseta para control de ingreso", "Alberca con calefacción", "Parque de juegos infantiles", "Parque para mascotas", "Parque de más de 1 hectárea"])
    feats = c.t(["Perimeter wall", "Hidden utilities", "Hydraulic concrete streets", "Fiber optic cabling"],
                ["Barda perimetral", "Servicios ocultos", "Calles de concreto hidráulico", "Cableado de fibra óptica"])
    am_tiles = [
        ("m-pool-photo", c.t("Heated pool", "Alberca con calefacción"), c.t("Already built and ready to enjoy.", "Ya construida y lista para disfrutarse.")),
        ("m-lounge", c.t("Social terrace", "Terraza social"), c.t("A shaded space beside the pool to get together.", "Un espacio techado junto a la alberca para convivir.")),
        ("m-playground", c.t("Playground", "Juegos infantiles"), c.t("An area made for the little ones.", "Un área pensada para los más pequeños.")),
        ("m-entrance", c.t("Controlled access", "Acceso controlado"), c.t("Gatehouse and perimeter wall (render).", "Caseta y barda perimetral (render).")),
        ("m-drone-golf", c.t("Beside the golf course", "Junto al campo de golf"), c.t("Green views from the development.", "Vistas verdes desde el desarrollo.")),
        ("m-garden", c.t("Gardens", "Jardines"), c.t("Landscaped areas around the clubhouse.", "Áreas ajardinadas junto a la casa club.")),
    ]
    gal = [
        ("m-drone-entrance", c.t("Entrance seen from the air", "Acceso visto desde el aire"), True),
        ("m-pool-deck", c.t("Pool and deck", "Alberca y deck"), True),
        ("m-entrance", c.t("Main entrance", "Acceso principal"), False),
        ("m-drone-golf", c.t("Lots beside the golf course", "Lotes junto al campo de golf"), True),
        ("m-pool-render", c.t("Pool area", "Área de alberca"), False),
        ("m-garden", c.t("Garden and terrace", "Jardín y terraza"), True),
        ("m-drone-lots", c.t("Streets and lots", "Calles y lotes"), True),
        ("m-clubhouse-render", c.t("Clubhouse", "Casa club"), False),
        ("m-pool-tall", c.t("Pool", "Alberca"), True),
        ("m-terrace-render", c.t("Poolside terrace", "Terraza junto a la alberca"), False),
        ("m-drone-wide", c.t("Surroundings", "Entorno"), True),
        ("m-lounge", c.t("Covered lounge", "Terraza techada"), True),
    ]
    maps_q = quote("Fracc. El Mirador, Av. Víctor Iturbe 1544, Volcanes, 48290 Puerto Vallarta, Jalisco")
    body = f"""{page_hero(c, "m-pool-deck", "El Mirador Vallarta",
                c.t("Comfort and privacy in a harmonious setting.", "Confort y privacidad en un entorno armonioso."),
                status=c.t("Immediate delivery in Puerto Vallarta", "Entrega inmediata en Puerto Vallarta"))}
{subnav(c, nav)}

<section class="sec" id="overview">
  <div class="wrap">
    <div class="story">
      <h2 class="rv"><img class="mlogo" src="{c.img('m-logo')}" alt="El Mirador Vallarta">{c.t('The project', 'El proyecto')}</h2>
      <div class="rv">
        <p class="lead">{c.t('An exclusive private horizontal condominium with 158 residential lots.', 'Un exclusivo condominio horizontal privado con 158 lotes residenciales.')}</p>
        <p>{c.t('Every detail has been planned to give residents quality of life: first-class infrastructure in an exclusive, quiet environment that is safe, comfortable and beautiful.',
                'Cada detalle está planeado para dar calidad de vida a sus residentes: infraestructura de primer nivel en un ambiente exclusivo, tranquilo, seguro, cómodo y armonioso.')}</p>
        <p>{c.t('If you want to start building without waiting for the development to be finished, this is your project.',
                'Si quieres empezar a construir sin esperar a que el desarrollo se termine, este es tu proyecto.')}</p>
      </div>
    </div>
    {facts([("158", c.t("residential lots", "lotes residenciales")), (c.t("Now", "Ya"), c.t("immediate delivery", "entrega inmediata")),
            ("+1 ha", c.t("of park", "de parque")), (c.t("Gated", "Privada"), c.t("with access control", "con control de ingreso"))])}
  </div>
</section>

<section class="sec mist" id="amenities">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Amenities and infrastructure', 'Amenidades e infraestructura')}</h2>
    <p class="lead">{c.t('A safe, modern and practical place, ideal for time together and rest.', 'Un entorno seguro, moderno y funcional, ideal para convivir y descansar.')}</p></div>
    {tiles(c, am_tiles)}
    <div class="two-lists">
      <div class="rv"><h3>{c.t('Amenities', 'Amenidades')}</h3>{checks(amen)}</div>
      <div class="rv"><h3>{c.t('Features', 'Características')}</h3>{checks(feats)}</div>
    </div>
  </div>
</section>

{vband(c, "vallarta", c.t("Your life in Puerto Vallarta", "Tu vida en Puerto Vallarta"),
       c.t("Beaches, malecón, golf and mountains around you.", "Playas, malecón, golf y montaña a tu alrededor."))}
<section class="sec">
  <div class="wrap">{mosaic(c, vallarta_photos(c))}</div>
</section>

<section class="sec mist" id="plan">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Lot plan', 'Lotificación')}</h2>
    <p class="lead">{c.t('Ask us which lots are available and their sizes.', 'Pregúntanos qué lotes están disponibles y sus medidas.')}</p></div>
    {zoomable(c, "m-lots-plan", c.t("El Mirador Vallarta lot plan", "Plano de lotificación de El Mirador Vallarta"))}
  </div>
</section>

<section class="sec mist" id="location">
  <div class="wrap">
    <div class="split-map">
      <div class="rv"><h2>{c.t('Location', 'Ubicación')}</h2>
        <p>{c.t('On Av. Víctor Iturbe, Volcanes area, Puerto Vallarta, Jalisco, near the Vista Vallarta golf course, the international airport, the cruise port and the hotel zone.',
                'En Av. Víctor Iturbe, zona Volcanes, Puerto Vallarta, Jalisco, cerca del campo de golf Vista Vallarta, el aeropuerto internacional, la terminal de cruceros y la zona hotelera.')}</p>
        {zoomable(c, "m-area-map", c.t("Area map of El Mirador Vallarta", "Mapa de la zona de El Mirador Vallarta"))}
      </div>
      <div class="map rv"><iframe title="{c.t('Map of El Mirador Vallarta', 'Mapa de El Mirador Vallarta')}" src="https://www.google.com/maps?q={maps_q}&z=13&output=embed&hl={c.lang}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    </div>
  </div>
</section>

<section class="sec" id="gallery">
  <div class="wrap">
    <div class="center rv"><h2 class="big">{c.t('Gallery', 'Galería')}</h2>
    <p class="lead">{c.t('Photographs of the development as it is today, and renders.', 'Fotografías del desarrollo como está hoy, y renders.')}</p></div>
    {gallery(c, gal)}
  </div>
</section>

{contact_section(c, c.t("Visit El Mirador", "Conoce El Mirador"),
                 c.t("Ask for available lots, prices and a visit.", "Pide lotes disponibles, precios y una visita."), "mirador")}
"""
    return (c.t("El Mirador Vallarta | Lots with immediate delivery | GALOP",
                "El Mirador Vallarta | Lotes con entrega inmediata | GALOP"),
            c.t("Private community of 158 residential lots in Puerto Vallarta with heated pool and controlled access.",
                "Condominio privado de 158 lotes residenciales en Puerto Vallarta con alberca climatizada y acceso controlado."),
            body)


def page_contact(c):
    body = f"""{page_hero(c, "d-pv-pier", c.t("Let's talk", "Hablemos"),
                c.t("Tell us where you want to wake up.", "Cuéntanos dónde quieres despertar."))}
{contact_section(c, c.t("Write to us", "Escríbenos"),
                 c.t("We help you in English and Spanish, from the United States, Canada or Mexico.",
                     "Te atendemos en español e inglés, desde Estados Unidos, Canadá o México."))}
{maps_section(c)}
"""
    return (c.t("Contact | GALOP Real Estate Group", "Contacto | GALOP Real Estate Group"),
            c.t("WhatsApp +1 702 619 9069. Offices in Guadalajara and Las Vegas.",
                "WhatsApp +1 702 619 9069. Estamos en Guadalajara y Las Vegas."),
            body)


BUILDERS = {"home": page_home, "about": page_about, "nativa": page_nativa,
            "mirador": page_mirador, "contact": page_contact}


def main():
    os.makedirs(os.path.join(ROOT, "es"), exist_ok=True)
    for page, fn in BUILDERS.items():
        for i, lang in enumerate(("en", "es")):
            c = Ctx(lang, page)
            title, desc, body = fn(c)
            out = head(c, title, desc) + header(c) + body + footer(c)
            with open(os.path.join(ROOT, PAGES[page][i]), "w", encoding="utf-8", newline="\n") as f:
                f.write(out)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print("OK: 10 pages")


if __name__ == "__main__":
    main()
