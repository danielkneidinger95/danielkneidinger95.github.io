# Datenschutzerklärung für „WoIstDas“

Diese Dateien sind für die Veröffentlichung über GitHub Pages vorbereitet:

- `index.html` – Datenschutzerklärung
- `style.css` – Gestaltung (Farben passend zur App)

## Wichtig: Text gilt für den beschriebenen Funktionsumfang

Die Erklärung geht davon aus, dass die App:

- keinen Login und kein Benutzerkonto verwendet,
- keinen eigenen Server zur Speicherung von App-Daten verwendet,
- Gegenstände, Container, Kategorien, Notizen und Standorte lokal auf dem Gerät speichert (SQLite),
- Fotos nur auf ausdrücklichen Wunsch aus der Fotobibliothek auswählt oder mit der Kamera aufnimmt und lokal speichert,
- QR-Codes für Container und Standorte lokal erzeugt und scannt,
- QR-Codes nur auf Wunsch des Nutzers als PNG mit Beschriftung (z. B. „Container Schublade 1“) über die Teilen-Funktion des Systems an eine vom Nutzer gewählte App übergibt,
- in der Android-Version einen Werbebanner von **Google AdMob** zeigt, inklusive Einwilligungsabfrage über die User Messaging Platform (UMP) und der Berechtigung `com.google.android.gms.permission.AD_ID`,
- Internetzugriff nur für Werbung und Einwilligungsabfrage benötigt,
- die Android-Systemsicherung zulässt (`android:allowBackup="true"`),
- kein Analytics, kein Tracking und kein Crash-Reporting eines eigenen Dienstes integriert,
- keine AdMob-Mediation und keine weiteren Werbenetzwerke verwendet,
- keine Cloud-Synchronisation verwendet,
- keinen Standortzugriff und keine externen Karten- oder Navigationsdienste verwendet.

Die Datenschutzerklärung muss entsprechend erweitert werden, sobald ein weiterer externer Dienst eingebaut wird. Beispiele:
- Firebase, Google Analytics for Firebase, Crashlytics oder Sentry
- AdMob-Mediation oder weitere Werbenetzwerke
- In-App-Käufe
- ein eigenes Backend oder Cloud-Synchronisation
- ein externer Foto- oder QR-Code-Dienst

Bei jeder Änderung auch die Angaben in der Play Console prüfen: „Datensicherheit“, „Werbe-ID“ und „Enthält Werbung“ müssen zur Erklärung passen.

## GitHub Pages

Die Datenschutzerklärung ist mit folgender URL erreichbar:

https://danielkneidinger95.github.io/AppPrivacyPolicy/WoIstDas/

Veröffentlicht wird sie über das Repository `AppPrivacyPolicy`. Nach Änderungen müssen `index.html` und `style.css` dorthin in den Ordner `WoIstDas` kopiert werden.
