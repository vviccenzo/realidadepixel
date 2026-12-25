#!/usr/bin/env python3
"""mede_tokens.py SESSAO.jsonl INICIO FIM (HH:MM:SS UTC): tokens de verdade gastos num trecho da sessao, lidos do registro do Claude Code.
saida = o que o modelo escreveu | novo = texto novo que entrou na conversa | rodadas = respostas do modelo | relido = contexto relido do cache"""
import sys,json
def mede(f,a,b):
    d={}
    for l in open(f):
        try: j=json.loads(l)
        except ValueError: continue
        m=j.get('message') or {}
        if j.get('type')=='assistant' and m.get('usage') and a<=j['timestamp'][11:19]<=b: d[m['id']]=m['usage']
    return dict(rodadas=len(d),saida=sum(u['output_tokens'] for u in d.values()),novo=sum(u.get('cache_creation_input_tokens',0)+u.get('input_tokens',0) for u in d.values()),relido=sum(u.get('cache_read_input_tokens',0) for u in d.values()))
if __name__=='__main__': print(mede(*sys.argv[1:4]))
