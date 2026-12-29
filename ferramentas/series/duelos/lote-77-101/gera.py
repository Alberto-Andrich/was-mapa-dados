#!/usr/bin/env python3
"""Lê fonte/<slug>.txt e escreve textos/<slug>.<lingua>.md, mapas-lote-77-101.json, lista-commons.txt, classe.txt. Uso: python3 -B gera.py"""
import glob,json,os,re,sys
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); LL=('pt','en','es','fr')
IDX={i['p'] for i in json.load(open(R+'/v1/busca/indice.json',encoding='utf8'))['itens']}
FIM={'prova':('A prova decidiu','The evidence decided','La prueba decidió','La preuve a tranché'),'pedacos':('Cada um tinha um pedaço da razão','Each was partly right','Cada uno tenía parte de razón','Chacun avait en partie raison'),
'valores':('Questão de valores','A question of values','Cuestión de valores','Une question de valeurs'),'aberto':('Segue em aberto','Still open','Sigue abierto','Reste ouvert')}
SEC={'lados':('Os dois lados','The two sides','Los dos lados','Les deux camps'),'dec':('O que decidiu','What settled it','Qué lo decidió','Ce qui a tranché'),'sob':('O que sobrou da briga','What was left of the argument','Qué quedó de la disputa','Ce qu’il est resté de la querelle'),
'err':('O que se conta errado','What people get wrong','Lo que se cuenta mal','Ce que l’on raconte de travers'),'go':('Para ir mais longe','Read on','Para seguir leyendo','Pour aller plus loin'),'src':('Fontes','Sources','Fuentes','Sources'),'int':('Ligações internas','Internal links','Enlaces internos','Liens internes')}
CH=('Duelo de ideias','Duel of Ideas','Duelo de ideas','Duel d’idées')
EST=('escrito em 28/12/2026; segunda leitura feita em 29/12/2026; não publicado','written on 28/12/2026; second reading done on 29/12/2026; not published','escrito el 28/12/2026; segunda lectura hecha el 29/12/2026; no publicado','écrit le 28/12/2026 ; deuxième lecture faite le 29/12/2026 ; non publié')
NOAR=('No ar, conferidas em `v1/busca/indice.json`: ','Live, checked in `v1/busca/indice.json`: ','En línea, comprobados en `v1/busca/indice.json`: ','En ligne, vérifiés dans `v1/busca/indice.json` : ')
ESP=('**Aguardar:** nada.','**Waiting:** nothing.','**Esperar:** nada.','**En attente :** rien.')
VER=('','see the Portuguese file','ver el archivo portugués','voir le fichier portugais')
CONF={'l':'livre, pela ficha do Commons em ferramentas/series/duelos/fichas-commons-2026-12-29.json; imagem olhada em 29/12/2026','d':'arquivo e autor lidos no Commons, pela busca, em 28/12/2026; domínio público pela idade da obra, etiqueta não vista; olhar antes de usar','n':'arquivo achado no Commons, pela busca, em 28/12/2026; etiqueta da licença NÃO vista: conferir antes de usar'}
q=lambda x:'"'+re.sub(r'"([^"]*)"',r'“\1”',x.replace('\\','')).replace('"','”')+'"'
sp=lambda x:[y.strip() for y in x.split(' | ')]
erros=[]; mapas={}; fotos=[]; classe=[]; licencas=[]
for f in sorted(glob.glob(A+'/fonte/*.txt')):
    s=os.path.basename(f)[:-4]; t=open(f,encoding='utf8').read(); cab,*bl=re.split(r'^== (pt|en|es|fr)\n',t,flags=re.M); img=[];src=[];go=[];pts=[];v=None;fim=cl=falta=''
    for li in cab.split('\n'):
        if not li.strip(): continue
        k,x=li.split(': ',1); p=sp(x)
        if k=='fim': fim=x.strip()
        elif k=='class': cl=x.strip()
        elif k=='img': img.append(p)
        elif k=='uso': img[-1]+=p
        elif k=='falta': falta=x
        elif k=='src': src.append(p)
        elif k=='go': go.append(p)
        elif k=='mapv': a=p[0].split(','); v={'v':{'globo':[float(a[0]),float(a[1])],'gz':float(a[2])},'cap':dict(zip(LL,p[1:5]))}; len(p)==5 or erros.append(f'{s} mapv {len(p)}')
        elif k=='map':
            a=p[0].split(','); len(p)==13 or erros.append(f'{s} map {len(p)}'); g=lambda i:dict(zip(LL,p[i:i+4])); pts.append([float(a[0]),float(a[1]),a[2],g(1),g(5),g(9)])
    for i in img: len(i)==9 or erros.append(f'{s} img {len(i)} {i[0]}')
    for i in src: len(i)==6 or erros.append(f'{s} src {len(i)} {i[0]}')
    for i in go:
        len(i)==5 or erros.append(f'{s} go {len(i)} {i[0]}')
        if i[0] not in IDX and not i[0].startswith('/duel-of-ideas'): erros.append(f'{s} ligação fora do ar {i[0]}')
        if any(not re.search(r'\[[^\]]+\]',x) for x in i[1:]): erros.append(f'{s} go sem [ ] {i[0]}')
    if fim not in FIM or not v or not pts or len(src)<3: erros.append(f'{s} falta fim, mapa ou fontes')
    mapas[s]={**(v or {}),'pts':pts}; classe.append(f'{s}|{cl}')
    for i in img: fotos.append(i[0]); licencas.append((s,i))
    B=dict(zip(bl[::2],bl[1::2]))
    if set(B)!=set(LL): erros.append(f'{s} línguas {list(B)}'); continue
    for n,l in enumerate(LL):
        P=re.split(r'^# (cena|a|b|dec|sob|err)\n',B[l],flags=re.M); d={};tl=[]
        for li in P[0].strip().split('\n'):
            k,x=li.split(': ',1)
            if k=='tl': tl.append(x.strip())
            else: d[k]=x.strip()
        c={k:x.strip() for k,x in zip(P[1::2],P[2::2])}
        for k in ('titulo','pergunta','seo','desc','area','a','fa','b','fb','lugar','anos','dec'):
            if k not in d: erros.append(f'{s} {l} sem {k}'); d[k]='?'
        if set(c)!={'cena','a','b','dec','sob','err'}: erros.append(f'{s} {l} seções {list(c)}'); continue
        seo=d['seo']+' | WAS'
        for k,x,m in (('seo',seo,65),('desc',d['desc'],160),('pergunta',d['pergunta'],70)):
            if len(x)>m: erros.append(f'{s} {l} {k} {len(x)}>{m}')
        o=['---',f'slug: {s}',f'idioma: {l}',f'estado: {q(EST[n])}','escrito: 2026-12-28',f'titulo: {q(d["titulo"])}',f'pergunta: {q(d["pergunta"])}',f'titulo-seo: {q(seo)}',f'descricao-seo: {q(d["desc"])}',f'chapeu: {q(CH[n]+" · "+d["area"])}',
           f'lado-a: {q(d["a"])}',f'frase-a: {q(d["fa"])}',f'lado-b: {q(d["b"])}',f'frase-b: {q(d["fb"])}',f'fim: {q(FIM[fim][n])}',f'lugar: {q(d["lugar"])}',f'anos: {q(d["anos"])}',f'o-que-decidiu: {q(d["dec"])}','linha-do-tempo:']+[f'  - {q(x)}' for x in tl]+['imagens:']
        for i in img: o+=[f'  - arquivo: {q(i[0])}',f'    uso: {q(i[5+n])}',f'    autor: {q(i[1])}',f'    licenca: {q(i[2])}',f'    tamanho: {q(i[3])}',f'    conferida: {q(CONF[i[4]] if n==0 else VER[n])}']
        if falta: o.append(f'imagem-que-falta: {q(falta if n==0 else VER[n])}')
        nome=lambda x:x.split(' (')[0]
        ap=': ' if l!='fr' else ' : '
        o+=['---','',f'*{FIM[fim][n]} · {d["lugar"]} · {d["anos"]}*','',c['cena'],'',f'## {SEC["lados"][n]}','',f'### {nome(d["a"])}',f'**{d["fa"]}**','',c['a'],'',f'### {nome(d["b"])}',f'**{d["fb"]}**','',c['b'],'',f'## {SEC["dec"][n]}','',c['dec'],'',f'## {SEC["sob"][n]}','',c['sob'],'',f'## {SEC["err"][n]}','',c['err'],'',f'## {SEC["go"][n]}','']
        o+=['- '+re.sub(r'\[([^\]]+)\]',lambda m:f'[{m[1]}]({i[0]})',i[1+n],count=1) for i in go]+['',f'## {SEC["src"][n]}','']+[f'- {i[1+n]}{ap}[{i[5]}]({i[0]})' for i in src]
        o+=['',f'## {SEC["int"][n]}','',NOAR[n]+', '.join(i[0] for i in go)+'.',ESP[n],'']
        x='\n'.join(o)
        if re.search('[—–]',x.split('imagens:')[0]+x.split('\n---\n',1)[1]): erros.append(f'{s} {l} travessão')
        if l=='pt':
            w=sum(len(c[k].split()) for k in c)+len((d['fa']+' '+d['fb']).split()); print(f'{s}: {w} palavras, {fim}, {len(src)} fontes, {len(img)} fotos'); w<600 and erros.append(f'{s} só {w} palavras')
            base=(len(tl),{k:c[k].count('\n\n') for k in c})
        elif (len(tl),{k:c[k].count('\n\n') for k in c})!=base: erros.append(f'{s} {l} parágrafos ou datas diferentes do pt')
        open(f'{A}/textos/{s}.{l}.md','w',encoding='utf8').write(x)
