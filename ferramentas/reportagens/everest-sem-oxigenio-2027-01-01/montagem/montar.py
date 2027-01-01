#!/usr/bin/env python3
"""Monta a reportagem "Everest sem oxigênio: quem repetiu Messner e Habeler" nas 4 línguas (1/1/2027).
Uso, na raiz do repositório: python3 -B ferramentas/reportagens/everest-sem-oxigenio-2027-01-01/montagem/montar.py
Lê ../TEXTO-*.md, ../fontes.json, rotulos.py, info.py, base.css, entra.js. Escreve ../publicar/ (vai para v1/reportagens/everest-sem-oxigenio/), ../FOTOS.txt e criar-pagina.json.
Foto nova sem versão leve: o corpo já traz o endereço certo (a chave sai do nome do arquivo); se ela faltar no ar, some da página sozinha (onerror).
Já publicado? Não reescrever: mudar VER e rodar de novo."""
import json,os,re,sys,urllib.parse
from html import escape as E
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(A); R=os.path.abspath(F+'/../../..')
sys.path[:0]=[A,R+'/ferramentas/fotos-leves',R+'/ferramentas/reportagens/regra-de-ouro']
import info,ouro,ouro_dados; from commons import chave; from rotulos import *
from PIL import Image
VER='1.0.0'; PASTA='v1/reportagens/everest-sem-oxigenio'; ID='was-everest-sem-oxigenio'; W='https://was-mapa-dados.albertoandrich.workers.dev/'; SITE='https://www.worldadventuresociety.org'
N='\u00a0'; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; BCP={'pt':'pt-BR','en':'en-GB','es':'es','fr':'fr'}
IDX={i['p'] for i in json.load(open(R+'/v1/busca/indice.json'))['itens']}
FL=json.load(open(F+'/fontes.json')); FO={f['id']:(f['n'],f['u']) for f in FL}
def dims(k,f):
    p=f'{F}/publicar/foto-{k}-{VER}-1600.webp'
    if not os.path.exists(p): p=f"{R}/v1/leves-h/{chave(f['arquivo'])}-1600.webp"
    if os.path.exists(p):
        with Image.open(p) as i: return i.size
    w,h=f['wh']; return (w,h) if w<=1600 else (1600,round(h*1600/w))
def recorta():
    """Foto de página de livro: tira a margem e a legenda impressa. f['recorte'] = os 4 cantos, em rotulos.py. Grava em publicar/."""
    for k,f in FOTOS.items():
        if 'recorte' not in f: continue
        o=f"{R}/v1/leves-h/{chave(f['arquivo'])}-1600.webp"
        if not os.path.exists(o): print(f'AVISO: [{k}] ainda sem versão leve.'); continue
        if not f['recorte']: print(f'AVISO: [{k}] tem de ser recortada: olhar a foto e preencher RECORTE_NORTON em rotulos.py. Por enquanto entra inteira, com a margem do livro.'); continue
        im=Image.open(o).convert('RGB'); q4=f['recorte']; ax,ay,bx,by,cx,cy,dx,dy=q4; im=im.transform((round((dx-ax+cx-bx)/2),round((by-ay+cy-dy)/2)),Image.Transform.QUAD,q4,Image.Resampling.BICUBIC)
        for t in (1600,800): x=im if im.width<=t else im.resize((t,round(im.height*t/im.width)),Image.LANCZOS); x.save(f'{F}/publicar/foto-{k}-{VER}-{t}.webp',quality=80,method=6)
def base(k,f):
    """começo do endereço da foto: o recorte nosso, se já foi feito, ou a versão leve do Commons"""
    return f'{W}{PASTA}/foto-{k}-{VER}' if os.path.exists(f'{F}/publicar/foto-{k}-{VER}-1600.webp') else f"{W}v1/leves-h/{chave(f['arquivo'])}"
def pagina(f): return 'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f['arquivo'].replace(' ','_'),safe="()_-.,'")
def credito(f,l):
    a=ROT[l]['autor'] if f['autor']=='autor desconhecido' else SO.get(f['autor'],{}).get(l,f['autor'])
    return f"{a} / Wikimedia Commons, {ROT[l]['dom'] if f['licenca']=='pd' else f['licenca']}"
