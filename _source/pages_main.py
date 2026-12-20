import os
"""Pages principales : accueil, services & tarifs, zones, à propos, contact, FAQ, réserver."""
from html import escape

from layout import (SITE, UPDATED, PHONE, PHONE_INTL, EMAIL, INSTAGRAM, WHATSAPP, BUSINESS, page, icon, arrow, stars,
                    band, page_head, contact_form, breadcrumb, crumbs_html, wa_icon, ig_icon, picture, AGENT, AGENCY, agent_legal)
from data import SERVICES, PLANS, REVIEWS, FAQ, DEPTS, AREA
from layout import PHONE as _P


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


def plan_cards():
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


def dept_tiles():
    return '<div class="dgrid">' + "".join(
        f'<a class="dtile rv" href="/services/#zones"><b>{d["num"]}</b><span>{d["name"]}</span></a>' for d in DEPTS) + "</div>"


def reviews_ld():
    return {"@context": "https://schema.org", "@type": "ItemList", "name": "Avis clients HôteParfait",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "item": {"@type": "Review", "reviewBody": t, "author": {"@type": "Person", "name": w},
                                          "reviewRating": {"@type": "Rating", "ratingValue": 5, "bestRating": 5},
                                          "itemReviewed": {"@id": SITE + "/#business"}}} for i, (t, w, r) in enumerate(REVIEWS)]}


STEPS = [("01", "Échange & estimation", "On découvre votre bien, vos attentes et on estime votre potentiel de revenus locatifs."),
         ("02", "Mise en valeur", "Photos, annonce optimisée, tarification dynamique : votre logement se démarque."),
         ("03", "Gestion complète", "Réservations, accueil, ménage, communication. On s’occupe de tout, 7j/7."),
         ("04", "Vous encaissez", "Compte-rendu mensuel clair et revenus optimisés. Vous profitez, sereinement.")]


