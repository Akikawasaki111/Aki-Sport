/* Aki Sport – Animations-Engine
   Strichfigur mit festen Knochenlängen. Posen über Gelenkwinkel (Forward-Kinematik),
   optional 2-Gelenk-IK für Hände/Füße, Keyframe-Interpolation, Props, Muskel-Highlight, Body-Map.
   Läuft im Browser (window.AkiAnim) und in Node (module.exports). */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.AkiAnim = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
'use strict';

const D2R = Math.PI / 180;
/* Proportionen eines Erwachsenen (Meter, ca. 1,78 m) */
const BONES = {
  torso: 0.50, neck: 0.07, head: 0.11, upperArm: 0.30, forearm: 0.26, hand: 0.07,
  thigh: 0.44, shank: 0.43, footBack: 0.05, footFwd: 0.15, ankleH: 0.07, shoulderW: 0.19, hipW: 0.10,
};
const JOINTS = ['head', 'neck', 'shoulder_l', 'shoulder_r', 'elbow_l', 'elbow_r', 'wrist_l', 'wrist_r',
  'hip_l', 'hip_r', 'knee_l', 'knee_r', 'ankle_l', 'ankle_r', 'toe_l', 'toe_r'];

/* ---------- Vektor-Helfer ---------- */
const V = (x, y) => ({ x, y });
const add = (a, b) => V(a.x + b.x, a.y + b.y);
const sub = (a, b) => V(a.x - b.x, a.y - b.y);
const mul = (a, k) => V(a.x * k, a.y * k);
const len = a => Math.hypot(a.x, a.y);
const norm = a => { const l = len(a) || 1; return V(a.x / l, a.y / l); };
const rot = (a, deg) => { const r = deg * D2R, c = Math.cos(r), s = Math.sin(r); return V(a.x * c - a.y * s, a.x * s + a.y * c); };
const dot = (a, b) => a.x * b.x + a.y * b.y;
const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const angleBetween = (a, b) => Math.acos(clamp(dot(norm(a), norm(b)), -1, 1)) / D2R;

/* ---------- Defaults ---------- */
const DEF_SIDE = { body: 0, spine: 0, neck: 0, hip: 0, knee: 0, heel: 0, ankle: 0, shoulder: 0, elbow: 0, wrist: 0, shrug: 0 };
const DEF_FRONT = { tilt: 0, fold: 0, rot: 0, turn: 0, abd: 0, armFwd: 0, elbow: 0, foreFwd: 0, hipAbd: 0, hipFlex: 0, knee: 0, shankFwd: 0, heel: 0, shrug: 0, neck: 0 };
const SIDED = ['hip', 'knee', 'heel', 'ankle', 'shoulder', 'elbow', 'wrist', 'abd', 'armFwd', 'foreFwd', 'hipAbd', 'hipFlex', 'shankFwd'];
/* Anatomische Grenzen (Grad) für Tests und Validierung */
const LIMITS = {
  side: { body: [-200, 200], spine: [-40, 45], neck: [-50, 60], hip: [-45, 150], knee: [0, 150], heel: [-30, 45], ankle: [-40, 60], shoulder: [-70, 190], elbow: [0, 150], wrist: [-80, 80], shrug: [0, 10] },
  front: { tilt: [-45, 45], fold: [0, 90], rot: [-60, 60], turn: [-180, 180], abd: [-30, 190], armFwd: [0, 90], elbow: [-150, 150], foreFwd: [0, 90], hipAbd: [-25, 75], hipFlex: [0, 150], knee: [-120, 150], shankFwd: [0, 90], heel: [0, 45], shrug: [0, 10], neck: [-50, 60] },
};

function val(a, key, side) {
  if (side && a[key + '_' + side] != null) return a[key + '_' + side];
  return a[key] != null ? a[key] : 0;
}

/* ---------- Forward-Kinematik: Seitenansicht (Blick von links, Figur schaut nach rechts) ---------- */
function fkSide(a, opt = {}) {
  const J = {};
  const b = a.body * D2R;
  const u = V(Math.sin(b), Math.cos(b));      // Hüfte -> Schulter
  const f = V(Math.cos(b), -Math.sin(b));     // Körpervorderseite
  J.hip = V(0, 0);
  const sh = add(mul(u, BONES.torso + (a.shrug || 0) / 100), V(0, 0));
  J.shoulder = sh;
  J.spineMid = add(mul(u, BONES.torso / 2), mul(f, -(a.spine || 0) * 0.0028));
  const hd = rot(u, -(a.neck || 0));
  J.neck = add(sh, mul(hd, BONES.neck));
  J.head = add(J.neck, mul(hd, BONES.head));
  for (const s of ['l', 'r']) {
    J['hip_' + s] = J.hip;
    const thighDir = rot(mul(u, -1), val(a, 'hip', s));
    J['knee_' + s] = add(J.hip, mul(thighDir, BONES.thigh));
    const shankDir = rot(thighDir, -val(a, 'knee', s));
    J['ankle_' + s] = add(J['knee_' + s], mul(shankDir, BONES.shank));
    placeFoot(J, s, a, opt.flatFeet);
    J['shoulder_' + s] = sh;
    const upperDir = rot(mul(u, -1), val(a, 'shoulder', s));
    J['elbow_' + s] = add(sh, mul(upperDir, BONES.upperArm));
    const foreDir = rot(upperDir, val(a, 'elbow', s));
    J['wrist_' + s] = add(J['elbow_' + s], mul(foreDir, BONES.forearm));
    J['hand_' + s] = add(J['wrist_' + s], mul(rot(foreDir, val(a, 'wrist', s)), BONES.hand));
  }
  return { J, u, f, view: 'side' };
}
function placeFoot(J, s, a, flat) {
  const ankle = J['ankle_' + s], knee = J['knee_' + s];
  let footDir;
  if (flat) footDir = rot(V(1, 0), -val(a, 'heel', s));
  else footDir = rot(norm(sub(ankle, knee)), 90 - val(a, 'ankle', s));
  const up = rot(footDir, 90);
  const base = sub(ankle, mul(up, BONES.ankleH));
  J['heel_' + s] = sub(base, mul(footDir, BONES.footBack));
  J['toe_' + s] = add(base, mul(footDir, BONES.footFwd));
}

/* ---------- Forward-Kinematik: Frontansicht ---------- */
function fkFront(a) {
  const J = {};
  const u = rot(V(0, 1), -(a.tilt || 0));
  const fold = (a.fold || 0) * D2R;
  const sc = mul(u, BONES.torso * Math.cos(fold));
  const perp = rot(u, -90);
  const k = 0.35 + 0.65 * Math.cos((a.rot || 0) * D2R);
  const shrug = mul(u, (a.shrug || 0) / 100);
  J.hip = V(0, 0);
  J.shoulder = sc;
  const nl = (BONES.neck + BONES.head) * (0.45 + 0.55 * Math.cos(fold));
  const hd = rot(u, (a.neck || 0) * 0.3);
  J.neck = add(sc, mul(hd, BONES.neck * (0.45 + 0.55 * Math.cos(fold))));
  J.head = add(sc, mul(hd, nl));
  for (const s of ['l', 'r']) {
    const sg = s === 'l' ? -1 : 1;
    J['shoulder_' + s] = add(add(sc, mul(perp, sg * BONES.shoulderW * k)), shrug);
    const upperDir = rot(mul(u, -1), sg * val(a, 'abd', s));
    J['elbow_' + s] = add(J['shoulder_' + s], mul(upperDir, BONES.upperArm * Math.cos(val(a, 'armFwd', s) * D2R)));
    const foreDir = rot(upperDir, sg * val(a, 'elbow', s));
    J['wrist_' + s] = add(J['elbow_' + s], mul(foreDir, BONES.forearm * Math.cos(val(a, 'foreFwd', s) * D2R)));
    J['hand_' + s] = add(J['wrist_' + s], mul(foreDir, BONES.hand * Math.max(0.3, Math.cos(val(a, 'foreFwd', s) * D2R))));
    J['hip_' + s] = V(sg * BONES.hipW, 0);
    const thighDir = rot(V(0, -1), sg * val(a, 'hipAbd', s));
    J['knee_' + s] = add(J['hip_' + s], mul(thighDir, BONES.thigh * Math.cos(val(a, 'hipFlex', s) * D2R)));
    const shankDir = rot(thighDir, -sg * val(a, 'knee', s));
    J['ankle_' + s] = add(J['knee_' + s], mul(shankDir, BONES.shank * Math.cos(val(a, 'shankFwd', s) * D2R)));
    const base = sub(J['ankle_' + s], V(0, BONES.ankleH * (1 - val(a, 'heel', s) / 90)));
    J['heel_' + s] = sub(base, V(sg * 0.02, 0));
    J['toe_' + s] = add(base, V(sg * 0.07, 0));
  }
  if (a.turn) for (const key of Object.keys(J)) J[key] = rot(J[key], -a.turn);
  return { J, u: a.turn ? rot(u, -a.turn) : u, f: V(0, 0), view: 'front' };
}

/* ---------- 2-Gelenk-IK ---------- */
function solve2(A, M0, E0, T, hint) {
  const l1 = len(sub(M0, A)), l2 = len(sub(E0, M0));
  const d = sub(T, A); const L = clamp(len(d), Math.abs(l1 - l2) + 1e-6, l1 + l2 - 1e-6);
  const dir = norm(d);
  const a = (l1 * l1 - l2 * l2 + L * L) / (2 * L);
  const h = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  const mid = add(A, mul(dir, a));
  const perp = V(-dir.y, dir.x);
  const c1 = add(mid, mul(perp, h)), c2 = sub(mid, mul(perp, h));
  const M = dot(sub(c1, mid), hint) >= dot(sub(c2, mid), hint) ? c1 : c2;
  return { M, E: add(A, mul(dir, L)) };
}
function hintVec(spec, P) {
  const map = { f: P.f, '-f': mul(P.f, -1), u: P.u, '-u': mul(P.u, -1), x: V(1, 0), '-x': V(-1, 0), y: V(0, 1), '-y': V(0, -1) };
  if (Array.isArray(spec)) return V(spec[0], spec[1]);
  return map[spec] || V(0, 1);
}
function resolveTarget(frame, p, P, side) {
  const J = P.J;
  switch (frame) {
    case 'body': return add(add(J['shoulder_' + side] || J.shoulder, mul(P.f, p[0])), mul(P.u, p[1]));
    case 'hipBody': return add(add(J.hip, mul(P.f, p[0])), mul(P.u, p[1]));
    case 'shoulder': return add(J['shoulder_' + side] || J.shoulder, V(p[0], p[1]));
    case 'hip': return add(J['hip_' + side] || J.hip, V(p[0], p[1]));
    default: return V(p[0], p[1]);
  }
}

/* ---------- Easing und Interpolation ---------- */
const EASE = {
  linear: t => t,
  easeInOut: t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  easeIn: t => t * t * t,
  easeOut: t => 1 - Math.pow(1 - t, 3),
  hold: () => 0,
};
function mixObj(a, b, k) {
  const out = {};
  const keys = new Set([...Object.keys(a || {}), ...Object.keys(b || {})]);
  for (const key of keys) {
    const x = a && a[key], y = b && b[key];
    if (Array.isArray(x) || Array.isArray(y)) {
      const xa = x || y, ya = y || x;
      out[key] = xa.map((v, i) => lerp(v, ya[i], k));
    } else out[key] = lerp(x != null ? x : (y != null ? y : 0), y != null ? y : (x != null ? x : 0), k);
  }
  return out;
}
function sampleKeyframes(kfs, t) {
  t = ((t % 1) + 1) % 1;
  if (kfs.length === 1) return kfs[0];
  let i = 0;
  while (i < kfs.length - 1 && kfs[i + 1].t <= t) i++;
  const a = kfs[i], b = kfs[i + 1] || kfs[0];
  const span = (b === kfs[0] ? 1 + b.t : b.t) - a.t;
  const k = span > 0 ? (t - a.t) / span : 0;
  const e = (EASE[a.easing] || EASE.easeInOut)(clamp(k, 0, 1));
  const res = { angles: mixObj(a.angles, b.angles, e) };
  if (a.targets || b.targets) {
    res.targets = {};
    for (const c of new Set([...Object.keys(a.targets || {}), ...Object.keys(b.targets || {})])) {
      const x = (a.targets || {})[c] || (b.targets || {})[c], y = (b.targets || {})[c] || x;
      res.targets[c] = [lerp(x[0], y[0], e), lerp(x[1], y[1], e)];
    }
  }
  if (a.root || b.root) { const x = a.root || [0, 0], y = b.root || [0, 0]; res.root = [lerp(x[0], y[0], e), lerp(x[1], y[1], e)]; }
  if (a.props || b.props) res.props = mixObj(a.props, b.props, e);
  return res;
}

/* ---------- Pose berechnen ---------- */
const CHAINS = {
  arm_l: ['shoulder_l', 'elbow_l', 'wrist_l', 'l', 'arm'], arm_r: ['shoulder_r', 'elbow_r', 'wrist_r', 'r', 'arm'],
  leg_l: ['hip_l', 'knee_l', 'ankle_l', 'l', 'leg'], leg_r: ['hip_r', 'knee_r', 'ankle_r', 'r', 'leg'],
};
function pose(anim, t) {
  const A = expand(anim);
  const s = sampleKeyframes(A.keyframes, t);
  const defs = A.view === 'front' ? DEF_FRONT : DEF_SIDE;
  const angles = Object.assign({}, defs, s.angles);
  const c = A.constraints || {};
  const P = A.view === 'front' ? fkFront(angles) : fkSide(angles, { flatFeet: c.flatFeet !== false });
  // Verankern
  let shift = V(0, 0);
  if (c.anchor) { const j = P.J[c.anchor.joint]; shift = sub(V(c.anchor.at[0], c.anchor.at[1]), j); }
  if (s.root) shift = add(shift, V(s.root[0], s.root[1]));
  for (const key of Object.keys(P.J)) P.J[key] = add(P.J[key], shift);
  // IK
  if (c.ik) {
    for (const name of Object.keys(c.ik)) {
      const spec = c.ik[name];
      const tg = s.targets && s.targets[name];
      if (!tg) continue;
      const chains = name === 'arm' ? ['arm_l', 'arm_r'] : name === 'leg' ? ['leg_l', 'leg_r'] : [name];
      for (const ch of chains) {
        const [ja, jm, je, side, kind] = CHAINS[ch];
        let T = resolveTarget(spec.frame || 'world', tg, P, side);
        if (spec.spread && A.view === 'front') T = add(T, V((side === 'l' ? -1 : 1) * spec.spread, 0));
        const r = solve2(P.J[ja], P.J[jm], P.J[je], T, hintVec(spec.bend || 'y', P));
        P.J[jm] = r.M; P.J[je] = r.E;
        if (kind === 'arm') {
          const fd = norm(sub(r.E, r.M));
          P.J['hand_' + side] = add(r.E, mul(rot(fd, val(angles, 'wrist', side)), BONES.hand));
        } else if (A.view === 'side') placeFoot(P.J, side, angles, c.flatFeet !== false);
        else {
          const sg = side === 'l' ? -1 : 1; const base = sub(r.E, V(0, BONES.ankleH));
          P.J['heel_' + side] = sub(base, V(sg * 0.02, 0)); P.J['toe_' + side] = add(base, V(sg * 0.07, 0));
        }
      }
    }
  }
  P.angles = angles; P.props = s.props || {};
  return P;
}

/* Gemessene Gelenkwinkel (nach IK), für Tests */
function measured(P) {
  const J = P.J; const out = {};
  for (const s of ['l', 'r']) {
    out['knee_' + s] = 180 - angleBetween(sub(J['hip_' + s], J['knee_' + s]), sub(J['ankle_' + s], J['knee_' + s]));
    out['elbow_' + s] = 180 - angleBetween(sub(J['shoulder_' + s], J['elbow_' + s]), sub(J['wrist_' + s], J['elbow_' + s]));
  }
  return out;
}
function boneLengths(P) {
  const J = P.J; const out = {};
  for (const s of ['l', 'r']) {
    out['upperArm_' + s] = len(sub(J['elbow_' + s], J['shoulder_' + s]));
    out['forearm_' + s] = len(sub(J['wrist_' + s], J['elbow_' + s]));
    out['thigh_' + s] = len(sub(J['knee_' + s], J['hip_' + s]));
    out['shank_' + s] = len(sub(J['ankle_' + s], J['knee_' + s]));
  }
  out.torso = len(sub(J.shoulder, J.hip));
  return out;
}

/* ---------- Templates expandieren ---------- */
const cache = new WeakMap();
function expand(anim) {
  if (!anim) return expand({ template: 'plank_hold', params: { pose: 'stand' } });
  if (anim.keyframes) return anim;
  if (cache.has(anim)) return cache.get(anim);
  const fn = TEMPLATES[anim.template];
  if (!fn) throw new Error('Unbekanntes Template: ' + anim.template);
  const base = fn(anim.params || {});
  const out = Object.assign({ id: anim.id, view: 'side', loopMs: 3000 }, base);
  out.props = [...(base.props || []), ...(anim.props || [])];
  out.highlight = anim.highlight || base.highlight || [];
  out.secondary = anim.secondary || [];
  if (anim.loopMs) out.loopMs = anim.loopMs;
  if (anim.altView) out.altView = anim.altView;
  cache.set(anim, out);
  return out;
}

/* ---------- Rendering (SVG) ---------- */
const f3 = n => (Math.round(n * 1000) / 1000).toString();
const P2 = p => `${f3(p.x)},${f3(-p.y)}`;
const line = (a, b, cls, w) => `<line x1="${f3(a.x)}" y1="${f3(-a.y)}" x2="${f3(b.x)}" y2="${f3(-b.y)}" class="${cls}" stroke-width="${w}"/>`;
const circ = (c, r, cls, extra = '') => `<circle cx="${f3(c.x)}" cy="${f3(-c.y)}" r="${f3(r)}" class="${cls}" stroke-width="0.015" ${extra}/>`;
const poly = (pts, cls, w = 0.02) => `<polyline points="${pts.map(P2).join(' ')}" class="${cls}" stroke-width="${w}" fill="none"/>`;
const rect = (x, y, w, h, cls) => `<rect x="${f3(x)}" y="${f3(-(y + h))}" width="${f3(w)}" height="${f3(h)}" class="${cls}"/>`;
const LW = 0.07, TW = 0.13;

