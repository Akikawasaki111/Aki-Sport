# Notizen und Fotos zu Übungen

## Ausgangslage (Phase 0)

- **Stack:** Vanilla-JS-PWA (`src/app.html`), Navigation über eigenen Tab-Zustand, Modale und Sheets im `#layer`.
- **State:** ein globales Objekt `S` als JSON in `localStorage` (`akisport.v1`).
- **Datei-/Bild-Handling:** vorher keines, keine Kamera- oder Foto-Berechtigungen.

## Was gebaut wurde

### Datenmodell (`src/model.js`)

- `S.notes: ExerciseNote[]` und `S.media: ExerciseMedia[]` mit genau den Feldern aus dem Auftrag. `remoteUrl` entfällt, weil es keinen Backend-Sync gibt.
- `exerciseId` ist Pflicht. Für Übungen ohne Bibliotheks-ID wird `name:<Name>` verwendet.
- Fotos liegen als Blobs in **IndexedDB** (`akisport-files`, Store `files`). `localPath` und `thumbnailPath` sind relative Schlüssel (`media/<id>.jpg`, `media/<id>_thumb.jpg`), keine absoluten Pfade.
- Migration `v2 → v3` legt `notes` und `media` an, bestehende Daten bleiben unverändert.
- Löschen ist kaskadierend: `deleteNote` entfernt die Media-Einträge und liefert die Dateipfade zum Löschen. `deleteExerciseData` macht dasselbe für eine eigene Übung (die App warnt vorher mit der Anzahl der Notizen und Fotos).
- Pro Übung ist höchstens eine Notiz angepinnt, pro Notiz sind höchstens 10 Fotos erlaubt.

### Fotos

- Quelle: Kamera (`<input capture="environment">`) und Galerie (`<input multiple>`).
- Verarbeitung im Browser: Orientierung korrigiert (`createImageBitmap`, `imageOrientation: "from-image"`), lange Seite max. 2048 px, JPEG 80 %, Thumbnail 300 px.
- **EXIF inkl. GPS wird entfernt**, weil das Bild neu kodiert wird. Ein Test prüft das mit einem Foto, das GPS-Daten enthält.
- Berechtigungen: Im Web fragt der Browser beim Öffnen der Kamera selbst. Wird sie verweigert, bleibt „Aus Galerie“ nutzbar.

### UI

- **Übungsdetailseite:** Abschnitt „Notizen“. Die angepinnte Notiz steht oben und ist rot umrandet, darunter die Timeline (neueste zuerst) mit Datum, Text, Thumbnails, Tags und „aus Training vom …“. Umschalter „Alle | Nur Fotos“ (Galerie-Raster).
- **Editor (Sheet):** Text, „Foto aufnehmen“, „Aus Galerie“, Fotos einzeln entfernen, Tag-Vorschläge und eigene Tags, Schalter „Anpinnen“, Löschen mit Bestätigung.
- **Vollbild:** Wischen zwischen Fotos, Pinch-to-Zoom, Doppeltipp-Zoom, Datum und Notiztext unten, Teilen (Web Share, falls verfügbar) und Löschen.
- **Im Workout:** Notiz-Symbol mit Zähler bei jeder Übung, angepinnte Notiz unter dem Übungsnamen, Schnell-Notiz (automatisch mit `workoutSessionId` verknüpft), Satz-Notiz per Tipp auf die Satznummer (`setId`).
- **Suche:** In der Übungsbibliothek gibt es den Bereich „Notizen“. Treffer zeigen Übung, Datum und Textausschnitt.
- **Leerer Zustand:** „Halte Maschineneinstellungen, Technik-Cues oder Fortschrittsfotos fest.“

### Robustheit

- Komplett offline, keine Netzwerkzugriffe.
- **Backup:** „Backup exportieren (mit Fotos)“ erzeugt eine ZIP-Datei mit `aki-sport-data.json` und allen Fotos. Der Import akzeptiert ZIP oder JSON und stellt die Fotos wieder her.
- **Speicherplatz:** Im Profil steht, wie viele Fotos wie viel Platz belegen.
- **Waisen-Bereinigung:** Beim Start (höchstens einmal pro Tag) werden Dateien ohne Media-Eintrag und Media-Einträge ohne Notiz entfernt.

## Tests

- Unit (`tests/unit.test.js`): Notiz-CRUD, Anpinnen, kaskadierendes Löschen, 10-Foto-Grenze, Suche, Waisen-Erkennung, ZIP-Rundlauf mit CRC32.
- Browser (`tests/e2e.test.js`):
  - Bildverarbeitung: 3000 × 2000 px mit GPS wird zu 2048 × 1365 px ohne EXIF, Thumbnail 300 px.
  - Notiz mit 2 Fotos → App neu starten → Notiz und Fotos sichtbar, Vollbild mit Blättern.
  - Kaskadierendes Löschen inklusive IndexedDB-Dateien und Waisen-Bereinigung.
  - ZIP-Export und -Import mit Fotos.
  - Schnell-Notiz und Satz-Notiz im Workout.
  - Migration bestehender Daten.

## Grenzen

- Im claude.ai-Artifact sind Downloads gesperrt: Der ZIP-Export startet dort nicht (die App zeigt dann den Daten-Text zum Kopieren, ohne Fotos). Je nach App kann dort auch die direkte Kamera eingeschränkt sein; „Aus Galerie“ funktioniert. In der installierten PWA funktioniert beides.
- Die Daten liegen lokal im Browser. Ohne regelmäßiges Backup gehen sie verloren, wenn die Website-Daten gelöscht werden.