# ======================================================================
def home(add):
    svc = "".join(f'''<article class="card rv d{i % 3}">
  <span class="ico">{icon(s["icon"])}</span>
  <h3>{s["name"]}</h3><p class="sub">{s["sub"]}</p>
  {checks(s["items"])}
</article>''' for i, s in enumerate(SERVICES))
    mq = "".join(f"<span>{m}</span><span class=\"s\" aria-hidden=\"true\">✦</span>" for m in AREA + ["Airbnb · Booking"])
    st = "".join(f'<li class="rv d{i}"><span class="n">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (n, t, d) in enumerate(STEPS))
    body = f'''
<section class="hero">
  <div class="wrap grid">
    <div>
      <span class="chip rv">Conciergerie et vente immobilière · Toute l’Île-de-France et l’Oise</span>
      <h1 class="rv d1">Votre sérénité, <span>notre priorité.</span></h1>
      <p class="lead rv d2">HôteParfait est une conciergerie Airbnb et un service de vente immobilière en Île-de-France et dans l’Oise&nbsp;: nous gérons votre location courte durée de A à Z, ou nous vous accompagnons jusqu’à la vente. Chaque bien traité comme le nôtre. <strong>Un seul interlocuteur, deux métiers.</strong></p>
      <div class="btn-row rv d3">
        <a class="btn btn-dark" href="/contact/">Obtenir mon devis gratuit {arrow()}</a>
        <a class="btn btn-light" href="/vente/">Faire estimer mon bien</a>
      </div>
      <a class="trust rv d3" href="#avis" style="text-decoration:none">
        <span class="dots" aria-hidden="true"><i style="background:#cbbfa3"></i><i style="background:#1c2431"></i><i style="background:#b39a6e"></i><i style="background:#1c2431"></i></span>
        <span>{stars()}Avis Google 5/5 · <u>lire les avis</u></span>
      </a>
    </div>
    <div class="photo rv d2">
      {picture("home-3678955_1280", "Salon élégant d’un logement géré par HôteParfait", 1280, 908, [640, 960, 1280], "(max-width: 960px) 92vw, 560px", lazy=False, priority=True)}
      <div class="float f1"><b>7j/7</b><small>assistance voyageurs</small></div>
      <div class="float f2"><b>+30%</b><small>de revenus en moyenne (estimation)</small></div>
    </div>
  </div>
</section>

<section class="duo" aria-label="Nos deux métiers">
  <div class="wrap duogrid">
    <a class="dcard rv" href="/services/">
      {picture("logement-spa", "Chambre avec spa privatif d’un logement géré par la conciergerie HôteParfait", 900, 1600, [480, 640, 900], "(max-width: 960px) 92vw, 560px")}
      <div class="dtxt"><span class="eyebrow">Je veux louer</span><h2>Conciergerie Airbnb</h2><p>Nous gérons votre location courte durée de A à Z. Vous encaissez, sereinement.</p><span class="go">Découvrir la conciergerie {arrow()}</span></div>
    </a>
    <a class="dcard rv d1" href="/vente/">
      {picture("maison-entree", "Entrée d’une maison en pierre avec olivier, illustration de la vente immobilière HôteParfait", 900, 1200, [480, 640, 900], "(max-width: 960px) 92vw, 560px")}
      <div class="dtxt"><span class="eyebrow">Je veux vendre</span><h2>Vente immobilière</h2><p>Estimation gratuite et accompagnement jusqu’à la signature, avec le réseau MACLÈS.</p><span class="go">Estimer mon bien {arrow()}</span></div>
    </a>
  </div>
</section>

<section class="strip" aria-label="Chiffres clés">
  <div class="marquee" aria-hidden="true"><div>{mq}{mq}</div></div>
  <div class="wrap stats">
    <div><b>7j/7</b><small>Assistance voyageurs</small></div>
    <div><b>100%</b><small>Bien traité comme le nôtre</small></div>
    <div><b>24 h</b><small>Pour répondre à votre demande</small></div>
    <div><b>9</b><small>Départements couverts</small></div>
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
    <p class="after"><a class="btn btn-light" href="/services/">Le détail de nos services {arrow()}</a></p>
  </div>
</section>

<section class="sec navy" id="methode">
  <div class="wrap method">
    <div>
      <span class="eyebrow rv">Notre méthode</span>
      <h2 class="rv">Simple comme bonjour.</h2>
      <p class="intro rv">De la première estimation à votre relevé mensuel, on s’occupe de tout. Vous n’avez plus qu’à profiter.</p>
      <ol class="steps">{st}</ol>
    </div>
    <div class="brandcard rv d1">
      <img src="/images/logo.png" alt="Logo HôteParfait : un H fleuri et une clé dorée" width="120" height="120" loading="lazy">
      <p class="bq">« Moins de stress,<br><em>plus de revenus.</em> »</p>
      <p class="bs">On s’occupe de tout, vous profitez.</p>
      <div class="bk"><div><b>7j/7</b><small>assistance</small></div><div><b>24 h</b><small>pour vous répondre</small></div><div><b>100%</b><small>bien traité comme le nôtre</small></div></div>
    </div>
  </div>
</section>

<section class="sec sky" id="tarifs">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Nos formules</span>
      <h2>Choisissez votre formule.</h2>
      <p>Des offres claires pour une gestion sans stress. Devis gratuit et sans engagement.</p>
    </div>
    {plan_cards()}
    <p class="note">Le pourcentage s’applique à vos revenus locatifs. <a href="/tarifs/#comparatif">Comparer les formules en détail</a></p>
  </div>
</section>

<section class="sec white" id="zones">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Nos zones</span>
      <h2>Partout en Île-de-France, vraiment.</h2>
      <p>Notre équipe est répartie sur tout le territoire : les huit départements d’Île-de-France et l’Oise. Toujours quelqu’un près de votre logement.</p>
    </div>
    {dept_tiles()}
    <p class="after"><a class="more" href="/services/#zones">Ce que nous faisons dans chaque département {arrow()}</a></p>
  </div>
</section>

<section class="sec sky" id="faq-accueil">
  <div class="narrow">
    <div class="sec-head rv">
      <span class="eyebrow">Questions fréquentes</span>
      <h2>Vous vous demandez…</h2>
    </div>
    <div class="rv">{faq_block(FAQ[:4])}</div>
    <p class="after"><a class="more" href="/contact/#faq">Toutes les questions fréquentes {arrow()}</a></p>
  </div>
</section>

<section class="sec navy" id="avis">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow">Ils nous font confiance</span>
      <h2>Les avis de nos clients</h2>
      <p>Avis Google 5/5, publiés tels quels par nos voyageurs.</p>
    </div>
    {review_cards()}
    <p class="after"><a class="btn btn-gold" href="/contact/">Rejoindre nos propriétaires sereins {arrow()}</a></p>
  </div>
</section>

<div class="gap" style="height:110px"></div>
{band("Prêt à louer l’esprit tranquille ?", "Parlez-nous de votre bien : on estime son potentiel et on vous répond sous 24 h, gratuitement et sans engagement.", anchor="contact")}
'''
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE, "name": "HôteParfait",
               "inLanguage": "fr-FR", "dateModified": UPDATED, "publisher": {"@id": SITE + "/#business"}}
    add("/", page("/", "HôteParfait | Conciergerie Airbnb et vente immobilière IDF",
                  "Conciergerie Airbnb et vente immobilière en Île-de-France et dans l’Oise : gestion de A à Z, revenus optimisés, estimation gratuite de votre bien.",
                  body, jsonld=[BUSINESS, website, faq_ld(FAQ[:4], "/")]))


