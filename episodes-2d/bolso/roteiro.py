import json
SCENES = [
 ('hook', "Dá pra guardar um monstro dentro de uma bola de bolso? O Remo, nosso cobaia, vai testar."),
 ('shrink', "Primeiro, encolher. Pra caber na bolinha, um bicho de cem quilos teria que ser trinta e nove vezes mais denso que o ósmio, o metal mais denso da Terra. E no humano? O Remo entala no ombro."),
 ('freeze', "Lá dentro, o bicho teria que pausar. O tardígrado faz isso: ficou trinta anos congelado... e acordou. E no humano? Nosso corpo não volta de um congelamento."),
 ('shock', "E o monstro elétrico? Esse existe: a enguia da Amazônia dispara oitocentos e sessenta volts. E no humano? O Remo dá choque... só de estática."),
 ('beam', "E voltar num raio de luz? O recorde de teletransporte é de mil e duzentos quilômetros... mas de uma partícula de luz só. O Remo tem bilhões de bilhões de átomos."),
 ('score', "Placar do Watt: encolher, não. Pausar o bicho, sim. Monstro elétrico, sim. Raio de volta, só um pontinho. Dois e meio de quatro."),
 ('joke', "E o Remo? Tentou entrar na bola... e ficou entalado. A não ser que..."),
]
def build():
    t = 0.0; words = []; starts = {}
    for name, txt in SCENES:
        starts[name] = round(t, 2)
        for w in txt.split():
            d = 0.36 + (0.12 if len(w.strip('.,?:')) > 8 else 0)
            words.append(dict(w=w, t0=round(t, 3), t1=round(t + d * 0.92, 3))); t += d
            if w.endswith('...'): t += 0.45
            elif w.endswith(('.', '?')): t += 0.4
            elif w.endswith((',', ':')): t += 0.12
        t += 0.35
    return words, starts, round(t + 0.4, 2)
if __name__ == '__main__':
    w, s, d = build(); json.dump(w, open('words.json', 'w'), ensure_ascii=False); print(s, d, len(w))
    for x in w: print(x['t0'], x['w'])
