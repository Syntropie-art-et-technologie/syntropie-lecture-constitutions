"""CLI : lit deux versions d'un texte normatif, écrit cartographie et rapport.

Usage : python -m lecture.cli --sortie sorties/demo
(les textes d'exemple inclus dans fixtures/ servent par défaut)
"""
import argparse
import os

from .analyse import decouper_articles, extraire_concepts, cooccurrences
from .comparaison import comparer_versions
from .rapport import ecrire_cartographie, ecrire_rapport

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)


def lire(chemin: str) -> str:
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyse des textes normatifs des IA")
    parser.add_argument("--v1", default=os.path.join(RACINE, "fixtures", "charte_v1.txt"))
    parser.add_argument("--v2", default=os.path.join(RACINE, "fixtures", "charte_v2.txt"))
    parser.add_argument("--sortie", default="sorties/demo", help="Dossier de sortie")
    args = parser.parse_args()

    os.makedirs(args.sortie, exist_ok=True)
    texte_v1, texte_v2 = lire(args.v1), lire(args.v2)
    articles = decouper_articles(texte_v2)
    concepts = extraire_concepts(articles)
    cooc = cooccurrences(articles, [c["terme"] for c in concepts])
    comparaison = comparer_versions(texte_v1, texte_v2)

    ecrire_cartographie(articles, concepts, cooc, comparaison, os.path.join(args.sortie, "cartographie.json"))
    ecrire_rapport(articles, concepts, cooc, comparaison, os.path.join(args.sortie, "rapport.md"))

    print(f"Articles : {len(articles)} — Concepts suivis : {len(concepts)}")
    print(f"Termes apparus dans la v2 : {', '.join(comparaison['apparus']) or 'aucun'}")
    print(f"Cartographie et rapport écrits dans {args.sortie}/")


if __name__ == "__main__":
    main()