# ======================================================================
def services(add):
    trail = [("Services", "/services/")]
    allsvc = SERVICES + [{"slug": "immobilier", "icon": "home", "name": "Conseil immobilier", "sub": "Un regard de terrain sur votre projet.",
                          "items": ["Louer en courte durée ou vendre : on vous aide à choisir", "Connaissance du marché francilien", "Accompagnement pour la vente de votre bien"],
                          "body": ["HôteParfait est aussi une activité de conseil immobilier. Que vous hésitiez entre louer en courte durée et vendre, ou que vous prépariez la vente de votre bien, nous vous accompagnons avec notre connaissance du marché francilien.",
                                   "Parlez-nous de votre projet lors de votre demande : nous vous dirons franchement ce qui nous semble le plus intéressant pour vous."]}]
    blocks = []
    for i, x in enumerate(allsvc):
        dark = " dk" if i % 3 == 1 else ""
        blocks.append(f'''<article class="scard{dark} rv" id="{x["slug"]}">
  <span class="wm" aria-hidden="true">{i + 1:02d}</span>
  <header><span class="sico">{icon(x["icon"])}</span><div><span class="eyebrow">Service {i + 1:02d}</span><h2>{x["name"]}</h2></div></header>
  <p class="ssub">{x["sub"]}</p>
  <div class="sbody">
    <div>{"".join(f"<p>{escape(p)}</p>" for p in x["body"])}</div>
    <div class="incl"><p class="it">Ce qui est inclus</p>{checks(x["items"])}</div>
  </div>
</article>''')
    nav = "".join(f'<li><a href="#{x["slug"]}"><b>{i + 1:02d}</b>{x["name"]}</a></li>' for i, x in enumerate(allsvc))
    step_cards = "".join(f'<article class="card rv d{i % 3}"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p class="sub">{d}</p></article>'
                         for i, ((n, t, d), ic) in enumerate(zip(STEPS, ["phone", "camera", "key-round", "trending"])))
    ZONES_HTML = zones_html()
    svclist = "".join(f'<li><a href="#{x["slug"]}"><i>{icon(x["icon"])}</i><span>{x["name"]}</span><small>0{i + 1}</small></a></li>' for i, x in enumerate(SERVICES))
    body = f'''<section class="xhero">
  <div class="bgimg">{picture("connexion1", "Logement en location courte durée préparé par la conciergerie HôteParfait", 1400, 934, [640, 1000, 1400], "100vw", lazy=False, priority=True)}</div>
  <div class="wrap grid2">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow rv">Nos services</span>
      <h1 class="rv d1">Louez. <em>On s’occupe</em> du reste.</h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Ménage, accueil, voyageurs, maintenance, suivi de vos revenus : nous prenons en charge chaque étape de votre location courte durée, partout en Île-de-France et dans l’Oise.</p>
      <div class="btn-row rv d3"><a class="btn btn-gold" href="/contact/">Obtenir mon devis gratuit {arrow()}</a><a class="btn btn-ghost-light" href="/tarifs/">Voir les tarifs</a></div>
    </div>
    <div class="glass rv d2">
      <span class="t">Tout est inclus dans la gestion</span>
      <ul class="svclist">{svclist}</ul>
    </div>
  </div>
  <nav class="xbar" aria-label="Sur cette page"><div class="wrap"><a href="#services-detail">Nos services en détail</a><a href="#methode">Notre méthode</a><a href="#zones">Nos zones (9 départements)</a><a href="/tarifs/">Nos tarifs</a></div></nav>
</section>
<section class="sec" id="services-detail">
  <div class="wrap svcwrap">
    <aside class="svcnav" aria-label="Nos services"><p class="eyebrow">Nos services</p><ol>{nav}</ol>
      <a class="btn btn-dark" href="/contact/">Devis gratuit {arrow()}</a></aside>
    <div class="svcstack">{"".join(blocks)}</div>
  </div>
</section>
<section class="sec sky" id="methode">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Comment ça se passe</span><h2>Quatre étapes, zéro prise de tête.</h2></div>
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">{step_cards}</div>
  </div>
</section>
{ZONES_HTML}
<div class="gap" style="height:110px"></div>
{band("Un service vous intéresse ?", "Dites-nous ce dont votre logement a besoin et où il se trouve : nous vous répondons sous 24 h avec une offre adaptée.")}
'''
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/services/#service",
              "serviceType": "Conciergerie de location courte durée", "provider": {"@id": SITE + "/#business"},
              "areaServed": BUSINESS["areaServed"], "url": SITE + "/services/",
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services et formules de conciergerie",
                                  "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "description": s["sub"]}} for s in SERVICES]
}}
    add("/services/", page("/services/", "Services de conciergerie Airbnb en Île-de-France | HôteParfait",
                           "Ménage, accueil, communication voyageurs, maintenance, suivi des revenus : nos services de conciergerie Airbnb dans toute l’Île-de-France et l’Oise.",
                           body, jsonld=[svc_ld, zones_ld(), breadcrumb(trail)], body_class="xtop", preload_img=None))


# ======================================================================
def zones_html():
    """Section « Nos zones » de la page Services : les 9 départements, sans description."""
    tiles = "".join(f'<div class="dtile static rv"><b>{d["num"]}</b><span>{d["name"]}</span></div>' for d in DEPTS)
    return f'''<section class="sec sky" id="zones">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos zones</span><h2>Toute l’Île-de-France, et l’Oise.</h2>
      <p>Notre équipe est répartie sur tout le territoire : il y a toujours quelqu’un près de votre logement pour un accueil, un ménage ou un imprévu. Votre commune n’est pas citée ? <a href="/contact/" style="color:inherit">Demandez-nous</a>.</p></div>
    <div class="dgrid">{tiles}</div>
  </div>
</section>'''


def zones_ld():
    ld = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/services/#zones", "name": "Conciergerie Airbnb en Île-de-France et dans l’Oise",
          "serviceType": "Conciergerie de location courte durée", "provider": {"@id": SITE + "/#business"}, "url": SITE + "/services/#zones",
          "areaServed": [{"@type": "AdministrativeArea", "name": f'{d["name"]} ({d["num"]})',
                          "containsPlace": [{"@type": "City", "name": c} for c in d["cities"] if c != "Tous les arrondissements"]} for d in DEPTS]}
    return ld



