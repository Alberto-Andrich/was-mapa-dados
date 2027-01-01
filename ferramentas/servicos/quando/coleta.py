"""Lê os destinos publicados (API do CMS, sem abrir páginas) e tira só o que já é público: nome, endereço, meses e legenda dos meses, lugar, coordenada e foto.
Saída: v1/quando/meses-<n>-<língua>.json e ferramentas/servicos/quando/log.txt. Roda no GitHub (quando.yml), todo dia; versão nova de n só quando muda o formato."""
import json,os,re,html,time,urllib.request,urllib.error,collections
TOK=os.environ['WEBFLOW_TOKEN_CMS']; COL=os.environ.get('COL','6b0837c81c01a8c7356ac72e'); N=3  # 24/12/2026: meses-3, sem os lugares desaconselhados (todo guia que virar 'não vá' entra em FORA)
FORA=set('altai-mountains-belukha band-e-amir-national-park belovezhskaya-pushcha-national-park burkina-faso bwindi-mountain-gorillas cameroon canaima-national-park cape-chelyuskin carpathian-national-nature-park carstensz-pyramid central-african-republic chad citadelle-laferriere erta-ale inle-lake kamchatka-volcanoes kizhi-island-karelia kola-superdeep-borehole koutammakou lake-baikal lalibela lena-pillars libya lut-desert mali mesopotamian-marshes mount-elbrus mount-nyiragongo mount-paektu mount-roraima murmansk niger nigeria northeast-passage palmyra putorana-plateau qadisha-valley rusizi-national-park rwenzori-mountains simien-mountains socotra somalia south-sudan sudan tassili-n-ajjer-national-park virunga-national-park western-sahara wrangel-island yemen'.split())
# 1/1/2027: lugar sem visita de viajante não entra em "Para onde ir" (o Denman aparecia na home em janeiro)
FORA|=set('denman-glacier guaricana-national-park alto-cariri-national-park campos-ferruginosos-national-park juruena-national-park serra-do-pardo-national-park mapinguari-national-park campos-amazonicos-national-park acari-national-park nascentes-do-lago-jari-national-park pacaas-novos-national-park serra-da-cutia-national-park jamanxim-national-park rio-novo-national-park'.split())
ESCONDE=set('mariposa-monarca barranca-del-cobre asmara old-havana hegra-alula tai-national-park'.split())
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
def api(p):
    for t in range(7):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://api.webflow.com/v2'+p,headers={'Authorization':'Bearer '+TOK,'accept':'application/json'}),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code==429 or e.code>=500: time.sleep(10*(t+1)); continue
            raise SystemExit(f'{p}: {e.code} {e.read()[:300]}')
    raise SystemExit('muitas tentativas')
tx=lambda s: html.unescape(re.sub(r'<[^>]+>','',s)).replace('\xa0',' ').strip()
log=[]; sai={}; QD=[]; FOTO={}; CONT={}; CAT=collections.Counter()
DP=json.load(open('v1/alerta/destinos-paises.json'))['d']; PN=json.load(open('v1/alerta/paises.json'))['p']; AL=json.load(open('v1/alerta/alertas.json'))['paises']
LEV={}
for x in os.listdir('v1/leves'):
    i=x.split('_')[0]
    if x.endswith('.webp') and (i not in LEV or '-960' in x): LEV[i]=x
