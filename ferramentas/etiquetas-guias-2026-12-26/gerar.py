"""Gera a fila e a TABELA.md das etiquetas (ds-meta) dos guias. Só leitura fora desta pasta e da fila.
trocas.txt = categorias novas escolhidas à mão. O resto dos cartões minúsculos dos mesmos guias só ganha maiúscula e acento."""
import re,json,os,hashlib,glob,collections
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(B,'..','..'))
FILA='ferramentas/cms/fila/etiquetas-guias-2026-12-26.json'
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
src=open(R+'/ferramentas/releitura-guias/corpos.py',encoding='utf8').read().replace('os.path.abspath(__file__)',"'%s/ferramentas/releitura-guias/x'"%R)
src=src.replace("  t=txt(h); raw[t]=h;","  t=txt(h); raw[t]=h; HT.setdefault((i,t),{}).setdefault(h,[]).append((k,src));")
# guias em que a etiqueta e frase escrita de proposito (ex.: "o classico"): nao tocar
FRASES='annapurna-i broad-peak cumberland-gap-national-historical-park frasassi-caves gasherbrum-i hang-son-doong jericoacoara-national-park mammoth-cave serra-do-cipo-national-park serra-dos-orgaos-national-park waitomo-caves'.split()
AC={'pt':{'camaroes':'Camarões','agua':'Água','construcao':'Construção','aclimatacao':'Aclimatação','chimpanzes':'Chimpanzés'},
 'en':{'cloudforest':'Cloud forest','chimps':'Chimpanzees'},
 'es':{'rios':'Ríos','montana':'Montaña','construccion':'Construcción','crater':'Cráter','aclimatacion':'Aclimatación','chimpances':'Chimpancés','pelicanos':'Pelícanos'},
 'fr':{'rivieres':'Rivières','desert':'Désert','affut':'Affût','affuts':'Affûts','peche':'Pêche','velo':'Vélo','cratere':'Cratère','foret':'Forêt','marche':'Marché','iles':'Îles','île':'Île','belvederes':'Belvédères','belvedere':'Belvédère','musee':'Musée','pelicans':'Pélicans','chimpanzes':'Chimpanzés'}}
P=re.compile(r'''<div class=(["'])ds-meta\1>([^<]*)</div>\s*<(h[2-6])[^>]*>(.*?)</\3>''',re.S)
MAN={}
for x in open(B+'/trocas.txt',encoding='utf8'):
    if x.strip() and x[0]!='#':
        p=x.strip().split('|'); assert len(p)==6,x; MAN[p[0],int(p[1])]=dict(zip(LOC,p[2:]))
D={}
for l,i in LOC.items():
    g={'HT':{}}; exec(compile(src.replace(LOC['pt'],i),'corpos','exec'),g)
    for s,v in g['carrega']().items():
        t=v['texto']; ids=[k for k in g['ev'] if s in g['slug'].get(k,()) and (k,t) in g['HT']] or [k for k,tt in g['HT'] if tt==t]
        D[l,s]={'h':v['html'],'fonte':v['fonte'],'id':ids[0],'nid':len(set(ids)),'var':len(g['HT'][ids[0],t])}
S=sorted({s for l,s in D if s not in FRASES and any(re.fullmatch(r'[a-zà-ÿ_-]+',m[2]) for m in P.finditer(D[l,s]['h']))})
f34=[re.search(r'\(`([a-z0-9-]+)`\)',x)[1] for x in open(R+'/ferramentas/releitura-guias/FALTAM-AVISOS.md',encoding='utf8').read().split('## 2.')[1].split('\n## 3')[0].split('\n') if re.match(r'\| [ABC] \|',x)][36:70]
# outras filas de guias de hoje com trocas: servem so para o teste de convivencia
OUT=collections.defaultdict(list)
for f in glob.glob(R+'/ferramentas/cms/fila/*2026-12-26.json'):
    if f.endswith(FILA.split('/')[-1]): continue
    d=json.load(open(f))
    if isinstance(d,dict) and d.get('colecao')=='6b0837c81c01a8c7356ac72e':
        for x in d['itens']:
            if x.get('trocas'): OUT[x['id'],x['cmsLocaleId']].append((os.path.basename(f),x['trocas']))
