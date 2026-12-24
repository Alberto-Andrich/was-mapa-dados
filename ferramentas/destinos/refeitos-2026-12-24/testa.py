"""Confere as duas filas contra a base do CMS. Não julga se o fato está certo. Uso: python3 -B testa.py"""
import json,gzip,re,sys
from html.parser import HTMLParser
from segs import segs
B=json.load(gzip.open('base-cms.json.gz','rt',encoding='utf8'));IX={(v['id'],v['cmsLocaleId']):k for k,v in B.items()};E=[]
VOID={'img','br','hr','input','meta','link','source'}
class H(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.p=[];s.e=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.p.append(t)
    def handle_endtag(s,t):
        if t in VOID: return
        if s.p and s.p[-1]==t: s.p.pop()
        else: s.e.append(t)
ld=lambda x:re.findall(r'<script type=.application/ld\+json.>(.*?)</script>',x,re.S)
def num(t): return sorted(re.sub(r'\D','',n) for n in re.findall(r'\d[\d.,\xa0 ]*\d|\d',re.sub(r'(\d)(?:[:h]|\xa0h\xa0| h )(\d\d)\b',r'\1\2',t)))
for p in('seg-prazos-1','refeitos-1'):
    d=json.load(open(f'../../cms/fila/{p}.json',encoding='utf8')); V={}
    for i in d['itens']:
        k=IX[(i['id'],i['cmsLocaleId'])]; assert k not in V; V[k]=i['fieldData']; a,b=B[k]['fieldData']['corpo'],i['fieldData']['corpo']
        h=H(); h.feed(b)
        if h.p or h.e: E.append((k,'tags',h.p,h.e))
        q=re.findall(r'\bid="([^"]+)"',b)
        if len(q)!=len(set(q)): E.append((k,'id repetido'))
        for j in ld(b): json.loads(j)
        if p=='seg-prazos-1' and ld(a)!=ld(b): E.append((k,'ld'))
        if p=='refeitos-1':
            for r in(r'<figure class="ds-hero">.*?</figure>',r'<section id="mapa".*?</section>',r'<section id="relacionados".*?</section>',r'<div class="dw-nav">.*?</div>'):
                if re.search(r,a,re.S)[0]!=re.search(r,b,re.S)[0]: E.append((k,'mudou',r))
            if ld(a)[0].replace('2026-12-17','2026-12-24')!=ld(b)[0]: E.append((k,'ld'))
            c=lambda x:set(re.findall(r'class="([^"]+)"',x))
            if c(b)-c(a)-{'ds-m-lo','ds-key-lo'}: E.append((k,'classe nova',c(b)-c(a)))
        T=' '.join(x[2] for x in segs(b))
        if k.endswith('|es'):
            for m in re.finditer(r'\b(usted|ustedes|confirme|consulte|lleve|escriba|pregunte|evite)\b',T): print('?es',k,T[max(0,m.start()-40):m.end()+20])
        if re.search(r'  (?!·)|\*\*|“”| ,| \.(?!\w)',re.sub(r'\s+·\s+',' · ',T)): print('?tipografia',k,re.findall(r'.{15}(?:  |\*\*| ,| \.).{10}',re.sub(r'\s+·\s+',' · ',T))[:3])
        if '—' in T.replace('–',''): print('?travessão',k)
    for s in sorted({k.split('|')[0] for k in V}):
        S={l:[x[2] for x in segs(V[s+'|'+l]['corpo'])] for l in('pt','en','es','fr') if s+'|'+l in V}
        if len({len(x) for x in S.values()})>1: E.append((s,'desalinhado',{l:len(x) for l,x in S.items()})); continue
        if p=='refeitos-1':
            for j,t in enumerate(S['pt']):
                for l in('en','es','fr'):
                    if num(t)!=num(S[l][j]): print('?num',s,l,j,set(num(t))^set(num(S[l][j])),t[:70])
print('erros',len(E)); [print(*e) for e in E]; sys.exit(bool(E))
