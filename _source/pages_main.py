"""Pages principales : accueil, services & tarifs, zones, à propos, contact, FAQ, réserver."""
from html import escape

from layout import (SITE, UPDATED, PHONE, PHONE_INTL, EMAIL, INSTAGRAM, WHATSAPP, BUSINESS, page, icon, arrow, stars,
                    band, page_head, contact_form, breadcrumb, crumbs_html, wa_icon, ig_icon, picture)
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
        f'<a class="dtile rv" href="/services/#{d["id"]}"><b>{d["num"]}</b><span>{d["name"]}</span></a>' for d in DEPTS) + "</div>"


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
      <span class="chip rv">Conciergerie et immobilier · Toute l’Île-de-France et l’Oise</span>
      <h1 class="rv d1">Votre sérénité, <span>notre priorité.</span></h1>
      <p class="lead rv d2">Nous gérons votre location courte durée de A à Z : ménage, accueil, communication et optimisation des revenus. Chaque bien traité comme le nôtre. <strong>Moins de stress, plus de revenus.</strong></p>
      <div class="btn-row rv d3">
        <a class="btn btn-dark" href="/contact/">Obtenir mon devis gratuit {arrow()}</a>
        <a class="btn btn-light" href="/tarifs/">Voir les tarifs</a>
      </div>
      <a class="trust rv d3" href="#avis" style="text-decoration:none">
        <span class="dots" aria-hidden="true"><i style="background:#cbbfa3"></i><i style="background:#2b4a72"></i><i style="background:#b39a6e"></i><i style="background:#14233b"></i></span>
        <span>{stars()}Des propriétaires sereins, des voyageurs ravis · <u>lire les avis</u></span>
      </a>
    </div>
    <div class="photo rv d2">
      {picture("home-3678955_1280", "Salon élégant d’un logement géré par HôteParfait", 1280, 908, [640, 960, 1280], "(max-width: 960px) 92vw, 560px", lazy=False, priority=True)}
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
    <figure class="quote rv d1">
      {picture("connexion1", "Intérieur lumineux et accueillant préparé par HôteParfait", 1400, 934, [640, 1000, 1400], "(max-width: 960px) 92vw, 540px")}
      <figcaption><b>« Moins de stress, plus de revenus. »</b><small>On s’occupe de tout, vous profitez.</small></figcaption>
    </figure>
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
      <p>Propriétaires et voyageurs racontent leur expérience avec HôteParfait.</p>
    </div>
    {review_cards()}
    <p class="after"><a class="btn btn-gold" href="/contact/">Rejoindre nos propriétaires sereins {arrow()}</a></p>
  </div>
</section>

<div style="height:110px"></div>
{band("Prêt à louer l’esprit tranquille ?", "Parlez-nous de votre bien : on estime son potentiel et on vous répond sous 24 h, gratuitement et sans engagement.", anchor="contact")}
'''
    website = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE, "name": "HôteParfait",
               "inLanguage": "fr-FR", "dateModified": UPDATED, "publisher": {"@id": SITE + "/#business"}}
    add("/", page("/", "Conciergerie Airbnb Île-de-France et Oise | HôteParfait",
                  "Conciergerie Airbnb et Booking dans toute l’Île-de-France et l’Oise : gestion de A à Z, ménage, accueil des voyageurs, revenus optimisés. Devis gratuit.",
                  body, jsonld=[BUSINESS, website, faq_ld(FAQ[:4], "/"), reviews_ld()], preload_img="/images/home-3678955_1280.jpg"))


# ======================================================================
def services(add):
    trail = [("Services", "/services/")]
    blocks = []
    for i, s in enumerate(SERVICES):
        alt = " alt" if i % 2 else ""
        blocks.append(f'''<article class="svc{alt} rv" id="{s["slug"]}">
  <div>
    <span class="num">{i + 1}</span>
    <h2>{s["name"]}</h2>
    <p class="sub">{s["sub"]}</p>
  </div>
  <div class="body">
    {"".join(f"<p>{escape(p)}</p>" for p in s["body"])}
    {checks(s["items"])}
  </div>
</article>''')
    blocks.append(f'''<article class="svc rv" id="immobilier">
  <div>
    <span class="num">{len(SERVICES) + 1}</span>
    <h2>Conseil immobilier</h2>
    <p class="sub">Un regard de terrain sur votre projet.</p>
  </div>
  <div class="body">
    <p>HôteParfait est aussi une activité de conseil immobilier. Que vous hésitiez entre louer en courte durée et vendre, ou que vous prépariez la vente de votre bien, nous vous accompagnons avec notre connaissance du marché francilien.</p>
    <p>Parlez-nous de votre projet lors de votre demande : nous vous dirons franchement ce qui nous semble le plus intéressant pour vous.</p>
  </div>
