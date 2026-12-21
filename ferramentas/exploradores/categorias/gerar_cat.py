"""Gera v1/exploradores/cat/<categoria>.json a partir do CMS (Grandes exploradores, campo 'categorias').
Entrada: base-*.json (montado da API: slug, foto, categorias, e por lingua nome/kicker/resumo/alt/ordem/credito).
Uso: python3 ferramentas/exploradores/categorias/gerar_cat.py ferramentas/exploradores/categorias/base-2026-12-20.json"""
import json,sys,re,unicodedata,os
def slug(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',t).strip('-')
B=json.load(open(sys.argv[1]))
cats={}
for i,d in B.items():
    if d.get('draft') or not d.get('L',{}).get('pt'): continue
    for c in d.get('c',[]):
        k=slug(c)
        L={lg:{x:v[x] for x in ('n','k','r','a','cr','o') if v.get(x)} for lg,v in d['L'].items()}
        cats.setdefault(k,[]).append({'s':d['s'],'f':d.get('f',''),'c':[slug(x) for x in d['c']],'L':L})
out='v1/exploradores/cat'
for k,v in cats.items():
    v.sort(key=lambda x:x['L']['pt']['n'])
    json.dump({'v':(re.search(r'\d{4}-\d{2}-\d{2}',sys.argv[1]) or [None])[0] or '2026-12-20','cat':k,'itens':v},open(f'{out}/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(k,len(v),os.path.getsize(f'{out}/{k}.json'))
