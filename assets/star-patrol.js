/* Melvin's Star Patrol: a little space shooter in the Gablaxy hangar. Markup: sections/star-patrol.liquid.
   Uses the Print Lab's three.js (r128) and its model files (assets/print-lab-model-*.js). */
(function () {
{
const root = document.querySelector('[data-msp]');
if (!root || !window.THREE) return;
const $ = (id) => document.getElementById('msp-' + id);
const CFG = JSON.parse(document.getElementById('msp-config').textContent);
const STORE = CFG.products;
const SHIPS = [
  { k: 'saucer', name: 'Saucer', blurb: 'Tiny and quick. Rapid fire.', sz: 13, tilt: 0.5, spd: 100, hp: 3, rate: 0.085, gun: 'rapid', sp: 'nova', h: 'plastic-melvins-saucer', seat: [0, 0, 12.5], stat: [5, 2, 3] },
  { k: 'shuttle', name: 'Shuttle', blurb: 'All-rounder. Twin lasers.', sz: 17, tilt: 0.4, spd: 82, hp: 4, rate: 0.13, gun: 'twin', sp: 'nova', h: 'plastic-gablaxy-shuttle-g-01', seat: [0, -16.5, 26.5], stat: [4, 3, 3] },
  { k: 'warship', name: 'Omega Warship', blurb: 'Slow. Huge spread shot.', sz: 22, tilt: 0.35, spd: 62, hp: 6, rate: 0.2, gun: 'spread', sp: 'nova', h: 'plastic-gablaxy-omega-warship-o-1', seat: [-31, -12, 16.5], stat: [2, 5, 4] },
  { k: 'tank', name: 'War Tank', blurb: 'Hover tank. Shells go through.', sz: 18, tilt: 0.55, spd: 58, hp: 7, rate: 0.34, gun: 'cannon', sp: 'nova', h: 'plastic-gablaxy-war-tank-t-1', seat: [0, 16, 28.5], stat: [2, 4, 5] },
  { k: 'mech', name: 'Battle Mech MX-1', blurb: 'Raises a shield that blocks bullets.', sz: 23, tilt: 1.15, spd: 72, hp: 5, rate: 0.15, gun: 'twin', sp: 'shield', h: 'gablaxy-battle-mech-mx-1', seat: [0, 0, 82.5], stat: [3, 3, 4] },
];
const COLS = { Blue: '#2f76d8', Orange: '#f2801d', Red: '#d0283a', Pink: '#ff4fa3', Teal: '#17a596', White: '#f1f1ec', Black: '#44464e', Yellow: '#f2c51d' };
let pick = { ship: 'saucer', col: 'Blue' };
let best = 0;
try { best = +localStorage.getItem('msp-best') || 0; const p = JSON.parse(localStorage.getItem('msp-pick') || 'null'); if (p && COLS[p.col] && SHIPS.some((s) => s.k === p.ship)) pick = p; } catch (e) {}
const save = () => { try { localStorage.setItem('msp-best', best); localStorage.setItem('msp-pick', JSON.stringify(pick)); } catch (e) {} };

// ---------- three ----------
const cv = $('c');
const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true });
R.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
R.setClearColor('#1a0f48');
const scene = new THREE.Scene();
scene.fog = new THREE.Fog('#1a0f48', 300, 700);
const cam = new THREE.PerspectiveCamera(40, 1, 1, 2000);
const HH = 85; // half height of the play field
const CZ = HH / Math.tan(THREE.MathUtils.degToRad(20));
cam.position.set(0, 0, CZ);
scene.add(new THREE.AmbientLight('#8fa0ff', 0.55));
const sun = new THREE.DirectionalLight('#fff4e0', 1.0);
sun.position.set(-0.5, -0.7, 1);
scene.add(sun);
let HW = 50, BX = 44;
function resize() {
  const w = root.clientWidth, h = root.clientHeight;
  if (!w || !h) return;
  R.setSize(w, h, false);
  cam.aspect = w / h;
  cam.updateProjectionMatrix();
  HW = HH * cam.aspect;
  BX = Math.min(HW - 7, 60);
}
new ResizeObserver(resize).observe(root);
resize();

// stars and a far planet
const starLayers = [];
[[-40, 260, 1.3, '#ffffff'], [-160, 380, 1.6, '#aab8ff'], [-420, 520, 2.4, '#6f7fd8']].forEach(([z, n, s, c], i) => {
  const p = new Float32Array(n * 3);
  for (let j = 0; j < n; j++) { p[j * 3] = (Math.random() - 0.5) * 600; p[j * 3 + 1] = (Math.random() - 0.5) * 700; p[j * 3 + 2] = z; }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ color: c, size: s, sizeAttenuation: false }));
  pts.userData.v = [26, 12, 5][i];
  scene.add(pts);
  starLayers.push(pts);
});
const planet = new THREE.Group();
const pm = new THREE.Mesh(new THREE.SphereGeometry(70, 32, 24), new THREE.MeshStandardMaterial({ color: '#5b3cc4', roughness: 0.9 }));
const ring = new THREE.Mesh(new THREE.TorusGeometry(110, 6, 2, 64), new THREE.MeshBasicMaterial({ color: '#ff9fd0', transparent: true, opacity: 0.35 }));
ring.rotation.x = 1.2;
planet.add(pm, ring);
planet.position.set(140, 200, -500);
scene.add(planet);

