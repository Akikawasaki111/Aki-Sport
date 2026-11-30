/* Aki Sport – Datenmodell (ohne DOM): Bibliothek, Suche, Migration, Notizen, ZIP.
   Läuft im Browser (window.AkiModel) und in Node (module.exports). */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.AkiModel = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
'use strict';

const VERSION = 3;

/* ---------- Texte normalisieren ---------- */
function normalize(s) {
  return String(s || '').toLowerCase()
    .replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, ' ').trim();
}
const slug = s => normalize(s).replace(/ /g, '-') || 'uebung';

/* ---------- Bibliothek ---------- */
function buildLibrary(exercises, animations, custom = []) {
  const all = [...exercises, ...custom.map(c => Object.assign({ group: 'custom', custom: true }, c))];
  const byId = new Map(all.map(e => [e.id, e]));
  const anims = new Map((animations || []).map(a => [a.id, a]));
  for (const c of custom) if (c.animation) anims.set(c.animationId, Object.assign({ id: c.animationId, highlight: c.primaryMuscles, secondary: c.secondaryMuscles }, c.animation));
  const nameIndex = new Map();
  const index = all.map(e => {
    const names = [e.name.de, e.name.en, ...(e.aliases || [])];
    for (const n of names) { const k = normalize(n); if (k && !nameIndex.has(k)) nameIndex.set(k, e.id); }
    const toks = new Set(names.flatMap(n => normalize(n).split(' ')).filter(Boolean));
    return { id: e.id, full: names.map(normalize), toks: [...toks] };
  });
  return { list: all, byId, anims, nameIndex, index };
}
function resolveName(lib, name) { return lib.nameIndex.get(normalize(name)) || null; }

/* Tippfehlertolerante Suche: Präfix > enthält > Levenshtein (Damerau) */
function dl(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) {
    let rowMin = Infinity;
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
      rowMin = Math.min(rowMin, d[i][j]);
    }
    if (rowMin > max) return max + 1;
  }
  return d[a.length][b.length];
}
function tokenScore(q, toks) {
  let best = 0;
  for (const t of toks) {
    if (t === q) return 4;
    if (t.startsWith(q)) best = Math.max(best, 3);
    else if (q.length >= 3 && t.includes(q)) best = Math.max(best, 2);
    else if (q.length >= 4) {
      const max = q.length >= 7 ? 2 : 1;
      // ganzes Wort oder Wortanfang mit Tippfehler
      if (dl(q, t, max) <= max || dl(q, t.slice(0, q.length), max) <= max) best = Math.max(best, 1);
    }
  }
  return best;
}
function search(lib, query, ids) {
  const q = normalize(query);
  const pool = ids ? lib.index.filter(x => ids.has(x.id)) : lib.index;
  if (!q) return pool.map(x => x.id);
  const qt = q.split(' ');
  const res = [];
  for (const x of pool) {
    let score = 0;
    if (x.full.some(f => f.startsWith(q))) score += 10;
    else if (x.full.some(f => f.includes(q))) score += 6;
    let all = true;
    for (const t of qt) { const s = tokenScore(t, x.toks); if (!s) { all = false; break; } score += s; }
    if (all) res.push([score, x.id]);
  }
  res.sort((a, b) => b[0] - a[0]);
  return res.map(r => r[1]);
}

