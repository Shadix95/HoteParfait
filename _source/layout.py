"""Gabarit commun du site HôteParfait : <head>, en-tête, pied de page, icônes."""
import json
import os
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://hoteparfait.com"
VERSION = "20261220a"          # change à chaque mise à jour du CSS/JS (cache navigateur d'un an)
UPDATED = "2026-12-17"
PHONE = "06 66 93 68 60"
PHONE_INTL = "+33666936860"
EMAIL = "hoteparfait1@gmail.com"
INSTAGRAM = "https://www.instagram.com/hoteparfait"
WHATSAPP = "https://wa.me/33666936860"
OG_IMAGE = SITE + "/images/partage-hoteparfait.jpg"

# Activité de transaction (agent commercial du réseau MACLÈS) — à compléter avant mise en ligne
AGENT = {
    "name": "Lucas Azer",
    "rsac": "940 430 341 RSAC Pontoise",         # ex. « 123 456 789 RSAC Pontoise » : numéro d'immatriculation au RSAC + ville du greffe
    "habilitation": "",    # numéro de l'attestation d'habilitation délivrée par la CCI (si différent)
}
AGENCY = {
    "brand": "MACLÈS",
    "company": "CONSEIL IMMOBILIER",
    "form": "SARL au capital de 10 000 €",
    "address": "85 avenue Général Galliéni, 93380 Pierrefitte-sur-Seine",
    "rcs": "RCS Bobigny 477 785 240",
    "card": "Carte professionnelle Transactions sur immeubles et fonds de commerce n° CPI 9501 2019 000 042 826, délivrée par la CCI Paris Île-de-France",
    "site": "https://www.macles.fr",
    "fees": "https://macles.fr/honoraires-macles.pdf",
}


def agent_legal():
    """Mentions obligatoires (loi Hoguet, art. 6-2) pour l’activité de transaction."""
    rsac = AGENT["rsac"] or "<mark>N° RSAC à compléter</mark>"
    hab = f' · Attestation d’habilitation n° {AGENT["habilitation"]}' if AGENT["habilitation"] else ""
    return (f'{AGENT["name"]}, <b>agent commercial indépendant</b> en immobilier, immatriculé au RSAC : {rsac}{hab}. '
            f'Mandataire de {AGENCY["company"]} ({AGENCY["form"]}), enseigne {AGENCY["brand"]}, {AGENCY["address"]}, {AGENCY["rcs"]}. '
            f'{AGENCY["card"]}. <a href="{AGENCY["site"]}" target="_blank" rel="noopener">www.macles.fr</a> · '
            f'<a href="{AGENCY["fees"]}" target="_blank" rel="noopener">Barème des honoraires de l’agence</a>.')

_ICONS = json.load(open(os.path.join(HERE, "icons.json"), encoding="utf-8"))
_ICONS["calendar"] = '<rect x="3" y="4" width="18" height="18" rx="2"></rect><path d="M16 2v4M8 2v4M3 10h18"></path>'
_ICONS["shield-check"] = '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path><path d="m9 12 2 2 4-4"></path>'
_ICONS["x"] = '<path d="M18 6 6 18"></path><path d="m6 6 12 12"></path>'
_ICONS["home"] = '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"></path><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>'
_ICONS["train"] = '<rect x="4" y="3" width="16" height="16" rx="2"></rect><path d="M4 11h16"></path><path d="M12 3v8"></path><path d="m8 19-2 3"></path><path d="m18 22-2-3"></path><path d="M8 15h.01"></path><path d="M16 15h.01"></path>'
_ICONS["camera"] = '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"></path><circle cx="12" cy="13" r="3"></circle>'
_ICONS["trending"] = '<path d="M16 7h6v6"></path><path d="m22 7-8.5 8.5-5-5L2 17"></path>'

