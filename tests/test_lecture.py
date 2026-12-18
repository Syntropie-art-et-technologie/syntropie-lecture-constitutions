import json
import os
import tempfile
import unittest

from lecture.analyse import decouper_articles, extraire_concepts, cooccurrences
from lecture.comparaison import comparer_versions
from lecture.rapport import ecrire_cartographie

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lire(nom):
    with open(os.path.join(RACINE, "fixtures", nom), encoding="utf-8") as f:
        return f.read()


class TestSegmentation(unittest.TestCase):
    def test_six_articles_v1(self):
        self.assertEqual(len(decouper_articles(lire("charte_v1.txt"))), 6)

    def test_sept_articles_v2(self):
        articles = decouper_articles(lire("charte_v2.txt"))
        self.assertEqual(len(articles), 7)
        self.assertIn("Sobriété", articles[-1]["titre"])


class TestConcepts(unittest.TestCase):
    def test_concept_recurrent_present(self):
        articles = decouper_articles(lire("charte_v2.txt"))
        termes = [c["terme"] for c in extraire_concepts(articles)]
        self.assertIn("transparence", termes)
        self.assertIn("assistant", termes)

    def test_cooccurrences_structure(self):
        articles = decouper_articles(lire("charte_v2.txt"))
        concepts = extraire_concepts(articles)
        cooc = cooccurrences(articles, [c["terme"] for c in concepts], seuil=1)
        self.assertTrue(all(c["poids"] >= 1 for c in cooc))


class TestComparaison(unittest.TestCase):
    def test_termes_apparus_et_disparus(self):
        comparaison = comparer_versions(lire("charte_v1.txt"), lire("charte_v2.txt"))
        self.assertIn("traçabilité", comparaison["apparus"])
        self.assertIn("sobriété", comparaison["apparus"])
        self.assertIn("obéissance", comparaison["disparus"])


class TestCartographie(unittest.TestCase):
    def test_json_valide(self):
        articles = decouper_articles(lire("charte_v2.txt"))
        concepts = extraire_concepts(articles)
        comparaison = comparer_versions(lire("charte_v1.txt"), lire("charte_v2.txt"))
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "cartographie.json")
            ecrire_cartographie(articles, concepts, [], comparaison, chemin)
            with open(chemin, encoding="utf-8") as f:
                donnees = json.load(f)
        self.assertEqual(len(donnees["articles"]), 7)
        self.assertIn("concepts", donnees)


if __name__ == "__main__":
    unittest.main()
