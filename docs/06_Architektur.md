# Architektur

## Kontextabgrenzung

Fachlicher Kontext: das System als Blackbox mit seinen Akteuren und Fremdsystemen. Die Beschriftung der Linien nennt, was ausgetauscht wird.

![Fachlicher Kontext](diagramme/kontext.svg)

Quelle: [diagramme/kontext.puml](diagramme/kontext.puml) (PlantUML)

| Kommunikationspartner | Eingabe an das System | Ausgabe vom System |
|---|---|---|
| Betrieb | Inserate, Nachrichten | Bewerbungen, Nachrichten |
| Stellensuchende | Suchanfragen, eigene Inserate, Bewerbungen, Nachrichten | Inserate, Suchergebnisse, Nachrichten |
| Admin (Verein zalp) | Prüfentscheide, Verwaltung von Inseraten und Konten | Zu prüfende Inserate, Meldungen |
| Mailprovider | – | E-Mails (Opt-in, Benachrichtigungen, Suchabos) |
| Externes Bewerbungsportal | – | Weiterleitung der Stellensuchenden per Link aus dem Inserat |
| zalp.ch | – | – (eigenständig, keine Schnittstelle) |

## Datenmodell

Noch offen.

## Deployment

Die Plattform läuft unter einer eigenen Subdomain, z. B. `saisonnier.zalp.ch` (RB-002), auf einem gewöhnlichen Webhosting in der Schweiz, derzeit Cyon (RB-003).

Der Quellcode liegt auf GitHub (RB-006). Build und Deployment laufen über GitHub Actions (ADR-001).

## Offene Fragen

- Werden Stellenportal und Admin-Oberfläche tatsächlich getrennt, und läuft die Admin-Oberfläche unter einer eigenen Adresse?
- Gibt es eine Verbindung zu zalp.ch (z. B. gemeinsame Konten, Verlinkung), oder ist die Plattform ganz unabhängig?