// ---------- models ----------
const geo = {};
const KEYS = ['saucer', 'shuttle', 'warship', 'tank', 'mech', 'mechshield', 'melvin', 'gloop', 'pip'];
function parse(buf) {
  const dv = new DataView(buf);
  const nv = dv.getUint32(0, true), nt = dv.getUint32(4, true);
  const q = new Int16Array(buf, 8, nv * 3);
  const p = new Float32Array(nv * 3);
  for (let i = 0; i < p.length; i++) p[i] = q[i] * 0.01;
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, 8 + nv * 6, nt * 3), 1));
  g.computeVertexNormals();
  return g;
}
let done = 0;
function loadAll() {
  return Promise.all(KEYS.map((k) => fetch(CFG.models[k]).then((r) => { if (!r.ok) throw new Error(k); return r.text(); }).then((t) => {
    const b = atob(t.slice(t.indexOf('"') + 1, t.lastIndexOf('"')));
    const a = new Uint8Array(b.length);
    for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i);
    geo[k] = parse(a.buffer);
    $('lp').textContent = Math.round((++done / KEYS.length) * 100) + '%';
  })));
}
const mat = (c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.45, metalness: 0.05, flatShading: true });
// a model from the Print Lab, Z up in mm, front at -y. faceUp turns its front to the top of the screen.
function model(parts, size, tilt, faceUp) {
  const outer = new THREE.Group(), base = new THREE.Group(), mid = new THREE.Group(), inner = new THREE.Group();
  outer.add(base); base.add(mid); mid.add(inner);
  parts.forEach(([k, c, p]) => { const m = new THREE.Mesh(geo[k], mat(c)); if (p) m.position.set(...p); inner.add(m); });
  inner.rotation.z = faceUp ? Math.PI : 0;
  mid.rotation.x = faceUp ? tilt : -tilt;
  const box = new THREE.Box3().setFromObject(outer);
  const s = size / Math.max(box.max.x - box.min.x, box.max.y - box.min.y);
  inner.scale.setScalar(s);
  outer.updateMatrixWorld(true);
  const b2 = new THREE.Box3().setFromObject(outer);
  const c = b2.getCenter(new THREE.Vector3());
  base.position.set(-c.x, -c.y, -b2.max.z);
  outer.userData.inner = inner;
  return outer;
}
function shipModel(sd, col) {
  const pil = col === 'Yellow' || col === 'Orange' ? '#d0283a' : '#f2c51d';
  const parts = [[sd.k, COLS[col]], ['melvin', pil, sd.seat]];
  if (sd.k === 'mech') parts.push(['mechshield', '#2e3036']);
  return model(parts, sd.sz, sd.tilt, true);
}

// ---------- shared meshes ----------
const G = {
  pb: new THREE.CylinderGeometry(0.55, 0.55, 5, 6),
  shell: new THREE.SphereGeometry(1.6, 8, 6),
  eb: new THREE.SphereGeometry(1.25, 8, 6),
  bit: new THREE.BoxGeometry(1, 1, 1),
  rock: new THREE.IcosahedronGeometry(1, 0),
  oct: new THREE.OctahedronGeometry(2.4, 0),
  tor: new THREE.TorusGeometry(3.3, 0.5, 6, 18),
  cone: new THREE.ConeGeometry(0.8, 2.6, 5),
  sph: new THREE.SphereGeometry(3, 10, 8),
  orb: new THREE.OctahedronGeometry(1.8, 0),
  ringfx: new THREE.RingGeometry(0.9, 1, 48),
};
const M = {
  pb: new THREE.MeshBasicMaterial({ color: '#7ef9ff' }),
  shell: new THREE.MeshBasicMaterial({ color: '#ffd166' }),
  eb: new THREE.MeshBasicMaterial({ color: '#ff5fa2' }),
  eb2: new THREE.MeshBasicMaterial({ color: '#b6ff5e' }),
  rock: new THREE.MeshStandardMaterial({ color: '#8c7f74', roughness: 1, flatShading: true }),
  drone: mat('#b14cf0'), droneRing: new THREE.MeshBasicMaterial({ color: '#5ee7ff' }),
  gun: mat('#c9413a'), gun2: mat('#3a3f5c'),
  mine: mat('#ff3b5c'),
  orb: new THREE.MeshBasicMaterial({ color: '#ffd23f' }),
};

