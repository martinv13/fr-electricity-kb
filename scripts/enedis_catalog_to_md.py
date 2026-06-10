"""Convertit le catalogue JSON Enedis opendata en markdown structuré pour QMD."""

import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent.parent
SRC_JSON = ROOT / "sources/enedis-opendata/md/open-data-catalog.json"
OUT_MD = ROOT / "sources/enedis-opendata/md/open-data-catalog.md"


def extract(val: object) -> str:
    if isinstance(val, str):
        return val
    if isinstance(val, dict):
        return val.get("label", "") or val.get("title", "")
    return ""


def theme(title: str) -> str:
    t = title.lower()
    if "courbe de charge fictive" in t:
        return "Courbes de charge fictives expérimentales"
    if "point de charge" in t or "borne" in t:
        return "Mobilité électrique"
    if "production" in t or "injection" in t or "parc de production" in t or "installation" in t:
        return "Production et stockage"
    if "projet" in t or "développement" in t or "demande" in t:
        return "Projets de raccordement"
    if any(k in t for k in ("consommation", "soutirage", "thermosensibilité", "agrégat", "sobriété")):
        return "Consommation et soutirage"
    if "flexibilité" in t:
        return "Flexibilités de marché"
    if "autoconsommation" in t:
        return "Autoconsommation"
    if any(k in t for k in ("réseau", "ligne", "poteau", "poste")):
        return "Réseau de distribution"
    if any(k in t for k in ("profil", "coefficient", "gradient", "température", "pseudo-ray", "pertes")):
        return "Profils et données météo"
    if any(k in t for k in ("coupure", "continuité", "bilan", "indicateur")):
        return "Qualité et bilan"
    return "Autres"


THEME_ORDER = [
    "Consommation et soutirage",
    "Production et stockage",
    "Projets de raccordement",
    "Profils et données météo",
    "Flexibilités de marché",
    "Autoconsommation",
    "Mobilité électrique",
    "Réseau de distribution",
    "Qualité et bilan",
    "Courbes de charge fictives expérimentales",
    "Autres",
]


def main() -> None:
    with open(SRC_JSON) as f:
        data = json.load(f)

    results = data["results"]
    total = data["count"]

    by_theme: dict[str, list] = defaultdict(list)
    for r in results:
        by_theme[theme(r.get("title", ""))].append(r)

    lines: list[str] = [
        "---",
        "source_url: https://opendata.enedis.fr/pages/accueil/",
        f"scraped_date: {date.today()}",
        'notes: "Catalogue des jeux de données opendata Enedis — généré depuis l\'API catalog"',
        "---",
        "",
        "# Catalogue opendata Enedis",
        "",
        f"{total} jeux de données publiés sur [opendata.enedis.fr](https://opendata.enedis.fr).",
        "",
    ]

    for th in THEME_ORDER:
        group = by_theme.get(th, [])
        if not group:
            continue
        lines += [f"## {th}", ""]
        for r in sorted(group, key=lambda r: r.get("title", "").lower()):
            slug = r.get("slug", "")
            title = r.get("title", "")
            summary = (r.get("summary", "") or "").strip().replace("\n", " ")
            kw = [extract(k) for k in r.get("keywords", []) if extract(k)]
            updated = (r.get("dataUpdatedAt", "") or r.get("updatedAt", ""))[:10]
            url = f"https://opendata.enedis.fr/explore/dataset/{slug}/"
            lines.append(f"### {title}")
            if summary:
                lines += ["", summary[:400]]
            if kw:
                lines += ["", f"*Mots-clés : {', '.join(kw[:6])}*"]
            if updated:
                lines += ["", f"*Mise à jour : {updated} — [Accéder]({url})*"]
            lines.append("")

    OUT_MD.write_text("\n".join(lines))
    print(f"✓ {OUT_MD} — {total} datasets, {len(by_theme)} thèmes")


if __name__ == "__main__":
    main()
