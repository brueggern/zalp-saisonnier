# Architektur

## Kontextabgrenzung

![Fachlicher Kontext](diagramme/kontext.svg)

Quelle: [diagramme/kontext.puml](diagramme/kontext.puml) (PlantUML)

- **Betriebe / Arbeitgeber** schreiben Stellen aus (FA-001) und kommunizieren mit Interessenten (FA-009).
- **Stellensuchende** suchen Stellen (FA-002), schreiben sich selbst aus (FA-003) und bewerben sich (FA-004).
- **Admins** des Vereins zalp administrieren Inserate, Konten und übrige Daten über die Admin-Oberfläche (FA-018).
- **Mailprovider:** Opt-in (FA-008), Nachrichten (FA-009) und Suchabos (FA-014). Nachrichten werden zusätzlich in der Datenbank gespeichert (QZ-005).
- **Externes Bewerbungsportal:** allenfalls Weiterleitung aus einem Inserat (FA-005).
- **zalp.ch:** vermittelt Sommerstellen, ist eigenständig und nicht Teil dieses Projekts (RB-002).

## Datenmodell

Noch offen.

## Deployment

Die Plattform läuft unter einer eigenen Subdomain, derzeit `winterstellen.zalp.ch` (RB-002), auf einem gewöhnlichen Webhosting in der Schweiz, derzeit Cyon (RB-003). Vorgeschlagen ist stattdessen ein selbst betreuter VPS bei Infomaniak, das wird mit dem Verein abgeklärt (ADR-002).

Der Quellcode liegt auf GitHub (RB-006). Build und Deployment laufen über GitHub Actions (ADR-001).

## Offene Fragen

- Werden Stellenportal und Admin-Oberfläche tatsächlich getrennt, und läuft die Admin-Oberfläche unter einer eigenen Adresse?
- Gibt es eine Verbindung zu zalp.ch (z. B. gemeinsame Konten, Verlinkung), oder ist die Plattform ganz unabhängig?
