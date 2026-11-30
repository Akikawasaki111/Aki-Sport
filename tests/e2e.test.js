// Integrationstests im Browser (Chromium über Playwright): node --test tests/e2e.test.js
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const { start } = require('../scripts/dev/serve.js');

const FIX = path.join(__dirname, 'fixtures');
let srv, browser, base;
test.before(async () => { srv = await start(); base = `http://127.0.0.1:${srv.address().port}/index.html`; browser = await chromium.launch(); });
test.after(async () => { await browser.close(); srv.close(); });

async function openApp(ctx, opts = {}) {
  const p = await ctx.newPage();
  const errors = [];
  p.on('pageerror', e => errors.push(e.message));
  if (opts.state) await p.addInitScript(s => { if (!sessionStorage.getItem('seeded')) { localStorage.setItem('akisport.v1', s); sessionStorage.setItem('seeded', '1'); } }, opts.state);
  await p.goto(base);
  await p.waitForFunction(() => window.AkiDebug && window.AkiDebug.ready());
  p.errors = errors;
  return p;
}
const newCtx = () => browser.newContext({ viewport: { width: 390, height: 844 } });
// JPEG-Segmente lesen und prüfen, ob ein EXIF-Block (APP1) vorhanden ist
function hasExif(buf) {
  let i = 2;
  while (i < buf.length - 4 && buf[i] === 0xFF) {
    const marker = buf[i + 1], len = buf.readUInt16BE(i + 2);
    if (marker === 0xE1 && buf.slice(i + 4, i + 8).toString() === 'Exif') return true;
    if (marker === 0xDA) break;
    i += 2 + len;
  }
  return false;
}

test('Fotoverarbeitung: max. 2048 px, Thumbnail 300 px, EXIF/GPS entfernt', async () => {
  const input = fs.readFileSync(path.join(FIX, 'gps-photo.jpg'));
  assert.ok(hasExif(input), 'Testfoto muss EXIF enthalten');
  const ctx = await newCtx(); const p = await openApp(ctx);
  const r = await p.evaluate(async b64 => {
    const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
    const out = await window.AkiDebug.processImage(new File([bytes], 'x.jpg', { type: 'image/jpeg' }));
    const toB64 = async blob => { const u = new Uint8Array(await blob.arrayBuffer()); let s = ''; for (const x of u) s += String.fromCharCode(x); return btoa(s); };
    const dims = async blob => { const bm = await createImageBitmap(blob); return [bm.width, bm.height]; };
    return { w: out.width, h: out.height, full: await toB64(out.full), thumbDims: await dims(out.thumb), fullDims: await dims(out.full), type: out.full.type };
  }, input.toString('base64'));
  assert.equal(r.type, 'image/jpeg');
  assert.deepEqual(r.fullDims, [2048, 1365]);
  assert.equal(Math.max(...r.thumbDims), 300);
  const outBuf = Buffer.from(r.full, 'base64');
  assert.equal(hasExif(outBuf), false, 'EXIF (inkl. GPS) muss entfernt sein');
  assert.ok(!outBuf.includes(Buffer.from('TestCam')), 'Kamera-Metadaten dürfen nicht mehr enthalten sein');
  assert.deepEqual(p.errors, []);
  await ctx.close();
});

test('Notiz mit 2 Fotos anlegen → App neu starten → Notiz und Fotos sichtbar', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.click('[data-a=tab][data-v=training]');
  await p.click('[data-a=openLib]');
  await p.fill('#lib-q', 'Beinstrecker');
  await p.click('.lib-row >> nth=0 >> .lib-main');
  await p.click('[data-a=noteNew] >> nth=0');
  await p.fill('#ne-text', 'Sitz Stufe 4, Rückenlehne Loch 2');
  await p.setInputFiles('#ne-gal', [path.join(FIX, 'gps-photo.jpg'), path.join(FIX, 'gps-photo-2.jpg')]);
  await p.waitForFunction(() => document.querySelectorAll('.thumbs.edit .ph').length === 2 && !document.querySelector('.sheet').textContent.includes('werden verarbeitet'));
  await p.click('[data-a=nePin]');
  await p.click('[data-a=noteSave]');
  await p.waitForFunction(() => window.AkiDebug.state().media.length === 2);
  const keys = await p.evaluate(() => window.AkiDebug.idbKeys());
  assert.equal(keys.filter(k => k.startsWith('media/')).length, 4, '2 Fotos + 2 Thumbnails in IndexedDB');
  // Neustart
  await p.reload();
  await p.waitForFunction(() => window.AkiDebug && window.AkiDebug.ready());
  await p.click('[data-a=tab][data-v=training]');
  await p.click('[data-a=openLib]');
  await p.click('[data-a=libScope][data-v=notes]');
  await p.click('.lib-modal .cell[data-a=libOpen]');
  await p.waitForFunction(() => [...document.querySelectorAll('.note-card .thumbs img')].filter(i => i.src.startsWith('blob:') && i.naturalWidth > 0).length === 2);
  const txt = await p.textContent('.note-card .note-text');
  assert.equal(txt, 'Sitz Stufe 4, Rückenlehne Loch 2');
  // Vollbild öffnen, wischen, schließen
  await p.click('.note-card .thumbs .ph >> nth=0');
  await p.waitForSelector('#pv-img[src^="blob:"]');
  assert.match(await p.textContent('.pv-count'), /1 von 2/);
  await p.keyboard.press('ArrowRight');
  assert.match(await p.textContent('.pv-count'), /2 von 2/);
  await p.keyboard.press('Escape');
  assert.deepEqual(p.errors, []);
  await ctx.close();
});

