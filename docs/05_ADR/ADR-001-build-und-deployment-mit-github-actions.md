# ADR-001: Build und Deployment mit GitHub Actions

- Status: Akzeptiert
- Datum: 2026-12-10

## Kontext

Das Repository liegt auf GitHub (RB-006). Die Plattform läuft auf einem gewöhnlichen Webhosting in der Schweiz, derzeit Cyon (RB-003).

## Entscheid

Build und Deployment laufen über GitHub Actions.

## Alternativen

- Manuelles Hochladen auf das Webhosting: fehleranfällig und nicht nachvollziehbar.
- Separater CI-Dienst: zusätzliches Werkzeug ohne Vorteil, da GitHub ohnehin gesetzt ist.

## Konsequenzen

- Build und Deployment sind im Repository versioniert und nachvollziehbar.
- Die Zugangsdaten zum Webhosting werden als Secrets in GitHub hinterlegt.
- Offen ist, wie GitHub Actions auf Cyon ausrollt (z. B. per SSH/SFTP); das hängt vom Cyon-Angebot ab (RB-003).
