// toda: the 3D model of the Toda dwelling hut (ars), Nilgiri hills, run on the website by dc-lite.js.
// Built straight in the dc-lite format (no design canvas). Figures and texts are only the ones kept
// after the three checks in render/3d/toda-dwelling-sources.md (12 Nov and 12 Dec 2026).
// Dwelling only: the dairies (sacred places) and people are not modelled; the figure is for scale.
import { DCLogic, mount } from './dc-lite.js';

const MARKUP = `
<div class="bj-root" style="position: relative; width: 100%; height: var(--app-h, 100vh); min-height: 560px; overflow: hidden; background: #14110f; font-family: Inter, system-ui, sans-serif; color: #efe7dc">
<canvas ref="{{ setCanvas }}" data-toda="1" tabindex="0" aria-label="Interactive 3D model of a Toda dwelling hut. Drag to turn it; use the + and − buttons, pinch, or click the model and scroll to zoom." role="img" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; outline: none"></canvas>

<div aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none">
<sc-for list="{{ labelPos }}" as="lb" hint-placeholder-count="0">
<div style="{{ lb.style }}">
<span style="display: inline-flex; align-items: center; justify-content: center; min-width: 20px; height: 20px; padding: 0 4px; border-radius: 10px; background: #e0b07a; color: #1a1410; font-size: 11px; font-weight: 600">{{ lb.n }}</span>
<span style="font-size: 12px; font-weight: 500; color: #f6efe4; text-shadow: 0 1px 3px rgba(0,0,0,0.95), 0 0 6px rgba(0,0,0,0.8)">{{ lb.name }}</span>
</div>
</sc-for>
</div>

<div class="{{ panelCls }}" style="position: absolute; top: 20px; left: 20px; width: 340px; max-height: calc(100% - 150px); display: flex; flex-direction: column; background: rgba(20,17,15,0.88); border: 1px solid #3a322b; border-radius: 12px; overflow: hidden">
<div style="padding: 18px 20px 14px 20px; border-bottom: 1px solid #3a322b; display: flex; flex-direction: column; gap: 6px">
<div style="font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: #c9b9a4">Toda people · Nilgiri hills</div>
<p style="margin: 0; font-family: Spectral, Georgia, serif; font-weight: 600; font-size: 26px; line-height: 1.15; color: #f6efe4">The Toda house (ars)</p>
<div style="font-size: 13px; line-height: 1.45; color: #c9b9a4">A barrel-roofed dwelling hut as recorded in the 1860s and in 1901–02. Measured and documented parts follow those accounts; estimated parts are tagged.</div>
</div>
<div class="bj-scroll" tabindex="0" role="region" aria-label="Facts" style="overflow-y: auto; padding: 8px 20px 16px 20px; display: flex; flex-direction: column">
<sc-for list="{{ facts }}" as="f" hint-placeholder-count="10">
<div style="padding: 10px 0; border-bottom: 1px solid #2c2621; display: flex; flex-direction: column; gap: 3px">
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 10px">
<span style="font-size: 12px; font-weight: 600; color: #e0b07a">{{ f.k }}</span>
<span style="{{ f.tagStyle }}">{{ f.tag }}</span>
</div>
<div style="font-size: 13px; line-height: 1.45; color: #efe7dc">{{ f.v }}</div>
</div>
</sc-for>
<div style="padding-top: 12px; font-size: 11.5px; line-height: 1.5; color: #b3a490">Sources: W. H. R. Rivers, The Todas (London, 1906), pp. 24–30; J. Shortt (1868), as quoted in J. W. Breeks, An Account of the Primitive Tribes and Monuments of the Nilagiris (London, 1873) and E. Thurston, Castes and Tribes of Southern India, vol. VII (Madras, 1909), pp. 129–131. Not modelled: the dairies, which are sacred places, and people.</div>
</div>
</div>

<div class="bj-bar" style="position: absolute; left: 20px; right: 20px; bottom: 20px; display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between; padding: 12px 14px; background: rgba(20,17,15,0.88); border: 1px solid #3a322b; border-radius: 12px">
<div style="display: flex; flex-wrap: wrap; gap: 6px; align-items: center">
<button type="button" class="bj-facts-btn" onClick="{{ togglePanel }}" aria-pressed="{{ panelPressed }}" style="{{ panelBtnStyle }}">Facts</button>
<span style="font-size: 11px; letter-spacing: 0.1em; text-transform: uppercase; color: #c9b9a4; margin-right: 4px">View</span>
<sc-for list="{{ views }}" as="v" hint-placeholder-count="4">
<button type="button" onClick="{{ v.pick }}" aria-pressed="{{ v.pressed }}" style="{{ v.style }}">{{ v.label }}</button>
</sc-for>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px; align-items: center">
<sc-for list="{{ toggles }}" as="t" hint-placeholder-count="4">
<button type="button" onClick="{{ t.pick }}" aria-pressed="{{ t.pressed }}" style="{{ t.style }}">{{ t.label }}</button>
</sc-for>
</div>
<div style="display: flex; gap: 6px; align-items: center">
<span style="font-size: 11px; letter-spacing: 0.1em; text-transform: uppercase; color: #c9b9a4; margin-right: 4px">Zoom</span>
<button type="button" aria-label="Zoom in" onClick="{{ zoomIn }}" style="{{ btnOff }}">+</button>
<button type="button" aria-label="Zoom out" onClick="{{ zoomOut }}" style="{{ btnOff }}">−</button>
</div>
</div>

<div class="bj-brand" style="position: absolute; top: 20px; right: 20px; display: flex; flex-direction: column; align-items: flex-end; gap: 8px; max-width: 520px; pointer-events: none">
<div style="display: flex; gap: 8px; padding: 6px 8px; background: rgba(246,239,228,0.92); border-radius: 10px"><img src="assets/img/logo-192.webp" alt="Talaash Heritage" width="44" height="44" style="display: block; width: 44px; height: 44px"><img src="assets/img/archaeologywala-logo.webp" alt="archaeologywala" width="44" height="44" style="display: block; width: 44px; height: 44px; object-fit: contain"></div>
<div style="padding: 6px 10px; background: rgba(20,17,15,0.88); border: 1px solid #3a322b; border-radius: 8px; font-size: 12px; font-weight: 600; color: #f6efe4; text-align: right">Reconstruction from published surveys. Estimated parts tagged.</div>
<div class="bj-hint" style="padding: 8px 12px; background: rgba(20,17,15,0.7); border-radius: 8px; font-size: 12px; color: #c9b9a4; text-align: right">Drag to turn · right-drag or Shift-drag to move · pinch or + / − to zoom</div>
</div>

<sc-if value="{{ wheelNote }}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; left: 50%; top: 45%; transform: translate(-50%, -50%); padding: 10px 16px; background: rgba(20,17,15,0.9); border: 1px solid #3a322b; border-radius: 10px; font-size: 14px; color: #f6efe4; pointer-events: none">Click the model first, or hold Ctrl (⌘ on a Mac), to zoom with the scroll wheel</div>
</sc-if>

<sc-if value="{{ showStatus }}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; display: flex; flex-direction: column; gap: 12px; align-items: center; justify-content: center; padding: 20px; background: #14110f">
<img src="assets/img/3d/3d-toda-dwelling.webp" alt="Still view of the 3D model of a Toda dwelling hut, with its labels" width="1600" height="900" style="max-width: min(100%, 900px); height: auto; border-radius: 8px">
<div style="padding: 12px 18px; background: rgba(20,17,15,0.9); border: 1px solid #3a322b; border-radius: 10px; font-size: 14px; color: #efe7dc; text-align: center">{{ statusText }}</div>
</div>
</sc-if>
</div>
`;

