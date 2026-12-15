// "No pixel filter" test: same scenes, standard PBR materials, real lights and shadows, 1080x1920; the 2D labels on top.
import * as THREE from 'three';
import T from '../episodes/bruxo/timeline.js';
import { Mechanism } from '../episodes/bruxo/scene.js';
import * as FX from '../episodes/bruxo/fx.js';
import { sceneAt } from '../episodes/bruxo/timeline.js';

const W = 1080, H = 1920;
const dummy = document.createElement('canvas'); dummy.width = 360; dummy.height = 640;
const mech = new Mechanism(dummy, T);
const out = document.getElementById('out'); out.width = W; out.height = H; const octx = out.getContext('2d');
const glc = document.createElement('canvas'); glc.width = W; glc.height = H;
const r = new THREE.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true });
r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = THREE.SRGBColorSpace;
// swap every pixel-ramp material for a PBR one with the ramp's mid colour
const cache = new Map();
mech.scene.traverse(o => { if (!o.isMesh || !o.material?.uniforms?.uRamp) return; const u = o.material.uniforms, n = u.uN.value, bias = u.uBias.value, emit = u.uEmit.value > 0.5;
  const idx = Math.max(0, Math.min(n - 1, Math.round((0.55 + bias * 1.2) * (n - 1)))), v = u.uRamp.value[emit ? n - 1 : idx];
  const key = [v.x, v.y, v.z, emit].join(); let m = cache.get(key);
  if (!m) { const c = new THREE.Color().setRGB(v.x, v.y, v.z, THREE.SRGBColorSpace); m = new THREE.MeshStandardMaterial({ color: c, roughness: 0.62, metalness: 0.05, side: THREE.DoubleSide });
    if (emit) { m.emissive = c.clone(); m.emissiveIntensity = 1.6; } cache.set(key, m); }
  o.material = m; o.castShadow = true; o.receiveShadow = true; });
const hemi = new THREE.HemisphereLight(0x9fb4ff, 0x2a2418, 1.1); mech.scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff1dc, 2.6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; mech.scene.add(sun); mech.scene.add(sun.target);
const S = sun.shadow.camera; S.left = -14; S.right = 14; S.top = 14; S.bottom = -14; S.near = 0.5; S.far = 80;
const look = { forest: [0x0c1526, 0.055, 0x9fb4ff, 0.75, 0xbfd4ff, 1.4], lab: [0x1a1420, 0.03, 0xffd9a8, 1.0, 0xffd08a, 2.2], micro: [0x06070f, 0.0, 0x9fb4ff, 1.2, 0xffffff, 2.2], track: [0x0a0f1e, 0.008, 0xcfe0ff, 1.0, 0xffffff, 2.8], stairs: [0x101020, 0.01, 0xcfd8ff, 1.0, 0xffffff, 2.4] };
const kindOf = s => ['hook', 'ask', 'eyeB', 'loop'].includes(s) ? 'forest' : ['fiction', 'bill'].includes(s) ? 'lab' : ['virus', 'eyeA'].includes(s) ? 'micro' : s === 'ladder' ? 'stairs' : 'track';
const ov = document.createElement('canvas'); ov.width = 360; ov.height = 640; const ctx = ov.getContext('2d');
window.renderSmooth = t => {
  mech.setCamera(t);
  const cam = mech.camera, k = kindOf(sceneAt(t)), [bg, fog, hc, hi, sc, si] = look[k];
  mech.scene.background = new THREE.Color(bg); mech.scene.fog = fog ? new THREE.FogExp2(bg, fog) : null;
  hemi.color.set(hc); hemi.intensity = hi; sun.color.set(sc); sun.intensity = si;
  const tg = new THREE.Vector3(); cam.getWorldDirection(tg); const p = cam.position.clone().addScaledVector(tg, 6);
  sun.target.position.copy(p); sun.position.copy(p).add(new THREE.Vector3(-8, 14, 9));
  r.render(mech.scene, cam);
  octx.drawImage(glc, 0, 0);
  // 2D labels: drawn at 360x640 on a transparent layer, scaled x3
  ctx.clearRect(0, 0, 360, 640); FX.drawReel(ctx, t, mech, T);
  octx.imageSmoothingEnabled = false; octx.drawImage(ov, 0, 0, W, H);
  return out.toDataURL('image/jpeg', 0.92);
};
window.ready = true;
