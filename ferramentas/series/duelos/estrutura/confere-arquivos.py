#!/usr/bin/env python3
"""Todo arquivo pedido pelas páginas geradas existe em v1/ ou na pasta nova? E sobra algo na pasta nova? Uso: confere-arquivos.py <versão>"""
import glob,os,re,sys,html
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); V=sys.argv[1]; N=f'{A}/v1-novos/{V}'; W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
p=set(); g=glob.glob(f'{N}/series/duelos/*-{V}-*.html')
for f in g+[A+'/webflow.json']:
    for u in re.findall(re.escape(W)+r'''([^"'\s,\\<>]+)''',html.unescape(open(f,encoding='utf8').read())): p.add(u)
falta=[u for u in sorted(p) if not os.path.exists(f'{R}/v1/{u}') and not os.path.exists(f'{N}/{u}')]
sobra=[x for x in sorted(os.listdir(N+'/series/duelos')) if x.startswith('cartao') and 'series/duelos/'+x not in p]
choca=[os.path.relpath(x,N) for x in glob.glob(N+'/**/*',recursive=True) if os.path.isfile(x) and os.path.exists(R+'/v1/'+os.path.relpath(x,N))]
print(len(g),'páginas,',len(p),'arquivos pedidos; faltam:',falta or 'nenhum','; sobram:',sobra or 'nenhum','; já existem em v1/:',choca or 'nenhum'); sys.exit(bool(falta))