</article>''')
    step_cards = "".join(f'<article class="card rv d{i % 3}"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p class="sub">{d}</p></article>'
                         for i, ((n, t, d), ic) in enumerate(zip(STEPS, ["phone", "camera", "key-round", "trending"])))
    ZONES_HTML = zones_html()
    svclist = "".join(f'<li><a href="#{x["slug"]}"><i>{icon(x["icon"])}</i><span>{x["name"]}</span><small>0{i + 1}</small></a></li>' for i, x in enumerate(SERVICES))
    body = f'''<section class="xhero">
  <div class="bgimg">{picture("connexion1", "", 1400, 934, [640, 1000, 1400], "100vw", lazy=False, priority=True)}</div>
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
<section class="sec" id="services-detail" style="padding-top:80px">
  <div class="wrap">{"".join(blocks)}</div>
</section>
<section class="sec sky" id="methode">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Comment ça se passe</span><h2>Quatre étapes, zéro prise de tête.</h2></div>
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(230px,1fr))">{step_cards}</div>
  </div>
</section>
{ZONES_HTML}
<div style="height:110px"></div>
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
    """Section « Nos zones » de la page Services : les 9 départements."""
    bgs = ["", " sky", " white", " navy"]
    secs = []
    for i, d in enumerate(DEPTS):
        bg = bgs[i % 4]
        text = "".join(f"<p>{escape(t)}</p>" for t in d["text"])
        cities = '<div class="cities">' + "".join(f"<span>{escape(c)}</span>" for c in d["cities"]) + "</div>"
        alert = f'<div class="alert"><b>{escape(d["alert"][0])}</b>{escape(d["alert"][1])}</div>' if d.get("alert") else ""
        zoom = ""
        if d["zoom"]:
            zoom = '<div class="zoom">' + "".join(
                f'<article class="rv"><h3>Zoom sur {escape(z["name"])}</h3><div class="tags">' + "".join(f"<span>{escape(t)}</span>" for t in z["tags"])
                + f'</div><p>{escape(z["text"])}</p></article>' for z in d["zoom"]) + "</div>"
        secs.append(f'''<section class="dept{bg}" id="{d["id"]}">
  <div class="wrap">
    <div class="head rv">
      <span class="big" aria-hidden="true">{d["num"]}</span>
      <div><h2>{escape(d["name"])}</h2><p>{escape(d["tagline"])}</p></div>
    </div>
    <div class="split">
      <div class="prose rv" style="margin-top:0">{text}{alert}</div>
      <div class="rv d1"><span class="eyebrow">Villes où nous intervenons</span>{cities}</div>
    </div>
    {zoom}
  </div>
</section>''')
    return f'''<section class="sec sky" id="zones">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Nos zones</span><h2>Toute l’Île-de-France, et l’Oise.</h2>
      <p>Notre équipe est répartie sur tout le territoire francilien : il y a toujours quelqu’un près de votre logement pour un accueil, un ménage ou un imprévu. Choisissez votre département. Votre commune n’est pas citée ? <a href="/contact/" style="color:inherit">Demandez-nous</a>, nous étudions chaque demande.</p></div>
    {dept_tiles()}
  </div>
</section>
{"".join(secs)}'''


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
    yes, no = '<td class="y"><span aria-hidden="true">✓</span><span class="sr">Inclus</span></td>', '<td class="n"><span aria-hidden="true">—</span><span class="sr">Non inclus</span></td>'
    tr = "".join(f'<tr><td>{escape(r[0])}</td>{yes if r[1] else no}{yes if r[2] else no}{yes}</tr>' for r in rows)
    tarif_faq = [FAQ[2], ("Le pourcentage est-il le même pour tous les logements ?",
                          "Les formules démarrent à 10 % et 15 % des revenus locatifs. Le taux exact dépend de votre bien et des services choisis : il est fixé clairement dans votre devis, avant tout engagement."),
                 FAQ[3], FAQ[7]]
    body = f'''<section class="xhero">
  <div class="wrap grid2" style="align-items:center">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow rv">Tarifs et formules</span>
      <h1 class="rv d1">Vous gagnez. <em>Alors nous aussi.</em></h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Pas d’abonnement, pas de frais fixes : notre rémunération est un pourcentage de vos revenus locatifs. Si votre logement ne rapporte pas, nous ne gagnons rien. Nos intérêts sont alignés sur les vôtres.</p>
      <div class="btn-row rv d3"><a class="btn btn-gold" href="/contact/">Estimer mes revenus gratuitement {arrow()}</a></div>
    </div>
    <div class="rv d2">
      <div class="bignum" aria-hidden="true">10<sup>%</sup></div>
      <p class="bigcap">À partir de · sur vos revenus locatifs</p>
      <div class="minip">
        <a href="#formules"><div><b>Parfaite</b><small>L’essentiel, géré de A à Z</small></div><span>dès 10 %</span></a>
        <a class="hot" href="#formules"><div><b>Prémium</b><small>Le plus choisi · on s’occupe de tout</small></div><span>dès 15 %</span></a>
        <a href="#formules"><div><b>Sur-Mesure</b><small>Votre propriété, vos règles</small></div><span>devis</span></a>
      </div>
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
        <tbody>{tr}<tr><td>Options à la carte (accueil VIP, décoration…)</td>{no}{no}{yes}</tr></tbody>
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
      <h1>Une conciergerie présente partout en Île-de-France.</h1>
      <p class="lead">HôteParfait est une conciergerie de location courte durée et une activité de conseil immobilier, dirigée par Lucas Azer. Notre promesse tient en une phrase : votre sérénité, notre priorité.</p>
    </div>
    <figure class="quote rv">
      {picture("connexion1", "Logement lumineux préparé par HôteParfait", 1400, 934, [640, 1000, 1400], "(max-width: 960px) 92vw, 540px", lazy=False)}
      <figcaption><b>« Chaque bien traité comme le nôtre. »</b><small>L’équipe HôteParfait</small></figcaption>
    </figure>
  </div>
</section>
<section class="sec" style="padding-top:60px">
  <div class="narrow prose rv">
    <h2 style="margin-top:0">Pourquoi HôteParfait ?</h2>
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
      <p>Propriétaires et voyageurs racontent leur expérience avec HôteParfait.</p></div>
    {review_cards()}
  </div>
</section>
{band("Faisons connaissance.", "Un appel ou un message suffit pour parler de votre logement et voir si nous sommes faits pour travailler ensemble.")}
'''
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/a-propos/", "inLanguage": "fr-FR",
          "about": {"@id": SITE + "/#business"}, "dateModified": UPDATED}
    add("/a-propos/", page("/a-propos/", "À propos d’HôteParfait, conciergerie Airbnb en Île-de-France",
                           "HôteParfait, conciergerie courte durée et conseil immobilier dirigée par Lucas Azer, avec une équipe répartie dans toute l’Île-de-France et l’Oise.",
                           body, jsonld=[ld, reviews_ld(), breadcrumb(trail)]))


