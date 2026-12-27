"""O Tribunal da História: da saida/*.json até a fila do CMS, com as fotos (24/12/2026). Guia: APLICAR.md. Não faz rede, não publica.
Uso (na raiz do repositório): python3 -B ferramentas/tribunal/fila.py ...
  preparar                 -> criar-itens.json, ids-vazio.json, modelo-fila.json (com __ID_slug__), fotos/lista.txt e fotos/consultas.txt
  licencas                 -> confere autor, licença e tamanho em ferramentas/buscar-commons/resultados.json
  par                      -> junta as duas fotos do primeiro voo em v1/leves-h/tribunal-voo-par-{1600,800}.webp
  ids <ids.json> [saida] [caso,caso]  -> troca os marcadores e grava ferramentas/cms/fila/tribunal-1.json (para se faltar algo). Com a lista de casos, a fila sai só com eles
Colocar um caso novo: casos/, CASOS em monta.py e FOTOS em fotos_casos.py."""
import importlib.util,json,os,re,sys,urllib.parse
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../..'); sys.path[:0]=[A,R+'/ferramentas/fotos-leves']
import monta
from fotos_casos import FOTOS
def modulo(n,c):
    s=importlib.util.spec_from_file_location(n,c); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
SER=modulo('series_monta',R+'/ferramentas/series/monta.py')   # línguas, endereços e assinatura iguais aos das duas séries
L,LOC,PRE,W,esc=SER.L,SER.LOC,SER.PRE,SER.W,SER.esc
PUB='2026-12-24'   # data dos 6 primeiros casos; os novos vão em PUBS
PUBS={n:'2026-12-27' for n in ('vinland','cabral','antartica1820','bonatti','scott','nilo','machupicchu','evolucao','voltaaomundo','pirireis','gusmao','cerrotorre','mapavinland','primeirosamericanos')}
def pub(n): return PUBS.get(n,PUB)
# data de publicação; caso revisto depois: ATUAL[caso]='2027-..'
ATUAL={}   # os minutos de atualizado-em seguem a ordem de CASOS: a entrada mostra o mais novo primeiro e, no mesmo dia, essa ordem (Brasil abre)
HORA={'primeirosamericanos':'T17:21:00.000Z','mapavinland':'T17:20:00.000Z'}   # caso que entra depois, no mesmo dia: vai para o alto (Alberto: sempre os 3 últimos)
def le(c): return json.load(open(c,encoding='utf8'))
def grava(c,o): open(c,'w',encoding='utf8').write(json.dumps(o,ensure_ascii=False,indent=1)); print('gravado',os.path.relpath(c,R))
def djb2(s):   # mesma regra de fotos-leves/commons.py
    h=5381; b=s.encode('utf-16-le')
    for i in range(0,len(b),2): h=((h*33)^(b[i]|(b[i+1]<<8)))&0xFFFFFFFF
    return format(h,'x')
def chave(f):
    n=urllib.parse.unquote(f).replace(' ','_'); return re.sub(r'[^A-Za-z0-9_-]','_',re.sub(r'\.[A-Za-z0-9]+$','',n))[:60]+'-'+djb2(n)
def kfoto(n): f=FOTOS[n]; return f.get('chave') or chave(f['arquivo'])
def arquivos(n): f=FOTOS[n]; return f.get('par') or [f['arquivo']]
def largura(k):
    p=f'{R}/v1/leves-h/{k}-1600.webp'
    if not os.path.exists(p): return 1600
    from PIL import Image
    return Image.open(p).width
