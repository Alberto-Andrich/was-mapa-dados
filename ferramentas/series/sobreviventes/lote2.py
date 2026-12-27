"""Sobreviventes, lote 2 (27/12/2026): 6 histórias da Conta 2 C. Guia: LEIA-LOTE2.md. Não faz rede, não publica. Na raiz do repositório:
  python3 -B ferramentas/series/sobreviventes/lote2.py confere    -> regras da Conta 2 C sobre estas cópias, chaves das fotos e lista das fotos que já chegaram
  python3 -B ferramentas/series/sobreviventes/lote2.py modelo     -> monta as 4 línguas de cada uma em modelo-fila-lote2.json, com __ID_<slug>__ no lugar do id
  python3 -B ferramentas/series/sobreviventes/lote2.py corta grafton 0.02,0.02,0.98,0.93   -> recorta a foto já baixada (x0,y0,x1,y1 em frações), grava -1600 e -800 e troca a chave na história
  python3 -B ferramentas/series/sobreviventes/lote2.py reserva kodayu 1   -> troca a abertura pela reserva 1 (a abertura vira reserva)
  python3 -B ferramentas/series/sobreviventes/lote2.py ids        -> lê ids-lote2.json, põe os ids nas histórias e grava ferramentas/cms/fila/sobreviventes-lote2.json (para se faltar algo)"""
import importlib,json,os,re,subprocess,sys,tempfile
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../..'); S=os.path.dirname(A)
sys.path[:0]=[S,R+'/ferramentas/fotos-leves']
from commons import chave
CASOS=['jessop','polaris','wager','grafton','karluk','kodayu']   # a ordem da lista: a hora de cada história segue esta
COL='6b2c800d7b43ded2a36bdc8b'; FOTOS=R+'/v1/leves-h/'
def le(n):
    m='sobreviventes.'+n; sys.modules.pop(m,None); importlib.invalidate_caches(); return importlib.import_module(m).D
def arq(n): return f'{A}/{n}.py'
def troca(n,a,b):
    t=open(arq(n),encoding='utf8').read(); assert t.count(a)==1,(n,a,t.count(a)); open(arq(n),'w',encoding='utf8').write(t.replace(a,b))
def falta(d): return [x for x in (f"{d['foto']['chave']}-{w}.webp" for w in (1600,800)) if not os.path.exists(FOTOS+x)]
def largura(d):
    from PIL import Image
    with Image.open(FOTOS+d['foto']['chave']+'-1600.webp') as i: return i.size
def monta(n,sai):
    r=subprocess.run([sys.executable,'-B',S+'/monta.py','sobreviventes',n,sai],capture_output=True,text=True); assert r.returncode==0,(n,r.stderr[-900:])
    return json.load(open(f'{sai}/serie-{n}.json',encoding='utf8'))
def testa(n,q):
    """as 4 línguas, prefixo de língua nas ligações internas, JSON-LD válido e nada pendente"""
    assert q['colecao']==COL and len(q['itens'])==4,n
    d=le(n)
    for l,i in zip(('pt','en','es','fr'),q['itens']):
        f=i['fieldData']; c=f['corpo']; pre='' if l=='pt' else '/'+l
        assert i['id']==d['id'] and f['slug']==d['slug'],(n,l)
        for u in re.findall(r'href="(/[^"]*)"',c): assert (u.startswith(pre+'/') if pre else not re.match('/(en|es|fr)/',u)),(n,l,u)
        assert not re.search(r'PENDENTE|\u2014|\u2013|&(?!amp;|quot;)',re.sub(r'(href|src)="[^"]*"|<script.*?</script>','',c)),(n,l,'pendência, travessão ou & solto')
        j=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',c,re.S)[1]); assert j['datePublished']==d['publicado'] and j['headline']==f['name'],(n,l)
        for t in ('section','div','p','h2','figure','a','em','strong'): assert len(re.findall(f'<{t}[ >]',c))==c.count(f'</{t}>'),(n,l,t)
        assert f['atualizado-em']==f"{d['publicado']}T{d['hora']}:00.000Z",(n,l)