def ext(t,u): return f'<a href="{E(u)}" target="_blank" rel="noopener">{t}</a>'
def inl(t,l):
    t=E(t,quote=False)
    def lk(m):
        u=m[2]
        if u[0]=='#': return ext(m[1],FO[u[1:]][1])
        assert u in IDX,('fora do índice',u); return f'<a href="{PRE[l]}{u}">{m[1]}</a>'
    t=re.sub(r'\[([^\]]+)\]\(((?:/|#)[^)\s]*)\)',lk,t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return re.sub(r'(?<![\w/])\*([^*<>]+?)\*(?!\w)',r'<em>\1</em>',t)
def foto(k,l):
    f=FOTOS[k]; w,h=dims(k,f); b=base(k,f)
    larg={'inteira':'600px','quadrada':'700px','retrato':'480px'}.get(f['cls'],'(max-width:1040px) 100vw, 1000px')
    ss=f' srcset="{b}-800.webp {min(800,w)}w, {b}-1600.webp {w}w" sizes="(max-width:640px) 60vw, {larg}"'
    er="if(this.srcset){this.removeAttribute('srcset')}else{this.closest('figure').remove()}"
    return f'<figure class="wnel-ft {f["cls"]}"><img src="{b}-1600.webp"{ss} width="{w}" height="{h}" alt="{E(f["alt"][l])}" loading="lazy" decoding="async" style="object-position:{f["pos"]}" onerror="{er}"><figcaption><span class="wnel-lg">{inl(f["leg"][l],l)} <small>{ext(E(credito(f,l),quote=False),pagina(f))}</small></span></figcaption></figure>'
def mapa(l):
    pts=[[x,y,n[l],'poi',None,t[l]] for x,y,n,t in PONTOS]
    cfg={'k':'X','so':1,'ord':1,'nm':1,'sel':0,'globo':[78,20],'gz':0,'gzc':1.4,'kt':ROT[l]['kt'],'alt':ROT[l]['mapaalt'],'pts':pts,'vs':[{'n':n[l],'c':c,'z':z} for n,c,z in VISTAS]}
    return f'<section class="wnel-mapa" id="mapa"><h2 class="wnel-h">{E(ROT[l]["mapa"])}</h2><figure class="ds-fig-map" data-mm="{E(json.dumps(cfg,ensure_ascii=False,separators=(",",":")))}"><figcaption>{E(ROT[l]["mapac"],quote=False)}</figcaption></figure></section>'
def fr(h): return ''.join(x if x.startswith('<') else re.sub(r' (?=[:;?!»%])',N,re.sub('« ','«'+N,re.sub(r'(?<=\d) (?=\d{3}\b)','\u202f',x))) for x in re.split(r'(<script.*?</script>|<[^>]+>)',h,flags=re.S))
def corpo(l):
    Q=ROT[l]; s=ouro.liga_texto(open(f'{F}/TEXTO-{l.upper()}.md',encoding='utf8').read(),l,ouro_dados,IDX)
    tit=re.search(r'^# (.+)$',s,re.M)[1]; cha=re.search(r'^@chapeu (.+)$',s,re.M)[1]; lin=re.search(r'^@linha (.+)$',s,re.M)[1]
    o=[]; nav=[]; bl=re.split(r'\n\n+',s.strip())[1:]; aberto=True; extra=['nao-sabemos','linha-do-tempo']
    o.append(f'<section id="inicio" class="wnel-s"><p class="wnel-k">{E(cha,quote=False)}</p><p class="wnel-lf">{inl(lin,l)}</p>'); mp=''
    for b in bl:
        if b.startswith('## '):
            h,_,sub=b[3:].partition('\n'); m=re.match(r'(\d)\. (.+)',h); i='c'+m[1] if m else extra.pop(0); t=m[2] if m else h
            nav.append((i,m[1] if m else '',t)); o.append(f'</section><section id="{i}" class="wnel-s"><h2 class="wnel-h">'+(f'<span>{m[1]}</span> ' if m else '')+E(t,quote=False)+'</h2>')
            if sub: o.append(f'<p class="wnel-lu">{E(sub.strip("*"),quote=False)}</p>')
        elif b=='[MAPA]': o.append('@@NAV@@')
        elif b.startswith('[FOTO '): o.append(foto(b[6:-1],l))
        elif b.startswith('[INFO '): o.append(getattr(info,b[6:-1])(l,FO))
        elif b.startswith(('[CRIANCA]','[FUNDO]')):
            c=b.startswith('[C'); t,x=b.split('] ',1)[1].split(' | ',1)
            o.append(f'<aside class="wnel-cx{" cri" if c else ""}"{"" if c else ' id="o-que-conta"'}><p class="wnel-cq">{E(Q["crianca" if c else "fundo"])}</p><h3>{E(t,quote=False)}</h3><p>{inl(x,l)}</p></aside>')
        elif b.startswith('- '): o.append('<ul class="wnel-ns">'+''.join(f'<li>{inl(x[2:],l)}</li>' for x in b.split('\n'))+'</ul>')
        elif b.startswith('[TEMPO]'): o.append('<ol class="wnel-lt">'+''.join('<li><b>{}</b><span>{}</span></li>'.format(*map(lambda z:inl(z,l),x.split(' | '))) for x in b.split('\n')[1:])+'</ol>')
        else: assert b[0]!='[' or re.match(r'\[[^\]]+\]\(',b),b[:50]; o.append(f'<p>{inl(b,l)}</p>')
    h=''.join(o)+'</section>'
    nv=f'<nav class="wnel-nav" aria-label="{E(Q["nav"])}"><p>{E(Q["nav"])}</p><ol>'+''.join(f'<li><b>{n}</b><a href="#{i}">{E(t,quote=False)}</a></li>' for i,n,t in nav)+ouro.item_nav(l)+'</ol></nav>'
    h=h.replace('@@NAV@@','</section>'+nv+mapa(l),1).replace('</section></section>','</section>',1)
    h+=ouro.secao(l,ouro_dados,inl,PRE,IDX,PASTA,VER,'wnel')  # regra de ouro: pessoas e lugares
    h+=f'<section class="wnel-s" id="leia-tambem"><h2 class="wnel-h">{E(Q["leia"],quote=False)}</h2><div class="wnel-ca">'
    for u,im,pos,t in CARTOES:
        assert u in IDX,u
        with Image.open(R+'/'+im) as i: w,a=i.size
        h+=f'<a href="{PRE[l]}{u}"><img src="{W}{urllib.parse.quote(im)}" width="{w}" height="{a}" alt="" loading="lazy" decoding="async" style="object-position:{pos}"><span>{E(t[l],quote=False)}</span></a>'
    caps=[(int(n) if n else 9,(Q['abert']+' · ' if n=='1' else '')+t) for i,n,t in nav if i!='linha-do-tempo']+[(10,ouro.ROT['h'][l]+' · '+ouro.ROT['l'][l])]
    x=''.join(f'<h4>{E(t,quote=False)}</h4><ul>'+''.join(f'<li>{ext(E(f["n"],quote=False),f["u"])}</li>' for f in FL if f['cap']==c)+'</ul>' for c,t in caps); assert x.count('<li>')==len(FL)
    h+=f'</div></section><section class="wnel-s" id="fontes"><h2 class="wnel-h">{Q["fontes"]}</h2><details class="wnel-fo"><summary>{Q["ver"].format(len(FL))}</summary>{x}</details><aside class="wnel-cx av"><p><strong>{E(Q["aviso"],quote=False)}</strong></p><p>{E(Q["achou"],quote=False)}</p></aside><p class="wnel-as">{Q["assina"].format(DIA[l])}</p></section>'
    c=FOTOS['capa']; cap=f'{W}v1/leves-h/{chave(c["arquivo"])}-1600.webp'
    h=f'<p class="wnel-cp">{E(Q["cap"]+c["leg"][l],quote=False)} <small>{ext(E(credito(c,l),quote=False),pagina(c))}</small></p>'+h
    if l=='fr': h=fr(h)
    pd=re.split(r'(?=<section [^>]*class="wnel-(?:s|mapa)")',h); assert len(pd)==16,len(pd)
    h=pd[0]+''.join('<div>'+re.sub(r'(.*</section>)',r'\1</div>',x,count=1,flags=re.S) for x in pd[1:])
    h=re.sub(r'<a (?![^>]*class=)','<a class="wnel-a" ',h); url=f'{SITE}{PRE[l]}/world/{SLUG}'; org={'@type':'Organization','name':'World Adventure Society','url':SITE+'/'}
    ld={'@context':'https://schema.org','@graph':[{'@type':'Article','@id':url+'#article','headline':tit,'description':SEO[l][1],'image':[cap,W+f'{PASTA}/og-{VER}.jpg'],'datePublished':DATA,'dateModified':DATA,'inLanguage':BCP[l],'mainEntityOfPage':url,'isAccessibleForFree':True,'author':org,'publisher':{'@id':SITE+'/#organization','@type':'Organization','name':'World Adventure Society'},'articleSection':nav[0] and [t for _,_,t in nav],
        'about':[{'@type':'Thing','name':n} for n in SOBRE],'mentions':ouro.mencoes(l,ouro_dados,PRE,IDX,SITE),'citation':[f['u'] for f in FL]},
       {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'World Adventure Society','item':SITE+PRE[l]+'/'},{'@type':'ListItem','position':2,'name':tit,'item':url}]}]}
    return tit,f'<article id="{ID}" class="wnel" lang="{BCP[l]}">{h}<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script></article>'
