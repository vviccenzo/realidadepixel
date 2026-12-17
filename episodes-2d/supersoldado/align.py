import re, json, numpy as np
TXT = """Mais de dois metros de armadura... e, por dentro, órgãos que nenhum humano tem. Dá pra virar isso DE VERDADE?
Primeiro, um segundo coração. Isso... já fizeram: um coração doado batendo ao lado do seu. E no humano? Só serve pra salvar quem está morrendo. Força extra... nenhuma.
Músculo: um gene chamado miostatina funciona como freio. Um bebê alemão nasceu sem ele... com o DOBRO de músculo. E num adulto? Ninguém soltou esse freio com segurança. Remédio... só em teste.
Osso: uma família americana tem o osso tão denso que ninguém ali tem histórico de fratura. E no humano comum? Um remédio novo dá treze por cento a mais na coluna, em um ano. Não é blindagem.
Ver no escuro? Camundongos com nanopartículas no olho enxergaram infravermelho por até dez semanas. E no humano? Nunca testado. Ninguém sabe pra onde essas partículas vão depois.
Dormir com meio cérebro? A ave fragata faz isso voando. E você? Na primeira noite num lugar novo, um lado do seu cérebro fica de guarda... mas não dá pra ligar isso quando quer.
E a armadura? O exército americano tentou um traje blindado motorizado... e desistiu em dois mil e dezenove. O motivo? Bateria. Nada leve o bastante pra mover tudo.
Pra comandar tudo com a mente, só um chip no cérebro. Umas vinte e seis pessoas paralisadas já têm um... e movem um cursor. Cursor... não é armadura.
Somando: segundo coração? Existe. Osso mais denso? Um pouco. Músculo e olho turbinados? Só em teste. Armadura motorizada? Cancelada.
Cada peça existe sozinha. Juntar todas num corpo só... ninguém nunca fez. Veredito... IMPOSSÍVEL. Por enquanto.
E mesmo se desse... a bateria ia acabar no primeiro passo."""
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