/* Muskel-Highlight: Segment, Seite (vorne/hinten), Bereich */
const HL_SIDE = {
  chest: ['torso', 'front', 0.55, 0.92], upper_chest: ['torso', 'front', 0.74, 0.97], abs: ['torso', 'front', 0.06, 0.55],
  obliques: ['torso', 'mid', 0.1, 0.5], lats: ['torso', 'back', 0.4, 0.85], upper_back: ['torso', 'back', 0.66, 0.97],
  traps: ['torso', 'back', 0.86, 1.0], lower_back: ['torso', 'back', 0.04, 0.42],
  biceps: ['upperArm', 'front', 0.15, 0.95], triceps: ['upperArm', 'back', 0.1, 0.95], forearms: ['forearm', 'mid', 0.05, 0.95],
  quads: ['thigh', 'front', 0.1, 0.95], hamstrings: ['thigh', 'back', 0.1, 0.92], adductors: ['thigh', 'mid', 0.15, 0.85],
  abductors: ['thigh', 'mid', 0.05, 0.4], calves: ['shank', 'back', 0.1, 0.6], neck: ['neck', 'mid', 0, 1],
  front_delts: ['dot', 'front'], side_delts: ['dot', 'mid'], rear_delts: ['dot', 'back'], glutes: ['hipdot', 'back'], hip_flexors: ['hipdot', 'front'],
};
function segPts(J, seg, side) {
  switch (seg) {
    case 'torso': return [J.hip, J.shoulder, -90];
    case 'upperArm': return [J['shoulder_' + side], J['elbow_' + side], 90];
    case 'forearm': return [J['elbow_' + side], J['wrist_' + side], 90];
    case 'thigh': return [J['hip_' + side], J['knee_' + side], 90];
    case 'shank': return [J['knee_' + side], J['ankle_' + side], 90];
    case 'neck': return [J.shoulder, J.neck, -90];
  }
}
function highlightSide(J, muscles, cls) {
  let out = '';
  for (const m of muscles) {
    const h = HL_SIDE[m]; if (!h) continue;
    if (h[0] === 'dot' || h[0] === 'hipdot') {
      const c = h[0] === 'dot' ? J.shoulder_l : J.hip;
      const ref = h[0] === 'dot' ? norm(sub(J.shoulder, J.hip)) : norm(sub(J.shoulder, J.hip));
      const fr = rot(ref, -90);
      const off = h[1] === 'front' ? 0.035 : h[1] === 'back' ? -0.035 : 0;
      out += circ(add(c, mul(fr, off)), h[0] === 'dot' ? 0.045 : 0.05, cls);
      continue;
    }
    const [a, b, frontRot] = segPts(J, h[0], 'l');
    const dir = norm(sub(b, a));
    let n = rot(dir, frontRot);
    const off = h[1] === 'front' ? 0.022 : h[1] === 'back' ? -0.022 : 0;
    const w = h[0] === 'torso' ? 0.05 : 0.032;
    const toff = h[0] === 'torso' ? 0.035 : 0;
    const o = mul(n, off + Math.sign(off) * toff);
    const p1 = add(add(a, mul(sub(b, a), h[2])), o), p2 = add(add(a, mul(sub(b, a), h[3])), o);
    out += line(p1, p2, cls, w);
  }
  return out;
}
function highlightFront(J, muscles, cls) {
  let out = '';
  const mid = (a, b, k) => add(a, mul(sub(b, a), k));
  for (const m of muscles) {
    for (const s of ['l', 'r']) {
      const sh = J['shoulder_' + s], hp = J['hip_' + s];
      switch (m) {
        case 'chest': case 'upper_chest': { const c = mid(J.shoulder, sh, 0.5); const y = m === 'chest' ? 0.13 : 0.06; out += line(add(mid(J.hip, J.shoulder, 1), V(0, -y)), add(c, V(0, -y)), cls, 0.06); break; }
        case 'abs': if (s === 'l') out += line(mid(J.hip, J.shoulder, 0.12), mid(J.hip, J.shoulder, 0.62), cls, 0.07); break;
        case 'obliques': out += line(mid(hp, sh, 0.15), mid(hp, sh, 0.55), cls, 0.04); break;
        case 'lats': out += line(mid(hp, sh, 0.45), mid(hp, sh, 0.85), cls, 0.04); break;
        case 'traps': case 'neck': out += line(sh, J.neck, cls, 0.04); break;
        case 'upper_back': out += line(mid(J.hip, J.shoulder, 0.85), sh, cls, 0.05); break;
        case 'lower_back': if (s === 'l') out += line(mid(J.hip, J.shoulder, 0.05), mid(J.hip, J.shoulder, 0.35), cls, 0.07); break;
        case 'front_delts': case 'side_delts': case 'rear_delts': out += circ(sh, 0.05, cls); break;
        case 'biceps': case 'triceps': out += line(mid(sh, J['elbow_' + s], 0.15), mid(sh, J['elbow_' + s], 0.9), cls, 0.045); break;
        case 'forearms': out += line(J['elbow_' + s], J['wrist_' + s], cls, 0.04); break;
        case 'quads': case 'hamstrings': case 'adductors': case 'abductors': out += line(mid(hp, J['knee_' + s], 0.12), mid(hp, J['knee_' + s], 0.9), cls, 0.05); break;
        case 'glutes': case 'hip_flexors': out += circ(hp, 0.055, cls); break;
        case 'calves': out += line(mid(J['knee_' + s], J['ankle_' + s], 0.1), mid(J['knee_' + s], J['ankle_' + s], 0.65), cls, 0.045); break;
      }
    }
  }
  return out;
}

/* Props */
function handsMid(J) { return mul(add(J.wrist_l, J.wrist_r), 0.5); }
function gripPoint(J, side) { return add(J['wrist_' + side], mul(sub(J['hand_' + side], J['wrist_' + side]), 0.5)); }
function drawProp(pr, P, A, layer) {
  const J = P.J; const pp = P.props || {}; let o = '';
  const side = A.view === 'side';
  const at = pr.at || 'hands';
  const hand = s => gripPoint(J, s);
  const handC = side ? hand('l') : mul(add(hand('l'), hand('r')), 0.5);
  const bodyPt = off => add(add(J.shoulder, mul(P.f, off[0])), mul(P.u, off[1]));
  const center = Array.isArray(at) ? V(at[0], at[1]) : at === 'hip' ? add(J.hip, mul(P.u, -0.02)) : at === 'back' ? bodyPt([-0.07, 0.03]) : at === 'front' ? bodyPt([0.1, 0.0]) : at === 'hand_l' ? hand('l') : at === 'hand_r' ? hand('r') : handC;
  const back = ['bench', 'incline_bench', 'rack', 'bar', 'dip_bars', 'machine', 'box', 'wall', 'treadmill', 'bike', 'rower', 'pad', 'step', 'smith', 'ball', 'hyper', 'parallettes', 'roller_fixed', 'platform'].includes(pr.type);
  if ((layer === 'back') !== back) return '';
  switch (pr.type) {
    case 'barbell': case 'ez_bar': case 'trap_bar': case 'stick': {
      const r = pr.type === 'stick' ? 0 : pr.r || (pr.type === 'ez_bar' ? 0.13 : 0.225);
      if (side) {
        if (r) { o += circ(center, r, 'ak-plate'); o += circ(center, r * 0.25, 'ak-propline'); }
        else o += circ(center, 0.025, 'ak-prop');
        if (pr.type === 'trap_bar') o += line(add(center, V(-0.25, 0)), add(center, V(0.25, 0)), 'ak-prop', 0.025);
      } else {
        const a = hand('l'), b = hand('r'); const d = norm(sub(b, a)); const ext = 0.95 - len(sub(b, a)) / 2;
        const e1 = sub(a, mul(d, ext)), e2 = add(b, mul(d, ext));
        o += line(e1, e2, 'ak-prop', 0.028);
        if (r) for (const e of [e1, e2]) o += line(add(e, mul(d, -0.18)).x !== undefined ? add(e, mul(rot(d, 90), r)) : e, add(e, mul(rot(d, -90), r)), 'ak-plate-front', 0.09);
      }
      break;
    }
    case 'dumbbell': case 'kettlebell': case 'plate': case 'medicine_ball': case 'wheel': {
      const pts = pr.type === 'medicine_ball' || pr.type === 'wheel' ? [center] : pr.at === 'hands' || !pr.at ? (side ? [hand('l')] : [hand('l'), hand('r')]) : [center];
      for (const c of (pr.one ? [side ? hand('l') : hand(pr.one)] : pts)) {
        if (pr.type === 'dumbbell') o += side ? circ(c, 0.075, 'ak-plate') : line(add(c, V(0, -0.07)), add(c, V(0, 0.07)), 'ak-plate-front', 0.07);
        else if (pr.type === 'kettlebell') { o += circ(add(c, V(0, -0.1)), 0.09, 'ak-plate'); o += line(c, add(c, V(0, -0.03)), 'ak-prop', 0.03); }
        else if (pr.type === 'plate') o += circ(c, 0.16, 'ak-plate');
        else if (pr.type === 'wheel') o += circ(add(c, V(0, -0.04)), 0.1, 'ak-plate');
        else o += circ(add(c, pp.ballDy ? V(0, pp.ballDy) : V(0, 0)), 0.12, 'ak-plate');
      }
      if (pr.type === 'medicine_ball' && pp.ballY != null) o = circ(V(pp.ballX != null ? pp.ballX : handC.x, pp.ballY), 0.12, 'ak-plate');
      break;
    }
    case 'cable': case 'band': {
      const pulley = V(pr.pulley[0], pr.pulley[1]);
      const from = pr.from === 'foot' ? J.ankle_l : pr.from === 'hand_r' ? hand('r') : pr.from === 'hip' ? J.hip : (side ? hand('l') : (pr.from === 'hand_l' ? hand('l') : handC));
      if (pr.type === 'cable') {
        if (!side && pr.both) { o += line(hand('l'), V(-pr.pulley[0], pr.pulley[1]), 'ak-cable', 0.012); o += line(hand('r'), pulley, 'ak-cable', 0.012); o += circ(V(-pr.pulley[0], pr.pulley[1]), 0.04, 'ak-propline'); }
        else o += line(from, pulley, 'ak-cable', 0.012);
        o += circ(pulley, 0.04, 'ak-propline');
        if (pr.grip !== false) o += circ(from, 0.025, 'ak-prop');
      } else o += line(from, pulley, 'ak-band', 0.018);
      break;
    }
    case 'bench': {
      const x = pr.x != null ? pr.x : -0.7, w = pr.w || 1.15, h = pr.h || 0.42, ang = pr.angle || 0;
      o += rect(x, h - 0.05, w, 0.06, 'ak-bench');
      o += line(V(x + 0.12, 0), V(x + 0.12, h - 0.05), 'ak-propline', 0.03); o += line(V(x + w - 0.12, 0), V(x + w - 0.12, h - 0.05), 'ak-propline', 0.03);
      if (ang) {
        const piv = V(pr.pivot != null ? pr.pivot : x + 0.4, h);
        const dir = rot(V(-1, 0), -ang);
        o += line(piv, add(piv, mul(dir, pr.backLen || 0.75)), 'ak-bench-line', 0.06);
      }
      break;
    }
    case 'pad': o += line(V(pr.a[0], pr.a[1]), V(pr.b[0], pr.b[1]), 'ak-bench-line', pr.w || 0.06); break;
    case 'hyper': o += line(V(-0.05, 1.0), V(-0.7, 0.35), 'ak-bench-line', 0.08); o += line(V(-0.95, 0.05), V(-0.95, 0.25), 'ak-propline', 0.04); o += line(V(0, 0), V(-0.05, 1.0), 'ak-propline', 0.03); break;
    case 'bar': { const c = V(pr.at[0], pr.at[1]); o += line(add(c, V(-0.05, 0)), add(c, V(0.05, 0)), 'ak-prop', 0.035); o += line(V(c.x - 0.35, 0), V(c.x - 0.35, c.y), 'ak-propline', 0.025); break; }
    case 'dip_bars': case 'parallettes': { const c = V(pr.at[0], pr.at[1]); o += line(add(c, V(-0.25, 0)), add(c, V(0.25, 0)), 'ak-prop', 0.035); o += line(V(c.x - 0.2, 0), V(c.x - 0.2, c.y), 'ak-propline', 0.025); o += line(V(c.x + 0.2, 0), V(c.x + 0.2, c.y), 'ak-propline', 0.025); break; }
    case 'rack': case 'smith': { const x = pr.x != null ? pr.x : -0.15; o += line(V(x, 0), V(x, pr.h || 2.1), 'ak-propline', 0.03); if (pr.type === 'smith') o += line(V(x + 0.3, 0), V(x + 0.3, 2.1), 'ak-propline', 0.03); break; }
    case 'machine': {
      const s = V(pr.seat[0], pr.seat[1]);
      o += rect(s.x - 0.25, s.y - 0.06, 0.45, 0.06, 'ak-bench');
      o += line(V(s.x, 0), V(s.x, s.y - 0.06), 'ak-propline', 0.04);
      if (pr.back) o += line(V(pr.back[0], pr.back[1]), V(pr.back[2], pr.back[3]), 'ak-bench-line', 0.06);
      if (pr.frame) o += line(V(pr.frame, 0), V(pr.frame, pr.frameH || 1.9), 'ak-propline', 0.03);
      break;
    }
    case 'box': case 'step': o += rect(pr.x, 0, pr.w || 0.5, pr.h || 0.5, 'ak-box'); break;
    case 'wall': o += line(V(pr.x, 0), V(pr.x, pr.h || 2.2), 'ak-propline', 0.04); break;
    case 'ball': o += circ(pr.at === 'ankle' ? V(J.ankle_l.x, Math.max(0.0, J.ankle_l.y - 0.06) - (pr.r || 0.3) + 0.0) : V(pr.at[0], pr.at[1]), pr.r || 0.3, 'ak-box'); break;
    case 'platform': o += line(V(pr.a[0], pr.a[1]), V(pr.b[0], pr.b[1]), 'ak-bench-line', 0.05); break;
    case 'roller': case 'roller_fixed': o += circ(Array.isArray(pr.at) ? V(pr.at[0], pr.at[1]) : J[pr.at] ? add(J[pr.at], V(0, -0.1)) : center, 0.075, 'ak-box'); break;
    case 'rings': case 'trx': for (const s of side ? ['l'] : ['l', 'r']) { const h = hand(s); o += line(V(h.x, pr.top || 2.5), h, 'ak-cable', 0.012); if (pr.type === 'rings') o += circ(h, 0.05, 'ak-propline', 'fill="none"'); } break;
    case 'landmine': { const pv = V(pr.pivot[0], pr.pivot[1]); const h = hand('l'); const d = norm(sub(h, pv)); o += line(pv, add(h, mul(d, 0.12)), 'ak-prop', 0.03); o += circ(add(h, mul(d, -0.25)), 0.16, 'ak-plate'); break; }
    case 'sled': { const h = hand('l'); o += rect(h.x + (pr.pull ? 0.6 : 0.05), 0, 0.5, 0.35, 'ak-box'); if (pr.pull) o += line(h, V(h.x + 0.6, 0.25), 'ak-band', 0.015); else o += line(h, V(h.x + 0.1, 0.35), 'ak-prop', 0.03); break; }
    case 'treadmill': o += line(V(-0.8, 0.02), V(0.9, 0.02), 'ak-bench-line', 0.05); o += line(V(0.8, 0.02), V(0.75, 1.15), 'ak-propline', 0.03); o += line(V(0.75, 1.15), V(0.45, 1.1), 'ak-propline', 0.03); break;
    case 'bike': { o += line(V(-0.05, 0.85), V(0.3, 0.3), 'ak-propline', 0.035); o += line(V(0.3, 0.3), V(0.65, 1.0), 'ak-propline', 0.035); o += rect(-0.17, 0.85, 0.25, 0.05, 'ak-bench'); o += circ(V(0.3, 0.3), 0.18, 'ak-propline', 'fill="none"'); o += line(V(-0.3, 0), V(0.8, 0), 'ak-propline', 0.04); if (pr.fan) o += circ(V(0.85, 0.45), 0.32, 'ak-propline', 'fill="none"'); break; }
    case 'rower': o += line(V(-1.1, 0.25), V(0.9, 0.25), 'ak-bench-line', 0.04); o += circ(V(1.0, 0.4), 0.2, 'ak-propline', 'fill="none"'); o += rect(J.hip.x - 0.15, 0.27, 0.3, 0.05, 'ak-bench'); break;
    case 'rope': { const h1 = hand('l'); const r = pp.ropeA != null ? pp.ropeA : 0; const c = add(J.hip, V(0, 0.2)); const R = 1.0; const p = add(c, V(Math.sin(r * D2R) * 0.35, -Math.cos(r * D2R) * R)); o += `<path d="M${P2(h1)} Q${P2(p)} ${P2(h1)}" class="ak-band" stroke-width="0.012" fill="none"/>`; o += `<path d="M${P2(h1)} Q${P2(p)} ${P2(add(h1, V(-0.02, 0)))}" class="ak-cable" stroke-width="0.012" fill="none"/>`; break; }
    case 'ellipse': { o += line(V(-0.6, 0.02), V(0.7, 0.02), 'ak-bench-line', 0.05); o += line(V(0.6, 0.02), V(0.55, 1.3), 'ak-propline', 0.03); break; }
    case 'stairs': for (let i = 0; i < 3; i++) o += rect(-0.2 + i * 0.28, 0, 0.28, 0.2 * (i + 1), 'ak-box'); break;
  }
  return o;
}

function drawFigure(P, A, opt = {}) {
  const J = P.J; let o = '';
  const side = A.view === 'side';
  const hl = opt.highlight === false ? [] : (A.highlight || []);
  const sec = opt.highlight === false ? [] : (A.secondary || []);
  // Hintere Gliedmaßen
  const limb = (s, cls) => {
    let r = '';
    r += poly([J['hip_' + s], J['knee_' + s], J['ankle_' + s]], cls, LW);
    r += poly([J['heel_' + s], J['toe_' + s]], cls, LW * 0.8);
    return r;
  };
  const arm = (s, cls) => poly([J['shoulder_' + s], J['elbow_' + s], J['wrist_' + s], J['hand_' + s]], cls, LW * 0.9);
  if (side) {
    o += limb('r', 'ak-far'); o += arm('r', 'ak-far');
    // Rumpf als Kurve (Wirbelsäule)
    o += `<path d="M${P2(J.hip)} Q${P2(add(J.spineMid, mul(sub(J.spineMid, mul(add(J.hip, J.shoulder), 0.5)), 1)))} ${P2(J.shoulder)}" class="ak-ink" stroke-width="${TW}" fill="none"/>`;
    o += line(J.shoulder, J.neck, 'ak-ink', LW * 0.8);
    o += limb('l', 'ak-ink');
    o += circ(J.head, BONES.head, 'ak-head');
    if (sec.length) o += highlightSide(J, sec, 'ak-hi2');
    if (hl.length) o += highlightSide(J, hl, 'ak-hi');
    o += arm('l', 'ak-ink');
    const armHl = hl.filter(m => ['biceps', 'triceps', 'forearms', 'front_delts', 'side_delts', 'rear_delts'].includes(m));
    const armSec = sec.filter(m => ['biceps', 'triceps', 'forearms', 'front_delts', 'side_delts', 'rear_delts'].includes(m));
    if (armSec.length) o += highlightSide(J, armSec, 'ak-hi2');
    if (armHl.length) o += highlightSide(J, armHl, 'ak-hi');
  } else {
    o += `<path d="M${P2(J.hip_l)} L${P2(J.shoulder_l)} L${P2(J.shoulder_r)} L${P2(J.hip_r)} Z" class="ak-torso" stroke-width="${LW * 0.8}"/>`;
    o += line(J.shoulder, J.neck, 'ak-ink', LW * 0.8);
    o += limb('l', 'ak-ink'); o += limb('r', 'ak-ink');
    o += circ(J.head, BONES.head, 'ak-head');
    o += arm('l', 'ak-ink'); o += arm('r', 'ak-ink');
    if (sec.length) o += highlightFront(J, sec, 'ak-hi2');
    if (hl.length) o += highlightFront(J, hl, 'ak-hi');
  }
  return o;
}

function frameSVG(anim, t, opt = {}) {
  const A = expand(anim);
  const P = pose(A, t);
  let o = '';
  for (const pr of A.props || []) o += drawProp(pr, P, A, 'back');
  o += drawFigure(P, A, opt);
  for (const pr of A.props || []) o += drawProp(pr, P, A, 'front');
  return o;
}

