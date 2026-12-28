#!/usr/bin/env python3
"""Molde da série Encontros (27/12/2026). O texto mora no Worker; o Webflow guarda só o endereço, o título, o SEO e o cartão.
Uso (na raiz): python3 -B ferramentas/series/encontros/aprovados/molde/gera.py [--teste] [--quantas=9] [--leva=1.2.3]
Lê ../historias/*.py, na ordem de PRONTAS.
Escreve em ../v1-novos/series/encontros/ (corpo de cada história e da entrada, css, js), webflow.json e, com --teste, teste/*.html.
Foto que ainda não tem versão leve fica fora da página (nunca quebra). Já publicado? Mudar VER; nunca reescrever."""
import importlib.util,json,os,re,sys,unicodedata,urllib.parse
from html import escape as E, unescape
A=os.path.dirname(os.path.abspath(__file__)); B=os.path.dirname(A); R=os.path.abspath(B+'/../../../..'); sys.path[:0]=[A,B]
from textos import *
from mapas import MAPAS
ROTAS=json.load(open(A+'/rotas.json')); MINI='v1/mini/mini-mapa-reportagens-v8.js'   # o mini-mapa leve que já está no ar (0,4 MB); o de cada história vai no data-mm da figura
VER='1.1.0'; DATA='2026-12-27'   # dia da publicação da leva: conferir antes de gerar
DATAS={}   # se a leva sair em outro dia: DATA novo, e aqui o dia das que já estavam no ar, ex.: 'sacagawea_cameahwait':'2026-12-27'
L=['pt','en','es','fr']; N='\u00a0'; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; BCP={'pt':'pt-BR','en':'en','es':'es','fr':'fr'}
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'; SITE='https://www.worldadventuresociety.org'; SAI=B+'/v1-novos/series/encontros'
# Ordem da entrada: uma história por linha. Para deixar uma de fora, pôr # na frente. Para abrir só com as primeiras: --quantas=9
PRONTAS=[
 'sacagawea_cameahwait',
 'goss_dinelli',
 'cambridge_bay',
 'guillaumet_garcia',
 'tupaia',
 'crowther_afala',
 'gagarin',
 'flinders_baudin',
 'ibn_battuta',
 # segunda leva
 'fram_terra_nova',
 'lincoln_hall',
 'apollo_soyuz',
 'gondokoro_nilo',
 # leva 1.1.0
 'saint_exupery_guillaumet',
 'rae_inuit_franklin',
 'saint_exupery_beduino',
 'younghusband_grombchevsky',
 'bar_sauma_edward',
 'colombo_canoa_maia',
 'vespucio_cabral_dacar',
 'tasman_mohua',
 # Prontas e completas. Para ligar uma, tirar o # da linha. A leitura por alguém do povo é recomendada, mas não trava (Alberto, 27/12/2026).
 'rondon_nambikwara',        # leitura recomendada: povo Nambikwara (a WAS não conhece ninguém)
 'mackenzie_vancouver',      # leitura recomendada: Nação Nuxalk
 'la_perouse_botany_bay',    # leitura recomendada: comunidade aborígine de La Perouse
 'orundellico_wulaia',       # leitura recomendada: Comunidade Indígena Yagán de Bahía Mejillones
 'panara_villas_boas',       # leitura recomendada: Associação Iakiô, do povo Panará (a WAS não conhece ninguém)
]
LEVAS={'1.3.0':['taqulittuq_hall','bly_verne','david_neel_dalai_lama','kingsley_slessor','newby_thesiger'],'1.2.3':['taqulittuq_hall','bly_verne','david_neel_dalai_lama','kingsley_slessor','newby_thesiger']}   # --leva=1.2.3 junta estas às de PRONTAS e escreve em ../v1-novos-1.2.3/, sem tocar na 1.1.0
LEVA=next((a.split('=')[1] for a in sys.argv if a.startswith('--leva=')),'')
if LEVA: PRONTAS+=LEVAS[LEVA]; VER=LEVA; SAI=f'{B}/v1-novos-{LEVA}/series/encontros'
PRONTAS=PRONTAS[:next((int(a.split('=')[1]) for a in sys.argv if a.startswith('--quantas=')),None)]
OUTRAS=['/mishaps/stanley-livingstone','/mishaps/nansen-small-world','/accidental-discoveries/pitcairn-mutiny','/mishaps/john-ross-not-dead','/mishaps/manjiro-castaway','/mishaps/shackleton-remember-me','/mishaps/ada-blackjack-wrangel','/mishaps/tham-luang-rescue']
IDX={i['p']:i for i in json.load(open(R+'/v1/busca/indice.json'))['itens']}
def le(n):
    s=importlib.util.spec_from_file_location(n,f'{B}/historias/{n}.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); m.D['_n']=n; return m.D
def base(f): return f.get('casa') or 'leves-h/'+f['chave']   # casa: foto nossa, fora do Commons (caminho dentro de v1/, sem o tamanho)
def tem(f): return bool(f) and '@' not in json.dumps(f['leg'],ensure_ascii=False) and os.path.exists(f"{R}/v1/{base(f)}-1600.webp")
def menor(f): return next((w for w in (800,960) if os.path.exists(f"{R}/v1/{base(f)}-{w}.webp")),None)   # sem versão menor, usa só a de 1600
def lig(x,l): return x.replace('href="/','href="'+PRE[l]+'/')
def nome_antigo(p,l): return re.sub(r'(\d)\u2013(\d)',lambda m:m[1]+{'pt':' a ','en':' to ','es':' a ','fr':' à '}[l]+m[2],IDX[p]['l'][l][0])
def dia(l,n=''): a,m,d=DATAS.get(n,DATA).split('-'); return f'{int(d)} {MES[l].split()[int(m)-1]} {a}'
def selo(d,l): t,_=TIPO[d['tipo']]; k=list(TIPO).index(d['tipo']); return f'<span class="sr-selo en-t{k}">{t[l]}</span>'+('<span class="sr-selo en-was">WAS</span>' if d.get('was') else '')
def fatos(v): return '<div class="dw-facts en-fatos">'+''.join(f'<div class="dw-fact"><div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div></div>' for a,b in v)+'</div>'
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
ORG={'@type':'Organization','name':'World Adventure Society','url':SITE+'/'}
def url(l,s=''): return f'{SITE}{PRE[l]}/encounters'+('/'+s if s else '')
def figura(d,l):
    f=d.get('foto')
    if not tem(f): return f'<!--PEND--><p class="en-vaga">Falta a foto: {E((f or {}).get("arquivo","a escolher"))}</p><!--/PEND-->'
    u=W+base(f); m=menor(f); ss=(f'{u}-{m}.webp {m}w, ' if m else '')+f'{u}-1600.webp {f.get("w",1600)}w'; pag='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f['arquivo'].replace(' ','_'))
    return f'<figure class="dw-fig rd-abertura"><img src="{u}-1600.webp" srcset="{ss}" sizes="(max-width:820px) 100vw, 820px" alt="{E(f["alt"][l])}" class="dw-img"{' style="width:auto;max-width:100%;max-height:640px;margin:0 auto"' if f.get("alta") else ""} fetchpriority="high"><figcaption class="dw-cap">{f["leg"][l]}{"" if f.get("casa") else f' <a href="{pag}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.'}</figcaption></figure>'
def foto_corpo(f,l):   # foto no meio do texto: carrega só quando chega perto
    u=W+f['casa']; m=menor(f); ss=(f'{u}-{m}.webp {m}w, ' if m else '')+f'{u}-1600.webp {f["w"]}w'; return f'<figure class="dw-fig"><img src="{u}-1600.webp" srcset="{ss}" sizes="(max-width:820px) 100vw, 820px" width="{f["w"]}" height="{f["h"]}" alt="{E(f["alt"][l])}" class="dw-img" style="height:auto" loading="lazy" decoding="async"><figcaption class="dw-cap">{f["leg"][l]}</figcaption></figure>'
def sem(t): return ''.join(c for c in unicodedata.normalize('NFD',unescape(re.sub('<[^>]+>','',t)).lower()) if not unicodedata.combining(c))
def citado(n,h):   # a mesma busca do mini-mapa (doPagina): se o lugar aparece num parágrafo ou legenda da página, a ficha ganha o botão 'Ler na página'
    n=re.sub(r'\s*\([^)]*\)\s*$','',sem(n)).strip(); r=re.compile('(^|[^a-z0-9])'+re.escape(n)+'($|[^a-z0-9])')
    return any(r.search(x) and len(x)>20 for b in re.findall(r'<(?:p|li|figcaption)[ >].*?</(?:p|li|figcaption)>',h,re.S) for x in re.split(r'(?<=[.!?])\s+',sem(b)))
def mapa(d,l,resto):
    m=MAPAS[d['_n']]; ln=m.get('lin',[]); de=lambda i:[r for r,x in enumerate(ln) if i in x[5]] or -1
    c={'k':'V','so':1,'ord':1,'nm':1,'mg':1,'kt':LUGAR[l],'tk':LUGAR[l],**m['v'],'alt':m['cap'][l]+' '+LUGARES[l]+'; '.join(p[3][l] for p in m['pts'])+'.',
       'pts':[[p[1],p[0],p[3][l],p[2],p[4] and p[4][l],p[5][l]]+([de(i)] if ln else []) for i,p in enumerate(m['pts'])]}
    if ln: c['lin']=[{'n':n[l],'c':cor,'t':t,'d':x[l],'p':ROTAS[p] if isinstance(p,str) else p} for p,cor,t,n,x,_ in ln]
    j=E(json.dumps(c,ensure_ascii=False,separators=(',',':'))).replace('&quot;','"')
    p=m['pts'][0]; nome=p[3][l]; cap=f'<figcaption class="dw-cap"@K@>{m["cap"][l]} {CREDITO[l]}</figcaption>'
    f='\n'.join([LUGAR[l],nome]+([chr(160)] if len(nome)>30 else [])+([p[4][l]] if p[4] else [])+[p[5][l]])   # o que a ficha do primeiro ponto mostra; nome comprido pega duas linhas
    k='\n'.join([LUGAR[l]]+[x[3][l] for x in ln]) if ln else ''   # legenda das rotas, embaixo do mapa
    e=lambda t:E(t).replace('\n','&#10;')
    g=' style="--en-g:64px"' if citado(nome,resto+cap) else ''
    return f'<h2 class="dw-h2" id="mapa">{NOMAPA[l]}</h2><figure class="ds-fig-map wmm-espera"{g} data-f="{e(f)}" data-mm=\'{j}\'>'+cap.replace('@K@',f' data-k="{e(k)}"' if k else '')+'</figure>'
def historia(d,l,todas):
    h='<section id="inicio" class="dw-section"><div class="dw-wrap">'+figura(d,l)
    h+=f'<div class="dw-kicker">{NOME[l]} · {d["onde"][l]} · {d["quando"][l]}</div><p class="en-selos">{selo(d,l)}</p>'
    h+=f'<p class="dw-lead">{lig(d["lead"][l],l)}</p>'+fatos(zip(LADOS[l],(d['quem_a'][l],d['quem_b'][l])))
    b=d['corpo'][l]; fim=max(i for i,(t,_) in enumerate(b) if t=='p')
    for i,(t,x) in enumerate(b):
        if t=='f': h+=foto_corpo(d['fotos'][x],l); continue
        x=lig(x,l); h+=f'<h2 class="dw-h2">{x}</h2>' if t=='h' else f'<div class="ds-note{" en-casa" if t=="c" else ""}">{x}</div>' if t in 'nc' else f'<p class="dw-p">{x}</p>'
        if i==fim: h+='<!--MAPA-->'   # depois do texto, antes do quadro das dúvidas
    h+=f'<p class="dw-small"><strong>{FONTES[l]}{N if l=="fr" else ""}:</strong> '+' · '.join(f'<a href="{E(b)}" class="dw-link" target="_blank" rel="noopener">{E(a,quote=False)}</a>' for a,b,_ in d['fontes'])+'</p>'
    h+=f'<p class="dw-small">World Adventure Society · {AS[l].format(dia(l,d['_n']))}</p>'
    i=[x['slug'] for x in todas].index(d['slug']); o=(todas[i+1:]+todas[:i])[:3]   # as três seguintes, para todas receberem ligação
    if o: h+=f'<h2 class="dw-h2">{MAIS[l]}</h2><ul class="en-mais">'+''.join(f'<li><a class="dw-link" href="{PRE[l]}/encounters/{x["slug"]}">{x["nome"][l]}</a></li>' for x in o)+'</ul>'
    h=h.replace('<!--MAPA-->',mapa(d,l,h))
    no=[x['slug'] for x in todas]; h=re.sub(r'<a href="[^"]*/encounters/([a-z0-9-]+)" class="dw-link">(.*?)</a>',lambda m:m[0] if m[1] in no else m[2],h)   # irmã que está fora da lista vira texto sem ligação
    f=d.get('foto'); art={'@context':'https://schema.org','@type':'Article','@id':url(l,d['slug'])+'#article','headline':d['nome'][l].replace(N,' '),'description':d['seo_d'][l].replace(N,' '),'datePublished':DATAS.get(d['_n'],DATA),'inLanguage':BCP[l],'mainEntityOfPage':url(l,d['slug']),'isPartOf':{'@type':'CollectionPage','@id':url(l)+'#webpage','name':TIT[l].replace(N,' ')},'author':ORG,'publisher':ORG,'contentLocation':{'@type':'Place','name':d['onde'][l],'geo':{'@type':'GeoCoordinates','latitude':d['mapa'][0][0],'longitude':d['mapa'][0][1]}}}
    if tem(f): art['image']=W+base(f)+'-1600.webp'
    return f'<article id="was-encontros" lang="{BCP[l]}">{h}</div></section>{ld(art)}</article>'
def entrada(l,todas):
    h=f'<section id="inicio" class="dw-section"><div class="dw-wrap"><p class="dw-lead">{LEAD[l]}</p>{fatos(FATOS[l])}</div></section>'
    h+=f'<section id="casos" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{H_LISTA[l]}</h2><div class="dw-cards">'
    for d in todas:
        f=d.get('foto'); im=f'<img class="ds-card-img" src="{W}{f.get("cartao") or f"{base(f)}-{menor(f) or 1600}.webp"}" width="800" height="450" alt="" loading="lazy" decoding="async"'+(f' style="object-position:{f["pos"]}"' if f.get('pos') else '')+'>' if tem(f) else ''
        h+=f'<a class="ds-card{"" if im else " sr-sem"}" data-slug="{d["slug"]}" href="{PRE[l]}/encounters/{d["slug"]}">{im}<div class="ds-card-body"><div>{selo(d,l)}</div><div class="ds-meta">{d["onde"][l]} · {d["quando"][l]}</div><h3 class="dw-card-h">{d["nome"][l]}</h3><p class="dw-card-p">{d["resumo"][l]}</p></div></a>'
    h+=f'</div></div></section><section id="outras" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{H_OUTRAS[l]}</h2><p class="dw-p">{P_OUTRAS[l]}</p><ul class="en-mais">'
    for p in OUTRAS: h+=f'<li><a class="dw-link" href="{PRE[l]}{p}">{E(nome_antigo(p,l),quote=False)}</a></li>'
    pg={'@context':'https://schema.org','@type':'CollectionPage','@id':url(l)+'#webpage','url':url(l),'name':TIT[l].replace(N,' '),'description':SEO_D[l],'inLanguage':BCP[l],'publisher':ORG,'mainEntity':{'@type':'ItemList','numberOfItems':len(todas),'itemListElement':[{'@type':'ListItem','position':i+1,'url':url(l,d['slug']),'name':d['nome'][l].replace(N,' ')} for i,d in enumerate(todas)]}}
    return f'<article id="was-encontros" lang="{BCP[l]}">{h}</ul></div></section>{ld(pg)}</article>'
# altura da ficha do mini-mapa no celular: margens, espaços e botões (120px) + faixa 'Ler na página' (--en-g) + as linhas de data-f
FICHA='content:attr(data-f);content:attr(data-f) / "";order:1;display:block;flex:none;box-sizing:border-box;width:100%;margin:0;padding:calc(36px + var(--en-g,0px)) 16px 79px;border:1px solid #1d2630;border-top:4px solid #b90000;background:#11161d;color:transparent;font-size:15px;line-height:1.55;white-space:pre-line;user-select:none'
CSS_NOVO='''
/* ---- só da série Encontros ---- */
html:not(#sr_a):not(#sr_b):not(#sr_c):not(#sr_d):not(#sr_e) #was-encontros .sr-selo{display:inline-block;margin:0 8px 10px 0;padding:4px 10px;border-radius:4px;color:#fff!important;font:700 13px/1.35 Montserrat,system-ui,sans-serif;letter-spacing:0;text-transform:none}
@@CORES@@
html:not(#sr_a):not(#sr_b):not(#sr_c):not(#sr_d):not(#sr_e) #was-encontros .sr-selo.en-was{background:#8f0000!important}
#was-encontros .en-selos{margin:0 0 6px}
#was-encontros .en-fatos{margin:22px 0}
#was-encontros .en-casa{margin-top:20px}
#was-encontros .en-mais{max-width:820px;box-sizing:border-box;margin:0 auto 28px;padding-left:20px;line-height:1.5}
#was-encontros .en-mais li{margin:0 0 4px;color:inherit}
#was-encontros .en-mais a{display:inline-block;padding:9px 0}
/* mapa: a caixa de espera tem as medidas do mapa pronto (mini-mapa v8): largura do bloco, 2/1 até 61.5vh (regra do site, medida na tela em 27/12); no celular, borda a borda, 4/5 até 78vh e a ficha embaixo.
   A ficha (data-f) e a legenda das rotas (data-k) entram invisíveis, com o próprio texto, para o navegador guardar a altura certa em cada língua e largura. */
#was-encontros .ds-fig-map{margin:0 0 28px;max-width:none!important}
#was-encontros .ds-fig-map>figcaption{margin-top:10px}
#was-encontros .wmm-espera:not(.wmm-on){display:flex;flex-direction:column}
#was-encontros .wmm-espera>.wmm{flex:none}
#was-encontros .wmm-espera:not(.wmm-on)::before{content:"";display:block;flex:none;box-sizing:border-box;width:100%;aspect-ratio:2/1;max-height:61.5vh;min-height:225px;margin:0;background:#0a1622;border:1px solid #1d2630}
#was-encontros .wmm-espera>figcaption[data-k]::before{content:attr(data-k);content:attr(data-k) / "";display:block;visibility:hidden;box-sizing:border-box;height:34px;overflow:hidden}
#was-encontros .wmm-espera>.wmm-key+figcaption::before{display:none!important}
@media(max-width:701px){
#was-encontros .wmm-espera:not(.wmm-on)::before{aspect-ratio:4/5;max-height:78vh;min-height:300px}
#was-encontros .wmm-espera:not(.wmm-on)::after{@@FICHA@@}
#was-encontros .wmm-espera:has(>.wmm-fw.baixo:empty)::after{@@FICHA@@}
#was-encontros .wmm-espera:has(>.wmm-fw.baixo:empty){display:flex;flex-direction:column}
#was-encontros .wmm-espera:has(>.wmm-fw.baixo:empty)>.wmm-fw{display:none}
#was-encontros .wmm-espera>:is(figcaption,.wmm-key){order:2}
#was-encontros .wmm-espera>figcaption[data-k]::before{height:auto;padding:10px 2px 0;font-size:12.5px;line-height:23px;white-space:pre-line}
}
@media(max-width:600px){
#was-encontros .wmm-espera:not(.wmm-on)::before{width:100vw;margin-left:calc(50% - 50vw);border-left:0;border-right:0}
#was-encontros .wmm-espera::after{width:100vw!important;margin-left:calc(50% - 50vw)!important;border-left:0!important;border-right:0!important}
}
#was-encontros .wmm-nao{padding:28px 24px;border:1px solid #39434f;border-radius:5px;background:#1a212b;text-align:center}
#was-encontros .wmm-nao p{margin:0 0 18px;color:#e9ecef}
#was-encontros .wmm-nao a{display:inline-block;padding:10px 20px;border-radius:5px;background:#b90000;color:#fff;text-decoration:none;font-weight:600}
#was-encontros a:focus-visible{outline:3px solid #ffb4ab;outline-offset:3px}
html[data-tema="claro"] #was-encontros a:focus-visible{outline-color:#7a0d0d}
'''
def css():
    s=open(R+'/v1/series/series-1.0.0.css',encoding='utf8').read().split('*/',1)[1].strip()
    cor='\n'.join(f'html:not(#sr_a):not(#sr_b):not(#sr_c):not(#sr_d):not(#sr_e) #was-encontros .sr-selo.en-t{i}{{background:{c}!important}}' for i,(_,c) in enumerate(TIPO.values()))
    return f'/* encontros {VER} ({DATA}): as regras de series-1.0.0.css (cartões da entrada) + o que é só desta série. Gerado por ferramentas/series/encontros/aprovados/molde/gera.py. Nunca editar: versão nova. */\n{s}\n{CSS_NOVO.replace("@@CORES@@",cor).replace("@@FICHA@@",FICHA).strip()}\n'
def luz(c): v=[int(c[i:i+2],16)/255 for i in (1,3,5)]; v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def confere(todas,saida):
    e=[]
    for l in L:
        if len(SEO_T[l])>65 or len(SEO_D[l])>160: e.append(('SEO',l,len(SEO_T[l]),len(SEO_D[l])))
    for (n,l),h in saida.items():
        t=re.sub(r'<script.*?</script>|<[^>]+>',' ',h,flags=re.S)
        if re.search('[\u2013\u2014]|@LIC|@AUTOR|@@',t): e.append((n,l,'travessão ou marca'))
        for x in re.findall(r'href="(/[^"#]*)"',h):
            p=re.sub(r'^/(en|es|fr)(?=/)','',x)
            if (x!=p)!=(l!='pt'): e.append((n,l,'língua da ligação',x))
            if p not in IDX and p!='/encounters' and p[12:] not in [x['slug'] for x in todas]: e.append((n,l,'fora do índice ou história fora de PRONTAS',p))
        for tag in 'section div p ul li a article figure strong em h2 h3 span'.split():
            if len(re.findall(f'<{tag}[ >]',h))!=h.count(f'</{tag}>'): e.append((n,l,'etiqueta aberta',tag))
        if re.search(r'<img(?![^>]* alt=)',h): e.append((n,l,'foto sem alt'))
        for j in re.findall(r'ld\+json">(.*?)</script>',h,re.S): json.loads(j)
    for d in todas:   # mapa: um por página, inteiro, nas 4 línguas
        m=MAPAS[d['_n']]
        for l in L:
            h=saida[d['slug'],l]; c=re.findall(r"data-mm='([^']*)'",h)
            if len(c)!=1 or h.count('ds-fig-map')!=1: e.append((d['slug'],l,'mapas na página',len(c))); continue
            c=json.loads(unescape(c[0]))
            if CREDITO[l] not in h: e.append((d['slug'],l,'mapa sem crédito'))
            if [p[:2] for p in c['pts']]!=[[p[1],p[0]] for p in m['pts']] or not all(p[2] and p[5] for p in c['pts']): e.append((d['slug'],l,'pontos do mapa'))
            if any(len(p[5])>280 for p in c['pts']): e.append((d['slug'],l,'texto do ponto passa de 280 e seria cortado'))
    if not os.path.exists(f'{R}/{MINI}'): e.append(('mini-mapa não existe',MINI))
    for t,(_,c) in TIPO.items():
        k=1.05/(luz(c)+.05)
        if k<4.5: e.append(('contraste',t,round(k,2)))
    return e
def webflow(todas):
    itens=[{'fieldData':{'name':d['nome']['pt'],'slug':d['slug']},'linguas':{l:{'name':d['nome'][l],'chapeu':f"{NOME[l]} · {d['onde'][l]}",'resumo':d['resumo'][l],'titulo-seo':d['seo_t'][l],'descricao-seo':d['seo_d'][l],'quando':d['quando'][l],'onde':d['onde'][l],'foto-de-compartilhamento-worker':W+base(d['foto'])+'-1600.webp' if tem(d.get('foto')) else 'FALTA A FOTO'} for l in L}} for d in todas]
    pasta=f'{W}series/encontros/'
    return {'leia':'Nada foi gravado. Passos em ../LEIA.md. O mapa não pede linha nova: encontros-VER.js carrega o mini-mapa da WAS sozinho.','colecao':{'displayName':'Encontros','singularName':'Encontro','slug':'encounters','campos (todos PlainText)':['chapeu','resumo','titulo-seo','descricao-seo','quando','onde','foto-de-compartilhamento-worker'],'sem':'corpo: o texto vem do Worker'},
      'modelo':{'head':f'<link rel="stylesheet" href="{pasta}encontros-{VER}.css">','footer':f'<script src="{pasta}encontros-{VER}.js" defer></script>'},
      'entrada':{'title':NOME['pt'],'slug':'encounters','h1':TIT,'seo':{l:{'title':SEO_T[l],'description':SEO_D[l]} for l in L},'head':f'<link rel="stylesheet" href="{pasta}encontros-{VER}.css">','footer':f'<script src="{pasta}encontros-{VER}.js" defer></script>'},'itens':itens}
if __name__=='__main__':
    T=[le(n) for n in PRONTAS]; os.makedirs(SAI,exist_ok=True); S={}
    for l in L:
        S['entrada',l]=entrada(l,T)
        for d in T: S[d['slug'],l]=historia(d,l,T)
    P={k:re.sub(r'<!--PEND-->.*?<!--/PEND-->','',h,flags=re.S) for k,h in S.items()}
    for x in os.listdir(SAI):   # tira do rascunho as páginas de história que saiu da lista
        if x.endswith('.html'): os.remove(f'{SAI}/{x}')
    for (n,l),h in P.items(): open(f'{SAI}/{n}-{VER}-{l}.html','w',encoding='utf8').write(h)
    open(f'{SAI}/encontros-{VER}.css','w',encoding='utf8').write(css())
    open(f'{SAI}/encontros-{VER}.js','w',encoding='utf8').write(open(A+'/entra.js',encoding='utf8').read().replace('@@VER',VER).replace('@@MINI',MINI))
    json.dump(webflow(T),open(A+('/webflow-'+LEVA if LEVA else '/webflow')+'.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    if '--teste' in sys.argv:
        import teste; teste.grava(S,A+'/teste'+('-'+LEVA if LEVA else ''),VER)
    e=confere(T,P); print('OK' if not e else e); print(len(P),'páginas; maior',max(len(h.encode()) for h in P.values())//1024,'KB; faltam fotos:',[d['foto']['arquivo'] for d in T if not tem(d.get('foto'))]); sys.exit(bool(e))
