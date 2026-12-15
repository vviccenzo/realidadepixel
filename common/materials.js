import * as THREE from 'three';
import { RAMPS, rgb01 } from './palette.js';
export { THREE };

const VS = `varying vec3 vN; varying vec3 vV; varying vec3 vO;
void main(){
  vO = position;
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
const FS = `uniform vec3 uRamp[5]; uniform float uN; uniform float ghost; uniform vec3 uRim; uniform float uRimOn;
uniform vec3 uStripeAxis; uniform float uStripeFreq; uniform float uStripeAmt; uniform float uEmit; uniform float uBias;
varying vec3 vN; varying vec3 vV; varying vec3 vO;
${BAYER}
void main(){
  float b = bayer(gl_FragCoord.xy);
  if (b > ghost) discard;
  vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n;
  vec3 v = normalize(-vV);
  vec3 L = normalize(vec3(-0.45, 0.7, 0.55));
  float key = dot(n, L);
  float l = clamp(key * 0.5 + 0.5, 0.0, 1.0) * 0.85 + 0.12 + uBias;
  if (uStripeAmt > 0.0) { float s = fract(dot(vO, uStripeAxis) * uStripeFreq); if (s < 0.5) l -= uStripeAmt; }
  float fi = clamp(floor(l * uN + (b - 0.5) * 0.6), 0.0, uN - 1.0);
  if (uEmit > 0.5) fi = uN - 1.0;
  vec3 c = uRamp[0];
  for (int i = 1; i < 5; i++) if (float(i) <= fi) c = uRamp[i];
  float rim = 1.0 - max(dot(n, v), 0.0);
  if (uRimOn > 0.5 && uEmit < 0.5 && rim > 0.78 + (b - 0.5) * 0.18 && key < 0.35) c = uRim;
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
      uStripeAmt: { value: o.stripe?.amt || 0 }, uEmit: { value: o.emit ? 1 : 0 }, uBias: { value: o.bias || 0 },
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
