// The whole episode as data: chapters, the code typed in the editor (with its timing), the game takes, captions,
// and the "this line -> that effect" links. Built with a tiny typing clock so every effect starts the moment
// its line finishes typing.
export const CH = [
  { n: 1, name: 'GANCHO', t0: 0, t1: 8 },
  { n: 2, name: 'A HISTÓRIA', t0: 8, t1: 30.5 },
  { n: 3, name: 'GRAVIDADE', t0: 30.5, t1: 55 },
  { n: 4, name: 'O LOOP', t0: 55, t1: 75 },
  { n: 5, name: 'A CONTA', t0: 75, t1: 90 },
  { n: 6, name: 'NA UNITY', t0: 90, t1: 105 },
  { n: 7, name: 'O CÓDIGO', t0: 105, t1: 140 },
  { n: 8, name: 'GAME FEEL', t0: 140, t1: 162 },
];
export const DURATION = 162;

// ---------- editor ops ----------
export const OPS = [];      // {t, op, ...}
export const MARK = {};     // tag -> time the tagged text finished typing
let cur = 0;
const at = t => { cur = t; };
const pause = d => { cur += d; };
function type(text, cps = 30, tag) { OPS.push({ t: cur, op: 'type', text, cps }); cur += text.length / cps; if (tag) MARK[tag] = cur; return cur; }
function file(name, keep = '') { OPS.push({ t: cur, op: 'file', name, text: keep }); }
function moveAfter(find) { OPS.push({ t: cur, op: 'move', find }); }
function replace(find, repl, cps = 10, tag) { OPS.push({ t: cur, op: 'replace', find, repl, cps }); cur += 0.45 + repl.length / cps; if (tag) MARK[tag] = cur; }
function inspector() { OPS.push({ t: cur, op: 'inspector' }); }

// 1 hook: an empty file, a comment typed slowly
at(0.4); file('PlayerJump.cs'); type('// todo jogo de plataforma vive de\n// um botão só: PULAR', 16);

// 2 the story: same scene, one number changes
at(8.4); file('Teste.cs'); type('// mesma cena, só UM número muda:\n', 32); type('rb.gravityScale = 0.3f;', 13, 'moon'); type('  // ?', 10);
at(17.7); replace('0.3f', '3f', 6, 'brick');
at(22.7); replace('3f;', '1f;', 6); moveAfter('1f;  // ?'); type('\n// + altura certa e queda rápida:\njumpHeight = 3f;\nfallMultiplier = 2.5f;', 26, 'good');

// 3 gravity
at(31.0); file('Gravidade.cs'); type('// a gravidade da Unity 2D (padrão):\n', 30); type('Physics2D.gravity = new Vector2(0, -9.8f);', 14, 'grav');
at(40.5); type('\n\n// a cada segundo, v.y perde 9,8:\n// +7,7  ->  0 (topo)  ->  -7,7', 22, 'vy');

// 4 the loop
at(55.4); file('Loop.cs'); type('void FixedUpdate()   // 50x por segundo\n{\n', 30); type('    v.y += g * dt;     // dt = 0,02 s\n', 14, 'lv'); type('    y   += v.y * dt;\n}', 14, 'ly');

// 5 the formula
at(75.4); file('Conta.cs'); type('// escolha a ALTURA, a física\n// dá a velocidade de saída:\n', 30);
type('float jumpHeight = 3f;\n', 14, 'h'); type('float v0 = Mathf.Sqrt(2f * 9.8f * jumpHeight);', 14, 'v0'); type('\n// = 7,67 m/s · topo em 0,78 s', 20);

// 6 Unity: the inspector
at(90.3); inspector();

