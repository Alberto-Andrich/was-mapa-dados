#!/usr/bin/env python3
"""Monta a reportagem "Onde é o fim do mundo?" nas 4 línguas (27/12/2026).
Uso (na raiz do repositório): python3 -B ferramentas/reportagens/fim-do-mundo-2026-12-27/montagem/montar.py
Lê: ../TEXTO-*.md, ../info (gera.py, dados, textos, mapa), ../fotos/fotos.json, rotulos.py.
Escreve: v1/reportagens/fim-do-mundo/ (corpo-VER-<língua>.html, .css, .js, og) e teste/<língua>.html (página local).
Foto que ainda não tem versão leve NÃO entra no corpo (a página nunca quebra); na página de teste aparece o lugar reservado.
Já publicado? Não reescrever: mudar VER e rodar de novo."""
import json,os,re,sys,urllib.parse
from html import escape as E
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(A); R=os.path.abspath(F+'/../../..')
sys.path[:0]=[A,F+'/info',R+'/ferramentas/fotos-leves']
import gera; from commons import chave; from rotulos import *
from PIL import Image
VER='1.0.3'; PASTA='v1/reportagens/fim-do-mundo'; W='https://was-mapa-dados.albertoandrich.workers.dev/'; SITE='https://www.worldadventuresociety.org'
N='\u00a0'; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; BCP={'pt':'pt-BR','en':'en-GB','es':'es','fr':'fr'}
FOTOS={f['n']:f for f in json.load(open(F+'/fotos/fotos.json'))['fotos']}; MAPA=json.load(open(F+'/info/mapa.json'))
IDX={i['p'] for i in json.load(open(R+'/v1/busca/indice.json'))['itens']}
faltam=[]
TESTE='''<!doctype html><html lang="@L"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>TESTE · @T</title><link rel="stylesheet" href="@CSS"><style>body{margin:0;background:#11161d}html[data-tema="claro"] body{background:#efece5}.tst{position:fixed;right:10px;bottom:10px;z-index:9;font:700 14px/1 system-ui;padding:14px;background:#b90000;color:#fff;border:0;border-radius:4px}.pg-avex-head-title{margin:0;padding:0 20px;font:800 clamp(34px,6vw,64px)/1.05 Montserrat,system-ui,sans-serif}</style></head><body>
<button class="tst" onclick="var h=document.documentElement;h.dataset.tema=h.dataset.tema==='claro'?'escuro':'claro'">claro / escuro</button>
<header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div"><h1 class="pg-avex-head-title">@T</h1></div></div></header>
@CORPO
<script src="../../../../../v1/mini/mini-mapa-reportagens-v8.js"></script></body></html>'''
def tam(p):
    with Image.open(R+'/'+p) as i: return i.size
def inl(t,l):
    t=E(t,quote=False).replace(' °C',N+'°C')
    def lk(m):
        u=m[2]
        if u.startswith('/'):
            assert u in IDX,('endereço fora do índice',u); return f'<a href="{PRE[l]}{u}">{m[1]}</a>'
        return f'<a href="{u}" target="_blank" rel="noopener">{m[1]}</a>'
    t=re.sub(r'\[([^\]]+)\]\(((?:/|https?:)[^)\s]*(?:\([^)]*\)[^)\s]*)*)\)',lk,t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'(?<![\w/])\*([^*<>]+?)\*(?!\w)',r'<em>\1</em>',t)
def fig(l,src16,srcm,wm,wh,leg,alt,cred,pos,cls='',link=None,cedo=False,cont=False):
    c=f'<a href="{link}" target="_blank" rel="noopener">{E(cred,quote=False)}</a>' if link else E(cred,quote=False)
    # celular: 60vw de propósito, para a tela de 3x pegar a de 800 px (2 pontos por pixel) e não a de 1600
    larg='480px' if 'meia' in cls else '560px' if 'inteira' in cls else '700px' if 'quadrada' in cls else '(max-width:1040px) 100vw, 1000px'
    ss=f' srcset="{W}{srcm} {wm}w, {W}{src16} {wh[0]}w" sizes="(max-width:640px) 60vw, {larg}"' if srcm else ''
    return (f'<figure class="wnfm-ft {cls}"><img src="{W}{src16}"{ss} width="{wh[0]}" height="{wh[1]}" alt="{E(alt)}"'
      +(' fetchpriority="high"' if cedo else ' loading="lazy" decoding="async"')+(f' style="object-position:{pos}"' if not cont else '')
      +f'><figcaption><span class="wnfm-lg">{E(leg,quote=False)} <small>{c}</small></span></figcaption></figure>')
