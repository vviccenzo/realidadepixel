"""Padrão de qualidade v2 (18/12/2026), comum a todos os episódios do motor 2D.

- Legenda: números em algarismos ("quatrocentos e trinta quilos" -> "430 KG"), blocos de até 4 itens,
  quebra de linha que não deixa artigo/preposição solta no fim, palavras ainda não faladas legíveis.
- Grafias só para a voz (ex.: "Uót", para o TTS falar "Watt") voltam à grafia certa na legenda.
- Câmera: punch-in em zoom inteiro (2x) nos momentos-chave, com tremida opcional.
"""
import numpy as np

# grafia da voz -> grafia na tela
DISPLAY = {'BILX': 'BILHÕES', 'MILX': 'MIL', 'TRILX': 'TRILHÕES', 'ISTÁR': 'STAR', 'UÓRS': 'WARS', 'GODZÍLA': 'GODZILLA', 'POPÁI': 'POPEYE', 'ÂP': 'UP', 'TRANSFÓRMERS': 'TRANSFORMERS', 'ARMAGÉDON': 'ARMAGEDDON', 'DJURÁSSIK': 'JURASSIC', 'PÁRK': 'PARK', 'RÁUND': 'ROUND', 'SÍKS': '6', 'UÓT': 'WATT', 'DELÓREAN': 'DELOREAN', 'RÔUZI': 'ROSE'}
# grafias só deste episódio: grafia.json na pasta dele, {"GRAFIA DA VOZ": "GRAFIA DA TELA"}
import json as _j, os as _o
if _o.path.exists('grafia.json'): DISPLAY.update(_j.load(open('grafia.json', encoding='utf-8')))

UNID = {'zero': 0, 'um': 1, 'uma': 1, 'dois': 2, 'duas': 2, 'três': 3, 'quatro': 4, 'cinco': 5, 'seis': 6, 'sete': 7,
        'oito': 8, 'nove': 9, 'dez': 10, 'onze': 11, 'doze': 12, 'treze': 13, 'catorze': 14, 'quatorze': 14, 'quinze': 15,
        'dezesseis': 16, 'dezessete': 17, 'dezoito': 18, 'dezenove': 19, 'vinte': 20, 'trinta': 30, 'quarenta': 40,
        'cinquenta': 50, 'sessenta': 60, 'setenta': 70, 'oitenta': 80, 'noventa': 90, 'cem': 100, 'cento': 100,
        'duzentos': 200, 'duzentas': 200, 'trezentos': 300, 'trezentas': 300, 'quatrocentos': 400, 'quatrocentas': 400,
        'quinhentos': 500, 'quinhentas': 500, 'seiscentos': 600, 'seiscentas': 600, 'setecentos': 700, 'setecentas': 700,
        'oitocentos': 800, 'oitocentas': 800, 'novecentos': 900, 'novecentas': 900}
MULT = {'mil': 1000, 'milhão': 10 ** 6, 'milhões': 10 ** 6, 'bilhão': 10 ** 9, 'bilhões': 10 ** 9}
UNIDADES = {'quilos': 'KG', 'quilo': 'KG', 'metros': 'M', 'metro': 'M', 'centímetros': 'CM', 'centímetro': 'CM',
            'graus': 'GRAUS', 'segundos': 'S', 'segundo': 'S', 'quilômetros': 'KM', 'gramas': 'G', 'grama': 'G',
            'gigawatts': 'GW', 'gigawatt': 'GW', 'toneladas': 'T', 'tonelada': 'T', 'litros': 'L', 'litro': 'L', 'por cento': '%'}
PONT = '.,?:!;…'


def _core(w):
    s = w.lower()
    while s and s[-1] in PONT: s = s[:-1]
    return s


def _fmt(n):
    if 1900 <= n <= 2100 or n < 1000: return str(n)   # ano fica sem ponto
    return f'{n:,}'.replace(',', '.')


