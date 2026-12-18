"""Déplacements de vocabulaire entre deux versions d'un texte normatif."""
from collections import Counter

from .analyse import mots_signifiants


def frequences(texte: str) -> Counter:
    return Counter(mots_signifiants(texte))


def comparer_versions(texte_v1: str, texte_v2: str, top: int = 10) -> dict:
    """Termes apparus, termes disparus, et plus forts déplacements de fréquence."""
    f1, f2 = frequences(texte_v1), frequences(texte_v2)
    apparus = sorted(set(f2) - set(f1))
    disparus = sorted(set(f1) - set(f2))
    deltas = sorted(
        ({"terme": t, "avant": f1.get(t, 0), "apres": f2.get(t, 0), "delta": f2.get(t, 0) - f1.get(t, 0)}
         for t in set(f1) | set(f2)),
        key=lambda d: abs(d["delta"]), reverse=True,
    )[:top]
    return {"apparus": apparus, "disparus": disparus, "deplacements": deltas}