// 7 the code: the real script, piece by piece
at(105.3); file('PlayerJump.cs');
type('using UnityEngine;\nusing UnityEngine.InputSystem;\n\npublic class PlayerJump : MonoBehaviour\n{\n', 55);
type('  [SerializeField] float jumpHeight = 3f;\n', 22, 'f_h');
type('  [SerializeField] float fallMultiplier = 2.5f;\n  [SerializeField] float lowJumpMultiplier = 2f;\n', 40);
type('  [SerializeField] Transform groundCheck;\n  [SerializeField] LayerMask groundLayer;\n', 30, 'f_gc');
type('\n  Rigidbody2D rb;\n  bool jumpPressed, jumpHeld;\n\n  void Awake() => rb = GetComponent<Rigidbody2D>();\n\n', 50);
type('  void Update()\n  {\n    var kb = Keyboard.current;\n', 40);
type('    if (kb.spaceKey.wasPressedThisFrame)\n      jumpPressed = true;\n', 20, 'in');
type('    jumpHeld = kb.spaceKey.isPressed;\n  }\n\n', 36);
type('  void FixedUpdate()\n  {\n', 40);
type('    bool grounded = Physics2D.OverlapCircle(\n      groundCheck.position, 0.1f, groundLayer);\n', 30, 'gr');
type('    float g = Physics2D.gravity.y * rb.gravityScale;\n    float dt = Time.fixedDeltaTime;\n    Vector2 v = rb.linearVelocity;\n\n', 44);
type('    if (jumpPressed && grounded)\n      v.y = Mathf.Sqrt(2f * -g * jumpHeight);\n', 18, 'jv');
type('    jumpPressed = false;\n\n', 40);
pause(2.2);
type('    rb.linearVelocity = v;', 12, 'apply');
type('\n  }\n}', 30);

// 8 game feel: two blocks inserted before rb.linearVelocity = v;
at(140.4); moveAfter('jumpPressed = false;\n');
type('    if (v.y < 0)   // caindo: gravidade extra\n      v.y += g * (fallMultiplier - 1f) * dt;\n', 22, 'fall');
at(146.0); type('    else if (v.y > 0 && !jumpHeld)   // soltou\n      v.y += g * (lowJumpMultiplier - 1f) * dt;\n', 22, 'low');

// ---------- game takes (absolute times; physics in physics.js) ----------
const RUN = { level: 'A', x0: -4, vx: 6, jumpAtX: 3.2 };
const FINAL = { h: 3, fallMul: 2.5, lowMul: 2, hold: 1, stopX: 13 };
export const TAKES = [
  { id: 'hookFail', on: [0, 3.3], t0: 0.5, ...RUN, h: 0.6, hold: 0.3 },
  { id: 'hookWin', on: [3.9, 8], t0: 3.9, ...RUN, ...FINAL, chest: true },
  { id: 'moon', on: [8, 17.7], t0: MARK.moon + 0.3, ...RUN, mode: 'v0', v0: 7.7, gScale: 0.3, hold: 4, show: 'trail' },
  { id: 'brick', on: [17.7, 22.7], t0: MARK.brick + 0.2, ...RUN, mode: 'v0', v0: 7.7, gScale: 3, hold: 4, show: 'trail' },
  { id: 'good', on: [22.7, 30.5], t0: MARK.good + 0.2, ...RUN, ...FINAL, chest: true, show: 'trail' },
  // gravity: slow motion, then real time, trail with velocity arrows
  { id: 'g1', on: [30.5, 41.5], t0: MARK.grav + 0.3, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.4, 2]], mode: 'v0', v0: 7.7, timeScale: 0.33, show: 'vel' },
  { id: 'g2', on: [41.5, 47.8], t0: 41.8, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.3, 2]], mode: 'v0', v0: 7.7, timeScale: 0.5, show: 'vel' },
  { id: 'g3', on: [47.8, 55], t0: 48.1, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.2, 2], [2.5, 4]], mode: 'v0', v0: 7.7, show: 'vel' },
  // the loop: one jump stepped slowly (graph panel), then real time
  { id: 'loop', on: [55, 72.5], t0: MARK.ly + 0.4, level: 'B', x0: -1, vx: 0.9, presses: [[0.05, 2]], mode: 'v0', v0: 7.7, show: 'steps',
    timeMap: tl => tl < 6 ? tl * 0.05 : tl < 10 ? 0.3 + (tl - 6) * 0.33 : 1.62 + (tl - 10) },
  { id: 'loop2', on: [72.5, 75], t0: 72.6, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.2, 2], [2.4, 4]], mode: 'v0', v0: 7.7, show: 'trail' },
  // the formula: jump in place to the 3 m line
  { id: 'c1', on: [75, 84.2], t0: MARK.v0 + 0.5, level: 'B', x0: 0, presses: [[0.2, 2]], mode: 'v0', v0: 7.67, show: 'ruler' },
  { id: 'c2', on: [84.2, 90], t0: 84.4, level: 'B', x0: 0, presses: [[0.2, 2], [2.6, 4]], mode: 'v0', v0: 7.67, show: 'ruler' },
  // Unity: gravity switched on (falls into place)
  { id: 'u', on: [90, 105], t0: 91.8, level: 'B', x0: 0, y0: 2.2, presses: [[6.5, 7.5], [9.5, 10.5]], h: 3, show: 'gizmo' },
  // the code: a press every 2.6 s; the jump only works once rb.linearVelocity = v exists
  { id: 'code', on: [105, 140], t0: 105, level: 'B', x0: 0, presses: Array.from({ length: 13 }, (_, i) => [3.0 + i * 2.6, 3.0 + i * 2.6 + 1.2]), h: 3, applyAt: MARK.apply, show: 'code' },
  // game feel: ghost (no extra gravity) vs feel; then tap vs hold
  { id: 'feelGhost', on: [140, 150.3], t0: MARK.fall + 0.3, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.2, 2], [2.6, 4.4]], h: 3, show: 'ghost' },
  { id: 'feel', on: [140, 150.3], t0: MARK.fall + 0.3, level: 'B', x0: -2.5, vx: 2.2, presses: [[0.2, 2], [2.6, 4.4]], h: 3, fallMul: 2.5, show: 'trail' },
  { id: 'tap', on: [150.3, 155.6], t0: MARK.low + 0.3, level: 'B', x0: -3, vx: 2.2, presses: [[0.2, 0.32], [2.0, 3.4]], h: 3, fallMul: 2.5, lowMul: 2, show: 'tap' },
  { id: 'end', on: [155.6, 162], t0: 155.7, ...RUN, ...FINAL, chest: true },
];