test('Notiz löschen entfernt Fotos und Dateien (kaskadierend), Waisen werden bereinigt', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.click('[data-a=tab][data-v=training]');
  await p.click('[data-a=openLib]');
  await p.click('.lib-row >> nth=0 >> .lib-main');
  await p.click('[data-a=noteNew] >> nth=0');
  await p.fill('#ne-text', 'Wird gelöscht');
  await p.setInputFiles('#ne-gal', [path.join(FIX, 'gps-photo.jpg')]);
  await p.waitForFunction(() => document.querySelectorAll('.thumbs.edit .ph').length === 1 && !document.querySelector('.sheet').textContent.includes('werden verarbeitet'));
  await p.click('[data-a=noteSave]');
  await p.waitForFunction(async () => (await window.AkiDebug.idbKeys()).length === 2);
  await p.click('.note-actions [data-a=noteDelete]');
  await p.click('[data-a=confirmYes]');
  await p.waitForFunction(async () => (await window.AkiDebug.idbKeys()).length === 0 && window.AkiDebug.state().media.length === 0);
  // Waise anlegen und bereinigen
  const removed = await p.evaluate(async () => {
    const db = await new Promise(r => { const q = indexedDB.open('akisport-files'); q.onsuccess = () => r(q.result); });
    await new Promise(r => { const tx = db.transaction('files', 'readwrite'); tx.objectStore('files').put(new Blob(['x']), 'media/verwaist.jpg'); tx.oncomplete = r; });
    return window.AkiDebug.cleanupOrphans(true);
  });
  assert.equal(removed, 1);
  assert.deepEqual(await p.evaluate(() => window.AkiDebug.idbKeys()), []);
  await ctx.close();
});

test('Migration: Daten aus Version 1 laden weiterhin korrekt', async () => {
  const ctx = await newCtx();
  const p = await openApp(ctx, { state: fs.readFileSync(path.join(FIX, 'state-v1.json'), 'utf8') });
  const S = await p.evaluate(() => window.AkiDebug.state());
  assert.equal(S.v, 3);
  assert.equal(S.sessions[0].exercises[0].exerciseId, 'barbell-bench-press');
  assert.deepEqual(S.sessions[0].exercises[0].sets, [{ w: 80, r: 8 }, { w: 80, r: 8 }]);
  await p.click('[data-a=tab][data-v=history]');
  assert.match(await p.textContent('main'), /Oberkörper/);
  await p.click('[data-a=tab][data-v=stats]');
  await p.selectOption('#sel-metric', 'ex:barbell-bench-press');
  await p.click('[data-a=period][data-v=all]');
  assert.match(await p.textContent('.headline'), /Geschätztes 1RM/);
  // Altes Training erneut starten: Vorschlag basiert auf dem alten Verlauf
  await p.click('[data-a=tab][data-v=training]');
  await p.click('.play >> nth=0');
  assert.match(await p.textContent('#wo'), /85 × 8|80 × 8/);
  assert.deepEqual(p.errors, []);
  await ctx.close();
});

test('Bibliothek: virtualisierte Liste rendert nur sichtbare Zeilen und scrollt bis zum Ende', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.click('[data-a=tab][data-v=training]');
  await p.click('[data-a=openLib]');
  const total = await p.evaluate(() => document.querySelector('[data-a=libScope]').textContent.match(/\d+/)[0]);
  assert.ok(+total >= 250);
  const rendered = await p.locator('.lib-row').count();
  assert.ok(rendered > 5 && rendered < 40, `nur sichtbare Zeilen erwartet, waren ${rendered}`);
  await p.evaluate(() => { const m = document.getElementById('lib'); m.scrollTop = m.scrollHeight; m.dispatchEvent(new Event('scroll')); });
  await p.waitForTimeout(100);
  assert.match(await p.textContent('#vlist'), /Downward Dog/);
  // Filter: nur ohne Geräte
  await p.evaluate(() => { const m = document.getElementById('lib'); m.scrollTop = 0; });
  await p.click('[data-a=libNone]');
  const names = await p.$$eval('.lib-sub', els => els.map(e => e.textContent));
  assert.ok(names.length > 0 && names.every(n => n.includes('Ohne Geräte')), names.join('|'));
  await ctx.close();
});

