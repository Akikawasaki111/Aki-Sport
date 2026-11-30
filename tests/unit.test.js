// Unit-Tests: node --test tests/
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs'), path = require('path');
const A = require('../src/anim.js');
const M = require('../src/model.js');
const { validate } = require('../scripts/validate-exercises.js');

const bundleEx = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/bundle/exercises.json'), 'utf8')).exercises;
const bundleAn = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/bundle/animations.json'), 'utf8')).animations;
const lib = M.buildLibrary(bundleEx, bundleAn);

test('Validierungsskript ist grün und es gibt mindestens 250 Übungen', () => {
  const r = validate();
  assert.deepEqual(r.errors, []);
  assert.ok(r.exercises >= 250, `nur ${r.exercises} Übungen`);
});

test('Schema: jede Übung hat de+en Texte und eine existierende Animation', () => {
  for (const e of bundleEx) {
    for (const k of ['instructions', 'commonMistakes', 'tips']) { assert.ok(e[k].de.length && e[k].de.length === e[k].en.length, `${e.id}.${k}`); }
    assert.ok(lib.anims.has(e.animationId), e.id);
  }
});

test('Forward-Kinematik: Knochenlängen bleiben in jedem Frame jeder Animation konstant', () => {
  const B = A.BONES; let checked = 0;
  for (const an of bundleAn) {
    const X = A.expand(an);
    if (X.view !== 'side') continue;
    for (let i = 0; i < 10; i++) {
      const L = A.boneLengths(A.pose(X, i / 10));
      for (const s of ['l', 'r']) {
        assert.ok(Math.abs(L['upperArm_' + s] - B.upperArm) < 1e-6, `${an.id} Oberarm ${L['upperArm_' + s]}`);
        assert.ok(Math.abs(L['forearm_' + s] - B.forearm) < 1e-6, `${an.id} Unterarm`);
        assert.ok(Math.abs(L['thigh_' + s] - B.thigh) < 1e-6, `${an.id} Oberschenkel`);
        assert.ok(Math.abs(L['shank_' + s] - B.shank) < 1e-6, `${an.id} Unterschenkel`);
      }
      checked++;
    }
  }
  assert.ok(checked > 1500);
});

test('FK: Kniewinkel 90° ergibt rechten Winkel zwischen Ober- und Unterschenkel', () => {
  const P = A.fkSide({ body: 0, hip: 90, knee: 90, shoulder: 0, elbow: 0 }, { flatFeet: true });
  const m = A.measured(P);
  assert.ok(Math.abs(m.knee_l - 90) < 1e-6);
});

test('IK: Ziel innerhalb der Reichweite wird exakt getroffen, Längen bleiben', () => {
  const r = A.solve2({ x: 0, y: 0 }, { x: 0, y: -0.3 }, { x: 0, y: -0.56 }, { x: 0.3, y: -0.2 }, { x: 0, y: 1 });
  assert.ok(Math.abs(Math.hypot(r.E.x - 0.3, r.E.y + 0.2)) < 1e-9);
  assert.ok(Math.abs(Math.hypot(r.M.x, r.M.y) - 0.3) < 1e-9);
  assert.ok(Math.abs(Math.hypot(r.E.x - r.M.x, r.E.y - r.M.y) - 0.26) < 1e-9);
});

test('Keyframe-Interpolation: Endpunkte, Mitte mit easeInOut und Loop', () => {
  const kfs = [{ t: 0, easing: 'easeInOut', angles: { knee: 0 } }, { t: 0.5, easing: 'linear', angles: { knee: 100 } }, { t: 1, angles: { knee: 0 } }];
  assert.equal(A.sampleKeyframes(kfs, 0).angles.knee, 0);
  assert.equal(A.sampleKeyframes(kfs, 0.5).angles.knee, 100);
  assert.equal(A.sampleKeyframes(kfs, 0.25).angles.knee, 50);          // easeInOut(0.5) = 0.5
  assert.ok(A.sampleKeyframes(kfs, 0.1).angles.knee < 20);              // langsamer Start
  assert.equal(A.sampleKeyframes(kfs, 0.75).angles.knee, 50);          // linear
  assert.equal(A.sampleKeyframes(kfs, 1.25).angles.knee, A.sampleKeyframes(kfs, 0.25).angles.knee); // Loop
});

test('Keine Gelenkwinkel außerhalb anatomischer Grenzen (gemessen nach IK)', () => {
  for (const an of bundleAn) {
    const X = A.expand(an); if (X.view !== 'side') continue;
    for (let i = 0; i < 16; i++) {
      const m = A.measured(A.pose(X, i / 16));
      for (const [k, v] of Object.entries(m)) assert.ok(v >= -1 && v <= 151, `${an.id} ${k}=${v.toFixed(1)}`);
    }
  }
});

test('Jede Animation rendert als SVG ohne NaN', () => {
  for (const an of bundleAn) { const s = A.svg(an, 0.4); assert.ok(s.startsWith('<svg') && !s.includes('NaN'), an.id); }
});

test('Suche: Name, Alias, Englisch, Umlaute und Tippfehler', () => {
  const first = q => M.search(lib, q)[0];
  assert.equal(first('Kniebeuge'), 'barbell-back-squat');
  assert.equal(first('bench press'), 'barbell-bench-press');
  assert.equal(first('Bankdruecken'), 'barbell-bench-press');
  assert.ok(M.search(lib, 'Kreuzhben').includes('conventional-deadlift'), 'Tippfehler Kreuzhben');
  assert.ok(M.search(lib, 'klimmzgu').length > 0, 'Vertauschte Buchstaben');
  assert.ok(M.search(lib, 'RDL').includes('barbell-romanian-deadlift'));
});

