/* Gablaxy Print Lab: pick a bot, filament and gear, print it layer by layer, add the bot and its gear to the cart.
   Markup and config: sections/print-lab.liquid (one block per bot, each with its own product).
   Needs THREE (r128) and THREE.OrbitControls. */
(function () {
  const root = document.querySelector('[data-print-lab]');
  if (!root || !window.THREE) return;
  const $ = (k) => root.querySelector(`[data-pl="${k}"]`);
  const cfg = JSON.parse($('config').textContent);

  const HEX = { Black: '#1d1d22', Yellow: '#f2c51d', Red: '#d0283a', Pink: '#ff4fa3', Blue: '#2f76d8', Teal: '#17a596', White: '#f1f1ec', Orange: '#f2801d', Silver: '#b8bfc8', Gold: '#d6a63a', Green: '#3aa94a', Purple: '#7b4bc4', Grey: '#8a9099', Gray: '#8a9099' };
  const GEAR_COLS = Object.entries(HEX).slice(0, 8);
  const GEARP = cfg.gear || {};
  const GEAR_NAME = { helmet: 'Mecha helmet', pilot: 'Space pilot helmet', saucer: 'Saucer', shuttle: 'Shuttle' };
  const BOTS = (cfg.bots || []).filter((b) => cfg.models[b.model]).map((b) => {
    const variants = b.variants.filter((v) => v.available && HEX[v.color]);
    return { ...b, variants, cols: variants.length ? variants.map((v) => [v.color, HEX[v.color]]) : GEAR_COLS };
  });
  if (!BOTS.length) return;
  const RIDES = [['none', 'No ride', ''], ['saucer', 'Saucer', '72 mm'], ['shuttle', 'Shuttle', '180 mm']];
  const HATS = [['none', 'No helmet', ''], ['helmet', 'Mecha helmet', 'open face'], ['pilot', 'Pilot helmet', 'visor down']];
  const GEAR = ['helmet', 'pilot', 'saucer', 'shuttle'];
  const isHat = (p) => p === 'helmet' || p === 'pilot';
  const GRAMS = { melvin: 22.8, marvella: 22.4, mindi: 22.8, murt: 22.8, zed: 22.6, luma: 22.8, pro: 23.9, mk2: 4.3, mega: 150.4, helmet: 19, pilot: 27, saucer: 22.5, shuttle: 96.7 };
  const MINUTES = { mega: 420 }; // big prints use sparser infill, so not 7 min per gram
  const BYTES = { helmet: 25475, pilot: 29146, saucer: 120059, shuttle: 22428, mk2: 72080, mega: 239985 }; // others ~168 kB
  const NOFIT = { mk2: 'Mk. II is too tiny for the helmets and the rides.', mega: 'Mega Melvin is too big for the helmets and the rides.', pro: "Melvin Pro's headphones don't fit under the helmets." };
  const HELMET_Z = 40.29;
  const SEAT = { saucer: [0, 0, 12.5], shuttle: [0, -16.5, 26.5] };
  const ask = new URLSearchParams(location.search).get('bot');
  const pick = BOTS.find((b) => b.model === ask) || BOTS.find((b) => b.model === 'marvella') || BOTS[0];
  const st = { bot: pick.model, col: '', hat: 'helmet', ride: 'saucer', gcol: 'Teal' };
  const want = { hat: 'helmet', ride: 'saucer' };
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let busy = false;
  let loading = false;
  let anim = null;
  const bot = () => BOTS.find((b) => b.model === st.bot);
  const fixCol = () => { const cs = bot().cols; if (!cs.some((c) => c[0] === st.col)) st.col = (cs.find((c) => c[0] === 'Pink') || cs[0])[0]; };
  function fitGear() {
    const b = bot();
    st.hat = b.helmet ? want.hat : 'none';
    st.ride = b.rides ? want.ride : 'none';
  }
  fixCol();
  fitGear();

  /* ---------- panel ---------- */
  const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const opt = (k, v, t, s) => `<button type="button" class="print-lab__opt" data-k="${k}" data-v="${esc(v)}" aria-pressed="false">${esc(t)}${s ? `<small>${esc(s)}</small>` : ''}</button>`;
  $('bots').innerHTML = BOTS.map((b) => opt('bot', b.model, b.name, b.mood)).join('');
  $('hats').innerHTML = HATS.map((h) => opt('hat', ...h)).join('');
  $('rides').innerHTML = RIDES.map((r) => opt('ride', ...r)).join('');
  const sws = (k, cols) => cols.map(([n, h]) => `<button type="button" class="print-lab__sw" data-k="${k}" data-v="${esc(n)}" style="background:${h}" aria-label="${esc(n)}" aria-pressed="false"></button>`).join('');
  $('gcols').innerHTML = sws('gcol', GEAR_COLS);
  function drawCols() { $('cols').innerHTML = sws('col', bot().cols); }
  drawCols();
  root.addEventListener('click', (e) => {
    const b = e.target.closest('[data-k]');
    if (!b || !root.contains(b) || busy || b.disabled) return;
    const k = b.dataset.k;
    st[k] = b.dataset.v;
    if (k === 'ride') want.ride = st.ride;
    if (k === 'hat') want.hat = st.hat;
    if (k === 'bot') { fixCol(); fitGear(); drawCols(); }
    sync();
    show();
  });
  const parts = () => [st.bot, ...(st.hat !== 'none' ? [st.hat] : []), ...(st.ride !== 'none' ? [st.ride] : [])];
  const hasGear = () => st.hat !== 'none' || st.ride !== 'none';
  function sync() {
    const b = bot();
    root.querySelectorAll('[data-k]').forEach((x) => x.setAttribute('aria-pressed', st[x.dataset.k] === x.dataset.v));
    root.querySelectorAll('[data-k="ride"]').forEach((x) => { x.disabled = !b.rides && x.dataset.v !== 'none'; });
    root.querySelectorAll('[data-k="hat"]').forEach((x) => { x.disabled = !b.helmet && x.dataset.v !== 'none'; });
    $('gearnote').hidden = b.helmet && b.rides;
    $('gearnote').textContent = NOFIT[b.model] || `${b.name} doesn't fit all the gear.`;
    $('bn').textContent = b.name;
    $('cn').textContent = st.col;
    $('gn').textContent = st.gcol;
    $('gearcol').hidden = !hasGear();
    const g = parts().reduce((a, p) => a + GRAMS[p], 0);
    const m = Math.round(parts().reduce((a, p) => a + (MINUTES[p] || GRAMS[p] * 7), 0));
    $('grams').textContent = `About ${Math.round(g)} g of PLA`;
    $('time').textContent = `Real print: about ${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')} min`;
  }

  /* ---------- 3D ---------- */
  const box = $('chamber');
  const R = new THREE.WebGLRenderer({ antialias: true });
  R.setPixelRatio(Math.min(devicePixelRatio, 2));
  R.localClippingEnabled = true;
  box.prepend(R.domElement);
  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#05080D');
  const cam = new THREE.PerspectiveCamera(36, 1, 1, 3000);
  cam.up.set(0, 0, 1);
  cam.position.set(230, -330, 240);
  const ctl = new THREE.OrbitControls(cam, R.domElement);
  ctl.target.set(0, 0, 40);
  ctl.enableDamping = true;
  ctl.enableZoom = false;
  ctl.minDistance = 100;
  ctl.maxDistance = 700;
  ctl.maxPolarAngle = Math.PI * 0.49;
  ctl.autoRotateSpeed = 0.8;
  scene.add(new THREE.HemisphereLight('#dff2ff', '#203040', 0.75));
  const sun = new THREE.DirectionalLight('#ffffff', 0.9);
  sun.position.set(-150, -200, 300);
  scene.add(sun);
  const rim = new THREE.DirectionalLight('#7ff0ea', 0.3);
  rim.position.set(200, 180, 120);
  scene.add(rim);

  // bed (250 x 210 mm) with a grid
  const cv = document.createElement('canvas');
  cv.width = 1000;
  cv.height = 840;
  const c = cv.getContext('2d');
  c.fillStyle = '#22262c';
  c.fillRect(0, 0, 1000, 840);
  c.strokeStyle = 'rgba(255,255,255,.09)';
  c.lineWidth = 2;
  for (let x = 0; x <= 1000; x += 40) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 840); c.stroke(); }
  for (let y = 0; y <= 840; y += 40) { c.beginPath(); c.moveTo(0, y); c.lineTo(1000, y); c.stroke(); }
  c.fillStyle = 'rgba(255,255,255,.35)';
  c.font = '700 34px sans-serif';
  c.fillText('GABLAXY PRINT LAB', 30, 815);
  const bed = new THREE.Mesh(new THREE.BoxGeometry(250, 210, 3), new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(cv), roughness: 0.8 }));
  bed.position.z = -1.5;
  scene.add(bed);
  // frame, gantry and hotend
  const metal = new THREE.MeshStandardMaterial({ color: '#3a4656', roughness: 0.5, metalness: 0.4 });
  const orange = new THREE.MeshStandardMaterial({ color: '#ff6b2c', roughness: 0.6 });
  for (const sx of [-1, 1]) {
    const p = new THREE.Mesh(new THREE.BoxGeometry(14, 24, 250), metal);
    p.position.set(sx * 150, 40, 125);
    scene.add(p);
  }
  const top = new THREE.Mesh(new THREE.BoxGeometry(314, 24, 16), metal);
  top.position.set(0, 40, 258);
  scene.add(top);
  const gantry = new THREE.Group();
  scene.add(gantry);
  const rail = new THREE.Mesh(new THREE.BoxGeometry(300, 10, 10), metal);
  rail.position.set(0, 40, 22);
  gantry.add(rail);
  const head = new THREE.Group();
  gantry.add(head);
  const hb = new THREE.Mesh(new THREE.BoxGeometry(24, 22, 24), orange);
  hb.position.set(0, 0, 20);
  head.add(hb);
  const noz = new THREE.Mesh(new THREE.ConeGeometry(3, 8, 16), new THREE.MeshStandardMaterial({ color: '#d9b36b', metalness: 0.8, roughness: 0.3 }));
  noz.rotation.x = -Math.PI / 2;
  noz.position.z = 5;
  head.add(noz);
  const tip = new THREE.PointLight('#ff8a5c', 0, 60);
  tip.position.z = 2;
  head.add(tip);

  // models
  const plane = new THREE.Plane(new THREE.Vector3(0, 0, -1), 1e4);
  const geo = {};
  const objs = {};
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
  const hex = (n) => HEX[n] || '#8a9099';
  function make(name) {
    const grp = new THREE.Group();
    const front = new THREE.MeshStandardMaterial({ color: '#fff', roughness: 0.45, metalness: 0.05, flatShading: true, clippingPlanes: [plane] });
    const back = new THREE.MeshBasicMaterial({ color: '#ffb08a', side: THREE.BackSide, clippingPlanes: [plane] });
    grp.add(new THREE.Mesh(geo[name], back), new THREE.Mesh(geo[name], front));
    grp.userData = { front, back };
    scene.add(grp);
    return grp;
  }
  const PLACE = {
    solo: { bot: [0, 0] },
    helm: { bot: [-38, 0], helmet: [40, 0] },
    saucer: { saucer: [-50, 0], bot: [40, 0] },
    saucerhelm: { saucer: [-70, 0], bot: [0, 0], helmet: [66, 0] },
    shuttle: { shuttle: [-38, 0], bot: [86, -45] },
    shuttlehelm: { shuttle: [-38, 0], bot: [86, -45], helmet: [86, 48] },
  };
  const height = () => Math.max(...parts().map((p) => (geo[p] ? geo[p].boundingBox.max.z : 0)));
  function layout() {
    const hat = st.hat !== 'none';
    const place = PLACE[st.ride === 'none' ? (hat ? 'helm' : 'solo') : st.ride + (hat ? 'helm' : '')];
    for (const n in objs) objs[n].visible = false;
    for (const p of parts()) {
      const o = objs[p];
      if (!o) continue;
      const k = GEAR.includes(p) ? p : 'bot';
      const at = place[isHat(k) ? 'helmet' : k];
      o.visible = true;
      o.position.set(at[0], at[1], 0);
      const col = new THREE.Color(hex(k === 'bot' ? st.col : st.gcol));
      o.userData.front.color.copy(col);
      o.userData.back.color.copy(col.clone().lerp(new THREE.Color('#ffd0a0'), 0.55));
    }
    plane.constant = 1e4;
    $('order').hidden = true;
    $('added').hidden = true;
    $('lt').textContent = Math.round(height() / 0.15);
    $('ly').textContent = 0;
    $('bar').style.width = '0';
    $('phase').textContent = 'Ready to print';
    gantry.position.z = height() + 30;
    frame();
    ctl.autoRotate = !reduce;
  }
  // point the camera at what is on the bed, keeping the viewer's angle
  function frame(at) {
    const bb = new THREE.Box3();
    parts().forEach((p) => objs[p] && bb.expandByObject(objs[p]));
    const H = bb.max.z;
    const span = bb.max.x - bb.min.x;
    const tz = Math.max(18, H * 0.45);
    const t = at || new THREE.Vector3((bb.min.x + bb.max.x) / 2, 0, tz);
    t.z = tz;
    const dir = cam.position.clone().sub(ctl.target).normalize();
    ctl.target.copy(t);
    cam.position.copy(t).addScaledVector(dir, 465 * Math.min(1.3, Math.max(0.45, Math.max(H * 1.6, span * 0.55) / 110)));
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
      if (t >= 1) {
        i++;
        t0 = now;
        if (i >= steps.length) { anim = null; done(); }
      }
    };
  }
  $('go').addEventListener('click', () => {
    if (busy || loading || !parts().every((p) => objs[p])) return;
    busy = true;
    $('go').disabled = true;
    $('order').hidden = true;
    ctl.autoRotate = false;
    const H = height();
    const L = Math.round(H / 0.15);
    const bb = new THREE.Box3();
    parts().forEach((p) => bb.expandByObject(objs[p]));
    const me = objs[st.bot];
    const helm = st.hat !== 'none' ? objs[st.hat] : null;
    const ride = st.ride !== 'none' ? objs[st.ride] : null;
    const b0 = me.position.clone();
    const h0 = helm && helm.position.clone();
    const target = ride ? new THREE.Vector3(ride.position.x + SEAT[st.ride][0], ride.position.y + SEAT[st.ride][1], SEAT[st.ride][2]) : b0.clone();
    const steps = [
      { ms: reduce ? 1 : 1400, f: (t) => { $('phase').textContent = 'Heating up'; $('nz').textContent = Math.round(25 + 190 * t); $('bd').textContent = Math.round(25 + 35 * t); plane.constant = 0; } },
      { ms: reduce ? 1 : Math.min(16000, 6000 + H * 80), f: (t) => {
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
      { ms: reduce ? 1 : 700, f: (t) => { plane.constant = 1e4; tip.intensity = 0; gantry.position.z = H + 30 + 60 * ease(t); head.position.set(0, 0, 0); rail.position.y = 40; $('phase').textContent = 'Done printing'; $('nz').textContent = Math.round(215 - 120 * t); } },
    ];
    if (ride || helm) {
      steps.push({ ms: reduce ? 1 : 1200, f: (t) => { $('phase').textContent = 'Assembling'; me.position.lerpVectors(b0, target, ease(t)); me.position.z += Math.sin(Math.PI * t) * 45; } });
    }
    if (helm) {
      steps.push({ ms: reduce ? 1 : 1200, f: (t) => { const e = ease(t); helm.position.set(h0.x + (target.x - h0.x) * e, h0.y + (target.y - h0.y) * e, (target.z + HELMET_Z) * e + Math.sin(Math.PI * t) * 60); } });
    }
    run(steps, () => {
      busy = false;
      $('go').disabled = false;
      $('go').textContent = 'Print again';
      $('phase').textContent = 'Ready';
      $('eta').textContent = '';
      frame(target.clone());
      ctl.autoRotate = !reduce;
      showOrder();
    });
  });

  const variant = () => bot().variants.find((v) => v.color === st.col);
  const botName = () => bot().name;
  const gearVariant = (k) => ((GEARP[k] && GEARP[k].variants) || []).find((v) => v.available && v.color === st.gcol);
  const gearPicked = () => parts().filter((p) => GEAR.includes(p));
  let money = (c) => (c / 100).toFixed(2);
  try { const f = new Intl.NumberFormat(document.documentElement.lang || 'en-CA', { style: 'currency', currency: cfg.currency || 'CAD' }); money = (c) => f.format(c / 100); } catch (e) { /* plain numbers */ }
  const link = (url, text) => (url ? `<a href="${esc(url)}">${esc(text)}</a>` : esc(text));
  function showOrder() {
    const v = variant();
    const rows = [['Bot', `${link(bot().url, botName())} · ${esc(st.col)}${v ? ` · ${esc(v.price)}` : ''}`]];
    let cents = v ? v.cents : 0;
    gearPicked().forEach((k) => {
      const gv = gearVariant(k);
      const g = GEARP[k] || {};
      rows.push([isHat(k) ? 'Helmet' : 'Ride', `${link(g.url, GEAR_NAME[k])} · ${esc(st.gcol)} · ${gv ? esc(gv.price) : esc(cfg.gearNote)}`]);
      if (gv) cents += gv.cents;
    });
    rows.push(['Total', v ? `<span class="print-lab__price">${esc(money(cents))}</span>` : 'Not available']);
    $('sum').innerHTML = rows.map(([k, val]) => `<dt>${k}</dt><dd>${val}</dd>`).join('');
    $('cart').disabled = !v;
    $('order').hidden = false;
    $('added').hidden = true;
    $('order').scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
  }
  $('cart').addEventListener('click', async () => {
    const v = variant();
    if (!v) return;
    const msg = $('added');
    const gear = gearPicked().filter((k) => gearVariant(k));
    const items = [v.id, ...gear.map((k) => gearVariant(k).id)];
    $('cart').disabled = true;
    try {
      const r = await fetch(cfg.cartAdd, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ items: items.map((id) => ({ id, quantity: 1, properties: { 'Made in': 'Print Lab' } })) }),
      });
      if (!r.ok) throw new Error((await r.json()).description || 'Could not add to cart');
      const cart = await (await fetch(`${cfg.cartUrl}.js`)).json();
      document.querySelectorAll('.cart-count-bubble span[aria-hidden="true"]').forEach((s) => { s.textContent = cart.item_count; });
      const extra = gear.length ? `, ${gear.map((k) => GEAR_NAME[k].toLowerCase()).join(' and ')} in ${esc(st.gcol)}` : '';
      msg.innerHTML = `Added to your cart: ${esc(botName())} in ${esc(st.col)}${extra}. <a href="${cfg.cartUrl}">View cart</a>`;
    } catch (e) {
      msg.textContent = `${e.message}. Please try again.`;
    }
    msg.hidden = false;
    $('cart').disabled = false;
  });
  $('again').addEventListener('click', () => { if (!busy) show(); });

  /* ---------- loop + load ---------- */
  function size() {
    const w = box.clientWidth;
    const h = box.clientHeight;
    R.setSize(w, h, false);
    cam.aspect = w / h;
    cam.updateProjectionMatrix();
  }
  new ResizeObserver(size).observe(box);
  let visible = true;
  new IntersectionObserver((e) => { visible = e[0].isIntersecting; }).observe(box);
  function tick(now) {
    requestAnimationFrame(tick);
    if (anim) anim(now);
    if (!visible && !anim) return;
    ctl.update();
    R.render(scene, cam);
  }
  // models load when first needed, so a visit only downloads the bots someone looks at
  const jobs = {};
  const got = {};
  function load(n) {
    if (jobs[n]) return jobs[n];
    got[n] = 0;
    jobs[n] = fetch(cfg.models[n]).then(async (r) => {
      if (!r.ok) throw new Error(n);
      const rd = r.body.getReader();
      const chunks = [];
      let len = 0;
      for (;;) {
        const { done, value } = await rd.read();
        if (done) break;
        chunks.push(value);
        len += value.length;
        got[n] = len;
        progress();
      }
      const raw = new Uint8Array(len);
      let o = 0;
      for (const ch of chunks) { raw.set(ch, o); o += ch.length; }
      const text = new TextDecoder().decode(raw);
      const b = atob(text.slice(text.indexOf('"') + 1, text.lastIndexOf('"')));
      const all = new Uint8Array(b.length);
      for (let i = 0; i < b.length; i++) all[i] = b.charCodeAt(i);
      geo[n] = parse(all.buffer);
      objs[n] = make(n);
      objs[n].visible = false;
    });
    jobs[n].catch(() => { delete jobs[n]; });
    return jobs[n];
  }
  let need = [];
  function progress() {
    const tot = need.reduce((a, n) => a + (BYTES[n] || 168000), 0);
    const have = need.reduce((a, n) => a + (objs[n] ? BYTES[n] || 168000 : Math.min(got[n] || 0, BYTES[n] || 168000)), 0);
    $('lp').textContent = `${Math.min(99, Math.round((have / tot) * 100))}%`;
  }
  let req = 0;
  function show() {
    const ps = parts();
    const n = ++req;
    if (ps.every((p) => objs[p])) { loading = false; $('load').hidden = true; $('go').disabled = false; layout(); return; }
    loading = true;
    need = ps;
    $('go').disabled = true;
    $('load').hidden = false;
    $('load').innerHTML = `Loading ${esc(bot().name)}… <span data-pl="lp">0%</span>`;
    progress();
    Promise.all(ps.map(load)).then(() => { if (n === req) show(); }).catch(() => {
      if (n !== req) return;
      loading = false;
      $('load').textContent = 'The printer could not load this model. Try refreshing.';
    });
  }
  sync();
  size();
  show();
  requestAnimationFrame(tick);
})();