WA_PATH = ('<path d="M12 2a10 10 0 0 0-8.6 15l-1.3 4.7 4.8-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-2.8.7.7-2.8-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1-.2.2-.6.8-.8 1-.1.1-.3.2-.5.1-.7-.3-1.4-.6-2-1.3-.4-.5-.8-1-.9-1.3-.1-.2 0-.4.1-.5l.4-.4c.1-.1.2-.3.2-.4 0-.1 0-.3-.1-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 1.9 0 1.1.8 2.2 1 2.4.1.2 1.6 2.5 4 3.4.5.2 1 .4 1.3.4.5.1 1 .1 1.3.1.4-.1 1.4-.6 1.6-1.1.2-.6.2-1 .1-1.1z"></path>')
IG_INNER = '<rect x="2" y="2" width="20" height="20" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>'


def icon(name, cls=""):
    key = name if name in _ICONS else "lucide-" + name
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_ICONS[key]}</svg>')


def wa_icon():
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{WA_PATH}</svg>'


def ig_icon():
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IG_INNER}</svg>'


def picture(base, alt, width, height, widths, sizes, lazy=True, priority=False, fallback=None):
    """Image responsive WebP (avec repli JPEG) et dimensions déclarées pour éviter les sauts de mise en page."""
    srcset = ", ".join(f"/images/{base}-{w}.webp {w}w" for w in widths)
    load = ' loading="lazy" decoding="async"' if lazy else ' decoding="async"'
    pri = ' fetchpriority="high"' if priority else ""
    fb = fallback or f"/images/{base}.jpg"
    return (f'<picture><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img src="{fb}" alt="{escape(alt)}" width="{width}" height="{height}"{load}{pri}></picture>')


def stars():
    s = icon("star")
    return f'<span class="stars" role="img" aria-label="5 étoiles sur 5">{s * 5}</span>'


def arrow():
    return icon("arrow-right")


# ---------- Données structurées ----------
BUSINESS = {
    "@context": "https://schema.org",
    "@type": ["ProfessionalService", "RealEstateAgent"],
    "@id": SITE + "/#business",
    "name": "HôteParfait",
    "description": "Conciergerie courte durée (Airbnb, Booking) et vente immobilière (agent commercial du réseau MACLÈS) dans toute l’Île-de-France et dans l’Oise (60) : gestion locative complète, ménage, accueil voyageurs, optimisation des revenus, vente et accompagnement immobilier.",
    "url": SITE,
    "email": EMAIL,
    "telephone": PHONE_INTL,
    "image": OG_IMAGE,
    "logo": SITE + "/images/logo.png",
    "priceRange": "10%–15%",
    "slogan": "Votre sérénité, notre priorité.",
    "founder": {"@type": "Person", "name": "Lucas Azer"},
    "address": {"@type": "PostalAddress", "streetAddress": "27 rue de Soisy", "postalCode": "95600",
                "addressLocality": "Eaubonne", "addressRegion": "Île-de-France", "addressCountry": "FR"},
    "areaServed": [{"@type": "AdministrativeArea", "name": n} for n in
                   ["Paris (75)", "Seine-et-Marne (77)", "Yvelines (78)", "Essonne (91)", "Hauts-de-Seine (92)",
                    "Seine-Saint-Denis (93)", "Val-de-Marne (94)", "Val-d'Oise (95)", "Oise (60)"]],
    "sameAs": [INSTAGRAM],
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                  "opens": "00:00", "closes": "23:59"},
}


