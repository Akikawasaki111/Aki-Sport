# Aki Sport

Persönliche Trainings-App: Pläne, Workouts mit automatischer Progression, Körperdaten und Fortschritts-Charts.
Stil: Schwarz/Weiß, technisch, roter Streifen als Signatur.

## Funktionen
- **Training**: Wochenleiste, Pläne mit Einheiten und festen Trainingstagen, „Nächste Ausführung“, Freies Training
- **Workout-Modus**: Sätze abhaken, Werte vom letzten Mal, Pausen-Timer (±15 s, Ton + Vibration), Display bleibt an
- **Auto-Progression**: alle Ziel-Wdh. geschafft → nächstes Mal +2,5 kg (einstellbar)
- **Fortschritt**: Körpergewicht, Schritte, Schlaf, Volumen, geschätztes 1RM pro Übung; Zeitraum wählbar; Chart antippbar
- **Tageswerte**: Gewicht, Schritte (mit Ziel), Schlafqualität, Schlafdauer, Notiz
- **Verlauf & Bestleistungen**, Backup Export/Import, Hell/Dunkel

## Struktur
- `src/app.html` – die eigentliche App (HTML/CSS/JS, keine Abhängigkeiten)
- `scripts/build.sh` – erzeugt `index.html` (installierbare PWA)
- `manifest.webmanifest`, `sw.js`, `icons/` – App-Icon und Offline-Betrieb

## Auf dem iPhone installieren
1. GitHub Pages aktivieren: Repo → Settings → Pages → Branch wählen → Ordner `/ (root)`
2. Die Pages-URL in Safari öffnen → Teilen → **Zum Home-Bildschirm**

Daten liegen lokal auf dem Gerät (localStorage). Regelmäßig unter **Mehr → Backup exportieren** sichern.
