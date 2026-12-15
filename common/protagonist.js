// The series protagonist: stylised face, swept hair with a cowlick, red scarf. Episodes override outfit/proportions.
import { THREE } from './materials.js';
import { mesh, lathe, taperTube, extrude } from './geom.js';
const sin = Math.sin, cos = Math.cos;
const BASE = {
  skin: 'skin', top: 'blue', bottom: 'ink', belt: 'hair', buckle: 'gold', collar: 'blue', shoe: 'bone', sole: 'red', lace: 'red', sock: 'bone',
  eyeW: 'bone', iris: 'teal', mouth: 'red', nail: 'skin', hair: 'hair', longSleeve: false,
  scarf: 'red', stripe: 'gold', headScale: 1.45, headY: 0.055, cartoonHands: true, cleanShirt: true,
  faceFn(head, mat) {
    const noR = o => ({ noRim: true, ...o });
    for (const z of [-1, 1]) {
      // ears
      head.add(mesh(extrude([[0, 0], [0.02, 0.008], [0.026, 0.03], [0.016, 0.048], [0.004, 0.044], [0.01, 0.026], [0.003, 0.01]], 0.012, 0.004), mat('skin'), -0.012, 0.075, z * 0.097).rotateY(z > 0 ? 0 : Math.PI));
      // big eyes, low on the face: white, iris, pupil, catchlight, a dark upper lid
      const ex = 0.0865, ey = 0.1, ez = z * 0.04;
      head.add(mesh(new THREE.SphereGeometry(0.027, 14, 10).scale(0.32, 1.12, 0.82), mat('eyeW', noR()), ex, ey, ez));
      head.add(mesh(new THREE.CircleGeometry(0.0165, 14).scale(1, 1.12, 1).rotateY(Math.PI / 2), mat('iris', noR()), ex + 0.0092, ey - 0.003, ez));
      head.add(mesh(new THREE.CircleGeometry(0.0092, 12).rotateY(Math.PI / 2), mat('ink', noR({ emit: false })), ex + 0.0097, ey - 0.003, ez));
      head.add(mesh(new THREE.CircleGeometry(0.0052, 8).rotateY(Math.PI / 2), mat('bone', noR({ bias: 0.5 })), ex + 0.0102, ey + 0.007, ez + z * 0.004));
      head.add(mesh(taperTube([[ex + 0.002, ey + 0.026, ez - z * 0.022], [ex + 0.009, ey + 0.031, ez], [ex + 0.002, ey + 0.026, ez + z * 0.022]], u => 0.0045, 10, 4), mat('ink', noR())));
      // brows: thick, a little raised = curious
      head.add(mesh(taperTube([[ex + 0.004, ey + 0.045, ez - z * 0.018], [ex + 0.008, ey + 0.052, ez], [ex + 0.004, ey + 0.049, ez + z * 0.02]], u => 0.0068 * (1 - u * 0.35), 8, 4), mat('hair')));
      // blush
      head.add(mesh(new THREE.CircleGeometry(0.011, 10).scale(1, 0.6, 1).rotateY(Math.PI / 2), mat('red', noR({ bias: 0.3 })), ex + 0.003, ey - 0.032, z * 0.056));
    }
    head.add(mesh(new THREE.SphereGeometry(0.0075, 8, 6).scale(0.6, 0.75, 1), mat('skin', { bias: 0.1 }), 0.097, 0.073, 0));        // button nose
    head.add(mesh(taperTube([[0.088, 0.05, -0.016], [0.0925, 0.043, 0], [0.088, 0.05, 0.016]], 0.0036, 10, 4), mat('mouth', noR())));   // small smile
  },
  hairFn(head, mat) {
    const H = (k, o) => mat('hair', o);
    // cap over the top, edge above the brows
    head.add(mesh(lathe([[0.0, 0.25], [0.06, 0.242], [0.094, 0.212], [0.106, 0.172], [0.105, 0.152]], 22, 1.1, 0.96), H()));
    // back and sides, lower
    head.add(mesh(lathe([[0.105, 0.162], [0.104, 0.13], [0.096, 0.09], [0.082, 0.065]], 22, 1.1, 0.96, Math.PI * 1.5 - 1.35, 2.7), H()));
    // swept fringe: four chunky locks
    [[-0.055, 1.0], [-0.02, 0.92], [0.016, 0.8], [0.05, 0.64]].forEach(([z, L], i) => head.add(mesh(taperTube([[0.0, 0.25, z - 0.03], [0.07, 0.238, z - 0.005], [0.104, 0.205 + (1 - L) * 0.03, z + 0.022 * L], [0.113, 0.172 + (1 - L) * 0.04, z + 0.05 * L]], u => 0.03 * (1 - u * 0.78), 18, 8), H(0, { bias: 0.08 * (i % 2) }))));
    // sideburns
    for (const z of [-1, 1]) head.add(mesh(taperTube([[0.04, 0.16, z * 0.1], [0.055, 0.12, z * 0.098], [0.06, 0.1, z * 0.094]], u => 0.012 * (1 - u * 0.6), 8, 4), H()));
    // cowlick: the silhouette mark
    head.add(mesh(taperTube([[-0.03, 0.24, 0.0], [-0.01, 0.29, 0.01], [0.03, 0.315, 0.03]], u => 0.02 * (1 - u * 0.85), 10, 5), H()));
  },
};
export const protagonist = (over = {}) => ({ ...BASE, ...over });
