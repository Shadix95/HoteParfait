"""Contenu partagé : services, formules, avis, FAQ, villes."""

SERVICES = [
    {
        "slug": "menage", "icon": "sparkles", "name": "Ménage & Blanchisserie",
        "sub": "Un logement impeccable à chaque arrivée.",
        "items": ["Nettoyage complet après chaque séjour", "Fourniture & entretien du linge", "Repassage et remplacement du linge abîmé"],
        "body": [
            "Après chaque départ, le logement est remis en état complet : pièces de vie, cuisine, salle de bains, literie. Le voyageur suivant entre dans un appartement prêt, propre et rangé, comme dans un hôtel.",
            "Nous fournissons et entretenons le linge de lit et de toilette. Les pièces abîmées sont repassées ou remplacées : c’est souvent ce détail que les voyageurs citent dans leurs avis.",
        ],
    },
    {
        "slug": "accueil", "icon": "key-round", "name": "Check-in & Check-out",
        "sub": "Un accueil à la hauteur de vos voyageurs.",
        "items": ["Accueil personnalisé ou autonome", "Présentation du logement & des règles", "Remise des clés / récupération"],
        "body": [
            "Selon votre logement et vos préférences, l’arrivée se fait en personne ou en autonomie. Dans les deux cas, le voyageur sait exactement où aller et comment entrer.",
            "Nous présentons le logement et ses règles, remettons puis récupérons les clés. Vous n’avez plus à vous déplacer pour chaque arrivée ou chaque départ.",
        ],
    },
    {
        "slug": "communication", "icon": "messages-square", "name": "Communication voyageurs",
        "sub": "Une relation soignée, du premier message au départ.",
        "items": ["Réponses rapides aux demandes 24h/24", "Assistance pendant le séjour", "Gestion des imprévus (arrivée tardive, souci technique…)"],
        "body": [
            "Sur Airbnb et Booking, la rapidité de réponse compte autant que la qualité du logement. Nous répondons aux demandes et aux questions des voyageurs, de la réservation jusqu’au départ.",
            "Pendant le séjour, nous restons joignables et gérons les imprévus : arrivée tardive, wifi capricieux, appareil en panne. Vous n’êtes pas dérangé, sauf si une décision vous revient.",
        ],
    },
    {
        "slug": "maintenance", "icon": "wrench", "name": "Maintenance & Petits travaux",
        "sub": "On répare avant que ça devienne un problème.",
        "items": ["Interventions rapides en cas de panne", "Réparations mineures (ampoule, fuite…)", "Mise en relation avec des artisans si besoin"],
        "body": [
            "Une ampoule grillée ou une petite fuite peut coûter un mauvais avis. Nous intervenons vite sur les réparations mineures pour que le logement reste irréprochable.",
            "Pour les travaux qui dépassent le petit dépannage, nous vous mettons en relation avec des artisans et suivons l’intervention avec vous.",
        ],
    },
    {
        "slug": "gestion", "icon": "receipt-text", "name": "Gestion administrative & financière",
        "sub": "Vos revenus suivis, en toute transparence.",
        "items": ["Facturation des voyageurs", "Récapitulatif mensuel des revenus", "Suivi des dépenses (ménage, réparations…)"],
        "body": [
            "Nous gérons la facturation des voyageurs et tenons le suivi des dépenses liées au logement : ménage, réparations, fournitures.",
            "Chaque mois, vous recevez un récapitulatif clair de vos revenus. Vous savez ce que votre bien a rapporté, et pourquoi.",
        ],
    },
    {
        "slug": "options", "icon": "gift", "name": "Options sur-mesure",
        "sub": "Des attentions qui font toute la différence.",
        "items": ["Accueil VIP (cadeaux de bienvenue…)", "Décoration / relooking du bien", "Location de voiture, massage à domicile…"],
        "body": [
            "Pour sortir du lot, quelques attentions font la différence : un cadeau de bienvenue, un logement redécoré, des services proposés aux voyageurs pendant leur séjour.",
            "Ces options s’ajoutent à votre formule selon vos envies et votre budget. On en parle ensemble lors du devis.",
        ],
    },
]