def confere():
    sys.path.insert(0,R+'/ferramentas/conta2-c/sobreviventes'); import confere as C
    horas=[le(n)['hora'] for n in CASOS]; assert horas==sorted(horas,reverse=True) and len(set(horas))==6,horas
    for n in CASOS:
        d=le(n); e=C.confere(d)
        for f in [d['foto']]+d['reservas']:
            if f['chave']!=chave(f['arquivo']) and not f['chave'].endswith('-recorte-was'): e.append('chave errada: '+f['arquivo'])
        x=falta(d); print(n,'OK' if not e else e,'| foto', 'falta baixar' if x else '%dx%d, w na história: %s'%(*largura(d),d['foto'].get('w',1600)),'| id', 'falta' if d['id'].startswith('__') else d['id'])
def modelo():
    its=[]
    with tempfile.TemporaryDirectory() as t:
        for n in CASOS: q=monta(n,t); testa(n,q); its+=q['itens']; print(n,[len(i['fieldData']['corpo']) for i in q['itens']])
    json.dump({'colecao':COL,'itens':its},open(A+'/modelo-fila-lote2.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('modelo-fila-lote2.json:',len(its),'itens')
def corta(n,cx):
    from PIL import Image
    d=le(n); f=d['foto']; k0=chave(f['arquivo']); k=k0+'-recorte-was'; x0,y0,x1,y1=[float(v) for v in cx.split(',')]
    im=Image.open(f'{FOTOS}{k0}-1600.webp').convert('RGB'); im=im.crop((round(x0*im.width),round(y0*im.height),round(x1*im.width),round(y1*im.height)))
    im.save(f'{FOTOS}{k}-1600.webp','WEBP',quality=85,method=6)
    im.resize((800,round(im.height*800/im.width)),Image.LANCZOS).save(f'{FOTOS}{k}-800.webp','WEBP',quality=80,method=6) if im.width>800 else im.save(f'{FOTOS}{k}-800.webp','WEBP',quality=80,method=6)
    t=open(arq(n),encoding='utf8').read(); i=t.index("'foto':{"); j=t.index("'reservas'",i); b=t[i:j]
    b=re.sub(r"'chave':'[^']+'",f"'chave':'{k}'",b,count=1); b=re.sub(r"'w':\d+,",'',b,count=1); b=b.replace("'chave':",f"'w':{im.width},'chave':",1)
    open(arq(n),'w',encoding='utf8').write(t[:i]+b+t[j:]); print(n,'recorte',im.size,k,'| OLHAR a foto; para outro corte, rodar de novo')
def reserva(n,i):
    d=le(n); a,b=d['foto'],d['reservas'][i-1]; t=open(arq(n),encoding='utf8').read()
    p=t.index("'foto':{"); q=t.index("'lead':{",p)
    t=t[:p]+"'foto':"+repr(b)+",\n'reservas':"+repr([a if k==i-1 else r for k,r in enumerate(d['reservas'])])+",\n"+t[q:]
    open(arq(n),'w',encoding='utf8').write(t); assert le(n)['foto']==b; print(n,'abertura agora:',b['arquivo'],b['chave'])
def ids():
    I=json.load(open(A+'/ids-lote2.json',encoding='utf8')); ds={n:le(n) for n in CASOS}; q={d['slug'] for d in ds.values()}
    assert set(I)==q,('slugs',set(I)^q); assert all(re.fullmatch('[0-9a-f]{24}',v) for v in I.values()) and len(set(I.values()))==6,'há id vazio, errado ou repetido em ids-lote2.json'
    x={n:falta(d) for n,d in ds.items() if falta(d)}; assert not x,('falta foto em v1/leves-h',x)
    for n,d in ds.items(): assert largura(d)[0]==d['foto'].get('w',1600),(n,'pôr na foto o w certo:',largura(d)[0])
    for n,d in ds.items():
        if d['id']!=I[d['slug']]: troca(n,f"'id':'{d['id']}'",f"'id':'{I[d['slug']]}'")
    its=[]
    with tempfile.TemporaryDirectory() as t:
        for n in CASOS: q=monta(n,t); testa(n,q); its+=q['itens']
    s=json.dumps({'colecao':COL,'itens':its},ensure_ascii=False); assert '__ID_' not in s
    open(R+'/ferramentas/cms/fila/sobreviventes-lote2.json','w',encoding='utf8').write(s); print('fila pronta: ferramentas/cms/fila/sobreviventes-lote2.json,',len(its),'gravações')
if __name__=='__main__':
    c=sys.argv[1:] or ['?']
    {'confere':confere,'modelo':modelo,'ids':ids,'corta':lambda:corta(c[1],c[2]),'reserva':lambda:reserva(c[1],int(c[2]))}.get(c[0],lambda:print(__doc__))()
