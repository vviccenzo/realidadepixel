"""E se você virasse um supersoldado? — episódio com voz (ElevenLabs) + legenda com efeito de leitura.
Arte 270x480 (x4), paleta de 23 cores + acento, personagens do rig a 12 fps, câmera e partículas a 30 fps.
python3 epsm.py --frames 1,9.5   -> stills/      |   python3 epsm.py   -> video.mp4 + check.pkl"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import ep
import rig, rigsm, poses
from ep import rect, line, disc, blit, ease, eout, cl, lerp, tw, draw_text, wrap, hx, keyp, mixp

AW, AH = 270, 480
GROUND = 340          # padrão v2: cena ocupa ~14% a ~72% da altura
HANDLE_Y = 50
NAMES = ['ink', 'deep', 'purp', 'haze', 'b0', 'b1', 'b2', 'b3', 'b4', 'st0', 'st1', 'st2', 'sk0', 'sk1', 'sk2',
         'br0', 'br1', 'br2', 'f0', 'f1', 'f2', 'white']
COLS = ['#160c1c', '#2e1e36', '#4e3046', '#6e5a7e', '#10142e', '#1e2e5e', '#3456a0', '#6e98d8', '#a8dcff', '#525a6a', '#8e98a8',
        '#d4dce6', '#8a4e44', '#bf8c5c', '#e0a47c', '#46282e', '#6a4232', '#946244', '#a8403e', '#e07a44', '#fbe2a0', '#fff8e7']
ep.BASE = COLS
K = {n: hx(c) for n, c in zip(NAMES, COLS)}
# nomes usados pelas funções herdadas (Watt, texto, holograma)
K.update(sand2=K['br2'], sand3=K['sk1'], sand4=K['f2'], blue0=K['b1'], blue1=K['b2'], blue2=K['b4'], cream=K['f2'], sky3=K['f0'], sky4=K['f1'],
         leath2=K['br2'], sand1=K['br1'])
ep.K.clear(); ep.K.update(K)
ACCS = dict(hook='#ffb040', ch1='#e0503a', ch2='#5ad0a0', ch3='#ffb040', ladder='#ffd24a', verdict='#e0503a')

# ---------------- tempo (alinhado ao áudio) ----------------
SC = [(0.0, 7.6, 'hook', 'hook'), (7.6, 20.1, 'heart', 'ch1'), (20.1, 33.8, 'ox', 'ch1'), (33.8, 47.1, 'bone', 'ch1'),
      (47.1, 58.9, 'mine', 'ch2'), (58.9, 69.95, 'cliff', 'ch2'), (69.95, 81.15, 'factory', 'ch3'), (81.15, 91.75, 'lab', 'ch3'),
      (91.75, 102.3, 'steps', 'ladder'), (102.3, 111.1, 'verdict', 'verdict'), (111.1, 115.6, 'joke', 'verdict')]
DURATION = 115.6
SEALS = {7.6: '1 O CORPO', 47.1: '2 OS PODERES', 69.95: '3 A ARMADURA'}
LAB = [  # t0, t1, título, sub, cor do título ('acc' ou 'white')
    (0.0, 7.6, 'E SE VOCÊ VIRASSE UM SUPERSOLDADO?', None, 'white'),
    (8.8, 14.6, '2 CORAÇÕES', 'JÁ EXISTE', 'acc'),
    (14.6, 18.2, 'E NO HUMANO?', 'SÓ SALVA A VIDA', 'white'),
    (18.2, 20.1, 'FORÇA EXTRA: ZERO', None, 'acc'),
    (20.1, 24.6, 'MIOSTATINA = FREIO', None, 'white'),
    (24.6, 28.4, 'SEM O FREIO', '2X MÚSCULO', 'acc'),
    (28.4, 33.8, 'E NUM ADULTO?', 'SÓ EM TESTE', 'white'),
    (33.8, 40.0, 'OSSO QUE NÃO QUEBRA', 'UMA FAMÍLIA RARA', 'white'),
    (40.0, 45.9, '+13% EM 1 ANO', 'PRA OSTEOPOROSE', 'acc'),
    (45.9, 47.1, 'NÃO É BLINDAGEM', None, 'acc'),
    (48.3, 53.8, 'INFRAVERMELHO', 'POR 10 SEMANAS', 'acc'),
    (53.8, 58.9, 'E NO HUMANO?', 'NUNCA TESTADO', 'white'),
    (58.9, 63.1, 'MEIO CÉREBRO', 'DORMINDO VOANDO', 'acc'),
    (63.1, 69.95, 'E VOCÊ?', 'SÓ EM LUGAR NOVO', 'white'),
    (71.2, 77.7, 'TRAJE MOTORIZADO', 'CANCELADO: 2019', 'white'),
    (77.7, 81.15, 'FALTOU BATERIA', None, 'acc'),
    (81.15, 84.8, 'CHIP NO CÉREBRO', None, 'white'),
    (84.8, 88.9, '~26 PESSOAS', 'MOVEM UM CURSOR', 'acc'),
    (88.9, 91.75, 'CURSOR NÃO É ARMADURA', None, 'acc'),
    (92.0, 94.9, 'CORAÇÃO: EXISTE', None, 'acc'),
    (94.9, 96.9, 'OSSO: UM POUCO', None, 'acc'),
    (96.9, 99.9, 'MÚSCULO E OLHO: TESTE', None, 'acc'),
    (99.9, 102.3, 'ARMADURA: CANCELADA', None, 'acc'),
    (102.3, 108.8, 'VEREDITO DO WATT', None, 'white'),
    (108.8, 111.1, 'IMPOSSÍVEL', 'POR ENQUANTO', 'acc'),
    (113.9, 115.6, 'BATERIA: 0%', None, 'acc'),
]
WORDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')))
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- legendas com efeito de leitura ----------------
SUBW = 178; SUBX0, SUBX1 = 32, 222; SUBY = 352
def _chunks():
    out, cur = [], []
    def flush():
        if cur: out.append(list(cur)); cur.clear()
    for i, w in enumerate(WORDS):
        txt = w['w'].upper()
        trial = ' '.join(x['txt'] for x in cur + [dict(txt=txt)])
        if cur and (len(wrap(trial, 2, SUBW)) > 2 or len(cur) >= 6): flush()
        cur.append(dict(txt=txt, t0=w['t0'], t1=w['t1']))
        if txt.endswith(('.', '?', ':')) or (txt.endswith('...') and len(cur) >= 2): flush()
    flush()
    res = []
    for k, c in enumerate(out):
        a = c[0]['t0'] - 0.05
        nxt = out[k + 1][0]['t0'] - 0.05 if k + 1 < len(out) else DURATION
        b = min(nxt, c[-1]['t1'] + 0.7)
        res.append((a, b, c))
    return res
CHUNKS = _chunks()
def subtitles(img, t, acc):
    for a, b, c in CHUNKS:
        if a <= t < b: break
    else: return None
    full = ' '.join(w['txt'] for w in c)
    import padrao2
    grupos = padrao2.linhas([w['txt'] for w in c], tw, SUBW)
    lines = [' '.join(g) for g in grupos]
    idx = 0; lay = []
    for g in grupos:
        lay.append(c[idx:idx + len(g)]); idx += len(g)
    h = len(lines) * 16 + 4
    wmax = max(tw(l, 2) for l in lines)
    x0 = (SUBX0 + SUBX1 - wmax) // 2 - 4; y0 = SUBY
    rect(img, x0, y0, wmax + 8, h, K['ink'])
    rect(img, x0, y0 + h - 1, wmax + 8, 1, K['deep'])
    y = y0 + 3
    for ln, ws in zip(lines, lay):
        x = (SUBX0 + SUBX1 - tw(ln, 2)) // 2
        for w in ws:
            col = acc if w['t0'] <= t < max(w['t1'], w['t0'] + 0.12) else (K['white'] if t >= w['t1'] else K['st2'])
            draw_text(img, w['txt'], x, y, col, 2)
            x += tw(w['txt'] + ' ', 2) + 2
        y += 16
    box = (x0, y0, x0 + wmax + 8, y0 + h, full)
    ep.BOXES.append(box)
    return box

# ---------------- personagens ----------------
_SP = {}
def _pkey(p): return json.dumps({k: (list(v) if isinstance(v, (tuple, np.ndarray)) else v) for k, v in p.items()}, sort_keys=True, default=float)
def sprite(build, pose, scale, yaw, flip=False):
    W, H = (120, 150) if build is rigsm.armored else ((84, 104) if scale <= .9 else (2 * int(56 * scale), int(130 * scale)))
    key = (build.__name__, _pkey(pose), scale, yaw, flip)
    if key not in _SP:
        im, info = rig.render(pose, yaw, size=(W, H), origin=(W // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SP[key] = (im, info, bot)
    return _SP[key]
YAW = math.pi / 2 * 0.62
RS, SS = 1.25, 1.6           # escala do recruta / do supersoldado
def put(img, build, pose, x, ground=GROUND, flip=False, scale=None, rot=0, shadow=True, sq=1.0):
    scale = scale or (SS if build is rigsm.armored else RS)
    im, info, bot = sprite(build, pose, scale, YAW, flip)
    if sq != 1.0:
        h = im.shape[0]; nh = int(round(h * sq))
        idx = np.clip(((np.arange(nh) + 0.5) / sq).astype(int), 0, h - 1)
        im2 = np.zeros_like(im)
        if nh <= h: im2[h - nh:] = im[idx]
        else: im2[:] = im[idx][nh - h:]
        im = im2
    if rot: im = np.rot90(im, rot).copy(); a = im[..., 3] > 0; bot = np.nonzero(a.any(1))[0].max()
    X = int(round(x - im.shape[1] / 2)); Y = int(round(ground - bot))
    a = im[..., 3] > 0
    ys, xs = np.nonzero(a)
    if shadow and len(ys):
        base = ys.max(); h_ = base - ys
        sy = (Y + base - h_ * 0.22).astype(int); sx = (X + xs + h_ * 0.55).astype(int)
        ok = (sy >= 0) & (sy < AH) & (sx >= 0) & (sx < AW) & (sy >= ground - 4)
        img[sy[ok], sx[ok]] = K['ink']
    blit(img, im, X, Y)
    if not rot:
        edge = a & ~np.roll(a, -1, 1)
        ys, xs = np.nonzero(edge)
        for y_, x_ in zip(ys, xs):
            pass   # padrão v2: sem contorno pontilhado claro
    ys_, xs_ = np.nonzero(a)
    tb = (X + xs_.min(), Y + ys_.min(), X + xs_.max() + 1, Y + ys_.max() + 1) if len(ys_) else None
    if rot: return {}, tb
    s = scale
    return ({k: ((im.shape[1] - 1 - v[0]) if False else v[0]) + X for k, v in []}, None) if False else \
        ({k: (X + v[0], Y + v[1]) for k, v in info.items()}, tb)

def P(**k):
    d = dict(rig.POSE0); d.update(k); return d
IDLE = poses.KEY['PARADO']
def breathe(p, t):
    f = int(t * 12) // 6 % 2
    q = dict(p); q['hips_y'] = p.get('hips_y', 0) - f * 0.6; q['chest'] = (p['chest'][0] - f * 0.03, p['chest'][1], p['chest'][2])
    if (t % 3.1) < 2 / 12: q['blink'] = True
    return q
def q12(t): return math.floor(t * 12) / 12
def pose_for(act, u, t):
    I = IDLE
    if act in ('idle', 'look', 'lookup'):
        p = breathe(I, t)
        if act == 'look': p['head'] = (0.05, 0.15 + 0.2 * math.sin(t * 1.3), 0.04)
        if act == 'lookup': p['head'] = (-0.45, 0.1, 0.0); p['chest'] = (-0.12, 0, -0.05)
        return p
    if act == 'shrug':
        f = (int(u * 12) // 4) % 3; s_ = [0, 1, 0.4][f]
        return P(armR=(0.35 + 0.3 * s_, 0.5 + 0.3 * s_, 1.3 * s_ + 0.3), armL=(0.3 + 0.3 * s_, 0.5 + 0.3 * s_, 1.2 * s_ + 0.3), head=(0.1 * s_, 0.2, 0.15 * s_), hips_y=-0.8 * s_)
    if act == 'flex':
        up = P(armR=(1.5, 0.9, 2.1), armL=(0.1, 0.3, 0.3), chest=(-0.08, 0.1, 0), head=(0.1, 0.4, 0), legL=(0.1, 0.1, 0.2), legR=(-0.1, 0.15, 0.3))
        ant = P(armR=(0.4, 0.4, 0.9), chest=(0.15, 0, 0), legL=(0.2, 0.1, 0.5), legR=(0.0, 0.15, 0.5))
        p = keyp([(0, breathe(I, t)), (0.3, ant), (0.6, up), (1.4, up), (1.8, breathe(I, t))], u)
        if 0.6 < u < 1.4: p['armR'] = (1.5, 0.9, 2.1 + 0.08 * math.sin(t * 30))
        return p
    if act == 'pull':
        f = int(u * 12) % 4
        k = [0, 1, 0.6, 1][f]
        return P(armR=(0.9 + 0.1 * k, 0.2, 0.6), armL=(1.0, 0.1, 0.4 + 0.3 * k), chest=(-0.2 - 0.1 * k, 0.2, 0), pel=(-0.05, 0, 0), legL=(0.45, 0.1, 0.3), legR=(-0.3, 0.1, 0.3), head=(0.1, 0.3, 0))
    if act == 'recoil':
        hit = P(chest=(-0.45, -0.1, 0.1), head=(-0.3, 0, 0), pel=(0.15, 0, 0), armR=(1.0, 0.7, 0.9), armL=(0.6, 0.7, 0.9), legL=(0.55, 0.15, 0.85), legR=(-0.3, 0.15, 0.4))
        return keyp([(0, breathe(I, t)), (0.15, hit), (0.5, hit), (1.2, breathe(I, t))], u)
    if act == 'blind':
        ph = (u % 1.2) / 1.2
        a = P(armR=(1.4, 0.15, 0.2), armL=(1.3, 0.2, 0.25), legL=(0.4, 0.05, 0.2), legR=(-0.35, 0.05, 0.4), chest=(0.15, 0.1, 0), head=(0.1, 0.3, 0))
        b = P(armR=(1.3, 0.25, 0.25), armL=(1.45, 0.1, 0.2), legL=(-0.35, 0.05, 0.4), legR=(0.4, 0.05, 0.2), chest=(0.15, -0.1, 0), head=(0.1, -0.2, 0))
        return keyp([(0, a), (0.6, b), (1.2, a)], ph * 1.2)
    if act == 'strain':
        f = int(u * 12) % 6; bend = [0, 0.25, 0.35, 0.15, 0.3, 0.1][f]
        return P(chest=(0.2 + bend, 0, 0.05), head=(-0.2 + 0.2 * bend, 0, 0), armR=(0.9, 0.5, 1.6), armL=(0.9, 0.5, 1.6), legL=(0.3, 0.15, 0.5), legR=(-0.1, 0.15, 0.4))
    if act == 'walk':
        ph = (u % 0.8) / 0.8
        a, b = poses.KEY['PASSO'], dict(poses.KEY['PASSO'], legL=poses.KEY['PASSO']['legR'], legR=poses.KEY['PASSO']['legL'],
                                       armL=poses.KEY['PASSO']['armR'], armR=poses.KEY['PASSO']['armL'], footL=poses.KEY['PASSO']['footR'], footR=poses.KEY['PASSO']['footL'])
        return keyp([(0, a), (0.4, b), (0.8, a)], ph * 0.8)
    if act == 'hop':
        return P(legL=(0.7, 0.1, 1.1), legR=(0.3, 0.1, 1.2), armL=(1.2, 0.3, 0.4), armR=(1.0, 0.3, 0.4), chest=(0.15, 0, 0))
    return breathe(I, t)

# ---------------- objetos desenhados ----------------
def heart_icon(img, x, y, s, col, ol=None):
    disc(img, x - s * 0.5, y, s * 0.6, col, ol); disc(img, x + s * 0.5, y, s * 0.6, col, ol)
    for k in range(int(s * 1.4)):
        w = max(0, int(s * 1.1 - k * 0.8))
        rect(img, x - w, y + k, 2 * w + 1, 1, col)
def padlock(img, x, y, col, opened=0.0):
    rect(img, x - 6, y - 4, 13, 11, K['ink']); rect(img, x - 5, y - 3, 11, 9, col); rect(img, x - 1, y, 3, 4, K['ink'])
    oy = int(-6 * opened)
    for k in range(3): rect(img, x - 4 + k * 0, y - 10 + oy, 2, 7, K['st1']), rect(img, x + 3, y - 10 + oy - (3 if opened > 0 else 0), 2, 7, K['st1'])
    rect(img, x - 4, y - 11 + oy, 9, 2, K['st1'])
def ox(img, x, y, m, t):
    """boi de perfil olhando para a esquerda; m = músculo (0..1)"""
    bw, bh = 30 + 6 * m, 15 + 5 * m
    for lx in (-bw + 8, -bw + 16, bw - 16, bw - 8):
        rect(img, x + lx - 1, y - 16, 6 + 2 * m, 16, K['ink']); rect(img, x + lx, y - 16, 4 + 2 * m, 15, K['br0'])
    yy, xx = np.ogrid[:AH, :AW]
    cy = y - 16 - bh * 0.6
    body = ((xx - x) / bw) ** 2 + ((yy - cy) / bh) ** 2 <= 1
    img[(((xx - x) / (bw + 1)) ** 2 + ((yy - cy) / (bh + 1)) ** 2 <= 1)] = K['ink']
    img[body] = K['br1']
    img[body & (yy < cy - bh * 0.35)] = K['br2']
    if m > 0.05:   # massas musculares
        for (dx, dy, r) in ((-bw * 0.55, -2, 7 * m), (bw * 0.45, -1, 8 * m), (-bw * 0.1, -bh * 0.3, 6 * m)):
            disc(img, x + dx, cy + dy, r, K['br2']); disc(img, x + dx - r * 0.3, cy + dy - r * 0.4, r * 0.35, K['sk1'])
    hx_, hy = x - bw - 4, cy - 6 + 2 * math.sin(t * 2)
    disc(img, hx_, hy, 8 + m * 2, K['br1'], K['ink']); disc(img, hx_ - 6, hy + 4, 5, K['sk0'])
    rect(img, hx_ - 1, hy - 3, 2, 2, K['ink'])
    line(img, hx_ + 2, hy - 7, hx_ + 9, hy - 13, K['f2'], 2); line(img, hx_ - 4, hy - 7, hx_ - 10, hy - 13, K['f2'], 2)
    rect(img, x + bw - 1, cy - 4, 2, 14, K['br0'])   # rabo
def mouse(img, x, y, t, eyecol):
    rect(img, x - 8, y - 6, 15, 6, K['ink']); rect(img, x - 7, y - 5, 13, 5, K['st1']); rect(img, x - 6, y - 5, 10, 2, K['st2'])
    rect(img, x - 12, y - 6, 6, 5, K['st1']); rect(img, x - 13, y - 4, 2, 2, K['sk2'])
    rect(img, x - 10, y - 9, 3, 3, K['sk2'])
    rect(img, x - 11, y - 5, 2, 1, eyecol)
    line(img, x + 7, y - 2, x + 14, y - 4 + 2 * math.sin(t * 6), K['sk2'])
def bird(img, x, y, t, eye_on):
    f = int(t * 6) % 2
    wy = -6 if f else 4
    line(img, x - 22, y + wy, x - 8, y - 2, K['ink'], 2); line(img, x - 8, y - 2, x, y, K['ink'], 2)
    line(img, x + 22, y + wy, x + 8, y - 2, K['ink'], 2); line(img, x + 8, y - 2, x, y, K['ink'], 2)
    rect(img, x - 3, y - 2, 8, 4, K['ink']); rect(img, x + 4, y - 4, 5, 4, K['ink']); rect(img, x + 9, y - 2, 4, 1, K['st1'])
    rect(img, x + 2, y + 1, 4, 3, K['f0'])   # papo vermelho
    rect(img, x + 6, y - 3, 1, 1, K['f2'] if eye_on else K['deep'])
def brain(img, x, y, left_on, right_on, acc):
    for sx, on in ((-1, left_on), (1, right_on)):
        cx = x + sx * 5
        disc(img, cx, y, 6, acc if on else K['deep'], K['ink'])
        if on: rect(img, cx - 2, y - 3, 3, 1, K['white']); rect(img, cx - 1, y + 1, 3, 1, K['white'])
    rect(img, x, y - 6, 1, 12, K['ink'])
def battery(img, x, y, level, col):
    rect(img, x - 1, y - 1, 22, 12, K['ink']); rect(img, x, y, 20, 10, K['deep']); rect(img, x + 20, y + 3, 3, 4, K['ink'])
    rect(img, x + 1, y + 1, int(18 * level), 8, col)
def stamp_x(img, x0, y0, x1, y1, col):
    line(img, x0, y0, x1, y1, col, 3); line(img, x1, y0, x0, y1, col, 3)
def qmark(img, x, y, col):
    draw_text(img, '?', x + 1, y + 1, K['ink'], 2); draw_text(img, '?', x, y, col, 2)

# ---------------- cenários (base estática, construída uma vez) ----------------
yy, xx = np.mgrid[0:AH, 0:AW]
def bands(img, spec):
    for y0, c in spec: img[yy >= y0] = K[c]
def floor(img, top, c1, c2, c3):
    img[yy >= top] = K[c1]; img[yy >= top + 22] = K[c2]; img[yy >= top + 90] = K[c3]
    img[np.abs(yy - top) < 1] = K[c1]
def build_ruins(night=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    if night: bands(img, [(0, 'b0'), (120, 'b1'), (200, 'purp')])
    else: bands(img, [(0, 'deep'), (110, 'purp'), (170, 'f0'), (215, 'f1')])
    if night:
        disc(img, 205, 150, 12, K['f2']); disc(img, 200, 147, 11, K['b1'])
    # prédios em ruína ao fundo
    rng = np.random.default_rng(4)
    x = 0
    while x < AW:
        w = int(rng.integers(18, 40)); h = int(rng.integers(40, 110))
        top = 230 - h
        img[top:236, x:x + w] = K['deep' if not night else 'b0']
        for k in range(int(rng.integers(1, 4))):   # janelas vazadas
            wx, wy = x + int(rng.integers(3, max(4, w - 6))), top + int(rng.integers(6, max(7, h - 10)))
            img[wy:wy + 5, wx:wx + 3] = K['f1' if not night else 'b1']
        for k in range(4):   # topo quebrado
            img[top:top + int(rng.integers(0, 9)), x + int(rng.integers(0, w)):x + int(rng.integers(0, w)) + 3] = img[top - 1, x] if top > 0 else K['deep']
        x += w + int(rng.integers(2, 12))
    # pilares quebrados no plano médio
    for px_, ph in ((14, 70), (240, 54), (120, 30)):
        img[GROUND - ph:GROUND, px_:px_ + 12] = K['purp' if not night else 'b1']
        img[GROUND - ph:GROUND, px_:px_ + 3] = K['haze' if not night else 'b2']
        img[GROUND - ph - 3:GROUND - ph, px_ + 2:px_ + 8] = K['purp' if not night else 'b1']
    floor(img, GROUND, 'br1' if not night else 'deep', 'br0' if not night else 'b0', 'deep' if not night else 'ink')
    for k in range(60):
        x_, y_ = int(rng.uniform(0, AW)), int(rng.uniform(GROUND + 2, AH - 4))
        img[y_:y_ + 2, x_:x_ + int(rng.integers(2, 6))] = K['br2' if not night else 'purp']
    return img
def build_surgery():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['st0']
    img[(yy % 14 == 0) | (xx % 14 == 0)] = K['st1']
    img[:60] = K['deep']
    disc(img, 150, 92, 22, K['st1'], K['ink']); disc(img, 150, 92, 14, K['f2'])   # lâmpada cirúrgica
    img[60:72, 148:152] = K['ink']
    floor(img, GROUND, 'st1', 'st0', 'deep')
    img[(yy > GROUND) & ((xx + yy) % 24 == 0)] = K['st0']
    return img
def build_corral():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (100, 'b3'), (180, 'b4')])
    disc(img, 60, 120, 14, K['f2'])
    hill = yy >= 214 + 10 * np.sin(xx * 0.03) + 4 * np.sin(xx * 0.11)
    img[hill] = K['b2']
    floor(img, GROUND, 'br2', 'br1', 'br0')
    for ry in (GROUND - 34, GROUND - 18):   # cerca
        img[ry:ry + 4, :] = K['br1']; img[ry:ry + 1, :] = K['sk1']
    for px_ in range(4, AW, 40):
        img[GROUND - 44:GROUND, px_:px_ + 5] = K['br0']; img[GROUND - 44:GROUND, px_:px_ + 1] = K['br2']
    return img
def build_xray():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['deep']
    img[(xx % 30 == 0)] = K['purp']
    floor(img, GROUND, 'purp', 'deep', 'ink')
    rect(img, 104, 140, 124, 112, K['ink'])
    return img
def build_mine():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['ink']
    for k, (w, c) in enumerate(((250, 'deep'), (170, 'purp'), (110, 'deep'))):
        x0 = (AW - w) // 2; top = 120 + k * 22; bot = GROUND - k * 6
        rect(img, x0, top, 8, bot - top, K['br0']); rect(img, x0 + w - 8, top, 8, bot - top, K['br0']); rect(img, x0, top, w, 7, K['br1'])
    floor(img, GROUND, 'deep', 'ink', 'ink')
    for k in range(9):   # trilhos
        rect(img, 20 + k * 28, GROUND + 6, 14, 3, K['br0'])
    rect(img, 0, GROUND + 3, AW, 2, K['st0']); rect(img, 0, GROUND + 12, AW, 2, K['st0'])
    return img
def build_cliff():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (130, 'b1'), (215, 'b2')])
    disc(img, 210, 120, 13, K['f2']); disc(img, 214, 117, 3, K['st2'])
    rng = np.random.default_rng(7)
    for k in range(40): img[int(rng.uniform(70, 200)), int(rng.uniform(0, AW))] = K['st2']
    sea = yy >= 232
    img[sea] = K['b1']; img[sea & (yy > 248)] = K['b0']
    cliff = (yy >= GROUND - 4 + 0 * xx) & (xx < 205 + 0.3 * (yy - GROUND))
    img[(yy >= GROUND - 2) & (xx < 200)] = K['purp']
    floor_ = yy >= GROUND
    img[floor_ & (xx < 200 + (yy - GROUND) * 0.4)] = K['deep']
    img[(np.abs(yy - GROUND) < 1) & (xx < 200)] = K['haze']
    img[floor_ & (xx >= 200 + (yy - GROUND) * 0.4)] = K['b0']
    # barraca
    for k in range(26):
        rect(img, 150 - k, GROUND - 26 + k, 2 * k + 1, 1, K['f0'] if k < 22 else K['br0'])
    rect(img, 147, GROUND - 14, 7, 14, K['ink'])
    return img
def build_factory():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['st0']
    for x_ in range(0, AW, 54):
        img[:, x_:x_ + 8] = K['deep']; img[:, x_ + 1:x_ + 2] = K['purp']
    for x_ in range(14, AW, 54):
        rect(img, x_, 96, 30, 40, K['ink']); rect(img, x_ + 2, 98, 26, 36, K['b2']); rect(img, x_ + 2, 98, 26, 8, K['b3'])
    rect(img, 0, 76, AW, 6, K['deep'])   # trilho da ponte rolante
    floor(img, GROUND, 'st0', 'deep', 'ink')
    stripe = (yy >= GROUND + 2) & (yy < GROUND + 8) & (((xx + yy) // 5) % 2 == 0)
    img[stripe] = K['f2']; img[(yy >= GROUND + 2) & (yy < GROUND + 8) & ~stripe] = K['ink']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 40 == 0)] = K['b0']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    rect(img, 90, 146, 82, 56, K['ink']); rect(img, 92, 148, 78, 52, K['b0']); rect(img, 124, 202, 14, 10, K['ink'])
    return img
BG = dict(hook=build_ruins(), joke=build_ruins(), heart=build_surgery(), ox=build_corral(), bone=build_xray(), mine=build_mine(),
          cliff=build_cliff(), factory=build_factory(), lab=build_lab(), steps=build_ruins(True), verdict=build_ruins(True))
BLOCKS = [(48, 254), (98, 236), (148, 218), (196, 200)]   # x centro, topo

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('hook', 'joke'):
        for k in range(50):   # brasas subindo
            x = (rng.uniform(0, AW) + math.sin(t * 1.5 + k) * 6) % AW; y = (rng.uniform(0, 300) - t * rng.uniform(15, 40)) % 300 + 40
            rect(img, x, y, 1 + (k % 2), 1 + (k % 2), K['f1'] if k % 3 else K['f2'])
        for k in range(6):   # fumaça
            x = (k * 53 + t * 6) % (AW + 40) - 20; y = 150 + (k % 3) * 18
            disc(img, x, y, 10 + k % 3 * 4, K['purp'])
    elif place in ('steps', 'verdict'):
        for i in range(30):
            if int(t * 4 + i * 3) % 9 == 0: img[int(rng.uniform(0, 120)), int(rng.uniform(0, AW))] = K['white']
        for k in range(30):
            x = (rng.uniform(0, AW) + t * rng.uniform(5, 15)) % AW; y = rng.uniform(150, GROUND)
            img[int(y), int(x)] = K['b2']
    elif place == 'ox':
        for k in range(4):   # nuvens
            x = (k * 80 + t * 8) % (AW + 60) - 30; rect(img, x, 80 + k * 14, 34, 6, K['b4']); rect(img, x + 6, 76 + k * 14, 20, 4, K['b4'])
        for k in range(20):
            x = (rng.uniform(0, AW) + t * rng.uniform(20, 40)) % AW; rect(img, x, rng.uniform(GROUND - 6, GROUND + 4), 2, 1, K['sk1'])
    elif place == 'cliff':
        for k in range(16):   # brilho do mar
            x = (rng.uniform(0, AW) + t * 10 * (1 + k % 3)) % AW; y = rng.uniform(234, 258)
            if int(t * 3 + k) % 4: rect(img, x, y, 4, 1, K['b3'])
    elif place in ('heart', 'lab', 'factory', 'bone'):
        for k in range(14):   # poeira na luz
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(80, GROUND) + t * 4) % (GROUND - 80) + 80
            img[int(y), int(x)] = K['st2'] if place != 'lab' else K['b3']
    elif place == 'mine':
        for k in range(10):   # gotas
            ph = (t * 0.8 + k * 0.37) % 1
            rect(img, 30 + k * 23, 128 + ph * 120, 1, 2, K['b2'])

# ---------------- títulos (faixa de cima, y 82..142) ----------------
def title(img, main, col, sub=None):
    X0, X1 = 30, 225; y = 70
    if ep.tw(main, 3) <= X1 - X0 - 4: ls, sc = [main], 3
    else: ls, sc = wrap(main, 2, X1 - X0 - 4), 2
    for l in ls:
        ep.text(img, l, (X0 + X1 - tw(l, sc)) // 2, y, col, sc); y += 7 * sc + 4
    if sub:
        for l in wrap(sub, 2, X1 - X0 - 4):
            ep.text(img, l, (X0 + X1 - tw(l, 2)) // 2, y + 1, K['f2'], 2); y += 18
    assert y <= 134, (main, y)

# ---------------- quadro ----------------
def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c
    return None
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = BG[place].copy()
    dx = int(round(2 * math.sin(t * 0.4)))   # câmera viva
    img = np.roll(img, dx, 1)
    ambient(img, place, t)
    occ = []; shake = 0
    wmood = 'ok'
    # ======== cenas ========
    if place == 'hook':
        if True:
            if t < 0.5: sp = poses.KEY['ACOMODAÇÃO']; sq = 0.9 if t < 0.1 else 1.0
            elif t < 0.95: sp = mixp(poses.KEY['ACOMODAÇÃO'], IDLE, ease((t - 0.5) / 0.45)); sq = 1.0
            else: sp = breathe(IDLE, t); sq = 1.0
            if t < 0.2:
                for j in range(7): rect(img, 140 + j * 8, 150 - j * 3, 1, 40 - j * 3, K['f2'])
            sp = dict(sp); sp['head'] = (0.05, 0.3, 0.0) if t > 5.8 else sp['head']
            # cratera
            for k in range(3): rect(img, 120 - k * 6, GROUND + 1 + k * 2, 90 + k * 12, 2, K['ink'] if k == 0 else K['br0'])
            inf, bb = put(img, rigsm.armored, sp, 165, flip=True, sq=sq)
            if t < 0.55:
                shake = int(3 * (1 - t / 0.55) * (1 if int(t * 30) % 2 else -1))
                rng = np.random.default_rng(int(t * 30))
                for j in range(40):
                    a = rng.uniform(math.pi, 2 * math.pi); r = (t + 0.08) * 160 * rng.uniform(0.3, 1)
                    rect(img, 165 + math.cos(a) * r * 1.4, GROUND + math.sin(a) * r * 0.6, 2, 2, K['br2'] if j % 2 else K['sk1'])
            if 3.4 <= t < 5.8 and inf:   # raio-x: órgãos que humano não tem
                cx, cy = inf['chest']
                k = cl((t - 3.4) / 0.3)
                rect(img, cx - 16, cy - 14, 32, int(30 * k), K['b0'])
                if k >= 1:
                    heart_icon(img, cx - 6, cy - 6, 4, K['f0'] if int(t * 5) % 2 else K['f1'])
                    heart_icon(img, cx + 6, cy - 6, 4, acc if int(t * 5 + 1) % 2 else K['f1'])
                    for j in range(3): rect(img, cx - 12 + j * 9, cy + 6, 6, 6, K['b4'])
            occ.append(bb)
        rec = 'lookup' if t > 0.6 else 'recoil'
        p = pose_for('recoil', t, t) if t < 1.2 else pose_for('lookup', t, t)
        rinf, rbb = put(img, rigsm.recruit, p, 62); occ.append(rbb)
        wmood = 'wow' if t < 2.0 or t > 5.8 else 'ok'
    elif place == 'heart':
        act = 'idle' if u < 10.6 else ('flex' if u < 12.4 else 'shrug')
        if 7.0 <= u < 10.6: act = 'idle'
        p = pose_for(act, u - 10.6 if act == 'flex' else u - 12.4, t)
        rinf, rbb = put(img, rigsm.recruit, p, 60); occ.append(rbb)
        box = (110, 148, 222, 252)
        if u >= 1.2:
            ep.holo_panel(img, t, ease((u - 1.2) / 0.3), box=box, src=(rinf['chest'][0] + 6, rinf['chest'][1]))
            if u > 1.5:
                cx, cy = 166, 200
                # tronco em holograma com 2 corações em ritmos diferentes
                rect(img, cx - 22, cy - 34, 44, 64, K['b1']); rect(img, cx - 30, cy - 34, 8, 30, K['b1']); rect(img, cx + 22, cy - 34, 8, 30, K['b1'])
                disc(img, cx, cy - 44, 9, K['b1'])
                b1 = 5 + (1.5 if (t % 0.8) < 0.15 else 0); b2 = 4 + (1.5 if ((t + 0.3) % 0.55) < 0.12 else 0)
                heart_icon(img, cx - 6, cy - 12, b1, K['f0'], K['ink'])
                heart_icon(img, cx + 9, cy - 8, b2, acc, K['ink'])
                # monitor de batimento
                for k in range(2):
                    yb = cy + 14 + k * 8
                    for xk in range(cx - 20, cx + 20):
                        ph = ((xk - cx) * 0.25 + t * (7 if k == 0 else 11)) % 6
                        yo = -5 if 2 < ph < 2.6 else (3 if 2.6 < ph < 3 else 0)
                        img[int(yb + yo), xk] = K['b4'] if k == 0 else acc
            occ.append(box)
        if u >= 7.0:   # soro: remédio pra vida toda
            sx = 96
            rect(img, sx, 170, 2, GROUND - 170, K['st1']); rect(img, sx - 8, 170, 18, 2, K['st1'])
            rect(img, sx - 9, 172, 9, 14, K['st2']); rect(img, sx - 8, 178, 7, 7, acc)
            line(img, sx - 5, 186, rinf['wrR'][0], rinf['wrR'][1], K['st2'])
            ph = (t * 2) % 1; rect(img, sx - 5, 188 + ph * 12, 1, 2, acc)
        if act == 'flex' and 0.6 < (u - 10.6) < 1.6:
            wmood = 'squint'
            draw_text(img, '0', rinf['wrR'][0] + 10, rinf['wrR'][1] - 22, acc, 2)
    elif place == 'ox':
        m = 0.0 if u < 4.5 else ease((u - 4.5) / 0.6)
        sq = 1.0
        ox(img, 172, GROUND, m, t)
        occ.append((120, 196, 214, GROUND))
        if u < 4.5 + 0.4:
            op = cl((u - 4.5) / 0.4)
            padlock(img, 180, 222 - op * 10, acc, op)
            if op > 0:
                rng = np.random.default_rng(int(t * 30))
                for j in range(16):
                    a = rng.uniform(0, 2 * math.pi); r = op * 30 * rng.uniform(0.3, 1)
                    rect(img, 180 + math.cos(a) * r, 216 + math.sin(a) * r, 2, 2, K['f2'])
        act = 'idle' if u < 8.3 else 'pull'
        p = pose_for(act, u, t)
        rinf, rbb = put(img, rigsm.recruit, p, 62); occ.append(rbb)
        if u >= 8.3:
            wx, wy = rinf['wrL']
            sh = int(2 * math.sin(t * 40))
            padlock(img, wx + sh, wy + 2, acc)
            if u > 11.8:   # remédio em teste
                vx, vy = 104, 214
                rect(img, vx - 1, vy - 1, 10, 18, K['ink']); rect(img, vx, vy, 8, 16, K['st2']); rect(img, vx, vy + 6, 8, 10, acc)
                qmark(img, vx + 12, vy - 4, K['white'])
        wmood = 'wow' if 4.5 < u < 6.0 else 'ok'
    elif place == 'bone':
        box = (106, 142, 226, 250)
        rect(img, box[0], box[1], box[2] - box[0], box[3] - box[1], K['b0'])
        rect(img, box[0], box[1], box[2] - box[0], 2, K['b4']); rect(img, box[0], box[3] - 2, box[2] - box[0], 2, K['b4'])
        occ.append(box)
        act = 'idle'
        if u < 6.2:   # dois ossos + martelo quicando no denso
            for (bx, w, c) in ((132, 3, K['st1']), (194, 6, K['white'])):
                rect(img, bx - w, 162, 2 * w, 70, c); disc(img, bx - w, 160, w + 2, c); disc(img, bx + w, 160, w + 2, c); disc(img, bx - w, 234, w + 2, c); disc(img, bx + w, 234, w + 2, c)
            ph = (t % 1.0)
            ang = -1.2 + 1.2 * ease(min(ph / 0.35, 1)) - (0.5 * math.sin((ph - 0.35) / 0.3 * math.pi) if 0.35 < ph < 0.65 else 0)
            hx0, hy0 = 214, 236
            hxe, hye = hx0 - math.cos(ang) * 0 - 30 * math.sin(-ang + 0.0), hy0 - 30 * math.cos(ang)
            hxe, hye = hx0 + 34 * math.sin(ang), hy0 - 34 * math.cos(ang) * 0.9
            line(img, hx0, hy0, hxe, hye, K['br1'], 2)
            rect(img, hxe - 7, hye - 4, 12, 8, K['ink']); rect(img, hxe - 6, hye - 3, 10, 6, K['st1'])
            if 0.33 < ph < 0.45:
                for j in range(6): rect(img, 200 + j * 4, 196 - (j % 2) * 6, 2, 2, K['f2'])
                wmood = 'wow'
        elif u < 12.1:   # coluna + barra de 13%
            for k in range(7):
                rect(img, 136, 152 + k * 13, 22, 10, K['st2'] if k % 2 else K['st1']); rect(img, 132, 155 + k * 13, 30, 4, K['st1'])
            g = ease((u - 6.4) / 1.2) * 0.13
            rect(img, 184, 240 - 70, 22, 70, K['b1'])
            rect(img, 184, 240 - int(70 * 0.5), 22, 1, K['b3'])
            hb = int(70 * (0.5 + g * 2.0))
            rect(img, 186, 240 - hb, 18, hb - int(70 * 0.5), acc)
        else:
            act = 'recoil'
            hp_ = cl((u - 12.1) / 0.25)
        p = pose_for('recoil', u - 12.3, t) if act == 'recoil' else pose_for('idle', u, t)
        rinf, rbb = put(img, rigsm.recruit, p, 62); occ.append(rbb)
        if act == 'recoil':
            hx0, hy0 = 110, 232; ang = lerp(-1.0, 0.2, cl((u - 12.1) / 0.2))
            hxe, hye = hx0 - 30 * math.sin(ang + 0.6), hy0 - 30 * math.cos(ang)
            line(img, hx0, hy0, hxe, hye, K['br1'], 2)
            rect(img, hxe - 7, hye - 4, 12, 8, K['ink']); rect(img, hxe - 6, hye - 3, 10, 6, K['st1'])
            wmood = 'wow'
    elif place == 'mine':
        mx, my = 178, GROUND
        gaze = u >= 1.2
        if gaze:   # cone de visão infravermelha (só o rato vê)
            for k in range(60):
                yk = my - 8 - k * 0.0
            cone = (xx < mx - 10) & (xx > mx - 120) & (np.abs(yy - (my - 8)) < (mx - 10 - xx) * 0.55)
            img[cone & ((xx + yy + int(t * 12)) % 3 == 0)] = acc
            # símbolo escondido na parede
            sx, sy = 112, 214
            if (t % 1.0) < 0.85:
                line(img, sx - 10, sy + 8, sx, sy - 10, acc, 2); line(img, sx, sy - 10, sx + 10, sy + 8, acc, 2); line(img, sx - 10, sy + 8, sx + 10, sy + 8, acc, 2)
        mouse(img, mx, my, t, acc if gaze else K['white'])
        occ.append((mx - 16, my - 12, mx + 16, my))
        if u < 6.7:
            x = 40 + (u % 6.7) * 6; act = 'blind'
            if 3.8 < u < 5.0: act = 'recoil'
            p = pose_for(act, u - 3.8 if act == 'recoil' else u, t)
            rinf, rbb = put(img, rigsm.recruit, p, x); occ.append(rbb)
            if act == 'recoil': wmood = 'wow'
        else:
            rinf, rbb = put(img, rigsm.recruit, pose_for('look', u, t), 70); occ.append(rbb)
            # partículas saindo do olho do rato pra lugar nenhum
            for j in range(10):
                ph = ((u - 6.7) * 0.5 + j / 10) % 1
                px_, py_ = mx - 11 + ph * 30 * math.cos(j), my - 5 - ph * 50 - j
                rect(img, px_, py_, 2, 2, acc)
            qmark(img, mx + 14, my - 60, K['white']); qmark(img, mx - 34, my - 70, K['white'])
            wmood = 'squint'
    elif place == 'cliff':
        if u < 4.2:
            bx = lerp(-30, 300, u / 4.2); by = 170 + 8 * math.sin(u * 2)
            eye_on = int(t * 2) % 2 == 0
            bird(img, bx, by, t, eye_on)
            brain(img, bx, by - 22, True, int(t * 2) % 2 == 1, acc)
            occ.append((bx - 24, by - 30, bx + 24, by + 8))
        if u < 4.2:
            rinf, rbb = put(img, rigsm.recruit, pose_for('lookup', u, t), 70); occ.append(rbb)
        else:   # dorme deitado do lado da barraca, meio cérebro de guarda
            p = dict(IDLE, blink=True, armL=(0.1, 0.1, 0.2), armR=(0.1, 0.1, 0.2))
            inf, bb = put(img, rigsm.recruit, p, 92, rot=1, shadow=False); occ.append(bb)
            hx_, hy_ = bb[0] + 4, bb[1] + 2
            on = (t % 1.2) < 0.9
            brain(img, hx_ + 6, hy_ - 14, False, on, acc)
            for j in range(3): draw_text(img, 'Z', hx_ - 14 - j * 8, hy_ - 22 - j * 9 - (t * 6 % 6), K['st2'], 1 + (j > 0))
            if u > 9.2:
                stamp_x(img, hx_ - 4, hy_ - 26, hx_ + 18, hy_ - 4, acc); wmood = 'squint'
    elif place == 'factory':
        sx = 150
        # suporte
        rect(img, sx - 30, 118, 60, 4, K['deep']); rect(img, sx - 2, 82, 4, 36, K['deep'])
        dark = u >= 7.75
        if u < 1.25:
            sp = dict(IDLE, off=True); x = sx
        elif u < 2.2:
            sp = breathe(IDLE, t); x = sx
        elif u < 6.6:
            sp = pose_for('walk', u - 2.2, t); x = sx - (u - 2.2) * 5
        elif u < 7.75:
            sp = breathe(IDLE, t); x = sx - 22
        else:
            sp = mixp(IDLE, poses.KEY['ACOMODAÇÃO'], ease((u - 7.75) / 0.5)); sp['off'] = True; x = sx - 22
        sinf, sbb = put(img, rigsm.armored, sp, x, flip=True); occ.append(sbb)
        if 2.2 <= u < 6.6 and int((u - 2.2) * 2.5) % 2 == 0 and (u * 30) % 12 < 2: shake = 1
        if 1.25 <= u < 1.6:   # liga: vapor
            for j in range(8): disc(img, x + 30 + j * 3, sbb[1] + 30 - j * 4, 3 + j % 2, K['st2'])
        if dark:
            img = (img.astype(np.uint16) * 90 >> 8).astype(np.uint8)
            if int(t * 4) % 2 == 0: battery(img, x - 10, sbb[1] - 18, 0.05, K['f0'])
            wmood = 'squint'
    elif place == 'lab':
        rinf, rbb = put(img, rigsm.recruit, pose_for('strain' if u >= 7.75 else 'idle', u, t), 56); occ.append(rbb)
        hx_, hy_ = rinf['head']
        line(img, hx_ + 2, hy_ - 6, 100, 130, K['ink'], 2); line(img, 100, 130, 104, 150, K['ink'], 2)
        rect(img, hx_ - 2, hy_ - 8, 5, 3, K['st2'])
        # cursor na tela
        cx = 130 + 24 * math.sin(t * 1.3); cy = 172 + 14 * math.sin(t * 0.9)
        if u >= 7.75: cx += 3 * math.sin(t * 40)
        for k in range(6): rect(img, cx, cy + k, 1 + k // 2, 1, K['white'])
        occ.append((90, 146, 172, 212))
        sinf, sbb = put(img, rigsm.armored, dict(IDLE, off=True), 196, flip=True); occ.append(sbb)
        if 3.65 <= u < 7.75:   # 26 pessoas
            for k in range(26):
                px_, py_ = 96 + (k % 13) * 6, 220 + (k // 13) * 10
                rect(img, px_, py_, 3, 3, acc); rect(img, px_, py_ + 3, 3, 4, acc)
        if u >= 7.75:
            qmark(img, sbb[0] + 50, sbb[1] - 18, K['white']); wmood = 'squint'
    elif place == 'steps':
        n_on = sum(1 for a in (92.0, 94.9, 96.9, 99.9) if t >= a)
        fallen = t >= 101.3
        for i, (bx, top) in enumerate(BLOCKS):
            if i == 3 and fallen:
                k = cl((t - 101.3) / 0.5)
                for j in range(6):
                    rect(img, bx - 18 + j * 6, top + k * (GROUND - top) + (j % 3) * 4 * k, 6, 6, K['st1'])
                continue
            rect(img, bx - 19, top - 1, 38, GROUND - top + 1, K['ink']); rect(img, bx - 18, top, 36, GROUND - top, K['st0'])
            rect(img, bx - 18, top, 36, 3, K['st2'])
            col = acc if i < n_on else K['deep']
            cx_, cy_ = bx, top + 16
            if i == 0: heart_icon(img, cx_, cy_ - 3, 4, col)
            elif i == 1: rect(img, cx_ - 2, cy_ - 7, 4, 14, col); disc(img, cx_ - 3, cy_ - 7, 3, col); disc(img, cx_ + 3, cy_ - 7, 3, col)
            elif i == 2: disc(img, cx_, cy_, 6, col); disc(img, cx_, cy_, 2, K['ink'])
            else: rect(img, cx_ - 6, cy_ - 7, 12, 13, col); rect(img, cx_ - 5, cy_ - 3, 10, 2, K['ink'])
        # recruta pula de bloco em bloco
        times = [92.0, 94.9, 96.9, 99.9]
        k = max(0, n_on - 1)
        x, gy = BLOCKS[k][0], BLOCKS[k][1]
        pose = breathe(IDLE, t)
        if n_on and t - times[k] < 0.45 and k > 0:
            v = (t - times[k]) / 0.45
            x = lerp(BLOCKS[k - 1][0], BLOCKS[k][0], v); gy = lerp(BLOCKS[k - 1][1], BLOCKS[k][1], v) - 14 * math.sin(v * math.pi)
            pose = pose_for('hop', 0, t)
        if n_on == 0: x, gy = 20, GROUND
        if fallen:
            v = cl((t - 101.3) / 0.5)
            x = lerp(BLOCKS[3][0], BLOCKS[2][0], v); gy = lerp(BLOCKS[3][1], BLOCKS[2][1], ease(v)) + (10 * math.sin(v * math.pi))
            pose = pose_for('recoil', 0.3, t) if v < 1 else pose_for('shrug', t - 101.8, t)
            wmood = 'wow' if v < 1 else 'squint'
        rinf, rbb = put(img, rigsm.recruit, pose, x, ground=int(gy)); occ.append(rbb)
        occ.append((26, 196, 222, GROUND))
    elif place == 'verdict':
        rinf, rbb = put(img, rigsm.recruit, pose_for('shrug' if t > 109.0 else 'look', u, t), 52); occ.append(rbb)
    elif place == 'joke':
        sx = 120
        if u < 1.7: sp = breathe(IDLE, t); x = sx
        elif u < 2.8: sp = pose_for('walk', u - 1.7, t); x = sx - (u - 1.7) * 8
        else: sp = None; x = sx - 9
        if sp is not None:
            inf, bb = put(img, rigsm.armored, sp, x, flip=True); occ.append(bb)
        else:
            k = cl((u - 2.8) / 0.25)
            pp = dict(IDLE, off=True)
            if k < 1: inf, bb = put(img, rigsm.armored, mixp(pp, dict(pp, pel=(0.6, 0, 0), chest=(0.6, 0, 0)), k), x, flip=True)
            else: inf, bb = put(img, rigsm.armored, pp, x - 10, flip=True, rot=1)
            occ.append(bb)
            if 0.25 < u - 2.8 < 0.6:
                shake = 3 if int(t * 30) % 2 else -3
                rng = np.random.default_rng(int(t * 30))
                for j in range(30): rect(img, rng.uniform(40, 200), GROUND - rng.uniform(0, 30), 2, 2, K['br2'] if j % 2 else K['sk1'])
            if u - 2.8 > 0.6: battery(img, x + 20, 214, 0.04, K['f0'] if int(t * 4) % 2 else K['deep'])
            wmood = 'wow'
        rp = pose_for('look', u, t) if u < 2.8 else pose_for('shrug', u - 3.0, t)
        rinf, rbb = put(img, rigsm.recruit, rp, 214, flip=True); occ.append(rbb)
    # ======== Watt ========
    if t >= 1.6:
        if place == 'verdict':
            tt = t
            needle = (0.2 + 0.75 * ease((tt - 104.0) / 4.5) + 0.04 * math.sin(tt * 40)) if tt < 108.86 else 0.97
            if 108.3 <= tt < 108.86: needle = 0.93
            box = ep.watt(img, 122, 160, t, 'squint' if t >= 108.86 else 'ok', s=2, needle=needle)
            if 108.86 <= t < 109.1: shake = 2 if int(t * 30) % 2 else -2
        else:
            box = ep.watt(img, 30, 146, t, wmood, 1, 0.3 + 0.2 * math.sin(t))
        occ.append(box)
    # ======== texto ========
    sealt = [a for a in SEALS if a <= t < a + 1.2]
    if sealt:
        st_ = SEALS[sealt[0]]; w = tw(st_, 2) + 12; x = (30 + 225 - w) // 2; y = 96
        rect(img, x - 1, y - 1, w + 2, 22, K['ink']); rect(img, x, y, w, 20, acc)
        draw_text(img, st_, x + 6, y + 3, K['ink'], 2); ep.BOXES.append((x - 1, y - 1, x + w + 1, y + 21, st_))
    else:
        lb = label_at(t)
        if lb:
            m, s, c = lb
            title(img, m, acc if c == 'acc' else K['white'], s)
    subtitles(img, t, acc)
    draw_text(img, '@realidadepixel', 31, 69, K['f2'], 1)
    if shake: img = np.roll(img, shake, 0)
    img = ep.quantize(img, ACCS[ch])
    if check is not None: check.append(dict(t=t, boxes=list(ep.BOXES), occ=[o for o in occ if o]))
    return img

def upscale(img): return np.repeat(np.repeat(img, 4, 0), 4, 1)

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    if '--frames' in sys.argv:
        os.makedirs(os.path.join(here, 'stills'), exist_ok=True)
        for ts in sys.argv[sys.argv.index('--frames') + 1].split(','):
            Image.fromarray(upscale(frame(float(ts)))).save(os.path.join(here, 'stills', f'f{float(ts):06.2f}.png'))
        sys.exit()
    a = float(sys.argv[1]) if len(sys.argv) > 2 else 0.0; b = float(sys.argv[2]) if len(sys.argv) > 2 else DURATION
    tag = sys.argv[3] if len(sys.argv) > 3 else 'video'
    out = os.path.join(here, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M', '-maxrate', '12M', '-bufsize', '12M',
                          '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(frame(f / 30, chk).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(here, f'{tag}.pkl'), 'wb'))
    print('ok', p.returncode)
