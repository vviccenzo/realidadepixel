"""Arte do primeiro vídeo do fungo: formiga, raio-x da formiga, jaqueta e máscara de filtro do explorador."""
from comum import *
import comum as C, aliens, rig
from rig import V, sd_box, sd_ell, sd_capsule
C.cores(dict(g0='#12261e', g1='#2c5c3c', g2='#4a9a4e', g3='#9fd86b', cream='#f0e0b0'))
aliens._m('jaq', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])
aliens._m('mochila', ['#12261e', '#1f4630', '#3f7a3e', '#8e98a8'])
aliens._m('filtro', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('sombra', ['#160c1c', '#160c1c', '#2e1e36', '#2e1e36'])
aliens._m('cobertor', ['#2e1e36', '#4e3046', '#6e5a7e', '#a77be8'])

def _jaqueta(P, rosto):
    out, J_ = remo(P)
    out = [({'preto2': 'jaq'}.get(m, m), f) for m, f in out]
    Rch, ch, hc, Rh, nk = J_['Rch'], J_['chest'], J_['head'], J_['Rhd'], J_['neck']
    out += [('mochila', lambda p, c=ch + Rch @ V(0, 1.0, -9.5): sd_box(p, c, (9.0, 10.0, 4.0), 2.5, Rch)),            # mochila nas costas
            ('mochila', lambda p, c=ch + Rch @ V(-6.5, 5.0, 4.2): sd_box(p, c, (1.2, 5.0, 3.6), 0.5, Rch)),            # alças
            ('mochila', lambda p, c=ch + Rch @ V(6.5, 5.0, 4.2): sd_box(p, c, (1.2, 5.0, 3.6), 0.5, Rch))]
    if rosto:   # máscara puxada pro rosto: cobre boca e nariz, com dois filtros redondos
        out += [('filtro', lambda p, c=hc + Rh @ V(0, -3.2, 5.6): sd_ell(p, c, V(5.2, 3.6, 2.6), Rh)),
                ('filtro', lambda p, c=hc + Rh @ V(-4.2, -4.0, 6.2): sd_ell(p, c, V(2.0, 2.0, 1.4), Rh)),
                ('filtro', lambda p, c=hc + Rh @ V(4.2, -4.0, 6.2): sd_ell(p, c, V(2.0, 2.0, 1.4), Rh))]
    else:       # máscara pendurada no pescoço
        out += [('filtro', lambda p, c=nk + Rch @ V(0, -2.0, 6.2): sd_ell(p, c, V(4.8, 2.6, 2.2), Rch)),
                ('filtro', lambda p, c=nk + Rch @ V(-3.8, -2.6, 7.4): sd_ell(p, c, V(1.6, 1.6, 1.2), Rch)),
                ('filtro', lambda p, c=nk + Rch @ V(3.8, -2.6, 7.4): sd_ell(p, c, V(1.6, 1.6, 1.2), Rch))]
    return out, J_
def explorador(P): return _jaqueta(P, False)
def explorador_mask(P): return _jaqueta(P, True)
def infectado(P):   # silhueta escura da ficção (vira sombra)
    out, J_ = remo(P)
    return [('sombra', f) for m, f in out], J_
def ant(img, x, y, s, ang, t, walk=True, inf=0.0, dead=False, stalk=0.0, bite=0.0, col=None):
    """formiga carpinteira de lado; (x, y) = tórax; ang = direção da cabeça; inf = manchas creme; stalk = talo saindo da nuca"""
    ca, sa = math.cos(ang), math.sin(ang); nx_, ny_ = -sa, ca   # n aponta pra 'baixo' da formiga
    def at(a, b): return (x + ca * a * s + nx_ * b * s, y + sa * a * s + ny_ * b * s)
    c0, c1 = (K['ink'], K['br1']) if col is None else col
    ph = (t * 10) % 2 if (walk and not dead) else 0
    for i, a in enumerate((-0.35, 0.0, 0.35)):   # pernas
        sw = 0.35 * math.sin(ph * math.pi + i * 2.1) if walk and not dead else 0
        kx, ky = at(a + sw * 0.5, 0.65)
        fx, fy = at(a + sw + (-0.25 if dead else 0.2) * (i - 1), 1.35 if not dead else 0.9)
        px_, py_ = at(a, 0.1)
        line(img, px_, py_, kx, ky - s * 0.2, c0, max(1, int(s * 0.12))); line(img, kx, ky - s * 0.2, fx, fy, c0, max(1, int(s * 0.1)))
    gx, gy = at(-1.15, 0.1); disc(img, gx, gy, s * 0.62, c0); disc(img, gx, gy, s * 0.55, c1)   # gáster
    disc(img, gx - ca * s * 0.15 - nx_ * s * 0.2, gy - sa * s * 0.15 - ny_ * s * 0.2, s * 0.2, K['br2'] if col is None else c1)
    tx, ty = at(0, 0); disc(img, tx, ty, s * 0.36, c0); disc(img, tx, ty, s * 0.3, c1)   # tórax
    hx_, hy_ = at(0.78, -0.05); disc(img, hx_, hy_, s * 0.46, c0); disc(img, hx_, hy_, s * 0.4, c1)   # cabeça
    ex, ey = at(0.92, -0.2); rect(img, ex - 1, ey - 1, 2, 2, K['white'] if not dead else K['ink'])
    for d in (0, 1):   # antenas
        bx, by = at(1.0, -0.38); ax_, ay_ = at(1.35 + 0.1 * d, -0.95 + 0.12 * math.sin(t * 6 + d) * (0 if dead else 1))
        line(img, bx, by, ax_, ay_, c0, 1)
    mo = 0.22 * (1 - bite)   # mandíbulas (bite = 1 trava fechada)
    m1x, m1y = at(1.22, 0.15 - mo); m2x, m2y = at(1.22, 0.15 + mo)
    bx, by = at(1.05, 0.12)
    line(img, bx, by, m1x, m1y, c0, max(1, int(s * 0.12))); line(img, bx, by, m2x, m2y, c0, max(1, int(s * 0.12)))
    if inf > 0:   # manchas creme nas juntas
        for (a, b) in ((-0.5, 0.25), (0.35, 0.25), (-1.4, -0.3), (0.55, -0.35)):
            if inf > 0.3 + a * 0.1:
                mx, my = at(a, b); rect(img, mx - 1, my - 1, max(2, int(s * 0.18)), max(2, int(s * 0.18)), K['cream'])
    if stalk > 0:   # talo creme da nuca com bolinha na ponta, com mola
        k = stalk; L_ = s * 2.4 * k * (1 + 0.15 * math.sin(k * 14) * (1 - k))
        bx, by = at(0.6, -0.4)
        dx, dy = -ca * 0.25 - nx_ * 1.0, -sa * 0.25 - ny_ * 1.0
        n_ = math.hypot(dx, dy); dx, dy = dx / n_, dy / n_
        ex_, ey_ = bx + dx * L_, by + dy * L_
        line(img, bx, by, ex_, ey_, K['ink'], max(3, int(s * 0.22))); line(img, bx, by, ex_, ey_, K['cream'], max(1, int(s * 0.13)))
        if k > 0.6: disc(img, ex_, ey_, s * 0.22 * (k - 0.6) / 0.4 + 1, K['cream'], K['ink'])
    xs_ = [gx, hx_, x]; ys_ = [gy, hy_, y]
    return (int(min(xs_) - s * 1.3), int(min(ys_) - s * 1.4 - (s * 2.6 if stalk else 0)), int(max(xs_) + s * 1.5), int(min(max(ys_) + s * 1.5, GROUND + 4)))

def xray_ant(img, cx, cy, s, t, k, acc):
    """formiga por dentro: cérebro intacto (claro), músculos tomados (verde)"""
    ant(img, cx, cy, s, 0, t, walk=False, col=(K['b4'], K['b0']))
    hx_, hy_ = cx + 0.78 * s, cy - 0.05 * s
    disc(img, hx_, hy_, s * 0.16, K['white'])   # cérebro
    rng = np.random.default_rng(4)
    for f in range(int(40 * k)):   # fios verdes nos músculos (tórax, pernas, cabeça em volta do cérebro)
        a = rng.uniform(0, math.tau); d = rng.uniform(0.05, 0.3)
        px_, py_ = cx + math.cos(a) * d * s, cy + math.sin(a) * d * s
        rect(img, px_, py_, 2, 1, K['g3'])
    for f in range(int(16 * k)):
        a = rng.uniform(0, math.tau); d = rng.uniform(0.22, 0.38)
        rect(img, hx_ + math.cos(a) * d * s, hy_ + math.sin(a) * d * s, 1, 1, K['g3'])
    return (int(cx - 1.9 * s), int(cy - 1.4 * s), int(cx + 1.8 * s), int(cy + 1.5 * s))

