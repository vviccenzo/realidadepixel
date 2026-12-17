import re, json, numpy as np
TXT = """Dá pra virar alienígena apertando um relógio? Um desses poderes... a ciência já testou em gente de verdade.
O alienígena de fogo? Um besouro faz quase isso: uma explosão química na barriga dispara um jato a cem graus. E no humano? Nossa pele queima com água bem mais fria que isso.
O veloz? O guepardo foi medido a noventa e três quilômetros por hora, na natureza. O humano mais rápido da história? Perto da metade. Pra dobrar, você precisaria de outras pernas e outros músculos.
E quatro braços? Isso já foi testado. Cientistas criaram um polegar extra de robô, comandado pelos dedões do pé. Gente de três a noventa e seis anos conseguiu usar. É robô... mas funciona.
Agora, o preço. Pra virar um gigante de dez metros, mantendo o formato, você pesaria umas treze toneladas... dois elefantes. De onde vem essa massa? O relógio não tem.
E o tempo. A lagarta passa umas duas semanas numa crisálida pra virar borboleta. Você? Seu corpo refaz uns oitenta gramas de células por dia. Virar outro bicho em um segundo? Nem perto.
Placar do Watt: fogo, não. Velocidade, não. Gigante, não. Virar em um segundo, não. Braço extra... sim. Um de cinco.
E se o relógio funcionasse... você virava uma crisálida. E voltava em duas semanas. A não ser que..."""
words = TXT.split()
def syl(w):
    w = re.sub(r'[^a-záéíóúâêôãõàçü]', '', w.lower())
    n = len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w))
    return max(n, 1)
def punct(w):
    if w.endswith('...') or w.endswith('?') or w.endswith('.') or w.endswith(':'): return 0.0
    if w.endswith(','): return 0.3
    return 1.0
sy = np.array([syl(w) for w in words], float)
segs = json.load(open('segs.json'))
D = np.array([b - a for a, b in segs])
k = D.sum() / sy.sum()
W, S = len(words), len(segs)
cs = np.concatenate([[0], np.cumsum(sy)])
INF = 1e18
dp = np.full((S + 1, W + 1), INF); bk = np.zeros((S + 1, W + 1), int); dp[0, 0] = 0
for s in range(1, S + 1):
    for j in range(1, W + 1):
        best = INF; bi = -1
        for i in range(max(0, j - 18), j):
            if dp[s - 1, i] >= INF: continue
            exp = (cs[j] - cs[i]) * k
            c = ((D[s - 1] - exp) / max(0.25, 0.25 * exp + 0.2)) ** 2
            if s < S: c += 6 * punct(words[j - 1])
            v = dp[s - 1, i] + c
            if v < best: best, bi = v, i
        dp[s, j] = best; bk[s, j] = bi
# trace
j = W; groups = []
for s in range(S, 0, -1):
    i = bk[s, j]; groups.append((i, j)); j = i
groups = groups[::-1]
out = []
for (i, j), (a, b) in zip(groups, segs):
    tot = cs[j] - cs[i]; t = a
    for w in range(i, j):
        d = (b - a) * sy[w] / tot
        out.append(dict(w=words[w], t0=round(t, 3), t1=round(t + d, 3))); t += d
json.dump(out, open('words.json', 'w'), ensure_ascii=False)
for (i, j), (a, b) in zip(groups, segs): print(f'{a:6.2f}-{b:6.2f}', ' '.join(words[i:j]))