// Units: metres. Shortt (1868): usually 10 ft high, 18 ft long, 9 ft broad; doorway 32 × 18 in.
const FT = 0.3048, IN = 0.0254;
const H = 10 * FT, L = 18 * FT, W = 9 * FT;      // 3.048, 5.486, 2.743
const DOOR_H = 32 * IN, DOOR_W = 18 * IN;          // 0.813, 0.457
const PROJ = 0.9;                                  // Estimated: how far roof and sides run beyond the front partition
const ZF = L / 2, ZB = -L / 2;                     // front edge of the roof, back end
const ZP = ZF - PROJ;                              // front partition

const TAG_COL = { Measured: '#7fb38a', Documented: '#8fb0d6', Estimated: '#d9a35f', Illustrative: '#b9a7d6' };
const FACTS = [
  ['Name', 'The house is called ars (Rivers 1906, p. 28).', 'Documented'],
  ['Shape', 'Shaped like half a barrel, the roof and sides projecting well beyond the front partition that holds the door (Rivers, p. 28).', 'Documented'],
  ['Size', 'Usually 3.05 m (10 ft) high, 5.49 m (18 ft) long and 2.74 m (9 ft) broad (Shortt, 1868).', 'Measured'],
  ['Doorway', '81 cm (32 in) high and 46 cm (18 in) wide: you go in on all fours (Shortt).', 'Measured'],
  ['Door', 'A solid slab of wood, 10–15 cm (4–6 in) thick, slides across the opening on the inside (Shortt; Rivers, pp. 28–29).', 'Documented'],
  ['Built of', 'Bamboo laid close together, fastened with rattan and thatched; the end walls of solid blocks of wood (Shortt).', 'Documented'],
  ['Sleeping place', 'Raised places called tün, on which people sleep (Rivers, p. 30). Shortt: a clay platform about 61 cm (2 ft) high on one side.', 'Documented'],
  ['Fireplace', 'On the side opposite the platform (Shortt).', 'Documented'],
  ['Floor', 'Divided into two parts by the hole in which grain is pounded (Rivers, p. 30); Shortt gives the hole as 18–23 cm (7–9 in) deep.', 'Documented'],
  ['Seats outside', 'Raised seats called kwottün, usually one on either side of the door (Rivers, p. 29).', 'Documented'],
  ['Walls outside', 'Shortt: a loose-stone wall 0.6–0.9 m (2–3 ft) high round each hut. Rivers: a wall (katu) round the group of huts, with two or three openings wide enough for a man but not a buffalo (pp. 24–25).', 'Documented'],
  ['Period', 'Shortt’s figures are from the 1860s; Rivers’s account from his research of 1901–02. The Todas live in the Nilgiri hills today; these accounts record their houses as they were then.', 'Documented'],
  ['Estimated', 'The curve of the roof, how far it projects (0.9 m here), the planking of the end walls, the sizes of the platform, fireplace, seats and stone wall, and where things sit inside.', 'Estimated'],
  ['Person', '1.7 m (5 ft 7 in), for scale.', 'Illustrative']
];
const LABELS = [
  { n: '1', name: 'Half-barrel roof: thatch on bamboo', p: [0.95, 2.55, -0.6] },
  { n: '2', name: 'Front partition of wood', p: [-0.75, 1.9, ZP] },
  { n: '3', name: 'Doorway 81 × 46 cm', p: [0, DOOR_H + 0.12, ZP + 0.05] },
  { n: '4', name: 'Sliding door (inside)', p: [0.55, 0.55, ZP - 0.12], cut: true },
  { n: '5', name: 'Sleeping platform (tün)', p: [-0.78, 0.68, -0.9], cut: true },
  { n: '6', name: 'Fireplace', p: [0.8, 0.25, -1.2], cut: true },
  { n: '7', name: 'Pounding hole', p: [0, 0.06, 0.15], cut: true },
  { n: '8', name: 'Seats (kwottün)', p: [-0.95, 0.5, ZF + 0.55] },
  { n: '9', name: 'Loose-stone wall', p: [-3.4, 0.85, 1.2] },
  { n: '10', name: 'Person, 1.7 m', p: [2.25, 1.85, ZF + 0.9] }
];