def credito(aut,lic,l):
    if lic=='domínio público': lic=ROT[l]['dom']
    if aut.startswith('autor desconhecido'): aut=aut.replace('autor desconhecido',ROT[l]['autor'])
    return f'{aut} / Wikimedia Commons, {lic}'

def foto(n,l,cls='',cedo=False,cont=False):
    f=FOTOS[n]; k=f['chave']; b=f'v1/leves-h/{k}'; m=800 if os.path.exists(f'{R}/{b}-800.webp') else 960
    if not os.path.exists(f'{R}/{b}-1600.webp'): return pend(f"foto {n}",f['arquivo'],l,cls)
    lg=BCP[l]; return fig(l,f'{b}-1600.webp',f'{b}-{m}.webp',m,tam(f'{b}-1600.webp'),f['legenda'][lg],f['alt'][lg],credito(f['autor'],f['licenca'],l),f['posicao'],cls,f['pagina'],cedo,cont)
def nova(k,l,cls=''):
    f=NOVAS[k]; b='v1/leves-h/'+(f.get('chave') or chave(f['arquivo']))
    if not os.path.exists(f'{R}/{b}-1600.webp'): return pend(k,f['arquivo'],l,cls,f['leg'][l],f['mini'])
    pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f['arquivo'].replace(' ','_'))
    return fig(l,f'{b}-1600.webp',f'{b}-800.webp',tam(f'{b}-800.webp')[0],tam(f'{b}-1600.webp'),f['leg'][l],f['alt'][l],credito(f['autor'],f['licenca'],l),f['pos'],cls,pg)
def pend(k,arq,l,cls,leg='',mini=''):
    """marca que só a página de teste mostra; sai do corpo publicado"""
    if (k,arq) not in faltam: faltam.append((k,arq))
    im=f'<img src="../../../../buscar-commons/mini/{mini}.jpg" alt="">' if mini else ''
    return f'<!--PEND--><figure class="wnfm-ft wnfm-vaga {cls}"><div>{im}<span>{ROT[l]["foto"]}: {E(k)}</span></div><figcaption>{E(leg,quote=False)} <small>{E(arq)}</small></figcaption></figure><!--/PEND-->'
def quadro_mike(l):
    t,ps=MIKE[l]; k=MIKE_FOTO; b=f"v1/leves-h/{k['chave']}"
    if os.path.exists(f'{R}/{b}-1600.webp'):
        m=800 if os.path.exists(f'{R}/{b}-800.webp') else 960
        f=fig(l,f'{b}-1600.webp',f'{b}-{m}.webp',m,tam(f'{b}-1600.webp'),k['leg'][l],k['alt'][l],k['cred'],k['pos'],'meia')
    else: f=pend('Dingle',k['chave']+' (com a Conta 1, fora do repositório)',l,'meia',k['leg'][l])
    return f'<aside class="wnfm-casa"><div><p class="wnfm-k">{ROT[l]["casa"]}</p><h3>{E(t)}</h3>'+''.join(f'<p>{inl(p,l)}</p>' for p in ps)+f'</div>{f}</aside>'
def mapa(l):
    pts=[[p['lon'],p['lat'],p['nome'][l],'poi',None,p['ficha'][l]] for p in MAPA['pontos']]; assert len(pts)==33
    cfg={'k':'X','so':1,'ord':1,'nm':1,'sel':0,'globo':[-15,-25],'gz':0,'gzc':1.4,'kt':ROT[l]['kt'],'alt':ROT[l]['mapaalt'],'pts':pts,'vs':[{'n':n[l],'c':c,'z':z} for n,c,z in VISTAS]}
    return f'<section class="wnfm-mapa" id="mapa"><h2 class="wnfm-h">{E(ROT[l]["mapa"])}</h2><figure class="ds-fig-map" data-mm="{E(json.dumps(cfg,ensure_ascii=False,separators=(",",":")))}"><figcaption>{E(ROT[l]["mapac"])}</figcaption></figure></section>'
