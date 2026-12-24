"""Lê os destinos publicados (API do CMS, sem abrir páginas) e tira só o que já é público: nome, endereço, meses e legenda dos meses, lugar, coordenada e foto.
Saída: v1/quando/meses-<n>-<língua>.json e ferramentas/servicos/quando/log.txt. Roda no GitHub (quando.yml), todo dia; versão nova de n só quando muda o formato."""
import json,os,re,html,time,urllib.request,urllib.error,collections
TOK=os.environ['WEBFLOW_TOKEN_CMS']; COL=os.environ.get('COL','6b0837c81c01a8c7356ac72e'); N=2 if os.environ.get('N')=='2' else 1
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
log=[]; sai={}; QD=[]
for lg,loc in LOC.items():
    its=[]; o=0
    while True:
        r=api(f'/collections/{COL}/items/live?cmsLocaleId={loc}&limit=100&offset={o}'); its+=r['items']; o+=100
        if o>=r['pagination']['total']: break
        time.sleep(1.1)
    L=[]; sem=[]
    for it in its:
        f=it['fieldData']; b=re.sub(r"class='([^']*)'",r'class="\1"',f.get('corpo') or ''); slug=f.get('slug')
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
        L.append({'s':slug,'n':f['name'],'m':''.join({'hi':'h','mid':'m','lo':'l'}[x] for x in ms),'k':key,'g':kk,'c':[float(pt[1]),float(pt[2])] if pt else None,'f':foto})
    L.sort(key=lambda x:x['s']); sai[lg]=L
    log+=[f'{lg}: {len(its)} publicados, {len(L)} com 12 meses, {len(sem)} sem; sem legenda {sum(not any(x["k"]) for x in L)}; sem foto {sum(not x["f"] for x in L)}; sem coordenada {sum(not x["c"] for x in L)}; sem lugar {sum(not x["g"] for x in L)}']+[f'   {x}' for x in sem]
os.makedirs('v1/quando',exist_ok=True)
if os.environ.get('VER'):
    with open('ferramentas/servicos/quando/sem-meses.txt','w') as g:
        for sl,b in QD:
            t=re.sub(r'\s+',' ',tx(re.sub(r'(<(?:h\d|p|div|li|section|tr|td)[ >])',r' | \1',re.sub(r'<(style|script)[^>]*>.*?</\1>','',b,flags=re.S))))
            ac=[m.start() for m in re.finditer(r'(?i)quando ir|melhor época|quando visitar|melhores meses',t)]
            i=ac[1] if len(ac)>1 else (ac[0] if ac else -1)
            z=re.search(r'>\s*Fev\s*<',b); g.write((b[max(0,z.start()-260):z.start()+160].replace('\n','')+'\n') if z else '')
            g.write(f'### {sl} [{len(ac)}]\n{t[i:i+1300] if i>=0 else t[:150]}\n')
for lg,L in sai.items(): json.dump({'v':1,'d':L},open(f'v1/quando/meses-{N}-{lg}.json','w'),ensure_ascii=False,separators=(',',':'))
open('ferramentas/servicos/quando/log.txt','w').write('\n'.join(log)+'\n'); print('\n'.join(log)[:4000])
