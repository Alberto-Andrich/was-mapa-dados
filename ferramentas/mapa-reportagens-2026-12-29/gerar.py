"""Camada "Grandes reportagens" do Mapa da aventura (29/12/2026). Lê interruptor.json e dados.py e grava em saida/.
Uso:  python3 -B gerar.py [--dados 1] [--mapa 115] [--base 114] [--todas]
  --dados N  número dos arquivos de pontos (reportagens-N-{pt,en,es,fr}.json)
  --mapa N   número do mapa novo; --base N, o mapa que está no ar
  --todas    só para teste: liga todas e grava em saida-teste/
Não escreve em v1/. Recusa número que já exista em v1/."""
import argparse, html, json, math, os, re, sys, unicodedata
AQ=os.path.dirname(os.path.abspath(__file__)); RZ=os.path.abspath(AQ+'/../..')+'/'; sys.path.insert(0,AQ)
from dados import CURTO,NOVAS,ANTIGAS,AJUSTE,AVISO
A=argparse.ArgumentParser(); A.add_argument('--dados',type=int,default=1); A.add_argument('--mapa',type=int,default=115); A.add_argument('--base',type=int,default=114); A.add_argument('--todas',action='store_true'); a=A.parse_args()
LS=('pt','en','es','fr'); PERTO=7.0 # km: dentro disso, um ponto só, com as duas reportagens no mesmo cartão
OUT=AQ+('/saida-teste/' if a.todas else '/saida/')
le=lambda f:open(RZ+f,encoding='utf8').read()
for f in (f'v1/mapa-aventura/mapa-aventura-v{a.mapa}.js',f'v1/mapa-aventura/reportagens/reportagens-{a.dados}-pt.json'):
    if not a.todas and os.path.exists(RZ+f): sys.exit(f'{f} já existe em v1/: usar um número novo (nunca editar um arquivo publicado)')
lig=json.load(open(AQ+'/interruptor.json',encoding='utf8')); lig.pop('leia')
assert set(lig)==set(CURTO)==set(NOVAS)|set(ANTIGAS),'interruptor.json e dados.py têm reportagens diferentes'
ON=[s for s in CURTO if a.todas or lig[s]]
def frases(t,n):
    if n is None: return t
    return '. '.join(re.split(r'(?<=[\w)”"»])\. +(?=[A-ZÀ-Þ“"])',t)[:n]).rstrip('.')+'.'
def lin(v,l): return v if isinstance(v,str) else (v or {}).get(l) or (v or {}).get('pt')
# títulos: os da busca do site; se a página ainda não está na busca, os de criar-pagina.json
TIT={x['p'][7:]:{l:x['l'][l][2] for l in LS} for x in json.loads(le('v1/busca/indice.json'))['itens'] if x['p'].startswith('/world/') and all(len(x['l'].get(l,[]))>2 for l in LS)}
import glob
for f in glob.glob(RZ+'ferramentas/reportagens/*/montagem/criar-pagina.json'):
    c=json.load(open(f,encoding='utf8')); s=c['criar']['slug']
    if s not in TIT: TIT[s]={'pt':c['criar']['title'],**{l:c['linguas'][l]['title'] for l in LS[1:]}}
# mapa das reportagens antigas
s=le('v1/mini/mini-mapa-reportagens-v8.js'); i=s.index('const CFG=')+10; CFG=json.JSONDecoder().raw_decode(s,i)[0]
PAR=json.loads(le('v1/mapa-paradas-v4.json'))['rotas']; COR=le('worker/corpos.js')
P=[] # lon, lat, nome{}, slug, frase{}, âncora, cc
for s in ON:
    if s in ANTIGAS:
        c=CFG[s]; c=[x for x in c if isinstance(x,dict)][0] if isinstance(c,list) else c
        for fo,t,k in ANTIGAS[s]:
            if fo[0]=='m': x=c['pts'][fo[1]]; no,tx=x[2],(x[5] if len(x)>5 else None)
            else: x=PAR[fo[1]][fo[2]]; no,tx=x[3],x[5]
            if isinstance(t,dict): f=t
            else:
                assert isinstance(tx,dict) and all(tx.get(l) for l in LS),(s,fo,'sem texto nas 4 línguas')
                f={l:frases(tx[l],t) for l in LS}
            P.append([x[0],x[1],{l:lin(k.get('nome') or no,l) for l in LS},s,f,'',k.get('cc')])
    else:
        pasta,cap=NOVAS[s]; cap=cap.split(); m=re.search(r"'/world/"+s+r"': \['[^']+', '/(v1/reportagens/[^']+corpo-[\d.]+-)'",COR); assert m,s+' não está em worker/corpos.js'
        T={}
        for l in LS:
            h=le(m[1]+l+'.html'); T[l]=(h,json.loads(html.unescape(re.search(r'data-mm="([^"]+)"',h)[1]))['pts'])
        assert all(len(T[l][1])==len(cap) for l in LS),(s,'o mapa da reportagem mudou de tamanho: refazer NOVAS em dados.py')
        for i,x in enumerate(T['pt'][1]):
            aj=AJUSTE.get(x[2],{}); xy=aj.get('xy') or x[:2]; an='c'+cap[i] if cap[i]!='-' else 'mapa'
            assert all(f'id="{an}"' in T[l][0] for l in LS),(s,x[2],an)
            P.append([xy[0],xy[1],{l:T[l][1][i][2] for l in LS},s,{l:frases(T[l][1][i][5],aj.get('frases')) for l in LS},an,AVISO.get(x[2])])