/* ---------- Migration ---------- */
function migrate(S, lib) {
  S = S || {};
  const v = S.v || 1;
  S.customExercises = S.customExercises || [];
  if (v < 2 && lib) {
    const ensure = name => {
      const hit = resolveName(lib, name);
      if (hit) return hit;
      const id = 'custom-' + slug(name);
      if (!S.customExercises.some(c => c.id === id)) {
        S.customExercises.push({ id, name: { de: name, en: name }, aliases: [], category: 'strength', mechanics: 'compound', force: 'push', primaryMuscles: [], secondaryMuscles: [], equipment: ['none'], difficulty: 1, unilateral: false, trackingType: 'weight_reps', defaultSets: 3, defaultRepRange: [8, 12], instructions: { de: [], en: [] }, commonMistakes: { de: [], en: [] }, tips: { de: [], en: [] }, breathing: { de: '', en: '' }, animationId: 'anim-' + id, animation: { template: 'plank_hold', params: { pos: 'stand' } }, migrated: true });
      }
      return id;
    };
    const tag = e => { if (e && e.name && !e.exerciseId) e.exerciseId = ensure(e.name); };
    (S.plans || []).forEach(p => (p.units || []).forEach(u => (u.exercises || []).forEach(tag)));
    (S.sessions || []).forEach(s => (s.exercises || []).forEach(tag));
    if (S.active) (S.active.exercises || []).forEach(tag);
    S.v = 2;
  }
  if ((S.v || 1) >= 2 && S.v < 3) {
    S.notes = S.notes || [];
    S.media = S.media || [];
    S.v = 3;
  }
  if (!lib && (S.v || 1) < 2) { S.notes = S.notes || []; S.media = S.media || []; }
  return S;
}
const keyOf = e => e.exerciseId || ('name:' + e.name);

/* ---------- Notizen ---------- */
const uid = () => Math.random().toString(36).slice(2, 9) + Date.now().toString(36).slice(-4);
function createNote(S, data, now = new Date()) {
  if (!data.exerciseId) throw new Error('exerciseId fehlt');
  const ts = now.toISOString();
  const n = { id: uid(), exerciseId: data.exerciseId, text: data.text || '', pinned: !!data.pinned, tags: data.tags || [], createdAt: ts, updatedAt: ts };
  if (data.workoutSessionId) n.workoutSessionId = data.workoutSessionId;
  if (data.setId) n.setId = data.setId;
  if (n.pinned) S.notes.forEach(o => { if (o.exerciseId === n.exerciseId) o.pinned = false; });
  S.notes.push(n);
  return n;
}
function updateNote(S, id, patch, now = new Date()) {
  const n = S.notes.find(x => x.id === id); if (!n) return null;
  Object.assign(n, patch, { updatedAt: now.toISOString() });
  if (patch.pinned) S.notes.forEach(o => { if (o !== n && o.exerciseId === n.exerciseId) o.pinned = false; });
  return n;
}
function addMedia(S, rec) {
  const m = Object.assign({ id: rec.id || uid() }, rec);
  if (S.media.filter(x => x.noteId === m.noteId).length >= 10) throw new Error('Maximal 10 Fotos pro Notiz');
  S.media.push(m); return m;
}
/* Löscht Medien-Einträge und gibt die Dateipfade zurück, die entfernt werden müssen */
function removeMedia(S, pred) {
  const gone = S.media.filter(pred);
  S.media = S.media.filter(m => !pred(m));
  return gone.flatMap(m => [m.localPath, m.thumbnailPath]);
}
function removeMediaById(S, id) { return removeMedia(S, m => m.id === id); }
function deleteNote(S, id) {
  S.notes = S.notes.filter(n => n.id !== id);
  return removeMedia(S, m => m.noteId === id);
}
function deleteExerciseData(S, exerciseId) {
  const ids = new Set(S.notes.filter(n => n.exerciseId === exerciseId).map(n => n.id));
  S.notes = S.notes.filter(n => n.exerciseId !== exerciseId);
  return removeMedia(S, m => ids.has(m.noteId) || m.exerciseId === exerciseId);
}
function notesFor(S, exerciseId) {
  return S.notes.filter(n => n.exerciseId === exerciseId).sort((a, b) => (b.pinned - a.pinned) || b.createdAt.localeCompare(a.createdAt));
}
function searchNotes(S, query) {
  const q = normalize(query); if (!q) return [];
  const qt = q.split(' ');
  return S.notes.filter(n => { const t = normalize(n.text + ' ' + (n.tags || []).join(' ')); return qt.every(x => t.includes(x)); })
    .sort((a, b) => b.createdAt.localeCompare(a.createdAt));
}
function referencedPaths(S) { return new Set((S.media || []).flatMap(m => [m.localPath, m.thumbnailPath])); }
function orphanPaths(S, storedKeys) { const ref = referencedPaths(S); return storedKeys.filter(k => k.startsWith('media/') && !ref.has(k)); }