class Component extends DCLogic {
  constructor(...args) {
    super(...args);
    this.state = Object.assign({}, this.defaults());
    this.canvasEl = null;
    this.setCanvas = (el) => { if (el) this.canvasEl = el; };
  }
  defaults() { return { view: 'front', cut: false, wall: true, person: true, labels: true, panel: !(window.matchMedia && matchMedia('(max-width: 760px)').matches), wheelNote: false, labelPos: [], err: '' }; }
  st() { return Object.assign({}, this.defaults(), this.state || {}); }

  componentDidMount() {
    let tries = 0;
    const wait = () => {
      if (this.dead) return;
      if (window.THREE) {
        try { this.init(window.THREE); } catch (e) { this.setState({ err: 'This device could not start the 3D view, so here is a still of the model. All the facts are below the model.' }); }
        return;
      }
      if (++tries > 150) { this.setState({ err: 'The 3D library did not load. Reload the page to try again; the facts are below the model.' }); return; }
      this.waitTimer = setTimeout(wait, 100);
    };
    wait();
  }
  componentWillUnmount() {
    this.dead = true; clearTimeout(this.waitTimer);
    if (this.raf) cancelAnimationFrame(this.raf);
    if (this.ro) this.ro.disconnect();
    if (this.cleanupInput) this.cleanupInput();
    if (this.g && this.g.renderer) this.g.renderer.dispose();
  }
  componentDidUpdate() { this.sync(); }