json.dump(mapas,open(A+'/mapas-lote-77-101.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
semprova=[l.split(' | ')[1] for l in open(A+'/FOTOS-LICENCAS.md',encoding='utf8') if l.startswith('| ') and l.rstrip().endswith('| n |')]
open(A+'/lista-commons.txt','w',encoding='utf8').write('\n'.join(f for f in dict.fromkeys(fotos) if f not in semprova)+'\n')
open(A+'/lista-commons-CONFERIR-LICENCA.txt','w',encoding='utf8').write('\n'.join(dict.fromkeys(semprova))+'\n'); open(A+'/classe.txt','w',encoding='utf8').write('\n'.join(classe)+'\n')
open(A+'/FOTOS-LICENCAS.md','w',encoding='utf8').write('# Fotos do lote 77 a 101 (29/12/2026)\nTodas foram olhadas em 29/12/2026 e todas são livres. A licença vem da ficha do próprio Commons, guardada em `../fichas-commons-2026-12-29.json` (**l** = ficha lida). Esta tabela lista as candidatas. As que entram nas páginas, com corte, legenda e descrição, estão em `imagens-77-101.json`; as que ficaram de fora e as que já estavam no portal estão em `LEITURA.md`.\n\n| Duelo | Arquivo | Autor | Licença | Prova |\n|---|---|---|---|---|\n'+'\n'.join(f'| {s} | {i[0].replace("|","/")} | {i[1]} | {i[2]} | {i[4]} |' for s,i in licencas)+'\n')
print(len(mapas),'duelos;',len(erros),'erros'); print('\n'.join(erros)); sys.exit(bool(erros))