// ---------- state ----------
let mode = 'load', S = null, last = performance.now();
const keys = {};
function makeShip(sd) {
  const g = shipModel(sd, pick.col);
  scene.add(g);
  return g;
}
let showcase = null;
// the middle of the free space between the menu title and the ship cards, in world units
const SHOW_Y = () => {
  const h = $('menu').querySelector('.head').getBoundingClientRect(), f = $('menu').querySelector('.foot').getBoundingClientRect();
  if (!h.height) return 22;
  const rr = root.getBoundingClientRect(), py = (h.bottom + f.top) / 2 - rr.top;
  return -((py / rr.height) * 2 - 1) * HH;
};
function setShowcase() {
  if (showcase) scene.remove(showcase);
  const sd = SHIPS.find((s) => s.k === pick.ship);
  showcase = shipModel(sd, pick.col);
  showcase.scale.setScalar(2.1 * 13 / sd.sz * (sd.k === 'mech' ? 1.2 : 1));
  showcase.position.set(0, SHOW_Y(), 0);
  scene.add(showcase);
}

function start() {
  clear();
  const sd = SHIPS.find((s) => s.k === pick.ship);
  S = {
    sd, x: 0, y: -HH + 30, mesh: makeShip(sd), hp: sd.hp, lvl: 1, fireT: 0, inv: 2, score: 0,
    sp: 0.4, shield: 0, wave: 0, waveT: 0, spawnT: 1.5, boss: null, bosses: 0, gap: 0, shake: 0,
    E: [], PB: [], EB: [], FX: [], PU: [], dead: 0,
  };
  if (showcase) { scene.remove(showcase); showcase = null; }
  for (const id of ['menu', 'over', 'paused']) $(id).hidden = true;
  $('hud').hidden = false;
  $('sp').hidden = false;
  $('spname').textContent = sd.sp === 'shield' ? 'SHIELD' : 'NOVA';
  hearts();
  nextWave();
  mode = 'play';
}
function clear() {
  if (!S) return;
  for (const l of [S.E, S.PB, S.EB, S.FX, S.PU]) l.forEach((o) => scene.remove(o.mesh));
  scene.remove(S.mesh);
  if (S.bubble) scene.remove(S.bubble);
  S = null;
  $('boss').hidden = true;
}
function hearts() {
  $('hp').innerHTML = Array.from({ length: S.sd.hp }, (_, i) => `<i class="${i < S.hp ? '' : 'off'}"></i>`).join('');
}
let msgT = 0;
function say(t, sub) {
  $('msg').innerHTML = '';
  $('msg').append(t);
  if (sub) { const s = document.createElement('small'); s.textContent = sub; $('msg').append(s); }
  $('msg').classList.add('on');
  msgT = 2.2;
}
function nextWave() {
  S.wave++;
  S.waveT = 0;
  $('wave').textContent = 'Wave ' + S.wave;
  if (S.wave % 4 === 0) {
    say('Wave ' + S.wave, 'Something big and green is coming…');
    S.gap = 2.5;
    setTimeout(() => { if (S && mode !== 'over') spawnBoss(); }, 2400);
  } else {
    say('Wave ' + S.wave);
    S.gap = 1.6;
  }
}

