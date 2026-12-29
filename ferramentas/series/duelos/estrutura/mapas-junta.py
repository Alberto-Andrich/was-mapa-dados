#!/usr/bin/env python3
"""Junta ../mapas-A1..C3.json em mapas.json (os seis primeiros ficam como estão). Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/mapas-junta.py"""
import json,glob,os
A=os.path.dirname(os.path.abspath(__file__)); j=json.load(open(A+'/mapas.json',encoding='utf8')); v=list(j)[:6]; m={k:j[k] for k in v}; mud=[]
for f in sorted(glob.glob(A+'/../mapas-??.json')):
    for s,x in json.load(open(f,encoding='utf8')).items():
        assert s not in v,s
        if j.get(s)!=x: mud.append(s)
        m[s]=x
json.dump(m,open(A+'/mapas.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(m),'mapas; mudaram:',mud or 'nenhum')