// ---------- captions (game view, top) ----------
export const CAPS = [
  { t0: 0.2, t1: 7.9, big: true, lines: [['E SE VOCÊ SOUBESSE', 2, 'white'], ['PROGRAMAR A FÍSICA', 2, 'white'], ['DE UM JOGO?', 3, 'gold']] },
  { t0: MARK.moon + 0.3, t1: 17.6, lines: [['PULO DE LUA', 2, 'teal'], ['FLUTUA E NÃO DESCE', 1, 'white']] },
  { t0: MARK.brick + 0.2, t1: 22.6, lines: [['PULO DE TIJOLO', 2, 'red'], ['SOBE NADA E DESPENCA', 1, 'white']] },
  { t0: MARK.good + 0.2, t1: 28.3, lines: [['PULO CERTO', 2, 'gold']] },
  { t0: 28.3, t1: 30.4, lines: [['MESMO BONECO.', 2, 'white'], ['SÓ A FÍSICA MUDOU.', 2, 'gold']] },
  { t0: MARK.grav + 0.3, t1: 38.5, lines: [['A GRAVIDADE NÃO', 2, 'white'], ['PUXA A POSIÇÃO...', 2, 'white']] },
  { t0: 38.5, t1: 44, lines: [['ELA TIRA 9,8 M/S', 2, 'gold'], ['DA VELOCIDADE', 2, 'white'], ['A CADA SEGUNDO', 2, 'white']] },
  { t0: 44, t1: 50, lines: [['NO TOPO, V.Y = 0', 2, 'teal'], ['POR ISSO É UMA CURVA', 1, 'white']] },
  { t0: 50, t1: 54.9, lines: [['SOBE RÁPIDO, FREIA,', 1, 'white'], ['PARA E VOLTA', 1, 'white']] },
  { t0: MARK.ly + 0.4, t1: 66.5, lines: [['O MOTOR SÓ REPETE', 2, 'white'], ['DUAS SOMAS', 2, 'gold']] },
  { t0: 66.5, t1: 72.4, lines: [['50 VEZES POR SEGUNDO', 2, 'teal']] },
  { t0: 72.5, t1: 74.9, lines: [['RÁPIDO O BASTANTE,', 2, 'white'], ['VIRA CURVA', 2, 'gold']] },
  { t0: MARK.h + 0.2, t1: 81, lines: [['COMECE PELA ALTURA,', 2, 'white'], ['NÃO PELA FORÇA', 2, 'white']] },
  { t0: 81, t1: 89.9, lines: [['V = √(2·G·H)', 3, 'gold'], ['3 M -> 7,67 M/S', 2, 'white']] },
  { t0: 90.3, t1: 94, lines: [['NA UNITY:', 2, 'white'], ['3 PEÇAS NO BONECO', 2, 'gold']] },
  { t0: MARK.in + 0.3, t1: MARK.gr, lines: [['APERTOU? FICA ANOTADO', 1, 'white'], ['PRO PASSO DE FÍSICA', 1, 'white']] },
  { t0: MARK.gr + 0.3, t1: MARK.jv, lines: [['PÉ NO CHÃO?', 2, 'white'], ['VERDE = SIM', 1, 'green']] },
  { t0: MARK.jv + 0.3, t1: MARK.apply, lines: [['AINDA NADA...', 2, 'red'], ['FALTA APLICAR', 1, 'white']] },
  { t0: MARK.apply + 0.3, t1: 139.9, lines: [['AGORA PULA', 2, 'gold'], ['EXATAMENTE 3 M', 1, 'white']] },
  { t0: MARK.fall + 0.3, t1: 150.2, lines: [['CAI 2,5X MAIS FORTE', 2, 'gold'], ['SEM FLUTUAR', 1, 'white']] },
  { t0: MARK.low + 0.3, t1: 155.5, lines: [['SOLTOU CEDO =', 2, 'white'], ['PULO CURTO', 2, 'gold']] },
  { t0: 158.6, t1: 162, lines: [['PRÓXIMO EP:', 1, 'white'], ['COLISÃO? ATRITO?', 2, 'gold'], ['PROJÉTIL? COMENTA!', 2, 'gold']] },
];