// ---------- spawning ----------
const rnd = (a, b) => a + Math.random() * (b - a);
const hpScale = () => 1 + (S.wave - 1) * 0.18;
function add(list, mesh, o) { scene.add(mesh); const e = Object.assign({ mesh, t: 0 }, o); list.push(e); return e; }
function rock(x, y) {
  const s = rnd(2.8, 6);
  const m = new THREE.Mesh(G.rock, M.rock);
  m.scale.set(s, s * rnd(0.8, 1.2), s);
  return add(S.E, m, { type: 'rock', x, y, vx: rnd(-6, 6), vy: -rnd(16, 30), hp: s * 0.9 * hpScale(), r: s * 0.9, score: 40, spin: rnd(-2, 2) });
}
function drone(x, y, ph) {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(G.oct, M.drone));
  const t = new THREE.Mesh(G.tor, M.droneRing);
  t.rotation.x = 1.1;
  g.add(t);
  return add(S.E, g, { type: 'drone', x, y, x0: x, ph, vy: -20, hp: 2 * hpScale(), r: 3.6, score: 100, fire: rnd(0.8, 2) });
}
function gunship(x) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.BoxGeometry(9, 7, 3), M.gun);
  const nose = new THREE.Mesh(new THREE.ConeGeometry(3.2, 5, 6), M.gun2);
  nose.rotation.z = Math.PI; nose.position.y = -5.5;
  g.add(body, nose);
  for (const sx of [-1, 1]) {
    const pod = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 8, 8), M.gun2);
    pod.position.set(sx * 6, 0, 0);
    const wing = new THREE.Mesh(new THREE.BoxGeometry(4, 3, 1), M.gun);
    wing.position.set(sx * 8.5, 1.5, 0);
    g.add(pod, wing);
  }
  return add(S.E, g, { type: 'gun', x, y: HH + 10, vy: -26, stop: rnd(25, 50), hp: 14 * hpScale(), r: 7, score: 300, fire: 1, stay: 7 });
}
function mine(x) {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(G.sph, M.mine));
  for (let i = 0; i < 6; i++) {
    const c = new THREE.Mesh(G.cone, M.gun2);
    const a = (i / 6) * Math.PI * 2;
    c.position.set(Math.cos(a) * 3.6, Math.sin(a) * 3.6, 0);
    c.rotation.z = a - Math.PI / 2;
    g.add(c);
  }
  return add(S.E, g, { type: 'mine', x, y: HH + 8, vy: -12, hp: 5 * hpScale(), r: 4.2, score: 150 });
}
function spawnBoss() {
  S.bosses++;
  const m = model([['gloop', '#57d14a']], 46, 0.9, false);
  const hp = 220 * (1 + (S.bosses - 1) * 0.6);
  S.boss = add(S.E, m, { type: 'boss', x: 0, y: HH + 30, hp, max: hp, r: 19, score: 5000, fire: 2, pat: 0 });
  $('boss').hidden = false;
}
function director(dt) {
  if (S.boss) return;
  if (S.gap > 0) { S.gap -= dt; return; }
  S.waveT += dt;
  if (S.waveT > 24) { nextWave(); return; }
  S.spawnT -= dt;
  if (S.spawnT > 0) return;
  S.spawnT = Math.max(0.9, 2.6 - S.wave * 0.18) * rnd(0.8, 1.2);
  const w = S.wave, r = Math.random();
  if (r < 0.32) for (let i = 0; i < 2 + Math.min(4, w); i++) rock(rnd(-BX, BX), HH + 10 + i * 9);
  else if (r < 0.62) { const x0 = rnd(-BX + 16, BX - 16); for (let i = 0; i < 4 + Math.min(3, w >> 1); i++) drone(x0, HH + 8 + i * 9, i * 0.6); }
  else if (r < 0.82 || w < 2) gunship(rnd(-BX + 10, BX - 10));
  else { mine(rnd(-BX, -6)); mine(rnd(6, BX)); }
}

// ---------- shooting ----------
function pshot(x, y, a, kind) {
  const big = kind === 'shell';
  const m = new THREE.Mesh(big ? G.shell : G.pb, big ? M.shell : M.pb);
  m.rotation.z = -a;
  const sp = big ? 120 : 170;
  add(S.PB, m, { x, y, vx: Math.sin(a) * sp, vy: Math.cos(a) * sp, dmg: big ? 3.2 : kind === 'twin' ? 1.15 : 1, pierce: big ? 3 : 0, hit: new Set() });
}
function fire() {
  const { x, y, lvl } = S, g = S.sd.gun, top = y + 8;
  if (g === 'rapid') { if (lvl === 1) pshot(x, top, 0); else if (lvl === 2) { pshot(x - 1.6, top, 0); pshot(x + 1.6, top, 0); } else { pshot(x, top, 0); pshot(x - 2, top, -0.08); pshot(x + 2, top, 0.08); } }
  if (g === 'twin') { pshot(x - 3.5, top, 0, 'twin'); pshot(x + 3.5, top, 0, 'twin'); if (lvl > 1) { pshot(x - 5, top - 2, -0.16, 'twin'); pshot(x + 5, top - 2, 0.16, 'twin'); } if (lvl > 2) pshot(x, top + 2, 0, 'twin'); }
  if (g === 'spread') { const n = 1 + lvl * 2; for (let i = 0; i < n; i++) pshot(x, top, (i - (n - 1) / 2) * 0.11); }
  if (g === 'cannon') { pshot(x, top, 0, 'shell'); if (lvl > 1) { pshot(x - 4, top, -0.12); pshot(x + 4, top, 0.12); } if (lvl > 2) { pshot(x - 5, top, -0.25); pshot(x + 5, top, 0.25); } }
}
function eshot(x, y, a, sp, green) {
  add(S.EB, new THREE.Mesh(G.eb, green ? M.eb2 : M.eb), { x, y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, r: 1.2 });
}
const aim = (e) => Math.atan2(S.y - e.y, S.x - e.x);
const bspd = () => 38 + Math.min(30, S.wave * 2.5);