def numerar(words):
    """junta sequências de números por extenso num token só em algarismos. words: [{'w','t0','t1'}].
    'um'/'uma' sozinhos não viram número ("um carro"); 'mil' sozinho vira 1.000."""
    out = []; i = 0; n = len(words)
    while i < n:
        c = _core(words[i]['w'])
        if c in UNID or c in MULT and (c == 'mil' or c not in ('milhões', 'bilhões', 'milhão', 'bilhão')):   # "milhões de pelinhos" fica por extenso
            j = i; total = 0; grupo = 0; toks = []
            while j < n:
                cj = _core(words[j]['w'])
                if cj in UNID: grupo += UNID[cj]; toks.append(j); j += 1
                elif cj in MULT: total += max(grupo, 1) * MULT[cj]; grupo = 0; toks.append(j); j += 1
                elif cj == 'e' and j + 1 < n and (_core(words[j + 1]['w']) in UNID) and toks and words[j - 1]['w'][-1] not in PONT:
                    j += 1
                else: break
                if words[j - 1]['w'][-1] in PONT and not (cj in MULT and words[j - 1]['w'][-1] == ',' and j < n and _core(words[j]['w']) in UNID): break   # "dois mil, trezentos"
            total += grupo
            sozinho = len(toks) == 1 and c in ('um', 'uma')
            if not toks or sozinho:
                out.append(dict(words[i])); i += 1; continue
            last = toks[-1]; txt = _fmt(total); pont = ''
            w_last = words[last]['w']
            while w_last and w_last[-1] in PONT: pont = w_last[-1] + pont; w_last = w_last[:-1]
            if pont and 1400 <= total < 1900 and i and _core(words[i - 1]['w']) == 'em': txt = str(total)   # "em 1493," é ano, sem ponto
            t1 = words[last]['t1']
            # unidade logo depois
            if not pont and last + 1 < n and _core(words[last + 1]['w']) in UNIDADES:
                u = words[last + 1]['w']; pu = ''
                while u and u[-1] in PONT: pu = u[-1] + pu; u = u[:-1]
                txt += ' ' + UNIDADES[_core(u)]; pont = pu; t1 = words[last + 1]['t1']; last += 1
            elif not pont and last + 2 < n and _core(words[last + 1]['w']) == 'por' and _core(words[last + 2]['w']) == 'cento':
                u = words[last + 2]['w']; pu = ''
                while u and u[-1] in PONT: pu = u[-1] + pu; u = u[:-1]
                txt += '%'; pont = pu; t1 = words[last + 2]['t1']; last += 2
            out.append(dict(w=txt + pont, t0=words[i]['t0'], t1=t1, num=True)); i = last + 1
        else:
            out.append(dict(words[i])); i += 1
    # decimal: "um vírgula vinte e um gigawatts" -> "1,21 GW"
    k = 1
    while k < len(out) - 1:
        a, b = out[k - 1], out[k + 1]; ca = _core(a['w'])
        if _core(out[k]['w']) == 'vírgula' and b.get('num') and (a.get('num') or ca in ('um', 'uma')):
            out[k - 1:k + 2] = [dict(w=('1' if ca in ('um', 'uma') else a['w']) + ',' + b['w'], t0=a['t0'], t1=b['t1'], num=True)]
        else: k += 1
    return out


# palavras que não podem fechar uma linha nem um bloco
FUNC = {'o', 'a', 'os', 'as', 'de', 'do', 'da', 'dos', 'das', 'e', 'em', 'no', 'na', 'nos', 'nas', 'um', 'uma', 'uns', 'umas', 'que',
        'pra', 'pro', 'com', 'se', 'por', 'pelo', 'pela', 'num', 'numa', 'ao', 'à', 'te', 'me', 'nem', 'mais', 'é', 'tão',
        'seu', 'sua', 'meu', 'minha', 'nosso', 'nossa', 'esse', 'essa', 'mas', 'ou', 'só', 'quem', 'não', 'muito', 'muita'}


