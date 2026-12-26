"""Levantamento dos mapas desenhados. Rodar antes: python3 junta.py. Só leitura no repo; escreve lista.csv nesta pasta.
Repete a regra dos mini-mapas (qual figura vira o mapa da WAS, qual some, qual fica desenhada) sobre o texto mais novo do CMS."""
import json,re,html,glob,collections,csv,os,subprocess
A=os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(A,'..','..'))
R=json.load(open('/tmp/w/itens.json')); I=[x['p'] for x in json.load(open('v1/busca/indice.json'))['itens']]
def cfg(f): s=open(f,encoding='utf8').read(); return json.JSONDecoder().raw_decode(s[s.find('const CFG=')+10:])[0]
C={'exploradores':cfg('v1/mini/mini-mapa-v144.js'),'destinos':cfg('v1/mini/mini-mapa-destinos-v88.js'),'aventureiros':cfg('v1/mini/mini-mapa-aventureiros-v4.js')}
REP=cfg('v1/mini/mini-mapa-reportagens-v6.js')
EX=json.loads(subprocess.run(['node','-e',"global.window={};require(process.argv[1]);console.log(JSON.stringify(window.WAS_EXP_MM))",os.path.abspath('v1/site/wasexphistmapas-1.11.0.js')],capture_output=True,text=True,check=True).stdout); C['expedicoes-historicas']=EX
PRE={'destinos':'/destinations/','exploradores':'/explorers/','aventureiros':'/aventureiros-e-exploradores/','expedicoes-historicas':'/historic-expeditions/','sobreviventes':'/survivors/','misterios':'/unsolved-mysteries/','tribunal':'/court-of-history/','perrengues':'/mishaps/','descobertas':'/accidental-discoveries/','radar':'/radar/','filmes':'/films/','galerias':'/galerias/','livros':'/indicacoes-de-literatura/','categorias-guias':'/guias-de-destino/'}
g=lambda p,s,k=1:(re.search(p,s,re.S) or [None]*(k+1))[k] or ''
# endereços que as cópias não trazem
S={}
for f in glob.glob('ferramentas/exploradores/categorias/base*.json'):
    for i,e in json.load(open(f)).items(): S[i]=e['s']
S.update({'6b1ed4726ee1c43ca5373384':'citadelle-laferriere','6b09c5b160f2e2fa476e6aae':'cape-chelyuskin','6b09c09245fc8373ae51f037':'northeast-passage','6b09bc229f2f2472f52252fd':'murmansk'})
def primeiro(c): return c[0] if isinstance(c,list) else c
for i,e in R['expedicoes-historicas'].items():
    b=e['L']['pt']['corpo']
    if 'data-mm' in b: S[i]=next(s for s in('sodebo','artemis-ii','apollo-10') if s+'-mapa' in b); continue
    t=html.unescape(re.sub('<[^>]+>',' ',b)).lower()
    S[i]=max(EX,key=lambda k:sum((p[2]['pt'] if isinstance(p[2],dict) else p[2]).lower() in t for p in primeiro(EX[k])['pts'])/len(primeiro(EX[k])['pts']))
for v in R.values():
    for i,e in v.items(): e['slug']=S.get(i,e['slug'])
def pag(col,e,l='pt'):
    t=(e['L'].get(l) or {}).get('corpo') or ''; c0=C.get(col,{}).get(e['slug']); c00=primeiro(c0) if c0 else {}; c00=c00 if isinstance(c00,dict) else {}; k=0; out=[]
    for f in re.findall(r'<figure\b.*?</figure>',t,re.S):
        ab=f[:f.find('>')+1]; cls=g(r'class=(["\'])(.*?)\1',ab,2).split(); im=g(r'(<img\b[^>]*>)',f); src=g(r'\bsrc=(["\'])(.*?)\1',im,2)
        nome=re.sub(r'^[0-9a-f]{24}_','',src.split('/')[-1]); svg=nome.endswith('.svg')
        sel=bool({'ds-fig-map','dw-fig-map'}&set(cls)) or (c00.get('figsvg') and 'dw-fig' in cls and svg and 'mapa' in nome) or (c00.get('figtall') and 'ds-fig-tall' in cls)
        if not(sel or svg): continue
        c=None; est='so-desenho'
        if sel:
            i=k;k+=1; c=c0[i] if isinstance(c0,list) and i<len(c0) else (c0 if i==0 and not isinstance(c0,list) else None)
            if c=='oculta': est='oculta'; c=None
            elif 'data-mm' in ab:
                try: c=json.loads(html.unescape(g(r'data-mm=(["\'])(.*?)\1',ab,2)))
                except ValueError: c={'pts':[],'quebrado':1}
                est='was'
            elif c: est='was'
        historico=nome.startswith(('rondon-roosevelt-mapa-1914','vb-xingu-modis'))
        out.append(dict(est='historico' if historico else est,des=(svg or 'mapa' in nome) and not historico,nome=nome,src=src,alt=html.unescape(g(r'\balt=(["\'])(.*?)\1',im,2)),cfg=c))
    return out
