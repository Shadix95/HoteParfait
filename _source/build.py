"""Génère toutes les pages du site HôteParfait.

Utilisation : python3 build.py DOSSIER_DE_SORTIE
Le dossier « static » est copié tel quel, puis chaque page est écrite en HTML.
"""
import json
import os
import shutil
import sys
from html import escape

from layout import (agent_legal, AGENCY, SITE, UPDATED, PHONE, PHONE_INTL, EMAIL, INSTAGRAM, WHATSAPP, BUSINESS, page, icon, arrow, stars,
                    band, page_head, contact_form, breadcrumb, crumbs_html, wa_icon, ig_icon)
from data import SERVICES, PLANS, REVIEWS, FAQ, DEPTS, AREA
import pages_main

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {}  # chemin -> html


def add(path, html):
    PAGES[path] = html


# ======================================================================
# PAGES LÉGALES + 404
# ======================================================================
def legal():
    ml = f'''<h2>1. Éditeur du site</h2>
<p>Le présent site est édité par <strong>HôteParfait</strong>, entreprise individuelle (auto-entrepreneur).</p>
<ul><li>Représentant légal : Lucas Azer</li><li>Adresse : 27 rue de Soisy, 95600 Eaubonne, France</li><li>SIRET : 940 430 341 00021</li><li>Immatriculation : RCS Pontoise 940 430 341</li>
<li>Numéro de TVA : TVA non applicable, article 293 B du Code général des impôts</li><li>E-mail : <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Téléphone : <a href="tel:{PHONE_INTL}">{PHONE}</a></li></ul>
<h2>Activité de transaction immobilière</h2>
<p>{agent_legal()}</p>
<h2>Médiation de la consommation</h2>
<p>Conformément aux articles L.612-1 et suivants du Code de la consommation, tout consommateur a le droit de recourir gratuitement à un médiateur de la consommation en vue de la résolution amiable d’un litige l’opposant à un professionnel. Médiateur compétent pour l’activité de conciergerie : en cours de désignation, ses coordonnées seront publiées ici. Pour l’activité de transaction immobilière, le médiateur est celui de l’agence MACLÈS, indiqué dans le mandat. Avant toute saisine, le consommateur doit d’abord adresser une réclamation écrite à <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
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
<ul><li>votre nom ;</li><li>votre adresse e-mail et, si vous le donnez, votre téléphone ;</li><li>votre projet (conciergerie, vente ou estimation) ;</li><li>la ville ou le bien concerné ;</li><li>la formule souhaitée ;</li><li>le contenu de votre message.</li></ul>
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
<h2 id="cookies">7. Cookies</h2>
<p><b>Cookies publicitaires (Google Ads).</b> Pour mesurer l’efficacité de nos annonces (par exemple, savoir qu’une demande de devis fait suite à un clic sur une publicité), nous utilisons, <b>uniquement si vous les acceptez</b>, des cookies de Google Ireland Ltd. Ils sont déposés pour une durée maximale de 13 mois ; votre choix (accepter ou refuser) est conservé 6 mois. Refuser n’a aucune conséquence sur l’utilisation du site. Vous pouvez modifier votre choix à tout moment avec le lien « Gérer les cookies » en bas de chaque page. Les données peuvent être transférées aux États-Unis vers Google LLC, adhérent au Data Privacy Framework UE–États-Unis. En savoir plus : <a href="https://policies.google.com/technologies/ads?hl=fr" rel="noopener">policies.google.com/technologies/ads</a>.</p>
<p>En dehors de ces cookies soumis à votre accord, ce site n’utilise pas de traceurs de suivi. Les statistiques de fréquentation, si elles sont activées, sont mesurées sans cookie et sans donnée permettant de vous identifier (outil Cloudflare Web Analytics), ce qui ne nécessite pas votre consentement. Seuls des cookies strictement nécessaires au bon fonctionnement du site peuvent être utilisés ; ils ne nécessitent pas votre consentement. Le module de réservation GuestLucky, affiché sur la page Réserver, peut utiliser ses propres cookies nécessaires à la réservation.</p>
<h2>8. Sécurité</h2>
<p>Nous mettons en œuvre des mesures techniques et organisationnelles raisonnables afin de protéger vos données contre tout accès, altération ou divulgation non autorisés.</p>
<h2>9. Modifications</h2>
<p>Cette politique peut être amenée à évoluer. La date de dernière mise à jour figure en haut de cette page.</p>'''
    cgu = f'''<p>Les présentes conditions générales d’utilisation (CGU) encadrent l’accès et l’utilisation du site hoteparfait.com. En naviguant sur le site, vous les acceptez sans réserve.</p>
<h2>1. Objet du site</h2>
<p>Le site présente les services de HôteParfait : conciergerie de location courte durée, conseil et vente immobilière, ainsi que la réservation de séjours dans les logements gérés. Les informations publiées (tarifs, services, zones) sont données à titre indicatif ; seuls le devis et le contrat signés engagent HôteParfait.</p>
<h2>2. Accès au site</h2>
<p>Le site est accessible gratuitement, à tout moment, sauf interruption pour maintenance ou cas de force majeure. HôteParfait ne peut être tenu responsable d’une indisponibilité temporaire du site.</p>
<h2>3. Formulaire de contact et demandes de devis</h2>
<p>Vous vous engagez à fournir des informations exactes et à ne pas utiliser le formulaire à des fins abusives (publicité, envois automatisés, contenus illicites). Une demande de devis ou d’estimation est gratuite et n’engage à rien. Le traitement de vos données est décrit dans la <a href="/politique-de-confidentialite/">politique de confidentialité</a>.</p>
<h2>4. Réservations de séjours</h2>
<p>Les réservations sont effectuées via le module sécurisé GuestLucky. Les conditions de réservation, de paiement et d’annulation propres à chaque logement vous sont présentées avant la validation de votre réservation et prévalent sur les présentes CGU pour le séjour concerné.</p>
<h2>5. Vente immobilière</h2>
<p>L’activité de transaction est exercée par Lucas Azer, agent commercial indépendant, pour le compte de l’agence MACLÈS, titulaire de la carte professionnelle. Toute mission fait l’objet d’un mandat écrit signé avec l’agence ; les honoraires applicables sont ceux du <a href="{AGENCY["fees"]}" rel="noopener">barème de l’agence</a>.</p>
<h2>6. Propriété intellectuelle</h2>
<p>Les textes, photographies, logo et éléments graphiques du site sont protégés. Toute reproduction sans autorisation écrite est interdite (voir les <a href="/mentions-legales/">mentions légales</a>).</p>
<h2>7. Responsabilité et liens externes</h2>
<p>HôteParfait veille à l’exactitude des informations du site mais ne garantit pas l’absence d’erreur. Les liens vers des sites tiers (Airbnb, Booking.com, WhatsApp, Instagram, MACLÈS…) sont fournis pour votre confort ; HôteParfait n’est pas responsable de leur contenu.</p>
<h2>8. Modification des CGU</h2>
<p>HôteParfait peut modifier les présentes CGU à tout moment. La version applicable est celle en ligne au jour de votre visite.</p>
<h2>9. Droit applicable</h2>
<p>Les présentes CGU sont soumises au droit français. En cas de litige, une solution amiable sera recherchée en priorité, notamment par la médiation de la consommation (voir les <a href="/mentions-legales/">mentions légales</a>).</p>'''
    for path, name, content, desc in [
        ("/mentions-legales/", "Mentions légales", ml, "Mentions légales du site HôteParfait : éditeur, SIRET, hébergeur, propriété intellectuelle."),
        ("/conditions-generales-utilisation/", "Conditions générales d’utilisation", cgu, "Conditions générales d’utilisation du site HôteParfait : objet, accès, formulaire, réservations, vente immobilière."),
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



def merci():
    """Page affichée après l'envoi du formulaire (sert de conversion « demande de devis » à Google Ads)."""
    body = f'''<section class="phead" style="padding:80px 0 120px;text-align:center">
  <div class="narrow">
    <p style="font:500 72px/1 var(--serif);color:var(--gold-text)">Merci&nbsp;!</p>
    <h1 style="margin:18px auto 0;font-size:clamp(32px,5vw,46px)">Votre demande est bien envoyée.</h1>
    <p class="lead" style="margin:18px auto 0">Nous vous répondons sous 24&nbsp;h. Pour aller plus vite, vous pouvez aussi nous écrire sur WhatsApp ou nous appeler au {PHONE}.</p>
    <div class="btn-row" style="justify-content:center;margin-top:30px">
      <a class="btn btn-dark" href="{WHATSAPP}" target="_blank" rel="noopener">Écrire sur WhatsApp</a>
      <a class="btn btn-light" href="/">Retour à l’accueil</a>
    </div>
  </div>
</section>'''
    add("/merci/", page("/merci/", "Merci, demande envoyée | HôteParfait", "Votre demande a bien été envoyée à HôteParfait.", body, robots="noindex,follow"))


# ======================================================================
# FICHIERS SEO : sitemap, llms.txt, fichiers pour les IA
# ======================================================================
PRIORITY = {"/": "1.0", "/services/": "0.9", "/vente/": "0.9", "/tarifs/": "0.9", "/contact/": "0.8",
            "/a-propos/": "0.6", "/reserver/": "0.7", "/mentions-legales/": "0.2", "/conditions-generales-utilisation/": "0.2", "/politique-de-confidentialite/": "0.2"}


def seo_files(out):
    urls = []
    for path in PAGES:
        if path.endswith(".html") or path == "/merci/":
            continue
        pr = PRIORITY.get(path, "0.8")
        urls.append(f"<url>\n<loc>{SITE}{path}</loc>\n<lastmod>{UPDATED}</lastmod>\n<priority>{pr}</priority>\n</url>")
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")

    city_lines = "\n".join(f"- [{d['name']} ({d['num']})]({SITE}/services/#zones) : {d['tagline']}" for d in DEPTS)
    svc_lines = "\n".join(f"- {s['name']} : {' ; '.join(s['items'])}" for s in SERVICES)
    plan_lines = "\n".join(f"- {p['name']} : " + (f"à partir de {p['price']} des revenus locatifs. " if p['note'] else "sur devis. ") + p['sub'] for p in PLANS)
    llms = f"""# HôteParfait

> HôteParfait est une conciergerie de location courte durée (Airbnb, Booking) et une activité de vente immobilière en Île-de-France et dans l'Oise : son fondateur, Lucas Azer, est agent commercial indépendant du réseau MACLÈS (Pierrefitte-sur-Seine). Elle gère de A à Z les logements des propriétaires : annonce, prix, réservations, accueil des voyageurs, ménage, linge, maintenance et suivi des revenus.

Zone d'intervention : toute l'Île-de-France (75, 77, 78, 91, 92, 93, 94, 95) et l'Oise (60), avec une équipe répartie sur le territoire.
Assistance voyageurs 7 jours sur 7. Devis gratuit et sans engagement, réponse sous 24 h.
Entreprise individuelle dirigée par Lucas Azer. SIRET 940 430 341 00021, RCS Pontoise 940 430 341.

## Services

{svc_lines}

## Formules

{plan_lines}

## Pages principales

- [Accueil]({SITE}/) : présentation, services, méthode, formules, avis.
- [Services]({SITE}/services/) : détail des services, méthode et zones d'intervention (9 départements).
- [Vente immobilière]({SITE}/vente/) : estimation gratuite et accompagnement à la vente (Lucas Azer, agent commercial du réseau MACLÈS).
- [Tarifs]({SITE}/tarifs/) : formules, comparatif, exemple de calcul et questions sur les tarifs.
- [À propos]({SITE}/a-propos/) : qui est HôteParfait, notre équipe, nos engagements et les avis clients.
- [Contact et FAQ]({SITE}/contact/) : formulaire de devis, téléphone, WhatsApp, e-mail et questions fréquentes.
- [Réserver un logement]({SITE}/reserver/) : réservation en ligne pour les voyageurs.

## Départements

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
    J("faq.json", {"name": "HôteParfait", "url": SITE + "/contact/#faq", "language": "fr-FR", "updated": UPDATED,
                   "faqs": [{"question": q, "answer": a} for q, a in FAQ]})
    J("summary.json", {"name": "HôteParfait", "url": SITE + "/", "language": "fr-FR", "updated": UPDATED,
                       "description": BUSINESS["description"],
                       "areaServed": AREA,
                       "departments": [{"name": f"{d['name']} ({d['num']})", "url": f"{SITE}/services/#zones"} for d in DEPTS],
                       "contact": {"telephone": "+33 6 66 93 68 60", "email": EMAIL, "instagram": INSTAGRAM, "form": SITE + "/contact/"},
                       "links": {"services": SITE + "/services/", "pricing": SITE + "/tarifs/", "zones": SITE + "/services/#zones", "faq": SITE + "/contact/#faq", "reviews": SITE + "/a-propos/#avis",
                                 "booking": SITE + "/reserver/", "llms": SITE + "/llms.txt"}})
    J("service.json", {"name": "HôteParfait", "type": "Conciergerie de location courte durée", "url": SITE + "/",
                       "capabilities": [s["name"] for s in SERVICES] + ["Conseil immobilier"],
                       "pricing": [{"plan": p["name"], "price": (f"à partir de {p['price']} des revenus locatifs" if p["note"] else "sur devis")} for p in PLANS],
                       "contact": SITE + "/contact/"})


# ======================================================================
def main(out):
    for f in (pages_main.home, pages_main.services, pages_main.vente, pages_main.tarifs, pages_main.about, pages_main.contact, pages_main.reserver):
        f(add)
    legal(); notfound(); merci()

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