// ---------- links: a line in the editor -> the thing it changes in the game ----------
// target: 'hero' | 'feet' | 'ruler' | 'key' | 'graph' | 'vel'
export const LINKS = [
  { t0: MARK.moon - 0.2, t1: MARK.moon + 3.5, find: 'rb.gravityScale', target: 'hero' },
  { t0: MARK.brick - 0.2, t1: MARK.brick + 3, find: 'rb.gravityScale', target: 'hero' },
  { t0: MARK.good - 0.5, t1: MARK.good + 3, find: 'fallMultiplier', target: 'hero' },
  { t0: MARK.grav - 0.2, t1: MARK.grav + 4, find: 'Physics2D.gravity', target: 'vel' },
  { t0: MARK.vy - 0.3, t1: MARK.vy + 3, find: '+7,7', target: 'vel' },
  { t0: MARK.lv, t1: 68, find: 'v.y += g', target: 'graph' },
  { t0: MARK.ly, t1: 68, find: 'y   +=', target: 'hero' },
  { t0: MARK.h - 0.2, t1: MARK.h + 2.5, find: 'jumpHeight = 3f', target: 'ruler' },
  { t0: MARK.v0 - 0.2, t1: MARK.v0 + 4.5, find: 'float v0', target: 'hero' },
  { t0: MARK.f_h - 0.2, t1: MARK.f_h + 2.5, find: 'jumpHeight = 3f', target: 'ruler' },
  { t0: MARK.f_gc - 0.2, t1: MARK.f_gc + 2.5, find: 'Transform groundCheck', target: 'feet' },
  { t0: MARK.in - 0.2, t1: MARK.in + 3.5, find: 'wasPressedThisFrame', target: 'key' },
  { t0: MARK.gr - 0.2, t1: MARK.gr + 3.5, find: 'OverlapCircle', target: 'feet' },
  { t0: MARK.jv - 0.2, t1: MARK.jv + 3.5, find: 'Mathf.Sqrt', target: 'hero' },
  { t0: MARK.apply - 0.2, t1: MARK.apply + 4, find: 'rb.linearVelocity = v', target: 'hero' },
  { t0: MARK.fall - 0.2, t1: MARK.fall + 3.5, find: 'fallMultiplier - 1f', target: 'hero' },
  { t0: MARK.low - 0.2, t1: MARK.low + 3.5, find: 'lowJumpMultiplier - 1f', target: 'hero' },
];

// the inspector rows (Unity chapter): [t, kind, text, value]
export const INSPECTOR = [
  [90.6, 'obj', 'Player', ''],
  [91.4, 'comp', 'Rigidbody 2D', ''], [91.7, 'field', 'Body Type', 'Dynamic'], [91.9, 'field', 'Gravity Scale', '1'],
  [94.2, 'comp', 'Box Collider 2D', ''], [94.5, 'field', 'Size', '0.8 x 1.75'],
  [96.6, 'child', 'GroundCheck', '(no pé)'],
  [98.6, 'field', 'Layer do chão', 'Ground'],
  [100.6, 'comp', 'PlayerJump (Script)', ''], [100.9, 'field', 'Jump Height', '3'],
];
export const UNITY = { rb: 91.4, col: 94.2, gc: 96.6, layer: 98.6, script: 100.6 };
