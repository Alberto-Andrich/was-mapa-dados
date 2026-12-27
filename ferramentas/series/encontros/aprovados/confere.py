"""Confere os 15 textos de Encontros e gera ler/<slug>.md. Não usa rede, não publica.
Uso (na raiz do repositório): python3 -B ferramentas/series/encontros/aprovados/confere.py
Mesmas regras de ../textos/confere.py, mais: espaço que não quebra nos números, foto com chave certa, 4 línguas em todo campo."""
import importlib,json,os,re,sys
R=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.abspath(R+'/../../../..'); sys.path[:0]=[R,RAIZ+'/ferramentas/fotos-leves']
from commons import chave
L=['pt','en','es','fr']; N='\u00a0'; CASOS=['goss_dinelli','guillaumet_garcia','sacagawea_cameahwait','crowther_afala','cambridge_bay','gagarin','flinders_baudin','tupaia','ibn_battuta','fram_terra_nova','rondon_nambikwara','apollo_soyuz','mackenzie_vancouver','gondokoro_nilo','lincoln_hall']
IDX={i['p'] for i in json.load(open(RAIZ+'/v1/busca/indice.json'))['itens']}
LIM=(('seo_t',65),('seo_d',160),('resumo',160)); TIPOS={'salvou','mudou a história','improvável','rivais','povos','quase','não terminou bem'}
def arruma(p):
    s=open(p,encoding='utf8').read(); t=re.sub(r' ([:;?!»])(?!//)',N+r'\1',s).replace('« ','«'+N); t=re.sub(r'(?<=\d) (?=\d{3}\b)',N,t)
    if t!=s: open(p,'w',encoding='utf8').write(t)
limpo=lambda x:re.sub('<[^>]+>',' ',x); pal=lambda x:len(limpo(x).split())
hrefs=lambda b:sorted(re.findall(r'href="(/[^"]*)',' '.join(x for _,x in b)))
def confere(d):
    e=[]
    for l in L:
        for k,m in LIM:
            if len(d[k][l])>m: e.append(f'{l} {k} {len(d[k][l])}>{m}')
        if not d['seo_t'][l].endswith('| WAS'): e.append(l+' seo_t sem | WAS')
        b=d['corpo'][l]
        if [t for t,_ in b]!=[t for t,_ in d['corpo']['pt']]: e.append(l+' blocos diferentes do pt')
        if sum(t=='h' for t,_ in b)!=4: e.append(l+' sem quatro partes')
        txt=' '.join([d[k][l] for k in ('nome','resumo','seo_t','seo_d','lead','onde','quando','quem_a','quem_b')]+[x for _,x in b]+[d['foto']['alt'][l],d['foto']['leg'][l]])
        if re.search('[\u2013\u2014]',txt): e.append(l+' travessão')
        for a in hrefs(b)+hrefs([('p',d['lead'][l])]):
            if a not in IDX: e.append('ligação não existe: '+a)
        if hrefs(b)!=hrefs(d['corpo']['pt']): e.append(l+' ligações diferentes do pt')
        for m in re.findall(r'[“«]([^”»]+)[”»]',txt):
            if len(m.split())>=15: e.append(l+' citação longa: '+m[:40])
        for t in ('p','em','strong','a'):
            if len(re.findall(f'<{t}[ >]',txt))!=txt.count(f'</{t}>'): e.append(f'{l} etiqueta {t} aberta')
        for w in ('descobri','discover','découvri'):
            if w in txt.replace('<em>Discovery</em>','').lower(): e.append(f'{l} palavra: {w}')
    n=sum(pal(x) for t,x in d['corpo']['pt'] if t in 'p')+pal(d['lead']['pt'])
    q=n+sum(pal(x) for t,x in d['corpo']['pt'] if t=='n')   # o quadro conta para o mínimo, não para o máximo
    if n>750 or q<500: e.append(f'pt com {n} palavras, {q} com o quadro')
    nums=lambda l:sorted(re.findall(r'\d{4}',limpo(' '.join(x for _,x in d['corpo'][l])+d['lead'][l])))
    for l in L[1:]:
        dif=set(nums('pt'))^set(nums(l))-{'3000','1700','8550','2332','5000'}   # números que só em espanhol vão sem ponto
        if dif: e.append(f'{l} anos diferentes do pt: {sorted(dif)}')
    if d['tipo'] not in TIPOS: e.append('tipo '+d['tipo'])
    for _,u,_ in d['fontes']:
        if not u.startswith('http'): e.append('fonte sem endereço: '+u)
    f=d['foto']; tem=os.path.exists(f"{RAIZ}/v1/{f.get('casa') or 'leves-h/'+f['chave']}-1600.webp")   # casa: foto nossa, fora do Commons
    if not f.get('casa') and chave(f['arquivo'])!=f['chave']: e.append('chave da foto')
    if tem:
        from PIL import Image
        w=Image.open(f"{RAIZ}/v1/{f.get('casa') or 'leves-h/'+f['chave']}-1600.webp").width
        if w!=f['w']: e.append(f"foto: w é {w}")
    if tem==f['pendente']: e.append('foto: trocar pendente')
    for la,lo,*_ in d['mapa']:
        if not(-90<=la<=90 and -180<=lo<=180): e.append('ponto fora do mapa')
    return e,n
md=lambda x:re.sub('</?strong>','**',re.sub('</?em>','*',re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>',r'[\2](\1)',x)))
def ler(d):
    o=[f"# {d['nome']['pt']}",'Gerado por confere.py. Para mudar o texto, edite historias/.','',f"- **Quem:** {d['quem_a']['pt']}; {d['quem_b']['pt']}",f"- **Onde e quando:** {d['onde']['pt']}; {d['quando']['pt']}",f"- **Tipo:** {d['tipo']}",f"- **Endereço proposto:** /encounters/{d['slug']}",'']
    for l in L:
        o+=['---','',f"## [{l}] {d['nome'][l]}",'',f"**Cartão:** {d['resumo'][l]}",'',f"**Título de busca:** {d['seo_t'][l]}",'',f"**Descrição:** {d['seo_d'][l]}",'',md(d['lead'][l]),'']
        for t,x in d['corpo'][l]: o+=[('### ' if t=='h' else '> ' if t in 'nc' else '')+md(x),'']
    o+=['---','','## Fontes','','| Fonte | Sustenta |','|---|---|']+[f'| [{a}]({u}) | {s} |' for a,u,s in d['fontes']]+['','## Pontos para o mapa da WAS','','| Lat | Lon | Lugar | O que é | Fonte |','|---|---|---|---|---|']+[f'| {a} | {b} | {c} | {x} | {f} |' for a,b,c,x,f in d['mapa']]+['','## Imagens','']+[f'- **{a}** {b}' for a,b in d['imagens']]+['']
    os.makedirs(R+'/ler',exist_ok=True); open(f"{R}/ler/{d['slug']}.md",'w',encoding='utf8').write('\n'.join(o))
if __name__=='__main__':
    ruim=0
    for n in CASOS:
        arruma(f'{R}/historias/{n}.py'); d=importlib.import_module('historias.'+n).D; e,k=confere(d); ler(d); ruim+=bool(e)
        print(n,'OK' if not e else e,k,'palavras em pt',{l:(len(d['seo_t'][l]),len(d['seo_d'][l]),len(d['resumo'][l])) for l in L})
    sys.exit(ruim)
