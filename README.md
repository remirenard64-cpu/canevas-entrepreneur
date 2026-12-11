# canevas-entrepreneur

Petit script Python qui génère des canevas vierges en `.pptx` : Business Model Canvas, Persona et Canvas d'opportunité. On dépose le fichier dans Google Drive, on l'ouvre avec Google Slides et on remplit à plusieurs, chacun dans sa case.

![Business Model Canvas](apercu/bmc.png)

## Pourquoi

Avec mon équipe, on suit le programme Les Entrep' en Pays de la Loire. Chaque masterclass nous donne un canevas à remplir, souvent en PDF ou en image. Dans Slides, on finissait par taper au hasard par-dessus l'image, sans place pour écrire. J'ai donc refait les canevas avec de vraies zones de texte : une par case, et le texte rétrécit s'il dépasse.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
python generer.py                        # les trois canevas
python generer.py bmc                    # seulement le BMC
python generer.py --projet "Mon projet"  # ajoute le nom du projet au titre
```

Les fichiers arrivent dans `sortie/`. Dans Google Drive : clic droit, Ouvrir avec Google Slides, puis Fichier > Enregistrer au format Google Slides.

## Ajouter un canevas

Tout se passe dans `canevas/modeles.py`. Un canevas tient sur une grille de 10 colonnes et 6 lignes. Tu décris chaque case (position, taille, titre, question, couleur) et le script dessine le reste.

| Persona | Canvas d'opportunité |
|---|---|
| ![Persona](apercu/persona.png) | ![Canvas d'opportunité](apercu/opportunite.png) |

## À venir

- Export PDF direct pour imprimer les canevas en A3
- Un canevas SWOT et un Lean Canvas
- Remplir un canevas à partir d'un fichier texte, pour garder les versions dans Git

## Licence

MIT. Le Business Model Canvas vient d'Alexander Osterwalder (Strategyzer, CC BY-SA 3.0) ; les textes des cases sont reformulés.
