#!/usr/bin/env node
// Prüft data/exercises/*.json und data/animations/*.json.
// IDs eindeutig, Pflichtfelder, de+en, gültige Enums, animationId existiert, variationOf existiert,
// Animation rendert und alle Gelenkwinkel liegen in anatomischen Grenzen.
const fs = require('fs'), path = require('path');
const A = require('../src/anim.js');
const ROOT = path.join(__dirname, '..');
const MUSCLES = ['chest', 'upper_chest', 'front_delts', 'side_delts', 'rear_delts', 'lats', 'upper_back', 'traps', 'lower_back', 'biceps', 'triceps', 'forearms', 'abs', 'obliques', 'quads', 'hamstrings', 'glutes', 'adductors', 'abductors', 'calves', 'hip_flexors', 'neck'];
const EQUIP = ['none', 'barbell', 'ez_bar', 'dumbbell', 'kettlebell', 'cable', 'machine', 'smith_machine', 'bench', 'incline_bench', 'rack', 'pullup_bar', 'dip_bars', 'resistance_band', 'trx', 'medicine_ball', 'box', 'rings', 'landmine', 'trap_bar', 'sled', 'rower', 'bike', 'treadmill', 'jump_rope', 'foam_roller'];
const ENUMS = {
  category: ['strength', 'cardio', 'mobility', 'stretching', 'plyometric', 'olympic', 'calisthenics'],
  mechanics: ['compound', 'isolation'], force: ['push', 'pull', 'static', 'hinge', 'squat', 'carry', 'rotation'],
  trackingType: ['weight_reps', 'reps', 'time', 'distance_time', 'weight_time'],
};
function load(dir) {
  const out = [];
  for (const f of fs.readdirSync(path.join(ROOT, 'data', dir)).filter(f => f.endsWith('.json')).sort())
    for (const r of JSON.parse(fs.readFileSync(path.join(ROOT, 'data', dir, f), 'utf8'))) out.push(Object.assign({ _file: f }, r));
  return out;
}
function validate() {
  const errors = [];
  const err = (id, m) => errors.push(`${id}: ${m}`);
  const ex = load('exercises'), an = load('animations');
  const exIds = new Map(), anIds = new Map();
  for (const a of an) { if (anIds.has(a.id)) err(a.id, 'doppelte Animations-ID'); anIds.set(a.id, a); }
  for (const e of ex) {
    const id = e.id || '(ohne id)';
    if (exIds.has(id)) err(id, 'doppelte ID');
    exIds.set(id, e);
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(id)) err(id, 'ID ist kein Slug');
    const bil = (k, arr) => { const v = e[k]; if (!v || !v.de || !v.en) return err(id, `${k}: de und en nötig`); if (arr) { if (!Array.isArray(v.de) || !Array.isArray(v.en)) return err(id, `${k} muss Listen enthalten`); return [v.de.length, v.en.length]; } if (typeof v.de !== 'string' || !v.de.trim() || !v.en.trim()) err(id, `${k} leer`); };
    bil('name'); bil('breathing');
    const ins = bil('instructions', 1); if (ins && (ins[0] < 4 || ins[0] > 7 || ins[0] !== ins[1])) err(id, 'instructions: 4–7 Schritte, de/en gleich lang');
    const cm = bil('commonMistakes', 1); if (cm && (cm[0] < 2 || cm[0] > 4 || cm[0] !== cm[1])) err(id, 'commonMistakes: 2–4 Punkte');
    const tp = bil('tips', 1); if (tp && (tp[0] < 1 || tp[0] > 3 || tp[0] !== tp[1])) err(id, 'tips: 1–3 Punkte');
    for (const [k, vals] of Object.entries(ENUMS)) if (!vals.includes(e[k])) err(id, `${k} ungültig: ${e[k]}`);
    if (!Array.isArray(e.aliases)) err(id, 'aliases fehlt');
    if (!Array.isArray(e.primaryMuscles) || !e.primaryMuscles.length) err(id, 'primaryMuscles leer');
    for (const m of [...(e.primaryMuscles || []), ...(e.secondaryMuscles || [])]) if (!MUSCLES.includes(m)) err(id, `Muskel unbekannt: ${m}`);
    if (!Array.isArray(e.equipment) || !e.equipment.length) err(id, 'equipment leer');
    for (const q of e.equipment || []) if (!EQUIP.includes(q)) err(id, `Equipment unbekannt: ${q}`);
    if (![1, 2, 3].includes(e.difficulty)) err(id, 'difficulty muss 1, 2 oder 3 sein');
    if (typeof e.unilateral !== 'boolean') err(id, 'unilateral muss boolean sein');
    if (!Number.isInteger(e.defaultSets) || e.defaultSets < 1) err(id, 'defaultSets ungültig');
    const r = e.defaultRepRange; if (r !== null && !(Array.isArray(r) && r.length === 2 && r[0] <= r[1] && r[0] > 0)) err(id, 'defaultRepRange ungültig');
    if (!e.animationId || !anIds.has(e.animationId)) err(id, `animationId existiert nicht: ${e.animationId}`);
  }
  for (const e of ex) if (e.variationOf && !exIds.has(e.variationOf)) err(e.id, `variationOf zeigt ins Leere: ${e.variationOf}`);
  // Animationen: rendern, Knochenlängen, Gelenkgrenzen
  for (const a of an) {
    try {
      const X = A.expand(a);
      if (!X.keyframes || X.keyframes.length < 2) err(a.id, 'mindestens 2 Keyframes nötig');
      const lim = A.LIMITS[X.view];
      for (const k of X.keyframes) for (const [key, v] of Object.entries(k.angles)) {
        const base = key.replace(/_(l|r)$/, ''); const L = lim[base];
        if (!L) { err(a.id, `unbekannter Winkel ${key}`); continue; }
        if (v < L[0] || v > L[1]) err(a.id, `${key}=${v} außerhalb ${L[0]}..${L[1]}`);
      }
      for (let i = 0; i < 12; i++) {
        const P = A.pose(X, i / 12);
        if (X.view === 'side') {
          const m = A.measured(P);
          for (const [k, v] of Object.entries(m)) if (v < -1 || v > 151) { err(a.id, `gemessen ${k}=${v.toFixed(0)}° außerhalb 0..150`); break; }
        }
        for (const [k, v] of Object.entries(P.J)) if (!Number.isFinite(v.x) || !Number.isFinite(v.y)) err(a.id, `Gelenk ${k} ist NaN`);
      }
      A.svg(X, 0.37);
    } catch (e) { err(a.id, 'Fehler beim Rendern: ' + e.message); }
  }
  return { errors, exercises: ex.length, animations: an.length };
}
if (require.main === module) {
  const r = validate();
  if (r.errors.length) { console.error(r.errors.join('\n')); console.error(`\n✗ ${r.errors.length} Fehler`); process.exit(1); }
  console.log(`✓ ${r.exercises} Übungen und ${r.animations} Animationen gültig`);
}
module.exports = { validate };