def breadcrumb(trail):
    """trail = [(nom, chemin), ...] sans l'accueil."""
    items = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}]
    for i, (name, path) in enumerate(trail, start=2):
        items.append({"@type": "ListItem", "position": i, "name": name, "item": SITE + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def crumbs_html(trail):
    parts = ['<a href="/">Accueil</a>']
    for i, (name, path) in enumerate(trail):
        if i == len(trail) - 1:
            parts.append(f'<span aria-current="page">{escape(name)}</span>')
        else:
            parts.append(f'<a href="{path}">{escape(name)}</a>')
    return '<nav class="crumbs" aria-label="Fil d’Ariane">' + " › ".join(parts) + "</nav>"


# ---------- Navigation ----------
NAV = [
    ("Accueil", "/"),
    ("Conciergerie", "/services/"),
    ("Vente", "/vente/"),
    ("Tarifs", "/tarifs/"),
    ("À propos", "/a-propos/"),
    ("Contact", "/contact/"),
]


def header(path):
    items = []
    for label, href in NAV:
        cur = ' aria-current="page"' if path == href else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    cur = ' aria-current="page"' if path == "/reserver/" else ""
    items.append(f'<li><a class="pill" href="/reserver/"{cur}>{icon("calendar")}Réserver</a></li>')
    items.append('<li class="m-cta"><a href="/contact/">Devis gratuit</a></li>')
    return f'''<header class="top">
  <div class="wrap">
    <div class="bar">
      <a class="brand" href="/" aria-label="HôteParfait, accueil"><img src="/images/logo.png" alt="Logo HôteParfait" width="36" height="36"><span>Hôte<em>Parfait</em></span></a>
      <nav class="nav" id="nav" aria-label="Navigation principale"><ul class="menu">{"".join(items)}</ul></nav>
      <a class="btn btn-dark cta" href="/contact/">Devis gratuit</a>
      <button class="burger" type="button" aria-controls="nav" aria-expanded="false" aria-label="Ouvrir le menu">{icon("menu")}</button>
    </div>
  </div>
</header>'''


def footer():
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="brand" href="/"><img src="/images/logo.png" alt="Logo HôteParfait" width="36" height="36"><span>Hôte<em>Parfait</em></span></a>
        <p class="about">Conciergerie Airbnb haut de gamme et vente immobilière dans toute l’Île-de-France et l’Oise. Votre sérénité, notre priorité.</p>
        <div class="socials">
          <a class="ig" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ig_icon()}</a>
          <a class="wa" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp">{wa_icon()}</a>
        </div>
      </div>
      <div>
        <p class="ft">Conciergerie</p>
        <ul>
          <li><a href="/services/">Conciergerie</a></li>
          <li><a href="/vente/">Vente et estimation</a></li>
          <li><a href="/tarifs/">Tarifs et formules</a></li>
          <li><a href="/a-propos/">À propos</a></li>
          <li><a href="/a-propos/#avis">Avis clients</a></li>
          <li><a href="/contact/#faq">Questions fréquentes</a></li>
          <li><a class="gold" href="/reserver/">Réserver un séjour</a></li>
        </ul>
      </div>
      <div>
        <p class="ft">Zones</p>
        <ul>
          <li><a href="/services/#zones">Paris (75)</a></li>
          <li><a href="/services/#zones">Hauts-de-Seine (92)</a></li>
          <li><a href="/services/#zones">Seine-Saint-Denis (93)</a></li>
          <li><a href="/services/#zones">Val-de-Marne (94)</a></li>
          <li><a href="/services/#zones">Val-d’Oise (95)</a></li>
          <li><a href="/services/#zones">77 · 78 · 91 · Oise (60)</a></li>
        </ul>
      </div>
      <div>
        <p class="ft">Contact</p>
        <ul>
          <li><a href="tel:{PHONE_INTL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Toute l’Île-de-France et l’Oise</li>
          <li><a href="/contact/">Demander un devis gratuit</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <p>© 2026 HôteParfait. Tous droits réservés. · Mis à jour le <time datetime="{UPDATED}">17 décembre 2026</time></p>
      <nav aria-label="Informations légales"><a href="/mentions-legales/">Mentions légales</a><a href="/conditions-generales-utilisation/">CGU</a><a href="/politique-de-confidentialite/">Politique de confidentialité</a>{'<button type="button" class="ckl" data-cookies>Gérer les cookies</button>' if GOOGLE_ADS["id"] else ""}</nav>
    </div>
  </div>
</footer>'''


# Jeton Cloudflare Web Analytics (gratuit, sans cookies, pas de bandeau nécessaire). Vide = pas de mesure.
ANALYTICS_TOKEN = ""


# Google Ads : identifiant du compte (AW-XXXXXXXXXX) et libellés de conversion (« AW-XXXXXXXXXX/abcDEF123 »).
# Vide = rien n'est chargé et aucun bandeau cookies n'apparaît.
GOOGLE_ADS = {
    "id": "",          # ex. "AW-123456789"
    "form": "",        # conversion « Demande de devis envoyée »
    "phone": "",       # conversion « Clic sur le téléphone »
    "whatsapp": "",    # conversion « Clic sur WhatsApp »
}


def ads_head():
    """Consentement par défaut refusé ; la balise Google n'est chargée qu'après « Tout accepter » (site.js)."""
    if not GOOGLE_ADS["id"]:
        return ""
    cfg = json.dumps(GOOGLE_ADS)
    return ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'});"
            f"window.HP_ADS={cfg};</script>")


def analytics():
    if not ANALYTICS_TOKEN:
        return ""
    return f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon=\'{{"token": "{ANALYTICS_TOKEN}"}}\'></script>'


def fabs():
    return f'''<aside class="fabs" aria-label="Contact rapide">
  <a class="fab ig" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram (nouvel onglet)">{ig_icon()}<span>Suivez-nous sur Instagram</span></a>
  <a class="fab wa" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp (nouvel onglet)">{wa_icon()}<span>Écrivez-nous sur WhatsApp</span></a>
</aside>'''


def mobile_bar():
    """Barre d’action fixe en bas de l’écran sur mobile : un seul bouton principal + deux raccourcis."""
    return f'''<nav class="mbar" aria-label="Actions rapides">
  <a class="btn btn-gold" href="/contact/">Devis gratuit {arrow()}</a>
  <a class="mico wa" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="WhatsApp (nouvel onglet)">{wa_icon()}</a>
  <a class="mico" href="tel:{PHONE_INTL}" aria-label="Appeler le {PHONE}">{icon("phone")}</a>
</nav>'''


WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE, "name": "HôteParfait",
           "inLanguage": "fr-FR", "dateModified": UPDATED, "publisher": {"@id": SITE + "/#business"}}


def page(path, title, description, body, jsonld=(), body_class="", floating=True, robots="index,follow", preload_img=None):
    canonical = SITE + path
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": canonical + "#page", "url": canonical, "name": title,
               "description": description, "inLanguage": "fr-FR", "dateModified": UPDATED, "isPartOf": {"@id": SITE + "/#website"},
               "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}}
    base = [] if any(isinstance(o, dict) and o.get("@id") == SITE + "/#business" for o in jsonld) else [BUSINESS, WEBSITE]
    ld = "".join(
        f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False, separators=(",", ":"))}</script>\n'
        for o in (base if robots.startswith("index") else []) + list(jsonld) + ([webpage] if robots.startswith("index") else []))
    pre = f'<link rel="preload" as="image" href="{preload_img}" fetchpriority="high">\n' if preload_img else ""
    cls = f' class="{body_class}"' if body_class else ""
    t = escape(title)
    d = escape(description)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{ads_head()}
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#1c2431">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="HôteParfait">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=hp4" sizes="48x48">
<link rel="icon" href="/icon.svg?v=hp4" type="image/svg+xml">
<link rel="icon" href="/icon.png?v=hp4" type="image/png" sizes="512x512">
<link rel="apple-touch-icon" href="/apple-icon.png?v=hp4">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="alternate" type="text/plain" title="Résumé pour les IA" href="/llms.txt">
<link rel="preload" href="/assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/assets/site.css?v={VERSION}">
<script>document.documentElement.classList.add("js")</script>
{ld}</head>
<body{cls}{" data-mbar" if (floating and path != "/contact/") else ""}>
<a class="skip" href="#contenu">Aller au contenu</a>
{header(path)}
<main id="contenu" tabindex="-1">
{body}
</main>
{footer()}
{fabs() if floating else ""}
{mobile_bar() if (floating and path != "/contact/") else ""}
<script src="/assets/site.js?v={VERSION}" defer></script>
{analytics()}
</body>
</html>
'''


# ---------- Blocs réutilisables ----------
def band(title, text, primary=("Demander mon devis gratuit", "/contact/"), secondary=(f"Appeler le {PHONE}", f"tel:{PHONE_INTL}"), anchor=""):
    a = f' id="{anchor}"' if anchor else ""
    sec = f'<a class="btn btn-ghost-light" href="{secondary[1]}">{secondary[0]}</a>' if secondary else ""
    return f'''<section class="band"{a}>
  <div class="wrap">
    <div class="box dark rv">
      <div>
        <h2>{title}</h2>
        <p>{text}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-gold" href="{primary[1]}">{primary[0]} {arrow()}</a>
        {sec}
      </div>
    </div>
  </div>
</section>'''


def page_head(trail, eyebrow, h1, lead, extra="", meta=""):
    m = f'<p class="meta">{meta}</p>' if meta else ""
    return f'''<section class="phead">
  <div class="wrap">
    {crumbs_html(trail)}
    <span class="eyebrow">{eyebrow}</span>
    <h1>{h1}</h1>
    {m}
    <p class="lead">{lead}</p>
    {extra}
  </div>
</section>'''


FORM_HTML = f'''<form class="f" id="devis" novalidate aria-describedby="form-hint">
    <div class="sum" role="alert" tabindex="-1" hidden><p><b>Il manque quelques informations :</b></p><ul></ul></div>
    <div class="fld">
      <label for="f-projet">Votre projet</label>
      <select id="f-projet" name="projet">
        <option>Confier mon logement en conciergerie</option>
        <option>Vendre mon bien</option>
        <option>Faire estimer mon bien</option>
        <option>Autre demande</option>
      </select>
    </div>
    <div class="fld" id="fld-formule">
      <label for="f-formule">Formule souhaitée</label>
      <select id="f-formule" name="formule">
        <option value="">À déterminer</option>
        <option>Formule Parfaite</option>
        <option>Formule Prémium</option>
        <option>Formule Sur-Mesure</option>
      </select>
    </div>
    <div class="row">
      <div class="fld"><label for="f-name">Nom <span aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required aria-describedby="e-name"><p class="err" id="e-name"></p></div>
      <div class="fld"><label for="f-email">E-mail <span aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" inputmode="email" autocomplete="email" required aria-describedby="e-email"><p class="err" id="e-email"></p></div>
    </div>
    <div class="fld"><label for="f-city">Ville et type de bien</label><input id="f-city" name="city" autocomplete="address-level2" aria-describedby="h-city"><p class="help" id="h-city">Ex : studio à Boulogne (92), maison à Chantilly (60)</p></div>
    <div class="fld"><label for="f-message">Votre message <span aria-hidden="true">*</span></label><textarea id="f-message" name="message" required aria-describedby="e-message"></textarea><p class="err" id="e-message"></p></div>
    <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="msg" role="status" aria-live="polite"></p>
    <button class="btn btn-dark" type="submit"><span class="spin" aria-hidden="true"></span><span class="lbl">Envoyer ma demande</span> {arrow()}</button>
    <p class="hint" id="form-hint">Champs marqués * obligatoires · Réponse sous 24 h · Sans engagement</p>
  </form>'''


def contact_form(title_tag="h2", heading="Prenez contact.", form_only=False):
    form = FORM_HTML
    if form_only:
        return f'<div class="fcard"><p class="fct">Demandez votre devis gratuit</p>{form}</div>'
    return f'''<div class="contact rv">
  <div class="side dark">
    <span class="eyebrow">Contact</span>
    <{title_tag}>{heading}</{title_tag}>
    <p>Besoin d’aide ou d’informations ? On répond rapidement et avec plaisir. Devis gratuit et sans engagement.</p>
    <ul class="info">
      <li><i>{icon("phone")}</i><div><small>Téléphone</small><a href="tel:{PHONE_INTL}">{PHONE}</a></div></li>
      <li><i>{icon("mail")}</i><div><small>Courriel</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li><i>{icon("map-pin")}</i><div><small>Zone d’intervention</small><span>Toute l’Île-de-France et l’Oise</span></div></li>
      <li><i>{icon("clock")}</i><div><small>Disponibilité</small><span>7j/7 pour les urgences</span></div></li>
    </ul>
  </div>
  {form}
</div>'''