# ======================================================================
def tarifs(add):
    trail = [("Tarifs", "/tarifs/")]
    rows = [("Création et gestion de l’annonce", 1, 1), ("Optimisation des prix", 1, 1), ("Réservations et calendrier", 1, 1),
            ("Communication avec les voyageurs", 1, 1), ("Remise des clés (check-in / check-out)", 1, 1),
            ("Ménage professionnel entre les séjours", 1, 1), ("Blanchisserie (linge & serviettes)", 1, 1), ("Assistance 7j/7", 1, 1),
            ("Photographie professionnelle", 0, 1), ("Consommables (savon, papier…)", 0, 1), ("Maintenance légère & dépannage rapide", 0, 1),
            ("Accueil personnalisé (physique ou autonome)", 0, 1), ("Réassort du linge si besoin", 0, 1),
            ("Compte-rendu mensuel des performances", 0, 1), ("Suivi des avis et réponses", 0, 1)]
    def c(v, l):
        return (f'<td class="y" data-l="{l}"><span aria-hidden="true">✓</span><span class="sr">Inclus</span></td>' if v else
                f'<td class="n" data-l="{l}"><span aria-hidden="true">—</span><span class="sr">Non inclus</span></td>')
    cells = lambda a, b, d: c(a, "Parfaite") + c(b, "Prémium") + c(d, "Sur-Mesure")
    tr = "".join(f'<tr><td class="svc-n">{escape(r[0])}</td>{cells(r[1], r[2], 1)}</tr>' for r in rows)
    tarif_faq = [FAQ[2], ("Le pourcentage est-il le même pour tous les logements ?",
                          "Les formules démarrent à 10 % et 15 % des revenus locatifs. Le taux exact dépend de votre bien et des services choisis : il est fixé clairement dans votre devis, avant tout engagement."),
                 FAQ[3], FAQ[7]]
    body = f'''<section class="xhero">
  <div class="bgimg">{picture("chambre-vue", "Chambre lumineuse avec vue d’un logement géré par HôteParfait", 1672, 941, [640, 1000, 1600], "100vw", lazy=False, priority=True)}</div>
  <div class="wrap grid2">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow rv">Tarifs et formules</span>
      <h1 class="rv d1">Des tarifs <em>clairs,</em> sans surprise.</h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Pas d’abonnement, pas de frais fixes : notre rémunération est un pourcentage de vos revenus locatifs. Quand votre logement rapporte, nous sommes rémunérés.</p>
      <div class="btn-row rv d3"><a class="btn btn-gold" href="/contact/">Estimer mes revenus gratuitement {arrow()}</a><a class="btn btn-ghost-light" href="#comparatif">Comparer les formules</a></div>
    </div>
    <div class="glass rv d2">
      <span class="t">Nos trois formules</span>
      <ul class="svclist">
        <li><a href="#formules"><i>{icon("sparkles")}</i><span>Formule Parfaite<small class="sub2">L’essentiel, géré de A à Z</small></span><b class="pr">dès 10 %</b></a></li>
        <li><a class="hot" href="#formules"><i>{icon("star")}</i><span>Formule Prémium<small class="sub2">Le plus choisi · on s’occupe de tout</small></span><b class="pr">dès 15 %</b></a></li>
        <li><a href="#formules"><i>{icon("gift")}</i><span>Formule Sur-Mesure<small class="sub2">Votre propriété, vos règles</small></span><b class="pr">devis</b></a></li>
      </ul>
      <p class="foot2">Pourcentage appliqué à vos revenus locatifs · devis gratuit et sans engagement</p>
    </div>
  </div>
  <nav class="xbar" aria-label="Sur cette page"><div class="wrap"><a href="#formules">Les formules</a><a href="#comparatif">Comparatif détaillé</a><a href="#exemple">Exemple de calcul</a><a href="#questions">Questions</a></div></nav>
</section>
<section class="sec" id="formules">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos formules</span><h2>Choisissez votre formule.</h2>
      <p>Trois formules, de l’essentiel au sur-mesure. Devis gratuit et sans engagement.</p></div>
    {plan_cards()}
    <p class="note">Formules « à partir de » : le taux exact dépend de votre bien et des services choisis, il est fixé dans votre devis gratuit.</p>
  </div>
</section>
<section class="sec white" id="comparatif">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Comparatif</span><h2>Ce qui est inclus, formule par formule.</h2></div>
    <div class="scroll rv" tabindex="0" role="region" aria-label="Tableau comparatif des formules (défilable)">
      <table class="cmp">
        <thead><tr><th scope="col">Service</th><th scope="col">Parfaite<small>dès 10 %</small></th><th scope="col">Prémium<small>dès 15 %</small></th><th scope="col">Sur-Mesure<small>sur devis</small></th></tr></thead>
        <tbody>{tr}<tr><td class="svc-n">Options à la carte (accueil VIP, décoration…)</td>{cells(0, 0, 1)}</tr></tbody>
      </table>
    </div>
  </div>
</section>
<section class="sec navy" id="exemple">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Exemple de calcul</span><h2>Concrètement, ça donne quoi ?</h2>
      <p>Exemple indicatif pour un mois où votre logement génère 2 000 € de revenus locatifs.</p></div>
    <div class="calc rv">
      <div style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.14)"><b>2 000 €</b><small style="color:rgba(248,244,238,.7)">revenus locatifs du mois (exemple)</small></div>
      <div style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.14)"><b>200 €</b><small style="color:rgba(248,244,238,.7)">Formule Parfaite à 10 %</small></div>
      <div style="background:rgba(248,244,238,.06);border-color:rgba(248,244,238,.14)"><b>300 €</b><small style="color:rgba(248,244,238,.7)">Formule Prémium à 15 %</small></div>
    </div>
    <p class="note" style="color:rgba(248,244,238,.65)">Montants donnés à titre d’illustration, sur la base des taux de départ. Votre devis précise le taux et ce qu’il couvre.</p>
  </div>
</section>
<section class="sec" id="questions">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Questions sur les tarifs</span><h2>Bon à savoir</h2></div>
    <div class="rv">{faq_block(tarif_faq)}</div>
  </div>
</section>
{band("Combien pourrait rapporter votre logement ?", "Demandez votre devis : nous estimons gratuitement le potentiel de votre bien et vous proposons la formule adaptée.")}
'''
    offers = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/tarifs/#formules", "name": "Formules de conciergerie HôteParfait",
              "provider": {"@id": SITE + "/#business"}, "url": SITE + "/tarifs/",
              "offers": [{"@type": "Offer", "name": p["name"], "description": p["sub"] + (f" À partir de {p['price']} des revenus locatifs." if p["note"] else " Sur devis.")} for p in PLANS]}
    add("/tarifs/", page("/tarifs/", "Tarifs conciergerie Airbnb : formules dès 10 % | HôteParfait",
                         "Formule Parfaite dès 10 %, Prémium dès 15 % des revenus locatifs, Sur-Mesure sur devis. Comparatif et exemple de calcul. Devis gratuit.",
                         body, jsonld=[offers, faq_ld(tarif_faq, "/tarifs/"), breadcrumb(trail)], body_class="xtop"))

