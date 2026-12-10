# ADR-002: Hosting

- Status: Vorgeschlagen
- Datum: 2026-12-10

## Kontext

Das Hosting muss in der Schweiz sein (RB-003). Es soll kostengünstig sein: Der Verein zalp ist non-profit, will höchstens CHF 30 pro Monat ausgeben und keine grossen Tech-Konzerne unterstützen. Ein Dedicated Server ist zu teuer.

Erwartete Menge pro Tag (QZ-003):

- ca. 20 Inserate
- ca. 1000 Suchabfragen
- ca. 50 Bewerbungen bzw. Anfragen

Erfahrung mit zalp.ch (Laravel mit Statamic CMS): Das Webhosting Single von Cyon reichte nicht, mit dem Triple läuft es einigermassen ok.

Einordnung: 1000 Suchen pro Tag sind im Schnitt eine Anfrage alle 1–2 Minuten, auch mit Spitzen am Abend. Dass das Single-Paket für zalp.ch nicht reichte, lag eher an den Limits des Shared Hostings (CPU-Anteil, RAM, Prozesse) als an der Menge der Besucher. Statamic im Flat-File-Betrieb braucht viel davon, vor allem fürs Zwischenspeichern der Inhalte und für die Bildbearbeitung. Eine Laravel-App mit Datenbank und sauberem Caching ist bei dieser Menge deutlich genügsamer.

Zum Speicherplatz: Selbst bei 20 Inseraten pro Tag mit Bildern und 50 Bewerbungen mit PDF-Anhängen kommen pro Jahr grob 10–20 GB zusammen.

Einen VPS würde der Entwickler selbst betreuen.

## Entscheid

*Vorschlag, noch mit dem Verein abzuklären:* Infomaniak VPS Lite (CHF 18.00 pro Monat).

Weil der Entwickler den Server selbst betreut, ist der VPS Lite die beste Wahl. Damit die Nachteile tragbar bleiben, braucht es zwei Dinge:

- Tägliche, automatische Backups ausserhalb des Servers, und das Zurückspielen einmal ausprobiert.
- Das ganze Server-Setup liegt als Code im Repo (z. B. Provisionierungsskript oder Docker Compose), mit einer kurzen Anleitung. So kann jemand anderes den Server notfalls neu aufsetzen. Damit wird das Klumpenrisiko entschärft, das bei einem Verein am meisten Gewicht hat.

## Alternativen

Preise und Leistungen gemäss Angeboten der Anbieter, Stand 2026-12-10.

### Cyon Webhosting Triple

CHF 29.90 pro Monat, für anspruchsvolle Web-Applikationen: 1000 GB SSD-Webspace, 150 % Rechenleistung, 3 GB RAM.

Vorteile:

- Managed: Betriebssystem, PHP, Webserver und Sicherheitsupdates macht Cyon, betreut wird nur die App.
- Backups und DB-Snapshots sind dabei und lassen sich einfach zurückspielen.
- Persönlicher Support auf Deutsch, der Anbieter ist schon von zalp.ch bekannt.
- Fällt jemand aus, kann eine andere Person ohne Linux-Kenntnisse übernehmen.

Nachteile:

- Am wenigsten Leistung: 1,5 Kerne und 3 GB RAM auf einem geteilten Server, und das zum höchsten Preis der beiden Angebote, die ins Budget passen.
- Keine dauerhaft laufenden Prozesse: Queue-Worker, Redis oder ein Suchdienst wie Meilisearch gehen nicht oder nur eingeschränkt. Hintergrundjobs laufen nur per Cron mit Zeitlimit (RISK-001).
- Kein Einfluss auf PHP-Konfiguration, Limits und installierte Erweiterungen.
- Die Erfahrung mit zalp.ch zeigt, dass Shared Hosting bei Laravel an Grenzen stösst.
- Die 1000 GB bringen kaum etwas, der Bedarf liegt bei grob 10–20 GB pro Jahr.