# ======================================================================
def contact(add):
    trail = [("Contact", "/contact/")]
    body = f'''<section class="xhero">
  <div class="wrap grid2" style="align-items:center">
    <div>
      {crumbs_html(trail)}
      <span class="eyebrow rv">Contact · Devis gratuit</span>
      <h1 class="rv d1">Parlons de <em>votre logement.</em></h1>
      <span class="rule rv d2"></span>
      <p class="lead rv d2">Un message, un appel : nous estimons gratuitement le potentiel de votre bien et vous répondons sous 24 h, sans engagement.</p>
      <p class="rv d2" style="margin-top:22px"><span class="live">Réponse sous 24 h, 7j/7</span></p>
      <div class="qcards rv d3">
        <a href="#devis"><i>{icon("mail")}</i><b>Formulaire de devis</b><small>2 minutes, juste en dessous</small></a>
        <a href="{WHATSAPP}" target="_blank" rel="noopener"><i class="wa">{wa_icon()}</i><b>WhatsApp</b><small>La réponse la plus rapide</small></a>
        <a href="tel:{PHONE_INTL}"><i>{icon("phone")}</i><b>Appeler</b><small>{PHONE}</small></a>
      </div>
    </div>
    <figure class="arch rv d2">
      {picture("home-3678955_1280", "Salon d’un logement géré par HôteParfait", 1280, 908, [640, 960, 1280], "(max-width: 960px) 340px, 420px", lazy=False)}
      <div class="float"><b>100%</b><small>bien traité comme le nôtre</small></div>
    </figure>
  </div>
  <nav class="xbar" aria-label="Sur cette page"><div class="wrap"><a href="#devis">Demander un devis</a><a href="#faq">Questions fréquentes</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></nav>
</section>
<section class="sec sky">
  <div class="wrap">{contact_form()}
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
<section class="sec">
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
    add("/contact/", page("/contact/", "Contact, devis gratuit et FAQ | HôteParfait",
                          "Demandez votre devis gratuit de conciergerie Airbnb et trouvez les réponses à vos questions : tarifs, zones, ménage, réglementation. Réponse sous 24 h.",
                          body, jsonld=[ld, faq_ld(FAQ, "/contact/"), breadcrumb(trail)], body_class="xtop"))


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
                           body, jsonld=[breadcrumb(trail)], body_class="night", floating=False))
