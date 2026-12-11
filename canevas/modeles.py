"""Définition des canevas.

Chaque canevas est une grille de 10 colonnes sur 6 lignes.
Un bloc = (colonne, ligne, largeur, hauteur, numéro, titre, sous-titre, question, couleur).
Pour ajouter un canevas, il suffit d'ajouter une entrée dans CANEVAS.
"""

ROSE = "C03F8E"
GRIS = "7F7F7F"
ORANGE = "E86A2C"
VERT = "7FA832"
BLEU = "2F6DB5"
VIOLET = "7048A8"

BMC = {
    "titre": "Business Model Canvas",
    "blocs": [
        (0, 0, 2, 4, 8, "Partenaires clés", "Avec qui ?", "Qui nous aide ? Qu'est-ce qu'on ne fait pas nous-mêmes ?", ROSE),
        (2, 0, 2, 2, 7, "Activités clés", "Quoi faire ?", "Ce qu'on doit faire tous les jours pour que ça marche.", ROSE),
        (2, 2, 2, 2, 6, "Ressources clés", "Avec quoi ?", "Compétences, outils, argent, réseau.", ROSE),
        (4, 0, 2, 4, 2, "Proposition de valeur", "Quoi et pourquoi ?", "Quel problème on règle ? Pourquoi nous plutôt qu'un autre ?", GRIS),
        (6, 0, 2, 2, 4, "Relation client", "Comment ?", "Comment on garde le contact avec le client ?", ORANGE),
        (6, 2, 2, 2, 3, "Canaux", "Où ?", "Où le client nous trouve, où on lui vend.", ORANGE),
        (8, 0, 2, 4, 1, "Segments clients", "Pour qui ?", "Les clients prioritaires, et qui paie vraiment.", ORANGE),
        (0, 4, 5, 2, 9, "Structure de coûts", "Combien ça coûte ?", "Coûts fixes, coûts variables, le plus gros poste.", VERT),
        (5, 4, 5, 2, 5, "Sources de revenus", "Combien ça rapporte ?", "Qui paie, combien, une fois ou chaque mois ?", VERT),
    ],
}

PERSONA = {
    "titre": "Persona",
    "blocs": [
        (0, 0, 3, 3, 1, "Qui est-ce ?", "Identité", "Prénom fictif, âge, métier, situation. BtoB : taille de la structure, poste.", BLEU),
        (3, 0, 4, 3, 2, "Ses objectifs", "Ce qu'il veut", "Ce qu'il cherche à obtenir dans son travail ou sa vie.", VERT),
        (7, 0, 3, 3, 3, "Ses frustrations", "Ce qui le bloque", "Ce qui lui fait perdre du temps ou de l'argent.", ROSE),
        (0, 3, 3, 3, 4, "Ses habitudes", "Comment il vit", "Outils utilisés, sites lus, où il s'informe.", ORANGE),
        (3, 3, 4, 3, 5, "Ce qu'il attend de nous", "Notre rôle", "Ce qu'on lui apporte concrètement.", GRIS),
        (7, 3, 3, 3, 6, "Sa phrase", "Citation", "Une phrase qu'il pourrait dire, entendue en entretien.", VIOLET),
    ],
}

OPPORTUNITE = {
    "titre": "Canvas d'opportunité",
    "blocs": [
        (0, 0, 4, 2, 1, "Le problème", "Quoi ?", "Le problème, dit en une ou deux phrases.", ROSE),
        (4, 0, 3, 2, 2, "Qui a ce problème ?", "Cible", "Les personnes ou entreprises touchées.", ORANGE),
        (7, 0, 3, 2, 3, "Comment ils font aujourd'hui", "Alternatives", "Les solutions actuelles et leurs limites.", GRIS),
        (0, 2, 4, 2, 4, "Notre solution", "L'idée", "Ce qu'on propose, simplement.", BLEU),
        (4, 2, 3, 2, 5, "Pourquoi maintenant ?", "Le moment", "Ce qui a changé : loi, technologie, usages.", VIOLET),
        (7, 2, 3, 2, 6, "Taille du marché", "Combien ?", "Ordre de grandeur, avec la source.", VERT),
        (0, 4, 5, 2, 7, "Risques", "Ce qui peut rater", "Ce qu'il faut vérifier en premier.", ROSE),
        (5, 4, 5, 2, 8, "Prochaines étapes", "À faire", "Les tests à mener cette semaine.", VERT),
    ],
}

CANEVAS = {"bmc": BMC, "persona": PERSONA, "opportunite": OPPORTUNITE}
