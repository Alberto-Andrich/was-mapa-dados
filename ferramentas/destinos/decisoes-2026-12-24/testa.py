"""Confere a fila: base igual, HTML fechado, menu com destino, 4 línguas com a mesma estrutura, palavras de convite em Elbrus e Asmara."""
import json,gzip,re,os,html.parser,sys
sys.dont_write_bytecode=True
AQUI=os.path.dirname(os.path.abspath(__file__)); B=json.load(gzip.open(AQUI+'/base-cms.json.gz','rt',encoding='utf8'))
Q=json.load(open(AQUI+'/../../cms/fila/seg-decisoes-1.json',encoding='utf8')); ix={(v['id'],v['cmsLocaleId']):k for k,v in B.items()}
V={'img','br','source','hr'}
class P(html.parser.HTMLParser):
    def __init__(s): super().__init__(); s.p=[]; s.e=[]; s.est=[]
    def handle_starttag(s,t,a):
        if t not in V: s.p.append(t)
        s.est.append(t+'.'+str(dict(a).get('class')))
    def handle_endtag(s,t):
        if t in V: return
        if not s.p or s.p.pop()!=t: s.e.append(t)
S={}; erros=0
for i in Q['itens']:
    k=ix[(i['id'],i['cmsLocaleId'])]; h=i['fieldData']['corpo']; p=P(); p.feed(h); ruim=[]
    if p.e or p.p: ruim.append(('html',p.e,p.p))
    ids=re.findall(r'<section id="([^"]+)"',h); nav=re.findall(r'href="#([^"]+)" class="dw-nav-a"',h)
    if set(nav)-set(ids): ruim.append(('menu',set(nav)-set(ids)))
    if len(ids)!=len(set(ids)): ruim.append('ids')
    json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',h,re.S)[1])
    n=h.index('ds-note'); 
    if n>h.index('dw-lead'): ruim.append('aviso depois da abertura')
    d=i['fieldData'].get('descricao-seo','');t=i['fieldData'].get('titulo-seo','')
    if len(d)>160 or len(t)>65: ruim.append(('seo',len(d),len(t)))
    if k.endswith('|es') and re.search(r'\b(usted|[Ll]leve|[Cc]onsulte|[Vv]aya|[Cc]onfirme|[Vv]erifique|[Ff]otograf[ií]e|[Cc]onozca|[Vv]ea)\b',re.sub('<[^>]*>',' ',h)): ruim.append(('usted',re.findall(r'\b(usted|[Ll]leve|[Cc]onsulte|[Vv]aya|[Cc]onfirme|[Vv]erifique|[Ff]otograf[ií]e|[Cc]onozca|[Vv]ea)\b',re.sub('<[^>]*>',' ',h))))
    if k.split('|')[0] in('mount-elbrus','asmara'):
        t=re.sub('<[^>]*>',' ',h)
        x=re.findall(r'[^.]{0,60}(?:rublo|ruble|táxi|taxi|reserv|booking|roteiro|itinerar|itinéraire|melhor época|best time|mejor época|meilleure période|aeroporto|airport|visto\b|visa)[^.]{0,60}',t,re.I); 
        if x: print(k,x)
    S.setdefault(k.split('|')[0],set()).add(tuple(re.sub('strong.None','',e) for e in p.est))
    print(k,len(B[k]['fieldData']['corpo']),'->',len(h),ids if k.endswith('pt') else '',ruim or 'ok'); erros+=len(ruim)
print({s:len(x) for s,x in S.items()},'erros',erros)
