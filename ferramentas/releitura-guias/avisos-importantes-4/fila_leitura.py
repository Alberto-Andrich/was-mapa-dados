"""Gera a fila SO DE LEITURA (fieldData vazio) dos 17 guias, 4 linguas. Uso: python3 fila_leitura.py"""
import json,os
from base import G,COL
AQ=os.path.dirname(os.path.abspath(__file__)); b=json.load(open(AQ+'/base.json'))
it=[{'id':b[g]['id'],'cmsLocaleId':b[g]['linguas'][l]['loc'],'slug':g,'lingua':l,'fieldData':{}} for g in G for l in ('pt','en','es','fr')]
json.dump({'colecao':COL,'aviso':'SÓ LEITURA: rodar gravar.py em modo TESTE, nunca gravar. O backup traz o texto real do CMS; depois ver ferramentas/releitura-guias/avisos-importantes-4/LEIA.md.','itens':it},open(AQ+'/../../cms/fila/avisos-imp-4-leitura-2026-12-26.json','w'),ensure_ascii=False,indent=1); print(len(it))
