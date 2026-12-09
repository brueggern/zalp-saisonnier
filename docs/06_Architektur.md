# Architektur

## Kontext

```mermaid
flowchart LR
  B[Betrieb / Arbeitgeber] --> S[zalp-saisonnier]
  P[Stellensuchende] --> S
  A[Admins Verein zalp] --> S
  S -- Benachrichtigungen, Nachrichten --> M[E-Mail]
  S -. Weiterleitung, FA-005 .-> X[Externe Bewerbungsportale]
  Z[zalp.ch] ~~~ S
```

- **Betriebe / Arbeitgeber** schreiben Stellen aus (FA-001) und kommunizieren mit Interessenten (FA-009).
- **Stellensuchende** suchen Stellen (FA-002), schreiben sich selbst aus (FA-003) und bewerben sich (FA-004).
- **Admins** des Vereins zalp administrieren Inserate, Konten und übrige Daten über die Admin-Oberfläche (FA-018).
- **E-Mail:** Opt-in (FA-008), Nachrichten (FA-009) und Suchabos (FA-014). Nachrichten werden zusätzlich in der Datenbank gespeichert (QZ-005).
- **Externe Bewerbungsportale:** allenfalls Weiterleitung aus einem Inserat (FA-005, noch offen).
- **zalp.ch:** vermittelt Sommerstellen, ist eigenständig und nicht Teil dieses Projekts (RB-002).

## Bausteinsicht

```mermaid
flowchart LR
  W[Stellenportal] --> D[(Gemeinsame Daten)]
  AO[Admin-Oberfläche] --> D
```

- **Stellenportal:** öffentliche Website für Betriebe und Stellensuchende.
- **Admin-Oberfläche** (FA-018): für die Admins des Vereins zalp, mit 2FA als Standard (FA-007).

Stellenportal und Admin-Oberfläche können fachlich und technisch getrennt sein. Gemeinsam ist nur die Datenstruktur.

## Datenmodell

Noch offen.

## Deployment

Die Plattform läuft unter einer eigenen Subdomain, z. B. `saisonnier.zalp.ch` (RB-002), auf einem gewöhnlichen Webhosting in der Schweiz, derzeit Cyon (RB-003).

## Offene Fragen

- Werden Stellenportal und Admin-Oberfläche tatsächlich getrennt, und läuft die Admin-Oberfläche unter einer eigenen Adresse?

- Gibt es eine Verbindung zu zalp.ch (z. B. gemeinsame Konten, Verlinkung), oder ist die Plattform ganz unabhängig?
