"""Roteiro (legenda) e tempos sintéticos: ~2,6 palavras/s, +0,4 s em '...', +0,45 s entre frases. '|' separa cenas."""
import json, re
TXT = """Dá pra um pião girar tão forte que vira arma? O Remo, nosso cobaia, vai testar. |
Primeiro, velocidade. O objeto mais rápido que já giramos é um grãozinho de vidro... a sessenta bilhões de voltas por minuto. Só que ele flutua no vácuo, preso por laser. |
E pra virar arma? A energia cresce com o quadrado do giro. Dobro de giro... quatro vezes mais pancada. Mas o pião do Remo pesa poucos gramas. |
E no humano? O giro mais rápido já medido numa pessoa: trezentas e quarenta e duas voltas por minuto, de uma patinadora de doze anos. O Remo fez... bem menos. |
E a fera dentro do pião? Essa não existe. Mas você tem um sensor de giro: três canais no ouvido. Por isso o Remo ficou tonto. |
Placar do Watt: girar rápido? Só em laboratório. Virar arma? Só se for pesado. Fera dentro? Não. Pião dois, Remo zero. |
E se o Remo girar mais uma vez... a não ser que..."""
def build():
    words = []; t = 0.25; scenes = [0.0]
    for chunk in TXT.split('|'):
        for w in chunk.split():
            n = len(re.sub(r'[^\wÀ-ú]', '', w))
            d = 0.30 + 0.022 * n
            words.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3))); t += d
            if w.endswith('...'): t += 0.4
            elif w.endswith(('.', '?', ':')): t += 0.45
            elif w.endswith(','): t += 0.12
        scenes.append(round(t + 0.2, 2)); t += 0.35
    json.dump(words, open('words.json', 'w'), ensure_ascii=False)
    return words, scenes
if __name__ == '__main__':
    w, s = build(); print(len(w), s)
    for x in w: print(x['t0'], x['w'])
