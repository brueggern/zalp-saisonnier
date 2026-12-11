# RB-005: Arbeitsname, Name und Gestaltung noch offen

- Kategorie: Organisatorisch
- Bezug: 07_Design.md

Name, Logo und Artwork stehen noch aus und werden von einem Grafiker festgelegt. Bis dahin heisst das Projekt überall **zalp-winterstellen** (geändert am 2026-12-11, vorher zalp-saisonnier). Der Name muss sich später einfach ändern lassen, daher wird noch nicht stark darauf eingegangen. Das Look & Feel orientiert sich an zalp.ch.

## Checkliste Namenswechsel

Ablauf für einen neuen Namen, z. B. `<neu>` (ergänzt am 2026-12-11):

1. Im Repo alle Vorkommen des alten Namens und der alten Subdomain ersetzen (`grep -rni <alt>`): Zielsetzung, RB-002, RB-005, Architektur, Recherchen, `docs/diagramme/kontext.puml`, `site_name` in `docs-site/zensical.toml`. In RB-002 und RB-005 den Wechsel mit Datum vermerken.
2. Das Kontextdiagramm neu erzeugen (`java -jar plantuml.jar -tsvg docs/diagramme/kontext.puml`, braucht Graphviz).
3. Den Branch mergen, erst danach das Repo auf GitHub umbenennen (Settings → Repository name). In lokalen Klonen die Remote-URL nachführen (`git remote set-url origin …`).
4. DNS für `<neu>.zalp.ch` und `docs.<neu>.zalp.ch` einrichten.
5. Die Actions-Variable `DOCS_HOST` auf `docs.<neu>.zalp.ch` setzen und den Workflow „Doku-Website ausrollen“ starten. Pfad (`~/apps/<repo>-docs`) und Traefik-Router ergeben sich aus dem Repo-Namen.
6. Auf dem VPS den alten Container stoppen und den Ordner löschen (`cd ~/apps/<alt>-docs && docker compose down`).
7. In den Claude-Umgebungen das umbenannte Repo auswählen.

## Offene Fragen