itens=[];tab=collections.defaultdict(list);usadas=set();semsha=[];prob=[];tipo={}
for s in S:
    ids={D[l,s]['id'] for l in LOC if (l,s) in D}
    if len(ids)!=1: prob.append(('ids',s,ids))
    for l in LOC:
        v=D[l,s]; h=v['h']; tr=[]
        for n,m in enumerate(P.finditer(h)):
            a=m[2]
            if (s,n) in MAN: b=MAN[s,n][l]; usadas.add((s,n)); tipo[s]='A'
            elif re.match(r'[a-zà-ÿ]',a): b=AC[l].get(a) or a[0].upper()+a[1:]
            else: continue
            an=m[0]; de=an.replace('>'+a+'</div>','>'+b+'</div>',1)
            if an==de: continue
            sec=re.findall(r'<section[^>]*id=["\']([^"\']+)',h[:m.start()])[-1]
            if h.count(an)!=1 or sec!='o-que-fazer': prob.append((s,l,n,h.count(an),sec))
            tr.append({'antes':an,'depois':de}); tab[s].append((n,l,a,b,re.sub('<.*?>','',m[4])))
        if not tr: continue
        novo=h
        for t in tr: novo=novo.replace(t['antes'],t['depois'])
        # nada mais mudou
        z=lambda x: re.sub(r'(<div class=["\']ds-meta["\']>)[^<]*','\\1',x)
        assert z(novo)==z(h)
        for nome,ot in OUT[v['id'],LOC[l]]:
            for t in ot:
                for u in tr:
                    if u['antes'] in t['antes'] or t['antes'] in u['antes'] or u['antes'] in t['depois']: prob.append(('choque',nome,s,l))
        ok=v['var']==1 and s not in f34 and 'sem backup' not in str(v['fonte'])
        # so o texto cuja fonte ainda pode mudar hoje fica sem trava de SHA
        if any(t['antes'] in h for _,ot in OUT[v['id'],LOC[l]] for t in ot): ok=False
        if not ok: semsha.append((s,l))
        sha=hashlib.sha256(json.dumps(h,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
        itens.append({'id':v['id'],'cmsLocaleId':LOC[l],'slug':s,'lingua':l,'antes_sha256':{'corpo':sha} if ok else {},'fieldData':{},'trocas':tr})
assert usadas==set(MAN),set(MAN)-usadas
A=[s for s in S if tipo.get(s)=='A' and tab[s]]; M=[s for s in S if tab[s] and s not in A]
json.dump({'colecao':'6b0837c81c01a8c7356ac72e','aviso':'So troca a etiqueta (ds-meta) dos cartoes de "O que fazer". Base: copia mais nova do repositorio. gravar.py teste, confere_trava.py com o backup, gravar so com PODE GRAVAR. antes_sha256 vazio = o corpo muda hoje por outra fila ou a copia tem mais de uma versao; ali vale a trava do "antes" unico.','itens':itens},open(R+'/'+FILA,'w'),ensure_ascii=False,indent=1)
with open(B+'/TABELA.md','w',encoding='utf8') as o:
    print(f'# Etiquetas dos cartões dos guias, antes e depois (26/12/2026)\n\nNada publicado. {len(S)} guias, {len(itens)} itens-língua, {sum(len(x["trocas"]) for x in itens)} trocas. Em ordem: pt / en / es / fr. "=" quer dizer que não muda.\n',file=o)
    for tit,LS in((f'1. Guias com nome interno trocado por categoria ({len(A)})',A),(f'2. Guias em que a palavra já servia: só maiúscula e acento ({len(M)})',M)):
        print(f'\n## {tit}\n\n| Guia | Cartão | Antes | Depois |\n|---|---|---|---|',file=o)
        for s in LS:
            q=collections.defaultdict(dict)
            for n,l,a,b,t in tab[s]: q[n][l]=(a,b,t)
            for n in sorted(q):
                r=q[n]; t=next(iter(r.values()))[2]
                print(f"| {s} | {t} | {' / '.join(r[l][0] if l in r else '=' for l in LOC)} | {' / '.join(r[l][1] if l in r else '=' for l in LOC)} |",file=o)
print('guias',len(S),'A',len(A),'M',len(M),'itens',len(itens),'trocas',sum(len(x['trocas']) for x in itens))
print('problemas',prob); print('sem sha',len(semsha),sorted({s for s,_ in semsha})); print('34 tocados',sorted(set(S)&set(f34)),len(f34),f34[0],f34[-1])
print('varias versoes',[(k,v['var']) for k,v in D.items() if k[1] in S and v['var']>1][:20])
cj=collections.defaultdict(set)
for s in tab:
    for n,l,a,b,t in tab[s]: cj[l].add(b)
for l in cj: print(l,sorted(cj[l]))