CSSI=[]
def pecas(l):
    S=gera.monta(l); o={}
    for h,v in S.items():
        x=re.search(r'<!--peça-->(.*?)<!--/peça-->',v,re.S)[1]; css=re.search(r'<style>(.*?)</style>',x,re.S)[1]
        base,_,prop=css.partition('#wfm-'); 
        if l=='pt':
            if not CSSI: CSSI.append(base)
            if prop: CSSI.append('#wfm-'+prop)
        o[h[1:2]]=re.sub(r'<style>.*?</style>','',x,flags=re.S).strip()
    return o
def lista(t,l): return '<ul>'+''.join(f'<li>{inl(x[2:],l)}</li>' for x in t.split('\n') if x.startswith('- '))+'</ul>'
def le(l):
    s=open(f'{F}/TEXTO-{l.upper()}.md',encoding='utf8').read()
    d={'chapeu':re.search(r'\A\*\*[^*]+\*\* (.+)',s)[1],'titulo':re.search(r'^# (.+)$',s,re.M)[1],'linha':re.findall(r'^\*\*[^*]+\*\* (.+)$',s,re.M)[1]}
    corpo,resto=s.split('<!-- corpo:início -->')[1].split('<!-- corpo:fim -->'); d['corpo']=corpo.strip()
    p=re.split(r'^#{2,3} (.+)$',resto,flags=re.M); sec=list(zip(p[1::2],(x.strip().removesuffix('---').strip() for x in p[2::2])))
    d['ficha']={h[6:]:t for h,t in sec if h.startswith('FICHA ')}; d['russia']=dict(sec)['AVISO russia']; d['nao']=dict(sec)['AQUI NÃO VAMOS']
    d['fim']=sec[-3:]   # Aventure-se, Leia também, Fontes
    return d
def fr(h):
    """espaço que não quebra antes de : ; ? ! » e depois de «, só fora das etiquetas"""
    return ''.join(x if x.startswith('<') else re.sub(r' (?=[:;?!»])',N,re.sub('« ','«'+N,x)) for x in re.split(r'(<[^>]+>)',h))