// ---------- effects ----------
function burst(x, y, n, c, sp = 30, size = 1.2) {
  const m = new THREE.MeshBasicMaterial({ color: c, transparent: true });
  for (let i = 0; i < n; i++) {
    const a = Math.random() * Math.PI * 2, v = rnd(0.3, 1) * sp;
    const b = new THREE.Mesh(G.bit, m);
    b.scale.setScalar(rnd(0.5, 1.3) * size);
    add(S.FX, b, { x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: rnd(0.4, 0.8), max: 0.8, spin: rnd(-8, 8), m });
  }
}
function ringFx(x, y, c, grow) {
  const m = new THREE.Mesh(G.ringfx, new THREE.MeshBasicMaterial({ color: c, transparent: true, side: THREE.DoubleSide }));
  add(S.FX, m, { x, y, vx: 0, vy: 0, life: 0.6, max: 0.6, ring: grow, m: m.material });
}
function drop(e) {
  const r = Math.random();
  if (e.type === 'boss') { for (let i = 0; i < 3; i++) pip(e.x + (i - 1) * 10, e.y); orb(e.x, e.y - 8); return; }
  if (r < 0.06 + (e.type === 'gun' ? 0.2 : 0)) orb(e.x, e.y);
  else if (r > 0.95 || (e.type === 'gun' && r > 0.8)) pip(e.x, e.y);
}
function orb(x, y) { add(S.PU, new THREE.Mesh(G.orb, M.orb), { kind: 'orb', x, y, vy: -14 }); }
function pip(x, y) {
  const p = model([['pip', ['#ff4fa3', '#5ee7ff', '#f2c51d', '#17a596'][Math.floor(Math.random() * 4)]]], 6, 0.9, false);
  add(S.PU, p, { kind: 'pip', x, y, vy: -12 });
}

function kill(e, i) {
  S.E.splice(i, 1);
  scene.remove(e.mesh);
  S.score += e.score;
  const big = e.type === 'boss';
  burst(e.x, e.y, big ? 90 : e.type === 'gun' ? 26 : 14, e.type === 'rock' ? '#c8b6a6' : big ? '#8dff6a' : e.type === 'mine' ? '#ff6b86' : '#ffb35e', big ? 70 : 34, big ? 2.4 : 1.2);
  ringFx(e.x, e.y, big ? '#c4ff5e' : '#ffd23f', big ? 60 : 14);
  S.shake = Math.max(S.shake, big ? 1.2 : 0.25);
  if (e.type === 'mine') for (let k = 0; k < 10; k++) eshot(e.x, e.y, (k / 10) * Math.PI * 2, 30);
  drop(e);
  if (big) {
    S.boss = null;
    $('boss').hidden = true;
    S.EB.forEach((b) => scene.remove(b.mesh)); S.EB.length = 0;
    say('Gloop is full!', 'He\'s friendly again. +5000');
    setTimeout(() => { if (S && mode === 'play') nextWave(); }, 1800);
  }
}
function hurt() {
  if (S.inv > 0 || S.shield > 0 || S.dead) return;
  S.hp--;
  S.inv = 1.6;
  S.shake = 0.6;
  burst(S.x, S.y, 16, '#ffd23f', 30);
  if (S.lvl > 1) S.lvl--;
  hearts();
  if (S.hp <= 0) {
    S.dead = 1.6;
    S.mesh.visible = false;
    burst(S.x, S.y, 70, COLS[pick.col], 60, 2);
    burst(S.x, S.y, 30, '#f2c51d', 40, 1.5);
  }
}
function special() {
  if (mode !== 'play' || S.sp < 1 || S.dead) return;
  S.sp = 0;
  if (S.sd.sp === 'shield') {
    S.shield = 3.5;
    if (!S.bubble) {
      S.bubble = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshBasicMaterial({ color: '#5ee7ff', transparent: true, opacity: 0.25, depthWrite: false }));
      scene.add(S.bubble);
    }
  } else {
    ringFx(S.x, S.y, '#5ee7ff', 150);
    S.EB.forEach((b) => scene.remove(b.mesh)); S.EB.length = 0;
    for (let i = S.E.length - 1; i >= 0; i--) { const e = S.E[i]; e.hp -= 10; if (e.hp <= 0) kill(e, i); }
    S.shake = 0.5;
  }
}

