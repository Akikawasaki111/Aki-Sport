"""Erzeugt data/exercises/*.json und data/animations/*.json aus den Authoring-Modulen.
Achtung: überschreibt die JSON-Dateien. Nach dem ersten Import sind die JSON-Dateien maßgeblich;
dieses Skript ist nur für Massenänderungen gedacht.  python3 scripts/authoring/generate.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from ex_core import EX, TEXT
import ex_chest_back, ex_arms_shoulders, ex_legs, ex_core_full  # noqa: F401

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ORDER = ['chest', 'back', 'shoulders', 'biceps', 'triceps', 'forearms', 'quads', 'hamstrings', 'glutes', 'calves', 'core', 'fullbody', 'calisthenics', 'cardio', 'mobility']

def subst(v, sub, ctx):
    if isinstance(v, list): return [subst(x, sub, ctx) for x in v]
    if isinstance(v, dict): return {k: subst(x, sub, ctx) for k, x in v.items()}
    out = re.sub(r'\{(\w+)\}', lambda m: sub[m.group(1)] if m.group(1) in sub else m.group(0), v)
    if re.search(r'\{\w+\}', out): raise SystemExit(f'Unaufgelöster Platzhalter in {ctx}: {out}')
    return out

ex_by_group, an_by_group = {}, {}
ids = set()
for e in EX:
    if e['id'] in ids: raise SystemExit('Doppelte ID ' + e['id'])
    ids.add(e['id'])
    t = TEXT[e['text']]
    rec = {
        'id': e['id'], 'name': {'de': e['de'], 'en': e['en']}, 'aliases': e['aliases'],
        'category': e['cat'], 'mechanics': e['mech'], 'force': e['force'],
        'primaryMuscles': e['prim'], 'secondaryMuscles': e['sec'], 'equipment': e['eq'],
        'difficulty': e['diff'], 'unilateral': e['uni'], 'trackingType': e['track'],
        'defaultSets': e['sets'], 'defaultRepRange': e['rng'],
        'instructions': subst(t['instructions'], e['sub'], e['id']),
        'commonMistakes': subst(t['commonMistakes'], e['sub'], e['id']),
        'tips': subst(t['tips'], e['sub'], e['id']),
        'breathing': t['breathing'],
        'animationId': 'anim-' + e['id'],
    }
    if e['var']: rec['variationOf'] = e['var']
    ex_by_group.setdefault(e['group'], []).append(rec)
    tpl, params = e['anim']
    an = {'id': 'anim-' + e['id'], 'template': tpl, 'params': params, 'highlight': e['prim'], 'secondary': e['sec']}
    if e['props']: an['props'] = e['props']
    an_by_group.setdefault(e['group'], []).append(an)

os.makedirs(os.path.join(ROOT, 'data', 'exercises'), exist_ok=True)
os.makedirs(os.path.join(ROOT, 'data', 'animations'), exist_ok=True)
total = 0
for g in ORDER:
    with open(os.path.join(ROOT, 'data', 'exercises', g + '.json'), 'w', encoding='utf-8') as f:
        json.dump(ex_by_group[g], f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(ROOT, 'data', 'animations', g + '.json'), 'w', encoding='utf-8') as f:
        json.dump(an_by_group[g], f, ensure_ascii=False, indent=1); f.write('\n')
    total += len(ex_by_group[g])
    print(f'{g:13s} {len(ex_by_group[g]):3d}')
print('Gesamt', total)
import subprocess
subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'expand-reference.js')], check=True)
