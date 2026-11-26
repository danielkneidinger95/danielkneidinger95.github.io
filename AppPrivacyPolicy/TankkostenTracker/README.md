# Datenschutzerklärung für „Tankkosten Tracker“

Diese Dateien sind für die Veröffentlichung über GitHub Pages vorbereitet:

- `index.html` – Datenschutzerklärung
- `style.css` – Gestaltung

## Wichtig: Text gilt für den beschriebenen Funktionsumfang

Die Erklärung beschreibt den aktuellen Funktionsumfang von Tankkosten Tracker. Die App:

- keinen Login und kein Benutzerkonto verwendet,
- keinen eigenen Server zur Speicherung von App-Daten verwendet,
- Fahrzeug- und Tankungsdaten (inklusive optionalem Kennzeichen) lokal auf dem Gerät in einer SQLite-Datenbank speichert,
- aus den Tankungsdaten Verbrauchs-, Kosten- und Kilometerkennzahlen berechnet,
- Tankstellen und optionale Notizen als Bestandteil einer Tankung speichern kann,
- Backups und CSV-Dateien nur auf Wunsch des Nutzers erstellt und an den Teilen-/Speicherdialog des Betriebssystems übergibt,
- vor jeder Wiederherstellung bis zu drei Sicherheitskopien des bisherigen Datenstands lokal aufbewahrt,
- keine Kamera-, Foto-, QR-Code- oder Standortfunktion verwendet,
- Google-AdMob-Werbebanner auf Android integriert,
- keine Cloud-Synchronisation verwendet,
- keine externen Karten- oder Navigationsdienste verwendet.

Die AdMob-Kennungen stehen in `Configuration/AdMobSettings.cs`: Debug-Builds verwenden Googles Test-Banner-ID, Release-Builds die eigenen AdMob-Kennungen der App. Anzeigen werden erst nach der Einwilligungsabfrage über das Google UMP SDK angefordert. Details stehen in [`../werbebanner-konzept.md`](../werbebanner-konzept.md). Vor jeder Veröffentlichung sind die Einwilligungs- und Datensicherheitsangaben mit dieser Datenschutzerklärung abzugleichen.

Zuletzt angepasst am 26. November 2026: Kennzeichen, Angabe „vollgetankt“, Backups, Sicherheitskopien und CSV-Dateien (Abschnitte 3.1, 3.4, 4 und 8) sowie die tatsächlich angeforderten Android-Berechtigungen (Abschnitt 5). Nach einer Änderung muss die veröffentlichte Fassung auf GitHub Pages aktualisiert werden.

## GitHub Pages

Die Datenschutzerklärung ist mit folgender URL erreichbar:

Die konkrete Veröffentlichungs-URL für Tankkosten Tracker wird nach der Einrichtung der GitHub-Pages-Seite ergänzt.
