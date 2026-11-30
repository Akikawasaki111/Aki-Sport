#!/usr/bin/env node
// Bündelt data/exercises/*.json und data/animations/*.json für die App (data/bundle/).
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const GROUPS = ['chest', 'back', 'shoulders', 'biceps', 'triceps', 'forearms', 'quads', 'hamstrings', 'glutes', 'calves', 'core', 'fullbody', 'calisthenics', 'cardio', 'mobility'];
const ex = [], an = [];
for (const g of GROUPS) {
  for (const e of JSON.parse(fs.readFileSync(path.join(ROOT, 'data/exercises', g + '.json'), 'utf8'))) ex.push(Object.assign({ group: g }, e));
  for (const a of JSON.parse(fs.readFileSync(path.join(ROOT, 'data/animations', g + '.json'), 'utf8'))) an.push(a);
}
fs.mkdirSync(path.join(ROOT, 'data/bundle'), { recursive: true });
fs.writeFileSync(path.join(ROOT, 'data/bundle/exercises.json'), JSON.stringify({ version: 1, groups: GROUPS, exercises: ex }));
fs.writeFileSync(path.join(ROOT, 'data/bundle/animations.json'), JSON.stringify({ version: 1, animations: an }));
console.log(`Bundle: ${ex.length} Übungen, ${an.length} Animationen`);
