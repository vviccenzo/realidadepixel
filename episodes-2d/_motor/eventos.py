"""Efeitos sonoros em texto: cada linha = cena | palavra[#k][+dt] efeito [pan] [!]; separados por ';'. '*' = selo do capítulo."""
from novo import W, ST
def eventos(txt):
    out = [(.1, 'whoosh', 0)]
    for ln in txt.strip().splitlines():
        cena, itens = [q.strip() for q in ln.split('|', 1)]
        for it in [q for q in itens.split(';') if q.strip()]:
            p = it.split(); w = p[0]; big = '!' in p; pan = float(p[2]) if len(p) > 2 and p[2] != '!' else 0; dt = 0.
            if w == '*': t = ST[cena]
            elif w[0] == '=': t = float(w[1:])
            else:
                if '+' in w: w, d = w.split('+'); dt = float(d)
                k = 0
                if '#' in w: w, k = w.split('#')
                t = W(w, cena, int(k)) + dt
            out.append((t, p[1], pan, 'big') if big else (t, p[1], pan))
    return sorted(out, key=lambda e: e[0])