def corpo(n,o,l):
    """corpo do caso + abertura com foto + etiqueta da balança + assinatura + dados estruturados, no formato das séries"""
    f=FOTOS[n]; k=kfoto(n); u=W+k; x=o['linguas'][l]; c=x['corpo']
    assert c.startswith('<div class="dw-wrap">') and c.endswith('</div>'),(n,l,'corpo fora do formato')
    com=['https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(a.replace(' ','_')) for a in arquivos(n)]
    nome=['Wikimedia Commons'] if len(com)==1 else ['Wikimedia Commons (1)','Wikimedia Commons (2)']
    lig=' · '.join(f'<a href="{a}" class="dw-link" target="_blank" rel="noopener">{b}</a>' for a,b in zip(com,nome))
    est=f' style="object-position:{f["pos"]}"' if f.get('pos') else ''
    fig=(f'<figure class="dw-fig rd-abertura"><img src="{u}-1600.webp" srcset="{u}-800.webp 800w, {u}-1600.webp {largura(k)}w" sizes="(max-width:820px) 100vw, 820px" alt="{esc(f["alt"][l])}" class="dw-img" fetchpriority="high"{est}>'
         f'<figcaption class="dw-cap">{f["leg"][l]} {lig}.</figcaption></figure>')
    c=c[len('<div class="dw-wrap">'):-len('</div>')]
    b=o['balanca']; est2={'quase':'todos'}.get(b,b)
    velho=f'<p class="dw-small" data-selo="1"><strong>{monta.BL[l]}</strong> {monta.BAL[b][l]}</p>'
    assert c.count(velho)==1,(n,l,'etiqueta não achada')
    c=c.replace(velho,f'<p class="dw-small sr-linha" data-selo="1"><strong>{monta.BL[l]}</strong> <span class="sr-bal sr-b-{est2}">{monta.BAL[b][l]}</span></p>')
    d={'publicado':pub(n)}
    c+=f'<p class="dw-small">World Adventure Society · {SER.assina(d,l)}</p>'
    org={'@type':'Organization','name':'World Adventure Society'}
    ld={'@context':'https://schema.org','@type':'Article','headline':x['name'],'description':x['descricao-seo'],'image':u+'-1600.webp','datePublished':pub(n),**({'dateModified':ATUAL[n]} if n in ATUAL else {}),'inLanguage':{'pt':'pt-BR'}.get(l,l),
        'mainEntityOfPage':f'https://www.worldadventuresociety.org{PRE[l]}/court-of-history/{o["slug"]}','isPartOf':{'@type':'CollectionPage','name':monta.SERIE[l],'url':f'https://www.worldadventuresociety.org{PRE[l]}/court-of-history'},'author':org,'publisher':org}
    return ('<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">'+fig+c+'</div></section>'
            '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script></div>')
def campos(n,o,l):
    x=o['linguas'][l]; u=W+kfoto(n)+'-1600.webp'
    for k,m in (('titulo-seo',65),('descricao-seo',160),('resumo',300),('frase-do-card',70)): assert 0<len(x[k])<=m,(n,l,k,len(x[k]))
    return {'name':x['name'],'slug':o['slug'],**{k:x[k] for k in ('chapeu','resumo','titulo-seo','descricao-seo','quando','onde','balanca','frase-do-card')},
            'corpo':corpo(n,o,l),'foto-do-worker':u,'foto-de-compartilhamento-worker':u,'atualizado-em':ATUAL.get(n,pub(n))+HORA.get(n,f'T12:{59-monta.CASOS.index(n):02d}:00.000Z')}
def casos():
    """lê saida/ e avisa se ela ficou velha em relação a casos/*.py"""
    o={}
    for n in monta.CASOS:
        o[n]=le(f'{A}/saida/{n}.json'); d=importlib.import_module('casos.'+n).D
        for l in L: assert monta.corpo(d,l)==o[n]['linguas'][l]['corpo'] and d['nome'][l]==o[n]['linguas'][l]['name'],f'saida/{n}.json está velha: rode monta.py todos'
        e=monta.confere(n,d); assert not e,(n,e); assert n in FOTOS,('falta foto em fotos_casos.py',n)
    return o
def marca(s): return f'__ID_{s}__'
def fila(o,ids=None): return [{'id':(ids[x['slug']] if ids else marca(x['slug'])),'cmsLocaleId':LOC[l],'fieldData':campos(n,x,l)} for n,x in o.items() for l in L]
def preparar():
    o=casos()
    grava(A+'/criar-itens.json',{'collection_id':'<COL_T>','request':{'items':[{'allCmsLocales':True,'isDraft':True,'fieldData':{'name':x['linguas']['pt']['name'],'slug':x['slug']}} for x in o.values()]}})
    grava(A+'/ids-vazio.json',{'colecao':'',**{x['slug']:'' for x in o.values()}})
    grava(A+'/modelo-fila.json',{'colecao':'__COLECAO__','itens':fila(o)})
    usa=[a for n in FOTOS if n in o and not (FOTOS[n]['conferida'] and FOTOS[n].get('chave')) for a in arquivos(n)]
    extra=[]   # as outras fotos sugeridas pelos casos: só busca (licença e miniatura), não baixa
    for x in o.values():
        for f in x['fotos_a_conferir']:
            a=f['arquivo']
            if not a.startswith('(') and a not in usa and a not in extra: extra.append(a)
    w=lambda c,t:(open(c,'w',encoding='utf8').write('\n'.join(t)+'\n'),print('gravado',os.path.relpath(c,R),len(t)))
    w(A+'/fotos/lista.txt',usa); w(A+'/fotos/consultas.txt',['intitle:"'+re.sub(r'\.[A-Za-z]+$','',a)+'"' for a in usa+extra])
def licencas():
    r={x['t'].removeprefix('File:'):x for x in le(R+'/ferramentas/buscar-commons/resultados.json')}
    for n in FOTOS:
        for a in arquivos(n):
            x=r.get(a); print(n,'|',a,'|',f"{x['lic']} · {x['w']}x{x['h']} · {x['autor']} · mini/{x['k']}.jpg" if x else 'NÃO VEIO: abrir a página da foto','| conferida' if FOTOS[n]['conferida'] else '| falta marcar conferida')
def par(pasta=R+'/v1/leves-h'):
    from PIL import Image
    f=FOTOS['voo']; t=Image.new('RGB',(1600,900),(17,22,29))
    for i,(a,(cx,cy)) in enumerate(zip(f['par'],f['par_pos'])):
        im=Image.open(f'{pasta}/{chave(a)}-1600.webp').convert('RGB'); lw,lh=1600,446; z=max(lw/im.width,lh/im.height)
        im=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS); x,y=round((im.width-lw)*cx),round((im.height-lh)*cy)
        t.paste(im.crop((x,y,x+lw,y+lh)),(0,i*454))
    for w in (1600,800): t.resize((w,w*9//16),Image.LANCZOS).save(f'{pasta}/{f["chave"]}-{w}.webp','WEBP',quality=80,method=6)
    print('par pronto: OLHAR; o corte de cada avião muda em par_pos, em fotos_casos.py')
def aplicar(arq,sai=R+'/ferramentas/cms/fila/tribunal-1.json',so=None):
    o=casos(); ids=le(arq); col=ids.pop('colecao','')
    if so:   # só estes casos (27/12/2026): os outros não precisam de id nem de foto conferida, e a fila sai só com eles
        o={n:o[n] for n in so.split(',')}; ids={x['slug']:ids.get(x['slug'],'') for x in o.values()}
    q={x['slug'] for x in o.values()}
    assert set(ids)==q,('faltam ou sobram slugs',set(ids)^q)
    assert re.fullmatch('[0-9a-f]{24}',col) and all(re.fullmatch('[0-9a-f]{24}',v) for v in ids.values()),'há id vazio ou errado'
    assert len(set(ids.values()))==len(q),'há id repetido'
    f=[n for n in o if not FOTOS[n]['conferida']]; assert not f,('foto sem conferir (fotos_casos.py)',f)
    for n in o:
        for w in ('800','1600'): assert os.path.exists(f'{R}/v1/leves-h/{kfoto(n)}-{w}.webp'),('falta a foto no Worker',n,w)
    t=json.dumps({'colecao':col,'itens':fila(o,ids)},ensure_ascii=False); assert '__ID_' not in t and '__COLECAO__' not in t
    open(sai,'w',encoding='utf8').write(t); print('fila pronta:',sai,len(o)*4,'gravações')
if __name__=='__main__':
    c=sys.argv[1:] or ['?']
    {'preparar':preparar,'licencas':licencas,'par':par}.get(c[0],lambda:aplicar(*c[1:4]) if c[0]=='ids' and len(c)>1 else print(__doc__))()
