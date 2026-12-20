/* Build Your Own Bot: live 3D preview on the product page.
   The bot is put together from the same parts the printed bot is made of (3d-models/crew/custom_bot.py --parts):
   one body per mood with a blank chest plate, plus antennae, ears, arms and cheeks. The name is drawn on the plate.
   Needs THREE (r128) and THREE.OrbitControls. BuildBot3D(host, urls) returns { set(state) } or null without WebGL. */
(function () {
  const MM = 0.85;                                             // parts are stored at print size (85%)
  const PLATE = { x: 0, y: -13.55 * MM, z: 31 * MM, w: 30 * MM, h: 13 * MM };   // chest plate, in print mm
  const PX = 40;                                               // texture pixels per mm

  function parse(text) {
    const b = atob(text.slice(text.indexOf('"') + 1, text.lastIndexOf('"')));
    const u8 = new Uint8Array(b.length);
    for (let i = 0; i < b.length; i++) u8[i] = b.charCodeAt(i);
    const dv = new DataView(u8.buffer);
    const nv = dv.getUint32(0, true), nt = dv.getUint32(4, true);
    const q = new Int16Array(u8.buffer, 8, nv * 3);
    const p = new Float32Array(nv * 3);
    for (let i = 0; i < p.length; i++) p[i] = q[i] * 0.01;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(p, 3));
    g.setIndex(new THREE.BufferAttribute(new Uint16Array(u8.buffer, 8 + nv * 6, nt * 3), 1));
    return creased(g, 35);
  }

  /* Smooth normals on round parts, sharp ones on the box edges: each corner averages only the
     neighbouring faces that bend less than `deg` from its own face. */
  function creased(g, deg) {
    const pos = g.attributes.position.array, idx = g.index.array, nt = idx.length / 3;
    const fn = new Float32Array(nt * 3), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
    const around = new Map();
    for (let t = 0; t < nt; t++) {
      const i0 = idx[3 * t], i1 = idx[3 * t + 1], i2 = idx[3 * t + 2];
      a.fromArray(pos, 3 * i0); b.fromArray(pos, 3 * i1); c.fromArray(pos, 3 * i2);
      b.sub(a); c.sub(a); b.cross(c);
      const len = b.length() || 1;
      fn[3 * t] = b.x / len; fn[3 * t + 1] = b.y / len; fn[3 * t + 2] = b.z / len;
      for (const i of [i0, i1, i2]) { let l = around.get(i); if (!l) around.set(i, (l = [])); l.push(t); }
    }
    const cos = Math.cos(deg * Math.PI / 180);
    const P = new Float32Array(nt * 9), N = new Float32Array(nt * 9);
    for (let t = 0; t < nt; t++) {
      for (let k = 0; k < 3; k++) {
        const i = idx[3 * t + k], o = 9 * t + 3 * k;
        P[o] = pos[3 * i]; P[o + 1] = pos[3 * i + 1]; P[o + 2] = pos[3 * i + 2];
        let x = 0, y = 0, z = 0;
        for (const u of around.get(i)) {
          if (fn[3 * u] * fn[3 * t] + fn[3 * u + 1] * fn[3 * t + 1] + fn[3 * u + 2] * fn[3 * t + 2] < cos) continue;
          x += fn[3 * u]; y += fn[3 * u + 1]; z += fn[3 * u + 2];
        }
        const l = Math.hypot(x, y, z) || 1;
        N[o] = x / l; N[o + 1] = y / l; N[o + 2] = z / l;
      }
    }
    const out = new THREE.BufferGeometry();
    out.setAttribute('position', new THREE.BufferAttribute(P, 3));
    out.setAttribute('normal', new THREE.BufferAttribute(N, 3));
    return out;
  }

  window.BuildBot3D = function (host, urls) {
    if (!window.THREE || !THREE.OrbitControls) return null;
    let R;
    try { R = new THREE.WebGLRenderer({ antialias: true }); } catch (e) { return null; }
    if (!R.getContext()) return null;
    R.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    R.shadowMap.enabled = true;
    R.shadowMap.type = THREE.PCFSoftShadowMap;
    host.appendChild(R.domElement);
    const msg = document.createElement('div');
    msg.className = 'bot-3d__msg';
    msg.textContent = 'Loading 3D preview…';
    host.appendChild(msg);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color('#d8cbb8');
    const cam = new THREE.PerspectiveCamera(26, 1, 10, 3000);
    cam.up.set(0, 0, 1);
    const az = -20 * Math.PI / 180, el = 9 * Math.PI / 180, dist = 255;
    cam.position.set(dist * Math.cos(el) * Math.sin(az), -dist * Math.cos(el) * Math.cos(az), 37 + dist * Math.sin(el));
    const ctl = new THREE.OrbitControls(cam, R.domElement);
    ctl.target.set(0, 0, 37);
    ctl.enableDamping = true;
    ctl.enableZoom = false;
    ctl.enablePan = false;
    ctl.minPolarAngle = Math.PI * 0.3;
    ctl.maxPolarAngle = Math.PI * 0.53;

    scene.add(new THREE.HemisphereLight('#fffaf0', '#6f6250', 0.6));
    const key = new THREE.DirectionalLight('#ffffff', 0.75);
    key.position.set(-110, -190, 230);
    key.castShadow = true;
    key.shadow.mapSize.set(1024, 1024);
    Object.assign(key.shadow.camera, { left: -70, right: 70, top: 70, bottom: -70, near: 50, far: 600 });
    key.shadow.radius = 4;
    scene.add(key);
    const fill = new THREE.DirectionalLight('#fff2dc', 0.28);
    fill.position.set(170, -60, 90);
    scene.add(fill);
    const ground = new THREE.Mesh(new THREE.PlaneGeometry(800, 800), new THREE.ShadowMaterial({ opacity: 0.22 }));
    ground.receiveShadow = true;
    scene.add(ground);

    const mat = new THREE.MeshStandardMaterial({ color: '#44464e', roughness: 0.55, metalness: 0.02 });
    const bot = new THREE.Group();
    scene.add(bot);

    // name on the chest plate: raised letters, drawn with a soft lower edge so they read as standing out
    const cv = document.createElement('canvas');
    cv.width = Math.round(PLATE.w * PX);
    cv.height = Math.round(PLATE.h * PX);
    const tex = new THREE.CanvasTexture(cv);
    tex.anisotropy = 4;
    const nameMat = new THREE.MeshStandardMaterial({ map: tex, color: '#44464e', roughness: 0.5, transparent: true, alphaTest: 0.02, depthWrite: false });
    const nameMesh = new THREE.Mesh(new THREE.PlaneGeometry(PLATE.w, PLATE.h), nameMat);
    nameMesh.rotation.x = Math.PI / 2;
    nameMesh.position.set(PLATE.x, PLATE.y, PLATE.z);
    bot.add(nameMesh);
    function drawName(text) {
      const c = cv.getContext('2d');
      c.clearRect(0, 0, cv.width, cv.height);
      if (text) {
        const n = Array.from(text).length;
        let size = Math.min(6.6, 34 / Math.max(n, 1)) * MM * PX;   // same rule as the printed model
        const font = (s) => `bold ${s}px "DejaVu Sans", Verdana, "Segoe UI", Arial, sans-serif`;
        c.font = font(size);
        const maxw = 27 * MM * PX;
        const w = c.measureText(text).width;
        if (w > maxw) { size *= maxw / w; c.font = font(size); }
        c.textAlign = 'center';
        c.textBaseline = 'alphabetic';
        const m = c.measureText(text);
        const up = m.actualBoundingBoxAscent || size * 0.73, down = m.actualBoundingBoxDescent || 0;
        const yy = cv.height / 2 + (up - down) / 2;            // centre the letters' real outline on the plate
        c.fillStyle = 'rgba(40,30,20,0.55)';
        c.fillText(text, cv.width / 2 + size * 0.03, yy + size * 0.07);
        c.fillStyle = '#ffffff';
        c.fillText(text, cv.width / 2, yy);
        c.fillStyle = 'rgba(255,255,255,0.35)';
        c.fillText(text, cv.width / 2 - size * 0.015, yy - size * 0.02);
      }
      tex.needsUpdate = true;
      nameMesh.visible = !!text;
    }

    const geo = {}, jobs = {};
    function load(k) {
      if (geo[k]) return Promise.resolve(geo[k]);
      if (!jobs[k]) {
        jobs[k] = fetch(urls[k]).then((r) => { if (!r.ok) throw new Error(k); return r.text(); })
          .then((t) => (geo[k] = parse(t)));
        jobs[k].catch(() => { delete jobs[k]; });
      }
      return jobs[k];
    }

    let want = null, shown = '';
    function keys(s) {
      const k = ['core-' + s.mood, 'antennae-' + s.antennae, 'ears-' + s.ears, 'arms-' + s.arms];
      if (s.cheeks) k.push('cheeks');
      return k;
    }
    function set(s) {
      mat.color.set(s.colour);
      nameMat.color.set(s.colour);
      drawName(s.name);
      want = keys(s);
      const sig = want.join('|');
      if (sig === shown) return;
      const ask = want;
      Promise.all(ask.map(load)).then(() => {
        if (ask !== want) return;                       // a newer choice is already on its way
        bot.children.filter((o) => o !== nameMesh).forEach((o) => bot.remove(o));
        ask.forEach((k) => {
          const m = new THREE.Mesh(geo[k], mat);
          m.castShadow = true;
          bot.add(m);
        });
        shown = sig;
        msg.textContent = 'Drag to spin';
      }).catch(() => { msg.textContent = 'Preview could not load. Your choices still go with the request.'; });
    }

    function fit() {
      const w = host.clientWidth, h = host.clientHeight;
      if (!w || !h) return;
      R.setSize(w, h, false);
      cam.aspect = w / h;
      cam.updateProjectionMatrix();
    }
    if (window.ResizeObserver) new ResizeObserver(fit).observe(host);
    else window.addEventListener('resize', fit);
    fit();
    (function loop() {
      requestAnimationFrame(loop);
      ctl.update();
      R.render(scene, cam);
    })();
    // after the first drag, the hint has done its job
    R.domElement.addEventListener('pointerdown', () => { if (shown) msg.textContent = ''; }, { once: true });
    return { set };
  };
})();