# ======================================================================
def about(add):
    trail = [("À propos", "/a-propos/")]
    values = [("home", "Chaque bien traité comme le nôtre", "Nous gérons votre logement avec le même soin que s’il était à nous : propreté, entretien, respect des lieux et des voisins."),
              ("receipt-text", "La transparence", "Un récapitulatif mensuel clair de vos revenus et de vos dépenses. Vous savez toujours où en est votre bien."),
              ("clock", "La réactivité", "Assistance 7j/7 pour les voyageurs, réponse sous 24 h pour les propriétaires. Les imprévus se règlent vite.")]
    vals = "".join(f'<article class="card rv d{i}"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p class="sub">{d}</p></article>' for i, (ic, t, d) in enumerate(values))
    body = f'''<section class="phead">
  <div class="wrap split" style="align-items:center">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow">À propos</span>
      <h1>Un seul interlocuteur, deux métiers.</h1>
      <p class="lead">Je m’appelle Lucas Azer. J’ai fondé HôteParfait pour offrir aux propriétaires un seul interlocuteur de confiance, qu’ils veuillent louer leur bien en courte durée ou le vendre. Notre promesse tient en une phrase : votre sérénité, notre priorité.</p>
    </div>
    <figure class="agentcard rv">
      {picture("lucas-azer", "Lucas Azer, fondateur d’HôteParfait", 800, 1000, [400, 800], "(max-width: 960px) 300px, 380px", lazy=False, fallback="/images/lucas-azer.jpg")}
      <figcaption><b>Lucas Azer</b><small>Fondateur d’HôteParfait · Agent commercial en immobilier (MACLÈS)</small></figcaption>
    </figure>
  </div>
</section>
<section class="sec" style="padding-top:60px">
  <div class="narrow prose rv">
    <h2 style="margin-top:0">Mon parcours</h2>
    <p>Depuis près de deux ans, je travaille au quotidien dans l’immobilier, entre la gestion de locations courte durée et la vente, comme agent commercial indépendant du réseau MACLÈS.</p>
    <p>Ce qui me motive : voir un propriétaire soulagé parce que son bien est entre de bonnes mains, et l’aider à prendre la bonne décision pour son patrimoine. Louer ou vendre, il n’y a pas de réponse toute faite ; il y a votre situation, vos projets, et un conseil honnête.</p>
    <h2>Pourquoi HôteParfait ?</h2>
    <p>Louer son logement sur Airbnb ou Booking peut rapporter bien plus qu’une location classique. Mais entre les messages des voyageurs, les arrivées à toute heure, le ménage, le linge et les imprévus, la gestion prend vite tout votre temps.</p>
    <p>HôteParfait est né pour ça : prendre en charge tout le quotidien de votre location, pour que vous en gardiez uniquement les revenus et la tranquillité. Nous travaillons aussi bien avec des propriétaires d’un studio qu’avec des propriétaires de plusieurs logements, avec des formules adaptées à chacun.</p>
  </div>
</section>
<section class="sec sky">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos engagements</span><h2>Ce qui guide notre travail.</h2></div>
    <div class="cards">{vals}</div>
  </div>
</section>
<section class="sec" id="avis">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Avis clients</span><h2>Ce qu’en disent nos clients</h2>
      <p>Avis Google 5/5, publiés tels quels par nos voyageurs.</p></div>
    {review_cards()}
  </div>
</section>
{band("Faisons connaissance.", "Un appel ou un message suffit pour parler de votre logement et voir si nous sommes faits pour travailler ensemble.")}
'''
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/a-propos/", "inLanguage": "fr-FR",
          "about": {"@id": SITE + "/#business"}, "mainEntity": {"@id": SITE + "/#lucas-azer"}, "dateModified": UPDATED}
    add("/a-propos/", page("/a-propos/", "À propos d’HôteParfait, conciergerie Airbnb en Île-de-France",
                           "HôteParfait, conciergerie courte durée et conseil immobilier dirigée par Lucas Azer, avec une équipe répartie dans toute l’Île-de-France et l’Oise.",
                           body, jsonld=[ld, person_ld(), breadcrumb(trail)]))


