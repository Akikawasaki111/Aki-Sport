# Übungsdatenbank und Animationen

## Ausgangslage (Phase 0)

- **Stack:** Web-App ohne Framework (Vanilla JS, HTML, CSS). `src/app.html` enthält UI und Logik, `scripts/build.sh` baut daraus `index.html` (installierbare PWA mit `manifest.webmanifest` und `sw.js`).
- **Übungen vorher:** 24 hartkodierte deutsche Namen (`LIB`), **keine IDs**.
- **Referenzen:** Pläne, Historie, laufendes Training und Statistiken arbeiteten nur mit dem Namen.
- **Persistenz:** ein JSON-Objekt in `localStorage` (`akisport.v1`, Feld `v: 1`).

## Was gebaut wurde

| Bereich | Datei(en) |
| --- | --- |
| Übungsdaten (273 Übungen, de + en) | `data/exercises/<gruppe>.json` |
| Animationen (eine pro Übung) | `data/animations/<gruppe>.json` |
| Gebündelte Daten für die App | `data/bundle/exercises.json`, `data/bundle/animations.json` (erzeugt) |
| Animations-Engine | `src/anim.js` |
| Datenmodell: Suche, Migration, Notizen, ZIP | `src/model.js` |
| UI: Bibliothek, Detailseite, Workout-Integration, eigene Übungen | `src/app.html` |
| Validierung | `scripts/validate-exercises.js` (`npm run validate`) |
| Tests | `tests/unit.test.js` (`npm test`), `tests/e2e.test.js` (`npm run test:e2e`) |
| Sichtprüfung aller Animationen | `dev/gallery.html` (nur Entwicklung) |
| Erst-Import der Daten (Authoring) | `scripts/authoring/*.py` |

### Übungen pro Gruppe

Brust 27 · Rücken 33 · Schultern 23 · Bizeps 17 · Trizeps 15 · Unterarme 6 · Beine 24 · Beinbeuger 8 · Gesäß 15 · Waden 6 · Core 28 · Ganzkörper/Olympisch 23 · Calisthenics 14 · Cardio 14 · Mobility 20 = **273**

### Schema

Jede Übung folgt exakt dem Schema aus dem Auftrag (`id`, `name`, `aliases`, `category`, `mechanics`, `force`, `primaryMuscles`, `secondaryMuscles`, `equipment`, `difficulty`, `unilateral`, `trackingType`, `defaultSets`, `defaultRepRange`, `instructions`, `commonMistakes`, `tips`, `breathing`, `variationOf`, `animationId`). Im Bundle kommt nur `group` (Dateiname) hinzu.

### Animations-System

- **Skelett:** feste Knochenlängen (`AkiAnim.BONES`), Gelenke `head, neck, shoulder_l/r, elbow_l/r, wrist_l/r, hip_l/r, knee_l/r, ankle_l/r, toe_l/r`.
- **Posen über Gelenkwinkel** (Forward-Kinematik). Seitenansicht: `body, spine, neck, hip, knee, heel, ankle, shoulder, elbow, wrist` (optional pro Seite: `hip_l`, `knee_r` …). Frontansicht: `abd, armFwd, elbow, hipAbd, hipFlex, knee, tilt, fold, rot, turn`.
- **Constraints:**
  - `anchor: { joint, at }` hält ein Gelenk fest. Das entspricht `feetFixed` (Anker `toe_l`) bzw. `handsFixed` (Anker `wrist_l`).
  - `ik: { arm | leg | arm_l … : { frame, bend } }` führt Hände oder Füße per 2-Gelenk-IK an ein Ziel (z. B. Hantel an die Brust, Fuß auf den Boden). Die Knochenlängen bleiben dabei erhalten.
- **Keyframes:** `t` (0–1), `easing` (`easeInOut`, `easeIn`, `easeOut`, `linear`), `angles`, optional `targets` (IK-Ziele) und `root` (Verschiebung, z. B. für Sprünge). Die Animation läuft im Loop.
- **Templates:** `squat, hinge, lunge, step_up, single_leg_squat, lateral_lunge, horizontal_press, vertical_press, horizontal_pull, vertical_pull, pull_front, curl, extension, raise, calf_raise, leg_curl, leg_press, hip_machine, bridge, hyperextension, fly, pullover, crunch, plank_hold, rotation, carry, jump, olympic, cardio_cycle, stretch_hold`. Eine Animation ist `template` + `params`; die Engine expandiert sie zur Laufzeit zu Keyframes.
- **Referenz-Animationen:** Die 10 Meilenstein-Übungen (Kniebeuge, Kreuzheben, Bankdrücken, Klimmzug, Rudern, Schulterdrücken, Bizepscurl, Trizepsdrücken, Ausfallschritt, Plank) sind mit **expliziten Keyframes** gespeichert (`"reference": true`).
- **Props:** Langhantel, SZ-Stange, Trap Bar, Kurzhantel, Kettlebell, Scheibe, Medizinball, Bank (flach/schräg), Rack, Multipresse, Klimmzugstange, Dip-Barren, Kabel (Linie zur Rolle), Band, Maschine, Box, Wand, Ringe, Landmine, Schlitten, Laufband, Fahrrad, Rudergerät, Springseil, Faszienrolle, Gymnastikball.
- **Muskel-Highlight:** Primäre Muskeln werden in der Figur rot markiert (vorn/hinten am Segment), sekundäre blasser. Dazu zeigt die Detailseite eine Body-Map (vorne/hinten).
- **Rendering:** SVG + `requestAnimationFrame`. Es laufen nur sichtbare Animationen (IntersectionObserver); bei verstecktem Tab wird pausiert. `prefers-reduced-motion` startet pausiert.

