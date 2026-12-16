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

REVIEWS = [
    ("HôteParfait a pris en charge mon appartement et tout s’est déroulé sans stress. Propreté impeccable et réservations simplifiées.", "Karim B.", "Propriétaire"),
    ("Équipe réactive et très professionnelle. Les voyageurs commentent toujours la qualité du linge et de l’accueil.", "Sophie M.", "Propriétaire"),
    ("Accueil chaleureux et logement impeccable. Les petites attentions (linge propre, guide local) ont fait la différence.", "Thomas L.", "Voyageur"),
]

FAQ = [
    ("Que fait une conciergerie Airbnb comme HôteParfait ?",
     "HôteParfait gère votre location courte durée (Airbnb, Booking) de A à Z : création et mise en valeur de l’annonce, tarification, réservations, communication avec les voyageurs, accueil et remise des clés, ménage, linge et petite maintenance. Vous gardez le contrôle et encaissez vos revenus."),
    ("Dans quels départements intervenez-vous ?",
     "Nous intervenons dans le Val-d’Oise (95), l’Oise (60), les Hauts-de-Seine (92) et la Seine-Saint-Denis (93). Pour un bien situé ailleurs en Île-de-France, contactez-nous : nous étudions chaque demande."),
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
     "Les règles dépendent de la commune et du type de logement (résidence principale ou secondaire) : déclaration en mairie, numéro d’enregistrement à afficher sur les annonces, durée maximale de location… Avant la mise en ligne, nous vérifions avec vous ce qui s’applique à votre bien."),
    ("Comment démarrer avec HôteParfait ?",
     "Demandez votre devis gratuit sur hoteparfait.com ou appelez le 06 66 93 68 60. Nous échangeons sur votre bien et estimons son potentiel, puis nous le mettons en valeur (photos, annonce, prix) et prenons en charge la gestion complète. Réponse sous 24 h."),
]

