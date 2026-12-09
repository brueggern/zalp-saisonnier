"""Bereitet docs/ für Zensical vor: Navigation und Startseite aus der Ordnerstruktur.

Aufruf im Projekt-Root:  python docs-site/build.py
Danach bauen:            zensical build -f docs-site/build/zensical.toml
Lokal anschauen:         zensical serve -f docs-site/build/zensical.toml

Kopiert docs/ nach docs-site/build/docs, erzeugt dort index.md (Übersicht aller Dokumente
und Einträge) und schreibt docs-site/build/zensical.toml mit der Navigation. Reihenfolge
nach Nummer im Namen (01_… bis 09_…), danach alles ohne Nummer (z. B. specs/).
"""

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path.cwd()
DOCS = ROOT / "docs"
HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"


def title_of(path: Path) -> str:
    """Erste Überschrift der Datei, sonst der Dateiname."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def label_of(folder: Path) -> str:
    """02_Randbedingungen -> Randbedingungen, specs -> Specs."""
    name = re.sub(r"^\d+_", "", folder.name).replace("_", " ")
    return name[:1].upper() + name[1:]


def sort_key(path: Path):
    numbered = re.match(r"^(\d+)_", path.name)
    return (0, int(numbered.group(1)), path.name) if numbered else (1, 0, path.name.lower())


def walk(folder: Path):
    """Liefert die Navigation eines Ordners als Liste von (Titel, Pfad oder Unterliste)."""
    items = []
    for path in sorted(folder.iterdir(), key=sort_key):
        if path.name.startswith((".", "_")):
            continue
        if path.is_dir():
            children = walk(path)
            if children:
                items.append((label_of(path), children))
        elif path.suffix == ".md" and path != DOCS / "index.md":
            items.append((title_of(path), path.relative_to(DOCS).as_posix()))
    return items


def toml_nav(items) -> str:
    def entry(title, target):
        value = json.dumps(target, ensure_ascii=False) if isinstance(target, str) else toml_nav(target)
        return "{ " + json.dumps(title, ensure_ascii=False) + " = " + value + " }"

    return "[" + ", ".join(entry(t, v) for t, v in items) + "]"


def index_page(site_name: str, items) -> str:
    """Inhaltsverzeichnis als verschachtelte Liste, in derselben Reihenfolge wie die Navigation."""

    def tree(entries, depth):
        for title, target in entries:
            indent = "    " * depth
            if isinstance(target, str):
                yield f"{indent}- [{title}]({target})"
            else:
                yield f"{indent}- **{title}**"
                yield from tree(target, depth + 1)

    return "\n".join([f"# {site_name}", "", *tree(items, 0), ""])


def main() -> int:
    if not DOCS.is_dir():
        print(f"Kein docs/ in {ROOT}", file=sys.stderr)
        return 1

    shutil.rmtree(BUILD, ignore_errors=True)
    shutil.copytree(DOCS, BUILD / "docs")

    config = (HERE / "zensical.toml").read_text(encoding="utf-8")
    match = re.search(r'^site_name\s*=\s*"(.*)"', config, re.MULTILINE)
    site_name = match.group(1) if match else "Dokumentation"

    items = walk(DOCS)
    if not (DOCS / "index.md").exists():
        (BUILD / "docs" / "index.md").write_text(index_page(site_name, items), encoding="utf-8")
    nav = [("Übersicht", "index.md")] + items

    config = config.replace("[project]\n", "[project]\nnav = " + toml_nav(nav) + "\n", 1)
    (BUILD / "zensical.toml").write_text(config, encoding="utf-8")
    print(f"Vorbereitet: {BUILD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
