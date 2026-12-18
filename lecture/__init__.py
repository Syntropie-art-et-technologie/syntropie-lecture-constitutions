"""Lecture des constitutions : analyse des textes normatifs des IA — Syntropie."""
from .analyse import decouper_articles, extraire_concepts, cooccurrences
from .comparaison import comparer_versions

__all__ = ["decouper_articles", "extraire_concepts", "cooccurrences", "comparer_versions"]
