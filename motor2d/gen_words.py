import json, re
SCENES = [
 ('hook', "Dá pra um monstro digital sair da tela e evoluir? O Remo, nosso cobaia, vai testar."),
 ('usina', "Primeiro: sair da tela. Um bicho de 1 kg feito do nada pede a energia do Brasil inteiro por 16 dias. E no humano? Só a tela esquenta."),
 ('dna', "O contrário já existe: arquivos guardados em DNA. 1 grama guarda 215 petabytes. Mas guardar... não é viver."),
 ('bacteria', "Agora, evoluir. Bactérias levaram 31 mil gerações, uns 15 anos, pra aprender a comer algo novo."),
 ('servidor', "No computador é mais rápido: programas que se copiam inventaram funções novas em 23 de 50 testes. E no humano? Muda a espécie... não você."),
 ('telhado', "O Remo tenta mesmo assim: estágio um... estágio dois... erro."),
 ('placar', "Placar do Watt: sair da tela, não. DNA, sim. Evoluir no PC, sim. Evoluir o Remo, não. Dois de quatro."),
 ('piada', "O bicho não sai da tela... mas pede comida a cada 3 horas. A não ser que..."),
]
MEAN = 1 / 2.6
allw = [w for _, s in SCENES for w in s.split()]
L = lambda w: max(1, len(re.sub(r'[^\wÀ-ú]', '', w)))
avg = sum(L(w) for w in allw) / len(allw)
out = []; starts = {}; t = 0.05
for name, txt in SCENES:
    starts[name] = round(max(0, t - 0.15), 2)
    for w in txt.split():
        d = MEAN * (0.55 + 0.45 * L(w) / avg)
        out.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3))); t += d
        if w.endswith(('...', '.', '?', ':')): t += 0.4
        elif w.endswith(','): t += 0.15
    t += 0.25 + (1.0 if name == 'telhado' else 0)
starts['_end'] = round(t + 0.9, 2)
json.dump(out, open('words.json', 'w'), ensure_ascii=False)
json.dump(starts, open('scenes.json', 'w'))
sp = sum(w['t1'] - w['t0'] for w in out)
print(starts, len(out), 'palavras/s fala:', len(out) / sp, 'global', len(out) / t)
