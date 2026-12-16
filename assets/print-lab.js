/* Gablaxy Print Lab: build a scene of bots and gear, print it layer by layer, watch the crew climb aboard,
   then add the whole scene to the cart, copy a link to it, or save a picture.
   Markup and store data: sections/print-lab.liquid. Sizes, grams, seats and fits: assets/print-lab-catalog.js
   (window.PL_CATALOG, solved from the real STLs by 3d-models/shared/printlab_pack.py).
   Needs THREE (r128) and THREE.OrbitControls. */
(function () {
  const root = document.querySelector('[data-print-lab]');
  if (!root || !window.THREE || !window.PL_CATALOG) return;
  const $ = (k) => root.querySelector(`[data-pl="${k}"]`);
  const cfg = JSON.parse($('config').textContent);
  const CAT = window.PL_CATALOG;
  const PRODUCTS = cfg.products || {};

  const HEX = { Black: '#1d1d22', Yellow: '#f2c51d', Red: '#d0283a', Pink: '#ff4fa3', Blue: '#2f76d8', Teal: '#17a596', White: '#f1f1ec', Orange: '#f2801d' };
  const PALETTE = Object.keys(HEX);
  const MAX = 8;
  const BED = [250, 210];
  const TABS = [
    ['Series One', 'Series 1'], ['Series Two', 'Series 2'], ['Series Three', 'Series 3'],
    ['Wear', 'Helmets'], ['Ride', 'Rides'], ['Base', 'Bases'], ['Extra', 'Extras'],
  ];
  const PRESETS = [
    ['Shuttle crew', 'shuttle.Blue,melvin.Pink,yida.Teal,helmet.White,pilot.Orange'],
    ['Moon mission', 'moonbase.White,yida.Blue,jetpack.Red,planets.Yellow'],
    ['Nap time', 'sleeppod.Teal,zed.Yellow,miao.Orange'],
    ['Repair day', 'bay.Black,murt.Red,mk2.Orange'],
    ['Launch day', 'pad.Red,pod.Orange,luma.Pink,marvella.Yellow'],
    ['Full warship', 'warship.Black,melvin.Black,marvella.Pink,mindi.Teal,murt.Red,zed.White,luma.Yellow'],
    ['Mech battle', 'mech.Blue,melvin.Yellow'],
    ['Pets', 'gloop.Pink,sprocket.Orange,blip.Blue,pip.Teal,mew.Yellow,miao.Red,melvin.White'],
    ['Blocky pets', 'sprocket.Yellow,hopper.White,waddle.Black,oinky.Pink,chomp.Teal,slugger.Orange,turtle.Blue'],
  ];

  // items that can be ordered: a catalog entry with a product in the store
  const ITEMS = Object.keys(CAT).filter((k) => PRODUCTS[CAT[k].handle] && cfg.models[k]);
  if (!ITEMS.length) return;
  const product = (k) => PRODUCTS[CAT[k].handle];
  const colours = (k) => {
    const vs = product(k).variants.filter((v) => v.available && HEX[v.color]);
    return vs.length ? vs.map((v) => v.color) : PALETTE;
  };
  const variant = (it) => product(it.key).variants.find((v) => v.available && v.color === it.col);

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  let money = (c) => `$${(c / 100).toFixed(2)}`;
  try { const f = new Intl.NumberFormat(document.documentElement.lang || 'en-CA', { style: 'currency', currency: cfg.currency || 'CAD' }); money = (c) => f.format(c / 100); } catch (e) { /* plain */ }
  const hm = (m) => (m >= 60 ? `${Math.floor(m / 60)} h ${String(Math.round(m % 60)).padStart(2, '0')}` : `${Math.round(m)} min`);

  /* ---------- scene state ---------- */
  let uid = 0;
  let items = [];
  let tab = 'Series One';
  let busy = false;
  let loading = false;
  let printed = false;
  let anim = null;
  let mode = 'quick';
  const saved = { quick: [], build: [] }; // each mode keeps its own scene
  const pick = { home: '', crew: [], gear: [] }; // build-your-own choices, as catalog keys
  function nextColour(k) {
    const cs = colours(k);
    const used = items.map((i) => i.col);
    return cs.find((c) => !used.includes(c)) || cs[items.length % cs.length];
  }
  function add(k, col) {
    if (items.length >= MAX || !ITEMS.includes(k)) return;
    const cs = colours(k);
    items.push({ uid: ++uid, key: k, col: cs.includes(col) ? col : nextColour(k) });
  }
  function fromString(s) {
    items = [];
    String(s || '').split(',').forEach((p) => { const [k, c] = p.split('.'); if (k) add(k.trim(), (c || '').trim()); });
  }
  const toString = () => items.map((i) => `${i.key}.${i.col}`).join(',');

  /* ---------- build your own: choices -> scene ---------- */
  const isHome = (k) => (CAT[k].seats || []).length > 0;
  const fitsHome = (k) => !pick.home || (CAT[pick.home].seats || []).some((s) => s[k]);
  const seatsFree = () => (pick.home ? CAT[pick.home].seats.length : 4) - pick.crew.filter(fitsHome).length;
  function pickToItems() {
    const old = items.slice();
    const keys = [...(pick.home ? [pick.home] : []), ...pick.crew, ...pick.gear];
    const next = [];
    keys.forEach((k) => {
      const i = old.findIndex((x) => x.key === k);
      if (i >= 0) { next.push(old.splice(i, 1)[0]); return; }
      items = next;
      next.push({ uid: ++uid, key: k, col: nextColour(k) });
    });
    items = next;
  }
  function itemsToPick() {
    pick.home = (items.find((i) => isHome(i.key)) || {}).key || '';
    pick.crew = [...new Set(items.filter((i) => CAT[i.key].kind === 'bot').map((i) => i.key))];
    pick.gear = [...new Set(items.filter((i) => !isHome(i.key) && CAT[i.key].kind !== 'bot').map((i) => i.key))];
    pickToItems();
  }
  function drawBuild() {
    const price = (k) => { const v = product(k).variants.find((x) => x.available); return v ? v.price : ''; };
    const full = items.length >= MAX;
    const homes = ITEMS.filter(isHome);
    $('bhome').innerHTML = opt(`data-b="home" data-k="" aria-pressed="${!pick.home}"`, 'On the desk<small>no ride</small>')
      + homes.map((k) => {
        const n = CAT[k].seats.length;
        const lying = CAT[k].kind === 'bed';
        return opt(`data-b="home" data-k="${k}" aria-pressed="${pick.home === k}" ${!pick.home && full ? 'disabled' : ''}`,
          `${esc(CAT[k].name)}<small>${n} ${lying ? 'bed' : n > 1 ? 'seats' : 'seat'} · ${esc(price(k))}</small>`);
      }).join('');
    const free = seatsFree();
    $('broom').textContent = pick.home ? (free > 0 ? `${free} ${free > 1 ? 'seats' : 'seat'} left` : 'all seats taken') : 'pick one or more';
    $('bcrew').innerHTML = ITEMS.filter((k) => CAT[k].kind === 'bot').map((k) => {
      const on = pick.crew.includes(k);
      const fits = fitsHome(k);
      const off = !on && (full || (fits && pick.home && free <= 0));
      const sub = pick.home ? (fits ? (off && !full ? 'no seat left' : 'fits') : 'stands beside it') : `${CAT[k].group.replace('Series ', 'S. ')}`;
      return opt(`data-b="crew" data-k="${k}" aria-pressed="${on}" ${off ? 'disabled' : ''}`, `${esc(CAT[k].name)}<small>${esc(sub)} · ${esc(price(k))}</small>`);
    }).join('');
    $('bgear').innerHTML = ITEMS.filter((k) => !isHome(k) && CAT[k].kind !== 'bot').map((k) => {
      const on = pick.gear.includes(k);
      const c = CAT[k];
      let sub = c.kind === 'hat' ? 'helmet' : c.kind === 'pack' ? 'clips on a back' : 'extra';
      if (c.wornBy) {
        const who = pick.crew.filter((b) => c.wornBy.includes(b));
        if (pick.crew.length) sub = who.length ? `fits ${CAT[who[0]].name}${who.length > 1 ? ` +${who.length - 1}` : ''}` : 'fits no one picked';
      }
      return opt(`data-b="gear" data-k="${k}" aria-pressed="${on}" ${!on && full ? 'disabled' : ''}`, `${esc(c.name)}<small>${esc(sub)} · ${esc(price(k))}</small>`);
    }).join('');
  }
  function choose(kind, k) {
    if (kind === 'home') pick.home = pick.home === k ? '' : k;
    else {
      const list = pick[kind];
      const i = list.indexOf(k);
      if (i >= 0) list.splice(i, 1); else list.push(k);
    }
    pickToItems();
  }
  function setMode(m) {
    if (m === mode) return;
    saved[mode] = items;
    mode = m;
    items = saved[m];
    if (m === 'build') itemsToPick();
    else if (!items.length) fromString(PRESETS[0][1]);
    root.querySelectorAll('[data-mode]').forEach((b) => b.setAttribute('aria-selected', b.dataset.mode === m));
    $('quick').hidden = m !== 'quick';
    $('build').hidden = m !== 'build';
    $('scenehead').textContent = m === 'build' ? '4. Colours and fit' : '2. Your scene';
  }

  /* ---------- who goes where ---------- */
  // bots take the first free seat they fit (rides, bases, beds, in the order they were added);
  // helmets and the jetpack go on the first standing bot that fits them
  function assign() {
    const seats = [];
    items.forEach((h) => (CAT[h.key].seats || []).forEach((fits, i) => seats.push({ h, i, fits, used: null })));
    const notes = {};
    items.forEach((i) => { i.mount = null; i.on = null; i.hat = null; i.pack = null; });
    const bots = items.filter((i) => CAT[i.key].kind === 'bot');
    bots.forEach((b) => {
      const s = seats.find((x) => !x.used && x.fits[b.key]);
      if (s) {
        s.used = b;
        b.mount = { h: s.h, t: s.fits[b.key], lying: s.fits[b.key].r[0] !== 0 };
        const n = (CAT[s.h.key].seats || []).length;
        notes[b.uid] = `${b.mount.lying ? 'Lies in' : CAT[s.h.key].kind === 'ride' ? 'Rides' : 'Stands in'} the ${CAT[s.h.key].name}${n > 1 ? `, seat ${s.i + 1}` : ''}`;
      } else if (seats.some((x) => !x.used)) {
        notes[b.uid] = `Doesn't fit a free seat here, so ${CAT[b.key].name} stands next to it`;
        notes[b.uid + 'no'] = true;
      } else {
        notes[b.uid] = 'Stands on the desk';
      }
    });
    // the pickiest gear goes first, so a helmet that fits more bots doesn't take the only bot another one fits
    const fitCount = (g) => bots.filter((x) => CAT[g.key].wornBy.includes(x.key)).length;
    items.filter((i) => ['hat', 'pack'].includes(CAT[i.key].kind)).sort((a, b) => fitCount(a) - fitCount(b)).forEach((g) => {
      const slot = CAT[g.key].kind;
      // a seat lists the helmets that still fit there (none in the tank hatch or the mech's cockpit)
      const roomy = (x) => !(x.mount && x.mount.lying) && !(slot === 'hat' && x.mount && x.mount.t.hats && !x.mount.t.hats.includes(g.key));
      const b = bots.find((x) => !x[slot] && CAT[g.key].wornBy.includes(x.key) && roomy(x));
      const tight = bots.find((x) => !x[slot] && CAT[g.key].wornBy.includes(x.key) && !(x.mount && x.mount.lying) && !roomy(x));
      if (b) {
        b[slot] = g;
        g.on = b;
        notes[g.uid] = `Worn by ${CAT[b.key].name}`;
      } else if (tight) {
        notes[g.uid] = `Doesn't fit in the ${CAT[tight.mount.h.key].name} with ${CAT[tight.key].name}, so it sits on the desk`;
        notes[g.uid + 'no'] = true;
      } else {
        notes[g.uid] = bots.length ? `No bot here can wear it (${CAT[g.key].wornBy.map((k) => CAT[k].name).slice(0, 4).join(', ')}… can)` : 'Add a bot to wear it';
        notes[g.uid + 'no'] = true;
      }
    });
    items.filter((i) => (CAT[i.key].seats || []).length).forEach((h) => {
      const n = seats.filter((s) => s.h === h);
      const used = n.filter((s) => s.used).length;
      notes[h.uid] = `${used} of ${n.length} ${n.length > 1 ? 'seats' : 'seat'} taken`;
    });
    return notes;
  }

  /* ---------- panel ---------- */
  const opt = (attrs, html) => `<button type="button" class="print-lab__opt" ${attrs}>${html}</button>`;
  $('presets').innerHTML = PRESETS.filter(([, s]) => s.split(',').every((p) => ITEMS.includes(p.split('.')[0])))
    .map(([n, s]) => opt(`data-preset="${esc(s)}"`, esc(n))).join('');
  $('tabs').innerHTML = TABS.filter(([g]) => ITEMS.some((k) => CAT[k].group === g))
    .map(([g, n]) => `<button type="button" class="print-lab__tab" role="tab" data-tab="${esc(g)}" aria-selected="false">${esc(n)}</button>`).join('');
  function drawAdd() {
    root.querySelectorAll('[data-tab]').forEach((t) => t.setAttribute('aria-selected', t.dataset.tab === tab));
    $('add').innerHTML = ITEMS.filter((k) => CAT[k].group === tab).map((k) => {
      const c = CAT[k];
      const v = product(k).variants.find((x) => x.available);
      return opt(`data-add="${k}" ${items.length >= MAX ? 'disabled' : ''}`, `<span>${esc(c.name)}<small>${esc(v ? v.price : '')}</small></span><b aria-hidden="true">+</b>`);
    }).join('');
    $('room').textContent = items.length >= MAX ? `the scene is full (${MAX})` : `up to ${MAX} pieces`;
  }
  const sws = (it) => colours(it.key).map((n) => `<button type="button" class="print-lab__sw" data-col="${it.uid}" data-v="${esc(n)}" style="background:${HEX[n]}" aria-label="${esc(CAT[it.key].name)} in ${esc(n)}" aria-pressed="${n === it.col}"></button>`).join('');
  function drawScene() {
    const notes = assign();
    $('count').textContent = items.length ? `${items.length} piece${items.length > 1 ? 's' : ''}` : '';
    $('scene').innerHTML = items.length ? items.map((it) => {
      const c = CAT[it.key];
      const p = product(it.key);
      const v = variant(it);
      return `<li class="print-lab__item">
        <div class="print-lab__item-top"><strong><a href="${esc(p.url)}">${esc(c.name)}</a></strong>
        <span class="print-lab__price">${esc(v ? v.price : 'Not in this colour')}</span>
        <button type="button" class="print-lab__x" data-del="${it.uid}" aria-label="Remove ${esc(c.name)}">×</button></div>
        <span class="print-lab__fit${notes[it.uid + 'no'] ? ' print-lab__fit--no' : ''}">${esc(it.col)} · ${c.estimated ? '~' : ''}${Math.round(c.grams)} g · ${c.estimated ? '~' : ''}${hm(c.minutes)}${notes[it.uid] ? ` · ${esc(notes[it.uid])}` : ''}</span>
        <div class="print-lab__sws">${sws(it)}</div></li>`;
    }).join('') : `<li class="print-lab__empty">${mode === 'build' ? 'Nothing picked yet. Choose a ride or home, then your crew.' : 'Your scene is empty. Add a bot, or start from a quick scene.'}</li>`;
    drawStats();
    drawPhotos();
    drawAdd();
    drawBuild();
    $('go').disabled = !items.length || busy || loading;
    const qs = [mode === 'build' ? 'mode=build' : '', items.length ? `scene=${encodeURIComponent(toString())}` : ''].filter(Boolean).join('&');
    try { history.replaceState(null, '', `${location.pathname}${qs ? `?${qs}` : ''}`); } catch (e) { /* ignore */ }
  }
  function drawStats() {
    if (!items.length) { $('stats').innerHTML = ''; return; }
    const g = items.reduce((a, i) => a + CAT[i.key].grams, 0);
    const m = items.reduce((a, i) => a + CAT[i.key].minutes, 0);
    const est = items.some((i) => CAT[i.key].estimated) ? '~' : '';
    const L = Math.max(...items.map((i) => CAT[i.key].layers));
    const cell = (k, v) => `<div class="print-lab__stat"><span>${k}</span><b>${v}</b></div>`;
    $('stats').innerHTML = cell('PLA', `${est}${Math.round(g)} g`) + cell('Print time', `${est}${hm(m)}`) + cell('Layers', `${L} × 0.15 mm`);
  }
  function drawPhotos() {
    const seen = new Set();
    const ph = [];
    items.forEach((i) => {
      const p = product(i.key);
      if (seen.has(i.key)) return;
      seen.add(i.key);
      (p.photos || []).slice(0, 2).forEach((x) => ph.push([p, x, CAT[i.key].name]));
    });
    $('photowrap').hidden = !ph.length;
    $('photos').innerHTML = ph.slice(0, 8).map(([p, x, n]) => `<li><a href="${esc(p.url)}"><img src="${esc(x.src)}" alt="${esc(x.alt)}" loading="lazy" width="150" height="150"><span>${esc(n)}</span></a></li>`).join('');
  }
  root.addEventListener('click', (e) => {
    const t = e.target.closest('button');
    if (!t || !root.contains(t) || t.disabled) return;
    if (t.dataset.tab) { tab = t.dataset.tab; drawAdd(); return; }
    if (busy) return;
    if (t.dataset.mode) { setMode(t.dataset.mode); changed(); return; }
    if (t.dataset.b) { choose(t.dataset.b, t.dataset.k); changed(); return; }
    if (t.dataset.pl === 'bclear') { pick.home = ''; pick.crew = []; pick.gear = []; items = []; changed(); return; }
    if (t.dataset.preset) { fromString(t.dataset.preset); changed(); return; }
    if (t.dataset.add) { add(t.dataset.add); changed(); return; }
    if (t.dataset.del) { items = items.filter((i) => String(i.uid) !== t.dataset.del); if (mode === 'build') itemsToPick(); changed(); return; }
    if (t.dataset.col) {
      const it = items.find((i) => String(i.uid) === t.dataset.col);
      if (it) { it.col = t.dataset.v; drawScene(); paint(); hideOrder(); }
    }
  });
  function changed() { printed = false; drawScene(); show(); }

  /* ---------- 3D ---------- */
  const box = $('chamber');
  const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  R.setPixelRatio(Math.min(devicePixelRatio, 2));
  R.localClippingEnabled = true;
  box.prepend(R.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#140B3A');
  const cam = new THREE.PerspectiveCamera(36, 1, 1, 5000);
  cam.up.set(0, 0, 1);
  cam.position.set(230, -330, 240);
  const ctl = new THREE.OrbitControls(cam, R.domElement);
  ctl.target.set(0, 0, 40);
  ctl.enableDamping = true;
  ctl.enableZoom = false;
  ctl.maxPolarAngle = Math.PI * 0.49;
  ctl.autoRotateSpeed = 0.6;
  scene.add(new THREE.HemisphereLight('#f1ecff', '#2a2050', 0.75));
  const sun = new THREE.DirectionalLight('#ffffff', 0.9);
  sun.position.set(-150, -200, 300);
  scene.add(sun);
  const rim = new THREE.DirectionalLight('#ffe28a', 0.3);
  rim.position.set(200, 180, 120);
  scene.add(rim);

  // bed: grows with the scene; the dashed outline is one real MK4S plate (250 x 210 mm)
  const bed = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 3), new THREE.MeshStandardMaterial({ color: '#2a2450', roughness: 0.85 }));
  bed.position.z = -1.5;
  scene.add(bed);
  let grid = null;
  const plate = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints([[-125, -105], [125, -105], [125, 105], [-125, 105]].map(([x, y]) => new THREE.Vector3(x, y, 0.2))), new THREE.LineBasicMaterial({ color: '#F2C51D', transparent: true, opacity: 0.35 }));
  scene.add(plate);
  const metal = new THREE.MeshStandardMaterial({ color: '#3a4656', roughness: 0.5, metalness: 0.4 });
  const gantry = new THREE.Group();
  scene.add(gantry);
  const rail = new THREE.Mesh(new THREE.BoxGeometry(1, 10, 10), metal);
  gantry.add(rail);
  const head = new THREE.Group();
  gantry.add(head);
  const hb = new THREE.Mesh(new THREE.BoxGeometry(24, 22, 24), new THREE.MeshStandardMaterial({ color: '#ff6b2c', roughness: 0.6 }));
  hb.position.z = 20;
  head.add(hb);
  const noz = new THREE.Mesh(new THREE.ConeGeometry(3, 8, 16), new THREE.MeshStandardMaterial({ color: '#d9b36b', metalness: 0.8, roughness: 0.3 }));
  noz.rotation.x = -Math.PI / 2;
  noz.position.z = 5;
  head.add(noz);
  const tip = new THREE.PointLight('#ff8a5c', 0, 60);
  tip.position.z = 2;
  head.add(tip);
  function sizeBed(w, d) {
    bed.scale.set(w, d, 1);
    if (grid) scene.remove(grid);
    const n = Math.ceil(Math.max(w, d) / 10);
    grid = new THREE.GridHelper(n * 10, n, '#4a3f86', '#352b6a');
    grid.rotation.x = Math.PI / 2;
    grid.position.z = 0.05;
    grid.scale.set(w / (n * 10), 1, d / (n * 10));
    scene.add(grid);
    rail.scale.x = w + 20;
  }

  // meshes
  const plane = new THREE.Plane(new THREE.Vector3(0, 0, -1), 1e4);
  const geo = {};
  function parse(buf) {
    const dv = new DataView(buf);
    const nv = dv.getUint32(0, true);
    const nt = dv.getUint32(4, true);
    const q = new Int16Array(buf, 8, nv * 3);
    const p = new Float32Array(nv * 3);
    for (let i = 0; i < p.length; i++) p[i] = q[i] * 0.01;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, 8 + nv * 6, nt * 3), 1));
    g.computeVertexNormals();
    g.computeBoundingBox();
    return g;
  }
  const objs = {}; // by item uid
  function make(it) {
    const grp = new THREE.Group();
    grp.rotation.order = 'ZYX'; // x first, then z: the same order the seat solver used
    const front = new THREE.MeshStandardMaterial({ color: '#fff', roughness: 0.45, metalness: 0.05, flatShading: true, clippingPlanes: [plane] });
    const back = new THREE.MeshBasicMaterial({ color: '#ffb08a', side: THREE.BackSide, clippingPlanes: [plane] });
    grp.add(new THREE.Mesh(geo[it.key], back), new THREE.Mesh(geo[it.key], front));
    // parts that come with it in their own colour (the mech's black shield)
    (CAT[it.key].parts || []).forEach((pt) => {
      if (!geo[pt.key]) return;
      const c = new THREE.Color(pt.color);
      const pf = new THREE.MeshStandardMaterial({ color: c, roughness: 0.45, metalness: 0.05, flatShading: true, clippingPlanes: [plane] });
      const pb = new THREE.MeshBasicMaterial({ color: c.clone().lerp(new THREE.Color('#ffd0a0'), 0.55), side: THREE.BackSide, clippingPlanes: [plane] });
      grp.add(new THREE.Mesh(geo[pt.key], pb), new THREE.Mesh(geo[pt.key], pf));
    });
    grp.userData = { front, back, key: it.key };
    scene.add(grp);
    return grp;
  }
  function paint() {
    items.forEach((it) => {
      const o = objs[it.uid];
      if (!o) return;
      const col = new THREE.Color(HEX[it.col] || '#8a9099');
      o.userData.front.color.copy(col);
      o.userData.back.color.copy(col.clone().lerp(new THREE.Color('#ffd0a0'), 0.55));
    });
  }
  const deg = (d) => (d * Math.PI) / 180;
  // where each piece sits on the bed while printing: rows, biggest first
  function bedLayout() {
    const order = items.slice().sort((a, b) => CAT[b.key].size[1] - CAT[a.key].size[1]);
    const W = Math.max(BED[0], ...items.map((i) => CAT[i.key].size[0] + 10));
    const pos = {};
    let x = 0; let y = 0; let rowD = 0; let maxX = 0;
    order.forEach((it) => {
      const s = CAT[it.key].size;
      if (x > 0 && x + s[0] > W) { y += rowD + 10; x = 0; rowD = 0; }
      pos[it.uid] = [x, y, s];
      x += s[0] + 10; rowD = Math.max(rowD, s[1]); maxX = Math.max(maxX, x - 10);
    });
    const D = y + rowD;
    for (const u in pos) {
      const [px, py, s] = pos[u];
      const m = CAT[items.find((i) => String(i.uid) === u).key].min;
      pos[u] = new THREE.Vector3(px - maxX / 2 - m[0], -(py - D / 2) - s[1] - m[1], 0);
    }
    return { pos, W: Math.max(maxX, 200) + 40, D: Math.max(D, 160) + 40 };
  }
  // where each piece ends up once the crew has climbed aboard
  function finalPose(it, start) {
    const p = start[it.uid].clone();
    const r = [0, 0, 0];
    if (it.mount) {
      const h = start[it.mount.h.uid];
      const t = it.mount.t;
      p.set(h.x + t.p[0], h.y + t.p[1], t.p[2]);
      r[0] = t.r[0]; r[2] = t.r[2];
    }
    return { p, r };
  }
  let place = null;
  function layout() {
    for (const u in objs) objs[u].visible = false;
    if (!items.length) {
      // an empty plate: show one real MK4S bed, ready for the first piece
      place = null;
      sizeBed(270, 230);
      ['lt', 'ly'].forEach((k) => { $(k).textContent = 0; });
      $('bar').style.width = '0';
      $('phase').textContent = 'Pick something to print';
      gantry.position.z = 60;
      ctl.target.set(0, 0, 20);
      cam.position.set(240, -380, 300);
      return;
    }
    const L = bedLayout();
    sizeBed(L.W, L.D);
    const start = L.pos;
    const end = {};
    items.forEach((it) => { if (CAT[it.key].kind !== 'hat' && CAT[it.key].kind !== 'pack') end[it.uid] = finalPose(it, start); });
    items.forEach((it) => {
      if (!it.on) { if (!end[it.uid]) end[it.uid] = { p: start[it.uid].clone(), r: [0, 0, 0] }; return; }
      const b = end[it.on.uid].p;
      end[it.uid] = { p: new THREE.Vector3(b.x, b.y, b.z + (CAT[it.key].kind === 'hat' ? CAT[it.key].z : 0)), r: [0, 0, 0] };
    });
    place = { start, end };
    items.forEach((it) => {
      const o = objs[it.uid];
      if (!o) return;
      o.visible = true;
      const s = printed ? end[it.uid] : { p: start[it.uid], r: [0, 0, 0] };
      o.position.copy(s.p);
      o.rotation.set(deg(s.r[0]), deg(s.r[1]), deg(s.r[2]));
    });
    paint();
    plane.constant = 1e4;
    const H = height();
    $('lt').textContent = Math.round(H / 0.15);
    $('ly').textContent = printed ? Math.round(H / 0.15) : 0;
    $('bar').style.width = printed ? '100%' : '0';
    $('phase').textContent = printed ? 'Printed' : 'Ready to print';
    gantry.position.z = H + 30;
    frame();
    ctl.autoRotate = !reduce;
  }
  const height = () => Math.max(10, ...items.map((i) => CAT[i.key].size[2]));
  function frame() {
    const bb = new THREE.Box3();
    items.forEach((i) => objs[i.uid] && objs[i.uid].visible && bb.expandByObject(objs[i.uid]));
    if (bb.isEmpty()) return;
    const c = bb.getCenter(new THREE.Vector3());
    const sz = bb.getSize(new THREE.Vector3());
    const t = new THREE.Vector3(c.x, c.y, Math.max(18, sz.z * 0.42));
    const dir = cam.position.clone().sub(ctl.target).normalize();
    ctl.target.copy(t);
    const span = Math.max(sz.x, sz.y * 0.9, sz.z * 1.5, 90);
    cam.position.copy(t).addScaledVector(dir, span * 2.35 / (cam.aspect < 1 ? cam.aspect * 1.1 : 1));
  }

  /* ---------- print + assemble ---------- */
  const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);
  function run(steps, done) {
    let i = 0;
    let t0 = performance.now();
    anim = (now) => {
      const s = steps[i];
      const t = Math.min(1, (now - t0) / s.ms);
      s.f(t);
      if (t >= 1) { i++; t0 = now; if (i >= steps.length) { anim = null; done(); } }
    };
  }
  function move(list, t) {
    const e = ease(t);
    list.forEach((it) => {
      const o = objs[it.uid];
      const a = { p: place.start[it.uid], r: [0, 0, 0] };
      const b = place.end[it.uid];
      o.position.lerpVectors(a.p, b.p, e);
      o.position.z += Math.sin(Math.PI * t) * 50;
      o.rotation.set(deg(b.r[0] * e), 0, deg(b.r[2] * e));
    });
  }
  $('go').addEventListener('click', () => {
    if (busy || loading || !items.length || !items.every((i) => objs[i.uid])) return;
    busy = true;
    printed = false;
    layout();
    hideOrder();
    $('go').disabled = true;
    ctl.autoRotate = false;
    const H = height();
    const L = Math.round(H / 0.15);
    const bb = new THREE.Box3();
    items.forEach((i) => bb.expandByObject(objs[i.uid]));
    const steps = [
      { ms: reduce ? 1 : 1400, f: (t) => { $('phase').textContent = 'Heating up'; $('nz').textContent = Math.round(25 + 190 * t); $('bd').textContent = Math.round(25 + 35 * t); plane.constant = 0; } },
      { ms: reduce ? 1 : Math.min(18000, 6000 + H * 80), f: (t) => {
        const z = H * t;
        plane.constant = z;
        $('phase').textContent = 'Printing';
        $('ly').textContent = Math.round(L * t);
        $('bar').style.width = `${t * 100}%`;
        $('eta').textContent = `${Math.round(t * 100)}%`;
        gantry.position.z = z;
        const u = t * L * 0.9;
        head.position.x = bb.min.x + (bb.max.x - bb.min.x) * (0.5 + 0.5 * Math.sin(u * 2.1));
        head.position.y = bb.min.y + (bb.max.y - bb.min.y) * (0.5 + 0.5 * Math.sin(u * 0.37));
        rail.position.y = head.position.y;
        tip.intensity = 1.4;
      } },
      { ms: reduce ? 1 : 700, f: (t) => { plane.constant = 1e4; tip.intensity = 0; gantry.position.z = H + 30 + 60 * ease(t); head.position.set(0, 0, 0); $('phase').textContent = 'Done printing'; $('nz').textContent = Math.round(215 - 120 * t); } },
    ];
    const riders = items.filter((i) => i.mount);
    const worn = items.filter((i) => i.on);
    if (riders.length) steps.push({ ms: reduce ? 1 : 1400, f: (t) => { $('phase').textContent = 'Crew boarding'; move(riders, t); } });
    if (worn.length) steps.push({ ms: reduce ? 1 : 1300, f: (t) => { $('phase').textContent = 'Suiting up'; move(worn, t); } });
    run(steps, () => {
      busy = false;
      printed = true;
      $('go').disabled = false;
      $('go').textContent = 'Print again';
      $('phase').textContent = 'Printed';
      $('eta').textContent = '';
      frame();
      ctl.autoRotate = !reduce;
      showOrder();
    });
  });

  /* ---------- order, share, picture ---------- */
  function hideOrder() { $('order').hidden = true; $('added').hidden = true; }
  function showOrder() {
    const rows = items.map((it) => {
      const v = variant(it);
      const p = product(it.key);
      return [CAT[it.key].name, `<a href="${esc(p.url)}">${esc(p.title)}</a> · ${esc(it.col)} · ${v ? esc(v.price) : 'not in this colour'}`];
    });
    const cents = items.reduce((a, i) => a + ((variant(i) || {}).cents || 0), 0);
    rows.push(['Total', `<span class="print-lab__price">${esc(money(cents))}</span>`]);
    $('sum').innerHTML = rows.map(([k, val]) => `<dt>${esc(k)}</dt><dd>${val}</dd>`).join('');
    $('cart').disabled = !items.some((i) => variant(i));
    $('order').hidden = false;
    $('order').scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
  }
  $('cart').addEventListener('click', async () => {
    const qty = {};
    items.forEach((i) => { const v = variant(i); if (v) qty[v.id] = (qty[v.id] || 0) + 1; });
    const msg = $('added');
    $('cart').disabled = true;
    try {
      const r = await fetch(cfg.cartAdd, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ items: Object.entries(qty).map(([id, quantity]) => ({ id: Number(id), quantity, properties: { 'Made in': 'Print Lab' } })) }),
      });
      if (!r.ok) throw new Error((await r.json()).description || 'Could not add to cart');
      const cart = await (await fetch(`${cfg.cartUrl}.js`)).json();
      document.querySelectorAll('.cart-count-bubble span[aria-hidden="true"]').forEach((s) => { s.textContent = cart.item_count; });
      const n = Object.values(qty).reduce((a, b) => a + b, 0);
      msg.innerHTML = `Added ${n} piece${n > 1 ? 's' : ''} to your cart. <a href="${cfg.cartUrl}">View cart</a>`;
    } catch (e) {
      msg.textContent = `${e.message}. Please try again.`;
    }
    msg.hidden = false;
    $('cart').disabled = false;
  });
  function toast(text) {
    const t = $('toast');
    t.textContent = text;
    t.hidden = false;
    clearTimeout(toast.h);
    toast.h = setTimeout(() => { t.hidden = true; }, 3500);
  }
  $('share').addEventListener('click', async () => {
    const url = `${location.origin}${location.pathname}?${mode === 'build' ? 'mode=build&' : ''}scene=${encodeURIComponent(toString())}`;
    try {
      if (navigator.share && matchMedia('(pointer: coarse)').matches) { await navigator.share({ title: 'My Gablaxy Print Lab scene', url }); return; }
      await navigator.clipboard.writeText(url);
      toast('Link copied. Anyone who opens it sees this scene.');
    } catch (e) { toast(url); }
  });
  $('snap').addEventListener('click', () => {
    R.render(scene, cam);
    const a = document.createElement('a');
    a.download = 'gablaxy-print-lab.png';
    a.href = R.domElement.toDataURL('image/png');
    a.click();
    toast('Picture saved.');
  });

  /* ---------- loop + load ---------- */
  function size() {
    const w = box.clientWidth;
    const h = box.clientHeight;
    R.setSize(w, h, false);
    cam.aspect = w / h;
    cam.updateProjectionMatrix();
  }
  new ResizeObserver(() => { size(); if (!busy) frame(); }).observe(box);
  let visible = true;
  new IntersectionObserver((e) => { visible = e[0].isIntersecting; }).observe(box);
  function tick(now) {
    requestAnimationFrame(tick);
    if (anim) anim(now);
    if (!visible && !anim) return;
    ctl.update();
    R.render(scene, cam);
  }
  // models load the first time a piece is picked, so a visit only downloads what someone looks at
  const jobs = {};
  const got = {};
  function load(k) {
    if (jobs[k]) return jobs[k];
    got[k] = 0;
    jobs[k] = fetch(cfg.models[k]).then(async (r) => {
      if (!r.ok) throw new Error(k);
      const rd = r.body.getReader();
      const chunks = [];
      let len = 0;
      for (;;) {
        const { done, value } = await rd.read();
        if (done) break;
        chunks.push(value);
        len += value.length;
        got[k] = len;
        progress();
      }
      const raw = new Uint8Array(len);
      let o = 0;
      for (const ch of chunks) { raw.set(ch, o); o += ch.length; }
      const text = new TextDecoder().decode(raw);
      const b = atob(text.slice(text.indexOf('"') + 1, text.lastIndexOf('"')));
      const all = new Uint8Array(b.length);
      for (let i = 0; i < b.length; i++) all[i] = b.charCodeAt(i);
      geo[k] = parse(all.buffer);
    });
    jobs[k].catch(() => { delete jobs[k]; });
    return jobs[k];
  }
  let need = [];
  const PART_BYTES = {};
  Object.values(CAT).forEach((c) => (c.parts || []).forEach((pt) => { PART_BYTES[pt.key] = pt.bytes; }));
  const bytesOf = (k) => (CAT[k] ? CAT[k].bytes : PART_BYTES[k] || 1);
  function progress() {
    const tot = need.reduce((a, k) => a + bytesOf(k), 0) || 1;
    const have = need.reduce((a, k) => a + (geo[k] ? bytesOf(k) : Math.min(got[k] || 0, bytesOf(k))), 0);
    const lp = $('lp');
    if (lp) lp.textContent = `${Math.min(99, Math.round((have / tot) * 100))}%`;
  }
  let req = 0;
  function show() {
    // drop meshes of removed pieces, make meshes for new ones
    for (const u in objs) if (!items.some((i) => String(i.uid) === u)) { scene.remove(objs[u]); delete objs[u]; }
    hideOrder();
    $('go').textContent = 'Print it';
    const keys = [...new Set(items.flatMap((i) => [i.key, ...(CAT[i.key].parts || []).filter((pt) => cfg.models[pt.key]).map((pt) => pt.key)]))];
    const n = ++req;
    if (keys.every((k) => geo[k])) {
      items.forEach((i) => { if (!objs[i.uid]) objs[i.uid] = make(i); });
      loading = false;
      $('load').hidden = true;
      $('go').disabled = !items.length;
      assign();
      layout();
      return;
    }
    loading = true;
    need = keys;
    $('go').disabled = true;
    $('load').hidden = false;
    $('load').innerHTML = 'Loading models… <span data-pl="lp">0%</span>';
    progress();
    Promise.all(keys.map(load)).then(() => { if (n === req) show(); }).catch(() => {
      if (n !== req) return;
      loading = false;
      $('load').textContent = 'The printer could not load a model. Try refreshing.';
    });
  }

  const q = new URLSearchParams(location.search);
  if (q.get('scene')) fromString(q.get('scene'));
  else if (q.get('bot')) fromString(q.get('bot'));
  if (q.get('mode') === 'build') {
    const shared = items;
    setMode('build');
    items = shared;
    itemsToPick();
  } else if (!items.length) fromString(PRESETS[0][1]);
  if (items.length) tab = CAT[items.find((i) => CAT[i.key].kind === 'bot') ? items.find((i) => CAT[i.key].kind === 'bot').key : items[0].key].group;
  drawScene();
  size();
  show();
  requestAnimationFrame(tick);
})();
