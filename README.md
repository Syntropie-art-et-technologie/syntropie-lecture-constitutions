# Lecture des constitutions — analyser les textes normatifs des IA

Un outil de Syntropie pour lire les constitutions et les chartes des systèmes d'intelligence artificielle comme des textes : segmentation en articles, concepts récurrents, cooccurrences, et déplacements de vocabulaire entre deux versions.

## Français

### Ce que fait l'outil

- **Segmente** un texte normatif en articles, à partir de ses en-têtes.
- **Extrait** les concepts récurrents (fréquences, bibliothèque standard uniquement) et leurs **cooccurrences** à l'intérieur d'un même article — la carte des voisinages du texte.
- **Compare** deux versions : termes apparus, termes disparus, plus forts déplacements de fréquence. Un terme qui apparaît signale une préoccupation nouvelle ; un terme qui disparaît signale un déplacement d'architecture.
- **Restitue** une cartographie JSON exploitable par d'autres outils et un rapport Markdown lisible par les humains.

Les deux textes d'exemple de `fixtures/` sont des chartes génériques écrites pour ce dépôt ; l'outil lit ensuite n'importe quel texte normatif fourni en entrée.

### Démarrage

```bash
python -m lecture.cli --sortie sorties/demo
python -m lecture.cli --v1 mon_texte_v1.txt --v2 mon_texte_v2.txt --sortie sorties/lecture
python -m unittest discover -s tests -v
```

Aucune dépendance externe : bibliothèque standard uniquement.

### Qui porte ce dépôt

- **Brendon Silva**, data scientist senior et chercheur en science politique associé de Syntropie (Rio de Janeiro) : sa dissertation de master à l'Universidade Federal Fluminense travaille par histoire des concepts — suivre un vocabulaire, ses condensations et ses déplacements. Ce dépôt outille ce geste pour les textes des machines.
- **Jackson Cardoso Leite**, fondateur de Syntropie (Paris) : avec Brendon, il mène un projet de recherche sur la Constitution de Claude et les textes normatifs des modèles de langage — leurs architectures de médiations et leurs effets sur la formation des opinions.
- **Syntropie**, agence de production et d'ingénierie culturelle, Paris : ce dépôt fonde son offre d'audit éthique et conceptuel des systèmes d'IA déployés par les institutions.

### Usage

Une institution qui déploie un assistant IA face à ses publics gouverne mieux ce qu'elle peut lire : la charte du système, ses versions successives, les concepts qui montent et ceux qui s'effacent. La cartographie produite ici sert les audits, les formations des équipes et les révisions de chartes internes.

### Compétences mobilisées

Chaque module de ce dépôt prolonge une pratique documentée de Brendon Silva — histoire des concepts de son master en science politique à l'UFF, gestion des versions de modèles avec MLflow chez Avvale / Supergasbras, communication des résultats au Centro de Operações Rio et à UNIFEL / SalvadorTech. Le détail, module par module : voir `COMPETENCES-BRENDON.md`.

## English

### What the tool does

- **Segments** a normative text into articles, from its headings.
- **Extracts** recurring concepts (frequencies, standard library only) and their **co-occurrences** within a single article — the map of the text's neighbourhoods.
- **Compares** two versions: terms that appeared, terms that disappeared, strongest frequency shifts. A term that appears signals a new concern; a term that disappears signals an architectural shift.
- **Outputs** a JSON cartography usable by other tools and a Markdown report readable by humans.

The two sample texts in `fixtures/` are generic charters written for this repository; the tool then reads any normative text provided as input.

### Quick start

```bash
python -m lecture.cli --sortie sorties/demo
python -m unittest discover -s tests -v
```

### Who carries this repository

- **Brendon Silva**, senior data scientist and political science researcher associated with Syntropie (Rio de Janeiro): his master's dissertation at Universidade Federal Fluminense works through conceptual history — following a vocabulary, its condensations and its shifts. This repository tools that gesture for the texts of machines.
- **Jackson Cardoso Leite**, founder of Syntropie (Paris): with Brendon, he leads a research project on Claude's Constitution and the normative texts of language models — their mediation architectures and their effects on the formation of opinions.
- **Syntropie**, cultural production and engineering agency, Paris: this repository grounds its ethical and conceptual audit offer for AI systems deployed by institutions.

Licence MIT — voir `LICENSE`. Contributions : voir `CONTRIBUTING.md`. Tâches pour les IA : voir `TACHES-IA.md`.