def confere(l,h):
    e=[]; t=re.sub(r'<script.*?</script>|<[^>]+>',' ',h,flags=re.S); a,b=SEO[l]
    for ruim in ('[INFO','[FOTO','[MAPA','[CRIANCA','[FUNDO','@@','**','](','—',' – '):
        if ruim in t: e.append(ruim)
    if len(a)>65: e.append(f'título {len(a)}')
    if len(b)>160: e.append(f'descrição {len(b)}')
    ids=re.findall(r' id="([^"]+)"',h)
    if len(ids)!=len(set(ids)): e.append('id repetido')
    if h.count('<section')!=h.count('</section>') or h.count('<div')!=h.count('</div>') or h.count('<figure')!=h.count('</figure>'): e.append('etiqueta aberta')
    for u in re.findall(r'href="#([^"]+)"',h):
        if u not in ids: e.append('âncora '+u)
    if h.count('class="wnel-ft')!=len(FOTOS)-1: e.append('fotos')
    json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',h,re.S)[1]); json.loads(__import__('html').unescape(re.search(r'data-mm="([^"]*)"',h)[1]))
    return e
SOBRE=['Mount Everest','Mountaineering','Supplemental oxygen','Effects of high altitude on humans']
if __name__=='__main__':
    P=F+'/publicar'; os.makedirs(P,exist_ok=True); ouro.retratos(ouro_dados,P,VER); recorta(); tit={}
    for l in L:
        tit[l],h=corpo(l); tit[l]=fr(tit[l]) if l=='fr' else tit[l]; er=confere(l,h)+ouro.confere(l,ouro_dados,h,IDX,'wnel'); open(f'{P}/corpo-{VER}-{l}.html','w',encoding='utf8').write(h)
        print(l,len(h.encode())//1024,'KB',h.count('<img'),'fotos','OK' if not er else er)
    c16=f"{W}v1/leves-h/{chave(FOTOS['capa']['arquivo'])}-1600.webp"; c8=c16.replace('-1600','-800')
    open(f'{P}/everest-sem-oxigenio-{VER}.css','w',encoding='utf8').write((open(A+'/base.css',encoding='utf8').read()+ouro.css('wnel')).replace('@@CAPA16',c16).replace('@@CAPA8',c8).replace('@@ICONE',W+ICONE).replace('@@VER',VER))
    open(f'{P}/everest-sem-oxigenio-{VER}.js','w',encoding='utf8').write(open(A+'/entra.js',encoding='utf8').read().replace('@@VER',VER))
    oc=f"{R}/v1/leves-h/{chave(FOTOS['capa']['arquivo'])}-1600.webp"
    if os.path.exists(oc):
        im=Image.open(oc).convert('RGB'); w,a=im.size; al=round(w*630/1200); y=round((a-al)*.1); im.crop((0,y,w,y+al)).resize((1200,630),Image.LANCZOS).save(f'{P}/og-{VER}.jpg',quality=84,progressive=True)
    else: print(f'AVISO: falta a foto de compartilhamento og-{VER}.jpg. Gerar a versão leve da capa (LEIA.md, passo 1) e rodar de novo.')
    lin=['# Fotos da reportagem (1/1/2027). Arquivo exato no Wikimedia Commons, autor, licença, tamanho do original e a chave da versão leve em v1/leves-h/.','# Autor, licença e tamanho lidos na API do Commons em 1/1/2027. Como usar cada uma: FOTOS.md. Só os nomes, para a fila: lista-commons.txt','']
    for k,f in FOTOS.items():
        c=chave(f['arquivo']); tem=[t for t in('1600','800') if os.path.exists(f'{R}/v1/leves-h/{c}-{t}.webp')]
        lin+=[f"[{k}]",f"arquivo: {f['arquivo']}",f"página: {pagina(f)}",f"crédito: {credito(f,'pt')}",f"original: {f['wh'][0]} x {f['wh'][1]}",f"chave: {c}",'já no repositório: '+(', '.join(tem) or 'não, gerar'),'']
    open(F+'/FOTOS.txt','w',encoding='utf8').write('\n'.join(lin)); open(F+'/lista-commons.txt','w',encoding='utf8').write('# Nome exato no Wikimedia Commons, um por linha. A linha de cima traz a chave que ferramentas/fotos-leves/commons.py dá (o robô pula linhas com #). São precisas as larguras 1600 e 800, em v1/leves-h.\n'+''.join(f"# [{k}] {chave(f['arquivo'])}{' (1600 e 800 já existem)' if all(os.path.exists(R+'/v1/leves-h/'+chave(f['arquivo'])+'-'+t+'.webp') for t in('1600','800')) else ''}\n{f['arquivo']}\n" for k,f in FOTOS.items()))
    LOC={'en':'6b084c5316d65d07bf2c66d0','es':'6b084c5316d65d07bf2c66d1','fr':'6b0db0cbbd280a2da6c9d11a'}; seo=lambda l:{'title':SEO[l][0],'description':SEO[l][1]}
    pg={'icone':ICONE,'leia':'Página fixa em /world/, como "Onde é o fim do mundo?". Guia: ../LEIA.md. H1: conferir o id do elemento na cópia.','criar':{'site_id':'5c8fb586e1e6032286bcf1ef','title':tit['pt'],'slug':SLUG,'parentFolderId':'64deae254b5dc28b31804272','duplicateOf':'6b315ecd7763a844f1d0e099','draft':True,'seo':seo('pt'),'openGraph':{'titleCopied':True,'descriptionCopied':True,'imageUrl':None}},
     'h1':tit,'head':f'<link rel="preload" as="image" href="{c16}">\n<link rel="stylesheet" href="{W}{PASTA}/everest-sem-oxigenio-{VER}.css">\n<meta property="og:image" content="{W}{PASTA}/og-{VER}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">',
     'footer':f'<!-- Reportagem "Everest sem oxigênio" ({DATA}). Guia: ferramentas/reportagens/everest-sem-oxigenio-2027-01-01/LEIA.md. Desfazer: página em rascunho. -->\n<script src="{W}{PASTA}/everest-sem-oxigenio-{VER}.js" defer></script>',
     'linguas':{l:{'localeId':LOC[l],'title':tit[l],'seo':seo(l)} for l in LOC}}
    json.dump(pg,open(A+'/criar-pagina.json','w',encoding='utf8'),ensure_ascii=False,indent=1); json.dump(tit,open(A+'/titulos.json','w'),ensure_ascii=False)
