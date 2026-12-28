import json,importlib,glob,os,sys,re
sys.dont_write_bytecode=True
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'.')
rows=[];nao=[]
for f in sorted(glob.glob('dados*.py')):
    m=importlib.import_module(f[:-3]);rows+=m.D;nao+=getattr(m,'NAO',[])
out=[]
def est(n): return 'duvida' if n.startswith('DUVIDA') else 'ok'
for r in rows:
    assert len(r)==17,(r[0],len(r))
    i,mo,te,at,no,do,u,li,re_,pt,en,es,fr,co,pv,ho,nt=r
    out.append(dict(id=i,momento=mo,tema=te,atividades=at.split(),nome=no,dono=do,url=u,linguas=li.split(),regiao=re_,frase_pt=pt,frase_en=en,frase_es=es,frase_fr=fr,aberto_em='2026-12-28',copia_lida=co,estado=est(nt),nota=re.sub('^DUVIDA: ?','',nt),primeira_versao=bool(pv),home=bool(ho)))
for r in nao:
    i,mo,te,at,no,do,u,li,re_,pt,en,es,fr,nt=r
    out.append(dict(id=i,momento=mo,tema=te,atividades=at.split(),nome=no,dono=do,url=u,linguas=li.split(),regiao=re_,frase_pt=pt,frase_en=en,frase_es=es,frase_fr=fr,aberto_em=None,copia_lida=None,estado='nao_aberto',nota=nt,primeira_versao=False,home=False))
AT=set('montanha mar rio caverna mergulho bicicleta voo trilha neve'.split());MO=['antes','vespera','durante','sempre','curiosos']
ids=[o['id'] for o in out];urls=[o['url'].rstrip('/').lower() for o in out]
assert len(ids)==len(set(ids)),[x for x in ids if ids.count(x)>1]
assert len(urls)==len(set(urls)),[x for x in urls if urls.count(x)>1]
for o in out:
    assert o['momento'] in MO and set(o['atividades'])<=AT and o['atividades'],o['id']
    for k in ('nome','dono','url','regiao','tema','frase_pt','frase_en','frase_es','frase_fr'): assert o[k].strip(),(o['id'],k)
    for k in ('frase_pt','frase_en','frase_es','frase_fr','nota'): assert '—' not in o[k] and '–' not in o[k],(o['id'],k)
    assert o['url'].startswith('http')
    assert o['linguas'],o['id']
    if o['home']: assert o['primeira_versao'],o['id']
out.sort(key=lambda o:MO.index(o['momento']))
json.dump(out,open('links.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out),Counter(o['estado'] for o in out),Counter(o['momento'] for o in out if o['estado']!='nao_aberto'),'pv',sum(o['primeira_versao'] for o in out),'home',[o['id'] for o in out if o['home']])
# ---- LISTA.md
NM=dict(antes='1. Antes: posso ir?',vespera='2. Véspera: devo ir?',durante='3. Durante: e se der errado?',sempre='4. Sempre: não deixar marca',curiosos='5. Curiosos')
C=lambda s:s.replace('|','/')
ab=[o for o in out if o['estado']!='nao_aberto'];na=[o for o in out if o['estado']=='nao_aberto']
w=['# Links úteis: lista conferida em 28/12/2026','',
 f"{len(ab)} links abertos ({sum(o['estado']=='duvida' for o in ab)} com dúvida) e {len(na)} que não abriram, à parte no fim.",'',
 'V1 = primeira versão. HOME = os 8 da Home. A leitura foi feita por uma ferramenta que às vezes entrega cópia guardada; a data da cópia está em `copia_lida`, no links.json.','']
for m in MO:
    g=[o for o in ab if o['momento']==m]
    w+=[f'## {NM[m]} ({len(g)})','','| Nome | Para que serve | Dono | Região | Marca |','|---|---|---|---|---|']
    for o in g:
        k=' '.join(x for x,c in (('HOME',o['home']),('V1',o['primeira_versao']),('DÚVIDA',o['estado']=='duvida')) if c)
        w.append(f"| [{C(o['nome'])}](<{o['url']}>) | {C(o['frase_pt'])} | {C(o['dono'])} | {o['regiao']} | {k} |")
    w.append('')
w+=[f'## Não abertos ({len(na)}): não publicar antes de alguém abrir no navegador','','| Nome | Dono | Momento | O que houve |','|---|---|---|---|']
w+=[f"| [{C(o['nome'])}](<{o['url']}>) | {C(o['dono'])} | {o['momento']} | {C(o['nota'])} |" for o in na]
w+=['','## Notas para conferir antes de publicar','']+[f"- **{o['nome']}**: {o['nota']}" for o in ab if o['nota']]
open('LISTA.md','w').write('\n'.join(w)+'\n')