def _solta(txt):
    if txt[-1] in PONT: return False
    return _core(txt) in FUNC or txt.replace('.', '').isdigit()


def chunks(words, tw, maxw, duration, max_itens=4):
    ws = []
    for w in numerar(words):
        t = w['w'].upper()
        t = ' '.join(DISPLAY.get(p.strip(PONT), p.strip(PONT)) + p[len(p.strip(PONT)):] if p.strip(PONT) in DISPLAY else p
                     for p in t.split())
        if '-' in t[1:-1] and ' ' not in t and tw(t, 2) > maxw:   # "PINGUIM-DE-BARBICHA" não cabe numa linha: quebra no último hífen
            k = t.rindex('-', 1, -1) + 1; m = w['t0'] + (w['t1'] - w['t0']) * k / len(t)
            ws += [dict(txt=t[:k], t0=w['t0'], t1=m), dict(txt=t[k:], t0=m, t1=w['t1'])]; continue
        ws.append(dict(txt=t, t0=w['t0'], t1=w['t1']))
    out, cur = [], []
    for w in ws:
        trial = cur + [w]
        cheio = len(trial) > max_itens or len(linhas([x['txt'] for x in trial], tw, maxw)) > 2
        if cur and cheio:
            carry = []
            while len(cur) > 1 and _solta(cur[-1]['txt']) and len(linhas([x['txt'] for x in [cur[-1]] + carry + [w]], tw, maxw)) <= 2: carry.insert(0, cur.pop())
            out.append(cur); cur = carry
        cur.append(w)
        if w['txt'].endswith(('.', '?', ':', '!')) or (w['txt'].endswith('...') and len(cur) >= 2):
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for k, c in enumerate(out):
        a = c[0]['t0'] - 0.05
        nxt = out[k + 1][0]['t0'] - 0.05 if k + 1 < len(out) else duration
        res.append((a, min(nxt, c[-1]['t1'] + 0.7), c))
    return res


def linhas(itens, tw, maxw):
    """quebra itens (cada um pode ter espaço, ex.: '430 KG') em até N linhas, sem palavra solta no fim da linha"""
    ls, cur = [], []
    for it in itens:
        if cur and tw(' '.join(cur + [it]), 2) > maxw:
            carry = []
            # só leva a palavra solta pra baixo se a linha de baixo ainda couber (senão a legenda sai da zona segura)
            while len(cur) > 1 and _solta(cur[-1]) and not all(_solta(x) for x in cur[:-1]) and tw(' '.join([cur[-1]] + carry + [it]), 2) <= maxw: carry.insert(0, cur.pop())
            ls.append(cur); cur = carry
        cur.append(it)
    if cur: ls.append(cur)
    # equilibra 2 linhas: se a 2ª ficou com 1 item curto e a 1ª tem 3+, passa um pra baixo (se couber)
    if len(ls) == 2 and len(ls[1]) == 1 and len(ls[0]) >= 3 and not _solta(ls[0][-2]) and tw(' '.join([ls[0][-1]] + ls[1]), 2) <= maxw:
        mv = ls[0].pop(); ls[1].insert(0, mv)
    return ls


def punch(img, cx, cy, z=2, y0=0, y1=None):
    """zoom inteiro em volta de (cx, cy), mantendo o pixel quadrado; só a faixa y0..y1 (o mundo)"""
    H, Wd = img.shape[:2]
    y1 = H if y1 is None else y1
    h = (y1 - y0) // z; w = Wd // z
    x_ = int(min(max(cx - w // 2, 0), Wd - w)); y_ = int(min(max(cy - h // 2, y0), y1 - h))
    crop = img[y_:y_ + h, x_:x_ + w]
    big = np.repeat(np.repeat(crop, z, 0), z, 1)
    out = img.copy(); out[y0:y0 + big.shape[0], :big.shape[1]] = big
    return out