def km(p,q):
    r=math.pi/180; s=math.sin((q[1]-p[1])*r/2)**2+math.cos(p[1]*r)*math.cos(q[1]*r)*math.sin((q[0]-p[0])*r/2)**2; return 12742*math.asin(min(1,math.sqrt(s)))
G=[] # pontos juntados
for p in P:
    g=min((g for g in G if km(g[0],p)<=PERTO),key=lambda g:km(g[0],p),default=None)
    if g: g.append(p)
    else: G.append([p])
nu=lambda t:{w for w in re.split(r'[^a-z]+',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))) if len(w)>3}
os.makedirs(OUT+'reportagens',exist_ok=True); tam={}
for l in LS:
    E=[]
    for g in G:
        g0=min(g,key=lambda p:len(p[2]['pt'])) if len(g)>1 else g[0]; d={'n':g0[2][l],'x':round(g[0][0],3),'y':round(g[0][1],3),'e':[]}
        cc=[p[6] for p in g if p[6]]
        if cc: d['cc']=cc[0]
        for p in g:
            e=[ON.index(p[3]),p[4][l],p[5]]
            if not nu(p[2]['pt'])&nu(g0[2]['pt']): e.append(p[2][l])
            if any(x[0]==e[0] and x[1]==e[1] for x in d['e']): continue
            d['e'].append(e)
        E.append(d)
    o={'v':a.dados,'r':[[s,CURTO[s][l],TIT[s][l]] for s in ON],'p':E}; t=json.dumps(o,ensure_ascii=False,separators=(',',':')); assert '—' not in t,l
    f=f'reportagens-{a.dados}-{l}.json'; open(OUT+'reportagens/'+f,'w',encoding='utf8').write(t); import gzip; tam[f]=(len(t.encode()),len(gzip.compress(t.encode())))
# ---- o mapa: a versão do ar + a camada (camada.js) ----
b=le(f'v1/mapa-aventura/mapa-aventura-v{a.base}.js')
if "expPedir(nomes,marcador);repPedir(" in b: # a base já tem a camada: só troca o número dos dados
    J=re.sub(r"reportagens/reportagens-\d+-'",f"reportagens/reportagens-{a.dados}-'",b); dif='só mudam os pontos das reportagens'
else:
    J=b; dif='camada "Grandes reportagens" (letra S), que começa desligada; ?f=reportagens abre só ela, e &cat=<página> só uma reportagem'
    def t(x,y,n=1):
        global J
        assert J.count(x)==n,(J.count(x),x[:90]); J=J.replace(x,y)
    exec(compile(open(AQ+'/trocas.py',encoding='utf8').read(),'trocas.py','exec'))
    t('function botGuia(g){',open(AQ+'/camada.js',encoding='utf8').read().replace('@@DADOS',str(a.dados)).strip()+'\nfunction botGuia(g){')
J=f'/* mapa-aventura-v{a.mapa}: = mapa-aventura-v{a.base} + {dif}. Pontos: v1/mapa-aventura/reportagens/reportagens-{a.dados}-*.json. Gerador e guia: ferramentas/mapa-reportagens-2026-12-29/. Desfazer: voltar para mapa-aventura-v{a.base}.js. */\n'+J
open(OUT+f'mapa-aventura-v{a.mapa}.js','w',encoding='utf8').write(J)
print('ligadas',len(ON),'de',len(CURTO),'| lugares',len(G),'de',len(P),'citações | juntados',sum(len(g)>1 for g in G)); print(tam); print('mapa',len(J.encode())-len(b.encode()),'bytes a mais ->',OUT)
if a.todas:
    for g in G:
        if len(g)>1: print('  =',' + '.join(p[2]['pt']+' ('+CURTO[p[3]]['pt']+')' for p in g))
    for i in range(len(G)):
        for j in range(i):
            d=km(G[i][0],G[j][0])
            if d<25: print(f'  {d:.1f} km:',G[j][0][2]['pt'],'|',G[i][0][2]['pt'])