GER={'melhor época','best time','mejor época','meilleure période','best season','mejor temporada','meilleure saison','meilleure époque'}
for lg,loc in LOC.items():
    its=[]; o=0
    while True:
        r=api(f'/collections/{COL}/items/live?cmsLocaleId={loc}&limit=100&offset={o}'); its+=r['items']; o+=100
        if o>=r['pagination']['total']: break
        time.sleep(1.1)
    L=[]; sem=[]
    for it in its:
        f=it['fieldData']; b=re.sub(r"class='([^']*)'",r'class="\1"',f.get('corpo') or ''); slug=f.get('slug')
        if slug in FORA: continue
        ms=re.search(r'<div class="ds-months">(.*?)</div>\s*</div>',b,re.S); ms=re.findall(r'ds-m-(hi|mid|lo)',b[ms.start():ms.end()]) if ms else []
        if len(ms)!=12: sem.append((slug,len(ms),len(b))); (lg=='pt') and QD.append((slug,b)); continue
        q=b[b.index('ds-months'):]; k=re.search(r'<p class="dw-small">(.*?ds-key.*?)</p>',q,re.S); key=['','','']
        if k:
            for c,t in re.findall(r'<span class="ds-key-(hi|mid|lo)">[^<]*</span>(.*?)(?=<span class="ds-key|$)',k[1],re.S): key[['hi','mid','lo'].index(c)]=tx(t).strip(' ·')
        kk=re.search(r'<div class="dw-kicker">(.*?)</div>',b,re.S); kk=[x.strip() for x in tx(kk[1]).split('·')][1:] if kk else []
        pt=re.search(r'"pts":\s*\[\s*\[\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)',html.unescape(b))
        foto=f.get('foto-de-compartilhamento-worker') or ''
        if not foto:
            w=re.search(r'src="(https://was-mapa-dados[^"]+?\.(?:webp|jpg))"',b); foto=w[1] if w else ''
        foto=foto.split('.workers.dev/')[-1] if 'workers.dev/' in foto else ''
        if not foto:
            for i in re.findall(r'[0-9a-f]{24}',json.dumps([v for k,v in f.items() if isinstance(v,dict) and 'icone' not in k])+b):
                if i in LEV: foto='v1/leves/'+LEV[i]; break
        if foto: FOTO.setdefault(slug,foto)
        ps=DP.get(slug,[]); al=max([AL.get(c,0) for c in ps] or [0])
        if lg=='pt':
            CONT.setdefault(f.get('continente'),collections.Counter())[kk[-1] if kk else '']+=1
            for c in (f.get('categorias') or '').split(','): CAT[c.strip()]+=1
        n,_,sub=f['name'].partition(' — '); L.append({'s':slug,'n':n,'t':sub,'r':f.get('continente'),'p':[PN[c]['n'][list(LOC).index(lg)] for c in ps if c in PN],'a':1 if al>=3 or slug in ESCONDE else 0,'m':''.join({'hi':'h','mid':'m','lo':'l'}[x] for x in ms),'k':'' if key[0].lower() in GER else key[0],'x':key[2]})
    L.sort(key=lambda x:x['s']); sai[lg]=L
    log+=[f'{lg}: {len(its)} publicados, {len(L)} com 12 meses, {len(sem)} sem; sem foto {[x["s"] for x in L if x["s"] not in FOTO]}; em alerta máximo {[x["s"] for x in L if x["a"]]}']+[f'   {x}' for x in sem]
log+=[str({k:v.most_common(3) for k,v in CONT.items()}),str(CAT.most_common(60))]
RG={}
for k,v in CONT.items():
    n=next((a for a,_ in v.most_common(12) if a in ('Europa','África','Ásia','América do Sul','Oceania','América Central e Caribe','América Central','América do Norte','Antártida')),'?'); RG[k]={'Europa':'eu','África':'af','Ásia':'as','América do Sul':'sa','Oceania':'oc','América Central e Caribe':'ca','América Central':'ca','América do Norte':'na','Antártida':'an'}.get(n,'?')
for L in sai.values():
    for x in L: x['r']=RG.get(x['r'],'?')
os.makedirs('v1/quando/f',exist_ok=True)
from PIL import Image,ImageOps
ok=set()
for sl,fo in FOTO.items():
    d=f'v1/quando/f/{sl}.webp'
    if not os.path.exists(d) and os.path.exists(fo):
        try: ImageOps.fit(Image.open(fo).convert('RGB'),(480,300)).save(d,quality=72,method=6)
        except Exception as e: log.append(f'foto {sl}: {e}')
    if os.path.exists(d): ok.add(sl)
log.append(f'miniaturas {len(ok)}')
for L in sai.values():
    for x in L: x['f']=1 if x['s'] in ok else 0
if os.environ.get('VER'):
    with open('ferramentas/servicos/quando/sem-meses.txt','w') as g:
        for sl,b in QD:
            t=re.sub(r'\s+',' ',tx(re.sub(r'(<(?:h\d|p|div|li|section|tr|td)[ >])',r' | \1',re.sub(r'<(style|script)[^>]*>.*?</\1>','',b,flags=re.S))))
            ac=[m.start() for m in re.finditer(r'(?i)quando ir|melhor época|quando visitar|melhores meses',t)]
            i=ac[1] if len(ac)>1 else (ac[0] if ac else -1)
            z=re.search(r'>\s*Fev\s*<',b); g.write((b[max(0,z.start()-260):z.start()+160].replace('\n','')+'\n') if z else '')
            g.write(f'### {sl} [{len(ac)}]\n{t[i:i+1300] if i>=0 else t[:150]}\n')
for lg,L in sai.items(): json.dump({'v':N,'dia':time.strftime('%Y-%m-%d'),'d':L},open(f'v1/quando/meses-{N}-{lg}.json','w'),ensure_ascii=False,separators=(',',':'))
open('ferramentas/servicos/quando/log.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log)[:4000])
