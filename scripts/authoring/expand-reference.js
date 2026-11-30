// Schreibt die 10 Referenz-Animationen mit expliziten Keyframes in die JSON-Dateien
// (Format-Beispiel und Regressionsschutz: diese Posen ändern sich nicht mehr, wenn Templates angepasst werden).
const fs = require('fs'), path = require('path');
const A = require('../../src/anim.js');
const REF = ['barbell-back-squat', 'conventional-deadlift', 'barbell-bench-press', 'pull-up', 'barbell-bent-over-row', 'barbell-overhead-press', 'barbell-curl', 'cable-triceps-pushdown', 'forward-lunge', 'plank'];
const dir = path.join(__dirname, '..', '..', 'data', 'animations');
const r1 = o => JSON.parse(JSON.stringify(o, (k, v) => typeof v === 'number' ? Math.round(v * 100) / 100 : v));
for (const f of fs.readdirSync(dir)) {
  const file = path.join(dir, f); const list = JSON.parse(fs.readFileSync(file, 'utf8')); let changed = false;
  for (let i = 0; i < list.length; i++) {
    const a = list[i]; const id = a.id.replace(/^anim-/, '');
    if (!REF.includes(id) || a.keyframes) continue;
    const x = A.expand(a);
    list[i] = r1({ id: a.id, view: x.view, reference: true, basedOn: { template: a.template, params: a.params }, props: x.props, loopMs: x.loopMs, keyframes: x.keyframes, constraints: x.constraints, highlight: a.highlight, secondary: a.secondary });
    changed = true;
  }
  if (changed) fs.writeFileSync(file, JSON.stringify(list, null, 1) + '\n');
}
console.log('Referenz-Animationen expandiert:', REF.length);
