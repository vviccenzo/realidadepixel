import { THREE, ramp, flat, idMaterial, LIGHT } from './materials.js';
import { W, H } from './core.js';
import { C, RAMPS, BRIGHT, DARK, rgbKey, bayer } from './palette.js';

let NEAR = 0.02, FAR = 60;   // FAR can grow per frame for very wide shots (T.farAt)
export class BaseScene {
  constructor(canvas, T) {
    this.T = T;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true, premultipliedAlpha: false, preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(1);
    this.renderer.setSize(W, H, false);
    this.renderer.setClearColor(0x000000, 0);
    this.camera = new THREE.PerspectiveCamera(30, W / H, NEAR, FAR);
    this.camera.setViewOffset(W, H, 25, 40, W, H);      // optical centre at (155,280): inside the safe area
    this.scene = new THREE.Scene();
    this.maskScene = new THREE.Scene();
    this.rt = new THREE.WebGLRenderTarget(W, H, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
    this.idbuf = new Uint8Array(W * H * 4);
    this.mask = new Uint8Array(W * H * 4);
    this.anchors = {};
    this.shellOpaque = []; this.shellTint = [];
    this.tintMat = flat(C.lav, 0.12);
  }
  anchor(name, obj, local = [0, 0, 0]) { const o = new THREE.Object3D(); o.position.set(...local); obj.add(o); this.anchors[name] = o; return o; }
  // collect every mesh under obj as a shell: opaque outside, translucent with 1px light outline inside
  makeShell(obj) {
    const list = []; obj.traverse(o => { if (o.isMesh) list.push(o); });
    for (const m of list) {
      this.shellOpaque.push(m);
      const tint = new THREE.Mesh(m.geometry, this.tintMat); tint.renderOrder = 10; tint.userData.isTint = true;
      m.add(tint); this.shellTint.push(tint);
      m.userData.maskTwin = true;
    }
    this.shellRoot = obj;
  }
  setShell(sh) {
    for (const m of this.shellOpaque) { m.material.uniforms.ghost.value = 1 - sh; }
    for (const m of this.shellTint) m.visible = sh > 0;
    this.tintMat.uniforms.alpha.value = 0.12 * sh;
    this.shellAmount = sh;
  }
  setCamera(t, k = this.T.cameraAt(t)) {
    const az = k.az * Math.PI / 180, el = k.el * Math.PI / 180;
    this.camera.position.set(k.tx + Math.sin(az) * Math.cos(el) * k.d, k.ty + Math.sin(el) * k.d, k.tz + Math.cos(az) * Math.cos(el) * k.d);
    this.camera.lookAt(k.tx, k.ty, k.tz);
    const far = this.T.farAt ? this.T.farAt(t, k) : 60, near = far > 100 ? far / 3000 : 0.02;
    if (far !== FAR || near !== NEAR) { FAR = far; NEAR = near; this.camera.far = FAR; this.camera.near = NEAR; this.camera.updateProjectionMatrix(); }
    this.camera.updateMatrixWorld();
  }
  // pass 1: depth + id (opaque, non-ghost geometry only); pass 2: shell mask; pass 3: colour
  render(t, camKey) {
    this.setCamera(t, camKey);
    const st = this.update(t) || {};
    st.shell = this.shellAmount || 0;
    const r = this.renderer, saved = [];
    this.scene.traverse(o => {
      if (!o.isMesh) return;
      const m = o.material, gh = m.uniforms?.ghost?.value ?? 1;
      saved.push([o, m, o.visible]);
      if (o.userData.isTint || m.userData?.skipId || m.userData?.noOutline || gh < 0.99) o.visible = false;
      else o.material = idMaterial(m.userData?.oid || 1, NEAR, FAR);
    });
    r.setRenderTarget(this.rt); r.setClearColor(0x000000, 0); r.clear(); r.render(this.scene, this.camera);
    r.readRenderTargetPixels(this.rt, 0, 0, W, H, this.idbuf);
    for (const [o, m, v] of saved) { o.material = m; o.visible = v; }
    if (st.shell > 0) {
      const vis = [];
      this.scene.traverse(o => { if (o.isMesh) { vis.push([o, o.visible, o.material]); o.visible = !!o.userData.maskTwin && vis.length > 0; if (o.visible) o.material = idMaterial(255, NEAR, FAR); } });
      // parents of shell meshes must stay visible; non-mesh groups are untouched
      r.setRenderTarget(this.rt); r.clear(); r.render(this.scene, this.camera);
      r.readRenderTargetPixels(this.rt, 0, 0, W, H, this.mask);
      for (const [o, v, m] of vis) { o.visible = v; o.material = m; }
    }
    this.lightPass(t);
    r.setRenderTarget(null); r.clear();
    r.render(this.scene, this.camera);
    return st;
  }
  // World lighting (opt-in per episode via lighting(t)): key direction, shadow map from an orthographic
  // light camera centred on the shot, up to 3 point lights, depth fog. All quantised in the ramp shader.
  lightPass(t) {
    const cfg = this.lighting ? this.lighting(t) : null;
    if (!cfg) { LIGHT.uAmb.value = 0; LIGHT.uWorld.value = 0; LIGHT.uShadowOn.value = 0; LIGHT.uFogOn.value = 0; return; }
    const v = new THREE.Vector3(...cfg.dir).normalize();
    LIGHT.uWorld.value = 1; LIGHT.uL.value.copy(v); LIGHT.uAmb.value = cfg.amb || 0;
    const pls = cfg.points || [];
    for (let i = 0; i < 3; i++) { const p = pls[i]; LIGHT.uPLi.value[i] = p ? p.i : 0; if (p) { LIGHT.uPL.value[i].set(...p.pos); LIGHT.uPLr.value[i] = p.r; LIGHT.uPLc.value[i].set(...p.c); } }
    if (cfg.fog) { LIGHT.uFogOn.value = 1; LIGHT.uFog.value.set(...cfg.fog.c); LIGHT.uFogR.value.set(cfg.fog.near, cfg.fog.far); LIGHT.uFogMax.value = cfg.fog.max ?? 0.6; } else LIGHT.uFogOn.value = 0;
    if (!cfg.shadow) { LIGHT.uShadowOn.value = 0; return; }
    const S = cfg.shadow, size = S.size || 1024;
    if (!this.srt) {
      this.srt = new THREE.WebGLRenderTarget(size, size, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
      this.scam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 200);
      this.depthMat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide });
    }
    const c = new THREE.Vector3(...S.center), h = S.half, cam = this.scam;
    cam.left = -h; cam.right = h; cam.top = h; cam.bottom = -h; cam.near = 0.1; cam.far = S.depth || 120;
    cam.position.copy(c).addScaledVector(v, (S.depth || 120) / 2); cam.up.set(0, 1, 0); if (Math.abs(v.y) > 0.99) cam.up.set(0, 0, 1);
    cam.lookAt(c); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const r = this.renderer, hidden = [];
    this.scene.traverse(o => { if (!o.isMesh) return; const m = o.material, gh = m.uniforms?.ghost?.value ?? 1;
      if (o.visible && (o.userData.isTint || o.userData.noShadow || m.userData?.skipId || m.uniforms?.uEmit?.value > 0.5 || gh < 0.99)) { hidden.push(o); o.visible = false; } });
    this.scene.overrideMaterial = this.depthMat;
    r.setRenderTarget(this.srt); r.setClearColor(0xffffff, 1); r.clear(); r.render(this.scene, cam);
    this.scene.overrideMaterial = null; r.setClearColor(0x000000, 0);
    for (const o of hidden) o.visible = true;
    LIGHT.uShadowMat.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse);
    LIGHT.uShadowMap.value = this.srt.texture; LIGHT.uShadowOn.value = 1; LIGHT.uShadowBias.value = S.bias ?? 0.002; LIGHT.uShadowK.value = S.k ?? 1;
  }
  post(d) { postProcess(d, this.idbuf); }
  depthAt(x, y) { const i = ((H - 1 - y) * W + x) * 4; return this.idbuf[i + 3] ? (this.idbuf[i] * 256 + this.idbuf[i + 1]) / 65535 * (FAR - NEAR) + NEAR : Infinity; }
  // screen-space box of an object (projected world AABB)
  screenBox(obj) {
    const b = new THREE.Box3().setFromObject(obj);
    if (b.isEmpty()) return null;
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    for (let i = 0; i < 8; i++) {
      const v = new THREE.Vector3(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z).project(this.camera);
      const x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * H; x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y);
    }
    return { x: x0, y: y0, w: x1 - x0, h: y1 - y0 };
  }
  project(name) { const v = new THREE.Vector3(); this.anchors[name].getWorldPosition(v); return this.projectV(v); }
  projectPoint(x, y, z) { return this.projectV(new THREE.Vector3(x, y, z)); }
  projectV(v) { const p = v.clone().project(this.camera); return { x: Math.round((p.x + 1) / 2 * W), y: Math.round((1 - p.y) / 2 * H), z: p.z }; }
}