const OLD_LIB = ['Bankdrücken', 'Schrägbankdrücken (KH)', 'Schulterdrücken', 'Dips', 'Klimmzüge', 'Latzug', 'Langhantelrudern', 'Kabelrudern', 'Face Pulls', 'Seitheben', 'Bizepscurls', 'Hammercurls', 'Trizepsdrücken am Kabel', 'Kniebeuge', 'Kreuzheben', 'Rumänisches Kreuzheben', 'Beinpresse', 'Beinstrecker', 'Beinbeuger', 'Hip Thrust', 'Ausfallschritte', 'Wadenheben', 'Plank', 'Crunches'];
test('Migration: alle 24 alten Übungsnamen werden einer Bibliotheks-ID zugeordnet', () => {
  for (const n of OLD_LIB) assert.ok(M.resolveName(lib, n), `kein Treffer für ${n}`);
});

test('Migration v1 → v3: alte Workouts laden weiter, Daten bleiben unverändert', () => {
  const old = JSON.parse(fs.readFileSync(path.join(__dirname, 'fixtures/state-v1.json'), 'utf8'));
  const before = JSON.parse(JSON.stringify(old));
  const S = M.migrate(old, lib);
  assert.equal(S.v, 3);
  assert.deepEqual(S.notes, []); assert.deepEqual(S.media, []);
  // Alle Sätze, Gewichte und Namen sind unverändert
  assert.equal(S.sessions.length, before.sessions.length);
  S.sessions.forEach((s, i) => s.exercises.forEach((e, j) => {
    assert.equal(e.name, before.sessions[i].exercises[j].name);
    assert.deepEqual(e.sets, before.sessions[i].exercises[j].sets);
    assert.ok(e.exerciseId, `${e.name} ohne ID`);
  }));
  assert.equal(S.sessions[0].exercises[0].exerciseId, 'barbell-bench-press');
  // Unbekannte Übung wird eigene Übung, nichts geht verloren
  const custom = S.plans[0].units[0].exercises.find(e => e.name === 'Meine Spezialübung');
  assert.equal(custom.exerciseId, 'custom-meine-spezialuebung');
  assert.ok(S.customExercises.some(c => c.id === 'custom-meine-spezialuebung'));
  // Idempotent
  const again = M.migrate(JSON.parse(JSON.stringify(S)), lib);
  assert.deepEqual(again, S);
});

test('Notizen: anlegen, anpinnen (nur eine pro Übung), bearbeiten, kaskadierend löschen', () => {
  const S = M.migrate({ v: 2 }, lib);
  const a = M.createNote(S, { exerciseId: 'leg-extension', text: 'Sitz Stufe 4', pinned: true, tags: ['Maschineneinstellung'] });
  const b = M.createNote(S, { exerciseId: 'leg-extension', text: 'Neue Einstellung', pinned: true });
  assert.equal(a.pinned, false); assert.equal(b.pinned, true);
  M.addMedia(S, { noteId: b.id, exerciseId: 'leg-extension', localPath: 'media/1.jpg', thumbnailPath: 'media/1_thumb.jpg', width: 10, height: 10, createdAt: '' });
  M.addMedia(S, { noteId: b.id, exerciseId: 'leg-extension', localPath: 'media/2.jpg', thumbnailPath: 'media/2_thumb.jpg', width: 10, height: 10, createdAt: '' });
  M.updateNote(S, a.id, { text: 'Sitz Stufe 5' });
  assert.equal(S.notes.find(n => n.id === a.id).text, 'Sitz Stufe 5');
  assert.deepEqual(M.notesFor(S, 'leg-extension').map(n => n.id), [b.id, a.id]);
  const files = M.deleteNote(S, b.id);
  assert.deepEqual(files.sort(), ['media/1.jpg', 'media/1_thumb.jpg', 'media/2.jpg', 'media/2_thumb.jpg']);
  assert.equal(S.media.length, 0); assert.equal(S.notes.length, 1);
  assert.throws(() => M.createNote(S, { text: 'ohne Übung' }));
});

test('Notizen: maximal 10 Fotos, Suche, Löschen einer eigenen Übung, Waisen', () => {
  const S = M.migrate({ v: 2 }, lib);
  const n = M.createNote(S, { exerciseId: 'custom-x', text: 'Rückenlehne Loch 2' });
  for (let i = 0; i < 10; i++) M.addMedia(S, { noteId: n.id, exerciseId: 'custom-x', localPath: `media/${i}.jpg`, thumbnailPath: `media/${i}_thumb.jpg` });
  assert.throws(() => M.addMedia(S, { noteId: n.id, exerciseId: 'custom-x', localPath: 'media/x.jpg', thumbnailPath: 'media/x_t.jpg' }));
  assert.equal(M.searchNotes(S, 'rueckenlehne')[0].id, n.id);
  assert.deepEqual(M.orphanPaths(S, ['media/0.jpg', 'media/zzz.jpg', 'other']), ['media/zzz.jpg']);
  const files = M.deleteExerciseData(S, 'custom-x');
  assert.equal(files.length, 20); assert.equal(S.notes.length, 0);
});

test('ZIP: schreiben und lesen ergibt dieselben Dateien (CRC32 korrekt)', async () => {
  assert.equal(M.crc32(new TextEncoder().encode('123456789')), 0xCBF43926);
  const files = [{ name: 'data.json', data: new TextEncoder().encode('{"a":1}') }, { name: 'media/x.jpg', data: new Uint8Array([255, 216, 255, 0, 1, 2]) }];
  const out = await M.unzip(M.zip(files));
  assert.deepEqual(out.map(f => f.name), ['data.json', 'media/x.jpg']);
  assert.deepEqual([...out[1].data], [255, 216, 255, 0, 1, 2]);
});