CITIES = [
    {
        "slug": "eaubonne", "name": "Eaubonne", "dept": "Val-d’Oise (95)", "cp": "95600",
        "title": "Conciergerie Airbnb à Eaubonne (95) | HôteParfait",
        "desc": "Conciergerie Airbnb et Booking à Eaubonne : ménage, accueil des voyageurs, annonce et revenus gérés par une équipe basée sur place. Devis gratuit.",
        "lead": "Eaubonne, c’est chez nous : HôteParfait est installé rue de Soisy. Votre logement est géré par une équipe à quelques minutes, pour des interventions rapides et un suivi de près.",
        "facts": [("Notre base", "27 rue de Soisy, à Eaubonne"), ("En train", "Gare d’Ermont-Eaubonne : RER C, lignes H et J"), ("Vers Paris", "Gare du Nord et Saint-Lazare en direct")],
        "why_title": "Louer en courte durée à Eaubonne",
        "why": [
            "Eaubonne attire les voyageurs qui veulent Paris sans en payer le prix : la gare d’Ermont-Eaubonne relie directement la Gare du Nord et Saint-Lazare, et le RER C file vers l’ouest parisien.",
            "Autour, le lac d’Enghien et la forêt de Montmorency offrent un cadre plus calme que la capitale. C’est un argument fort pour les familles et les séjours de plusieurs nuits.",
            "Pour vous, propriétaire, notre présence sur place change tout : un oubli de clé, une panne ou un ménage à avancer se règlent en quelques minutes, pas en quelques heures.",
        ],
        "guests": ["Familles en visite chez des proches", "Professionnels en mission dans le Val-d’Oise", "Visiteurs de Paris qui cherchent plus d’espace", "Séjours longs entre deux logements"],
        "focus": [
            ("Réactivité maximale", "Basés à Eaubonne, nous intervenons très vite en cas d’imprévu : arrivée tardive, clé, petite panne."),
            ("Annonce qui vend la gare", "Nous mettons en avant ce que cherchent les voyageurs : accès direct à Paris, calme, stationnement."),
            ("Suivi de proximité", "Passages réguliers dans le logement, ménage contrôlé, linge entretenu entre chaque séjour."),
        ],
        "faq": [
            ("Où est basée HôteParfait ?", "Au 27 rue de Soisy, à Eaubonne (95600). C’est le cœur de notre zone d’intervention, avec les communes voisines du Val-d’Oise."),
            ("Gérez-vous aussi les communes autour d’Eaubonne ?", "Oui : nous intervenons dans les communes voisines comme Ermont, Enghien-les-Bains, Montmorency, Saint-Gratien ou Soisy-sous-Montmorency. Demandez un devis pour vérifier votre adresse."),
            ("Mon logement est petit, est-ce intéressant ?", "Les studios et petits appartements bien situés près d’une gare se louent bien en courte durée. Nous estimons le potentiel de votre bien lors du premier échange, gratuitement."),
        ],
    },
    {
        "slug": "enghien-les-bains", "name": "Enghien-les-Bains", "dept": "Val-d’Oise (95)", "cp": "95880",
        "title": "Conciergerie Airbnb à Enghien-les-Bains (95) | HôteParfait",
        "desc": "Conciergerie Airbnb à Enghien-les-Bains : gestion complète de votre location près du lac, des thermes et du casino. Ménage, accueil, revenus. Devis gratuit.",
        "lead": "Lac, thermes, casino, festivals : Enghien-les-Bains reçoit des visiteurs toute l’année. Nous gérons votre location pour qu’elle profite de cette demande, sans que vous ayez à vous en occuper.",
        "facts": [("Atout n°1", "Seule station thermale d’Île-de-France"), ("Vers Paris", "Gare du Nord à environ 15 minutes"), ("Événements", "Enghien Jazz Festival, Bains Numériques")],
        "why_title": "Pourquoi Enghien-les-Bains se loue bien",
        "why": [
            "Construite autour de son lac de plus de 40 hectares, Enghien-les-Bains est la seule station thermale d’Île-de-France. Les thermes, le Casino Barrière et son théâtre font venir des visiteurs en semaine comme le week-end.",
            "Le calendrier culturel crée des pics de demande : l’Enghien Jazz Festival au début de l’été, les Bains Numériques en juin, sans compter les spectacles du théâtre du casino.",
            "Avec la Gare du Nord à un quart d’heure environ et l’aéroport de Roissy accessible, c’est aussi une base pratique pour des voyageurs qui visitent Paris mais préfèrent dormir au calme, au bord de l’eau.",
        ],
        "guests": ["Curistes et clients des thermes", "Visiteurs du casino et du théâtre", "Festivaliers (jazz, arts numériques)", "Voyageurs d’affaires et séminaires"],
        "focus": [
            ("Prix ajustés aux événements", "Nous adaptons vos tarifs aux périodes de festival, aux week-ends et à la saison pour ne pas louer trop bas."),
            ("Mise en valeur du cadre", "Photos et annonce qui mettent en avant le lac, la proximité des thermes et des villas Belle Époque."),
            ("Équipe à côté", "Notre base d’Eaubonne est voisine : interventions rapides, ménage soigné entre deux séjours."),
        ],
        "faq": [
            ("Les curistes louent-ils en courte durée ?", "Les cures et soins aux thermes amènent des séjours de plusieurs nuits. Un logement bien équipé, calme et proche du lac répond bien à cette demande."),
            ("Quelle période est la plus demandée ?", "Les beaux jours et les grands événements (festival de jazz, Bains Numériques) concentrent la demande, mais les thermes et le casino font venir des visiteurs toute l’année."),
            ("Êtes-vous loin d’Enghien-les-Bains ?", "Non : nous sommes basés à Eaubonne, commune voisine. Nous pouvons intervenir rapidement en cas de besoin."),
        ],
    },
    {
        "slug": "cergy", "name": "Cergy", "dept": "Val-d’Oise (95)", "cp": "95000",
        "title": "Conciergerie Airbnb à Cergy-Pontoise (95) | HôteParfait",
        "desc": "Conciergerie Airbnb à Cergy et Cergy-Pontoise : gestion de votre location courte durée près de l’ESSEC, de l’université et du RER A. Devis gratuit.",
        "lead": "Préfecture du Val-d’Oise, ville étudiante et pôle d’affaires, Cergy accueille chaque année étudiants, familles et professionnels de passage. Nous gérons votre logement pour capter cette demande.",
        "facts": [("En RER", "RER A, gare de Cergy-Préfecture"), ("Vers Paris", "Environ 35 minutes du centre"), ("Pôles", "ESSEC, CY Cergy Paris Université, île de loisirs")],
        "why_title": "Cergy, une demande qui ne s’arrête pas",
        "why": [
            "Avec le campus de l’ESSEC et CY Cergy Paris Université, Cergy vit au rythme des rentrées, des concours, des jurys et des remises de diplômes. Autant de moments où parents, intervenants et candidats cherchent un logement pour quelques nuits.",
            "Le RER A dessert Cergy-Préfecture et relie le centre de Paris en environ 35 minutes, avec La Défense sur le trajet : un atout pour les professionnels en déplacement.",
            "L’été, l’île de loisirs de Cergy-Pontoise et ses 250 hectares attirent les familles. Votre logement peut ainsi tourner toute l’année, avec des profils de voyageurs différents selon la saison.",
        ],
        "guests": ["Parents et étudiants (rentrées, concours, diplômes)", "Intervenants et professionnels en mission", "Familles en vacances (île de loisirs)", "Voyageurs vers La Défense ou Paris"],
        "focus": [
            ("Calendrier universitaire", "Nous anticipons les temps forts (rentrées, concours, diplômes) pour ajuster vos prix et vos disponibilités."),
            ("Séjours de plusieurs nuits", "Logement pensé pour travailler et se reposer : wifi, espace bureau, linge et ménage soignés."),
            ("Arrivée simple", "Accueil autonome ou en personne, avec des instructions claires depuis la gare RER."),
        ],
        "faq": [
            ("Gérez-vous les logements de toute l’agglomération ?", "Nous intervenons à Cergy et dans les communes de Cergy-Pontoise. Indiquez votre adresse dans la demande de devis pour que nous confirmions."),
            ("Un logement étudiant peut-il passer en courte durée ?", "Cela dépend de votre bail et des règles de votre commune. Nous faisons le point avec vous avant toute mise en location courte durée."),
            ("Quels voyageurs viennent à Cergy ?", "Surtout des familles et étudiants autour du calendrier universitaire, des professionnels en mission et, l’été, des familles qui profitent de l’île de loisirs."),
        ],
    },
    {
        "slug": "saint-denis", "name": "Saint-Denis", "dept": "Seine-Saint-Denis (93)", "cp": "93200",
        "title": "Conciergerie Airbnb à Saint-Denis (93) | HôteParfait",
        "desc": "Conciergerie Airbnb à Saint-Denis : gestion de votre location près du Stade de France et de la Basilique. Accueil, ménage, prix et revenus. Devis gratuit.",
        "lead": "Stade de France, Basilique, Paris à quelques minutes : Saint-Denis concentre une forte demande de voyageurs. Nous gérons votre location pour en profiter, sans les contraintes.",
        "facts": [("Lieux phares", "Stade de France, Basilique-cathédrale"), ("Vers Paris", "Gare du Nord en quelques minutes"), ("En transport", "RER B et D, Transilien H, métro 13")],
        "why_title": "Saint-Denis, au cœur des grands événements",
        "why": [
            "Les soirs de match et de concert au Stade de France, des dizaines de milliers de spectateurs cherchent à dormir près du stade. Ce sont les nuits où une location bien gérée se remplit le plus vite.",
            "La Basilique-cathédrale de Saint-Denis, premier grand chef-d’œuvre de l’art gothique et nécropole des rois de France, attire des visiteurs toute l’année.",
            "Et surtout, Paris est à quelques minutes : la Gare du Nord est accessible en RER D ou en Transilien H. Beaucoup de touristes choisissent Saint-Denis pour visiter la capitale à un meilleur prix.",
        ],
        "guests": ["Spectateurs de matchs et de concerts", "Touristes qui visitent Paris", "Visiteurs de la Basilique", "Professionnels du quartier d’affaires de la Plaine"],
        "focus": [
            ("Prix calés sur les événements", "Nous suivons le calendrier du Stade de France pour ajuster vos tarifs les soirs de grande affluence."),
            ("Arrivées tardives maîtrisées", "Après un concert, les voyageurs arrivent tard : accueil autonome et instructions claires pour une arrivée sans stress."),
            ("Règles locales vérifiées", "Avant la mise en ligne, nous vérifions avec vous les démarches qui s’appliquent à votre logement dans la commune."),
        ],
        "faq": [
            ("Les soirs de concert sont-ils vraiment rentables ?", "Ce sont les dates les plus demandées. Nous ajustons vos prix en conséquence et préparons le logement pour des arrivées tardives."),
            ("Faut-il un numéro d’enregistrement à Saint-Denis ?", "Les règles de location courte durée dépendent de la commune et de votre situation. Nous vérifions avec vous les démarches à faire avant de publier l’annonce."),
            ("Les voyageurs viennent-ils seulement pour le stade ?", "Non : beaucoup visitent Paris et choisissent Saint-Denis pour sa proximité avec la Gare du Nord, ou viennent pour la Basilique et le quartier d’affaires."),
        ],
    },
    {
        "slug": "chantilly", "name": "Chantilly", "dept": "Oise (60)", "cp": "60500",
        "title": "Conciergerie Airbnb à Chantilly (60) | HôteParfait",
        "desc": "Conciergerie Airbnb à Chantilly : gestion de votre location près du château, des Grandes Écuries et de l’hippodrome. Ménage, accueil, revenus. Devis gratuit.",
        "lead": "Château, Grandes Écuries, hippodrome, forêt : Chantilly est l’une des escapades favorites des Parisiens et des touristes étrangers. Nous gérons votre location pour en faire une adresse recherchée.",
        "facts": [("Incontournable", "Domaine de Chantilly et musée Condé"), ("Vers Paris", "Environ 25 minutes en TER depuis la Gare du Nord"), ("Gare", "Chantilly-Gouvieux (TER et RER D)")],
        "why_title": "Chantilly, une destination à part",
        "why": [
            "Le Domaine de Chantilly réunit le château et son musée Condé, le parc dessiné par Le Nôtre et les Grandes Écuries, bâties au XVIIIe siècle pour accueillir 240 chevaux. Il attire des visiteurs du monde entier.",
            "Le cheval fait partie de l’identité de la ville : l’hippodrome, inauguré en 1834, accueille de nombreuses journées de courses. Autour, la forêt de Chantilly offre plus de 6 000 hectares de balades.",
            "À environ 25 minutes de la Gare du Nord en TER, Chantilly se prête aussi bien aux week-ends qu’aux séjours plus longs, pour des voyageurs qui cherchent du charme à deux pas de Paris.",
        ],
        "guests": ["Touristes du domaine et du musée Condé", "Passionnés de courses hippiques", "Couples et familles en week-end", "Randonneurs et cyclistes de la forêt"],
        "focus": [
            ("Annonce haut de gamme", "Photos et textes à la hauteur de la destination, pour une clientèle exigeante."),
            ("Week-ends optimisés", "Tarifs ajustés aux week-ends, aux journées de courses et à la saison touristique."),
            ("Accueil soigné", "Accueil personnalisé possible, conseils de visite, attentions de bienvenue en option."),
        ],
        "faq": [
            ("Intervenez-vous dans l’Oise ?", "Oui, l’Oise (60) fait partie de notre zone, avec Chantilly et ses environs. Indiquez l’adresse de votre bien dans la demande de devis."),
            ("Quels voyageurs viennent à Chantilly ?", "Des touristes français et étrangers venus pour le domaine, des passionnés de courses, des couples en week-end et des amoureux de nature."),
            ("Le domaine ferme-t-il une partie de l’année ?", "Le Domaine de Chantilly prévoit une fermeture annuelle en début d’année. Nous en tenons compte pour adapter vos prix et votre calendrier."),
        ],
    },
]
