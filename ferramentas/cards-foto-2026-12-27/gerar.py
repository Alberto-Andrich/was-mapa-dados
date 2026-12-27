#!/usr/bin/env python3
"""Foto e crédito dos cartões de guia que não têm imagem no CMS (guias novos). Lê v1/busca/indice.json e v1/mapa-aventura/guias/guias-1-pt.json."""
import json,os,sys
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
j=json.load(open('v1/busca/indice.json'));g=json.load(open('v1/mapa-aventura/guias/guias-1-pt.json'))
def itens(o):
    if isinstance(o,list):
        if o and isinstance(o[0],dict) and 's' in o[0] and 'f' in o[0]: return o
        for x in o:
            r=itens(x)
            if r: return r
    if isinstance(o,dict):
        for x in o.values():
            r=itens(x)
            if r: return r
G={x['s']:x for x in itens(g)}
d={};sem=[]
for a in j['itens']:
    if a['s']!='destinations' or not a.get('i','').startswith(W): continue
    s=a['p'].split('/')[-1];f=a['i'][len(W):];f8=f.replace('-1600.webp','-800.webp')
    if os.path.exists('v1/'+f8): f=f8
    assert os.path.exists('v1/'+f),f
    x=G.get(s,{})
    if not x.get('fa'): sem.append(s)
    lic='' if not x.get('fl') else x['fl']
    d[s]=[f,x.get('fa') or '',lic,1 if x.get('fp') else 0]
json.dump(d,open('v1/cards/fotos-guias-1.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(d),'guias; sem crédito:',len(sem),sem[:8],os.path.getsize('v1/cards/fotos-guias-1.json'))
import collections;print(collections.Counter(v[2] for v in d.values()).most_common(20))