const boxCache = new WeakMap();
function fitBox(anim) {
  const A = expand(anim);
  if (boxCache.has(A)) return boxCache.get(A);
  let x0 = Infinity, x1 = -Infinity, y0 = 0, y1 = -Infinity;
  for (let i = 0; i < 24; i++) {
    const P = pose(A, i / 24);
    for (const k of Object.keys(P.J)) { const p = P.J[k]; x0 = Math.min(x0, p.x); x1 = Math.max(x1, p.x); y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y); }
    y1 = Math.max(y1, P.J.head.y + BONES.head);
  }
  for (const pr of A.props || []) {
    const pts = [];
    if (pr.pulley) pts.push(pr.pulley, [-pr.pulley[0], pr.pulley[1]].filter(() => pr.both));
    if (pr.type === 'bench') pts.push([pr.x != null ? pr.x : -0.7, 0], [(pr.x != null ? pr.x : -0.7) + (pr.w || 1.15), 0.5]);
    if (pr.at && Array.isArray(pr.at)) pts.push(pr.at);
    if (pr.pivot) pts.push(pr.pivot);
    if (pr.type === 'box' || pr.type === 'step') pts.push([pr.x, pr.h || 0.5], [pr.x + (pr.w || 0.5), 0]);
    if (pr.type === 'wall') pts.push([pr.x, 2.0]);
    for (const p of pts) if (p && p.length === 2) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); }
  }
  const pad = 0.22;
  x0 -= pad; x1 += pad; y0 -= 0.08; y1 += pad;
  let w = x1 - x0, h = y1 - y0;
  const ratio = 4 / 3;
  if (w / h < ratio) { const nw = h * ratio; x0 -= (nw - w) / 2; w = nw; } else { const nh = w / ratio; y1 += (nh - h); h = nh; }
  const box = { x: x0, y: -y1, w, h, floorX0: x0, floorX1: x0 + w };
  boxCache.set(A, box);
  return box;
}

function svg(anim, t, opt = {}) {
  const b = fitBox(anim);
  return `<svg viewBox="${f3(b.x)} ${f3(b.y)} ${f3(b.w)} ${f3(b.h)}" class="ak-anim" role="img" aria-label="${opt.label || 'Bewegungsanimation'}" xmlns="http://www.w3.org/2000/svg">` +
    `<line x1="${f3(b.x)}" y1="0" x2="${f3(b.x + b.w)}" y2="0" class="ak-floor" stroke-width="0.02"/><g class="ak-g">${frameSVG(anim, t, opt)}</g></svg>`;
}

/* ---------- Abspielen im DOM ---------- */
function mount(el, anim, opt = {}) {
  let speed = opt.speed || 1, playing = opt.autoplay !== false, t0 = null, phase = opt.t || 0, raf = 0, visible = true, dead = false;
  const A = expand(anim);
  el.innerHTML = svg(A, phase, opt);
  const g = el.querySelector('.ak-g');
  const reduce = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce && opt.respectReducedMotion !== false) playing = false;
  const step = now => {
    if (dead) return;
    if (t0 == null) t0 = now;
    phase = (phase + (now - t0) / A.loopMs * speed) % 1; t0 = now;
    g.innerHTML = frameSVG(A, phase, opt);
    raf = requestAnimationFrame(step);
  };
  const run = () => { cancelAnimationFrame(raf); if (playing && visible && !document.hidden) { t0 = null; raf = requestAnimationFrame(step); } };
  let io = null;
  if (typeof IntersectionObserver === 'function') { io = new IntersectionObserver(es => { visible = es[0].isIntersecting; run(); }); io.observe(el); }
  const vis = () => run();
  document.addEventListener('visibilitychange', vis);
  run();
  return {
    play() { playing = true; run(); }, pause() { playing = false; run(); },
    toggle() { playing = !playing; run(); return playing; },
    setSpeed(s) { speed = s; }, get playing() { return playing; },
    destroy() { dead = true; cancelAnimationFrame(raf); io && io.disconnect(); document.removeEventListener('visibilitychange', vis); },
  };
}

/* ---------- Body-Map (vorne / hinten) ---------- */
const MAP = {
  front: {
    neck: [[60, 40, 5, 5]], traps: [[49, 47, 6, 3], [71, 47, 6, 3]],
    upper_chest: [[50, 55, 9, 4], [70, 55, 9, 4]], chest: [[49, 62, 10, 7], [71, 62, 10, 7]],
    front_delts: [[34, 56, 6, 6], [86, 56, 6, 6]], side_delts: [[29, 58, 4, 6], [91, 58, 4, 6]],
    biceps: [[28, 78, 5, 11], [92, 78, 5, 11]], forearms: [[24, 104, 4.5, 12], [96, 104, 4.5, 12]],
    abs: [[60, 88, 8, 17]], obliques: [[48, 92, 4.5, 12], [72, 92, 4.5, 12]],
    hip_flexors: [[52, 117, 4, 5], [68, 117, 4, 5]], quads: [[49, 145, 8, 22], [71, 145, 8, 22]],
    adductors: [[56, 138, 3, 12], [64, 138, 3, 12]], abductors: [[42, 128, 3, 9], [78, 128, 3, 9]],
    calves: [[48, 188, 4, 12], [72, 188, 4, 12]],
  },
  back: {
    neck: [[60, 40, 5, 5]], traps: [[60, 52, 13, 7]], rear_delts: [[34, 57, 6, 6], [86, 57, 6, 6]],
    side_delts: [[29, 58, 4, 6], [91, 58, 4, 6]], upper_back: [[60, 66, 14, 6]],
    lats: [[47, 80, 8, 14], [73, 80, 8, 14]], lower_back: [[60, 100, 7, 9]],
    triceps: [[28, 78, 5, 11], [92, 78, 5, 11]], forearms: [[24, 104, 4.5, 12], [96, 104, 4.5, 12]],
    glutes: [[51, 122, 9, 9], [69, 122, 9, 9]], abductors: [[41, 122, 3, 7], [79, 122, 3, 7]],
    hamstrings: [[50, 150, 7, 19], [70, 150, 7, 19]], adductors: [[57, 140, 2.5, 10], [63, 140, 2.5, 10]],
    calves: [[49, 185, 6, 13], [71, 185, 6, 13]],
  },
};
function silhouette() {
  return `<g class="bm-body"><circle cx="60" cy="24" r="11"/><rect x="55" y="33" width="10" height="9" rx="3"/>
    <path d="M38 47 Q60 40 82 47 L86 60 L80 112 Q60 120 40 112 L34 60 Z"/>
    <rect x="24" y="50" width="11" height="40" rx="5.5"/><rect x="85" y="50" width="11" height="40" rx="5.5"/>
    <rect x="19" y="88" width="10" height="34" rx="5"/><rect x="91" y="88" width="10" height="34" rx="5"/>
    <rect x="40" y="110" width="19" height="62" rx="9"/><rect x="61" y="110" width="19" height="62" rx="9"/>
    <rect x="42" y="168" width="14" height="40" rx="7"/><rect x="64" y="168" width="14" height="40" rx="7"/></g>`;
}
function bodyMap(primary = [], secondary = []) {
  const part = (side, dx) => {
    let o = `<g transform="translate(${dx},0)">` + silhouette();
    for (const [m, shapes] of Object.entries(MAP[side])) {
      const cls = primary.includes(m) ? 'bm-p' : secondary.includes(m) ? 'bm-s' : 'bm-o';
      for (const [cx, cy, rx, ry] of shapes) o += `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" class="${cls}"/>`;
    }
    o += `<text x="60" y="226" text-anchor="middle" class="bm-t">${side === 'front' ? 'Vorne' : 'Hinten'}</text></g>`;
    return o;
  };
  return `<svg viewBox="0 0 250 232" class="bodymap" role="img" aria-label="Beanspruchte Muskeln">${part('front', 0)}${part('back', 130)}</svg>`;
}

/* ====================================================================
   Bewegungs-Templates: eine Übung = Template + Parameter + Equipment
   ==================================================================== */
const K = (t, angles, extra = {}) => Object.assign({ t, easing: 'easeInOut', angles }, extra);
const STAND = { flatFeet: true, anchor: { joint: 'toe_l', at: [0.15, 0] } };
const hang = b => b; // Arme senkrecht nach unten: Schulterwinkel = Rumpfneigung
function cycle(top, bottom, o = {}) {
  // Standardtempo: 0 -> bottom (exzentrisch, 55 %) -> Pause -> top
  const d = o.down != null ? o.down : 0.5, p = o.pause || 0;
  const k = [K(0, top, o.topExtra), K(d, bottom, o.bottomExtra)];
  if (p) k.push(K(Math.min(0.95, d + p), bottom, o.bottomExtra));
  k.push(K(1, top, o.topExtra));
  return k;
}
function solveBody(base, anchor, joint, wantY, lo, hi, flat) {
  // Rumpfwinkel so wählen, dass ein Gelenk eine Zielhöhe erreicht (z. B. Schulterhöhe im Liegestütz)
  let best = lo, bestErr = Infinity;
  for (let b = lo; b <= hi; b += 0.5) {
    const P = fkSide(Object.assign({}, DEF_SIDE, base, { body: b }), { flatFeet: flat });
    const y = P.J[joint].y - P.J[anchor.joint].y + anchor.at[1];
    const err = Math.abs(y - wantY);
    if (err < bestErr) { bestErr = err; best = b; }
  }
  return best;
}
function shoulderX(base, anchor, flat) {
  const P = fkSide(Object.assign({}, DEF_SIDE, base), { flatFeet: flat });
  return P.J.shoulder.x - P.J[anchor.joint].x + anchor.at[0];
}
function chestPad(base, anchor) {
  // Polster einer Schrägbank unter der Brust: parallel zum Rumpf, auf der Vorderseite
  const P = fkSide(Object.assign({}, DEF_SIDE, base), { flatFeet: true });
  const sh = sub(V(anchor.at[0], anchor.at[1]), P.J[anchor.joint]);
  const a = add(add(add(P.J.hip, sh), mul(P.f, 0.14)), mul(P.u, 0.05)), b = add(add(add(P.J.shoulder, sh), mul(P.f, 0.14)), mul(P.u, -0.02));
  const d = norm(sub(a, b)); const foot = add(a, mul(d, a.y / Math.max(0.2, -d.y) * 0.55));
  return [{ type: 'pad', a: [b.x, b.y], b: [a.x, a.y], w: 0.08 }, { type: 'pad', a: [a.x, a.y], b: [foot.x, Math.max(0, foot.y)], w: 0.03 }];
}
const barProp = (prop, at) => prop && prop !== 'none' ? [{ type: prop, at: at || 'hands' }] : [];