ROTA='caminho do trekking e as rotas ao cume|trilha de Pokhara ao campo-base do Annapurna|trekking de Skardu a Concordia e saída por Hushe|trekking de Lukla a Gokyo, Renjo La e Thame|circuito de Darbang a Marpha e trilha do Kali Gandaki|trekking de Skardu a Concordia e saída por Hushe|trekking de Skardu a Concordia e saída por Hushe; Paiju e Urdukas|trekking de Taplejung aos dois campos-base; Kambachen, Lhonak e Tseram|trekking de Lukla a Chhukung|trekking de Tumlingtar ao campo-base|circuito de Arughat a Dharapani; vale de Tsum|caminhos a Fairy Meadows e ao campo-base Rupal|caminhadas de Thredbo e Charlotte Pass; Rawson Pass, lago Cootapatamba e Blue Lake|rota normal; geleira Branscomb|Rutas 31 e 60 e refúgio Tejos|caminhada da estrada 20 por Ban Đoòng e Hang Én|traçado das trilhas dos dois parques|voo de helicóptero desde Timika'.split('|')
FALTA=dict(zip('mount-everest annapurna-i broad-peak cho-oyu dhaulagiri gasherbrum-i k2 kangchenjunga lhotse makalu manaslu nanga-parbat mount-kosciuszko vinson-massif ojos-del-salado hang-son-doong iguazu-national-park carstensz-pyramid'.split(),[('rota',x) for x in ROTA]))
FALTA.update({k:('lugar',v) for k,v in {'caves-of-drach':'Sa Coma, s’Illot, Cala Anguila, Cala Varques','blue-grotto-capri':'Villa Jovis, Sorrento, Punta Campanella','frasassi-caves':'rios Sentino e Esino, Sassoferrato, Serra San Quirico','eisriesenwelt':'rio Salzach, Tennengebirge','skocjan-caves':'rio Reka, Famlje','waitomo-caves':'Glowworm Cave, Aranui','mammoth-cave':'rios Green e Nolin, Diamond Caverns','carlsbad-caverns':'estrada US 62/180','banff-national-park':'estradas Trans-Canada e Bow Valley Parkway','manu-national-park':'estrada de Cusco a Atalaya','aleutian-islands':'Atka','valdes-peninsula':'Punta Cantor','ss-thistlegorm':'Ras Mohammed','santorini-volcano':'Nea Kameni','cape-horn':'canal Beagle, ilha Navarino','jules-dumont-durville':'Milos, Vanikoro','john-rae':'Churchill'}.items()})
L=[]; res=collections.defaultdict(collections.Counter)
def linha(tipo,pagina,sit,des='',onde='',pts='',lin='',falta='',lote='',obs=''): L.append([tipo,pagina,sit,des,onde,pts,lin,falta,lote,obs])
SVGREPO=lambda n:os.path.exists('v1/exploradores/mapas/'+n)
for col in PRE:
    pub={p for p in I if p.startswith(PRE[col])}; vistos=set()
    for i,e in sorted(R[col].items(),key=lambda x:x[1]['slug']):
        p=PRE[col]+e['slug']
        if p not in pub and e['slug']!='leonardo-papini': continue
        if p in vistos: continue
        vistos.add(p); F=pag(col,e); res[col]['paginas lidas']+=1
        des=[f for f in F if f['des']]; was=[f for f in F if f['est']=='was']; so=[f for f in des if f['est']=='so-desenho']
        if was: res[col]['com mapa da WAS']+=1
        if len(was)>1: res[col]['com 2 mapas da WAS']+=1
        if was and not des: res[col]['WAS sem desenho']+=1
        if not des: continue
        sit='só desenho' if so and not was else 'os dois' ; res[col]['com desenho']+=1; res[col][sit]+=1; res[col]['desenhos']+=len(des)
        fa=FALTA.get(e['slug'])
        if sit=='os dois':
            res[col]['interativo com tudo o que se conferiu' if not fa else 'falta '+fa[0]]+=1
        lote='1' if sit=='só desenho' else '2' + (' e 3' if fa else '') + (' e 4' if len(was)>1 else '')
        linha(col,p,sit,'; '.join(f['nome'] for f in des),'; '.join(sorted({'Worker' if 'workers.dev' in f['src'] else 'Webflow' for f in des})),sum(len(f['cfg']['pts']) for f in was) if was else '',sum(len(f['cfg'].get('lin',[])) for f in was) if was else '',f'{fa[0]}: {fa[1]}' if fa else '',lote,
              ('mini-mapa-aventureiros-v5 já feito em 26/12, com a figura vazia' if e['slug']=='leonardo-papini' else 'pontos e rotas já estão no gerador' if sit=='só desenho' else 'dois mapas da WAS na página: juntar num só' if len(was)>1 else 'comparado com o SVG' if any(SVGREPO(f['nome']) for f in des) else 'comparado só com a descrição do desenho'))
    res[col]['no indice']=len(pub); f=pub-vistos-{PRE[col].rstrip('/')}
    if col=='exploradores':
        for p in sorted(f):
            if p.endswith(('lincoln-ellsworth','jacques-piccard')): linha(col,p,'os dois','(texto novo não está nas cópias)','',len(primeiro(C[col][p.split('/')[-1]])['pts']),len(primeiro(C[col][p.split('/')[-1]]).get('lin',[])),'','2','situação deduzida pela tabela do mini-mapa v144'); res[col].update({'com desenho':1,'os dois':1,'com mapa da WAS':1,'desenhos':1,'interativo com tudo o que se conferiu':1,'deduzidas':1})
    res[col]['sem copia']=len(f)