# ======================================================================
def contact(add):
    trail = [("Contact", "/contact/")]
    body = f'''<section class="chero">
  <div class="wrap cgrid">
    <div class="cleft">
      {crumbs_html(trail)}
      <span class="eyebrow rv">Contact · Devis gratuit</span>
      <h1 class="rv d1">Parlons de <em>votre logement.</em></h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Un message, un appel : nous estimons gratuitement le potentiel de votre bien et vous répondons sous 24 h, sans engagement.</p>
      <ul class="ways rv d3">
        <li><a href="{WHATSAPP}" target="_blank" rel="noopener"><i class="wa">{wa_icon()}</i><span><b>WhatsApp</b><small>La réponse la plus rapide</small></span>{arrow()}</a></li>
        <li><a href="tel:{PHONE_INTL}"><i>{icon("phone")}</i><span><b>{PHONE}</b><small>Appelez-nous, 7j/7 pour les urgences</small></span>{arrow()}</a></li>
        <li><a href="mailto:{EMAIL}"><i>{icon("mail")}</i><span><b>{EMAIL}</b><small>Réponse sous 24 h</small></span>{arrow()}</a></li>
      </ul>
    </div>
    <div class="cright rv d2">{contact_form(form_only=True)}</div>
  </div>
</section>
<section class="sec sky" style="padding-top:70px;padding-bottom:70px">
  <div class="wrap">
    <div class="sec-head rv" style="margin-bottom:30px"><span class="eyebrow">Ils nous font confiance</span><h2>Ce qu’en disent nos clients</h2></div>
    <div class="proof rv" aria-label="Avis de clients">{"".join(f'<figure>{stars()}<blockquote style="margin:8px 0 0">{escape(t)}</blockquote><figcaption><b>{escape(w)}</b> · {r}</figcaption></figure>' for t, w, r in REVIEWS)}</div>
  </div>
</section>
<section class="sec navy" id="faq">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Questions fréquentes</span><h2>Avant de nous écrire…</h2>
      <p>Tarifs, zones, ménage, accueil, réglementation, revenus : les réponses aux questions que se posent les propriétaires.</p></div>
    <div class="rv faq-dark">{faq_block(FAQ)}</div>
  </div>
</section>

'''
    ld = {"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/contact/", "inLanguage": "fr-FR", "about": {"@id": SITE + "/#business"}}
    add("/contact/", page("/contact/", "Contact, devis gratuit et FAQ | HôteParfait",
                          "Demandez votre devis gratuit de conciergerie Airbnb et trouvez les réponses à vos questions : tarifs, zones, ménage, réglementation. Réponse sous 24 h.",
                          body, jsonld=[ld, faq_ld(FAQ, "/contact/"), breadcrumb(trail)]))


# ======================================================================
def person_ld():
    return {"@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#lucas-azer", "name": "Lucas Azer",
            "jobTitle": "Fondateur d’HôteParfait · Agent commercial indépendant en immobilier (réseau MACLÈS)",
            "image": SITE + "/images/lucas-azer.jpg", "worksFor": {"@id": SITE + "/#business"},
            "affiliation": {"@type": "RealEstateAgent", "name": "MACLÈS (CONSEIL IMMOBILIER)", "url": "https://www.macles.fr",
                            "address": {"@type": "PostalAddress", "streetAddress": "85 avenue Général Galliéni", "postalCode": "93380",
                                        "addressLocality": "Pierrefitte-sur-Seine", "addressCountry": "FR"}}}


VENTE_FAQ = [
    ("L’estimation de mon bien est-elle vraiment gratuite ?",
     "Oui. Nous visitons votre bien, analysons les ventes récentes du secteur et vous remettons une estimation argumentée, sans engagement."),
    ("Pourquoi passer par un agent commercial plutôt qu’une agence ?",
     "Vous avez un interlocuteur unique, disponible, qui suit votre vente de A à Z, avec l’appui juridique et la diffusion de l’agence MACLÈS, titulaire de la carte professionnelle."),
    ("Combien coûtent vos honoraires ?",
     "Les honoraires sont ceux du barème de l’agence MACLÈS, consultable en ligne. Ils sont précisés dans le mandat avant toute signature et ne sont dus qu’en cas de vente."),
    ("Je ne sais pas s’il vaut mieux louer ou vendre, pouvez-vous m’aider ?",
     "C’est justement notre double métier. Nous comparons ce que votre bien rapporterait en location courte durée avec ce qu’il vaut à la vente, puis nous vous conseillons en toute transparence."),
    ("Où intervenez-vous pour la vente ?",
     "Dans toute l’Île-de-France (75, 77, 78, 91, 92, 93, 94, 95) et dans l’Oise (60), les mêmes secteurs que la conciergerie."),
]


