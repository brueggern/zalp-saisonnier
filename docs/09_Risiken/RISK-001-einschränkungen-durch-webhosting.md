# RISK-001: Einschränkungen durch gewöhnliches Webhosting

Ein gewöhnliches Webhosting wie Cyon (RB-003) schränkt die technischen Möglichkeiten ein. Betroffen sind vor allem:

- **Hintergrundjobs:** Suchabos (FA-014), E-Mail-Versand und Spam-Filter (FA-015) brauchen regelmässig laufende Aufgaben. Auf einem Shared Hosting sind meist nur Cronjobs mit Laufzeitlimits möglich.
- **Suchperformance:** Eigene Suchdienste lassen sich oft nicht betreiben. Die Suche muss mit der Datenbank des Hostings performant bleiben (QZ-003).
- **Mailversand:** Mails vom Webhosting landen eher im Spam, was die zuverlässige Kommunikation gefährdet (QZ-005, FA-008, FA-009).

Wahrscheinlichkeit: mittel. Auswirkung: mittel bis hoch, weil Qualitätsziele betroffen sind.

Massnahmen: Das genaue Cyon-Angebot klären (RB-003) und die Architektur von Anfang an darauf ausrichten. Für den Mailversand allenfalls einen spezialisierten Dienst prüfen.

Mit einem selbst betreuten VPS statt Webhosting würde das Risiko weitgehend entfallen. Das wird mit dem Verein abgeklärt (ADR-002). (ergänzt am 2026-12-10)