  sync() {
    const g = this.g; if (!g) return;
    const s = this.st(), a = this.applied || (this.applied = {});
    if (a.view !== s.view) { const first = a.view === undefined; a.view = s.view; this.goView(s.view, !first); }
    if (a.cut !== s.cut || a.wall !== s.wall || a.person !== s.person) {
      a.cut = s.cut; a.wall = s.wall; a.person = s.person;
      g.clipMats.forEach((m) => { m.clippingPlanes = s.cut ? [g.cutPlane] : []; m.needsUpdate = true; });
      g.wall.visible = s.wall; g.person.visible = s.person; this.dirty = true;
    }
    if (a.labels !== s.labels) { a.labels = s.labels; this.dirty = true; }
  }

  init(T) {
    const canvas = this.canvasEl || document.querySelector('canvas[data-toda="1"]');
    if (!canvas) throw new Error('canvas not found');
    const renderer = new T.WebGLRenderer({ canvas: canvas, antialias: true, preserveDrawingBuffer: true });
    renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    renderer.outputEncoding = T.sRGBEncoding;
    renderer.toneMapping = T.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.0;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = T.PCFSoftShadowMap;
    renderer.localClippingEnabled = true;

    const scene = new T.Scene();
    scene.background = new T.Color(0x1d1a17);
    scene.fog = new T.Fog(0x1d1a17, 30, 70);
    const cam = new T.PerspectiveCamera(40, 1, 0.05, 200);
    const hemi = new T.HemisphereLight(0xdfe6ef, 0x3b3226, 0.75); scene.add(hemi);
    const sun = new T.DirectionalLight(0xfff1dc, 1.6);
    sun.position.set(-8, 14, 10); sun.castShadow = true;
    sun.shadow.mapSize.set(2048, 2048);
    Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 50 });
    scene.add(sun);

    const cutPlane = new T.Plane(new T.Vector3(-1, 0, 0), 0.02); // keeps x < 0.02: the right half is cut away
    const clipMats = [];
    const mat = (c, o) => { const m = new T.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.92, metalness: 0, side: T.DoubleSide }, o || {})); return m; };
    const clip = (m) => { clipMats.push(m); return m; };

    const mThatch = clip(mat(0x9c8550)), mBamboo = clip(mat(0xc8b27a)), mWood = clip(mat(0x6e4a2c)), mWoodDark = clip(mat(0x4a301c));
    const mClay = mat(0x9a7454), mStone = mat(0x8a8780), mGround = mat(0x4f5a3c, { side: T.FrontSide }), mFloor = mat(0x6b5240), mFire = mat(0x2a201a), mEmber = mat(0xd0632a, { emissive: 0x7a2a0c, emissiveIntensity: 0.6 });
    const mPerson = mat(0xb9a7d6, { roughness: 0.7 }), mHole = mat(0x15100c);

    const add = (geo, m, x, y, z, cast) => { const o = new T.Mesh(geo, m); o.position.set(x || 0, y || 0, z || 0); o.castShadow = cast !== false; o.receiveShadow = true; scene.add(o); return o; };

    // ground and floor
    const ground = new T.Mesh(new T.CircleGeometry(40, 64), mGround); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
    const floor = new T.Mesh(new T.PlaneGeometry(W - 0.1, ZP - ZB), mFloor); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0.005, (ZP + ZB) / 2); floor.receiveShadow = true; scene.add(floor);

    // half-barrel profile: half-width W/2, height H (curve Estimated)
    const prof = (t) => [ (W / 2) * Math.cos(t), H * Math.pow(Math.sin(t), 0.85) ];
    // thatched shell, a little thick, from the back end to the front edge
    const shell = new T.Shape();
    const N = 40, TH = 0.12;
    for (let i = 0; i <= N; i++) { const [x, y] = prof(Math.PI * i / N); const k = 1 + TH / (W / 2); if (i === 0) shell.moveTo(x * k, y * (1 + TH / H)); else shell.lineTo(x * k, y * (1 + TH / H)); }
    for (let i = N; i >= 0; i--) { const [x, y] = prof(Math.PI * i / N); shell.lineTo(x, y); }
    shell.closePath();
    const shellGeo = new T.ExtrudeGeometry(shell, { depth: L, bevelEnabled: false, curveSegments: 4 });
    add(shellGeo, mThatch, 0, 0, ZB);
    // bamboo ribs inside (spacing Estimated)
    for (let z = ZB + 0.25; z < ZF; z += 0.42) {
      const pts = []; for (let i = 0; i <= 30; i++) { const [x, y] = prof(Math.PI * i / 30); pts.push(new T.Vector3(x * 0.985, y * 0.985, z)); }
      add(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 40, 0.03, 6, false), mBamboo);
    }
    // end walls of solid wood: back wall and front partition, each one piece here (the blocks' sizes are not recorded)
    const endWall = (z, door, m) => {
      const sh = new T.Shape();
      for (let i = 0; i <= N; i++) { const [x, y] = prof(Math.PI * i / N); if (i === 0) sh.moveTo(x * 0.995, y * 0.995); else sh.lineTo(x * 0.995, y * 0.995); }
      sh.closePath();
      if (door) { const hp = new T.Path(); hp.moveTo(-DOOR_W / 2, 0.001); hp.lineTo(DOOR_W / 2, 0.001); hp.lineTo(DOOR_W / 2, DOOR_H); hp.lineTo(-DOOR_W / 2, DOOR_H); hp.closePath(); sh.holes.push(hp); }
      const o = add(new T.ExtrudeGeometry(sh, { depth: 0.14, bevelEnabled: false, curveSegments: 4 }), m, 0, 0, z - 0.07);
      // block joints, drawn as thin dark strips (spacing Estimated)
      for (let x = -W / 2 + 0.3; x < W / 2 - 0.1; x += 0.3) {
        if (door && Math.abs(x) < DOOR_W / 2 + 0.02) continue;
        const hTop = prof(Math.acos(Math.min(1, Math.abs(x) / (W / 2))))[1] * 0.985;
        const y0 = door && Math.abs(x) < DOOR_W / 2 + 0.05 ? DOOR_H : 0;
        add(new T.BoxGeometry(0.018, hTop - y0, 0.01), mWoodDark, x, y0 + (hTop - y0) / 2, z + 0.075, false);
        add(new T.BoxGeometry(0.018, hTop - y0, 0.01), mWoodDark, x, y0 + (hTop - y0) / 2, z - 0.075, false);
      }
      return o;
    };
    endWall(ZB + 0.07, false, mWood);
    endWall(ZP, true, mWood);
    // sliding door: a solid slab 12 cm thick, inside, pushed half aside
    add(new T.BoxGeometry(DOOR_W + 0.16, DOOR_H + 0.1, 0.12), clip(mat(0x7b5534)), DOOR_W * 0.55, (DOOR_H + 0.1) / 2, ZP - 0.14);

    // inside: clay sleeping platform about 2 ft high on one side, fireplace on the other, pounding hole in the floor
    add(new T.BoxGeometry(0.95, 2 * FT, 1.9), mClay, -W / 2 + 0.62, FT, -1.0);
    const fire = new T.Group(); scene.add(fire);
    for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; const st = new T.Mesh(new T.DodecahedronGeometry(0.09), mStone); st.position.set(0.72 + Math.cos(a) * 0.26, 0.07, -1.2 + Math.sin(a) * 0.26); st.castShadow = true; fire.add(st); }
    const ash = new T.Mesh(new T.CircleGeometry(0.22, 24), mFire); ash.rotation.x = -Math.PI / 2; ash.position.set(0.72, 0.012, -1.2); fire.add(ash);
    const ember = new T.Mesh(new T.SphereGeometry(0.06, 10, 8), mEmber); ember.position.set(0.72, 0.04, -1.2); fire.add(ember);
    const hole = new T.Mesh(new T.CircleGeometry(0.11, 24), mHole); hole.rotation.x = -Math.PI / 2; hole.position.set(0, 0.012, 0.15); scene.add(hole);
    const holeRim = new T.Mesh(new T.RingGeometry(0.11, 0.16, 24), mClay); holeRim.rotation.x = -Math.PI / 2; holeRim.position.set(0, 0.011, 0.15); scene.add(holeRim);

    // outside: raised seats either side of the door (size Estimated)
    add(new T.BoxGeometry(0.7, 0.42, 0.55), mClay, -0.9, 0.21, ZF + 0.5);
    add(new T.BoxGeometry(0.7, 0.42, 0.55), mClay, 0.9, 0.21, ZF + 0.5);

    // loose-stone wall round the hut, about 2½ ft high, with a narrow opening in front (layout Estimated)
    const wall = new T.Group(); scene.add(wall);
    const rx = 3.6, rz = 5.0, cz = 0.4, wallH = 0.76;
    const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
    for (let a = 0; a < Math.PI * 2; a += 0.035) {
      const front = Math.abs(Math.atan2(Math.sin(a), Math.cos(a)) - Math.PI / 2) < 0.075; // gap facing the door (+z)
      if (front) continue;
      const x = Math.cos(a) * rx, z = cz + Math.sin(a) * rz;
      for (let y = 0.1; y < wallH; y += 0.17) {
        const st = new T.Mesh(new T.DodecahedronGeometry(0.11 + rnd() * 0.04), mStone);
        st.position.set(x + (rnd() - 0.5) * 0.12, y, z + (rnd() - 0.5) * 0.12); st.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3);
        st.castShadow = true; st.receiveShadow = true; wall.add(st);
      }
    }

    // person 1.7 m, plain shape, for scale
    const person = new T.Group(); scene.add(person);
    const body = new T.Mesh(new T.CylinderGeometry(0.17, 0.2, 1.45, 16), mPerson); body.position.y = 0.725; body.castShadow = true; person.add(body);
    const head = new T.Mesh(new T.SphereGeometry(0.125, 16, 12), mPerson); head.position.y = 1.7 - 0.125; head.castShadow = true; person.add(head);
    person.position.set(2.25, 0, ZF + 0.9);

    this.g = { T, renderer, scene, cam, canvas, clipMats, cutPlane, wall, person };
    this.views = {
      front: { pos: [5.2, 3.1, 9.6], tgt: [0, 1.25, 0.4] },
      side: { pos: [10.5, 2.6, 1.2], tgt: [0, 1.3, 0.2] },
      inside: { pos: [5.4, 4.3, 2.6], tgt: [-1.1, 0.7, -0.7], cut: true },
      above: { pos: [0.01, 15, 0.6], tgt: [0, 0, 0.4] }
    };
    this.cs = this.sph(this.views.front);
    this.sync();
    this.bindInput();

    const resize = () => {
      const w = canvas.clientWidth || 1, h = canvas.clientHeight || 1;
      renderer.setSize(w, h, false); cam.aspect = w / h; cam.fov = cam.aspect < 0.8 ? 64 : (cam.aspect < 1.2 ? 52 : 40); cam.updateProjectionMatrix(); this.dirty = true;
    };
    this.ro = new ResizeObserver(resize); this.ro.observe(canvas); resize();

    const loop = () => {
      if (this.dead) return;
      this.raf = requestAnimationFrame(loop);
      if (this.tween) this.stepTween();
      if (!this.dirty) return;
      this.dirty = false;
      const s = this.cs, T2 = this.g.T;
      const p = new T2.Vector3(s.t[0] + s.r * Math.sin(s.phi) * Math.sin(s.theta), s.t[1] + s.r * Math.cos(s.phi), s.t[2] + s.r * Math.sin(s.phi) * Math.cos(s.theta));
      cam.position.copy(p); cam.lookAt(s.t[0], s.t[1], s.t[2]);
      renderer.render(scene, cam);
      this.placeLabels();
    };
    this.dirty = true; loop();
    window.__todaReady = true;
  }

  sph(v) {
    const d = [v.pos[0] - v.tgt[0], v.pos[1] - v.tgt[1], v.pos[2] - v.tgt[2]];
    const r = Math.hypot(d[0], d[1], d[2]);
    return { r, theta: Math.atan2(d[0], d[2]), phi: Math.acos(Math.max(-1, Math.min(1, d[1] / r))), t: v.tgt.slice() };
  }
  goView(name, animate) {
    const v = this.views[name]; if (!v) return;
    if (v.cut && !this.st().cut) this.setState({ cut: true });
    const to = this.sph(v);
    if (!animate) { this.cs = to; this.dirty = true; return; }
    const from = JSON.parse(JSON.stringify(this.cs));
    let dt = to.theta - from.theta; while (dt > Math.PI) dt -= 2 * Math.PI; while (dt < -Math.PI) dt += 2 * Math.PI; to.theta = from.theta + dt;
    this.tween = { from, to, t0: performance.now(), dur: 900 };
  }
  stepTween() {
    const tw = this.tween, k0 = Math.min(1, (performance.now() - tw.t0) / tw.dur), k = k0 < 0.5 ? 2 * k0 * k0 : 1 - Math.pow(-2 * k0 + 2, 2) / 2;
    const L = (a, b) => a + (b - a) * k;
    this.cs = { r: L(tw.from.r, tw.to.r), theta: L(tw.from.theta, tw.to.theta), phi: L(tw.from.phi, tw.to.phi), t: [0, 1, 2].map((i) => L(tw.from.t[i], tw.to.t[i])) };
    this.dirty = true;
    if (k0 >= 1) this.tween = null;
  }
  zoom(f) { this.tween = null; this.cs.r = Math.max(2.2, Math.min(40, this.cs.r * f)); this.dirty = true; }

  bindInput() {
    const c = this.g.canvas, pts = new Map();
    let last = null, pinch = 0;
    const down = (e) => { try { c.focus({ preventScroll: true }); } catch (er) {} try { c.setPointerCapture(e.pointerId); } catch (er) {} pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); last = { x: e.clientX, y: e.clientY, pan: e.button === 2 || e.shiftKey }; c.style.cursor = 'grabbing'; this.tween = null; };
    const move = (e) => {
      if (!pts.has(e.pointerId)) return;
      pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (pts.size === 2) { const a = Array.from(pts.values()); const d = Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y); if (pinch) this.zoom(pinch / d); pinch = d; return; }
      if (!last) return;
      const dx = e.clientX - last.x, dy = e.clientY - last.y; last.x = e.clientX; last.y = e.clientY;
      const s = this.cs;
      if (last.pan) {
        const cam = this.g.cam, T = this.g.T, k = s.r * 0.0016;
        const right = new T.Vector3().setFromMatrixColumn(cam.matrixWorld, 0), up = new T.Vector3().setFromMatrixColumn(cam.matrixWorld, 1);
        s.t[0] += (-dx * right.x + dy * up.x) * k; s.t[1] = Math.max(0, s.t[1] + (-dx * right.y + dy * up.y) * k); s.t[2] += (-dx * right.z + dy * up.z) * k;
      } else { s.theta -= dx * 0.006; s.phi = Math.max(0.05, Math.min(Math.PI / 2 - 0.02, s.phi - dy * 0.006)); }
      this.dirty = true;
    };
    const up = (e) => { pts.delete(e.pointerId); if (pts.size < 2) pinch = 0; if (!pts.size) { last = null; c.style.cursor = 'grab'; } };
    const wheel = (e) => {
      const ok = document.activeElement === c || e.ctrlKey || e.metaKey || document.fullscreenElement;
      if (!ok) { clearTimeout(this.wheelTimer); if (!this.st().wheelNote) this.setState({ wheelNote: true }); this.wheelTimer = setTimeout(() => this.setState({ wheelNote: false }), 1600); return; }
      e.preventDefault(); this.zoom(Math.exp(e.deltaY * 0.0012));
    };
    const ctx = (e) => e.preventDefault();
    c.addEventListener('pointerdown', down); c.addEventListener('pointermove', move); c.addEventListener('pointerup', up); c.addEventListener('pointercancel', up);
    c.addEventListener('wheel', wheel, { passive: false }); c.addEventListener('contextmenu', ctx);
    this.cleanupInput = () => { c.removeEventListener('pointerdown', down); c.removeEventListener('pointermove', move); c.removeEventListener('pointerup', up); c.removeEventListener('pointercancel', up); c.removeEventListener('wheel', wheel); c.removeEventListener('contextmenu', ctx); };
  }

  placeLabels() {
    const st = this.st(), g = this.g;
    if (!st.labels) { if (st.labelPos.length) this.setState({ labelPos: [] }); return; }
    const w = g.canvas.clientWidth, h = g.canvas.clientHeight, T = g.T, out = [];
    const camDir = new T.Vector3(); g.cam.getWorldDirection(camDir);
    for (const lb of LABELS) {
      if (lb.cut && !st.cut) continue;
      if (lb.n === '9' && !st.wall) continue;
      if (lb.n === '10' && !st.person) continue;
      const v = new T.Vector3(lb.p[0], lb.p[1], lb.p[2]);
      if (v.clone().sub(g.cam.position).dot(camDir) <= 0) continue;
      v.project(g.cam);
      const x = (v.x + 1) / 2 * w, y = (1 - v.y) / 2 * h;
      if (x < 8 || x > w - 8 || y < 8 || y > h - 8) continue;
      const wTxt = 30 + lb.name.length * 6.6;
      if (out.some((o) => Math.abs(o._y - y) < 20 && x < o._x + o._w && o._x < x + wTxt)) continue;
      const flip = x + wTxt > w - 6;
      out.push({ n: lb.n, name: lb.name, style: `position: absolute; left: ${x.toFixed(1)}px; top: ${y.toFixed(1)}px; transform: translate(${flip ? 'calc(-100% + 10px)' : '-10px'}, -10px); display: flex; flex-direction: ${flip ? 'row-reverse' : 'row'}; align-items: center; gap: 6px; white-space: nowrap`, _x: flip ? x - wTxt : x, _y: y, _w: wTxt });
    }
    const key = JSON.stringify(out);
    if (key !== this.lastLabels) { this.lastLabels = key; this.setState({ labelPos: out }); }
  }

  renderVals() {
    const s = this.st();
    const on = 'padding: 6px 11px; border-radius: 8px; border: 1px solid #e0b07a; background: #e0b07a; color: #1a1410; font: 600 12px Inter, system-ui, sans-serif; white-space: nowrap; cursor: pointer';
    const off = 'padding: 6px 11px; border-radius: 8px; border: 1px solid #4a3f36; background: transparent; color: #efe7dc; font: 500 12px Inter, system-ui, sans-serif; white-space: nowrap; cursor: pointer';
    const tagStyle = (t) => `font-size: 10.5px; font-weight: 600; letter-spacing: 0.04em; padding: 2px 7px; border-radius: 999px; border: 1px solid ${TAG_COL[t]}; color: ${TAG_COL[t]}; white-space: nowrap`;
    const views = [['front', 'Entrance front'], ['side', 'Side'], ['inside', 'Inside (cut open)'], ['above', 'From above']].map(([k, label]) => ({ label, pressed: s.view === k ? 'true' : 'false', style: s.view === k ? on : off, pick: () => { if (this.st().view === k) this.goView(k, true); this.setState({ view: k }); } }));
    const tog = (k, label) => ({ label, pressed: s[k] ? 'true' : 'false', style: s[k] ? on : off, pick: () => this.setState({ [k]: !this.st()[k] }) });
    return {
      setCanvas: this.setCanvas,
      facts: FACTS.map(([k, v, t]) => ({ k, v, tag: t, tagStyle: tagStyle(t) })),
      views, toggles: [tog('cut', 'Cut open'), tog('labels', 'Labels'), tog('wall', 'Stone wall'), tog('person', 'Person')],
      zoomIn: () => this.g && this.zoom(0.82), zoomOut: () => this.g && this.zoom(1.22), btnOff: off,
      panelCls: s.panel ? 'bj-panel open' : 'bj-panel', panelPressed: s.panel ? 'true' : 'false', panelBtnStyle: s.panel ? on : off,
      togglePanel: () => this.setState({ panel: !this.st().panel }),
      wheelNote: s.wheelNote, labelPos: s.labelPos,
      showStatus: !!s.err, statusText: s.err
    };
  }
}

export function start(host) { return mount(host, MARKUP, Component); }
