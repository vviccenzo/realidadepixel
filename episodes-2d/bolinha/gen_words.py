import json, re
PARAS = [
 "Dá pra uma bolinha se abrir e virar um monstro gigante? O Remo, nosso cobaia, vai testar.",
 "Primeiro: dobrar. O escudo do telescópio Webb tem o tamanho de uma quadra de tênis... e foi dobrado pra caber num foguete de cinco metros. E no humano? Você é quase só água. E água não dobra nem espreme.",
 "Abrir sozinho? Um robô de papel já faz isso: sai plano e se monta em quatro minutos, sem ninguém tocar. E no humano? Abrir em um segundo... vira só um espreguiçar.",
 "Agora, crescer. De uma bolinha de três centímetros pra um monstro de dez metros, o volume sobe trinta e sete milhões de vezes. De onde vem tudo isso? A bolinha não tem.",
 "Placar: dobrar? Robô consegue. Abrir sozinho? Robô consegue. Crescer do nada? Ninguém. Robôs dois, Remo zero.",
 "O Remo até virou bolinha... só não abriu. A não ser que...",
]
def syl(w):
    w = re.sub(r'[^a-záéíóúâêôãõàçü]', '', w.lower()); return max(1, len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w)))
t = 0.3; out = []; starts = []
for pi, para in enumerate(PARAS):
    starts.append(round(t - 0.25, 2) if pi else 0.0)
    for w in para.split():
        d = 0.22 + 0.075 * syl(w)
        out.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3))); t += d
        if w.endswith('...'): t += 0.45
        elif w.endswith(('.', '?')): t += 0.4
        elif w.endswith(':'): t += 0.25
        elif w.endswith(','): t += 0.15
    t += 0.5
json.dump(out, open('words.json', 'w'), ensure_ascii=False)
json.dump(dict(starts=starts, end=round(t + 0.3, 2)), open('timing.json', 'w'))
print(starts, round(t + 0.3, 2), len(out))
for w in out:
    if w['w'] in ('quadra', 'cinco', 'quatro', 'trinta', 'milhões', 'Ninguém.', 'zero.', 'bolinha...', 'abriu.', 'Remo,', 'testar.', 'água.', 'espreme.', 'espreguiçar.', 'tem.', 'De', 'consegue.', 'vezes.', 'sozinho?', 'Agora,', 'humano?', 'Placar:'):
        print(w['w'], w['t0'])
