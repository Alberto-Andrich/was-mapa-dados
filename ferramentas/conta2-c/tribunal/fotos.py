"""Gera FOTOS.md a partir de D['fotos'] de cada caso. Uso: python3 -B ferramentas/conta2-c/tribunal/fotos.py"""
import importlib,os,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
from monta import CASOS
o=['# Fotos dos casos da Conta 2 C','Gerado por fotos.py a partir de casos/*.py. A Conta 1 baixa e sobe. Nenhuma foto foi baixada aqui.','"Vista": se quem escreveu a legenda olhou a imagem.','']
for n in CASOS:
    if not os.path.exists(f'{R}/casos/{n}.py'): continue
    D=importlib.import_module('casos.'+n).D
    o+=[f"## {n}: {D['nome']['pt']}",f"`/court-of-history/{D['slug']}`",'']
    for f in D['fotos']:
        o+=[f"### {f['uso']}",f"- Arquivo: `{f['arquivo']}`",f"- Página: {f['pagina']}",f"- Autor: {f['autor']}",f"- Licença: {f['licenca']}",f"- Tamanho: {f['tamanho']}",f"- Vista: {f['vista']}"]
        for k,t in(('leg','Legenda'),('alt','Alt')): o+=[f"- {t} {l}: {f[k][l]}" for l in('pt','en','es','fr')]
        o.append('')
open(R+'/FOTOS.md','w').write('\n'.join(o)+'\n'); print('FOTOS.md gravado')