NOMES={'aeropostale':'aero-mapa-rotas','portuguese-navigators':'nav-mapa-viagens','brejoes-connection':'brj-mapa-regiao; brj-mapa-conexao','pantanal-fires-2020':'ipn-mapa-fogo','inuit':'inu-mapa-terras','world-by-land':'mpt-mapa-voltas; mpt-mapa-latitude70','northeast-greenland':'grl-mapa-territorio; grl-mapa-expedicoes','northwest-passage':'pnw-mapa-rotas; pnw-mapa-franklin','the-leap':'salto-mapa-svalbard; salto-mapa-artico','pantanal':'pnt-mapa-pantanal; pnt-mapa-historia','polar-route':'rp-mapa-caminho; rp-mapa-travessia','socotra':'socotra-mapa-ilha; socotra-mapa-regiao','yellowstone':'ysr-mapa-ponto-quente; ysr-mapa-caldeira; ysr-mapa-expedicoes','antarctica':'ant-mapa-continente; ant-mapa-polo; ant-mapa-endurance'}
for s,c in REP.items():
    m=[x for x in c if isinstance(x,dict)]; linha('reportagens','/world/'+s,'os dois',NOMES[s],'Webflow',sum(len(x['pts']) for x in m),sum(len(x.get('lin',[])) for x in m),'','2','só pela tabela do mini-mapa e pelos nomes dos arquivos: o corpo não está no repositório')
for s,n in (('cambridge-bay','cb-mapa'),('costa-rica','cr-mapa')):
    x=primeiro(C['exploradores'][s]); linha('reportagens','/world/'+s,'os dois',n,'Webflow',len(x['pts']),len(x.get('lin',[])),'','2','mini-mapa v68 no rodapé da página; varredura de 15/12 na FILA-TRABALHO.md')
# ficam: históricos e de referência
for l in open(os.path.join(A,'ficam.tsv'),encoding='utf8'):
    if l.strip() and l[0]!='#': t,p,d,o=l.rstrip('\n').split('\t'); linha(t,p,'fica' if not o.startswith('?') else 'decidir',d,obs=o.lstrip('?'),lote='-' if not o.startswith('?') else '4')
with open(os.path.join(A,'lista.csv'),'w',newline='',encoding='utf8') as f:
    w=csv.writer(f); w.writerow(['tipo','pagina','situacao','desenho','onde_esta','pontos_no_interativo','rotas_no_interativo','falta_no_interativo','lote','observacao']); w.writerows(L)
for c,v in res.items(): print(c,dict(v))
print(collections.Counter((x[0],x[2]) for x in L)); print('linhas',len(L))
