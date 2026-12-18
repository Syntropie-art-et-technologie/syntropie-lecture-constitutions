"""Segmentation en articles, extraction de concepts et cooccurrences.

La méthode croise un traitement de texte sobre (fréquences, cooccurrences
intra-article) et le geste de l'histoire des concepts : suivre le vocabulaire
d'un texte normatif, ses récurrences et ses déplacements d'une version à
l'autre.
"""
import re
from collections import Counter

MOTIF_ARTICLE = re.compile(r"^Article\s+\d+\s*[—-]\s*(.+)$")
MOTIF_MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç-]+")

MOTS_VIDES = set("""
le la les de des du un une et en à au aux pour par sur avec dans que qui est sont
être ont ce cette ces il ils elle nous vous leur leurs plus ne pas se sa son ses
the a an and of to in is are for with on by that this it as be or an
""".split())


def decouper_articles(texte: str) -> list:
    """Découpe un texte normatif en articles [{titre, texte}]."""
    articles, courant = [], None
    for ligne in texte.splitlines():
        m = MOTIF_ARTICLE.match(ligne.strip())
        if m:
            if courant:
                articles.append(courant)
            courant = {"titre": m.group(1).strip(), "texte": ""}
        elif courant is not None:
            courant["texte"] += ligne + "\n"
    if courant:
        articles.append(courant)
    for article in articles:
        article["texte"] = article["texte"].strip()
    return articles


def mots_signifiants(texte: str) -> list:
    return [m for m in MOTIF_MOT.findall(texte.lower()) if len(m) >= 4 and m not in MOTS_VIDES]


def extraire_concepts(articles: list, top: int = 30) -> list:
    """Concepts récurrents : [{terme, occurrences}] triés par fréquence."""
    compteur = Counter()
    for article in articles:
        compteur.update(mots_signifiants(article["titre"] + " " + article["texte"]))
    return [{"terme": t, "occurrences": n} for t, n in compteur.most_common(top)]


def cooccurrences(articles: list, termes: list, seuil: int = 2) -> list:
    """Paires de concepts présents ensemble dans un même article."""
    compteur = Counter()
    ensemble = set(termes)
    for article in articles:
        presents = sorted(set(mots_signifiants(article["texte"])) & ensemble)
        for i, a in enumerate(presents):
            for b in presents[i + 1:]:
                compteur[(a, b)] += 1
    return [{"paire": [a, b], "poids": n} for (a, b), n in compteur.most_common() if n >= seuil]