### Infomaniak VPS Lite (Vorschlag)

CHF 18.00 pro Monat: 4 vCPU, 8 GB RAM, 160 GB Festplattenspeicher. Laut Infomaniak ohne Support.

Vorteile:

- Am meisten Leistung pro Franken: etwa 2,5-mal so viel RAM wie das Triple und deutlich mehr CPU, für knapp zwei Drittel des Preises.
- Volle Kontrolle: Queue-Worker mit Supervisor, Redis für Cache und Sessions, auf Wunsch Meilisearch für eine schnelle, fehlertolerante Suche (QZ-002, QZ-003). Damit entfällt RISK-001 weitgehend.
- Deployment per GitHub Actions über SSH ist einfach und ohne Einschränkungen (ADR-001).
- Reserve: Später könnte auch zalp.ch darauf laufen, dann würde das bestehende Triple wegfallen.
- Die 160 GB reichen für Jahre.

Nachteile:

- Ohne Snapshots und Backups: Datenbank und Uploads müssen selbst gesichert werden, idealerweise ausserhalb des Servers, z. B. bei Infomaniak Swiss Backup. Das kostet etwas extra.
- Laut Infomaniak gibt es keinen Support und keine garantierte Verfügbarkeit. Fällt der Server aus, ist der Entwickler allein.
- Updates, Firewall, Zertifikate und Monitoring liegen beim Entwickler, das kostet laufend etwas Zeit.
- Der Entwickler wird zum Klumpenrisiko: Wenn er ausfällt, kann im Verein niemand den Server betreuen.

### Infomaniak VPS Cloud

CHF 38.41 pro Monat: 4 vCPU, 12 GB RAM, 250 GB Speicherplatz, 1 Snapshot.

Vorteile:

- Am meisten Leistung, dazu Snapshots, eine Verfügbarkeitszusage und Support.
- Ein Snapshot vor jedem grösseren Update macht Fehler leicht rückgängig.

Nachteile:

- Über dem Budget von CHF 30, und für die erwartete Last klar überdimensioniert.
- Die Betreuung liegt trotzdem beim Entwickler, genau wie beim VPS Lite. Abgesehen vom Snapshot sind auch die Backups seine Sache.

### Weitere geprüfte Optionen

Preise aus einer Websuche vom 2026-12-10, nicht beim Anbieter nachgeprüft.

- **Managed Server:** zu teuer. Infomaniak Managed Cloud Server ab etwa CHF 38, Hostpoint Managed Flex Server S ab CHF 140 plus Einrichtungsgebühr, Cyon Managed Server ab etwa CHF 299.
- **cloudscale.ch:** mit etwa CHF 50 für 2 vCPU und 4 GB RAM zu teuer.
- **Hosttech vServer:** ab etwa CHF 12.90, keine Vorteile gegenüber Infomaniak.

## Konsequenzen

Gilt, falls der Vorschlag (Infomaniak VPS Lite) angenommen wird:

- RB-003 („gewöhnliches Webhosting“) muss angepasst werden, weil ein VPS kein gewöhnliches Webhosting ist.
- RISK-001 entfällt weitgehend: Hintergrundjobs, Queue-Worker und ein eigener Suchdienst sind möglich.
- Backups, Updates und Monitoring müssen eingerichtet und dokumentiert werden.
- Das Server-Setup kommt als Code ins Repo (RB-006), das Deployment läuft über GitHub Actions per SSH (ADR-001).
- Für den Mailversand wird in jedem Fall ein spezialisierter Dienst genommen (RISK-001). In zalp.ch sind Brevo und Mailgun bereits eingebunden.

## Offene Fragen

- Ist der Verein mit dem Infomaniak VPS Lite und der Betreuung durch den Entwickler einverstanden?
- Soll zalp.ch später ebenfalls auf den VPS umziehen?
- Wo und wie werden die Backups ausserhalb des Servers abgelegt, und was kostet das?