test('Backup als ZIP mit Fotos: exportieren und wieder importieren', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.evaluate(async b64 => {
    await window.AkiDebug.idbKeys(); // Datenbank wie in der App anlegen
    const S = window.AkiDebug.state();
    const bytes = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
    const img = await window.AkiDebug.processImage(new File([bytes], 'x.jpg', { type: 'image/jpeg' }));
    const db = await new Promise(r => { const q = indexedDB.open('akisport-files'); q.onsuccess = () => r(q.result); });
    await new Promise(r => { const tx = db.transaction('files', 'readwrite'); tx.objectStore('files').put(img.full, 'media/a.jpg'); tx.objectStore('files').put(img.thumb, 'media/a_thumb.jpg'); tx.oncomplete = r; });
    S.notes.push({ id: 'n1', exerciseId: 'plank', text: 'Backup-Test', pinned: false, tags: [], createdAt: '2026-11-30T10:00:00.000Z', updatedAt: '2026-11-30T10:00:00.000Z' });
    S.media.push({ id: 'a', noteId: 'n1', exerciseId: 'plank', localPath: 'media/a.jpg', thumbnailPath: 'media/a_thumb.jpg', width: 2048, height: 1365, createdAt: '2026-11-30T10:00:00.000Z' });
  }, fs.readFileSync(path.join(FIX, 'gps-photo.jpg')).toString('base64'));
  const res = await p.evaluate(async () => {
    const zip = await window.AkiDebug.buildBackupZip();
    const buf = await zip.arrayBuffer();
    // Alles löschen, dann importieren
    const db = await new Promise(r => { const q = indexedDB.open('akisport-files'); q.onsuccess = () => r(q.result); });
    await new Promise(r => { const tx = db.transaction('files', 'readwrite'); tx.objectStore('files').clear(); tx.oncomplete = r; });
    const r = await window.AkiDebug.restoreBackup(buf);
    return { photos: r.photos, notes: window.AkiDebug.state().notes.length, keys: (await window.AkiDebug.idbKeys()).sort() };
  });
  assert.equal(res.photos, 1);
  assert.equal(res.notes, 1);
  assert.deepEqual(res.keys, ['media/a.jpg', 'media/a_thumb.jpg']);
  assert.deepEqual(p.errors, []);
  await ctx.close();
});

test('Eigene Übung mit Bewegungs-Template anlegen und mit Warnung löschen', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.click('[data-a=tab][data-v=training]');
  await p.click('[data-a=openLib]');
  await p.click('[data-a=newCustom]');
  await p.fill('#ce-name', 'Meine Kabelübung');
  await p.selectOption('#ce-tpl', '7');
  await p.click('[data-a=customSave]');
  await p.waitForSelector('#anim-stage svg');
  assert.match(await p.textContent('#lib'), /Eigene Übung/);
  await p.click('[data-a=noteNew] >> nth=0');
  await p.fill('#ne-text', 'Kabel auf Stufe 3');
  await p.click('[data-a=noteSave]');
  await p.click('[data-a=delCustom]');
  assert.match(await p.textContent('.action-sheet'), /1 Notiz und 0 Fotos dieser Übung werden mitgelöscht/);
  await p.click('[data-a=confirmYes]');
  const S = await p.evaluate(() => window.AkiDebug.state());
  assert.equal(S.customExercises.filter(c => c.name.de === 'Meine Kabelübung').length, 0);
  assert.equal(S.notes.length, 0);
  assert.deepEqual(p.errors, []);
  await ctx.close();
});

test('Im Workout: Info-Sheet mit Animation, Schnell-Notiz wird mit dem Training verknüpft', async () => {
  const ctx = await newCtx(); const p = await openApp(ctx);
  await p.click('[data-a=tab][data-v=training]');
  await p.click('.play >> nth=0');
  await p.click('[data-a=exInfo] >> nth=0');
  await p.waitForSelector('#sheet-anim svg');
  await p.click('[data-a=closeSheet]');
  await p.click('[data-a=exNotes] >> nth=0');
  await p.click('[data-a=quickNote]');
  await p.fill('#ne-text', 'Griff etwas breiter');
  await p.click('[data-a=nePin]');
  await p.click('[data-a=noteSave]');
  const S = await p.evaluate(() => window.AkiDebug.state());
  assert.equal(S.notes[0].workoutSessionId, S.active.id);
  assert.match(await p.textContent('#wo .pinned-note'), /Griff etwas breiter/);
  assert.equal(await p.textContent('#wo .note-btn .cnt'), '1');
  // Satz-Notiz
  await p.click('.setno >> nth=1');
  await p.fill('#ne-text', 'Letzte Wiederholung mit Hilfe');
  await p.click('[data-a=noteSave]');
  const S2 = await p.evaluate(() => window.AkiDebug.state());
  assert.ok(S2.notes.some(n => n.setId && n.setId.endsWith('#2')));
  assert.deepEqual(p.errors, []);
  await ctx.close();
});
