"""O equipamento de voo com ganchos, desenhado peça por peça (objeto principal do episódio)."""
from roda import *
import rico as R_
def gancho_(img, x, y, s=1., a=0., aberto=1.):
    """ponta do gancho, virada para a direita: haste com rosca, garras, ponta facetada"""
    c, q = math.cos(a), math.sin(a); M = lambda L: [(x + (p * c - r * q) * s, y + (p * q + r * c) * s) for p, r in L]
    P2(img, M([(-44, -5), (-12, -5), (-12, 5), (-44, 5)]), 'aco'); [P2(img, M([(-40 + k * 6, -6), (-37 + k * 6, -6), (-38 + k * 6, 6), (-41 + k * 6, 6)]), 'aco0') for k in range(4)]
    for g in (-1, 1): P2(img, M([(-8, 5 * g), (-16 - 6 * aberto, (9 + 13 * aberto) * g), (-28 - 4 * aberto, (7 + 17 * aberto) * g), (-20, 7 * g)]), 'aco2'); P2(img, M([(-14, 4 * g), (-8, 8 * g), (-3, 4 * g)]), 'ouro')
    P2(img, M([(-14, -8), (4, -7), (20, 0), (4, 7), (-14, 8)]), 'aco'); P2(img, M([(-14, -8), (4, -7), (20, 0), (-14, -1)]), 'aco2'); disc(img, *M([(-9, 0)])[0], max(1.5, 3 * s), K['ouro'], K['ink']); return (x - 46 * s, y - 26 * s, x + 21 * s, y + 26 * s)
def carretel(img, cx, cy, r, a):
    """tambor com o cabo enrolado e ventoinha girando"""
    disc(img, cx, cy, r + 3, K['aco0'], K['ink']); [ep.disc(img, cx, cy, r - k * 2, tons(k_('aco2'))[(3, 1)[k % 2]]) for k in range(3)]; ep.disc(img, cx, cy, r - 6, K['ink']); [P2(img, [(cx + 3 * math.cos(b), cy + 3 * math.sin(b)), (cx + (r - 7) * math.cos(b - .32), cy + (r - 7) * math.sin(b - .32)), (cx + (r - 7) * math.cos(b + .2), cy + (r - 7) * math.sin(b + .2))], 'aco') for b in (a + k * 1.0472 for k in range(6))]; disc(img, cx, cy, 4, K['ouro'], K['ink']); [ep.disc(img, cx + (r + 1) * math.cos(k * .785), cy + (r + 1) * math.sin(k * .785), 1.2, K['ink']) for k in range(8)]
def conjunto(img, x, y, t, giro=0., gas=0., laminas=0.):
    """vista de lado do equipamento (~190 px): bainha com lâminas, tambor de gás, carretel, lançador e gatilho; x, y = canto de baixo à esquerda"""
    f = K['ink']; bloco(img, x + 6, y - 40, 128, 34, 'aco'); rect(img, x + 10, y - 23, 120, 1, f); [ (rect(img, x + 14 + k * 20, y - 37, 14, 11, f), rect(img, x + 15 + k * 20, y - 36, 12, 9, tons(k_('aco0'))[1]), rect(img, x + 16 + k * 20, y - 36, 2, 9, K['aco2'])) for k in range(6)]; [ep.disc(img, x + 11 + k * 24, y - 11, 1.3, f) for k in range(6)]
    for k in range(3): L = 20 + laminas * 26 - k * 5; bloco(img, x + 134, y - 37 + k * 10, L, 5, 'aco2'); [line(img, x + 138 + j * 8, y - 37 + k * 10, x + 135 + j * 8, y - 32 + k * 10, tons(k_('aco'))[0], 1) for j in range(int(L // 8))]; P2(img, [(x + 134 + L, y - 37 + k * 10), (x + 140 + L, y - 32 + k * 10), (x + 134 + L, y - 32 + k * 10)], 'aco2')
    yg = y - 54; elipse(img, x + 14, yg, 9, 12, 'aco'); bloco(img, x + 14, yg - 12, 104, 24, 'aco'); elipse(img, x + 118, yg, 9, 12, 'aco'); [bloco(img, x + k, yg - 14, 7, 28, 'cour') or bloco(img, x + k + 1, yg - 3, 5, 6, 'ouro') for k in (30, 92)]; bloco(img, x + 126, yg - 5, 12, 10, 'ouro'); bloco(img, x + 138, yg - 8, 5, 16, 'verm'); rect(img, x + 46, yg - 5, 38, 9, f); rect(img, x + 47, yg - 4, 36 * (1 - gas), 7, K['verde'] if gas < .7 else K['verm']); [rect(img, x + 55 + k * 9, yg - 5, 1, 4, f) for k in range(3)]
    if gas > 0 and gas < 1: [disc(img, x + 2 - 34 * ((t * 3 + j / 7) % 1), yg + ((j * 7) % 9 - 4) * (1 + (t * 3 + j / 7) % 1), 3 + 7 * ((t * 3 + j / 7) % 1), K['gasc']) for j in range(7)]
    line(img, x + 60, yg - 12, x + 52, yg - 28, f, 5); line(img, x + 60, yg - 12, x + 52, yg - 28, K['cour'], 3); carretel(img, x + 50, y - 84, 18, t * 9 * giro); bloco(img, x + 70, y - 98, 50, 18, 'cour'); [rect(img, x + 73, y - 96 + k * 5, 44, 1, tons(k_('cour'))[3]) for k in range(3)]; bloco(img, x + 116, y - 101, 26, 24, 'aco'); ep.disc(img, x + 142, y - 89, 7, f); [ep.disc(img, x + 121, y - 97 + k * 16, 1.4, f) for k in range(2)]
    trancado(img, x + 52, y - 102, x + 72, y - 90, 2); manometro(img, x + 92, y - 106, 9, 1 - gas); return (x - 4, y - 118, x + 180, y)
def empunhadura(img, x, y, t):
    """punho com gatilhos e meia lâmina"""
    P2(img, [(x, y), (x + 10, y - 34), (x + 24, y - 32), (x + 16, y + 3)], 'cour'); [line(img, x + 3 + k * 2, y - 6 - k * 8, x + 17 + k * 2, y - 4 - k * 8, K['ink'], 2) for k in range(4)]; bloco(img, x + 6, y - 44, 24, 12, 'aco'); [bloco(img, x + 24, y - 30 + k * 8, 8, 4, 'ouro') for k in range(2)]; P2(img, [(x + 30, y - 43), (x + 92, y - 60), (x + 98, y - 52), (x + 30, y - 34)], 'aco2'); [line(img, x + 40 + k * 10, y - 45 - k * 2.7, x + 37 + k * 10, y - 36 - k * 2.6, K['aco0'], 1) for k in range(6)]; return (x, y - 60, x + 98, y + 3)