### Migration (v1 → v3)

- Beim ersten Laden mit Bibliothek ordnet `AkiModel.migrate` jeden Namen in Plänen, Historie und laufendem Training über `name.de`, `name.en` und `aliases` einer ID zu (`exerciseId`). Alle 24 alten Namen sind als Aliase hinterlegt.
- Unbekannte Namen werden zu eigenen Übungen (`custom-<slug>`). Nichts wird gelöscht oder umbenannt, `name` bleibt erhalten.
- Statistiken nutzen den Schlüssel `exerciseId || 'name:' + name`, alte Einträge funktionieren weiter.
- Die Migration ist idempotent (Test vorhanden).

## Eine neue Übung hinzufügen (Schritt für Schritt)

Beispiel: **„Kabelrudern einarmig“** in der Gruppe Rücken.

1. **Übung anlegen** in `data/exercises/back.json` (am Ende der Liste einfügen):

   ```json
   {
    "id": "single-arm-cable-row",
    "name": { "de": "Kabelrudern einarmig", "en": "Single-Arm Cable Row" },
    "aliases": ["Einarmiges Kabelrudern"],
    "category": "strength", "mechanics": "compound", "force": "pull",
    "primaryMuscles": ["lats"], "secondaryMuscles": ["upper_back", "biceps"],
    "equipment": ["cable"], "difficulty": 1, "unilateral": true,
    "trackingType": "weight_reps", "defaultSets": 3, "defaultRepRange": [10, 12],
    "instructions": {
      "de": ["Seitlich vor das Kabel setzen, Griff mit einer Hand.", "Oberkörper aufrecht, Rumpf fest.", "Griff zur Hüfte ziehen, Ellbogen nah am Körper.", "Langsam nach vorn strecken."],
      "en": ["Sit facing the cable and hold the handle with one hand.", "Torso upright, core braced.", "Pull the handle to your hip, elbow close to your body.", "Extend slowly forward."]
    },
    "commonMistakes": { "de": ["Oberkörper dreht mit.", "Schulter zieht hoch."], "en": ["Twisting the torso.", "Shrugging the shoulder."] },
    "tips": { "de": ["Am Ende die Schulter leicht nach vorn mitgehen lassen."], "en": ["Let the shoulder travel forward a little at the end."] },
    "breathing": { "de": "Beim Strecken der Arme einatmen, beim Ziehen ausatmen.", "en": "Inhale as your arms straighten, exhale as you pull." },
    "variationOf": "seated-cable-row",
    "animationId": "anim-single-arm-cable-row"
   }
   ```

   Regeln: `id` ist ein englischer Slug und ändert sich nie wieder. 4–7 Schritte, 2–4 Fehler, 1–3 Tipps, jeweils de und en gleich lang. Kurze, aktive Sätze, keine medizinischen Versprechen.

2. **Animation anlegen** in `data/animations/back.json`, am einfachsten über ein Template:

   ```json
   { "id": "anim-single-arm-cable-row", "template": "horizontal_pull", "params": { "pos": "cable_seated" },
     "highlight": ["lats"], "secondary": ["upper_back", "biceps"] }
   ```

   Die Parameter jedes Templates stehen in `src/anim.js` unter `TEMPLATES`. Für eine ganz eigene Bewegung gibst du statt `template` explizite `keyframes` an (Format wie bei den Referenz-Animationen, z. B. `anim-barbell-back-squat`).

3. **Prüfen:** `npm run validate` (IDs, Pflichtfelder, de/en, `animationId`, `variationOf`, Gelenkgrenzen).
4. **Ansehen:** `npm run gallery` und `http://127.0.0.1:8080/dev/gallery.html` öffnen, nach der ID filtern.
5. **Bauen:** `npm run build` erzeugt `data/bundle/*` und `index.html`.
6. **Testen:** `npm test` und `npm run test:e2e`.

> Hinweis: `scripts/authoring/generate.py` hat die Daten einmalig erzeugt und überschreibt beim Ausführen **alle** JSON-Dateien. Für einzelne Übungen die JSON-Dateien direkt bearbeiten.

## Tests

- `tests/unit.test.js`: Validierung grün, Schema, Knochenlängen in jedem Frame aller Animationen konstant, FK und IK, Keyframe-Interpolation (Easing, Loop), Gelenkgrenzen nach IK (Knie/Ellbogen 0–150°), SVG ohne NaN, Suche (Alias, Englisch, Umlaute, Tippfehler), Migration (alle 24 Altnamen, v1-Fixture, Idempotenz).
- `tests/e2e.test.js` (Chromium): Migration alter Daten im Browser, virtualisierte Liste (nur sichtbare Zeilen werden gerendert), Filter, eigene Übung mit Template, Info-Sheet im Workout.
