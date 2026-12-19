# Générateur du site HôteParfait

Le site est fait de pages HTML simples, générées par ce petit programme Python.
Tout le design est dans `static/assets/site.css`, le comportement dans `static/assets/site.js`.

## Modifier un texte

- Services, formules, avis, FAQ, pages villes : `data.py`
- Contenu des pages (accueil, tarifs, à propos…) : `build.py`
- En-tête, pied de page, numéro, e-mail : `layout.py`

## Régénérer le site

    cd _source
    python3 build.py ..

Le programme réécrit les pages à la racine du dépôt (prêtes pour public_html).
Après une modification de `site.css` ou `site.js`, changez `VERSION` dans `layout.py`
pour que les visiteurs reçoivent la nouvelle version.

## Ajouter une ville

Ajoutez un bloc dans la liste `CITIES` de `data.py`, puis ajoutez le lien dans le pied de page (`layout.py`).
Le dossier `_source` n'est pas accessible en ligne (règle dans `.htaccess`).
