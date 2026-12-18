"""Cartographie JSON et rapport Markdown de la lecture d'une constitution."""
import json


def ecrire_cartographie(articles, concepts, cooc, comparaison, chemin: str) -> None:
    donnees = {
        "articles": [{"titre": a["titre"], "mots": len(a["texte"].split())} for a in articles],
        "concepts": concepts,
        "cooccurrences": cooc,
        "comparaison_versions": comparaison,
    }
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)


def ecrire_rapport(articles, concepts, cooc, comparaison, chemin: str) -> None:
    lignes = [
        "# Lecture d'une constitution — cartographie des concepts",
        "",
        f"Le texte compte {len(articles)} articles. "
        "La lecture suit ses concepts récurrents, leurs voisinages, et les déplacements "
        "de vocabulaire entre ses deux versions.",
        "",
        "## Articles",
        "",
    ]
    lignes += [f"- **{a['titre']}** ({len(a['texte'].split())} mots)" for a in articles]
    lignes += ["", "## Concepts récurrents", "", "| Concept | Occurrences |", "|---|---|"]
    lignes += [f"| {c['terme']} | {c['occurrences']} |" for c in concepts]
    lignes += ["", "## Cooccurrences fortes (même article)", ""]
    lignes += [f"- {c['paire'][0]} × {c['paire'][1]} : {c['poids']}" for c in cooc] or ["- Aucune au seuil retenu."]
    lignes += ["", "## Déplacements entre les deux versions", ""]
    lignes.append("Termes apparus : " + (", ".join(comparaison["apparus"]) or "aucun"))
    lignes.append("")
    lignes.append("Termes disparus : " + (", ".join(comparaison["disparus"]) or "aucun"))
    lignes += ["", "| Terme | Avant | Après |", "|---|---|---|"]
    lignes += [f"| {d['terme']} | {d['avant']} | {d['apres']} |" for d in comparaison["deplacements"]]
    lignes += [
        "",
        "Lecture : un terme qui apparaît signale une préoccupation nouvelle du texte ; "
        "un terme qui disparaît signale un déplacement de son architecture. "
        "La cartographie rend ces mouvements lisibles pour qui gouverne le système que le texte constitue.",
        "",
        "Syntropie — agence de production et d'ingénierie culturelle, Paris.",
    ]
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("\n".join(lignes) + "\n")