PLANS = [
    {
        "key": "parfaite", "name": "Formule Parfaite", "sub": "Un coup de main, sans se ruiner.",
        "price": "10%", "note": "à partir de · sur vos revenus locatifs", "inc": "Inclus :",
        "items": ["Création et gestion de l’annonce (Airbnb, Booking…)", "Optimisation des prix", "Gestion des réservations et du calendrier",
                  "Communication avec les voyageurs", "Remise des clés (check-in / check-out)", "Ménage professionnel entre les séjours",
                  "Blanchisserie standard (linge & serviettes)", "Assistance 7j/7 en cas de besoin"],
    },
    {
        "key": "premium", "name": "Formule Prémium", "sub": "On s’occupe de tout, vous profitez.", "hot": True,
        "price": "15%", "note": "à partir de · sur vos revenus locatifs", "inc": "Tout Parfaite, plus :",
        "items": ["Photographie professionnelle", "Fourniture des consommables (savon, papier…)", "Maintenance légère & dépannage rapide",
                  "Accueil personnalisé (physique ou autonome)", "Réassort du linge si besoin", "Compte-rendu mensuel des performances",
                  "Suivi des avis et réponse automatique"],
    },
    {
        "key": "sur-mesure", "name": "Formule Sur-Mesure", "sub": "Une offre à votre image.",
        "price": "Sur devis", "note": "", "inc": "Parfaite + Prémium, plus :",
        "items": ["Votre propriété, vos règles.", "Composez l’offre qui vous ressemble.", "Aucun service imposé, tout est possible."],
    },
]

# Vrais avis Google (décembre 2026), reproduits tels quels
REVIEWS = [
    ("Je viens sur Paris tous les mois pour mes déplacements et je passe régulièrement par HôteParfait pour mes logements. À chaque fois, tout se passe super bien.", "Enzo C.", "Voyageur · avis Google"),
    ("Excellent séjour ! L’appartement était impeccable, propre et parfaitement conforme à la description.", "Ilona C.", "Voyageuse · avis Google"),
    ("Logement bien agencé et très propre. Équipe jeune et réactive.", "Mohamed", "Voyageur · avis Google"),
]

FAQ = [
    ("Que fait une conciergerie Airbnb comme HôteParfait ?",
     "HôteParfait gère votre location courte durée (Airbnb, Booking) de A à Z : création et mise en valeur de l’annonce, tarification, réservations, communication avec les voyageurs, accueil et remise des clés, ménage, linge et petite maintenance. Vous gardez le contrôle et encaissez vos revenus."),
    ("Dans quels départements intervenez-vous ?",
     "Dans toute l’Île-de-France : Paris (75), Seine-et-Marne (77), Yvelines (78), Essonne (91), Hauts-de-Seine (92), Seine-Saint-Denis (93), Val-de-Marne (94) et Val-d’Oise (95), ainsi que dans l’Oise (60). Notre équipe est répartie sur tout le territoire, au plus près de votre logement."),
    ("Combien coûte la conciergerie ?",
     "La Formule Parfaite démarre à 10 % des revenus locatifs et la Formule Prémium à 15 %. La Formule Sur-Mesure est établie sur devis. La demande de devis est gratuite et sans engagement."),
    ("Quelle différence entre la Formule Parfaite et la Formule Prémium ?",
     "La Formule Parfaite couvre l’essentiel : annonce, prix, réservations, communication voyageurs, remise des clés, ménage et linge standard, assistance 7j/7. La Formule Prémium ajoute les photos professionnelles, les consommables, la petite maintenance, un accueil personnalisé, un compte-rendu mensuel des performances et le suivi des avis."),
    ("Qui s’occupe du ménage et du linge ?",
     "Nous nous en chargeons : nettoyage complet après chaque séjour, fourniture et entretien du linge, repassage et remplacement du linge abîmé, pour un logement impeccable à chaque arrivée."),
    ("Comment se passe l’arrivée des voyageurs ?",
     "Selon votre logement et vos préférences, l’accueil est personnalisé (en personne) ou autonome. Nous présentons le logement et ses règles, gérons la remise et la récupération des clés."),
    ("Que se passe-t-il en cas de problème pendant un séjour ?",
     "Nous assurons une assistance aux voyageurs 7 jours sur 7 et gérons les imprévus (arrivée tardive, souci technique). Pour les pannes, nous intervenons rapidement et faisons appel à des artisans si besoin."),
    ("Comment suis-je informé de mes revenus ?",
     "Vous recevez un récapitulatif mensuel clair de vos revenus, avec le suivi des dépenses (ménage, réparations). La Formule Prémium inclut en plus un compte-rendu mensuel des performances."),
    ("Faut-il déclarer son logement avant de le louer en courte durée ?",
     "Les règles dépendent de la commune et du type de logement (résidence principale ou secondaire) : déclaration en mairie, numéro d’enregistrement à afficher sur les annonces, durée maximale de location… À Paris par exemple, une résidence principale ne peut pas être louée plus de 90 jours par an. Avant la mise en ligne, nous vérifions avec vous ce qui s’applique à votre bien."),
    ("Proposez-vous aussi la vente de biens ?",
     "Oui. Lucas Azer, fondateur d’HôteParfait, est agent commercial indépendant en immobilier du réseau MACLÈS. Estimation gratuite, mise en valeur, visites et accompagnement jusqu’à la signature, dans toute l’Île-de-France et l’Oise."),
    ("Comment démarrer avec HôteParfait ?",
     "Demandez votre devis gratuit sur hoteparfait.com ou appelez le 06 66 93 68 60. Nous échangeons sur votre bien et estimons son potentiel, puis nous le mettons en valeur (photos, annonce, prix) et prenons en charge la gestion complète. Réponse sous 24 h."),
]