def vente(add):
    trail = [("Vente immobilière", "/vente/")]
    why = [("trending", "Estimation gratuite et argumentée", "Visite du bien, étude des ventes récentes du quartier et prix juste, pour vendre au bon prix sans perdre de temps."),
           ("camera", "Mise en valeur soignée", "Le même savoir-faire que pour nos locations : photos soignées, annonce rédigée pour donner envie, présentation du bien."),
           ("messages-square", "Diffusion et visites", "Diffusion sur le site MACLÈS, SeLoger et Leboncoin, visites organisées et acquéreurs sélectionnés."),
           ("key-round", "Un seul interlocuteur", "De l’estimation à la signature chez le notaire, avec l’appui juridique de l’agence MACLÈS.")]
    wcards = "".join(f'<article class="card rv d{i % 3}"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p class="sub">{d}</p></article>' for i, (ic, t, d) in enumerate(why))
    steps = [("Estimation", "Visite et estimation gratuite de votre bien."), ("Mandat", "Signature du mandat de vente avec l’agence MACLÈS."),
             ("Mise en valeur", "Photos, annonce, diffusion sur les grands portails."), ("Visites & offres", "Visites, négociation et sélection de l’acquéreur."),
             ("Signature", "Compromis puis acte authentique chez le notaire.")]
    st = "".join(f'<li class="rv d{i % 4}"><span class="n">0{i + 1}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(steps))
    vl = [("trending", "Estimation gratuite"), ("camera", "Photos et annonce soignées"), ("messages-square", "Diffusion et visites"), ("shield-check", "Négociation des offres"), ("key-round", "Suivi jusqu’au notaire")]
    vlist = "".join(f'<li><a href="#accompagnement"><i>{icon(ic)}</i><span>{t}</span><small>0{i + 1}</small></a></li>' for i, (ic, t) in enumerate(vl))
    house = os.path.exists(os.path.join(os.path.dirname(__file__), "static", "images", "maison-vente.jpg"))
    bg = f'<div class="bgimg">{picture("maison-vente", "Maison familiale en pierre avec jardin et piscine, à vendre avec HôteParfait", 1600, 900, [640, 1000, 1600], "100vw", lazy=False, priority=True)}</div>' if house else ""
    body = f'''<section class="xhero">
  {bg}
  <div class="wrap grid2">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow rv">Vente immobilière · Réseau MACLÈS</span>
      <h1 class="rv d1">Vendez votre bien, <em>sereinement.</em></h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Estimation gratuite, mise en valeur, visites, négociation : je vous accompagne jusqu’à la signature, partout en Île-de-France et dans l’Oise, avec l’appui de l’agence MACLÈS.</p>
      <div class="btn-row rv d3"><a class="btn btn-gold" href="/contact/?projet=estimation">Estimer mon bien gratuitement {arrow()}</a><a class="btn btn-ghost-light" href="#louer-ou-vendre">Louer ou vendre ?</a></div>
    </div>
    <div class="glass rv d2">
      <span class="t">Votre vente, de A à Z</span>
      <ul class="svclist">{vlist}</ul>
    </div>
  </div>
  <nav class="xbar" aria-label="Sur cette page"><div class="wrap"><a href="#accompagnement">Mon accompagnement</a><a href="#etapes">Les étapes</a><a href="#louer-ou-vendre">Louer ou vendre ?</a><a href="#honoraires">Honoraires</a></div></nav>
</section>
<section class="sec" id="accompagnement">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Mon accompagnement</span><h2>Vendre au bon prix, sans stress.</h2>
      <p>Une vente immobilière se joue sur le prix, la présentation et le suivi. Je m’occupe des trois.</p></div>
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{wcards}</div>
  </div>
</section>
<section class="sec navy" id="etapes">
  <div class="wrap method">
    <div>
      <span class="eyebrow rv">Les étapes</span>
      <h2 class="rv">De l’estimation à la signature.</h2>
      <p class="intro rv">Cinq étapes claires, un interlocuteur unique à chaque moment.</p>
      <ol class="steps">{st}</ol>
    </div>
    <div class="brandcard rv d1">
      <img src="/images/logo.png" alt="Logo HôteParfait : un H fleuri et une clé dorée" width="120" height="120" loading="lazy">
      <p class="bq">« Un seul interlocuteur,<br><em>du premier rendez-vous à la signature.</em> »</p>
      <p class="bs">Lucas Azer · HôteParfait × MACLÈS</p>
    </div>
  </div>
</section>
<section class="sec sky" id="louer-ou-vendre">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Notre double métier</span><h2>Louer ou vendre ?</h2>
      <p>Parce que nous faisons les deux, nous comparons honnêtement les deux options pour votre bien, sans parti pris.</p></div>
    <div class="duo2">
      <article class="rv"><span class="ico">{icon("key-round")}</span><h3>Louer en courte durée</h3>
        {checks(["Vous gardez votre bien et son potentiel de valorisation", "Des revenus réguliers, gérés de A à Z par notre conciergerie", "Idéal pour un bien bien situé, que vous souhaitez conserver"])}
        <a class="more" href="/services/">Découvrir la conciergerie {arrow()}</a></article>
      <article class="rv d1 hot"><span class="ico">{icon("home")}</span><h3>Vendre votre bien</h3>
        {checks(["Vous récupérez votre capital pour un autre projet", "Une estimation juste et une vente suivie jusqu’au notaire", "Idéal pour un bien que vous ne souhaitez plus gérer"])}
        <a class="more" href="/contact/?projet=estimation">Faire estimer mon bien {arrow()}</a></article>
    </div>
  </div>
</section>
<section class="sec" id="honoraires">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Honoraires et informations légales</span><h2>En toute transparence.</h2>
      <p>Les honoraires appliqués sont ceux du barème de l’agence MACLÈS. Ils sont précisés dans le mandat avant toute signature.</p></div>
    <p class="center rv"><a class="btn btn-dark" href="{AGENCY["fees"]}" target="_blank" rel="noopener">Consulter le barème des honoraires {arrow()}</a></p>
    <p class="legalbox rv">{agent_legal()}</p>
  </div>
</section>
<section class="sec sky" style="padding-top:80px">
  <div class="narrow">
    <div class="sec-head rv"><span class="eyebrow">Questions</span><h2>Vendre avec nous : vos questions</h2></div>
    <div class="rv">{faq_block(VENTE_FAQ)}</div>
  </div>
</section>
<div class="gap" style="height:110px"></div>
{band("Combien vaut votre bien ?", "Demandez votre estimation gratuite : nous vous répondons sous 24 h, sans engagement.", primary=("Estimer mon bien gratuitement", "/contact/?projet=estimation"))}
'''
    svc = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + "/vente/#service", "name": "Vente immobilière et estimation gratuite",
           "serviceType": "Transaction immobilière", "provider": {"@id": SITE + "/#lucas-azer"}, "areaServed": BUSINESS["areaServed"], "url": SITE + "/vente/"}
    add("/vente/", page("/vente/", "Vente immobilière et estimation gratuite | HôteParfait × MACLÈS",
                        "Vendez votre bien en Île-de-France et dans l’Oise : estimation gratuite, mise en valeur, visites et suivi jusqu’au notaire, avec Lucas Azer, agent commercial du réseau MACLÈS.",
                        body, jsonld=[svc, person_ld(), faq_ld(VENTE_FAQ, "/vente/"), breadcrumb(trail)], body_class="xtop"))


