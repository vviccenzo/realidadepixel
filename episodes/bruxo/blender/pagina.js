// Página do teste no Blender: exporta a cena de um instante (GLB) e aplica o filtro pixel num render do Blender.
import '../../../common/main.js';
import { THREE } from '../../../common/materials.js';
import { RAMPS, rgb01, quantize } from '../../../common/palette.js';
import { W, H } from '../../../common/core.js';
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js';
import { drawWatermark } from '../../../common/hud.js';
import T from '../timeline.js';
import { Mechanism } from '../scene.js';
import * as FX from '../fx.js';

const gl = document.createElement('canvas'); gl.width = W; gl.height = H;
const mech = new Mechanism(gl, T), cv = document.createElement('canvas'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d', { willReadFrequently: true });
const b64 = u8 => { let s = ''; for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); return btoa(s); };
const rampName = u => Object.keys(RAMPS).find(k => rgb01(RAMPS[k][0]).every((v, i) => Math.abs(v - u.uRamp.value[0].getComponent(i)) < 1e-4)) || 'outro';

// Malhas com a transformação já aplicada; o nome do material leva rampa, bias e emissão (ex.: hair|0.10|0).
window.exportar = async t => {
  mech.render(t); const out = new THREE.Scene(), mats = new Map();
  mech.scene.updateMatrixWorld(true);
  mech.scene.traverseVisible(o => {
    const u = o.isMesh && o.material.uniforms; if (!u?.uRamp) return;
    const nome = `${rampName(u)}|${u.uBias.value.toFixed(2)}|${u.uEmit.value}`;
    if (!mats.has(nome)) mats.set(nome, new THREE.MeshStandardMaterial({ name: nome }));
    const g = o.geometry.clone().applyMatrix4(o.matrixWorld), m = new THREE.Mesh(g, mats.get(nome));
    let p = o; while (p.parent && p.parent !== mech.scene) p = p.parent;
    m.name = (Object.entries(mech.objs).find(([, v]) => v === p)?.[0] || 'heroi') + '_' + out.children.length; out.add(m);
  });
  const c = mech.camera, cam = new THREE.PerspectiveCamera(c.fov, W / H, 0.05, 200); c.matrixWorld.decompose(cam.position, cam.quaternion, cam.scale); cam.name = 'camera_motor'; out.add(cam);
  return b64(new Uint8Array(await new GLTFExporter().parseAsync(out, { binary: true })));
};
// Render do Blender -> 48 cores com pontilhado + contorno do motor + efeitos e textos.
const abrir = async s => { const i = new Image(); i.src = 'data:image/png;base64,' + s; await i.decode(); return i; };
window.filtrar = async (t, png, prof, spread = 22) => {
  const im = await abrir(png), pr = await abrir(prof);
  const st = mech.render(t);
  // contorno pela profundidade do Blender (as linhas do idbuf são de baixo para cima)
  ctx.clearRect(0, 0, W, H); ctx.drawImage(pr, 0, 0); const z = ctx.getImageData(0, 0, W, H).data;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = (y * W + x) * 4, b = ((H - 1 - y) * W + x) * 4; mech.idbuf[b] = z[a]; mech.idbuf[b + 1] = z[a + 1]; mech.idbuf[b + 2] = 1; mech.idbuf[b + 3] = z[a + 3] > 127 ? 255 : 0; }
  ctx.filter = 'saturate(1.3) contrast(1.15)'; ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, W, H); ctx.imageSmoothingEnabled = false; ctx.filter = 'none';
  const d = ctx.getImageData(0, 0, W, H); quantize(d.data, W, H, spread); mech.post(d.data); ctx.putImageData(d, 0, 0);
  FX.drawFX(ctx, t, mech, st, T); FX.drawReel(ctx, t, mech, T); drawWatermark(ctx, T.WATERMARK);
  return b64(new Uint8Array(ctx.getImageData(0, 0, W, H).data.buffer));
};

// ---- vídeo completo: geometria uma vez só + matrizes, câmera e juntas de todos os quadros ----
const JUNTAS = ['hips', 'spine', 'neck', 'head', 'shR', 'elR', 'wrR', 'shL', 'elL', 'wrL', 'thR', 'knR', 'anR', 'thL', 'knL', 'anL'];
const r5 = a => Array.from(a, v => Math.round(v * 1e5) / 1e5);
const avancar = t => { mech.setCamera(t); mech.update(t); mech.scene.updateMatrixWorld(true); mech.setCamera(t); };
const dentro = (o, p) => { while (o) { if (o === p) return true; o = o.parent; } return false; };
const visivel = o => { while (o) { if (!o.visible) return false; o = o.parent; } return true; };
function malhas() {
  const l = []; mech.scene.traverse(o => { if (o.isMesh && o.material.uniforms?.uRamp && !dentro(o, mech.ch.root) && !dentro(o, mech.friend.root)) l.push(o); }); return l;
}
window.geometria = async () => {
  const out = new THREE.Scene(), mats = new Map();
  malhas().forEach((o, i) => {
    const u = o.material.uniforms, nome = `${rampName(u)}|${u.uBias.value.toFixed(2)}|${u.uEmit.value}`;
    if (!mats.has(nome)) mats.set(nome, new THREE.MeshStandardMaterial({ name: nome }));
    const m = new THREE.Mesh(o.geometry, mats.get(nome)); m.name = `${Object.entries(mech.objs).find(([, v]) => dentro(o, v))?.[0] || 'solto'}_${i}`; out.add(m);
  });
  return b64(new Uint8Array(await new GLTFExporter().parseAsync(out, { binary: true })));
};
window.quadros = (f0, f1) => {
  const l = malhas(), J = mech.ch.J, res = [];
  for (let f = f0; f < f1; f++) {
    const t = f / 30; avancar(t); const c = mech.camera, S = mech.scene_, u = mech.u_;
    res.push({ f, S, u, cam: r5(c.matrixWorld.elements), obj: Object.fromEntries(l.flatMap((o, i) => visivel(o) ? [[i, r5(o.matrixWorld.elements)]] : [])),
      heroi: mech.ch.root.visible ? { j: Object.fromEntries(JUNTAS.map(k => [k, r5(J[k].matrixWorld.elements)])), base: r5(mech.ch.root.position.toArray()), lid: mech.lids[0].scale.y, olho: mech.cat[0].scale.x, braco: mech.arms[0].scale.x / 0.95,
        curlR: J.fingersR[1][0].rotation.z / 1.1, curlL: J.fingersL[1][0].rotation.z / 1.1, item: ['sword', 'phone', 'dropper'].find(k => mech[k].visible) || null } : null,
      amigo: mech.friend.root.visible ? r5(mech.friend.root.matrixWorld.elements) : null, bpm: mech.bpm || 0 });
  }
  return JSON.stringify(res);
};
// Só a camada 2D (efeitos, rótulos, títulos, marca) sobre fundo transparente; o cartão do Watt sai opaco.
window.camada2d = t => {
  avancar(t); ctx.clearRect(0, 0, W, H);
  if (FX.worldMode(t) === '2d') FX.drawWorld2D(ctx, t); else if (mech.scene_ !== 'loop') FX.drawFX(ctx, t, mech, {}, T);
  FX.drawReel(ctx, t, mech, T); drawWatermark(ctx, T.WATERMARK);
  return b64(new Uint8Array(ctx.getImageData(0, 0, W, H).data.buffer));
};
