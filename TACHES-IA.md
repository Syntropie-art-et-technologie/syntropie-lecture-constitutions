# Tâches pour les intelligences artificielles

Chaque tâche est autonome : elle se réalise dans ce dépôt, sans contexte extérieur, avec la bibliothèque standard uniquement. Un changement livré garde les tests verts (`python -m unittest discover -s tests -v`) et coche la case de la tâche.

- [ ] **T1 — Segmentation Markdown.** Accepter aussi les en-têtes Markdown (`## Titre`) comme frontières d'articles, en gardant le format `Article N — Titre`. Critère : une fixture Markdown d'exemple, un test qui vérifie le même nombre d'articles dans les deux formats.
- [ ] **T2 — N-grammes.** Extraire les expressions de deux mots récurrentes (par exemple « rendre compte ») en plus des concepts simples, dans une section séparée de la cartographie. Critère : la cartographie JSON contient la section, un test vérifie une expression connue de la fixture v2.
- [ ] **T3 — Graphe des cooccurrences.** Exporter les cooccurrences au format DOT (Graphviz) dans un fichier `graphe.dot`. Critère : la CLI écrit le fichier, un test vérifie qu'il contient chaque arête de poids maximal.
- [ ] **T4 — Lecture multilingue.** Ajouter les mots vides anglais déjà amorcés et un jeu de mots vides portugais, avec détection simple de la langue par proportion de mots vides. Critère : une fixture portugaise courte écrite pour le test, le test vérifie la langue détectée et trois concepts attendus.
- [ ] **T5 — Historique de versions.** Accepter un dossier de versions (`--versions DOSSIER`) et produire un tableau des déplacements terme à terme à travers toutes les versions triées par nom. Critère : le rapport contient le tableau, un test le vérifie sur les deux fixtures actuelles copiées dans un dossier temporaire.