const TEMPLATES = {
  /* Kniebeugen-Familie */
  squat(p) {
    const style = p.style || 'back';
    const leanMap = { back: 38, low_bar: 46, front: 16, goblet: 20, zercher: 22, bodyweight: 28, overhead: 10, smith: 22, hack: -25, belt: 18, box: 40, cyclist: 12, deep: 34, wall: 0, pause: 38, sumo: 14 };
    const lean = p.lean != null ? p.lean : leanMap[style] || 30;
    const thigh = p.thigh != null ? p.thigh : (style === 'box' ? 85 : style === 'wall' ? 90 : style === 'deep' || style === 'cyclist' || style === 'front' || style === 'goblet' || style === 'overhead' ? 102 : 92);
    const shank = p.shank != null ? p.shank : (style === 'cyclist' ? -45 : style === 'hack' ? -30 : style === 'wall' ? 0 : style === 'front' || style === 'goblet' || style === 'overhead' ? -38 : -34);
    const topLean = style === 'hack' ? -25 : 3;
    const top = { body: topLean, hip: topLean + 3, knee: 3 };
    const bot = { body: lean, hip: lean + thigh, knee: thigh - shank };
    if (style === 'cyclist') { top.heel = bot.heel = 18; }
    const arms = {
      back: [[-0.13, -0.15], '-y'], low_bar: [[-0.16, -0.18], '-y'], pause: [[-0.13, -0.15], '-y'], box: [[-0.13, -0.15], '-y'], smith: [[-0.13, -0.15], '-y'],
      front: [[0.19, -0.03], 'f'], goblet: [[0.2, -0.1], '-u'], zercher: [[0.28, -0.24], '-u'], belt: [[0.35, -0.2], '-u'], cyclist: [[0.2, -0.1], '-u'],
    }[style];
    const c = Object.assign({}, STAND);
    const props = [];
    const kf = cycle(top, bot, { down: 0.55, pause: style === 'pause' ? 0.15 : 0 });
    if (arms) {
      c.ik = { arm: { frame: 'body', bend: arms[1] } };
      kf.forEach(k => { k.targets = { arm: arms[0] }; });
    } else if (style === 'overhead') { kf.forEach(k => { k.angles.shoulder = 172 + k.angles.body; k.angles.elbow = 0; }); }
    else if (style === 'hack') { kf.forEach(k => { k.angles.shoulder = 20; k.angles.elbow = 120; }); }
    else { kf.forEach(k => { k.angles.shoulder = 90 + k.angles.body; k.angles.elbow = 0; }); }
    if (['back', 'low_bar', 'pause', 'box', 'smith'].includes(style)) props.push({ type: 'barbell', at: 'back' });
    if (style === 'front') props.push({ type: 'barbell', at: 'front' });
    if (style === 'zercher') props.push({ type: 'barbell', at: 'hands' });
    if (style === 'overhead') props.push({ type: 'barbell', at: 'hands' });
    if (style === 'goblet') props.push({ type: p.prop || 'dumbbell', at: 'hands' });
    if (style === 'smith') props.push({ type: 'smith', x: -0.3 });
    if (style === 'box') props.push({ type: 'box', x: -0.55, w: 0.4, h: 0.45 });
    if (style === 'wall') props.push({ type: 'wall', x: -0.42 });
    if (style === 'hack') props.push({ type: 'pad', a: [-0.55, 0.35], b: [-0.05, 1.5] });
    if (style === 'belt') props.push({ type: 'band', from: 'hip', pulley: [0.0, 0.05] }, { type: 'platform', a: [-0.3, 0.02], b: [0.6, 0.02] });
    if (style === 'cyclist') props.push({ type: 'platform', a: [-0.05, 0.03], b: [0.25, 0.08] });
    if (p.prop === 'kettlebell' && style !== 'goblet') props.push({ type: 'kettlebell' });
    if (style === 'wall' || p.hold) return { view: 'side', loopMs: 4000, constraints: c, props, keyframes: [K(0, bot), K(0.5, Object.assign({}, bot, { body: bot.body + 1 })), K(1, bot)].map(k => Object.assign(k, { targets: kf[0].targets })) };
    return { view: 'side', loopMs: style === 'pause' ? 4200 : 3200, constraints: c, props, keyframes: kf };
  },
  /* Einbeinig / Ausfallschritte */
  lunge(p) {
    const style = p.style || 'forward';
    const stride = p.stride || 0.78;
    const backTarget = style === 'bulgarian' ? [0.15 - stride - 0.15, 0.52] : [0.15 - stride, 0.07];
    const top = { body: 2, hip_l: 25, knee_l: 20, hip_r: -18, knee_r: 15, heel_r: 0 };
    const bot = { body: style === 'bulgarian' ? 12 : 6, hip_l: 95, knee_l: 100, hip_r: -5, knee_r: 90 };
    const c = Object.assign({}, STAND, { ik: { leg_r: { frame: 'world', bend: '-y' } } });
    const kf = cycle(top, bot, { down: 0.5 });
    kf.forEach(k => { k.targets = { leg_r: backTarget }; k.angles.shoulder = k.angles.body; });
    const props = [];
    if (p.prop === 'dumbbell') props.push({ type: 'dumbbell' });
    if (p.prop === 'barbell') { props.push({ type: 'barbell', at: 'back' }); c.ik.arm = { frame: 'body', bend: '-y' }; kf.forEach(k => { k.targets.arm = [-0.13, -0.15]; }); }
    if (style === 'bulgarian') props.push({ type: 'bench', x: backTarget[0] - 0.35, w: 0.5, h: 0.45 });
    if (style === 'deficit') props.push({ type: 'platform', a: [-0.1, 0.07], b: [0.4, 0.07] });
    return { view: 'side', loopMs: 3200, constraints: c, props, keyframes: kf };
  },
  step_up(p) {
    const box = { type: 'box', x: 0.0, w: 0.45, h: 0.45 };
    const c = { flatFeet: true, anchor: { joint: 'toe_l', at: [0.4, 0.45] }, ik: { leg_r: { frame: 'world', bend: 'x' } } };
    const low = { body: 12, hip_l: 85, knee_l: 95 }, high = { body: 2, hip_l: 2, knee_l: 2 };
    const kf = [K(0, low, { targets: { leg_r: [-0.25, 0.07] } }), K(0.45, high, { targets: { leg_r: [0.2, 0.55] } }), K(0.6, high, { targets: { leg_r: [0.2, 0.55] } }), K(1, low, { targets: { leg_r: [-0.25, 0.07] } })];
    kf.forEach(k => { k.angles.shoulder = k.angles.body; });
    return { view: 'side', loopMs: 3200, constraints: c, props: [box, ...(p.prop ? [{ type: p.prop }] : [])], keyframes: kf };
  },
  single_leg_squat(p) {
    const style = p.style || 'pistol';
    const c = Object.assign({}, STAND);
    if (style === 'pistol') {
      const top = { body: 3, hip_l: 3, knee_l: 3, hip_r: 30, knee_r: 0, shoulder: 95, elbow: 0 };
      const bot = { body: 38, hip_l: 145, knee_l: 148, hip_r: 125, knee_r: 0, shoulder: 125, elbow: 0 };
      return { view: 'side', loopMs: 3600, constraints: c, keyframes: cycle(top, bot, { down: 0.55 }) };
    }
    if (style === 'shrimp') {
      const top = { body: 3, hip_l: 3, knee_l: 3, hip_r: -15, knee_r: 120, shoulder: 95 };
      const bot = { body: 35, hip_l: 125, knee_l: 135, hip_r: 0, knee_r: 145, shoulder: 120 };
      return { view: 'side', loopMs: 3600, constraints: c, keyframes: cycle(top, bot, { down: 0.55 }) };
    }
    // Sissy-Squat
    const top = { body: -5, hip: -5, knee: 5, shoulder: 80 };
    const bot = { body: -45, hip: -10, knee: 105, heel: 35, shoulder: 100 };
    return { view: 'side', loopMs: 3600, constraints: c, keyframes: cycle(top, bot, { down: 0.55 }), props: [{ type: 'wall', x: 0.55, h: 1.4 }] };
  },
  lateral_lunge(p) {
    const c = { anchor: { joint: 'toe_l', at: [-0.55, 0] }, ik: { leg_r: { frame: 'world', bend: 'x' } } };
    const top = { hipAbd_l: 22, hipAbd_r: 22, abd: 8 };
    const bot = { hipAbd_l: 32, hipAbd_r: 10, hipFlex_r: 60, fold: 30, abd: 15, armFwd: 70 };
    const kf = cycle(top, bot, { down: 0.5 });
    kf.forEach(k => { k.targets = { leg_r: [0.62, 0.07] }; });
    return { view: 'front', loopMs: 3200, constraints: c, props: barProp(p.prop), keyframes: kf };
  },
  /* Hüftbeuge-Familie */
  hinge(p) {
    const style = p.style || 'rdl';
    const S = {
      deadlift: [62, 72, -12], sumo: [42, 62, -14], rdl: [72, 14, -8], stiff: [82, 6, -3], trap: [52, 72, -16], rack_pull: [42, 25, -10],
      good_morning: [72, 10, -10], single_leg: [80, 12, -10], swing: [62, 28, -14], pull_through: [62, 22, -12], kb_deadlift: [58, 60, -12],
    }[style] || [70, 15, -8];
    const [lean, thigh, shank] = S;
    const top = { body: 0, hip: 0, knee: 2 };
    const bot = { body: lean, hip: lean + thigh, knee: thigh - shank };
    const c = Object.assign({}, STAND);
    const props = [];
    let kf;
    if (style === 'single_leg') {
      top.hip_r = 0; bot.hip_r = lean - 90 + 5; bot.knee_r = 0; top.knee_r = 0;
      bot.hip_l = lean + thigh; top.hip_l = 0;
      kf = cycle(top, bot, { down: 0.5 });
      kf.forEach(k => { k.angles.shoulder = k.angles.body; k.angles.elbow = 0; });
      props.push({ type: p.prop || 'dumbbell' });
      return { view: 'side', loopMs: 3400, constraints: c, props, keyframes: kf };
    }
    if (style === 'swing' || style === 'pull_through') {
      const american = p.american;
      const hi = Object.assign({}, top, { body: -4, hip: -4, shoulder: american ? 176 : 86, elbow: 0 });
      const lo = Object.assign({}, bot, { shoulder: lean - 30, elbow: 0 });
      if (style === 'pull_through') { hi.shoulder = 0; lo.shoulder = lean - 25; }
      kf = [K(0, hi, { easing: 'easeIn' }), K(0.5, lo, { easing: 'easeOut' }), K(1, hi)];
      if (style === 'pull_through') props.push({ type: 'cable', pulley: [-0.9, 0.15] });
      else props.push({ type: 'kettlebell' });
      return { view: 'side', loopMs: 1600, constraints: c, props, keyframes: kf };
    }
    if (['deadlift', 'sumo', 'trap', 'kb_deadlift'].includes(style)) {
      // Oberschenkelwinkel so lösen, dass die Hantel am Boden aufliegt (Handgelenk = Scheibenradius)
      const want = style === 'kb_deadlift' ? 0.2 : 0.24; let best = thigh, err = 9;
      for (let th = 30; th <= 110; th += 0.5) {
        const t = { body: lean, hip: lean + th, knee: th - shank, shoulder: lean, elbow: 0 };
        const P = fkSide(Object.assign({}, DEF_SIDE, t), { flatFeet: true });
        const y = P.J.wrist_l.y - P.J.toe_l.y; if (Math.abs(y - want) < err) { err = Math.abs(y - want); best = th; }
      }
      bot.hip = lean + best; bot.knee = best - shank;
    }
    kf = cycle(top, bot, { down: style === 'deadlift' || style === 'trap' || style === 'sumo' || style === 'rack_pull' ? 0.45 : 0.55 });
    if (style === 'good_morning') {
      c.ik = { arm: { frame: 'body', bend: '-y' } };
      kf.forEach(k => { k.targets = { arm: [-0.13, -0.15] }; });
      props.push({ type: 'barbell', at: 'back' });
    } else {
      kf.forEach(k => { k.angles.shoulder = k.angles.body; k.angles.elbow = 0; k.angles.spine = 0; });
      props.push({ type: p.prop || (style === 'trap' ? 'trap_bar' : 'barbell') });
      if (style === 'rack_pull') props.push({ type: 'rack', x: 0.6, h: 0.6 });
    }
    return { view: 'side', loopMs: 3200, constraints: c, props, keyframes: kf };
  },
  hyperextension(p) {
    const style = p.style || 'hyper';
    if (style === 'reverse') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 1.0] } };
      const down = { body: 90, hip: 88, knee: 5, ankle: 30, shoulder: 150, elbow: 20 }, up = { body: 90, hip: -10, knee: 0, ankle: 30, shoulder: 150, elbow: 20 };
      return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'pad', a: [0.05, 0.98], b: [0.75, 0.98], w: 0.08 }, { type: 'wall', x: 0.75, h: 0.98 }], keyframes: cycle(down, up, { down: 0.45 }) };
    }
    if (style === 'ghr' || style === 'nordic') {
      const h = style === 'nordic' ? 0.06 : 0.75;
      const c = { flatFeet: false, anchor: { joint: 'knee_l', at: [0, h] } };
      const up = { body: 0, hip: 0, knee: 92, ankle: 20, shoulder: 30, elbow: 120 }, dn = { body: style === 'nordic' ? 78 : 88, hip: style === 'nordic' ? 0 : 0, knee: style === 'nordic' ? 14 : 2, ankle: 20, shoulder: 120, elbow: 60 };
      const props = style === 'ghr' ? [{ type: 'pad', a: [-0.1, h - 0.05], b: [0.1, h - 0.05], w: 0.12 }, { type: 'pad', a: [-0.5, h + 0.02], b: [-0.45, h + 0.15], w: 0.08 }] : [{ type: 'pad', a: [-0.5, 0.07], b: [-0.45, 0.16], w: 0.06 }];
      return { view: 'side', loopMs: 4000, constraints: c, props, keyframes: cycle(up, dn, { down: 0.6 }) };
    }
    const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 1.0] } };
    const top = { body: 45, hip: 0, knee: 0, ankle: 10, shoulder: 30, elbow: 140 }, bot = { body: 140, hip: 92, spine: 10, knee: 0, ankle: 10, shoulder: 30, elbow: 140 };
    return { view: 'side', loopMs: 3200, constraints: c, props: [{ type: 'hyper' }], keyframes: cycle(top, bot, { down: 0.5 }) };
  },
  bridge(p) {
    const style = p.style || 'bridge';
    const thrust = style === 'hip_thrust';
    const c = { flatFeet: true, anchor: { joint: 'toe_l', at: [0.55, 0] }, ik: {} };
    const down = { body: thrust ? -110 : -90, hip: thrust ? 85 : 55, knee: 95, shoulder: 8, elbow: 5 };
    const up = { body: thrust ? -88 : -60, hip: 0, knee: 90, shoulder: 8, elbow: 5 };
    if (thrust) {
      c.anchor = { joint: 'toe_l', at: [0.65, 0] };
      down.body = solveBody(Object.assign({}, down), c.anchor, 'shoulder', 0.48, -150, -60, true);
      up.body = solveBody(Object.assign({}, up), c.anchor, 'shoulder', 0.48, -150, -60, true);
    } else {
      down.body = solveBody(Object.assign({}, down), c.anchor, 'hip', 0.1, -150, -60, true);
      up.body = solveBody(Object.assign({}, up), c.anchor, 'shoulder', 0.1, -150, -40, true);
    }
    if (p.single) { down.hip_r = down.hip; up.hip_r = up.hip + 5; down.knee_r = 0; up.knee_r = 0; }
    if (style === 'frog') { down.hip = 40; down.knee = 120; up.knee = 120; }
    const props = [];
    if (thrust) props.push({ type: 'bench', x: -1.05, w: 0.6, h: 0.42 });
    if (p.prop === 'barbell') props.push({ type: 'barbell', at: [0, 0] });
    const kf = cycle(down, up, { down: 0.45, pause: 0.1 });
    if (p.prop === 'barbell') { kf.forEach(k => { k.props = { barOnHip: 1 }; }); props.pop(); props.push({ type: 'barbell', at: 'hip' }); }
    return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: kf };
  },
  /* Drücken horizontal */
  horizontal_press(p) {
    const pos = p.pos || 'bench';
    const prop = p.prop || 'barbell';
    if (pos === 'pushup' || pos === 'pushup_incline' || pos === 'pushup_decline' || pos === 'pseudo_planche') {
      const feetH = pos === 'pushup_decline' ? 0.45 : 0;
      const handH = pos === 'pushup_incline' ? 0.45 : 0;
      const anchor = { joint: 'toe_l', at: [-0.95, feetH] };
      const base = { hip: 0, knee: 0, ankle: 10, neck: -10 };
      const topY = handH + 0.64, botY = handH + 0.2;
      const bTop = solveBody(base, anchor, 'shoulder', topY, 20, 140, false);
      const bBot = solveBody(base, anchor, 'shoulder', botY, 20, 140, false);
      let hx = shoulderX(Object.assign({}, base, { body: bTop }), anchor, false) + 0.02;
      if (pos === 'pseudo_planche') hx -= 0.24;
      const c = { flatFeet: false, anchor, ik: { arm: { frame: 'world', bend: '-x' } } };
      const tg = { arm: [hx, handH + 0.05] };
      const props = [];
      if (pos === 'pushup_incline') props.push({ type: 'box', x: hx - 0.25, w: 0.5, h: 0.45 });
      if (pos === 'pushup_decline') props.push({ type: 'box', x: -1.2, w: 0.5, h: 0.45 });
      return { view: 'side', loopMs: 2600, constraints: c, props, keyframes: cycle(Object.assign({}, base, { body: bTop }), Object.assign({}, base, { body: bBot }), { down: 0.55, topExtra: { targets: tg }, bottomExtra: { targets: tg } }) };
    }
    if (pos === 'dip' || pos === 'bench_dip' || pos === 'ring_dip') {
      if (pos === 'bench_dip') {
        const c = { flatFeet: true, anchor: { joint: 'wrist_l', at: [-0.1, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } };
        const top = { body: 0, hip: 85, shoulder: -10, elbow: 0 }, bot = { body: 8, hip: 85, shoulder: -68, elbow: 95 };
        const kf = cycle(top, bot, { down: 0.55 });
        kf.forEach(k => { k.targets = { leg: [0.85, 0.07] }; });
        return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'bench', x: -0.65, w: 0.6, h: 0.45 }], keyframes: kf };
      }
      const chest = p.focus === 'chest';
      const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: [0, 1.25] } };
      const top = { body: chest ? 15 : 2, hip: chest ? 25 : 10, knee: 75, ankle: 20, shoulder: chest ? 5 : -5, elbow: 3 };
      const bot = { body: chest ? 30 : 10, hip: chest ? 40 : 20, knee: 80, ankle: 20, shoulder: chest ? -50 : -60, elbow: 95 };
      const props = pos === 'ring_dip' ? [{ type: 'rings', top: 2.6 }] : [{ type: 'dip_bars', at: [0, 1.22] }];
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: cycle(top, bot, { down: 0.55 }) };
    }
    if (pos === 'machine' || pos === 'machine_incline') {
      const inc = pos === 'machine_incline';
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.5] }, ik: { leg: { frame: 'world', bend: 'y' }, arm: { frame: 'shoulder', bend: '-y' } } };
      const a = { body: -10, hip: 80 };
      const kf = cycle(a, a, { down: 0.55 });
      kf[0].targets = kf[2].targets = { leg: [0.45, 0.07], arm: inc ? [0.42, 0.3] : [0.52, -0.06] };
      kf[1].targets = { leg: [0.45, 0.07], arm: inc ? [0.2, -0.02] : [0.18, -0.1] };
      return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'machine', seat: [-0.05, 0.47], back: [-0.2, 0.5, -0.32, 1.25] }], keyframes: kf };
    }
    if (pos === 'svend' || pos === 'landmine') {
      const c = Object.assign({}, STAND, { ik: { arm: { frame: 'shoulder', bend: '-y' } } });
      const a = { body: pos === 'landmine' ? 12 : 2, hip_l: pos === 'landmine' ? 20 : 0, knee_l: pos === 'landmine' ? 20 : 3, hip_r: pos === 'landmine' ? -15 : 0, knee_r: 10 };
      const kf = cycle(a, a, { down: 0.5 });
      const start = pos === 'landmine' ? [0.19, -0.07] : [0.18, -0.14], end = pos === 'landmine' ? [0.42, 0.38] : [0.55, -0.12];
      kf[0].targets = kf[2].targets = { arm: start }; kf[1].targets = { arm: end };
      [kf[0], kf[1], kf[2]] = [K(0, a, { targets: { arm: start } }), K(0.45, a, { targets: { arm: end } }), K(1, a, { targets: { arm: start } })];
      const props = pos === 'landmine' ? [{ type: 'landmine', pivot: [1.6, 0.02] }] : [{ type: 'plate' }];
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: kf };
    }
    // Liegend: flach, schräg, negativ, Boden
    const body = { bench: -90, incline: -58, decline: -108, floor: -90 }[pos] || -90;
    const seatH = pos === 'floor' ? 0.12 : 0.48;
    const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, seatH] }, ik: { arm: { frame: 'body', bend: pos === 'floor' ? '-f' : '-f' }, leg: { frame: 'world', bend: 'y' } } };
    const close = p.grip === 'close';
    const topT = pos === 'incline' ? [0.5, 0.22] : pos === 'decline' ? [0.55, -0.1] : [0.56, 0.0];
    const botT = pos === 'incline' ? [0.15, 0.0] : pos === 'decline' ? [0.15, -0.14] : [0.15, close ? -0.15 : -0.1];
    const a = { body, hip: pos === 'floor' ? 60 : -10, knee: 80, neck: 0 };
    const legT = pos === 'floor' ? [0.55, 0.07] : pos === 'decline' ? [0.35, 0.65] : [0.5, 0.07];
    const kf = [K(0, a, { targets: { arm: topT, leg: legT } }), K(0.55, a, { targets: { arm: botT, leg: legT } }), K(1, a, { targets: { arm: topT, leg: legT } })];
    const props = [];
    if (pos === 'bench') props.push({ type: 'bench', x: -0.75, w: 1.15, h: 0.45 });
    if (pos === 'incline') props.push({ type: 'bench', x: -0.45, w: 0.6, h: 0.45, angle: 32, pivot: -0.15, backLen: 0.85 });
    if (pos === 'decline') props.push({ type: 'pad', a: [0.25, 0.62], b: [-0.9, 0.25], w: 0.07 });
    if (prop === 'smith') props.push({ type: 'smith', x: 0.55 }, { type: 'barbell' });
    else if (prop !== 'none') props.push({ type: prop });
    return { view: 'side', loopMs: 3000, constraints: c, props, keyframes: kf };
  },
  pullover(p) {
    const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } };
    const a = { body: -90, hip: -10, knee: 80, shoulder: 95, elbow: 15 }, b = { body: -90, hip: -10, knee: 80, shoulder: 175, elbow: 20 };
    const kf = cycle(a, b, { down: 0.55 });
    kf.forEach(k => { k.targets = { leg: [0.5, 0.07] }; });
    return { view: 'side', loopMs: 3200, constraints: c, props: [{ type: 'bench', x: -0.75, w: 1.15, h: 0.45 }, { type: p.prop || 'dumbbell' }], keyframes: kf };
  },
  /* Fliegende / Crossover (Frontansicht) */
  fly(p) {
    const pos = p.pos || 'bench';
    if (pos === 'bench' || pos === 'incline') {
      // Draufsicht auf die Bank (Frontansicht gedreht)
      const c = { anchor: { joint: 'hip', at: [0, 0] } };
      const open = { turn: -90, abd: 90, armFwd: 15, elbow: 18 }, close = { turn: -90, abd: 90, armFwd: 85, elbow: 8 };
      return { view: 'front', loopMs: 3000, constraints: c, props: [{ type: 'pad', a: [-0.15, 0], b: [0.75, 0], w: 0.38 }, { type: p.prop || 'dumbbell' }], keyframes: cycle(close, open, { down: 0.55 }) };
    }
    const c = { anchor: { joint: 'toe_l', at: [-0.1, 0] } };
    const P = {
      cable_high: [{ abd: 120, armFwd: 10, elbow: 15 }, { abd: 18, armFwd: 35, elbow: 10 }, [0.95, 2.05]],
      cable_low: [{ abd: 35, armFwd: 15, elbow: 15 }, { abd: 75, armFwd: 70, elbow: 10 }, [0.95, 0.15]],
      cable_mid: [{ abd: 88, armFwd: 5, elbow: 15 }, { abd: 88, armFwd: 82, elbow: 10 }, [0.95, 1.35]],
      machine: [{ abd: 88, armFwd: 5, elbow: 20 }, { abd: 88, armFwd: 80, elbow: 20 }, null],
      reverse_machine: [{ abd: 88, armFwd: 80, elbow: 10 }, { abd: 88, armFwd: 5, elbow: 10 }, null],
      reverse_cable: [{ abd: 85, armFwd: 80, elbow: 10 }, { abd: 92, armFwd: 5, elbow: 10 }, [0.95, 1.4]],
      pull_apart: [{ abd: 85, armFwd: 85, elbow: 0 }, { abd: 90, armFwd: 0, elbow: 0 }, null],
    }[pos];
    const seated = pos === 'machine' || pos === 'reverse_machine';
    const base = seated ? { hipFlex: 80, knee: 0, shankFwd: 0 } : { hipAbd: 6 };
    const s = Object.assign({}, base, P[0]), e = Object.assign({}, base, P[1]);
    if (seated) { c.anchor = { joint: 'hip_l', at: [-0.1, 0.5] }; }
    const props = [];
    if (P[2]) props.push({ type: 'cable', pulley: P[2], both: true });
    if (pos === 'pull_apart') props.push({ type: 'band', from: 'hand_l', pulley: [0, 0], grip: false });
    if (seated) props.push({ type: 'machine', seat: [0, 0.47], frame: 0.55 });
    const reverse = pos.startsWith('reverse') || pos === 'pull_apart';
    const kf = reverse ? cycle(s, e, { down: 0.45 }) : cycle(s, e, { down: 0.45 });
    if (pos === 'pull_apart') { kf.forEach(k => { k.props = {}; }); props.length = 0; props.push({ type: 'stick' }); }
    return { view: 'front', loopMs: 2800, constraints: c, props, keyframes: kf };
  },
  /* Drücken vertikal */
  vertical_press(p) {
    const pos = p.pos || 'standing';
    if (pos === 'handstand') {
      const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: [0, 0.05] } };
      const top = { body: 178, hip: 2, knee: 0, ankle: 30, shoulder: 178, elbow: 0, neck: -20 }, bot = { body: 170, hip: 4, knee: 0, ankle: 30, shoulder: 140, elbow: 105, neck: -20 };
      return { view: 'side', loopMs: 3400, constraints: c, props: [{ type: 'wall', x: -0.4, h: 2.4 }], keyframes: cycle(top, bot, { down: 0.55 }) };
    }
    if (pos === 'pike') {
      const anchor = { joint: 'toe_l', at: [-0.7, 0] };
      const c = { flatFeet: false, anchor, ik: { arm: { frame: 'world', bend: '-x' } } };
      const top = { body: 125, hip: 95, knee: 0, ankle: 40, neck: -30 }, bot = { body: 150, hip: 105, knee: 0, ankle: 40, neck: -30 };
      const hx = shoulderX(top, anchor, false) + 0.25;
      const kf = cycle(top, bot, { down: 0.55, topExtra: { targets: { arm: [hx, 0.05] } }, bottomExtra: { targets: { arm: [hx, 0.05] } } });
      return { view: 'side', loopMs: 2800, constraints: c, keyframes: kf };
    }
    const seated = pos === 'seated' || pos === 'machine';
    const c = seated ? { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' }, arm: { frame: 'body', bend: 'f' } } } : Object.assign({}, STAND, { ik: { arm: { frame: 'body', bend: pos === 'arnold' ? '-y' : 'f' } } });
    const a = seated ? { body: -6, hip: 85, knee: 85 } : { body: 0, hip: 0, knee: 2 };
    const rack = pos === 'arnold' ? [0.2, -0.08] : [0.18, -0.05], over = [0.03, 0.56];
    let kf;
    if (pos === 'push_press') {
      const dip = Object.assign({}, a, { body: 4, hip: 24, knee: 28 });
      kf = [K(0, a, { targets: { arm: rack } }), K(0.25, dip, { targets: { arm: rack } }), K(0.45, a, { targets: { arm: over }, easing: 'easeOut' }), K(0.65, a, { targets: { arm: over } }), K(1, a, { targets: { arm: rack } })];
    } else kf = [K(0, a, { targets: { arm: over } }), K(0.55, a, { targets: { arm: rack } }), K(1, a, { targets: { arm: over } })];
    if (seated) kf.forEach(k => { k.targets.leg = [0.45, 0.07]; });
    if (p.single) { c.ik = Object.assign({}, c.ik); c.ik.arm_l = c.ik.arm; delete c.ik.arm; kf.forEach(k => { k.targets.arm_l = k.targets.arm; delete k.targets.arm; k.angles.shoulder_r = 10; k.angles.elbow_r = 90; }); }
    const props = [];
    if (pos === 'landmine') { props.push({ type: 'landmine', pivot: [1.5, 0.02] }); kf.forEach(k => { if (k.targets.arm_l) k.targets.arm_l = k.targets.arm_l[1] > 0.3 ? [0.36, 0.4] : [0.19, -0.05]; }); }
    else if (pos === 'machine') props.push({ type: 'machine', seat: [-0.05, 0.45], back: [-0.15, 0.5, -0.2, 1.3], frame: -0.35 });
    else if (seated) props.push({ type: 'bench', x: -0.4, w: 0.55, h: 0.45, angle: 85, pivot: -0.2, backLen: 0.8 });
    if (pos !== 'landmine' && pos !== 'machine') props.push({ type: p.prop || 'barbell' });
    return { view: 'side', loopMs: 3000, constraints: c, props, keyframes: kf };
  },
  /* Ziehen horizontal */
  horizontal_pull(p) {
    const pos = p.pos || 'bent';
    if (pos === 'inverted' || pos === 'ring_row') {
      const bar = [0.0, 1.05];
      const anchor = { joint: 'heel_l', at: [-1.35, 0] };
      const c = { flatFeet: false, anchor, ik: { arm: { frame: 'world', bend: '-x' } } };
      const base = { hip: 0, knee: 0, ankle: 55 };
      const bBot = solveBody(base, anchor, 'shoulder', bar[1] - 0.58, -89, -40, false);
      const bTop = solveBody(base, anchor, 'shoulder', bar[1] - 0.16, -89, -30, false);
      const kf = cycle(Object.assign({}, base, { body: bBot }), Object.assign({}, base, { body: bTop }), { down: 0.45, topExtra: { targets: { arm: bar } }, bottomExtra: { targets: { arm: bar } } });
      return { view: 'side', loopMs: 2800, constraints: c, props: pos === 'ring_row' ? [{ type: 'rings', top: 2.4 }] : [{ type: 'bar', at: bar }], keyframes: kf };
    }
    if (pos === 'cable_seated' || pos === 'machine' || pos === 'chest_machine') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, pos === 'cable_seated' ? 0.32 : 0.48] }, ik: { leg: { frame: 'world', bend: 'y' }, arm: { frame: 'body', bend: '-f' } } };
      const s = { body: pos === 'cable_seated' ? 14 : 4, hip: 85 }, e = { body: -4, hip: 85 };
      const reach = [0.56, -0.08], pull = [-0.04, -0.3];
      const leg = pos === 'cable_seated' ? [0.75, 0.3] : [0.45, 0.07];
      const kf = [K(0, s, { targets: { arm: reach, leg } }), K(0.4, e, { targets: { arm: pull, leg } }), K(0.55, e, { targets: { arm: pull, leg } }), K(1, s, { targets: { arm: reach, leg } })];
      const props = pos === 'cable_seated' ? [{ type: 'cable', pulley: [1.05, 0.3] }, { type: 'platform', a: [0.68, 0.15], b: [0.82, 0.45] }, { type: 'bench', x: -0.4, w: 0.8, h: 0.3 }]
        : [{ type: 'machine', seat: [-0.05, 0.45], frame: 0.75, frameH: 1.6 }, { type: 'pad', a: [0.32, 0.8], b: [0.32, 1.25], w: 0.06 }];
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: kf };
    }
    if (pos === 'face_pull' || pos === 'cable_row_standing') {
      const c = Object.assign({}, STAND, { ik: { arm: { frame: 'shoulder', bend: pos === 'face_pull' ? 'y' : '-x' } } });
      const a = { body: -3, hip: -3, knee: 8 };
      const s = pos === 'face_pull' ? [0.56, 0.1] : [0.56, -0.1], e = pos === 'face_pull' ? [0.16, 0.1] : [0.04, -0.3];
      const kf = [K(0, a, { targets: { arm: s } }), K(0.4, a, { targets: { arm: e } }), K(0.55, a, { targets: { arm: e } }), K(1, a, { targets: { arm: s } })];
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'cable', pulley: pos === 'face_pull' ? [1.1, 1.65] : [1.1, 1.2] }], keyframes: kf };
    }
    // Vorgebeugt: Langhantel, Kurzhantel, T-Bar, Pendlay, einarmig, brustgestützt, Meadows
    const lean = { bent: 50, pendlay: 82, one_arm: 75, chest_supported: 45, t_bar: 45, meadows: 60, kb: 55 }[pos] || 50;
    const c = Object.assign({}, STAND, { ik: { arm_l: { frame: 'shoulder', bend: '-x' } } });
    const a = { body: lean, hip: lean + 15, knee: 22 };
    const hangT = [0.02, -0.6], pullT = pos === 'pendlay' ? [-0.05, -0.18] : [-0.16, -0.3];
    const props = [];
    let kf = [K(0, a, { targets: { arm_l: hangT } }), K(0.4, a, { targets: { arm_l: pullT } }), K(0.55, a, { targets: { arm_l: pullT } }), K(1, a, { targets: { arm_l: hangT } })];
    if (pos === 'one_arm') {
      c.anchor = { joint: 'toe_l', at: [0.15, 0] };
      a.hip_r = lean + 60; a.knee_r = 100;
      kf.forEach(k => { k.angles.shoulder_r = lean + 5; k.angles.elbow_r = 0; });
      props.push({ type: 'bench', x: 0.05, w: 0.8, h: 0.45 }, { type: 'dumbbell', one: 'l' });
    } else if (pos === 'chest_supported') {
      c.anchor = { joint: 'toe_l', at: [-0.3, 0] };
      props.push(...chestPad(a, c.anchor), { type: p.prop || 'dumbbell' });
      kf.forEach(k => { k.angles.shoulder_r = 0; });
      c.ik.arm = c.ik.arm_l; delete c.ik.arm_l; kf.forEach(k => { k.targets = { arm: k.targets.arm_l }; });
    } else {
      c.ik.arm = c.ik.arm_l; delete c.ik.arm_l; kf.forEach(k => { k.targets = { arm: k.targets.arm_l }; });
      if (pos === 't_bar' || pos === 'meadows') props.push({ type: 'landmine', pivot: [-1.4, 0.02] });
      else props.push({ type: p.prop || 'barbell' });
    }
    if (pos === 'pendlay') kf = [K(0, a, { targets: kf[0].targets }), K(0.3, a, { targets: { arm: pullT }, easing: 'easeOut' }), K(0.45, a, { targets: { arm: pullT } }), K(0.8, a, { targets: kf[0].targets }), K(1, a, { targets: kf[0].targets })];
    return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: kf };
  },
  /* Ziehen vertikal */
  vertical_pull(p) {
    const pos = p.pos || 'pullup';
    if (pos === 'lat_pulldown' || pos === 'single_arm') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.5] }, ik: { leg: { frame: 'world', bend: 'y' }, arm: { frame: 'body', bend: '-f' } } };
      const s = { body: -4, hip: 90 }, e = { body: -14, hip: 92 };
      const top = [0.06, 0.56], bot = [0.21, p.grip === 'close' ? -0.05 : -0.01];
      const leg = [0.42, 0.07];
      const kf = [K(0, s, { targets: { arm: top, leg } }), K(0.45, e, { targets: { arm: bot, leg } }), K(0.55, e, { targets: { arm: bot, leg } }), K(1, s, { targets: { arm: top, leg } })];
      if (pos === 'single_arm') { c.ik.arm_l = c.ik.arm; delete c.ik.arm; kf.forEach(k => { k.targets.arm_l = k.targets.arm; delete k.targets.arm; k.angles.shoulder_r = 20; k.angles.elbow_r = 80; }); }
      return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'machine', seat: [-0.05, 0.47], frame: -0.45, frameH: 2.3 }, { type: 'pad', a: [0.18, 0.7], b: [0.35, 0.7], w: 0.06 }, { type: 'cable', pulley: [0.1, 2.25] }, { type: 'stick' }], keyframes: kf };
    }
    if (pos === 'straight_arm') {
      const c = Object.assign({}, STAND);
      const s = { body: 28, hip: 32, knee: 10, shoulder: 150, elbow: 5 }, e = { body: 28, hip: 32, knee: 10, shoulder: 20, elbow: 5 };
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'cable', pulley: [0.9, 2.0] }, { type: 'stick' }], keyframes: cycle(s, e, { down: 0.45 }) };
    }
    const bar = [0, 2.15];
    const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: bar } };
    const hangP = { body: -4, hip: 10, knee: 45, ankle: 20, shoulder: 172, elbow: 4 };
    const topP = { body: -14, hip: 20, knee: 45, ankle: 20, shoulder: 52, elbow: 132 };
    if (pos === 'dead_hang') return { view: 'side', loopMs: 4000, constraints: c, props: [{ type: 'bar', at: bar }], keyframes: [K(0, hangP), K(0.5, Object.assign({}, hangP, { body: -2, hip: 6 })), K(1, hangP)] };
    if (pos === 'muscle_up' || pos === 'muscle_up_rings') {
      const trans = { body: 35, hip: 40, knee: 30, ankle: 20, shoulder: -30, elbow: 140 };
      const sup = { body: 6, hip: 10, knee: 20, ankle: 20, shoulder: -12, elbow: 4 };
      const kf = [K(0, hangP), K(0.3, topP, { easing: 'easeOut' }), K(0.45, trans), K(0.6, sup), K(0.75, sup), K(1, hangP)];
      return { view: 'side', loopMs: 3600, constraints: c, props: [pos === 'muscle_up_rings' ? { type: 'rings', top: 2.8 } : { type: 'bar', at: bar }], keyframes: kf };
    }
    if (pos === 'skin_cat') {
      const tuck = { body: -70, hip: 140, knee: 140, ankle: 20, shoulder: 110, elbow: 4 };
      const inv = { body: -165, hip: 110, knee: 20, ankle: 20, shoulder: 20, elbow: 4 };
      return { view: 'side', loopMs: 4800, constraints: c, props: [{ type: 'rings', top: 2.8 }], keyframes: [K(0, hangP), K(0.3, tuck), K(0.5, inv), K(0.6, inv), K(0.8, tuck), K(1, hangP)] };
    }
    if (pos === 'assisted') return { view: 'side', loopMs: 3000, constraints: c, props: [{ type: 'bar', at: bar }, { type: 'band', from: 'foot', pulley: [0, 2.15] }], keyframes: cycle(Object.assign({}, hangP, { knee: 90 }), Object.assign({}, topP, { knee: 90 }), { down: 0.45 }) };
    return { view: 'side', loopMs: 3000, constraints: c, props: [{ type: 'bar', at: bar }], keyframes: cycle(hangP, topP, { down: 0.45 }) };
  },
  pull_front(p) {
    // Frontansicht: Archer / Typewriter Pull-up, Archer Push-up
    const pos = p.pos || 'archer_pullup';
    if (pos === 'archer_pushup') {
      const c = { anchor: { joint: 'hip', at: [0, 0.35] }, ik: { arm_l: { frame: 'world', bend: 'y' }, arm_r: { frame: 'world', bend: 'y' } } };
      const a = { turn: 0, fold: 85, hipFlex: 85, shankFwd: 85 };
      const kf = [K(0, a, { root: [0, 0.3], targets: { arm_l: [-0.65, 0.03], arm_r: [0.65, 0.03] } }), K(0.45, a, { root: [-0.35, 0.0], targets: { arm_l: [-0.65, 0.03], arm_r: [0.65, 0.03] } }), K(1, a, { root: [0, 0.3], targets: { arm_l: [-0.65, 0.03], arm_r: [0.65, 0.03] } })];
      return { view: 'front', loopMs: 3200, constraints: c, keyframes: kf };
    }
    const c = { anchor: { joint: 'hip', at: [0, 1.0] }, ik: { arm_l: { frame: 'world', bend: '-y' }, arm_r: { frame: 'world', bend: '-y' } } };
    const bar = 2.2, w = 0.62;
    const tg = { arm_l: [-w, bar], arm_r: [w, bar] };
    const a = { hipFlex: 10, knee: 0 };
    const kf = pos === 'typewriter'
      ? [K(0, a, { root: [0, 0.45], targets: tg }), K(0.25, a, { root: [-0.35, 0.95], targets: tg }), K(0.5, a, { root: [0.35, 0.95], targets: tg }), K(0.75, a, { root: [0, 0.45], targets: tg }), K(1, a, { root: [0, 0.45], targets: tg })]
      : [K(0, a, { root: [0, 0.45], targets: tg }), K(0.45, a, { root: [-0.32, 0.95], targets: tg }), K(0.55, a, { root: [-0.32, 0.95], targets: tg }), K(1, a, { root: [0, 0.45], targets: tg })];
    return { view: 'front', loopMs: 3600, constraints: c, props: [{ type: 'pad', a: [-0.85, bar + 0.03], b: [0.85, bar + 0.03], w: 0.035 }], keyframes: kf };
  },
  /* Bizeps / Unterarm */
  curl(p) {
    const pos = p.pos || 'standing';
    const prop = p.prop || 'dumbbell';
    const props = prop === 'none' ? [] : [{ type: prop }];
    if (pos === 'wrist' || pos === 'wrist_reverse') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } };
      const a = { body: 25, hip: 105, shoulder: 60, elbow: 30, wrist: pos === 'wrist' ? -45 : 45 }, b = Object.assign({}, a, { wrist: pos === 'wrist' ? 50 : -40 });
      const kf = cycle(a, b, { down: 0.45 }); kf.forEach(k => { k.targets = { leg: [0.45, 0.07] }; });
      return { view: 'side', loopMs: 2200, constraints: c, props: [{ type: 'bench', x: -0.3, w: 0.95, h: 0.45 }, ...props], keyframes: kf };
    }
    if (pos === 'wrist_roller') {
      const c = Object.assign({}, STAND);
      const a = { shoulder: 90, elbow: 0, wrist: -35 }, b = { shoulder: 90, elbow: 0, wrist: 35 };
      return { view: 'side', loopMs: 1400, constraints: c, props: [{ type: 'stick' }, { type: 'cable', from: 'hand', pulley: [0.75, 0.6], grip: false }, { type: 'plate', at: [0.75, 0.45] }], keyframes: cycle(a, b, { down: 0.5 }) };
    }
    if (pos === 'preacher' || pos === 'concentration' || pos === 'incline' || pos === 'spider') {
      const seated = pos !== 'spider';
      const conf = {
        preacher: { body: 18, hip: 95, shoulder: 62 }, concentration: { body: 38, hip: 120, shoulder: 38 },
        incline: { body: -42, hip: 60, shoulder: -40 }, spider: { body: 45, hip: 60, shoulder: 45 },
      }[pos];
      const c = seated ? { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } } : Object.assign({}, STAND, { anchor: { joint: 'toe_l', at: [-0.25, 0] } });
      const a = Object.assign({}, conf, { elbow: 10 }), b = Object.assign({}, conf, { elbow: pos === 'preacher' ? 125 : 140 });
      if (!seated) { a.knee = b.knee = 10; a.hip = b.hip = 50; }
      const kf = cycle(a, b, { down: 0.45 }).map(k => { if (seated) k.targets = { leg: [0.45, 0.07] }; return k; });
      if (pos === 'preacher') props.push({ type: 'pad', a: [0.15, 1.0], b: [0.33, 0.75], w: 0.08 });
      if (pos === 'incline') props.push({ type: 'bench', x: -0.45, w: 0.6, h: 0.45, angle: 48, pivot: -0.15, backLen: 0.85 });
      if (pos === 'spider') props.push(...chestPad(a, c.anchor));
      if (pos === 'concentration') props.push({ type: 'bench', x: -0.3, w: 0.6, h: 0.45 });
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: kf };
    }
    const c = Object.assign({}, STAND);
    const sh = pos === 'drag' ? [0, -38] : pos === 'bayesian' ? [-30, -30] : [3, 12];
    const a = { body: pos === 'bayesian' ? 8 : 0, shoulder: sh[0], elbow: 8 }, b = { body: pos === 'bayesian' ? 8 : 0, shoulder: sh[1], elbow: pos === 'drag' ? 115 : 140 };
    if (pos === 'bayesian') { a.hip_r = -18; b.hip_r = -18; a.hip_l = 15; b.hip_l = 15; a.knee_l = b.knee_l = 10; }
    if (pos === 'cable' || pos === 'cable_single') props.push({ type: 'cable', pulley: [0.45, 0.12] });
    if (pos === 'bayesian') props.push({ type: 'cable', pulley: [-0.9, 0.2] });
    if (pos === 'chinup') return TEMPLATES.vertical_pull({ pos: 'pullup' });
    return { view: 'side', loopMs: pos === 'zottman' || pos === '21s' ? 3200 : 2600, constraints: c, props, keyframes: cycle(a, b, { down: 0.45 }) };
  },
  /* Trizeps- und Beinstrecken */
  extension(p) {
    const pos = p.pos || 'pushdown';
    const props = [];
    if (pos === 'leg_ext') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.55] } };
      const a = { body: -12, hip: 98, knee: 92, ankle: 10, shoulder: -12, elbow: 20 }, b = Object.assign({}, a, { knee: 5 });
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'machine', seat: [-0.05, 0.52], back: [-0.2, 0.55, -0.32, 1.2] }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'skull' || pos === 'jm' || pos === 'skull_db') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } };
      const a = { body: -90, hip: -10, knee: 80, shoulder: pos === 'jm' ? 85 : 105, elbow: 5 }, b = { body: -90, hip: -10, knee: 80, shoulder: pos === 'jm' ? 55 : 105, elbow: pos === 'jm' ? 125 : 125 };
      const kf = cycle(a, b, { down: 0.55 }); kf.forEach(k => { k.targets = { leg: [0.5, 0.07] }; });
      return { view: 'side', loopMs: 3000, constraints: c, props: [{ type: 'bench', x: -0.75, w: 1.15, h: 0.45 }, { type: pos === 'skull_db' ? 'dumbbell' : p.prop || 'ez_bar' }], keyframes: kf };
    }
    if (pos === 'overhead_db' || pos === 'overhead_cable' || pos === 'overhead_single') {
      const cable = pos === 'overhead_cable';
      const c = Object.assign({}, STAND);
      const a = { body: cable ? 28 : 0, hip: cable ? 30 : 0, hip_r: cable ? -10 : 0, knee: cable ? 15 : 2, shoulder: cable ? 160 : 168, elbow: 135 }, b = Object.assign({}, a, { elbow: 8 });
      if (pos === 'overhead_single') { a.shoulder_r = b.shoulder_r = 10; a.elbow_r = b.elbow_r = 90; }
      if (cable) props.push({ type: 'cable', pulley: [-0.7, 1.05] }); else props.push({ type: 'dumbbell', one: pos === 'overhead_single' ? 'l' : undefined });
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: cycle(b, a, { down: 0.55 }) };
    }
    if (pos === 'kickback' || pos === 'kickback_cable') {
      const c = Object.assign({}, STAND);
      const a = { body: 70, hip: 85, knee: 22, shoulder: -15, elbow: 95 }, b = Object.assign({}, a, { elbow: 3 });
      props.push(pos === 'kickback_cable' ? { type: 'cable', pulley: [0.85, 0.3] } : { type: 'dumbbell' });
      return { view: 'side', loopMs: 2400, constraints: c, props, keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'machine') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, 0.48] }, ik: { leg: { frame: 'world', bend: 'y' } } };
      const a = { body: -4, hip: 88, shoulder: 35, elbow: 100 }, b = Object.assign({}, a, { elbow: 8 });
      const kf = cycle(a, b, { down: 0.45 }); kf.forEach(k => { k.targets = { leg: [0.45, 0.07] }; });
      return { view: 'side', loopMs: 2400, constraints: c, props: [{ type: 'machine', seat: [-0.05, 0.45], back: [-0.2, 0.5, -0.25, 1.2], frame: 0.65 }], keyframes: kf };
    }
    // Pushdown (Stange, Seil, einarmig)
    const c = Object.assign({}, STAND);
    const a = { body: 12, hip: 14, knee: 8, shoulder: 8, elbow: 105 }, b = Object.assign({}, a, { elbow: 4 });
    if (pos === 'pushdown_single') { a.shoulder_r = b.shoulder_r = 12; a.elbow_r = b.elbow_r = 40; }
    props.push({ type: 'cable', pulley: [0.32, 2.15] });
    return { view: 'side', loopMs: 2400, constraints: c, props, keyframes: cycle(a, b, { down: 0.45 }) };
  },
  /* Heben (Schulter, Beine, Waden) */
  raise(p) {
    const pos = p.pos || 'lateral';
    const prop = p.prop || 'dumbbell';
    const props = prop === 'none' ? [] : prop === 'cable' ? [{ type: 'cable', pulley: [-0.8, 0.12], from: 'hand_r' }] : [{ type: prop, one: p.single ? 'r' : undefined }];
    if (pos === 'lateral' || pos === 'rear' || pos === 'y_front' || pos === 'upright' || pos === 'shrug') {
      const c = { anchor: { joint: 'toe_l', at: [-0.15, 0] } };
      const fold = pos === 'rear' ? 62 : 0;
      let a, b;
      if (pos === 'upright') { a = { abd: 8, elbow: -8 }; b = { abd: 88, elbow: -125 }; }
      else if (pos === 'shrug') { a = { abd: 8, shrug: 0 }; b = { abd: 8, shrug: 8 }; }
      else if (pos === 'y_front') { a = { abd: 20, armFwd: 70 }; b = { abd: 140, armFwd: 30 }; }
      else { a = { abd: 10, elbow: 12, fold, hipFlex: fold ? 30 : 0, knee: fold ? 0 : 0 }; b = { abd: 86, elbow: 12, fold, hipFlex: fold ? 30 : 0 }; }
      if (p.single) { a.abd_l = b.abd_l = 15; a.elbow_l = b.elbow_l = 70; }
      if (pos === 'upright' || pos === 'shrug') { props.length = 0; props.push({ type: prop === 'cable' ? 'stick' : prop }); if (prop === 'cable') props.push({ type: 'cable', pulley: [0, 0.1], grip: false }); }
      if (prop === 'cable' && pos === 'lateral') { props.length = 0; props.push({ type: 'cable', pulley: [-0.45, 0.1], from: 'hand_r' }); }
      if (prop === 'machine') { props.length = 0; props.push({ type: 'machine', seat: [0, 0.47], frame: 0 }); c.anchor = { joint: 'hip_l', at: [-0.1, 0.5] }; a.hipFlex = b.hipFlex = 80; }
      return { view: 'front', loopMs: pos === 'shrug' ? 2000 : 2600, constraints: c, props, keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'front') {
      const c = Object.assign({}, STAND);
      const a = { shoulder: 4, elbow: 5 }, b = { shoulder: 92, elbow: 5 };
      return { view: 'side', loopMs: 2600, constraints: c, props: prop === 'cable' ? [{ type: 'cable', pulley: [-0.25, 0.12] }] : [{ type: prop }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'y_raise') {
      const c = Object.assign({}, STAND, { anchor: { joint: 'toe_l', at: [-0.3, 0] } });
      const a = { body: 45, hip: 60, knee: 10, shoulder: 48, elbow: 0 }, b = Object.assign({}, a, { shoulder: 165 });
      return { view: 'side', loopMs: 2600, constraints: c, props: [...chestPad(a, c.anchor), ...props], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'cuban') {
      const c = Object.assign({}, STAND);
      const k = [K(0, { shoulder: 0, elbow: 0 }), K(0.3, { shoulder: -20, elbow: 90 }), K(0.5, { shoulder: 90, elbow: 90 }), K(0.7, { shoulder: 170, elbow: 5 }), K(1, { shoulder: 0, elbow: 0 })];
      return { view: 'side', loopMs: 4000, constraints: c, props: [{ type: prop }], keyframes: k };
    }
    if (pos === 'ext_rot' || pos === 'int_rot') {
      const c = { anchor: { joint: 'toe_l', at: [-0.15, 0] } };
      const inn = { abd_r: 4, elbow_r: -88, foreFwd_r: 40 }, mid = { abd_r: 4, elbow_r: 0, foreFwd_r: 85 }, out = { abd_r: 6, elbow_r: 88, foreFwd_r: 40 };
      const s = pos === 'ext_rot' ? inn : out, e = pos === 'ext_rot' ? out : inn;
      return { view: 'front', loopMs: 2600, constraints: c, props: [{ type: 'cable', pulley: pos === 'ext_rot' ? [-0.9, 1.0] : [0.9, 1.0], from: 'hand_r' }], keyframes: [K(0, s), K(0.25, mid), K(0.45, e), K(0.6, e), K(0.8, mid), K(1, s)] };
    }
    return TEMPLATES.raise({ pos: 'lateral' });
  },
  calf_raise(p) {
    const pos = p.pos || 'standing';
    if (pos === 'seated') {
      const c = { flatFeet: true, anchor: { joint: 'toe_l', at: [0.45, 0.08] } };
      const a = { body: 0, hip: 90, knee: 90, heel: -10, shoulder: 30, elbow: 60 }, b = Object.assign({}, a, { heel: 30 });
      return { view: 'side', loopMs: 2200, constraints: c, props: [{ type: 'platform', a: [0.2, 0.06], b: [0.55, 0.06] }, { type: 'machine', seat: [0, 0.47] }], keyframes: cycle(a, b, { down: 0.4, pause: 0.1 }) };
    }
    if (pos === 'leg_press') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.45] } };
      const a = { body: -60, hip: 88, knee: 3, ankle: 10, shoulder: 20, elbow: 20 }, b = Object.assign({}, a, { ankle: -30 });
      return { view: 'side', loopMs: 2200, constraints: c, props: [{ type: 'pad', a: [-0.1, 0.4], b: [-0.6, 1.0], w: 0.08 }], keyframes: cycle(a, b, { down: 0.4, pause: 0.1 }) };
    }
    if (pos === 'tibialis') {
      const c = { flatFeet: true, anchor: { joint: 'heel_l', at: [0.25, 0] } };
      const a = { body: -12, hip: -12, knee: 0, heel: 0 }, b = Object.assign({}, a, { heel: -25 });
      return { view: 'side', loopMs: 1800, constraints: c, props: [{ type: 'wall', x: -0.35 }], keyframes: cycle(a, b, { down: 0.5 }) };
    }
    const c = Object.assign({}, STAND, { anchor: { joint: 'toe_l', at: [0.15, pos === 'single' || pos === 'machine' || pos === 'smith' ? 0.1 : 0] } });
    const a = { heel: pos === 'single' || pos === 'machine' || pos === 'smith' ? -12 : 0 }, b = { heel: 32 };
    if (pos === 'single') { a.hip_r = b.hip_r = 10; a.knee_r = b.knee_r = 80; }
    const props = [];
    if (pos === 'single') props.push({ type: 'dumbbell', one: 'l' }, { type: 'platform', a: [-0.1, 0.08], b: [0.3, 0.08] });
    if (pos === 'machine') { props.push({ type: 'platform', a: [-0.1, 0.08], b: [0.3, 0.08] }, { type: 'pad', a: [-0.2, 1.42], b: [0.2, 1.42], w: 0.06 }); }
    if (pos === 'smith') props.push({ type: 'smith', x: -0.3 }, { type: 'barbell', at: 'back' }, { type: 'platform', a: [-0.1, 0.08], b: [0.3, 0.08] });
    const kf = cycle(a, b, { down: 0.4, pause: 0.1 });
    if (pos === 'smith') { c.ik = { arm: { frame: 'body', bend: '-y' } }; kf.forEach(k => { k.targets = { arm: [-0.13, -0.15] }; }); }
    return { view: 'side', loopMs: 2200, constraints: c, props, keyframes: kf };
  },
  leg_curl(p) {
    const pos = p.pos || 'lying';
    if (pos === 'lying') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.6] } };
      const a = { body: 90, hip: 0, knee: 4, ankle: 10, shoulder: 150, elbow: 30 }, b = Object.assign({}, a, { knee: 125 });
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'pad', a: [-0.85, 0.53], b: [0.6, 0.53], w: 0.08 }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'seated') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.55] } };
      const a = { body: -15, hip: 105, knee: 8, ankle: 10, shoulder: 20, elbow: 40 }, b = Object.assign({}, a, { knee: 115 });
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'machine', seat: [-0.05, 0.52], back: [-0.2, 0.55, -0.35, 1.25] }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'ball') {
      const c = { flatFeet: false, anchor: { joint: 'shoulder', at: [-0.95, 0.12] }, ik: { leg: { frame: 'world', bend: 'y' } } };
      const a = { body: -98, hip: 0, ankle: 0, shoulder: -10, elbow: 0 }, b = { body: -118, hip: 40, ankle: 0, shoulder: -10, elbow: 0 };
      const kf = [K(0, a, { targets: { leg: [0.5, 0.62] } }), K(0.45, b, { targets: { leg: [0.05, 0.62] } }), K(0.6, b, { targets: { leg: [0.05, 0.62] } }), K(1, a, { targets: { leg: [0.5, 0.62] } })];
      return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'ball', at: 'ankle', r: 0.28 }], keyframes: kf };
    }
    // stehend einbeinig
    const c = Object.assign({}, STAND);
    const a = { body: 12, hip: 12, knee: 3, knee_r: 3, shoulder: 70, elbow: 40 }, b = Object.assign({}, a, { knee_r: 115 });
    return { view: 'side', loopMs: 2400, constraints: c, props: [{ type: 'pad', a: [0.3, 1.0], b: [0.3, 1.4], w: 0.08 }], keyframes: cycle(a, b, { down: 0.45 }) };
  },
  leg_press(p) {
    const horiz = p.pos === 'horizontal';
    const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.45] } };
    const body = horiz ? -88 : -62;
    const a = { body, hip: horiz ? 30 : 28, knee: 8, ankle: horiz ? 0 : 0, shoulder: 20, elbow: 20 }, b = { body, hip: horiz ? 115 : 118, knee: 112, ankle: 0, shoulder: 20, elbow: 20 };
    return { view: 'side', loopMs: 3000, constraints: c, props: [{ type: 'pad', a: [0.05, 0.42], b: horiz ? [-0.8, 0.42] : [-0.5, 1.1], w: 0.08 }], keyframes: cycle(a, b, { down: 0.55 }) };
  },
  hip_machine(p) {
    // Abduktoren/Adduktoren (Maschine, Kabel stehend, Clamshell, Monster Walk)
    const pos = p.pos || 'abductor_machine';
    if (pos === 'clamshell') {
      const c = { anchor: { joint: 'hip_l', at: [0, 0.12] } };
      const a = { turn: -90, hipFlex: 45, knee: 0, hipAbd_r: 0, hipAbd_l: 0, abd_l: 170, elbow_l: 120, abd_r: 5 }, b = Object.assign({}, a, { hipAbd_r: 45 });
      return { view: 'front', loopMs: 2400, constraints: c, props: [{ type: 'band', from: 'hip', pulley: [0, 0.12] }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'monster_walk') {
      const c = { anchor: { joint: 'hip', at: [0, 0.82] } };
      const a = { hipAbd_l: 14, hipAbd_r: 14, hipFlex: 25, knee: 0, fold: 15 }, b = { hipAbd_l: 6, hipAbd_r: 26, hipFlex: 25, fold: 15, hipFlex_r: 45 };
      return { view: 'front', loopMs: 1600, constraints: c, keyframes: [K(0, a), K(0.25, b), K(0.5, a), K(0.75, Object.assign({}, b, { hipAbd_l: 26, hipAbd_r: 6, hipFlex_r: 25, hipFlex_l: 45 })), K(1, a)] };
    }
    if (pos === 'cable_abduction') {
      const c = { anchor: { joint: 'toe_l', at: [-0.15, 0] } };
      const a = { hipAbd_l: 2, hipAbd_r: -5, abd_l: 40, elbow_l: 30 }, b = Object.assign({}, a, { hipAbd_r: 38 });
      return { view: 'front', loopMs: 2400, constraints: c, props: [{ type: 'cable', from: 'foot', pulley: [-0.9, 0.12] }], keyframes: cycle(a, b, { down: 0.45 }) };
    }
    const c = { anchor: { joint: 'hip', at: [0, 0.5] } };
    const open = { hipFlex: 55, hipAbd: 38, knee: 38 }, closed = { hipFlex: 55, hipAbd: 4, knee: 4 };
    const kf = pos === 'adductor_machine' ? cycle(open, closed, { down: 0.45 }) : cycle(closed, open, { down: 0.45 });
    return { view: 'front', loopMs: 2600, constraints: c, props: [{ type: 'machine', seat: [0, 0.47] }], keyframes: kf };
  },
  /* Rumpf */
  crunch(p) {
    const pos = p.pos || 'crunch';
    if (pos === 'cable') {
      const c = { flatFeet: false, anchor: { joint: 'knee_l', at: [0, 0.06] }, ik: { arm: { frame: 'body', bend: 'u' } } };
      const a = { body: 25, hip: 25, knee: 90, ankle: 30, spine: -5 }, b = { body: 78, hip: 85, knee: 90, ankle: 30, spine: 35 };
      const kf = cycle(a, b, { down: 0.45 }); kf.forEach(k => { k.targets = { arm: [0.1, 0.16] }; });
      return { view: 'side', loopMs: 2600, constraints: c, props: [{ type: 'cable', pulley: [0.45, 2.1] }], keyframes: kf };
    }
    if (pos === 'ab_wheel') {
      const c = { flatFeet: false, anchor: { joint: 'knee_l', at: [0, 0.06] }, ik: { arm: { frame: 'world', bend: '-x' } } };
      const a = { body: 60, hip: 125, knee: 92, ankle: 20, spine: 15 }, b = { body: 82, hip: 82, knee: 92, ankle: 20, spine: 0 };
      const kf = [K(0, a, { targets: { arm: [0.38, 0.12] } }), K(0.5, b, { targets: { arm: [1.05, 0.12] } }), K(1, a, { targets: { arm: [0.38, 0.12] } })];
      return { view: 'side', loopMs: 3400, constraints: c, props: [{ type: 'wheel', at: 'hands' }], keyframes: kf };
    }
    if (pos === 'dragon_flag') {
      const c = { flatFeet: false, anchor: { joint: 'shoulder', at: [-0.6, 0.5] }, ik: { arm: { frame: 'world', bend: 'y' } } };
      const a = { body: -95, hip: 0, knee: 0, ankle: 10 }, b = { body: -140, hip: 0, knee: 0, ankle: 10 };
      const kf = cycle(b, a, { down: 0.6 }); kf.forEach(k => { k.targets = { arm: [-0.85, 0.52] }; });
      return { view: 'side', loopMs: 3600, constraints: c, props: [{ type: 'bench', x: -0.95, w: 1.1, h: 0.45 }], keyframes: kf };
    }
    if (pos === 'toes_to_bar' || pos === 'hanging_leg' || pos === 'hanging_knee' || pos === 'captains') {
      const capt = pos === 'captains';
      const c = { flatFeet: false, anchor: capt ? { joint: 'elbow_l', at: [0, 1.3] } : { joint: 'wrist_l', at: [0, 2.15] } };
      const arm = capt ? { shoulder: 70, elbow: 95 } : { shoulder: 172, elbow: 4 };
      const a = Object.assign({ body: 0, hip: 5, knee: 5, ankle: 20 }, arm);
      const b = Object.assign({}, a, pos === 'hanging_knee' || capt ? { hip: 110, knee: 110, body: -8, spine: 12 } : pos === 'toes_to_bar' ? { hip: 145, knee: 15, body: -35, spine: 15 } : { hip: 95, knee: 5, body: -10, spine: 10 });
      const props = capt ? [{ type: 'pad', a: [-0.1, 1.27], b: [0.3, 1.27], w: 0.07 }, { type: 'wall', x: -0.25, h: 1.6 }] : [{ type: 'bar', at: [0, 2.15] }];
      return { view: 'side', loopMs: 2800, constraints: c, props, keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'lying_leg_raise' || pos === 'reverse_crunch') {
      const c = { flatFeet: false, anchor: { joint: 'shoulder', at: [-0.6, 0.12] } };
      const a = pos === 'reverse_crunch' ? { body: -90, hip: 90, knee: 95, ankle: 10, shoulder: -10 } : { body: -90, hip: 10, knee: 3, ankle: 10, shoulder: -10 };
      const b = pos === 'reverse_crunch' ? { body: -110, hip: 135, knee: 95, ankle: 10, spine: 20, shoulder: -10 } : { body: -90, hip: 90, knee: 3, ankle: 10, shoulder: -10 };
      return { view: 'side', loopMs: 2600, constraints: c, keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'v_up') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.1] } };
      const a = { body: -88, hip: 8, knee: 0, ankle: 10, shoulder: 175, elbow: 0 }, b = { body: -35, hip: 115, knee: 5, ankle: 10, shoulder: 100, elbow: 0, spine: 12 };
      return { view: 'side', loopMs: 2400, constraints: c, keyframes: cycle(a, b, { down: 0.45 }) };
    }
    if (pos === 'bicycle') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.1] }, ik: { arm: { frame: 'body', bend: 'u' } } };
      const a = { body: -70, spine: 15, hip_l: 95, knee_l: 95, hip_r: 25, knee_r: 5, ankle: 10 }, b = { body: -70, spine: 15, hip_r: 95, knee_r: 95, hip_l: 25, knee_l: 5, ankle: 10 };
      const kf = [K(0, a), K(0.5, b), K(1, a)]; kf.forEach(k => { k.targets = { arm: [0.12, 0.16] }; });
      return { view: 'side', loopMs: 2000, constraints: c, keyframes: kf };
    }
    if (pos === 'russian_twist') {
      const c = { anchor: { joint: 'hip', at: [0, 0.12] } };
      const a = { fold: 30, hipFlex: 75, knee: 0, shankFwd: 40, rot: 35, abd_l: 25, abd_r: 50, armFwd: 70, elbow_r: 40 }, b = { fold: 30, hipFlex: 75, shankFwd: 40, rot: -35, abd_l: 50, abd_r: 25, armFwd: 70, elbow_l: 40 };
      return { view: 'front', loopMs: 2000, constraints: c, props: [{ type: 'medicine_ball', at: 'hands' }], keyframes: [K(0, a), K(0.5, b), K(1, a)] };
    }
    // Crunch, Sit-up, Decline-Sit-up
    const decline = pos === 'decline_situp';
    const c = { flatFeet: true, anchor: decline ? { joint: 'hip', at: [0, 0.65] } : { joint: 'hip', at: [0, 0.1] }, ik: { arm: { frame: 'body', bend: 'u' }, ...(decline ? {} : { leg: { frame: 'world', bend: 'y' } }) } };
    const lo = { body: decline ? -112 : -90, hip: decline ? 40 : 50, knee: 95, spine: 0 };
    const hi = pos === 'crunch' ? { body: -62, hip: 50, knee: 95, spine: 28 } : { body: decline ? -15 : -10, hip: decline ? 110 : 125, knee: 95, spine: 10 };
    const kf = cycle(lo, hi, { down: 0.45 });
    kf.forEach(k => { k.targets = { arm: [0.1, 0.16] }; if (!decline) k.targets.leg = [0.62, 0.07]; });
    const props = decline ? [{ type: 'pad', a: [0.6, 0.95], b: [-0.85, 0.4], w: 0.07 }] : [];
    return { view: 'side', loopMs: 2600, constraints: c, props, keyframes: kf };
  },
  plank_hold(p) {
    const pos = p.pos || 'plank';
    const breathe = (a, d = 1.5) => [K(0, a), K(0.5, a.turn != null ? Object.assign({}, a, { turn: a.turn - d }) : Object.assign({}, a, { body: (a.body || 0) + d * 0.4, spine: (a.spine || 0) + d })), K(1, a)];
    if (pos === 'stand') return { view: 'side', loopMs: 4000, constraints: Object.assign({}, STAND), keyframes: breathe({}) };
    if (pos === 'plank' || pos === 'plank_high') {
      const anchor = { joint: 'toe_l', at: [-0.95, 0] };
      const base = { hip: 0, knee: 0, ankle: 10, neck: -10 };
      const high = pos === 'plank_high';
      const body = solveBody(base, anchor, 'shoulder', high ? 0.64 : 0.35, 20, 140, false);
      const a = Object.assign({}, base, { body, shoulder: body, elbow: high ? 0 : 92 });
      return { view: 'side', loopMs: 4000, constraints: { flatFeet: false, anchor }, keyframes: breathe(a) };
    }
    if (pos === 'side_plank' || pos === 'copenhagen') {
      const c = { anchor: { joint: 'toe_l', at: [-0.9, 0.04] } };
      const a = { turn: -74, abd_l: 74, elbow_l: -90, abd_r: 20, elbow_r: 100, hipAbd_r: pos === 'copenhagen' ? 10 : 2, hipAbd_l: pos === 'copenhagen' ? -12 : 0 };
      return { view: 'front', loopMs: 4000, constraints: c, props: pos === 'copenhagen' ? [{ type: 'bench', x: -1.25, w: 0.5, h: 0.45 }] : [], keyframes: [K(0, a), K(0.5, Object.assign({}, a, { turn: -75 })), K(1, a)] };
    }
    if (pos === 'hollow') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.1] } };
      const a = { body: -78, spine: 12, hip: 22, knee: 0, ankle: 10, shoulder: 165, elbow: 0 };
      return { view: 'side', loopMs: 4000, constraints: c, keyframes: breathe(a, 2) };
    }
    if (pos === 'l_sit') {
      const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: [0, 0.3] } };
      const a = { body: 2, hip: 92, knee: 0, ankle: 10, shoulder: -8, elbow: 0 };
      return { view: 'side', loopMs: 4000, constraints: c, props: [{ type: 'parallettes', at: [0, 0.28] }], keyframes: breathe(a) };
    }
    if (pos === 'superman') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.11] } };
      const a = { body: 85, spine: -15, hip: -14, knee: 0, ankle: 10, shoulder: 175, elbow: 0, neck: -15 }, b = { body: 90, spine: 0, hip: 0, knee: 0, ankle: 10, shoulder: 175, elbow: 0 };
      return { view: 'side', loopMs: 3000, constraints: c, keyframes: cycle(b, a, { down: 0.45, pause: 0.15 }) };
    }
    if (pos === 'front_lever' || pos === 'back_lever') {
      const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: [0, 2.15] } };
      const a = pos === 'front_lever' ? { body: -90, hip: 130, knee: 140, ankle: 20, shoulder: 92, elbow: 0 } : { body: 90, hip: 130, knee: 140, ankle: 20, shoulder: -50, elbow: 0 };
      return { view: 'side', loopMs: 4000, constraints: c, props: [{ type: 'bar', at: [0, 2.15] }], keyframes: breathe(a, 1) };
    }
    if (pos === 'handstand') {
      const c = { flatFeet: false, anchor: { joint: 'wrist_l', at: [0, 0.05] } };
      const a = { body: 178, hip: 2, knee: 0, ankle: 30, shoulder: 178, elbow: 0, neck: -20 };
      return { view: 'side', loopMs: 4000, constraints: c, props: [{ type: 'wall', x: -0.4, h: 2.4 }], keyframes: breathe(a, 1) };
    }
    if (pos === 'human_flag') {
      const c = { anchor: { joint: 'wrist_l', at: [0, 1.6] } };
      const a = { turn: -90, abd_l: 150, abd_r: 150, hipFlex: 80, knee: 0, shankFwd: 70 };
      return { view: 'front', loopMs: 4000, constraints: c, props: [{ type: 'wall', x: 0.05, h: 2.4 }], keyframes: breathe(a, 0) };
    }
    if (pos === 'dead_bug' || pos === 'bird_dog') {
      if (pos === 'dead_bug') {
        const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.1] } };
        const a = { body: -90, hip: 90, knee: 90, ankle: 10, shoulder: 90, elbow: 0 }, b = Object.assign({}, a, { shoulder_l: 175, hip_r: 15, knee_r: 5 });
        return { view: 'side', loopMs: 3000, constraints: c, keyframes: cycle(a, b, { down: 0.45 }) };
      }
      const c = { flatFeet: false, anchor: { joint: 'knee_l', at: [0, 0.05] } };
      const a = { body: 90, hip: 90, knee: 90, ankle: 0, shoulder: 90, elbow: 0 }, b = Object.assign({}, a, { shoulder_l: 178, hip_r: 0, knee_r: 0 });
      return { view: 'side', loopMs: 3000, constraints: c, keyframes: cycle(a, b, { down: 0.45, pause: 0.12 }) };
    }
    if (pos === 'stir_pot') {
      const c = { flatFeet: false, anchor: { joint: 'toe_l', at: [-0.95, 0] } };
      const a = { body: 62, hip: 0, knee: 0, ankle: 10, shoulder: 62, elbow: 92 };
      return { view: 'side', loopMs: 2400, constraints: c, props: [{ type: 'ball', at: [0.5, 0.3], r: 0.3 }], keyframes: [K(0, a), K(0.25, Object.assign({}, a, { shoulder: 72 })), K(0.5, Object.assign({}, a, { shoulder: 66, body: 63 })), K(0.75, Object.assign({}, a, { shoulder: 54 })), K(1, a)] };
    }
    if (pos === 'pallof') {
      const c = { anchor: { joint: 'toe_l', at: [-0.15, 0] } };
      const a = { armFwd: 70, abd: 8, elbow: -95, foreFwd: 70, hipAbd: 8 }, b = { armFwd: 88, abd: 10, elbow: 0, foreFwd: 0, hipAbd: 8 };
      return { view: 'front', loopMs: 3000, constraints: c, props: [{ type: 'cable', pulley: [1.0, 1.25] }], keyframes: cycle(a, b, { down: 0.4, pause: 0.2 }) };
    }
    return TEMPLATES.plank_hold({ pos: 'plank' });
  },
  rotation(p) {
    const pos = p.pos || 'woodchop_high';
    const high = pos === 'woodchop_high';
    const c = { anchor: { joint: 'toe_l', at: [-0.4, 0] }, ik: { arm: { frame: 'world', bend: 'y' } } };
    const s = { hipAbd: 18, rot: 35, tilt: high ? -10 : 8, knee: 0 }, e = { hipAbd: 18, rot: -35, tilt: high ? 8 : -10, hipFlex: high ? 25 : 0 };
    const pts = high ? [[0.6, 1.85], [-0.45, 0.65]] : [[-0.45, 0.6], [0.6, 1.8]];
    const kf = [K(0, s, { targets: { arm: pts[0] } }), K(0.5, e, { targets: { arm: pts[1] } }), K(1, s, { targets: { arm: pts[0] } })];
    return { view: 'front', loopMs: 2800, constraints: c, props: [{ type: 'cable', pulley: high ? [1.0, 2.15] : [1.0, 0.12] }], keyframes: kf };
  },
  carry(p) {
    const pos = p.pos || 'farmer';
    if (pos === 'suitcase') {
      const c = { anchor: { joint: 'hip', at: [0, 0.94] } };
      const a = { hipFlex_l: 25, knee_l: 0, abd_l: 6, abd_r: 4, tilt: 3 }, b = { hipFlex_r: 25, abd_l: 6, abd_r: 4, tilt: 3 };
      return { view: 'front', loopMs: 1400, constraints: c, props: [{ type: 'dumbbell', one: 'r' }], keyframes: [K(0, a), K(0.5, b), K(1, a)] };
    }
    if (pos === 'bear_crawl') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.58] } };
      const a = { body: 92, hip_l: 115, knee_l: 110, hip_r: 85, knee_r: 85, ankle: 10, shoulder_l: 105, shoulder_r: 75, elbow: 0 };
      const b = { body: 92, hip_r: 115, knee_r: 110, hip_l: 85, knee_l: 85, ankle: 10, shoulder_r: 105, shoulder_l: 75, elbow: 0 };
      return { view: 'side', loopMs: 1400, constraints: c, keyframes: [K(0, a), K(0.5, b), K(1, a)] };
    }
    if (pos === 'sled_push' || pos === 'sled_pull') {
      const push = pos === 'sled_push';
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, push ? 0.82 : 0.88] }, ik: { arm: { frame: 'shoulder', bend: '-y' } } };
      const lean = push ? 45 : -12;
      const a = { body: lean, hip_l: lean + 60, knee_l: 75, hip_r: lean - 15, knee_r: 10, heel_r: 20 }, b = { body: lean, hip_r: lean + 60, knee_r: 75, hip_l: lean - 15, knee_l: 10, heel_l: 20 };
      const tg = push ? [0.42, -0.2] : [0.45, -0.25];
      return { view: 'side', loopMs: 1400, constraints: c, props: [{ type: 'sled', pull: !push }], keyframes: [K(0, a, { targets: { arm: tg } }), K(0.5, b, { targets: { arm: tg } }), K(1, a, { targets: { arm: tg } })] };
    }
    return TEMPLATES.cardio_cycle({ pos: 'walk', prop: 'dumbbell' });
  },
  jump(p) {
    const pos = p.pos || 'jump_squat';
    const c = Object.assign({}, STAND);
    const stand = { body: 2, hip: 2, knee: 2, shoulder: 10, elbow: 15 };
    const dip = { body: 38, hip: 115, knee: 100, shoulder: -40, elbow: 10 };
    const air = { body: 0, hip: 0, knee: 0, heel: 30, shoulder: 170, elbow: 5 };
    const tuck = { body: 10, hip: 110, knee: 130, shoulder: 70, elbow: 40 };
    if (pos === 'jacks') {
      const fc = { anchor: { joint: 'hip', at: [0, 0.95] } };
      const a = { abd: 10, hipAbd: 3 }, b = { abd: 168, hipAbd: 22 };
      return { view: 'front', loopMs: 1100, constraints: fc, keyframes: [K(0, a, { root: [0, 0] }), K(0.25, b, { root: [0, 0.06] }), K(0.5, Object.assign({}, b), { root: [0, -0.02] }), K(0.75, a, { root: [0, 0.05] }), K(1, a, { root: [0, 0] })] };
    }
    if (pos === 'box_jump') {
      return { view: 'side', loopMs: 2800, constraints: c, props: [{ type: 'box', x: 0.55, w: 0.55, h: 0.6 }], keyframes: [K(0, stand), K(0.2, dip), K(0.38, tuck, { root: [0.35, 0.75] }), K(0.5, Object.assign({}, dip, { body: 25 }), { root: [0.68, 0.6] }), K(0.65, stand, { root: [0.68, 0.6] }), K(0.85, stand, { root: [0.68, 0.6] }), K(0.86, stand, { root: [0, 0], easing: 'linear' }), K(1, stand)] };
    }
    if (pos === 'broad_jump') {
      return { view: 'side', loopMs: 2600, constraints: c, keyframes: [K(0, stand), K(0.2, dip), K(0.38, Object.assign({}, tuck, { body: 30 }), { root: [0.6, 0.45] }), K(0.55, Object.assign({}, dip, { body: 30 }), { root: [1.2, 0] }), K(0.75, stand, { root: [1.2, 0] }), K(0.85, stand, { root: [1.2, 0] }), K(0.86, stand, { root: [0, 0], easing: 'linear' }), K(1, stand)] };
    }
    if (pos === 'tuck_jump') {
      return { view: 'side', loopMs: 1600, constraints: c, keyframes: [K(0, stand), K(0.25, dip), K(0.5, tuck, { root: [0, 0.55] }), K(0.75, Object.assign({}, dip, { body: 25 })), K(1, stand)] };
    }
    if (pos === 'burpee' || pos === 'man_maker' || pos === 'devil_press') {
      const anchor = { joint: 'toe_l', at: [-0.8, 0] };
      const squat = { body: 55, hip: 140, knee: 135, shoulder: 55, elbow: 0 };
      const plankBase = { hip: 0, knee: 0, ankle: 10 };
      const pb = solveBody(plankBase, anchor, 'shoulder', 0.62, 20, 140, false);
      const plank = Object.assign({}, plankBase, { body: pb, shoulder: pb, elbow: 0 });
      const bottom = Object.assign({}, plank, { body: pb + 14, shoulder: pb + 60, elbow: 100 });
      const up = pos === 'burpee' ? air : Object.assign({}, stand, { shoulder: 176, elbow: 0 });
      const props = pos === 'burpee' ? [] : [{ type: 'dumbbell' }];
      return {
        view: 'side', loopMs: 4200, constraints: { flatFeet: true, anchor: { joint: 'toe_l', at: [0.15, 0] } }, props,
        keyframes: [K(0, stand), K(0.15, squat), K(0.3, plank, { root: [-0.6, 0] }), K(0.42, bottom, { root: [-0.6, 0] }), K(0.54, plank, { root: [-0.6, 0] }), K(0.68, squat), K(0.82, up, { root: [0, pos === 'burpee' ? 0.4 : 0] }), K(1, stand)],
      };
    }
    // Jump Squat
    return { view: 'side', loopMs: 1800, constraints: c, keyframes: [K(0, stand), K(0.3, dip), K(0.5, air, { root: [0, 0.4], easing: 'easeOut' }), K(0.72, Object.assign({}, dip, { body: 25, hip: 70, knee: 70 })), K(1, stand)] };
  },
  olympic(p) {
    const pos = p.pos || 'clean';
    const c = Object.assign({}, STAND);
    const floor = { body: 55, hip: 125, knee: 80, shoulder: 55, elbow: 0 };
    const hangP = { body: 25, hip: 40, knee: 25, shoulder: 25, elbow: 0 };
    const ext = { body: -6, hip: -6, knee: 4, heel: 28, shoulder: 15, elbow: 10, shrug: 6 };
    const rack = { body: 10, hip: 55, knee: 60, shoulder: 105, elbow: 148 };
    const rackStand = { body: 0, hip: 0, knee: 2, shoulder: 100, elbow: 148 };
    const ohSquat = { body: 18, hip: 125, knee: 125, shoulder: 190, elbow: 0 };
    const ohStand = { body: 2, hip: 2, knee: 2, shoulder: 178, elbow: 0 };
    const props = [{ type: p.prop || 'barbell' }];
    let kf;
    switch (pos) {
      case 'clean': kf = [K(0, floor), K(0.3, ext, { easing: 'easeOut' }), K(0.45, rack), K(0.65, rackStand), K(0.8, rackStand), K(1, floor)]; break;
      case 'hang_clean': kf = [K(0, hangP), K(0.25, ext, { easing: 'easeOut' }), K(0.4, rack), K(0.6, rackStand), K(0.75, rackStand), K(1, hangP)]; break;
      case 'snatch': kf = [K(0, Object.assign({}, floor, { body: 50, hip: 132 })), K(0.28, ext, { easing: 'easeOut' }), K(0.45, ohSquat), K(0.65, ohStand), K(0.8, ohStand), K(1, Object.assign({}, floor, { body: 50, hip: 132 }))]; break;
      case 'hang_snatch': kf = [K(0, hangP), K(0.25, ext, { easing: 'easeOut' }), K(0.42, ohSquat), K(0.62, ohStand), K(0.78, ohStand), K(1, hangP)]; break;
      case 'clean_jerk': {
        const split = { body: 2, hip_l: 60, knee_l: 55, hip_r: -25, knee_r: 30, heel_r: 30, shoulder: 178, elbow: 0 };
        kf = [K(0, floor), K(0.2, ext, { easing: 'easeOut' }), K(0.32, rack), K(0.45, rackStand), K(0.55, Object.assign({}, rackStand, { hip: 18, knee: 22 })), K(0.68, split), K(0.82, ohStand), K(1, floor)]; break;
      }
      case 'thruster': kf = [K(0, rackStand), K(0.35, Object.assign({}, rack, { hip: 118, knee: 120, body: 18 })), K(0.6, ohStand, { easing: 'easeOut' }), K(0.75, ohStand), K(1, rackStand)]; break;
      case 'kb_snatch': kf = [K(0, { body: 60, hip: 85, knee: 30, shoulder: 30, elbow: 0 }), K(0.35, Object.assign({}, ext, { shoulder: 120, elbow: 60 }), { easing: 'easeOut' }), K(0.5, ohStand), K(0.7, ohStand), K(1, { body: 60, hip: 85, knee: 30, shoulder: 30, elbow: 0 })]; props[0] = { type: 'kettlebell', one: 'l' }; break;
      case 'kb_clean_press': kf = [K(0, { body: 55, hip: 80, knee: 30, shoulder: 50, elbow: 0 }), K(0.25, rackStand), K(0.45, ohStand), K(0.6, ohStand), K(0.75, rackStand), K(1, { body: 55, hip: 80, knee: 30, shoulder: 50, elbow: 0 })]; props[0] = { type: 'kettlebell', one: 'l' }; break;
      case 'wall_ball': kf = [K(0, rackStand, { props: { ballY: 1.45 } }), K(0.35, Object.assign({}, rack, { hip: 118, knee: 120, body: 18 }), { props: { ballY: 1.0 } }), K(0.55, ohStand, { props: { ballY: 2.8 }, easing: 'easeOut' }), K(0.75, ohStand, { props: { ballY: 2.0 } }), K(1, rackStand, { props: { ballY: 1.45 } })]; props[0] = { type: 'medicine_ball' }; props.push({ type: 'wall', x: 1.0, h: 3.0 }); break;
      case 'slam': kf = [K(0, ohStand, { props: { ballY: 2.15, ballX: 0.15 } }), K(0.3, { body: 55, hip: 85, knee: 40, shoulder: 70, elbow: 10 }, { props: { ballY: 0.12, ballX: 0.45 }, easing: 'easeIn' }), K(0.55, { body: 55, hip: 85, knee: 40, shoulder: 70, elbow: 10 }, { props: { ballY: 0.12, ballX: 0.45 } }), K(1, ohStand, { props: { ballY: 2.15, ballX: 0.15 } })]; props[0] = { type: 'medicine_ball' }; break;
      case 'turkish': {
        const ac = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.1] } };
        const lie = { body: -90, hip: 30, knee: 60, ankle: 0, shoulder_l: 90, elbow_l: 0, shoulder_r: 30, elbow_r: 0 };
        const elbowP = { body: -40, hip: 70, knee: 60, shoulder_l: 130, elbow_l: 0, shoulder_r: 60, elbow_r: 90 };
        const handP = { body: -10, hip: 100, knee: 60, shoulder_l: 170, elbow_l: 0, shoulder_r: 40, elbow_r: 0 };
        const kneel = { body: 0, hip: 0, knee: 90, hip_l: 90, knee_l: 90, shoulder_l: 178, elbow_l: 0, shoulder_r: 0, elbow_r: 0 };
        const standP = { body: 0, hip: 0, knee: 0, shoulder_l: 178, elbow_l: 0, shoulder_r: 0 };
        return { view: 'side', loopMs: 8000, constraints: ac, props: [{ type: 'kettlebell', one: 'l' }], keyframes: [K(0, lie), K(0.15, elbowP), K(0.3, handP), K(0.45, kneel, { root: [0.2, 0.45] }), K(0.6, standP, { root: [0.2, 0.85] }), K(0.7, standP, { root: [0.2, 0.85] }), K(0.85, kneel, { root: [0.2, 0.45] }), K(1, lie)] };
      }
    }
    return { view: 'side', loopMs: 3600, constraints: c, props, keyframes: kf };
  },
  cardio_cycle(p) {
    const pos = p.pos || 'walk';
    if (pos === 'walk' || pos === 'run' || pos === 'incline_walk' || pos === 'high_knees' || pos === 'butt_kicks') {
      const run = pos !== 'walk' && pos !== 'incline_walk';
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, run ? 0.92 : 0.93] } };
      const lean = pos === 'incline_walk' ? 8 : run ? 8 : 2;
      let a, b;
      if (pos === 'high_knees') { a = { body: 2, hip_l: 95, knee_l: 100, hip_r: 0, knee_r: 10, shoulder_l: -30, shoulder_r: 60, elbow: 90, ankle: 10 }; }
      else if (pos === 'butt_kicks') { a = { body: 5, hip_l: 5, knee_l: 140, hip_r: 0, knee_r: 5, shoulder_l: -20, shoulder_r: 30, elbow: 90, ankle: 30 }; }
      else a = { body: lean, hip_l: run ? 55 : 25, knee_l: run ? 70 : 8, hip_r: run ? -25 : -12, knee_r: run ? 30 : 15, ankle_l: 0, ankle_r: run ? 20 : 15, shoulder_l: run ? -35 : -20, shoulder_r: run ? 45 : 20, elbow: run ? 90 : 15 };
      const swap = o => { const r = Object.assign({}, o); for (const k of Object.keys(o)) { if (k.endsWith('_l')) r[k.slice(0, -2) + '_r'] = o[k]; if (k.endsWith('_r')) r[k.slice(0, -2) + '_l'] = o[k]; } return r; };
      b = swap(a);
      const props = pos === 'high_knees' || pos === 'butt_kicks' ? [] : [{ type: 'treadmill' }];
      if (p.prop) props.push({ type: p.prop });
      const dy = run ? 0.05 : 0.015;
      return { view: 'side', loopMs: run ? 700 : 1200, constraints: c, props, keyframes: [K(0, a, { root: [0, 0], easing: 'linear' }), K(0.25, a, { root: [0, dy] }), K(0.5, b, { root: [0, 0], easing: 'linear' }), K(0.75, b, { root: [0, dy] }), K(1, a, { root: [0, 0] })] };
    }
    if (pos === 'bike' || pos === 'assault') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [-0.05, 0.95] }, ik: { leg_l: { frame: 'world', bend: 'x' }, leg_r: { frame: 'world', bend: 'x' }, ...(pos === 'assault' ? { arm: { frame: 'world', bend: '-y' } } : {}) } };
      const a = { body: pos === 'assault' ? 15 : 35, ankle: 10, shoulder: 70, elbow: 15 };
      const kf = [];
      for (let i = 0; i <= 8; i++) {
        const th = i / 8 * Math.PI * 2;
        const pl = [0.3 + Math.cos(th) * 0.17, 0.3 + Math.sin(th) * 0.17], pr = [0.3 - Math.cos(th) * 0.17, 0.3 - Math.sin(th) * 0.17];
        const tg = { leg_l: pl, leg_r: pr };
        if (pos === 'assault') tg.arm = [0.55 + Math.cos(th) * 0.12, 1.2];
        kf.push(K(i / 8, a, { targets: tg, easing: 'linear' }));
      }
      return { view: 'side', loopMs: 1200, constraints: c, props: [{ type: 'bike', fan: pos === 'assault' }], keyframes: kf };
    }
    if (pos === 'rower') {
      const c = { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.4] }, ik: { leg: { frame: 'world', bend: 'y' }, arm: { frame: 'world', bend: '-x' } } };
      const catchP = { body: 25, ankle: 30 }, fin = { body: -22, ankle: 10 };
      const foot = [0.78, 0.38];
      return {
        view: 'side', loopMs: 2400, constraints: c, props: [{ type: 'rower' }, { type: 'cable', pulley: [1.0, 0.4] }],
        keyframes: [K(0, catchP, { root: [0.35, 0], targets: { leg: foot, arm: [0.85, 0.62] }, easing: 'easeOut' }), K(0.3, fin, { root: [-0.2, 0], targets: { leg: foot, arm: [0.12, 0.85] } }), K(0.4, fin, { root: [-0.2, 0], targets: { leg: foot, arm: [0.12, 0.85] } }), K(1, catchP, { root: [0.35, 0], targets: { leg: foot, arm: [0.85, 0.62] } })],
      };
    }
    if (pos === 'elliptical' || pos === 'stairs') {
      const c = { flatFeet: true, anchor: { joint: 'hip', at: [0, pos === 'stairs' ? 1.25 : 1.2] }, ik: { leg_l: { frame: 'world', bend: 'x' }, leg_r: { frame: 'world', bend: 'x' } } };
      const a = { body: 5, shoulder: 55, elbow: 70 };
      const kf = [];
      for (let i = 0; i <= 8; i++) {
        const th = i / 8 * Math.PI * 2;
        const ph = (dx, dy) => [0.05 + Math.cos(th) * dx, (pos === 'stairs' ? 0.33 : 0.3) + Math.sin(th) * dy];
        const pl = pos === 'stairs' ? [0.12, 0.35 + Math.max(0, Math.sin(th)) * 0.22] : ph(0.28, 0.1);
        const pr = pos === 'stairs' ? [0.12, 0.35 + Math.max(0, -Math.sin(th)) * 0.22] : [0.05 - Math.cos(th) * 0.28, 0.3 - Math.sin(th) * 0.1];
        kf.push(K(i / 8, a, { targets: { leg_l: pl, leg_r: pr }, easing: 'linear' }));
      }
      return { view: 'side', loopMs: 1500, constraints: c, props: [{ type: pos === 'stairs' ? 'stairs' : 'ellipse' }], keyframes: kf };
    }
    if (pos === 'skierg') {
      const c = Object.assign({}, STAND);
      const top = { body: 0, hip: 0, knee: 5, shoulder: 165, elbow: 10 }, bot = { body: 45, hip: 60, knee: 30, shoulder: 15, elbow: 10 };
      return { view: 'side', loopMs: 1600, constraints: c, props: [{ type: 'cable', pulley: [0.7, 2.3] }], keyframes: [K(0, top, { easing: 'easeIn' }), K(0.4, bot), K(1, top)] };
    }
    if (pos === 'jump_rope') {
      const c = Object.assign({}, STAND);
      const a = { body: 2, hip: 5, knee: 10, heel: 20, shoulder: 20, elbow: 70 };
      return { view: 'side', loopMs: 600, constraints: c, props: [{ type: 'rope' }], keyframes: [K(0, a, { root: [0, 0], props: { ropeA: 0 } }), K(0.5, Object.assign({}, a, { knee: 5 }), { root: [0, 0.08], props: { ropeA: 180 } }), K(1, a, { root: [0, 0], props: { ropeA: 360 } })] };
    }
    if (pos === 'shadow_boxing') {
      const c = { flatFeet: true, anchor: { joint: 'toe_l', at: [0.25, 0] }, ik: { arm_l: { frame: 'shoulder', bend: '-y' }, arm_r: { frame: 'shoulder', bend: '-y' } } };
      const a = { body: 8, hip_l: 20, knee_l: 20, hip_r: -12, knee_r: 20 };
      const g = [0.2, 0.05], j = [0.58, 0.1];
      return { view: 'side', loopMs: 1400, constraints: c, keyframes: [K(0, a, { targets: { arm_l: g, arm_r: g } }), K(0.2, a, { targets: { arm_l: j, arm_r: g }, easing: 'easeOut' }), K(0.4, a, { targets: { arm_l: g, arm_r: g } }), K(0.6, a, { targets: { arm_l: g, arm_r: j }, easing: 'easeOut' }), K(0.8, a, { targets: { arm_l: g, arm_r: g } }), K(1, a, { targets: { arm_l: g, arm_r: g } })] };
    }
    if (pos === 'mountain_climber') {
      const anchor = { joint: 'wrist_l', at: [0.55, 0.05] };
      const c = { flatFeet: false, anchor };
      const a = { body: 66, shoulder: 66, elbow: 0, hip_l: 105, knee_l: 115, hip_r: 0, knee_r: 0, ankle: 10 }, b = Object.assign({}, a, { hip_r: 105, knee_r: 115, hip_l: 0, knee_l: 0 });
      return { view: 'side', loopMs: 900, constraints: c, keyframes: [K(0, a), K(0.5, b), K(1, a)] };
    }
    return TEMPLATES.cardio_cycle({ pos: 'walk' });
  },
  stretch_hold(p) {
    const pos = p.pos || 'hamstring';
    const breathe = (a, c, props = [], extra = {}) => {
      const b = Object.assign({}, a);
      for (const [k, d] of Object.entries(extra)) b[k] = (a[k] || 0) + d;
      return { view: c.view || 'side', loopMs: 5000, constraints: c, props, keyframes: [K(0, a), K(0.5, b), K(1, a)] };
    };
    const S = STAND;
    switch (pos) {
      case 'hamstring': return breathe({ body: 70, hip: 75, knee: 0, shoulder: 70, elbow: 5, spine: 10 }, S, [], { body: 6, hip: 6 });
      case 'quad': return breathe({ body: 2, hip_r: -10, knee_r: 145, shoulder_r: -40, elbow_r: 30, shoulder_l: 80 }, S, [], { hip_r: -6 });
      case 'calf_wall': return breathe({ body: 22, hip_l: 40, knee_l: 35, hip_r: -5, knee_r: 0, shoulder: 100, elbow: 20 }, Object.assign({}, S, { anchor: { joint: 'toe_l', at: [0.4, 0] } }), [{ type: 'wall', x: 0.65 }], { body: 3 });
      case 'knee_to_wall': return breathe({ body: 10, hip_l: 85, knee_l: 120, hip_r: 0, knee_r: 90, shoulder: 70, elbow: 30 }, { flatFeet: true, anchor: { joint: 'toe_l', at: [0.3, 0] } }, [{ type: 'wall', x: 0.48 }], { knee_l: 8 });
      case 'deep_squat': return breathe({ body: 30, hip: 145, knee: 145, shoulder: 110, elbow: 90 }, S, [], { body: 3 });
      case 'couch': return breathe({ body: 5, hip_l: 95, knee_l: 95, hip_r: -25, knee_r: 145, ankle: 0, shoulder: 0 }, { flatFeet: true, anchor: { joint: 'toe_l', at: [0.45, 0] } }, [{ type: 'wall', x: -0.62, h: 1 }], { hip_r: -6 });
      case 'pigeon': return breathe({ body: 20, hip_l: 110, knee_l: 140, hip_r: -30, knee_r: 0, ankle: 0, shoulder: 20, elbow: 0 }, { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.2] } }, [], { body: 10 });
      case 'childs': return breathe({ body: 104, hip: 148, knee: 138, ankle: 0, shoulder: 178, elbow: 0, spine: 12 }, { flatFeet: false, anchor: { joint: 'knee_l', at: [0, 0.06] } }, [], { body: 4 });
      case 'down_dog': return breathe({ body: 135, hip: 95, knee: 0, ankle: 25, shoulder: 175, elbow: 0, neck: -20 }, { flatFeet: false, anchor: { joint: 'wrist_l', at: [0.55, 0.04] } }, [], { hip: 4 });
      case 'cat_cow': return { view: 'side', loopMs: 4000, constraints: { flatFeet: false, anchor: { joint: 'knee_l', at: [0, 0.05] } }, keyframes: [K(0, { body: 90, hip: 90, knee: 90, ankle: 0, shoulder: 90, elbow: 0, spine: 35, neck: 30 }), K(0.5, { body: 90, hip: 90, knee: 90, ankle: 0, shoulder: 90, elbow: 0, spine: -30, neck: -40 }), K(1, { body: 90, hip: 90, knee: 90, ankle: 0, shoulder: 90, elbow: 0, spine: 35, neck: 30 })] };
      case 'worlds_greatest': return { view: 'side', loopMs: 6000, constraints: Object.assign({}, S, { ik: { leg_r: { frame: 'world', bend: '-y' } } }), keyframes: [K(0, { body: 40, hip_l: 125, knee_l: 105, shoulder_l: 40, shoulder_r: 40, elbow: 0 }, { targets: { leg_r: [-0.75, 0.07] } }), K(0.5, { body: 35, hip_l: 125, knee_l: 105, shoulder_l: 40, shoulder_r: 190, elbow: 0 }, { targets: { leg_r: [-0.75, 0.07] } }), K(1, { body: 40, hip_l: 125, knee_l: 105, shoulder_l: 40, shoulder_r: 40, elbow: 0 }, { targets: { leg_r: [-0.75, 0.07] } })] };
      case '90_90': return { view: 'front', loopMs: 5000, constraints: { anchor: { joint: 'hip', at: [0, 0.1] } }, keyframes: [K(0, { hipFlex: 80, hipAbd_l: 70, knee_l: 90, hipAbd_r: 30, knee_r: -90, tilt: -8 }), K(0.5, { hipFlex: 80, hipAbd_r: 70, knee_r: 90, hipAbd_l: 30, knee_l: -90, tilt: 8 }), K(1, { hipFlex: 80, hipAbd_l: 70, knee_l: 90, hipAbd_r: 30, knee_r: -90, tilt: -8 })] };
      case 'open_book': return { view: 'front', loopMs: 5000, constraints: { anchor: { joint: 'hip', at: [0, 0.18] } }, keyframes: [K(0, { turn: -90, hipFlex: 70, knee: 60, abd_l: 90, abd_r: 90, armFwd: 75 }), K(0.5, { turn: -90, hipFlex: 70, knee: 60, abd_l: 90, armFwd_l: 75, abd_r: 90, armFwd_r: 0, rot: -40 }), K(1, { turn: -90, hipFlex: 70, knee: 60, abd_l: 90, abd_r: 90, armFwd: 75 })] };
      case 'doorway_chest': return breathe({ body: 8, hip_l: 25, knee_l: 15, shoulder: -30, elbow: 90 }, S, [{ type: 'wall', x: 0.05, h: 2.1 }], { body: 4 });
      case 'lat': return breathe({ body: 60, hip: 60, knee: 5, shoulder: 175, elbow: 0 }, S, [{ type: 'rack', x: 1.05, h: 1.4 }], { body: 5 });
      case 'scorpion': return { view: 'side', loopMs: 4000, constraints: { flatFeet: false, anchor: { joint: 'hip', at: [0, 0.11] } }, keyframes: [K(0, { body: 90, hip: 0, knee: 0, ankle: 10, shoulder: 90, elbow: 0 }), K(0.5, { body: 90, hip_r: -35, knee_r: 110, hip_l: 0, ankle: 10, shoulder: 90, elbow: 0, spine: -10 }), K(1, { body: 90, hip: 0, knee: 0, ankle: 10, shoulder: 90, elbow: 0 })] };
      case 'dislocates': return { view: 'side', loopMs: 3600, constraints: S, props: [{ type: 'stick' }], keyframes: [K(0, { shoulder: 15, elbow: 0 }), K(0.5, { shoulder: 188, elbow: 0 }), K(1, { shoulder: 15, elbow: 0 })] };
      case 'foam_thigh': return { view: 'side', loopMs: 3000, constraints: { flatFeet: false, anchor: { joint: 'wrist_l', at: [0.55, 0.04] } }, props: [{ type: 'roller', at: 'knee_l' }], keyframes: [K(0, { body: 72, hip: -8, knee: 15, ankle: 10, shoulder: 75, elbow: 92 }, { root: [0, 0] }), K(0.5, { body: 70, hip: -8, knee: 15, ankle: 10, shoulder: 105, elbow: 92 }, { root: [-0.25, 0.0] }), K(1, { body: 72, hip: -8, knee: 15, ankle: 10, shoulder: 75, elbow: 92 }, { root: [0, 0] })] };
      case 'foam_back': return { view: 'side', loopMs: 3000, constraints: { flatFeet: true, anchor: { joint: 'toe_l', at: [0.55, 0] }, ik: { arm: { frame: 'body', bend: 'u' } } }, props: [{ type: 'roller', at: 'shoulder' }], keyframes: [K(0, { body: -80, hip: 0, knee: 90, spine: -10 }, { targets: { arm: [0.1, 0.16] } }), K(0.5, { body: -95, hip: 45, knee: 105, spine: -5 }, { targets: { arm: [0.1, 0.16] } }), K(1, { body: -80, hip: 0, knee: 90, spine: -10 }, { targets: { arm: [0.1, 0.16] } })] };
      case 'band_pull_apart': return TEMPLATES.fly({ pos: 'pull_apart' });
      default: return breathe({}, S);
    }
  },
};
/* Für eigene Übungen auswählbar */
const TEMPLATE_INFO = [
  ['squat', 'Kniebeuge', { style: 'bodyweight' }], ['hinge', 'Hüftbeuge', { style: 'rdl', prop: 'barbell' }], ['lunge', 'Ausfallschritt', { style: 'forward' }],
  ['horizontal_press', 'Drücken (liegend)', { pos: 'bench' }], ['vertical_press', 'Drücken (über Kopf)', { pos: 'standing' }],
  ['horizontal_pull', 'Rudern', { pos: 'bent' }], ['vertical_pull', 'Klimmzug / Latzug', { pos: 'pullup' }], ['curl', 'Curl', { pos: 'standing' }],
  ['extension', 'Strecken (Trizeps)', { pos: 'pushdown' }], ['raise', 'Seitheben', { pos: 'lateral' }], ['bridge', 'Hüftheben', { style: 'bridge' }],
  ['crunch', 'Crunch', { pos: 'crunch' }], ['plank_hold', 'Halten (Plank)', { pos: 'plank' }], ['rotation', 'Rotation', { pos: 'woodchop_high' }],
  ['carry', 'Tragen', { pos: 'farmer' }], ['jump', 'Sprung', { pos: 'jump_squat' }], ['cardio_cycle', 'Ausdauer', { pos: 'run' }], ['stretch_hold', 'Dehnen', { pos: 'hamstring' }],
];

return { BONES, JOINTS, LIMITS, TEMPLATES, TEMPLATE_INFO, fkSide, fkFront, solve2, sampleKeyframes, pose, measured, boneLengths, expand, frameSVG, svg, fitBox, mount, bodyMap, EASE };
});