// ---------- input ----------
let drag = null;
function world(ev) {
  const r = cv.getBoundingClientRect();
  return { x: ((ev.clientX - r.left) / r.width * 2 - 1) * HW, y: -((ev.clientY - r.top) / r.height * 2 - 1) * HH };
}
cv.addEventListener('pointerdown', (ev) => { if (mode !== 'play') return; const w = world(ev); drag = { id: ev.pointerId, dx: S.x - w.x, dy: S.y - w.y }; cv.setPointerCapture(ev.pointerId); });
cv.addEventListener('pointermove', (ev) => { if (!drag || ev.pointerId !== drag.id || mode !== 'play') return; const w = world(ev); S.tx = w.x + drag.dx * 1; S.ty = w.y + drag.dy; });
const up = () => { drag = null; if (S) { S.tx = S.ty = undefined; } };
cv.addEventListener('pointerup', up);
cv.addEventListener('pointercancel', up);
addEventListener('keydown', (e) => {
  if (mode !== 'play' && mode !== 'pause') return;
  const k = e.key.toLowerCase();
  if (['arrowup', 'arrowdown', 'arrowleft', 'arrowright', ' '].includes(k)) e.preventDefault();
  keys[k] = true;
  if (k === ' ') special();
  if (k === 'p' || k === 'escape') togglePause();
});
addEventListener('keyup', (e) => { keys[e.key.toLowerCase()] = false; });
$('sp').addEventListener('pointerdown', (e) => { e.stopPropagation(); special(); });
$('pause').addEventListener('click', togglePause);
$('resume').addEventListener('click', togglePause);
$('quit').addEventListener('click', toMenu);
$('again').addEventListener('click', start);
$('change').addEventListener('click', toMenu);
$('launch').addEventListener('click', start);
function togglePause() {
  if (mode === 'play') { mode = 'pause'; $('paused').hidden = false; }
  else if (mode === 'pause') { mode = 'play'; $('paused').hidden = true; last = performance.now(); }
}
addEventListener('blur', () => { if (mode === 'play') togglePause(); });
function toMenu() {
  clear();
  mode = 'menu';
  for (const id of ['over', 'paused', 'hud', 'sp']) $(id).hidden = true;
  $('menu').hidden = false;
  $('msg').classList.remove('on');
  menu();
  setShowcase();
}
function menu() {
  $('ships').innerHTML = SHIPS.map((s) => `<button data-k="${s.k}" aria-pressed="${s.k === pick.ship}"><b>${s.name}</b><small>${s.blurb}</small>${['Speed', 'Power', 'Armour'].map((n, i) => `<span class="bar">${n}<i><u style="width:${s.stat[i] * 20}%"></u></i></span>`).join('')}</button>`).join('');
  $('cols').innerHTML = Object.entries(COLS).map(([n, c]) => `<button data-c="${n}" aria-label="${n}" aria-pressed="${n === pick.col}" style="background:${c}"></button>`).join('');
}
$('ships').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; pick.ship = b.dataset.k; save(); menu(); setShowcase(); });
$('cols').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; pick.col = b.dataset.c; save(); menu(); setShowcase(); });

function gameOver() {
  mode = 'over';
  const nb = S.score > best;
  if (nb) { best = S.score; save(); }
  $('hud').hidden = true;
  $('sp').hidden = true;
  $('boss').hidden = true;
  $('otitle').textContent = 'Melvin bailed out!';
  $('oscore').textContent = S.score.toLocaleString();
  $('onote').textContent = (nb ? 'New best! ' : 'Best ' + best.toLocaleString() + '. ') + 'You reached wave ' + S.wave + ' in the ' + S.sd.name + '.';
  $('buy').textContent = 'Get the real ' + S.sd.name;
  $('buy').href = STORE + S.sd.h;
  $('over').hidden = false;
}