/* ---------- ZIP (Speichern ohne Kompression, CRC32) ---------- */
const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
function crc32(u8) { let c = 0xFFFFFFFF; for (let i = 0; i < u8.length; i++) c = CRC[(c ^ u8[i]) & 0xFF] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
const enc = s => new TextEncoder().encode(s);
function zip(files) {
  // files: [{ name, data: Uint8Array }]
  const parts = [], central = []; let offset = 0;
  for (const f of files) {
    const name = enc(f.name), data = f.data, crc = crc32(data);
    const h = new DataView(new ArrayBuffer(30));
    h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, 0, true);
    h.setUint16(10, 0, true); h.setUint16(12, 0x21, true); h.setUint32(14, crc, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true);
    h.setUint16(26, name.length, true); h.setUint16(28, 0, true);
    parts.push(new Uint8Array(h.buffer), name, data);
    const c = new DataView(new ArrayBuffer(46));
    c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(10, 0, true);
    c.setUint16(12, 0, true); c.setUint16(14, 0x21, true); c.setUint32(16, crc, true); c.setUint32(20, data.length, true); c.setUint32(24, data.length, true);
    c.setUint16(28, name.length, true); c.setUint32(42, offset, true);
    central.push(new Uint8Array(c.buffer), name);
    offset += 30 + name.length + data.length;
  }
  const cdSize = central.reduce((a, p) => a + p.length, 0);
  const e = new DataView(new ArrayBuffer(22));
  e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cdSize, true); e.setUint32(16, offset, true);
  const all = [...parts, ...central, new Uint8Array(e.buffer)];
  const out = new Uint8Array(all.reduce((a, p) => a + p.length, 0)); let o = 0;
  for (const p of all) { out.set(p, o); o += p.length; }
  return out;
}
async function unzip(u8) {
  const dv = new DataView(u8.buffer, u8.byteOffset, u8.byteLength);
  let eocd = -1;
  for (let i = u8.length - 22; i >= Math.max(0, u8.length - 65557); i--) if (dv.getUint32(i, true) === 0x06054b50) { eocd = i; break; }
  if (eocd < 0) throw new Error('Keine gültige ZIP-Datei');
  const count = dv.getUint16(eocd + 10, true); let p = dv.getUint32(eocd + 16, true);
  const out = [];
  for (let n = 0; n < count; n++) {
    if (dv.getUint32(p, true) !== 0x02014b50) throw new Error('ZIP beschädigt');
    const method = dv.getUint16(p + 10, true), csize = dv.getUint32(p + 20, true), nlen = dv.getUint16(p + 28, true), xlen = dv.getUint16(p + 30, true), clen = dv.getUint16(p + 32, true), loff = dv.getUint32(p + 42, true);
    const name = new TextDecoder().decode(u8.subarray(p + 46, p + 46 + nlen));
    const lnl = dv.getUint16(loff + 26, true), lxl = dv.getUint16(loff + 28, true);
    let data = u8.subarray(loff + 30 + lnl + lxl, loff + 30 + lnl + lxl + csize);
    if (method === 8) {
      if (typeof DecompressionStream !== 'function') throw new Error('Komprimierte ZIP-Dateien werden hier nicht unterstützt');
      const ds = new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
      data = new Uint8Array(await new Response(ds).arrayBuffer());
    } else if (method !== 0) throw new Error('ZIP-Methode nicht unterstützt');
    if (!name.endsWith('/')) out.push({ name, data });
    p += 46 + nlen + xlen + clen;
  }
  return out;
}

return { VERSION, normalize, slug, buildLibrary, resolveName, search, migrate, keyOf, createNote, updateNote, addMedia, removeMedia, removeMediaById, deleteNote, deleteExerciseData, notesFor, searchNotes, referencedPaths, orphanPaths, crc32, zip, unzip, dl };
});