DEPTS = [
    {
        "num": "75", "id": "paris", "name": "Paris", "tagline": "La destination la plus demandée au monde, avec des règles strictes.",
        "cities": ["Tous les arrondissements"],
        "text": [
            "Paris attire des voyageurs toute l’année : tourisme, salons, congrès, voyages d’affaires. Un logement bien présenté et bien géré s’y loue vite, à condition de respecter un cadre réglementaire parmi les plus stricts de France.",
            "Nous gérons votre location en tenant le compte des nuits louées, en affichant votre numéro d’enregistrement sur chaque annonce et en préparant des arrivées simples dans des immeubles parfois exigeants (copropriété, voisinage).",
        ],
        "alert": ("Bon à savoir à Paris", "Depuis le 1er janvier 2025, une résidence principale ne peut pas être louée en meublé touristique plus de 90 jours par an, et le numéro d’enregistrement doit figurer sur chaque annonce. Une résidence secondaire nécessite une autorisation de changement d’usage avec compensation. Nous vérifions votre situation avant la mise en ligne."),
        "zoom": [],
    },
    {
        "num": "77", "id": "seine-et-marne", "name": "Seine-et-Marne", "tagline": "Disneyland Paris, Fontainebleau, Provins : des familles et des touristes toute l’année.",
        "cities": ["Marne-la-Vallée", "Chessy", "Serris", "Fontainebleau", "Meaux", "Provins", "Melun"],
        "text": [
            "Autour de Disneyland Paris, les familles cherchent des logements spacieux pour quelques nuits, souvent avec plusieurs enfants : un appartement bien équipé y fait la différence face aux hôtels.",
            "Plus au sud, le château et la forêt de Fontainebleau attirent promeneurs, grimpeurs et amateurs de patrimoine, tandis que la cité médiévale de Provins séduit les visiteurs le temps d’un week-end.",
        ],
        "zoom": [],
    },
    {
        "num": "78", "id": "yvelines", "name": "Yvelines", "tagline": "Versailles et l’ouest parisien, entre patrimoine et pôles d’entreprises.",
        "cities": ["Versailles", "Saint-Germain-en-Laye", "Rambouillet", "Saint-Quentin-en-Yvelines", "Vélizy-Villacoublay", "Poissy"],
        "text": [
            "Le château de Versailles fait venir des visiteurs du monde entier, qui apprécient de dormir sur place pour profiter du domaine dès l’ouverture.",
            "Les pôles d’entreprises de Saint-Quentin-en-Yvelines et de Vélizy génèrent une demande régulière de séjours professionnels en semaine, qui complète bien la clientèle touristique du week-end.",
        ],
        "zoom": [],
    },
    {
        "num": "91", "id": "essonne", "name": "Essonne", "tagline": "Le plateau de Saclay, Massy et la proximité d’Orly.",
        "cities": ["Massy", "Palaiseau", "Saclay", "Évry-Courcouronnes", "Corbeil-Essonnes", "Étampes"],
        "text": [
            "Avec l’Université Paris-Saclay, ses grandes écoles et ses centres de recherche, l’Essonne accueille chercheurs, étudiants et intervenants pour des séjours de quelques jours à quelques semaines.",
            "La gare TGV de Massy et la proximité de l’aéroport d’Orly en font aussi une étape pratique pour les voyageurs de passage.",
        ],
        "zoom": [],
    },
    {
        "num": "92", "id": "hauts-de-seine", "name": "Hauts-de-Seine", "tagline": "La Défense, Boulogne, Neuilly : une clientèle d’affaires exigeante.",
        "cities": ["Boulogne-Billancourt", "Neuilly-sur-Seine", "Nanterre", "Courbevoie", "Puteaux", "Issy-les-Moulineaux", "Levallois-Perret"],
        "text": [
            "Le quartier d’affaires de La Défense attire chaque semaine des professionnels en déplacement qui recherchent un logement confortable, calme et bien équipé pour travailler.",
            "Les soirs de concert à la Paris La Défense Arena et la proximité immédiate de Paris complètent la demande, avec une clientèle qui attend un niveau de service élevé.",
        ],
        "zoom": [],
    },
    {
        "num": "93", "id": "seine-saint-denis", "name": "Seine-Saint-Denis", "tagline": "Stade de France, Basilique et Paris à quelques minutes.",
        "cities": ["Saint-Denis", "Montreuil", "Aubervilliers", "Pantin", "Noisy-le-Grand", "Tremblay-en-France"],
        "text": [
            "Aux portes de Paris, la Seine-Saint-Denis accueille les grands événements du Stade de France et des voyageurs qui choisissent d’y dormir pour visiter la capitale à meilleur prix.",
        ],
        "zoom": [
            {"name": "Saint-Denis", "tags": ["Stade de France", "Basilique", "RER B et D · métro 13"],
             "text": "Les soirs de match et de concert, des dizaines de milliers de spectateurs cherchent à dormir près du stade. La Basilique, premier grand chef-d’œuvre gothique et nécropole des rois de France, attire des visiteurs toute l’année, et la Gare du Nord est à quelques minutes en RER D ou en Transilien H. Nous ajustons vos prix aux événements et préparons des arrivées tardives sans stress."},
        ],
    },
    {
        "num": "94", "id": "val-de-marne", "name": "Val-de-Marne", "tagline": "Orly, Vincennes, Créteil : escales, affaires et visites.",
        "cities": ["Vincennes", "Saint-Maur-des-Fossés", "Créteil", "Ivry-sur-Seine", "Vitry-sur-Seine", "Orly"],
        "text": [
            "L’aéroport d’Orly amène une clientèle d’escale qui cherche un logement simple et proche pour une ou deux nuits, avec une arrivée facile à toute heure.",
            "Le château et le bois de Vincennes, les bords de Marne et la proximité de Paris attirent aussi les familles et les touristes pour des séjours plus longs.",
        ],
        "zoom": [],
    },
    {
        "num": "95", "id": "val-d-oise", "name": "Val-d’Oise", "tagline": "Enghien, Cergy, Roissy : une demande variée et régulière.",
        "cities": ["Enghien-les-Bains", "Cergy", "Pontoise", "Eaubonne", "Ermont", "Montmorency", "Argenteuil", "Auvers-sur-Oise"],
        "text": [
            "Entre l’aéroport Roissy-Charles-de-Gaulle, les pôles universitaires de Cergy et les sites de loisirs, le Val-d’Oise réunit des voyageurs d’affaires, des familles et des touristes, souvent à des moments différents de l’année.",
        ],
        "zoom": [
            {"name": "Enghien-les-Bains", "tags": ["Seule station thermale d’Île-de-France", "Lac et casino", "Gare du Nord ≈ 15 min"],
             "text": "Construite autour de son lac de plus de 40 hectares, Enghien-les-Bains reçoit curistes, visiteurs du Casino Barrière et festivaliers (Enghien Jazz Festival au début de l’été, Bains Numériques en juin). Nous adaptons vos prix aux événements et mettons en valeur le cadre au bord de l’eau."},
            {"name": "Cergy-Pontoise", "tags": ["RER A · Paris ≈ 35 min", "ESSEC et CY Cergy Paris Université", "Île de loisirs"],
             "text": "Cergy vit au rythme des rentrées, concours, jurys et remises de diplômes : autant de moments où parents, intervenants et candidats cherchent un logement. L’été, l’île de loisirs de 250 hectares attire les familles. Nous anticipons le calendrier universitaire pour ajuster vos prix et vos disponibilités."},
        ],
    },
    {
        "num": "60", "id": "oise", "name": "Oise", "tagline": "Chantilly, Parc Astérix, Senlis, Compiègne : l’escapade préférée des Parisiens.",
        "cities": ["Chantilly", "Senlis", "Compiègne", "Plailly", "Beauvais", "Creil"],
        "text": [
            "À moins d’une heure de Paris, le sud de l’Oise attire les familles du Parc Astérix, les amateurs de patrimoine (Senlis, château de Compiègne) et les voyageurs qui passent par l’aéroport de Beauvais.",
        ],
        "zoom": [
            {"name": "Chantilly", "tags": ["Domaine et musée Condé", "Grandes Écuries · hippodrome", "Gare du Nord ≈ 25 min en TER"],
             "text": "Le Domaine de Chantilly réunit le château, le musée Condé, le parc de Le Nôtre et les Grandes Écuries du XVIIIe siècle. L’hippodrome, inauguré en 1834, accueille de nombreuses journées de courses, et la forêt offre plus de 6 000 hectares de balades. Une clientèle exigeante, à qui nous réservons une annonce et un accueil haut de gamme."},
        ],
    },
]

AREA = ["Paris (75)", "Seine-et-Marne (77)", "Yvelines (78)", "Essonne (91)", "Hauts-de-Seine (92)", "Seine-Saint-Denis (93)",
        "Val-de-Marne (94)", "Val-d’Oise (95)", "Oise (60)"]
