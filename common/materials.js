import * as THREE from 'three';
import { RAMPS, rgb01 } from './palette.js';
export { THREE };

const VS = `varying vec3 vN; varying vec3 vV; varying vec3 vO; varying vec3 vW; varying vec3 vNW;
void main(){
  vO = position;
  vec4 wp = modelMatrix * vec4(position, 1.0); vW = wp.xyz; vNW = normalize(mat3(modelMatrix) * normal);
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vV = mv.xyz; vN = normalize(normalMatrix * normal);
  gl_Position = projectionMatrix * mv;
}`;
const BAYER = `
float m2(float a, float b){ return a < 0.5 ? (b < 0.5 ? 0.0 : 3.0) : (b < 0.5 ? 2.0 : 1.0); }
float bayer(vec2 p){ float x = floor(p.x), y = floor(p.y);
  return (4.0 * m2(mod(x, 2.0), mod(y, 2.0)) + m2(mod(floor(x / 2.0), 2.0), mod(floor(y / 2.0), 2.0)) + 0.5) / 16.0; }`;
// Ramp shader: key light + coloured rim light, 4-5 shade ramp with ordered dithering between shades,
// optional procedural stripes (muscle striations, fabric, knurling) in object space.
const FS = `#include <packing>
uniform vec3 uRamp[5]; uniform float uN; uniform float ghost; uniform vec3 uRim; uniform float uRimOn;
uniform vec3 uStripeAxis; uniform float uStripeFreq; uniform float uStripeAmt; uniform float uEmit; uniform float uBias;
uniform float uWorld; uniform vec3 uL; uniform float uShadowOn; uniform sampler2D uShadowMap; uniform mat4 uShadowMat; uniform float uShadowBias; uniform float uShadowK;
uniform vec3 uPL[3]; uniform float uPLi[3]; uniform float uPLr[3]; uniform vec3 uPLc[3];
uniform float uAmb; uniform float uFogOn; uniform vec3 uFog; uniform vec2 uFogR; uniform float uFogMax;
varying vec3 vN; varying vec3 vV; varying vec3 vO; varying vec3 vW; varying vec3 vNW;
${BAYER}
float shadowAt(vec3 w, float b){
  vec4 sc = uShadowMat * vec4(w, 1.0); vec3 p = sc.xyz / sc.w * 0.5 + 0.5;
  if (p.x < 0.0 || p.y < 0.0 || p.x > 1.0 || p.y > 1.0 || p.z > 1.0) return 1.0;
  float d = unpackRGBAToDepth(texture2D(uShadowMap, p.xy));
  return p.z - uShadowBias > d ? 0.0 : 1.0;
}
void main(){
  float b = bayer(gl_FragCoord.xy);
  if (b > ghost) discard;
  vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
  vec3 v = normalize(-vV);
  float key;
  vec3 nw = normalize(vNW); if (!gl_FrontFacing) nw = -nw;
  if (uWorld > 0.5) key = dot(nw, uL); else key = dot(n, normalize(vec3(-0.45, 0.7, 0.55)));
  float sh = 1.0;
  if (uShadowOn > 0.5 && uEmit < 0.5) { sh = shadowAt(vW + nw * 0.015, b); if (key < 0.0) sh = 1.0; }
  if (sh < 0.5) key = mix(key, min(key, -0.2), uShadowK);
  float l = clamp(key * 0.5 + 0.5, 0.0, 1.0) * 0.85 + 0.12 + uBias + uAmb;
  float glow = 0.0; vec3 gc = vec3(0.0);
  if (uWorld > 0.5) for (int i = 0; i < 3; i++) {
    if (uPLi[i] <= 0.0) continue;
    vec3 dl = uPL[i] - vW; float dd = length(dl);
    float a = uPLi[i] * pow(clamp(1.0 - dd / uPLr[i], 0.0, 1.0), 2.0) * (0.35 + 0.65 * max(dot(nw, dl / dd), 0.0));
    l += a; if (a > glow) { glow = a; gc = uPLc[i]; }
  }
  if (uStripeAmt > 0.0) { float s = fract(dot(vO, uStripeAxis) * uStripeFreq); if (s < 0.5) l -= uStripeAmt; }
  float fi = clamp(floor(l * uN + (b - 0.5) * 0.6), 0.0, uN - 1.0);
  if (uEmit > 0.5) fi = uN - 1.0;
  vec3 c = uRamp[0];
  for (int i = 1; i < 5; i++) if (float(i) <= fi) c = uRamp[i];
  float rim = 1.0 - max(dot(n, v), 0.0);
  if (uRimOn > 0.5 && uEmit < 0.5 && rim > 0.78 + (b - 0.5) * 0.18 && key < 0.35) c = uRim;
  if (uEmit < 0.5 && glow > 0.28 && b < (glow - 0.28) * 1.6) c = gc;
  if (uFogOn > 0.5 && uEmit < 0.5) { float f = clamp((length(vV) - uFogR.x) / (uFogR.y - uFogR.x), 0.0, 1.0) * uFogMax; if (b < f) c = uFog; }
  gl_FragColor = vec4(c, 1.0);
}`;
const FS_FLAT = `uniform vec3 color; uniform float alpha; void main(){ gl_FragColor = vec4(color, alpha); }`;
// depth (linear, 16-bit in RG) + object id (B) for the outline / AO pass
const FS_ID = `uniform float uId; uniform float uNear; uniform float uFar; uniform float ghost; varying vec3 vV; varying vec3 vN; varying vec3 vO;
${BAYER}
void main(){
  if (ghost < 0.99 && bayer(gl_FragCoord.xy) > ghost) discard;
  float z = clamp((-vV.z - uNear) / (uFar - uNear), 0.0, 1.0) * 65535.0;
  gl_FragColor = vec4(floor(z / 256.0) / 255.0, mod(z, 256.0) / 255.0, uId / 255.0, 1.0);
}`;

