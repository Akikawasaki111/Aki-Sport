# Aki Sport

Persönliche Trainings-App: Pläne, Workouts mit automatischer Progression, Körperdaten und Fortschritts-Charts.
Stil: Schwarz/Weiß, technisch, roter Streifen als Signatur.

## Funktionen
- **Training**: Wochenleiste, Pläne mit Einheiten und festen Trainingstagen, „Nächste Ausführung“, Freies Training
- **Workout-Modus**: Sätze abhaken, Werte vom letzten Mal, Pausen-Timer (±15 s, Ton + Vibration), Display bleibt an
- **Auto-Progression**: alle Ziel-Wdh. geschafft → nächstes Mal +2,5 kg (einstellbar)
- **Fortschritt**: Körpergewicht, Schritte, Schlaf, Volumen, geschätztes 1RM pro Übung; Zeitraum wählbar; Chart antippbar
- **Tageswerte**: Gewicht, Schritte (mit Ziel), Schlafqualität, Schlafdauer, Notiz
- **Verlauf & PR's**, Backup (ZIP mit Fotos), Hell/Dunkel nach System
- **Übungsbibliothek**: 273 Übungen (de/en) mit Animation, Body-Map, Anleitung, Fehlern, Tipps, Atmung, Varianten; Suche (tippfehlertolerant) und Filter; eigene Übungen
- **Notizen & Fotos** zu jeder Übung: angepinnte Notiz im Training, Schnell- und Satz-Notizen, Galerie mit Zoom

## Struktur
- `src/app.html` – die App (HTML/CSS/JS, keine Abhängigkeiten)
- `src/anim.js` – Animations-Engine (Strichfigur, Kinematik, Templates)
- `src/model.js` – Datenmodell (Suche, Migration, Notizen, ZIP)
- `data/exercises/`, `data/animations/` – Übungen und Animationen pro Muskelgruppe
- `scripts/build.sh` – baut `data/bundle/` und `index.html` (installierbare PWA)
- `scripts/validate-exercises.js`, `tests/` – Validierung, Unit- und Browser-Tests
- `docs/` – Pläne und Anleitung zum Hinzufügen neuer Übungen
- `manifest.webmanifest`, `sw.js`, `icons/` – App-Icon und Offline-Betrieb

## Befehle
- `npm run build` – App bauen
- `npm run validate` – Übungsdaten prüfen
- `npm test` / `npm run test:e2e` – Tests (Browser-Tests brauchen Playwright mit Chromium)
- `npm run gallery` – lokaler Server; Animations-Galerie unter `/dev/gallery.html`

## Auf dem iPhone installieren
1. GitHub Pages aktivieren: Repo → Settings → Pages → Branch wählen → Ordner `/ (root)`
2. Die Pages-URL in Safari öffnen → Teilen → **Zum Home-Bildschirm**

Daten liegen lokal auf dem Gerät (localStorage). Regelmäßig unter **Mehr → Backup exportieren** sichern.