// ---------- loop ----------
const hit = (a, b, r) => (a.x - b.x) ** 2 + (a.y - b.y) ** 2 < r * r;
function step(dt) {
  // ship
  const sd = S.sd;
  if (!S.dead) {
    let kx = (keys.arrowright || keys.d ? 1 : 0) - (keys.arrowleft || keys.a ? 1 : 0);
    let ky = (keys.arrowup || keys.w ? 1 : 0) - (keys.arrowdown || keys.s ? 1 : 0);
    let vx = 0;
    if (kx || ky) { const n = Math.hypot(kx, ky); vx = (kx / n) * sd.spd; S.x += vx * dt; S.y += (ky / n) * sd.spd * dt; }
    else if (S.tx !== undefined) {
      const dx = S.tx - S.x, dy = S.ty - S.y, d = Math.hypot(dx, dy), mv = Math.min(d, sd.spd * 2.2 * dt);
      if (d > 0.01) { S.x += (dx / d) * mv; S.y += (dy / d) * mv; vx = (dx / d) * sd.spd; }
    }
    S.x = Math.max(-BX, Math.min(BX, S.x));
    S.y = Math.max(-HH + 10, Math.min(HH - 20, S.y));
    S.mesh.rotation.y += ((vx / sd.spd) * 0.45 - S.mesh.rotation.y) * Math.min(1, dt * 8);
    S.fireT -= dt;
    if (S.fireT <= 0) { fire(); S.fireT = sd.rate; }
    S.sp = Math.min(1, S.sp + dt / 11);
  }
  S.mesh.position.set(S.x, S.y, 0);
  S.inv = Math.max(0, S.inv - dt);
  S.mesh.visible = !S.dead && (S.inv <= 0 || Math.floor(S.inv * 12) % 2 === 0);
  S.shield = Math.max(0, S.shield - dt);
  if (S.bubble) { S.bubble.visible = S.shield > 0; S.bubble.position.set(S.x, S.y, 4); S.bubble.scale.setScalar(13 + Math.sin(performance.now() / 90)); }
  if (S.dead) { S.dead -= dt; if (S.dead <= 0) { gameOver(); return; } }

  director(dt);

  // enemies
  for (let i = S.E.length - 1; i >= 0; i--) {
    const e = S.E[i];
    e.t += dt;
    if (e.type === 'rock') { e.x += e.vx * dt; e.y += e.vy * dt; e.mesh.rotation.x += e.spin * dt; e.mesh.rotation.y += e.spin * 0.7 * dt; }
    if (e.type === 'drone') {
      e.y += e.vy * dt; e.x = e.x0 + Math.sin(e.t * 2.2 + e.ph) * 16;
      e.mesh.rotation.z += dt * 3;
      e.fire -= dt;
      if (e.fire <= 0 && e.y < HH - 5 && !S.dead) { eshot(e.x, e.y, aim(e), bspd()); e.fire = rnd(1.6, 2.6) - Math.min(0.8, S.wave * 0.06); }
    }
    if (e.type === 'gun') {
      if (e.y > e.stop && e.stay > 0) e.y += e.vy * dt; else { e.stay -= dt; if (e.stay < 0) e.y -= 30 * dt; }
      e.x += Math.sin(e.t * 0.8) * 8 * dt;
      e.fire -= dt;
      if (e.fire <= 0 && !S.dead && e.y < HH - 5) { const a = aim(e); for (let k = -1; k <= 1; k++) eshot(e.x, e.y - 6, a + k * 0.22, bspd() * 0.9); e.fire = Math.max(0.7, 1.5 - S.wave * 0.05); }
    }
    if (e.type === 'mine') {
      e.y += e.vy * dt;
      const a = aim(e); e.x += Math.cos(a) * 10 * dt;
      e.mesh.rotation.z += dt;
      const s = 1 + Math.sin(e.t * 6) * 0.08; e.mesh.scale.set(s, s, s);
    }
    if (e.type === 'boss') {
      if (e.y > HH - 34) e.y -= 18 * dt;
      else {
        e.x = Math.sin(e.t * 0.55) * (BX - 18);
        e.fire -= dt;
        if (e.fire <= 0 && !S.dead) {
          const p = e.pat++ % 4, enr = 1 + (1 - e.hp / e.max) * 0.6;
          if (p === 0) { const n = 18 + S.bosses * 4, o = Math.random(); for (let k = 0; k < n; k++) eshot(e.x, e.y - 8, (k / n) * Math.PI * 2 + o, 30 * enr, true); }
          if (p === 1) { const a = aim(e); for (let k = -3; k <= 3; k++) eshot(e.x, e.y - 12, a + k * 0.13, 46 * enr, true); }
          if (p === 2) { drone(e.x - 14, e.y, 0); drone(e.x + 14, e.y, 2); }
          if (p === 3) { for (let k = 0; k < 3; k++) setTimeout(() => { if (S && S.boss === e) { const a = aim(e); eshot(e.x, e.y - 12, a, 60 * enr, true); eshot(e.x, e.y - 12, a + 0.3, 50, true); eshot(e.x, e.y - 12, a - 0.3, 50, true); } }, k * 220); }
          e.fire = Math.max(0.9, 1.9 - S.bosses * 0.2);
        }
      }
      e.mesh.scale.set(1 + Math.sin(e.t * 3) * 0.04, 1 - Math.sin(e.t * 3) * 0.04, 1);
      $('bossbar').style.width = Math.max(0, (e.hp / e.max) * 100) + '%';
    }
    e.mesh.position.set(e.x, e.y, 0);
    if (e.y < -HH - 20 || e.y > HH + 60 || Math.abs(e.x) > HW + 30) { S.E.splice(i, 1); scene.remove(e.mesh); continue; }
    if (!S.dead && hit(e, S, e.r + 3)) {
      if (S.shield > 0 && e.type !== 'boss') { e.hp = 0; kill(e, i); continue; }
      hurt();
      if (e.type !== 'boss') { e.hp -= 4; if (e.hp <= 0) { kill(e, i); continue; } }
    }
  }
  // player bullets
  for (let i = S.PB.length - 1; i >= 0; i--) {
    const b = S.PB[i];
    b.x += b.vx * dt; b.y += b.vy * dt;
    b.mesh.position.set(b.x, b.y, 1);
    let gone = b.y > HH + 10 || Math.abs(b.x) > HW + 10;
    for (let j = S.E.length - 1; j >= 0 && !gone; j--) {
      const e = S.E[j];
      if (b.hit.has(e) || !hit(b, e, e.r + 1)) continue;
      b.hit.add(e);
      e.hp -= b.dmg;
      if (e.hp <= 0) kill(e, j); else burst(b.x, b.y, 2, '#ffffff', 20, 0.6);
      if (b.pierce-- <= 0) gone = true;
    }
    if (gone) { scene.remove(b.mesh); S.PB.splice(i, 1); }
  }
  // enemy bullets
  for (let i = S.EB.length - 1; i >= 0; i--) {
    const b = S.EB[i];
    b.x += b.vx * dt; b.y += b.vy * dt;
    b.mesh.position.set(b.x, b.y, 1);
    let gone = b.y < -HH - 10 || b.y > HH + 30 || Math.abs(b.x) > HW + 10;
    if (!gone && !S.dead) {
      if (S.shield > 0 && hit(b, S, 13)) { gone = true; burst(b.x, b.y, 3, '#5ee7ff', 20, 0.6); }
      else if (hit(b, S, b.r + (sd.k === 'warship' ? 3.4 : 2.6))) { gone = true; hurt(); }
    }
    if (gone) { scene.remove(b.mesh); S.EB.splice(i, 1); }
  }
  // pickups
  for (let i = S.PU.length - 1; i >= 0; i--) {
    const p = S.PU[i];
    p.y += p.vy * dt;
    const d = Math.hypot(S.x - p.x, S.y - p.y);
    if (d < 26 && !S.dead) { p.x += ((S.x - p.x) / d) * 50 * dt; p.y += ((S.y - p.y) / d) * 50 * dt; }
    p.mesh.position.set(p.x, p.y, 2);
    p.mesh.rotation.z += dt * (p.kind === 'orb' ? 3 : 1);
    if (!S.dead && d < 7) {
      if (p.kind === 'orb') { if (S.lvl < 3) { S.lvl++; say('Power up!', 'Weapon level ' + S.lvl); } else S.score += 500; }
      else { if (S.hp < sd.hp) { S.hp++; hearts(); } else S.score += 500; burst(p.x, p.y, 10, '#ff9fd0', 20, 0.8); }
      scene.remove(p.mesh); S.PU.splice(i, 1);
    } else if (p.y < -HH - 10) { scene.remove(p.mesh); S.PU.splice(i, 1); }
  }
  fxStep(dt);
  // hud
  $('score').textContent = S.score.toLocaleString();
  $('best').textContent = 'Best ' + Math.max(best, S.score).toLocaleString();
  $('spfill').style.height = S.sp * 100 + '%';
  $('sp').classList.toggle('ready', S.sp >= 1);
}
function fxStep(dt) {
  if (!S) return;
  for (let i = S.FX.length - 1; i >= 0; i--) {
    const f = S.FX[i];
    f.life -= dt;
    f.x += f.vx * dt; f.y += f.vy * dt; f.vx *= 0.96; f.vy *= 0.96;
    f.mesh.position.set(f.x, f.y, 3);
    if (f.ring) { const s = f.ring * (1 - f.life / f.max) + 1; f.mesh.scale.set(s, s, s); }
    else { f.mesh.rotation.x += f.spin * dt; f.mesh.rotation.y += f.spin * dt; }
    f.m.opacity = Math.max(0, f.life / f.max);
    if (f.life <= 0) { scene.remove(f.mesh); S.FX.splice(i, 1); }
  }
}
const calm = matchMedia('(prefers-reduced-motion: reduce)');
let onScreen = true;
new IntersectionObserver((en) => { onScreen = en[0].intersectionRatio > 0.35; if (!onScreen && mode === 'play') togglePause(); }, { threshold: [0, 0.35, 0.6] }).observe(root);
function frame(now) {
  if (!onScreen) { last = now; requestAnimationFrame(frame); return; }
  const dt = Math.min(0.05, (now - last) / 1000);
  last = now;
  const sp = mode === 'play' ? 1 : mode === 'pause' ? 0 : 0.35;
  starLayers.forEach((l) => { l.position.y -= l.userData.v * dt * sp; if (l.position.y < -350) l.position.y += 350; });
  planet.position.y -= 1.2 * dt * sp; if (planet.position.y < -420) planet.position.y = 420;
  pm.rotation.y += dt * 0.05;
  if (mode === 'play') step(dt);
  else if (mode === 'over') fxStep(dt);
  if (showcase) { showcase.userData.inner.rotation.z += dt * 0.6; showcase.position.y = SHOW_Y() + Math.sin(now / 700) * 2; }
  if (msgT > 0) { msgT -= dt; if (msgT <= 0) $('msg').classList.remove('on'); }
  const sh = S && !calm.matches ? S.shake : 0;
  if (S) S.shake = Math.max(0, S.shake - dt * 2);
  cam.position.x = sh ? rnd(-1, 1) * sh * 2 : 0;
  cam.position.y = sh ? rnd(-1, 1) * sh * 2 : 0;
  R.render(scene, cam);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

loadAll().then(() => { $('load').hidden = true; toMenu(); }).catch(() => { $('load').textContent = 'The hangar could not load. Try refreshing.'; });
}
})();