const RIM = rgb01(RAMPS.lav[2]);
// Shared lighting uniforms (same objects in every ramp material). Off by default: old episodes keep their look.
const v3 = () => new THREE.Vector3();
export const LIGHT = {
  uWorld: { value: 0 }, uL: { value: new THREE.Vector3(-0.45, 0.7, 0.55).normalize() },
  uShadowOn: { value: 0 }, uShadowMap: { value: null }, uShadowMat: { value: new THREE.Matrix4() }, uShadowBias: { value: 0.0025 }, uShadowK: { value: 1 },
  uPL: { value: [v3(), v3(), v3()] }, uPLi: { value: [0, 0, 0] }, uPLr: { value: [1, 1, 1] }, uPLc: { value: [v3(), v3(), v3()] },
  uAmb: { value: 0 }, uFogOn: { value: 0 }, uFog: { value: v3() }, uFogR: { value: new THREE.Vector2(10, 40) }, uFogMax: { value: 0.6 },
};
let OID = 1;
export function ramp(name, o = {}) {
  const r = (Array.isArray(name) ? name : RAMPS[name]).map(rgb01);
  const arr = []; for (let i = 0; i < 5; i++) arr.push(new THREE.Vector3(...(r[Math.min(i, r.length - 1)])));
  const m = new THREE.ShaderMaterial({
    vertexShader: VS, fragmentShader: FS, side: THREE.DoubleSide,
    uniforms: {
      uRamp: { value: arr }, uN: { value: r.length }, ghost: { value: o.ghost ?? 1 },
      uRim: { value: new THREE.Vector3(...(o.rim ? rgb01(o.rim) : RIM)) }, uRimOn: { value: o.noRim ? 0 : 1 },
      uStripeAxis: { value: new THREE.Vector3(...(o.stripe?.axis || [0, 1, 0])) }, uStripeFreq: { value: o.stripe?.freq || 0 },
      uStripeAmt: { value: o.stripe?.amt || 0 }, uEmit: { value: o.emit ? 1 : 0 }, uBias: { value: o.bias || 0 }, ...LIGHT,
    },
  });
  m.userData.oid = o.oid ?? (OID++ % 250) + 1;
  m.userData.noOutline = !!o.noOutline;
  return m;
}
export function flat(hex, alpha = 1) {
  const m = new THREE.ShaderMaterial({
    vertexShader: VS, fragmentShader: FS_FLAT, transparent: alpha < 1, depthWrite: alpha >= 1, side: THREE.DoubleSide,
    uniforms: { color: { value: new THREE.Vector3(...rgb01(hex)) }, alpha: { value: alpha } },
  });
  m.userData.skipId = true;
  return m;
}
const idCache = new Map();
export function idMaterial(id, near, far) {
  const k = id;
  if (!idCache.has(k)) idCache.set(k, new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS_ID, side: THREE.DoubleSide,
    uniforms: { uId: { value: id }, uNear: { value: near }, uFar: { value: far }, ghost: { value: 1 } } }));
  const m = idCache.get(k); m.uniforms.uNear.value = near; m.uniforms.uFar.value = far;
  return m;
}
export const setGhost = (obj, g) => obj.traverse(o => { if (o.material?.uniforms?.ghost) o.material.uniforms.ghost.value = g; });
export const setOid = (obj, id) => obj.traverse(o => { if (o.material?.userData) o.material.userData.oid = id; });