# ======================================================================
def reserver(add):
    trail = [("Réserver", "/reserver/")]
    url = "https://app.guestlucky.io/book/gl_kG8B5ojZZe9TbNkxMBN5LArNmmHQaG70"
    perks = [("shield-check", "Paiement sécurisé", "Réglez en ligne en toute sécurité, confirmation immédiate."),
             ("key-round", "Arrivée simplifiée", "Instructions claires et accueil en personne ou autonome."),
             ("messages-square", "Une équipe joignable", "Assistance 7j/7 pendant tout votre séjour.")]
    pk = "".join(f'<div><i>{icon(ic)}</i><p><b>{t}</b>{d}</p></div>' for ic, t, d in perks)
    body = f'''<section class="xhero" style="background:transparent">
  <div class="wrap" style="padding-bottom:50px">
    {crumbs_html(trail)}
    <span class="eyebrow rv">Réservation en direct</span>
    <h1 class="rv d1">Votre séjour, <em>en quelques clics.</em></h1>
    <span class="rule rv d2"></span>
    <p class="lead rv d2">Choisissez votre logement et vos dates, puis réservez directement auprès de nous. Disponibilités en temps réel, paiement sécurisé.</p>
    <div class="steps3 rv d3">
      <div><b>1</b><span>Choisissez le logement et vos dates</span></div>
      <div><b>2</b><span>Réglez en ligne, en toute sécurité</span></div>
      <div><b>3</b><span>Recevez vos instructions d’arrivée</span></div>
    </div>
  </div>
</section>
<section style="padding-bottom:40px">
  <div class="wrap">
    <div class="bframe rv" id="reservation">
      <div class="bar"><b>{icon("shield-check")} Réservation sécurisée · HôteParfait</b><a href="{url}" target="_blank" rel="noopener">Ouvrir en plein écran ↗</a></div>
      <div class="body">
        <div class="skel" aria-hidden="true"><i style="width:40%"></i><i class="b"></i><i style="width:70%"></i><i style="width:55%"></i><i class="b"></i></div>
        <iframe src="{url}" title="Réservation des logements HôteParfait" allow="payment" allowfullscreen></iframe>
      </div>
    </div>
    <div class="perks">{pk}</div>
    <p class="center" style="margin-top:40px">Une question avant de réserver ? Appelez-nous au <a href="tel:{PHONE_INTL}" style="color:var(--gold-light)">{PHONE}</a> ou écrivez-nous.</p>
    <div class="btn-row" style="justify-content:center;margin-top:18px">
      <a class="btn btn-ghost-light" href="{WHATSAPP}" target="_blank" rel="noopener">{wa_icon()} Écrire sur WhatsApp</a>
      <a class="btn btn-ghost-light" href="{INSTAGRAM}" target="_blank" rel="noopener">{ig_icon()} Voir nos logements sur Instagram</a>
    </div>
  </div>
</section>
<div style="height:60px"></div>
'''
    add("/reserver/", page("/reserver/", "Réserver un logement | HôteParfait",
                           "Réservez en direct un logement géré par HôteParfait en Île-de-France et dans l’Oise : disponibilités en temps réel, paiement sécurisé.",
                           body, jsonld=[breadcrumb(trail)], body_class="night texture", floating=False))