// Pixel post on the quantised colour buffer: 1px dark silhouette outline, inner depth-edge lines,
// ramp-darkened material seams, AO in crevices, 1px highlight on top edges.
export function postProcess(d, idb) {
  const solid = i => idb[i * 4 + 3] > 0;
  const gi = (x, y) => (H - 1 - y) * W + x;             // GL rows are bottom-up
  const dep = i => (idb[i * 4] * 256 + idb[i * 4 + 1]) / 65535 * (FAR - NEAR) + NEAR;
  const oid = i => idb[i * 4 + 2];
  const ink = [11, 10, 24];
  const out = new Uint8ClampedArray(d);
  const set = (x, y, rgbI) => { const o = (y * W + x) * 4; out[o] = (rgbI >> 16) & 255; out[o + 1] = (rgbI >> 8) & 255; out[o + 2] = rgbI & 255; };
  const colKey = (x, y) => { const o = (y * W + x) * 4; return rgbKey(d[o], d[o + 1], d[o + 2]); };
  const INK = rgbKey(...ink);
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) {
    const i = gi(x, y);
    if (!solid(i)) {
      // outer silhouette: ink if any 4-neighbour is solid
      if (solid(gi(x - 1, y)) || solid(gi(x + 1, y)) || solid(gi(x, y - 1)) || solid(gi(x, y + 1))) set(x, y, INK);
      continue;
    }
    const z = dep(i), id = oid(i), thr = 0.02 + z * 0.012;
    let edge = false, seam = false;
    for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
      const j = gi(x + dx, y + dy);
      if (!solid(j)) continue;
      const zj = dep(j);
      if (z - zj > thr) edge = true;                       // a nearer surface borders this pixel -> line
      else if (oid(j) !== id && Math.abs(z - zj) < thr && (dx > 0 || dy > 0)) seam = true;
    }
    const k = colKey(x, y);
    if (edge) { set(x, y, INK); continue; }
    if (seam) { set(x, y, DARK.get(k) ?? k); continue; }
    // top-edge highlight
    const up = gi(x, y - 1);
    if (!solid(up) || dep(up) - z > thr * 2) { set(x, y, BRIGHT.get(k) ?? k); continue; }
    // ambient occlusion: neighbours at radius 3 that sit in front of this pixel
    let occ = 0;
    for (const [dx, dy] of [[-3, 0], [3, 0], [0, -3], [0, 3], [-2, -2], [2, -2], [-2, 2], [2, 2]]) {
      const xx = x + dx, yy = y + dy;
      if (xx < 0 || yy < 0 || xx >= W || yy >= H) continue;
      const j = gi(xx, yy);
      if (solid(j) && z - dep(j) > 0.008 && z - dep(j) < 0.25) occ++;
    }
    if (occ >= 3 && bayer(x, y) < (occ - 2) / 5) set(x, y, DARK.get(k) ?? k);
  }
  d.set(out);
}
