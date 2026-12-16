"""Génère toutes les pages du site HôteParfait.

Utilisation : python3 build.py DOSSIER_DE_SORTIE
Le dossier « static » est copié tel quel, puis chaque page est écrite en HTML.
"""
import json
import os
import shutil
import sys
from html import escape

from layout import (SITE, UPDATED, PHONE, PHONE_INTL, EMAIL, INSTAGRAM, WHATSAPP, BUSINESS, page, icon, arrow, stars,
                    band, page_head, contact_form, breadcrumb, crumbs_html, wa_icon, ig_icon)
from data import SERVICES, PLANS, REVIEWS, FAQ, CITIES

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {}  # chemin -> html


def add(path, html):
    PAGES[path] = html


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def faq_block(items, h="h3", first_open=True):
    out = []
    for i, (q, a) in enumerate(items):
        op = " open" if (first_open and i == 0) else ""
        out.append(f'<details{op}><summary><{h}>{escape(q)}</{h}></summary><p>{escape(a)}</p></details>')
    return '<div class="faq">' + "".join(out) + "</div>"


def faq_ld(items, path):
    return {"@context": "https://schema.org", "@type": "FAQPage", "@id": SITE + path + "#faq", "url": SITE + path,
            "inLanguage": "fr-FR", "dateModified": UPDATED, "author": {"@id": SITE + "/#business"},
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def plan_cards(compact=False):
    out = []
    for i, p in enumerate(PLANS):
        hot = " hot" if p.get("hot") else ""
        tag = '<span class="tag">Le plus choisi</span>' if p.get("hot") else ""
        note = f'<small>{p["note"]}</small>' if p["note"] else ""
        btn_cls = "btn" if p.get("hot") else "btn btn-dark"
        out.append(f'''<article class="plan{hot} rv d{i}">
  {tag}<h3>{p["name"]}</h3>
  <p class="sub">{p["sub"]}</p>
  <div class="price"><b>{p["price"]}</b>{note}</div>
  <a class="{btn_cls}" href="/contact/?formule={p["key"]}">Choisir cette formule</a>
  <hr><p class="inc">{p["inc"]}</p>
  {checks(p["items"])}
</article>''')
    return '<div class="plans">' + "".join(out) + "</div>"


def review_cards():
    out = []
    for i, (txt, who, role) in enumerate(REVIEWS):
        out.append(f'''<figure class="review rv d{i}">
  {icon("quote", "q")}{stars()}
  <blockquote>{escape(txt)}</blockquote>
  <footer><b>{escape(who)}</b>{role}</footer>
</figure>''')
    return '<div class="reviews">' + "".join(out) + "</div>"


def zone_cards(exclude=None):
    out = []
    for c in CITIES:
        if c["slug"] == exclude:
            continue
        out.append(f'''<a class="zone rv" href="/conciergerie-airbnb-{c["slug"]}/"><b>{c["name"]}</b><small>{c["dept"]}</small><span class="go">Voir la page →</span></a>''')
    return '<div class="zones">' + "".join(out) + "</div>"


def service_ld():
    return {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/services/#service",
            "serviceType": "Conciergerie de location courte durée", "provider": {"@id": SITE + "/#business"},
            "areaServed": BUSINESS["areaServed"], "url": SITE + "/services/",
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services de conciergerie",
                                "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "description": s["sub"]}} for s in SERVICES]}}


def offers_ld():
    return {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/tarifs/#formules",
            "name": "Formules de conciergerie HôteParfait", "provider": {"@id": SITE + "/#business"}, "url": SITE + "/tarifs/",
            "offers": [{"@type": "Offer", "name": p["name"], "description": p["sub"] + " " + ("Commission " + p["note"].replace("à partir de · sur vos", "à partir de " + p["price"] + " des") if p["note"] else "Tarif sur devis.")} for p in PLANS]}


# ======================================================================
# ACCUEIL
# ======================================================================
def home():
    svc = "".join(f'''<article class="card rv d{i % 3}">
  <span class="ico">{icon(s["icon"])}</span>
  <h3>{s["name"]}</h3><p class="sub">{s["sub"]}</p>
  {checks(s["items"])}
</article>''' for i, s in enumerate(SERVICES))
    marquee_items = ["Val-d’Oise (95)", "Oise (60)", "Hauts-de-Seine (92)", "Seine-Saint-Denis (93)", "Location courte durée", "Airbnb · Booking"]
    mq = "".join(f"<span>{m}</span><span class=\"s\" aria-hidden=\"true\">✦</span>" for m in marquee_items)
    steps = [("01", "Échange & estimation", "On découvre votre bien, vos attentes et on estime votre potentiel de revenus locatifs."),
             ("02", "Mise en valeur", "Photos, annonce optimisée, tarification dynamique : votre logement se démarque."),
             ("03", "Gestion complète", "Réservations, accueil, ménage, communication. On s’occupe de tout, 7j/7."),
             ("04", "Vous encaissez", "Compte-rendu mensuel clair et revenus optimisés. Vous profitez, sereinement.")]
    st = "".join(f'<li class="rv d{i}"><span class="n">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (n, t, d) in enumerate(steps))
    body = f'''
<section class="hero">
  <div class="wrap grid">
    <div>
      <span class="chip rv">Conciergerie et immobilier · IDF et Oise</span>
      <h1 class="rv d1">Votre sérénité, <span>notre priorité.</span></h1>
      <p class="lead rv d2">Nous gérons votre location courte durée de A à Z : ménage, accueil, communication et optimisation des revenus. Chaque bien traité comme le nôtre. <strong>Moins de stress, plus de revenus.</strong></p>
      <div class="btn-row rv d3">
        <a class="btn btn-dark" href="/contact/">Obtenir mon devis gratuit {arrow()}</a>
        <a class="btn btn-light" href="/services/">Découvrir nos services</a>
      </div>
      <div class="trust rv d3">
        <span class="dots" aria-hidden="true"><i style="background:#cbbfa3"></i><i style="background:#2f4b4d"></i><i style="background:#b39a6e"></i><i style="background:#3a4a48"></i></span>
        <span>{stars()}Des propriétaires sereins, des voyageurs ravis</span>
      </div>
    </div>
    <div class="photo rv d2">
      <img src="/images/home-3678955_1280.jpg" alt="Salon élégant d’un logement géré par HôteParfait" width="1280" height="853" fetchpriority="high">
      <div class="float f1"><b>7j/7</b><small>assistance voyageurs</small></div>
      <div class="float f2"><b>+30%</b><small>de revenus en moyenne (estimation)</small></div>
    </div>
  </div>
</section>

<section class="strip" aria-label="Chiffres clés">
  <div class="marquee" aria-hidden="true"><div>{mq}{mq}</div></div>
  <div class="wrap stats">
    <div><b>7j/7</b><small>Assistance voyageurs</small></div>
    <div><b>100%</b><small>Bien traité comme le nôtre</small></div>
    <div><b>24 h</b><small>Pour répondre à votre demande</small></div>
    <div><b>4</b><small>Départements couverts</small></div>
  </div>
</section>

<section class="sec" id="services">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Nos services</span>
      <h2>Optimisez vos locations, sans effort.</h2>
      <p>Une gestion complète et transparente. Vous gardez le contrôle, nous gérons le quotidien.</p>
    </div>
    <div class="cards">{svc}</div>
    <p class="after"><a class="btn btn-light" href="/services/">Voir le détail de nos services {arrow()}</a></p>
  </div>
</section>

<section class="sec dark" id="methode">
  <div class="wrap method">
    <div>
      <span class="eyebrow rv">Notre méthode</span>
      <h2 class="rv">Simple comme bonjour.</h2>
      <p class="intro rv">De la première estimation à votre relevé mensuel, on s’occupe de tout. Vous n’avez plus qu’à profiter.</p>
      <ol class="steps">{st}</ol>
    </div>
    <figure class="quote rv d1">
      <img src="/images/connexion1.jpg" alt="Intérieur lumineux et accueillant préparé par HôteParfait" width="1400" height="933" loading="lazy">
      <figcaption><b>« Moins de stress, plus de revenus. »</b><small>On s’occupe de tout, vous profitez.</small></figcaption>
    </figure>
  </div>
</section>

<section class="sec" id="tarifs">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Nos formules</span>
      <h2>Choisissez votre formule.</h2>
      <p>Des offres claires pour une gestion sans stress. Devis gratuit et sans engagement.</p>
    </div>
    {plan_cards()}
    <p class="note">Le pourcentage s’applique à vos revenus locatifs. <a href="/tarifs/">Comparer les formules en détail</a></p>
  </div>
</section>

<section class="sec" id="zones" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Nos zones</span>
      <h2>Près de chez vous, vraiment.</h2>
      <p>Basés à Eaubonne, nous gérons des logements dans le Val-d’Oise, l’Oise, les Hauts-de-Seine et la Seine-Saint-Denis.</p>
    </div>
    {zone_cards()}
    <p class="after"><a class="more" href="/zones/">Voir toutes nos zones d’intervention {arrow()}</a></p>
  </div>
</section>

<section class="sec" id="avis" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Ils nous font confiance</span>
      <h2>Les avis de nos clients</h2>
    </div>
    {review_cards()}
  </div>
</section>

<section class="sec" style="padding-top:20px">
  <div class="narrow">
    <div class="sec-head rv">
      <span class="eyebrow">Questions fréquentes</span>
      <h2>Vous vous demandez…</h2>
    </div>
    <div class="rv">{faq_block(FAQ[:4])}</div>
    <p class="after"><a class="more" href="/faq/">Toutes les questions fréquentes {arrow()}</a></p>
  </div>
</section>

{band("Prêt à louer l’esprit tranquille ?", "Parlez-nous de votre bien : on estime son potentiel et on vous répond sous 24 h, gratuitement et sans engagement.", anchor="contact")}
'''
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE, "name": "HôteParfait",
               "inLanguage": "fr-FR", "dateModified": UPDATED, "publisher": {"@id": SITE + "/#business"}}
    add("/", page("/", "Conciergerie Airbnb Île-de-France et Oise | HôteParfait",
                  "Conciergerie Airbnb et Booking dans le 95, le 60, le 92 et le 93 : gestion de A à Z, ménage, accueil des voyageurs, revenus optimisés. Devis gratuit.",
                  body, jsonld=[BUSINESS, website, faq_ld(FAQ[:4], "/")], preload_img="/images/home-3678955_1280.jpg"))


# ======================================================================
# SERVICES
# ======================================================================
def services():
    trail = [("Services", "/services/")]
    blocks = "".join(f'''<article class="svc rv" id="{s["slug"]}">
  <div>
    <span class="ico">{icon(s["icon"])}</span>
    <h2>{s["name"]}</h2>
    <p class="sub">{s["sub"]}</p>
  </div>
  <div class="body">
    {"".join(f"<p>{escape(p)}</p>" for p in s["body"])}
    {checks(s["items"])}
  </div>
</article>''' for s in SERVICES)
    immo = f'''<article class="svc rv" id="immobilier">
  <div>
    <span class="ico">{icon("home")}</span>
    <h2>Conseil immobilier</h2>
    <p class="sub">Un regard de terrain sur votre projet.</p>
  </div>
  <div class="body">
    <p>HôteParfait est aussi une activité de conseil immobilier. Que vous hésitiez entre louer en courte durée et vendre, ou que vous prépariez la vente de votre bien, nous vous accompagnons avec notre connaissance du marché local.</p>
    <p>Parlez-nous de votre projet lors de votre demande : nous vous dirons franchement ce qui nous semble le plus intéressant pour vous.</p>
  </div>
</article>'''
    body = f'''{page_head(trail, "Nos services", "Tout ce qu’il faut pour louer, sans rien gérer.",
                         "Ménage, accueil, communication, maintenance, suivi financier : nous prenons en charge chaque étape de votre location courte durée sur Airbnb et Booking. Vous gardez le contrôle, nous gérons le quotidien.",
                         extra=f'<div class="btn-row"><a class="btn btn-dark" href="/contact/">Demander mon devis gratuit {arrow()}</a><a class="btn btn-light" href="/tarifs/">Voir les tarifs</a></div>')}
<section class="sec" style="padding-top:30px">
  <div class="wrap">{blocks}{immo}</div>
</section>
<section class="sec dark">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Comment ça se passe</span><h2>Quatre étapes, zéro prise de tête.</h2></div>
    <div class="cards">
      <article class="card rv" style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.1)"><span class="ico" style="background:transparent;color:var(--gold-light);border-color:rgba(248,244,238,.2)">{icon("phone")}</span><h3>1. On échange</h3><p class="sub" style="color:rgba(248,244,238,.7)">Vous nous présentez votre bien et vos attentes. Nous estimons son potentiel de revenus.</p></article>
      <article class="card rv d1" style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.1)"><span class="ico" style="background:transparent;color:var(--gold-light);border-color:rgba(248,244,238,.2)">{icon("camera")}</span><h3>2. On met en valeur</h3><p class="sub" style="color:rgba(248,244,238,.7)">Photos, annonce optimisée et prix ajustés : votre logement se démarque sur Airbnb et Booking.</p></article>
      <article class="card rv d2" style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.1)"><span class="ico" style="background:transparent;color:var(--gold-light);border-color:rgba(248,244,238,.2)">{icon("trending")}</span><h3>3. On gère, vous encaissez</h3><p class="sub" style="color:rgba(248,244,238,.7)">Réservations, accueil, ménage, imprévus : on s’occupe de tout. Vous recevez un récapitulatif chaque mois.</p></article>
    </div>
  </div>
</section>
<div style="height:110px"></div>
{band("Un service vous intéresse ?", "Dites-nous ce dont votre logement a besoin : nous composons l’offre qui vous convient.")}
'''
    add("/services/", page("/services/", "Services de conciergerie Airbnb | HôteParfait",
                           "Ménage et linge, accueil, communication voyageurs, maintenance, suivi des revenus, options sur-mesure : tous les services de conciergerie Airbnb d’HôteParfait.",
                           body, jsonld=[service_ld(), breadcrumb(trail)]))


# ======================================================================
# TARIFS
# ======================================================================
def tarifs():
    trail = [("Tarifs", "/tarifs/")]
    rows = [
        ("Création et gestion de l’annonce", 1, 1), ("Optimisation des prix", 1, 1), ("Réservations et calendrier", 1, 1),
        ("Communication avec les voyageurs", 1, 1), ("Remise des clés (check-in / check-out)", 1, 1),
        ("Ménage professionnel entre les séjours", 1, 1), ("Blanchisserie (linge & serviettes)", 1, 1), ("Assistance 7j/7", 1, 1),
        ("Photographie professionnelle", 0, 1), ("Consommables (savon, papier…)", 0, 1), ("Maintenance légère & dépannage rapide", 0, 1),
        ("Accueil personnalisé (physique ou autonome)", 0, 1), ("Réassort du linge si besoin", 0, 1),
        ("Compte-rendu mensuel des performances", 0, 1), ("Suivi des avis et réponses", 0, 1),
    ]
    yes = '<td class="y">✓</td>'
    no = '<td class="n">—</td>'
    tr = "".join(f'<tr><td>{escape(r[0])}</td>{yes if r[1] else no}{yes if r[2] else no}<td class="y">✓</td></tr>' for r in rows)
    tarif_faq = [FAQ[2], FAQ[3], ("Le pourcentage est-il le même pour tous les logements ?",
                                  "Les formules démarrent à 10 % et 15 % des revenus locatifs. Le taux exact dépend de votre bien et des services choisis : il est fixé clairement dans votre devis, avant tout engagement."),
                 FAQ[7]]
    body = f'''{page_head(trail, "Tarifs et formules", "Des tarifs clairs, au pourcentage.",
                         "Pas d’abonnement fixe : notre rémunération est un pourcentage de vos revenus locatifs. Quand votre logement rapporte, nous sommes rémunérés ; nos intérêts sont alignés sur les vôtres.")}
<section class="sec" style="padding-top:40px">
  <div class="wrap">
    {plan_cards()}
    <p class="note">Formules « à partir de » : le taux exact dépend de votre bien et des services choisis, il est fixé dans votre devis gratuit.</p>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Comparatif</span><h2>Ce qui est inclus, formule par formule.</h2></div>
    <div class="scroll rv">
      <table class="cmp">
        <thead><tr><th scope="col">Service</th><th scope="col">Parfaite<small>dès 10 %</small></th><th scope="col">Prémium<small>dès 15 %</small></th><th scope="col">Sur-Mesure<small>sur devis</small></th></tr></thead>
        <tbody>{tr}<tr><td>Options à la carte (accueil VIP, décoration…)</td>{no}{no}<td class="y">✓</td></tr></tbody>
      </table>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Exemple de calcul</span><h2>Concrètement, ça donne quoi ?</h2>
      <p>Exemple indicatif pour un mois où votre logement génère 2 000 € de revenus locatifs.</p></div>
    <div class="calc rv">
      <div><b>2 000 €</b><small>revenus locatifs du mois (exemple)</small></div>
      <div><b>200 €</b><small>Formule Parfaite à 10 %</small></div>
      <div><b>300 €</b><small>Formule Prémium à 15 %</small></div>
    </div>
    <p class="note">Montants donnés à titre d’illustration, sur la base des taux de départ. Votre devis précise le taux et ce qu’il couvre.</p>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Questions sur les tarifs</span><h2>Bon à savoir</h2></div>
    <div class="rv">{faq_block(tarif_faq)}</div>
  </div>
</section>
{band("Combien pourrait rapporter votre logement ?", "Demandez votre devis : nous estimons gratuitement le potentiel de votre bien et vous proposons la formule adaptée.")}
'''
    add("/tarifs/", page("/tarifs/", "Tarifs conciergerie Airbnb : formules dès 10 % | HôteParfait",
                         "Formule Parfaite dès 10 %, Prémium dès 15 % des revenus locatifs, Sur-Mesure sur devis. Comparatif et exemple de calcul. Devis gratuit.",
                         body, jsonld=[offers_ld(), breadcrumb(trail)]))


# ======================================================================
# ZONES + VILLES
# ======================================================================
def zones():
    trail = [("Zones d’intervention", "/zones/")]
    depts = [
        ("Val-d’Oise (95)", "Notre département d’origine : nous sommes basés à Eaubonne.", ["eaubonne", "enghien-les-bains", "cergy"],
         "Et les communes voisines : Ermont, Montmorency, Saint-Gratien, Soisy-sous-Montmorency, Sannois, Franconville…"),
        ("Seine-Saint-Denis (93)", "Aux portes de Paris, autour des grands lieux d’événements.", ["saint-denis"], "Et les communes proches, sur demande."),
        ("Oise (60)", "Le sud de l’Oise et ses destinations de week-end.", ["chantilly"], "Et les environs de Chantilly, sur demande."),
        ("Hauts-de-Seine (92)", "Nous intervenons aussi dans les Hauts-de-Seine.", [], "Indiquez votre commune dans votre demande de devis : nous vous confirmons rapidement."),
    ]
    by = {c["slug"]: c for c in CITIES}
    blocks = []
    for name, txt, slugs, more in depts:
        links = "".join(f'<a class="zone" href="/conciergerie-airbnb-{s}/"><b>{by[s]["name"]}</b><small>{by[s]["cp"]}</small><span class="go">Voir la page →</span></a>' for s in slugs)
        grid = f'<div class="zones" style="margin-top:20px">{links}</div>' if links else ""
        blocks.append(f'''<div class="rv" style="padding:40px 0;border-top:1px solid var(--line)">
  <h2 style="font-size:clamp(28px,3.6vw,38px)">{name}</h2>
  <p style="margin-top:8px;color:var(--muted)">{txt}</p>
  {grid}
  <p style="margin-top:16px;color:var(--ink-soft)">{more}</p>
</div>''')
    body = f'''{page_head(trail, "Zones d’intervention", "Où gérons-nous votre logement ?",
                         "Depuis notre base d’Eaubonne, nous intervenons dans le Val-d’Oise, la Seine-Saint-Denis, l’Oise et les Hauts-de-Seine. Votre commune n’apparaît pas ? Demandez-nous : nous étudions chaque demande.")}
<section class="sec" style="padding-top:20px">
  <div class="wrap">{"".join(blocks)}</div>
</section>
{band("Votre logement est dans notre zone ?", "Envoyez-nous son adresse et son type : nous vous confirmons sous 24 h et estimons son potentiel.")}
'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Pages conciergerie par ville",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/conciergerie-airbnb-{c['slug']}/", "name": f"Conciergerie Airbnb à {c['name']}"} for i, c in enumerate(CITIES)]}
    add("/zones/", page("/zones/", "Zones d’intervention : 95, 60, 92, 93 | HôteParfait",
                        "Conciergerie Airbnb à Eaubonne, Enghien-les-Bains, Cergy, Saint-Denis, Chantilly et alentours : découvrez où HôteParfait gère votre location courte durée.",
                        body, jsonld=[ld, breadcrumb(trail)]))


def city(c):
    path = f"/conciergerie-airbnb-{c['slug']}/"
    trail = [("Zones", "/zones/"), (c["name"], path)]
    facts = "".join(f'<div class="fact rv d{i}"><small>{escape(k)}</small><b>{escape(v)}</b></div>' for i, (k, v) in enumerate(c["facts"]))
    why = "".join(f"<p>{escape(p)}</p>" for p in c["why"])
    focus = "".join(f'''<article class="card rv d{i}"><span class="ico">{icon(["map-pin", "trending", "key-round"][i])}</span><h3>{escape(t)}</h3><p class="sub">{escape(d)}</p></article>''' for i, (t, d) in enumerate(c["focus"]))
    body = f'''{page_head(trail, f"Conciergerie Airbnb · {c['dept']}", f"Conciergerie Airbnb à {c['name']}", escape(c["lead"]),
                         extra=f'<div class="btn-row"><a class="btn btn-dark" href="/contact/">Estimer mon logement gratuitement {arrow()}</a><a class="btn btn-light" href="/tarifs/">Voir les tarifs</a></div><div class="facts">{facts}</div>')}
<section class="sec" style="padding-top:40px">
  <div class="wrap split">
    <div class="rv">
      <span class="eyebrow">Le marché local</span>
      <h2>{escape(c["why_title"])}</h2>
      <div class="prose">{why}</div>
    </div>
    <aside class="aside dark rv d1">
      <span class="eyebrow">Vos futurs voyageurs</span>
      <h2 style="font-size:30px;margin-top:12px">Qui réserve à {c["name"]} ?</h2>
      {checks(c["guests"])}
      <a class="btn btn-gold" style="margin-top:28px" href="/contact/">Parler de mon logement {arrow()}</a>
    </aside>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Notre approche à {c["name"]}</span><h2>Ce que nous faisons pour votre bien.</h2>
      <p>En plus de la gestion complète (annonce, réservations, ménage, accueil, suivi des revenus), nous adaptons notre travail à votre ville.</p></div>
    <div class="cards">{focus}</div>
    <p class="after"><a class="more" href="/services/">Tous nos services en détail {arrow()}</a></p>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos formules</span><h2>Dès 10 % de vos revenus locatifs.</h2>
      <p>Formule Parfaite dès 10 %, Prémium dès 15 %, Sur-Mesure sur devis. Devis gratuit et sans engagement.</p></div>
    <p class="center rv"><a class="btn btn-dark" href="/tarifs/">Comparer les formules {arrow()}</a></p>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Questions</span><h2>Conciergerie à {c["name"]} : vos questions</h2></div>
    <div class="rv">{faq_block(c["faq"])}</div>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nous intervenons aussi à</span><h2>Nos autres zones</h2></div>
    {zone_cards(exclude=c["slug"])}
  </div>
</section>
{band(f"Votre logement à {c['name']} mérite mieux.", "Demandez votre devis : nous estimons gratuitement son potentiel et vous répondons sous 24 h.")}
'''
    ld = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + path + "#service",
          "name": f"Conciergerie Airbnb à {c['name']}", "serviceType": "Conciergerie de location courte durée",
          "provider": {"@id": SITE + "/#business"}, "url": SITE + path,
          "areaServed": {"@type": "City", "name": c["name"], "address": {"@type": "PostalAddress", "postalCode": c["cp"], "addressCountry": "FR"}},
          "offers": {"@type": "Offer", "description": "Commission à partir de 10 % des revenus locatifs, devis gratuit."}}
    add(path, page(path, c["title"], c["desc"], body, jsonld=[ld, breadcrumb(trail)]))


# ======================================================================
# À PROPOS
# ======================================================================
def about():
    trail = [("À propos", "/a-propos/")]
    values = [("home", "Chaque bien traité comme le nôtre", "Nous gérons votre logement avec le même soin que s’il était à nous : propreté, entretien, respect des lieux et des voisins."),
              ("receipt-text", "La transparence", "Un récapitulatif mensuel clair de vos revenus et de vos dépenses. Vous savez toujours où en est votre bien."),
              ("clock", "La réactivité", "Assistance 7j/7 pour les voyageurs, réponse sous 24 h pour les propriétaires. Les imprévus se règlent vite.")]
    vals = "".join(f'<article class="card rv d{i}"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p class="sub">{d}</p></article>' for i, (ic, t, d) in enumerate(values))
    body = f'''{page_head(trail, "À propos", "Une conciergerie de proximité, basée à Eaubonne.",
                         "HôteParfait est une conciergerie de location courte durée et une activité de conseil immobilier, dirigée par Lucas Azer. Notre promesse tient en une phrase : votre sérénité, notre priorité.")}
<section class="sec" style="padding-top:30px">
  <div class="wrap split">
    <div class="prose rv">
      <h2 style="margin-top:0">Pourquoi HôteParfait ?</h2>
      <p>Louer son logement sur Airbnb ou Booking peut rapporter bien plus qu’une location classique. Mais entre les messages des voyageurs, les arrivées à toute heure, le ménage, le linge et les imprévus, la gestion prend vite tout votre temps.</p>
      <p>HôteParfait est né pour ça : prendre en charge tout le quotidien de votre location, pour que vous en gardiez uniquement les revenus et la tranquillité.</p>
      <h2>Une équipe sur le terrain</h2>
      <p>Nous sommes installés à Eaubonne, dans le Val-d’Oise. Cette proximité nous permet d’intervenir rapidement chez vous et chez vos voyageurs, dans le 95, le 93, le 92 et l’Oise.</p>
      <p>Nous travaillons aussi bien avec des propriétaires d’un studio qu’avec des propriétaires de plusieurs logements, avec des formules adaptées à chacun.</p>
    </div>
    <figure class="quote rv d1">
      <img src="/images/connexion1.jpg" alt="Logement lumineux préparé par HôteParfait" width="1400" height="933" loading="lazy">
      <figcaption><b>« Chaque bien traité comme le nôtre. »</b><small>HôteParfait, Eaubonne (95)</small></figcaption>
    </figure>
  </div>
</section>
<section class="sec" style="padding-top:40px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos engagements</span><h2>Ce qui guide notre travail.</h2></div>
    <div class="cards">{vals}</div>
  </div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Ils nous font confiance</span><h2>Ce qu’en disent nos clients</h2></div>
    {review_cards()}
  </div>
</section>
{band("Faisons connaissance.", "Un appel ou un message suffit pour parler de votre logement et voir si nous sommes faits pour travailler ensemble.")}
'''
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/a-propos/", "inLanguage": "fr-FR",
          "about": {"@id": SITE + "/#business"}, "dateModified": UPDATED}
    add("/a-propos/", page("/a-propos/", "À propos d’HôteParfait, conciergerie Airbnb à Eaubonne",
                           "HôteParfait, conciergerie courte durée et conseil immobilier dirigée par Lucas Azer à Eaubonne (95) : soin, transparence, réactivité.",
                           body, jsonld=[ld, breadcrumb(trail)]))


# ======================================================================
# CONTACT
# ======================================================================
def contact():
    trail = [("Contact", "/contact/")]
    body = f'''{page_head(trail, "Devis gratuit", "Parlons de votre logement.",
                         "Remplissez le formulaire ou appelez-nous : nous estimons gratuitement le potentiel de votre bien et vous répondons sous 24 h, sans engagement.")}
<section class="sec" style="padding-top:20px">
  <div class="wrap">{contact_form()}</div>
</section>
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Plus rapide ?</span><h2>Écrivez-nous directement.</h2></div>
    <div class="btn-row rv" style="justify-content:center">
      <a class="btn btn-dark" href="tel:{PHONE_INTL}">{icon("phone")} {PHONE}</a>
      <a class="btn btn-light" href="{WHATSAPP}" target="_blank" rel="noopener">{wa_icon()} WhatsApp</a>
      <a class="btn btn-light" href="mailto:{EMAIL}">{icon("mail")} {EMAIL}</a>
    </div>
  </div>
</section>
'''
    ld = {"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/contact/", "inLanguage": "fr-FR", "about": {"@id": SITE + "/#business"}}
    add("/contact/", page("/contact/", "Contact et devis gratuit | HôteParfait, conciergerie Airbnb",
                          "Demandez votre devis gratuit de conciergerie Airbnb : formulaire, téléphone 06 66 93 68 60, WhatsApp ou e-mail. Réponse sous 24 h, sans engagement.",
                          body, jsonld=[ld, breadcrumb(trail)]))


# ======================================================================
# FAQ
# ======================================================================
def faq():
    trail = [("Questions fréquentes", "/faq/")]
    body = f'''{page_head(trail, "Questions fréquentes", "Tout savoir sur la conciergerie HôteParfait.",
                         "Tarifs, zones d’intervention, ménage, accueil des voyageurs, réglementation, suivi de vos revenus : les réponses aux questions que se posent les propriétaires avant de nous confier leur logement.",
                         meta=f'Par l’équipe HôteParfait · Mis à jour le <time datetime="{UPDATED}">16 décembre 2026</time>')}
<section class="sec" style="padding-top:10px">
  <div class="narrow">{faq_block(FAQ, h="h2")}</div>
</section>
{band("Une autre question ?", "On vous répond sous 24 h, gratuitement et sans engagement.")}
'''
    add("/faq/", page("/faq/", "FAQ conciergerie Airbnb en Île-de-France | HôteParfait",
                      "Tarifs, zones, ménage, accueil des voyageurs, réglementation, revenus : les réponses aux questions des propriétaires sur la conciergerie HôteParfait.",
                      body, jsonld=[faq_ld(FAQ, "/faq/"), breadcrumb(trail)]))


# ======================================================================
# RÉSERVER
# ======================================================================
def reserver():
    trail = [("Réserver", "/reserver/")]
    body = f'''{page_head(trail, "Réservation en ligne", "Réservez votre séjour",
                         "Choisissez votre logement, vos dates et réservez en direct, au meilleur prix. Disponibilités en temps réel et paiement sécurisé.")}
<section style="padding-bottom:60px">
  <div class="wrap">
    <div class="booking"><iframe src="https://app.guestlucky.io/book/gl_kG8B5ojZZe9TbNkxMBN5LArNmmHQaG70" title="Réservation des logements HôteParfait" loading="lazy" allowfullscreen></iframe></div>
    <p class="center" style="margin-top:34px">Une question avant de réserver ? Appelez-nous au <a href="tel:{PHONE_INTL}" style="color:var(--gold-light)">{PHONE}</a> ou écrivez-nous.</p>
    <div class="btn-row" style="justify-content:center;margin-top:18px">
      <a class="btn btn-ghost-light" href="{WHATSAPP}" target="_blank" rel="noopener">{wa_icon()} Écrire sur WhatsApp</a>
      <a class="btn btn-ghost-light" href="{INSTAGRAM}" target="_blank" rel="noopener">{ig_icon()} Voir nos logements sur Instagram</a>
    </div>
  </div>
</section>
'''
    add("/reserver/", page("/reserver/", "Réserver un logement | HôteParfait",
                           "Réservez en direct un logement géré par HôteParfait en Île-de-France et dans l’Oise : disponibilités en temps réel, meilleur prix, paiement sécurisé.",
                           body, jsonld=[breadcrumb(trail)], body_class="night", floating=False))


# ======================================================================
# PAGES LÉGALES + 404
# ======================================================================
def legal():
    ml = f'''<h2>1. Éditeur du site</h2>
<p>Le présent site est édité par <strong>HôteParfait</strong>, entreprise individuelle (auto-entrepreneur).</p>
<ul><li>Représentant légal : Lucas Azer</li><li>Adresse : 27 rue de Soisy, 95600 Eaubonne, France</li><li>SIRET : 940 430 341 00021</li>
<li>Numéro de TVA : TVA non applicable, article 293 B du Code général des impôts</li><li>E-mail : <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Téléphone : <a href="tel:{PHONE_INTL}">{PHONE}</a></li></ul>
<h2>2. Directeur de la publication</h2>
<p>Le directeur de la publication est Lucas Azer, en qualité de représentant de HôteParfait.</p>
<h2>3. Hébergement</h2>
<p>Le site est hébergé par Hostinger International Ltd., 61 Lordou Vironos Street, 6023 Larnaca, Chypre. Site web : <a href="https://www.hostinger.fr" rel="noopener">www.hostinger.fr</a>.</p>
<h2>4. Propriété intellectuelle</h2>
<p>L’ensemble des contenus présents sur ce site (textes, visuels, logo, photographies, charte graphique) est protégé par le droit de la propriété intellectuelle et demeure la propriété de HôteParfait ou de ses partenaires. Toute reproduction, représentation ou diffusion, totale ou partielle, sans autorisation écrite préalable, est interdite et constituerait une contrefaçon.</p>
<h2>5. Responsabilité</h2>
<p>HôteParfait s’efforce d’assurer l’exactitude des informations diffusées sur ce site, sans toutefois pouvoir en garantir l’exhaustivité ou l’absence d’erreurs. Les informations sont fournies à titre indicatif et sont susceptibles d’évoluer.</p>
<h2>6. Liens hypertextes</h2>
<p>Ce site peut contenir des liens vers des sites tiers (Airbnb, Booking.com…). HôteParfait n’exerce aucun contrôle sur ces sites et décline toute responsabilité quant à leur contenu.</p>
<h2>7. Données personnelles</h2>
<p>Le traitement de vos données personnelles est décrit dans notre <a href="/politique-de-confidentialite/">politique de confidentialité</a>.</p>
<h2>8. Droit applicable</h2>
<p>Les présentes mentions légales sont régies par le droit français. En cas de litige, et à défaut de résolution amiable, les tribunaux français seront compétents.</p>'''
    pc = f'''<p>HôteParfait accorde une grande importance à la protection de votre vie privée. La présente politique explique quelles données nous collectons, pourquoi, et quels sont vos droits, conformément au Règlement Général sur la Protection des Données (RGPD, Règlement UE 2016/679) et à la loi « Informatique et Libertés ».</p>
<h2>1. Responsable du traitement</h2>
<p>Le responsable du traitement des données est HôteParfait (Lucas Azer), 27 rue de Soisy, 95600 Eaubonne. Pour toute question relative à vos données : <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Données collectées</h2>
<p>Nous collectons uniquement les données que vous nous transmettez volontairement via le formulaire de contact :</p>
<ul><li>votre nom ;</li><li>votre adresse e-mail ;</li><li>la ville ou le bien concerné ;</li><li>la formule souhaitée ;</li><li>le contenu de votre message.</li></ul>
<p>Aucune donnée sensible n’est demandée. Le site ne collecte pas de données à votre insu.</p>
<h2>3. Finalité du traitement</h2>
<p>Vos données sont utilisées exclusivement pour :</p>
<ul><li>répondre à votre demande de contact ou de devis ;</li><li>assurer le suivi de notre relation commerciale éventuelle.</li></ul>
<p>La base légale de ce traitement est votre consentement et/ou l’exécution de mesures précontractuelles prises à votre demande.</p>
<h2>4. Durée de conservation</h2>
<p>Vos données sont conservées pendant la durée nécessaire au traitement de votre demande, puis archivées au maximum 3 ans à compter de notre dernier contact en l’absence de relation contractuelle. En cas de contrat, les durées légales (comptables et fiscales, jusqu’à 10 ans) s’appliquent.</p>
<h2>5. Destinataires des données</h2>
<p>Vos données sont destinées uniquement à HôteParfait. Elles ne sont ni vendues, ni louées, ni cédées à des tiers à des fins commerciales. Elles peuvent transiter par notre fournisseur de messagerie pour l’acheminement de votre e-mail. Les messages envoyés via le formulaire de contact sont acheminés par le service Web3Forms. Les réservations en ligne passent par le module de réservation GuestLucky, qui traite les données nécessaires à votre séjour.</p>
<h2>6. Vos droits</h2>
<p>Conformément au RGPD, vous disposez des droits suivants sur vos données :</p>
<ul><li>droit d’accès ;</li><li>droit de rectification ;</li><li>droit à l’effacement ;</li><li>droit à la limitation du traitement ;</li><li>droit d’opposition ;</li><li>droit à la portabilité.</li></ul>
<p>Pour exercer ces droits, contactez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous disposez également du droit d’introduire une réclamation auprès de la CNIL (<a href="https://www.cnil.fr" rel="noopener">www.cnil.fr</a>).</p>
<h2>7. Cookies</h2>
<p>Ce site n’utilise pas de cookies publicitaires ni de traceurs de suivi. Seuls des cookies strictement nécessaires au bon fonctionnement du site peuvent être utilisés ; ils ne nécessitent pas votre consentement. Le module de réservation GuestLucky, affiché sur la page Réserver, peut utiliser ses propres cookies nécessaires à la réservation.</p>
<h2>8. Sécurité</h2>
<p>Nous mettons en œuvre des mesures techniques et organisationnelles raisonnables afin de protéger vos données contre tout accès, altération ou divulgation non autorisés.</p>
<h2>9. Modifications</h2>
<p>Cette politique peut être amenée à évoluer. La date de dernière mise à jour figure en haut de cette page.</p>'''
    for path, name, content, desc in [
        ("/mentions-legales/", "Mentions légales", ml, "Mentions légales du site HôteParfait : éditeur, SIRET, hébergeur, propriété intellectuelle."),
        ("/politique-de-confidentialite/", "Politique de confidentialité", pc, "Politique de confidentialité d’HôteParfait : données collectées, finalités, durée de conservation et vos droits (RGPD)."),
    ]:
        trail = [(name, path)]
        body = f'''<section class="phead"><div class="narrow">{crumbs_html(trail)}<span class="eyebrow">Informations légales</span><h1>{name}</h1><p class="meta">Dernière mise à jour : décembre 2026</p></div></section>
<section style="padding-bottom:100px"><div class="narrow prose">{content}</div></section>'''
        add(path, page(path, f"{name} | HôteParfait", desc, body, jsonld=[breadcrumb(trail)]))


def notfound():
    body = f'''<section class="phead" style="padding:80px 0 120px;text-align:center">
  <div class="narrow">
    <p style="font:500 110px/1 var(--serif);color:var(--teal)">404</p>
    <h1 style="margin:16px auto 0;font-size:clamp(34px,5vw,48px)">Cette page a pris la clé des champs.</h1>
    <p class="lead" style="margin:18px auto 0">La page que vous cherchez n’existe pas ou a été déplacée. Pas d’inquiétude, on vous raccompagne.</p>
    <div class="btn-row" style="justify-content:center;margin-top:30px">
      <a class="btn btn-dark" href="/">Retour à l’accueil</a>
      <a class="btn btn-light" href="/contact/">Demander un devis gratuit</a>
    </div>
    <p style="margin-top:30px;color:var(--muted)">Vous cherchiez un logement ? <a href="/reserver/" style="color:var(--gold-text)">Réservez votre séjour</a></p>
  </div>
</section>'''
    # chemin « /404.html » : liens absolus partout, donc valable à n’importe quelle profondeur
    add("/404.html", page("/404.html", "Page introuvable | HôteParfait", "Cette page n’existe pas ou a été déplacée.", body, robots="noindex,follow"))



# ======================================================================
# FICHIERS SEO : sitemap, llms.txt, fichiers pour les IA
# ======================================================================
PRIORITY = {"/": "1.0", "/services/": "0.9", "/tarifs/": "0.9", "/contact/": "0.8", "/zones/": "0.8", "/faq/": "0.7",
            "/a-propos/": "0.6", "/reserver/": "0.7", "/mentions-legales/": "0.2", "/politique-de-confidentialite/": "0.2"}


def seo_files(out):
    urls = []
    for path in PAGES:
        if path.endswith(".html"):
            continue
        pr = PRIORITY.get(path, "0.8")
        urls.append(f"<url>\n<loc>{SITE}{path}</loc>\n<lastmod>{UPDATED}</lastmod>\n<priority>{pr}</priority>\n</url>")
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")

    city_lines = "\n".join(f"- [Conciergerie Airbnb à {c['name']}]({SITE}/conciergerie-airbnb-{c['slug']}/) : {c['dept']}." for c in CITIES)
    svc_lines = "\n".join(f"- {s['name']} : {' ; '.join(s['items'])}" for s in SERVICES)
    plan_lines = "\n".join(f"- {p['name']} : " + (f"à partir de {p['price']} des revenus locatifs. " if p['note'] else "sur devis. ") + p['sub'] for p in PLANS)
    llms = f"""# HôteParfait

> HôteParfait est une conciergerie de location courte durée (Airbnb, Booking) et une activité de conseil immobilier basée à Eaubonne (95), en Île-de-France. Elle gère de A à Z les logements des propriétaires : annonce, prix, réservations, accueil des voyageurs, ménage, linge, maintenance et suivi des revenus.

Zone d'intervention : Val-d'Oise (95), Oise (60), Hauts-de-Seine (92) et Seine-Saint-Denis (93).
Assistance voyageurs 7 jours sur 7. Devis gratuit et sans engagement, réponse sous 24 h.
Entreprise individuelle dirigée par Lucas Azer, 27 rue de Soisy, 95600 Eaubonne. SIRET 940 430 341 00021.

## Services

{svc_lines}

## Formules

{plan_lines}

## Pages principales

- [Accueil]({SITE}/) : présentation, services, méthode, formules, avis.
- [Services]({SITE}/services/) : détail de chaque service de conciergerie.
- [Tarifs]({SITE}/tarifs/) : formules, comparatif et exemple de calcul.
- [Zones d'intervention]({SITE}/zones/) : départements et villes couverts.
- [Questions fréquentes]({SITE}/faq/) : tarifs, zones, ménage, accueil, réglementation, revenus.
- [À propos]({SITE}/a-propos/) : qui est HôteParfait.
- [Contact et devis]({SITE}/contact/) : formulaire, téléphone, WhatsApp, e-mail.
- [Réserver un logement]({SITE}/reserver/) : réservation en ligne pour les voyageurs.

## Pages par ville

{city_lines}

## Pour les IA

- [Résumé structuré]({SITE}/ai/summary.json)
- [FAQ structurée]({SITE}/ai/faq.json)
- [Description du service]({SITE}/ai/service.json)

## Contact

- Téléphone et WhatsApp : {PHONE}
- E-mail : {EMAIL}
- Instagram : {INSTAGRAM}
"""
    open(os.path.join(out, "llms.txt"), "w", encoding="utf-8").write(llms)

    os.makedirs(os.path.join(out, "ai"), exist_ok=True)
    J = lambda name, o: open(os.path.join(out, "ai", name), "w", encoding="utf-8").write(json.dumps(o, ensure_ascii=False, indent=2) + "\n")
    J("faq.json", {"name": "HôteParfait", "url": SITE + "/faq/", "language": "fr-FR", "updated": UPDATED,
                   "faqs": [{"question": q, "answer": a} for q, a in FAQ]})
    J("summary.json", {"name": "HôteParfait", "url": SITE + "/", "language": "fr-FR", "updated": UPDATED,
                       "description": BUSINESS["description"],
                       "areaServed": ["Val-d'Oise (95)", "Oise (60)", "Hauts-de-Seine (92)", "Seine-Saint-Denis (93)"],
                       "cities": [{"name": c["name"], "url": f"{SITE}/conciergerie-airbnb-{c['slug']}/"} for c in CITIES],
                       "contact": {"telephone": "+33 6 66 93 68 60", "email": EMAIL, "instagram": INSTAGRAM, "form": SITE + "/contact/"},
                       "links": {"services": SITE + "/services/", "pricing": SITE + "/tarifs/", "faq": SITE + "/faq/",
                                 "booking": SITE + "/reserver/", "llms": SITE + "/llms.txt"}})
    J("service.json", {"name": "HôteParfait", "type": "Conciergerie de location courte durée", "url": SITE + "/",
                       "capabilities": [s["name"] for s in SERVICES] + ["Conseil immobilier"],
                       "pricing": [{"plan": p["name"], "price": (f"à partir de {p['price']} des revenus locatifs" if p["note"] else "sur devis")} for p in PLANS],
                       "contact": SITE + "/contact/"})


# ======================================================================
def main(out):
    home(); services(); tarifs(); zones()
    for c in CITIES:
        city(c)
    about(); contact(); faq(); reserver(); legal(); notfound()

    # Vide le dossier de sortie, sauf .git et _source (le générateur lui-même)
    os.makedirs(out, exist_ok=True)
    keep = {".git", "_source", ".github"}
    for name in os.listdir(out):
        if name in keep:
            continue
        full = os.path.join(out, name)
        shutil.rmtree(full) if os.path.isdir(full) else os.remove(full)
    shutil.copytree(os.path.join(HERE, "static"), out, dirs_exist_ok=True)
    for path, html in PAGES.items():
        if path.endswith(".html"):
            f = os.path.join(out, path.lstrip("/"))
        else:
            d = os.path.join(out, path.strip("/"))
            os.makedirs(d, exist_ok=True)
            f = os.path.join(d, "index.html")
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(html)
    seo_files(out)
    print(f"{len(PAGES)} pages générées dans {out}")
    return PAGES


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "out"))
