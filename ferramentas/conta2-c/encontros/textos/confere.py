"""Confere os textos de Encontros desta pasta e gera ler/<slug>.md para leitura. Não usa rede, não publica.
Uso: python3 -B ferramentas/conta2-c/encontros/textos/confere.py [nome ...]"""
import importlib,json,os,re,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
L=['pt','en','es','fr']; N='\u00a0'
CASOS=sys.argv[1:] or sorted(f[:-3] for f in os.listdir(R+'/historias') if f.endswith('.py') and f[0]!='_')
V1=os.path.join(R,'../../../../v1')
IDX={i['p'] for i in json.load(open(V1+'/busca/indice.json'))['itens']}
LIMITES=(('seo_t',65),('seo_d',160),('resumo',160))
def arruma(p):
    s=open(p).read(); t=re.sub(r' ([:;?!»])(?!//)',N+r'\1',s).replace('« ','«'+N)
    if t!=s: open(p,'w').write(t)
limpo=lambda x:re.sub('<[^>]+>',' ',x)
palavras=lambda x:len(limpo(x).split())
hrefs=lambda b:sorted(re.findall(r'href="(/[^"]*)',' '.join(x for _,x in b)))
def confere(d):
    e=[]
    for l in L:
        for k,m in LIMITES:
            if len(d[k][l])>m: e.append(f'{l} {k} {len(d[k][l])}>{m}')
        if not d['seo_t'][l].endswith('| WAS'): e.append(l+' seo_t sem | WAS')
        b=d['corpo'][l]
        if [t for t,_ in b]!=[t for t,_ in d['corpo']['pt']]: e.append(l+' blocos diferentes do pt')
        if len([1 for t,_ in b if t=='h'])!=4: e.append(l+' não tem quatro partes')
        txt=' '.join([d[k][l] for k in ('nome','resumo','seo_t','seo_d','lead','onde','quando','quem_a','quem_b')]+[x for _,x in b])
        if re.search('[\u2013\u2014]',txt): e.append(l+' travessão')
        for a in hrefs(b):
            if a not in IDX: e.append('ligação não existe: '+a)
        if hrefs(b)!=hrefs(d['corpo']['pt']): e.append(l+' ligações diferentes do pt')
        if re.search(r'descobri|discovered|descubri|découvri',txt,re.I): e.append(l+' usa descobrir: '+re.search(r'.{0,25}(descobri|discovered|descubri|découvri).{0,15}',txt,re.I)[0])
        for m in re.findall(r'[“«]([^”»]+)[”»]',txt):
            if len(m.split())>=15: e.append(l+' citação longa: '+m[:40])
        for tag in ('p','em','strong','a'):
            if txt.count('<'+tag)-txt.count('<'+tag+'>' if 0 else '</'+tag+'>')!=0: e.append(f'{l} etiqueta {tag} aberta')
    n=sum(palavras(x) for t,x in d['corpo']['pt'] if t!='c')+palavras(d['lead']['pt'])
    if not 550<=n<=750: e.append(f'pt com {n} palavras')
    if len(d['fontes'])<3: e.append('menos de 3 fontes')
    for _,u,_ in d['fontes']:
        if not u.startswith('http'): e.append('fonte sem endereço: '+u)
    for t,x in d['imagens']:
        if t=='TEMOS':
            f=x.split(':')[0].replace('v1/','',1)
            if not os.path.exists(os.path.join(V1,f)): e.append('imagem não achada: '+f)
    for la,lo,*_ in d['mapa']:
        if not(-90<=la<=90 and -180<=lo<=180): e.append('ponto fora do mapa')
    return e,n
def md(x): 
    x=re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>',r'[\2](\1)',x)
    return re.sub('</?strong>','**',re.sub('</?em>','*',x))
def ler(d):
    o=[f"# {d['nome']['pt']}",'Gerado por confere.py. Para mudar o texto, edite o arquivo em historias/.','',
       f"- **Quem:** {d['quem_a']['pt']}; {d['quem_b']['pt']}",f"- **Onde e quando:** {d['onde']['pt']}; {d['quando']['pt']}",f"- **Tipo:** {d['tipo']}"+(' · WAS' if d['was'] else ''),f"- **Endereço proposto:** /encounters/{d['slug']}",'']
    for l in L:
        o+=['---','',f"## [{l}] {d['nome'][l]}",'',f"**Cartão:** {d['resumo'][l]}",'',f"**Título de busca:** {d['seo_t'][l]}",'',f"**Descrição:** {d['seo_d'][l]}",'',md(d['lead'][l]),'']
        for t,x in d['corpo'][l]: o+=[('### ' if t=='h' else '> ' if t in 'nc' else '')+md(x),'']
    o+=['---','','## Fontes (abertas em 27/12/2026)','','| Fonte | Sustenta |','|---|---|']+[f'| [{a}]({u}) | {s} |' for a,u,s in d['fontes']]
    o+=['','## Pontos para o mapa da WAS','','| Lat | Lon | Lugar | O que é | Fonte |','|---|---|---|---|---|']+[f'| {a} | {b} | {c} | {x} | {f} |' for a,b,c,x,f in d['mapa']]
    o+=['','## Imagens','']+[f'- **{a}** {b}' for a,b in d['imagens']]+['','## Notas para a redação','']+['- '+x for x in d.get('notas',[])]+['']
    os.makedirs(R+'/ler',exist_ok=True); open(f"{R}/ler/{d['slug']}.md",'w').write('\n'.join(o))
if __name__=='__main__':
    ruim=0
    for n in CASOS:
        p=f'{R}/historias/{n}.py'; arruma(p); d=importlib.import_module('historias.'+n).D
        e,k=confere(d); ler(d); ruim+=bool(e)
        print(n,'OK' if not e else e,k,'palavras em pt',{l:palavras(' '.join(x for _,x in d['corpo'][l])) for l in L})
    sys.exit(ruim)