def corpo(l):
    d=le(l); inf=pecas(l); o=[]; nav=[]; ult=None; Q=ROT[l]
    abre=lambda i,c='':o.append(f'<section id="{i}" class="wnfm-s{c}">'); aberto=False
    P=re.split(r'\n\n+',d['corpo']); usos=[]; usa=usos.append
    for b in P:
        b=b.strip()
        if b.startswith('## '):
            h=b[3:]; m=re.match(r'(\d)\. (.+)',h); ult=m[1] if m else ('tempo' if ult=='9' else 'fim'); i='c'+ult if m else ult
            if aberto: o.append('</section>')
            abre(i); aberto=True; nav.append((i,m[1] if m else '',m[2] if m else h))
            o.append(f'<h2 class="wnfm-h">'+(f'<span>{m[1]}</span> {E(m[2],quote=False)}' if m else E(h,quote=False))+'</h2>')
            if ult=='tempo': o.append(foto(24,l,'inteira',cont=True))
            if ult=='fim': o.append(foto(26,l))
        elif b.startswith('### '): o.append(f'<h3 class="wnfm-sb">{E(b[4:],quote=False)}</h3>')
        elif re.fullmatch(r'\*[^*]+\*',b):
            o.append(f'<p class="wnfm-lu">{E(b[1:-1],quote=False)}</p>'); ab={'1':2,'2':4,'3':7,'4':11,'7':18,'8':22}.get(ult)
            if ab: o.append(foto(ab,l))
            if ult=='5': o.append(nova('lenin',l))
            if ult=='9': o.append(nova('trindade',l))
        elif b.startswith('[INFOGR'): o.append(inf[re.search(r'\d',b)[0]])
        elif b.startswith('[FICHA'): o.append(f'<aside class="wnfm-cx"><h3>{Q["antes"]}</h3>{lista(d["ficha"][re.search(r"[0-9]",b)[0]],l)}</aside>')
        elif b.startswith('[AVISO'): o.append(f'<aside class="wnfm-cx av"><p>{inl(d["russia"],l)}</p></aside>')
        elif b.startswith('[AQUI'): o.append(f'<aside class="wnfm-nao"><p>{inl(d["nao"],l)}</p></aside>')
        elif b.startswith('[MAPA'): o.append('@@NAV@@'+mapa(l))
        else:
            assert not b.startswith('['+'MAPA') and not re.match(r'\[[A-ZÀ-Ú]{4}',b),b[:60]
            if not aberto: abre('inicio'); aberto=True; o.append(f'<p class="wnfm-k">{E(d["chapeu"],quote=False)}</p><p class="wnfm-lf">{inl(d["linha"],l)}</p>')
            o.append(f'<p>{inl(b,l)}</p>')
            if ult=='1' and '1964' in b: usa('bouvet'); o.append('<div class="wnfm-par">'+nova('bouvet',l,'meia')+nova('focas',l,'meia')+'</div>')
            if ult=='5' and 'Chris Brown' in b: usa('chris'); o.append(nova('chris',l,'meia retrato'))
            if ult=='5' and 'Charcot' in b: usa('gelo'); o.append(foto(15,l))
            if ult=='9' and '2006' in b: usa('sps'); o.append(nova('sps',l))
            if '/rapa-nui-easter-island)' in b: o.append(foto(5,l))
            if '/pico-da-neblina-national-park)' in b: o.append(foto(8,l))
            if ult=='3' and '2008' in b: o.append(foto(9,l))
            if '/franz-josef-land)' in b: o.append('<div class="wnfm-par">'+foto(13,l,'meia')+foto(12,l,'meia')+'</div>')
            if '/world/antarctica)' in b: o.append('@@PAR@@')
            if '/aventureiros-e-exploradores/mike-oshea)' in b:
                g=MIKE_GELO; o.append(fig(l,g['src'],None,0,g['wh'],g['leg'][l],g['alt'][l],g['cred'][l],g['pos'],'',None)+quadro_mike(l))
            if 'San Juan de Salvamento' in b and '1884' in b: o.append(foto(19,l,'quadrada'))
            if '/nordkapp-north-cape)' in b: o.append(foto(20,l))
    assert sorted(usos)==['bouvet','chris','gelo','sps'],(l,usos)
    if aberto: o.append('</section>')
    h=''.join(o).replace('@@PAR@@','<div class="wnfm-par">'+nova('ittoq',l,'meia')+nova('concordia',l,'meia')+'</div>')
    # o mapa fecha a abertura e vira seção própria
    h=re.sub(r'@@NAV@@(<section class="wnfm-mapa".*?</section>)</section>',lambda m:'</section>'+f'<nav class="wnfm-nav" aria-label="{E(Q["nav"])}"><p>{E(Q["nav"])}</p><ol>'+''.join(f'<li><b>{n}</b><a href="#{i}">{E(t,quote=False)}</a></li>' for i,n,t in nav)+'</ol></nav>'+m[1],h,count=1,flags=re.S); assert '@@' not in h
    (ta,av),(tl,le_),(tf,fo)=d['fim']
    h+=f'<section class="wnfm-s" id="responsabilidade"><aside class="wnfm-cx av"><h3>{E(ta,quote=False)}</h3><p>{inl(av,l)}</p></aside></section>'
    ln=[(b,a) for a,b in re.findall(r'\[([^\]]+)\]\((/[^)]+)\)',le_)]+[('/destinations/nordkapp-north-cape',NORDKAPP[l])]; assert {a for a,_ in ln}==set(CARTOES),ln
    h+=f'<section class="wnfm-s" id="leia-tambem"><h2 class="wnfm-h">{E(tl,quote=False)}</h2><div class="wnfm-ca">'
    for u,t in ln:
        im,pos=CARTOES[u]; w,a=tam(im); t=t[0].upper()+t[1:]
        h+=f'<a href="{PRE[l]}{u}"><img src="{W}{im}" width="{w}" height="{a}" alt="" loading="lazy" decoding="async" style="object-position:{pos}"><span>{E(t,quote=False)}</span></a>'
    h+='</div></section>'
    nf=len(re.findall(r'^- \[',fo,re.M)); x=''
    for b in re.split(r'\n\n+',fo):
        x+=lista(b.split('\n',1)[1],l) if b.startswith('**') and '\n' in b and not x.endswith('@') else ''
    partes=re.split(r'^\*\*(.+?)\*\*$',fo,flags=re.M); x=f'<p>{inl(partes[0].strip(),l)}</p>'+''.join(f'<h4>{E(a,quote=False)}</h4>{lista(b,l)}' for a,b in zip(partes[1::2],partes[2::2]))
    assert x.count('<li>')==nf,(l,x.count('<li>'),nf)
    h+=f'<section class="wnfm-s" id="fontes"><h2 class="wnfm-h">{Q["fontes"]}</h2><details class="wnfm-fo"><summary>{Q["ver"].format(nf)}</summary>{x}</details><p class="wnfm-as">{Q["assina"].format(DIA[l])}</p></section>'
    cap=FOTOS[1]; k=f"v1/leves-h/{cap['chave']}-1600.webp"; lg=BCP[l]
    leg=f'<p class="wnfm-cp">{E(cap["legenda"][lg],quote=False)} <small><a href="{cap["pagina"]}" target="_blank" rel="noopener">{credito(cap["autor"],cap["licenca"],l)}</a></small></p>'
    url=f'{SITE}{PRE[l]}/world/{SLUG}'
    ld={'@context':'https://schema.org','@type':'Article','@id':url+'#article','headline':d['titulo'].replace(N,' '),'description':SEO[l][1],'image':[W+k,W+f'{PASTA}/og-{VER}.jpg'],'datePublished':DATA,'dateModified':DATA,'inLanguage':lg,'mainEntityOfPage':url,'isAccessibleForFree':True,
        'author':{'@type':'Organization','name':'World Adventure Society','url':SITE+'/'},'publisher':{'@id':SITE+'/#organization','@type':'Organization','name':'World Adventure Society'},'about':[{'@type':'Place','name':p['nome'][l],'geo':{'@type':'GeoCoordinates','latitude':p['lat'],'longitude':p['lon']}} for p in MAPA['pontos'] if p['id'] in ('tristao','ponto-nemo','supai','oymyakon','concordia','ushuaia','st-kilda','trindade')]}
    h=leg+h
    if l=='fr': h=fr(h)
    # cada seção dentro de uma div própria: o tema claro pinta de bege, uma sim, outra não, as seções irmãs (data-tcalt)
    pd=re.split(r'(?=<section [^>]*class="wnfm-(?:s|mapa)")',h); assert len(pd)==17,len(pd)
    h=pd[0]+''.join('<div>'+re.sub(r'(.*</section>)',r'\1</div>',x,count=1,flags=re.S) for x in pd[1:])
    h=re.sub(r'<a (?![^>]*class=)','<a class="wnfm-a" ',h)
    return d,f'<article id="was-fim-do-mundo" class="wnfm" lang="{lg}">{h}<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></article>'
