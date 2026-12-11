"""Génère des canevas vierges (.pptx) qu'on peut remplir à plusieurs dans Google Slides.

Usage :
    python generer.py                 # tous les canevas
    python generer.py bmc persona     # seulement ceux-là
    python generer.py --projet "Nom"  # met le nom du projet dans le titre
"""

import argparse
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.util import Inches, Pt

from canevas.modeles import CANEVAS

LARGEUR, HAUTEUR = 13.333, 7.5
MARGE, HAUT = 0.3, 0.65
COLS, LIGNES = 10, 6
TEXTE_GRIS = RGBColor(0x9A, 0x9A, 0x9A)
INDICE = RGBColor(0xC8, 0xC8, 0xC8)


def zone(slide, x, y, w, h, texte, taille, couleur, gras=False, italique=False):
    boite = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    cadre = boite.text_frame
    cadre.word_wrap = True
    cadre.margin_left = cadre.margin_right = Inches(0.06)
    cadre.margin_top = cadre.margin_bottom = Inches(0.02)
    run = cadre.paragraphs[0].add_run()
    run.text = texte
    run.font.size = Pt(taille)
    run.font.color.rgb = couleur
    run.font.bold = gras
    run.font.italic = italique
    run.font.name = "Arial"
    return boite


def bloc(slide, col, lig, larg, haut, num, titre, sous_titre, question, couleur):
    cw = (LARGEUR - 2 * MARGE) / COLS
    lh = (HAUTEUR - HAUT - MARGE) / LIGNES
    x, y, w, h = MARGE + col * cw, HAUT + lig * lh, larg * cw, haut * lh
    c = RGBColor.from_string(couleur)

    cadre = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    cadre.fill.background()
    cadre.line.color.rgb = c
    cadre.line.width = Pt(2)

    zone(slide, x + 0.05, y + 0.04, w - 0.1, 0.3, f"{num}  {titre.upper()}", 12 if len(titre) * 0.13 < larg * cw - 0.3 else 10, c, gras=True)
    zone(slide, x + 0.05, y + 0.30, w - 0.1, 0.22, sous_titre, 8, c, italique=True)
    zone(slide, x + 0.05, y + 0.50, w - 0.1, 0.4, question, 7, TEXTE_GRIS, italique=True)

    # La zone de réponse : le texte rétrécit s'il déborde.
    reponse = zone(slide, x + 0.05, y + 0.9, w - 0.1, h - 0.95, "Écrire ici…", 11, INDICE)
    reponse.text_frame.vertical_anchor = MSO_ANCHOR.TOP
    reponse.text_frame.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
    reponse.name = f"Réponse {num} - {titre}"


def generer(cle, projet, dossier):
    modele = CANEVAS[cle]
    pres = Presentation()
    pres.slide_width, pres.slide_height = Inches(LARGEUR), Inches(HAUTEUR)
    slide = pres.slides.add_slide(pres.slide_layouts[6])

    titre = modele["titre"] + (f" - {projet}" if projet else "")
    zone(slide, MARGE, 0.12, 10, 0.4, titre.upper(), 18, RGBColor.from_string("2B2B2B"), gras=True)
    for b in modele["blocs"]:
        bloc(slide, *b)

    chemin = dossier / f"{cle}.pptx"
    pres.save(chemin)
    return chemin


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("canevas", nargs="*", help=f"canevas à générer parmi {', '.join(CANEVAS)} (défaut : tous)")
    parser.add_argument("--projet", default="", help="nom du projet affiché dans le titre")
    parser.add_argument("--sortie", default="sortie", help="dossier de sortie")
    args = parser.parse_args()

    inconnus = set(args.canevas) - set(CANEVAS)
    if inconnus:
        parser.error(f"canevas inconnu : {', '.join(sorted(inconnus))}")

    dossier = Path(args.sortie)
    dossier.mkdir(exist_ok=True)
    for cle in args.canevas or CANEVAS:
        print(generer(cle, args.projet, dossier))


if __name__ == "__main__":
    main()
