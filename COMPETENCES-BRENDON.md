# Compétences de Brendon Silva mobilisées dans ce dépôt

Ce dépôt réunit les deux formations de **Brendon Silva** : data scientist senior en production, et chercheur en science politique formé à l'histoire des concepts — master en science politique à l'Universidade Federal Fluminense (UFF, 2026), licence en sciences sociales (UFF, 2022), génie logiciel pour la science des données à la PUC-Rio (2022). Sa dissertation de master travaille par histoire des concepts : suivre un vocabulaire, ses condensations et ses déplacements d'une époque à l'autre. Chaque module ci-dessous prolonge l'une de ces pratiques documentées.

| Module | Ce qu'il fait ici | Expérience prouvée de Brendon |
|---|---|---|
| `lecture/analyse.py` | Segmente un texte normatif en articles, extrait les concepts récurrents et leurs cooccurrences intra-article | La méthode d'**histoire des concepts** de sa recherche en science politique à l'UFF : un concept se lit dans ses récurrences et ses voisinages. Côté data : traitement et structuration de données textuelles dans ses pipelines Python, de la préparation à l'exploitation |
| `lecture/comparaison.py` | Compare deux versions d'un texte : termes apparus, termes disparus, plus forts déplacements de fréquence | Le geste central de l'histoire des concepts — suivre les déplacements de vocabulaire entre versions — doublé de sa pratique d'**évaluation des modèles** : chez **Avvale / Supergasbras** (août 2025 – mars 2026), pipelines d'entraînement, de validation et de gestion avec MLflow qui comparent les versions d'un modèle et gardent la trace de chaque expérimentation |
| `lecture/rapport.py` | Cartographie JSON exploitable par d'autres outils et rapport Markdown lisible par les humains | **Centro de Operações Rio** (juillet 2022 – août 2025) : tableaux de bord et communication d'informations exploitables à la direction. **UNIFEL / SalvadorTech** (août 2024 – août 2025) : formation de publics non techniques à la visualisation et à la communication des résultats |
| `lecture/cli.py` et `fixtures/` | Chaîne complète en une commande, sur deux chartes d'exemple incluses | Pipelines construits, déployés et maintenus en production à chaque poste de son parcours — **Centro de Operações Rio**, **Supergasbras**, **Instituto Atlântico** (depuis mars 2026) — avec le cycle de vie complet : préparation, validation, déploiement, suivi |

## La compétence centrale

Lire un système par ses textes et par ses versions. Brendon suit les modèles de machine learning dans le temps avec MLflow et suit les concepts politiques dans le temps avec l'histoire des concepts ; ce dépôt applique le même double geste aux constitutions et chartes des systèmes d'IA : ce qu'un texte fait apparaître, ce qu'il fait disparaître, et ce que ces déplacements annoncent.