def confere(l,h):
    e=[]; t=re.sub(r'<script.*?</script>|<[^>]+>',' ',h,flags=re.S)
    if re.search(r'<a (?![^>]*class=)',h): e.append('link sem classe')
    for ruim in ('Bruno Pereira','Dom Phillips','[INFOGR','[FICHA','[MAPA','REPARO','**',']('):
        if ruim in t: e.append(ruim)
    a,b=SEO[l]
    if len(a)>65: e.append(f'título {len(a)}')
    if len(b)>160: e.append(f'descrição {len(b)}')
    c6=re.search(r'<section id="c6".*?</section>',h,re.S)[0]
    if '<img' in c6 or '<figure' in c6: e.append('capítulo 6 com imagem')
    m=re.search(r'data-mm="([^"]*)"',h)[1]
    if re.search('javari|sentinel',m,re.I): e.append('povo isolado no mapa')
    ids=re.findall(r' id="([^"]+)"',h); 
    if len(ids)!=len(set(ids)): e.append('id repetido')
    if re.search(r'<img(?![^>]* alt=)',h): e.append('foto sem alt')
    return e
if __name__=='__main__':
    P=f'{R}/{PASTA}'; os.makedirs(P,exist_ok=True); os.makedirs(A+'/teste',exist_ok=True); tit={}
    for l in L:
        d,h=corpo(l); tit[l]=d['titulo']; pub=re.sub(r'<!--PEND-->.*?<!--/PEND-->','',h,flags=re.S).replace('<div class="wnfm-par"></div>','')
        pub=re.sub(r'(<div class="wnfm-par)(">(?:(?!</div>).)*</div>)',lambda m:m[0] if m[0].count('<figure')==2 else m[1]+' so'+m[2],pub,flags=re.S)
        er=confere(l,pub); open(f'{P}/corpo-{VER}-{l}.html','w',encoding='utf8').write(pub)
        loc=h.replace(W,'../../../../../')
        open(f'{A}/teste/{l}.html','w',encoding='utf8').write(TESTE.replace('@L',BCP[l]).replace('@T',E(d['titulo'])).replace('@CSS','../../../../../'+f'{PASTA}/fim-do-mundo-{VER}.css').replace('@CORPO',loc))
        print(l,len(pub.encode())//1024,'KB',pub.count('<img'),'fotos','OK' if not er else er)
    css=open(A+'/base.css',encoding='utf8').read().replace('@@CAPA16',W+f"v1/leves-h/{FOTOS[1]['chave']}-1600.webp").replace('@@CAPA8',W+f"v1/leves-h/{FOTOS[1]['chave']}-800.webp")
    open(f'{P}/fim-do-mundo-{VER}.css','w',encoding='utf8').write(css+'\n/* infográficos (info/gera.py) */\n'+'\n'.join(CSSI)+'\n')
    open(f'{P}/fim-do-mundo-{VER}.js','w',encoding='utf8').write(open(A+'/entra.js',encoding='utf8').read().replace('@@VER',VER))
    im=Image.open(f"{R}/v1/leves-h/{FOTOS[1]['chave']}-1600.webp").convert('RGB'); w,a=im.size; al=round(w*630/1200); y=round((a-al)*.75); im.crop((0,y,w,y+al)).resize((1200,630),Image.LANCZOS).save(f'{P}/og-{VER}.jpg',quality=82,progressive=True)
    LOC={'en':'6b084c5316d65d07bf2c66d0','es':'6b084c5316d65d07bf2c66d1','fr':'6b0db0cbbd280a2da6c9d11a'}; H1='029b97b6-9ae0-93fe-d849-21645a9b14f9'
    seo=lambda l:{'title':SEO[l][0],'description':SEO[l][1]}
    pg={'leia':'Reportagem é página fixa em /world/, não item de coleção. Guia: ../LEIA.md, parte 3.','criar':{'site_id':'5c8fb586e1e6032286bcf1ef','title':tit['pt'],'slug':SLUG,'parentFolderId':'64deae254b5dc28b31804272','duplicateOf':'<ID DA PAGINA /lives>','draft':True,'seo':seo('pt'),'openGraph':{'titleCopied':True,'descriptionCopied':True,'imageUrl':None}},
     'set_text_pt':[{'element':H1,'text':tit['pt']}],
     'head':f'<link rel="preload" as="image" href="{W}v1/leves-h/{FOTOS[1]["chave"]}-800.webp" media="(max-width:640px)">\n<link rel="preload" as="image" href="{W}v1/leves-h/{FOTOS[1]["chave"]}-1600.webp" media="(min-width:641px)">\n<link rel="stylesheet" href="{W}{PASTA}/fim-do-mundo-{VER}.css">\n<meta property="og:image" content="{W}{PASTA}/og-{VER}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">',
     'footer':f'<!-- Reportagem "Onde é o fim do mundo?" ({DATA}). Guia: ferramentas/reportagens/fim-do-mundo-2026-12-27/LEIA.md. Desfazer: página em rascunho. -->\n<script src="{W}{PASTA}/fim-do-mundo-{VER}.js" defer></script>',
     'linguas':{l:{'localeId':LOC[l],'title':tit[l],'seo':seo(l),'nodes':[{'nodeId':H1,'text':f'<h1 class="pg-avex-head-title">{E(tit[l],quote=False)}</h1>'}]} for l in LOC}}
    json.dump(pg,open(A+'/criar-pagina.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print('faltam fotos:',faltam); json.dump(tit,open(A+'/titulos.json','w'),ensure_ascii=False)
