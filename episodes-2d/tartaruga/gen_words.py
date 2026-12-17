import json
SCENES = [
 ('roof', "Dá pra virar uma tartaruga ninja de verdade? O Remo, nosso cobaia, vai testar."),
 ('sewer', "Primeiro, a gosma. Ela mudaria seu DNA? Você já nasceu com umas setenta mutações novas. E no humano? Nenhuma delas deu casco. Mutação é sorteio... não poder."),
 ('bones', "O casco não sai: são umas cinquenta peças de osso, costelas e coluna grudadas. E no humano? Você respira mexendo as costelas. Grudadas... o peito não abre."),
 ('sea', "Mas tartaruga é lenta? A tartaruga de couro mergulhou a mil duzentos e oitenta metros. E no humano? O recorde com cilindro é de uns trezentos e trinta."),
 ('roofn', "Placar: gosma, ninguém. Casco, tartaruga. Mergulho, tartaruga. Ficar de pé e lutar... Remo. Tartaruga dois, Remo um."),
 ('beach', "E se desse certo? Tartaruga virada de costas precisa se desvirar rápido... ou não sobrevive. A não ser que..."),
]
RATE = 2.6
words = []; bounds = []; t = 0.25
for place, txt in SCENES:
    s0 = max(0.0, t - 0.25)
    for w in txt.split():
        d = 0.22 + 0.025 * len(w.strip('.,?:'))
        d = max(0.24, min(0.5, d))
        words.append(dict(w=w, t0=round(t, 3), t1=round(t + d, 3)))
        t += d + 0.04
        if w.endswith('...'): t += 0.4
        elif w.endswith(('.', '?', ':')): t += 0.4
        elif w.endswith(','): t += 0.12
    t += 1.0
    bounds.append((round(s0, 2), round(t - 0.25, 2), place))
# normaliza o ritmo médio ~2,6 palavras/s
json.dump(words, open('words.json', 'w'), ensure_ascii=False)
json.dump(bounds, open('bounds.json', 'w'))
print(len(words), round(t, 2)); print(bounds)
for w in words:
    if any(k in w['w'] for k in ('setenta', 'cinquenta', 'mil', 'trezentos', 'dois,', 'Placar', 'desse', 'sobrevive', 'Grudadas', 'sorteio')): print(w)
