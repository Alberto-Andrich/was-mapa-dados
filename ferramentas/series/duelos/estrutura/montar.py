#!/usr/bin/env python3
"""Monta a série Duelo de ideias a partir dos textos em ../textos/<slug>.<lingua>.md. Não usa rede, não grava no Webflow, não publica.
Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/montar.py [opções]
  sem opção           lê os textos, confere e diz o que falta (não escreve nada)
  --gera              escreve as páginas em v1-novos/series/duelos/ e o webflow.json
  --fila=1            depois do ids.json: escreve fila/duelos-1.json, no formato de ferramentas/cms/fila/encontros-1.json
  --so=slug,slug      só estes, nesta ordem (sem isto, a ordem de ORDEM e depois os outros)
  --linguas=pt        só para ver um rascunho que ainda não tem as 4 línguas
  --rascunho-imagens  escreve imagens-RASCUNHO.json com o que os textos pedem, para completar legenda e alt e passar ao imagens.json
  --textos=PASTA --imagens=ARQ --mapas=ARQ --sai=PASTA   para o teste
O texto mora no Worker; o CMS guarda só endereço, título, SEO e cartão. Versão que já está em v1/ nunca é regravada: mudar VER."""
import json,os,re,sys,unicodedata,urllib.parse,yaml
from html import escape as E, unescape
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); sys.path[:0]=[A,R+'/ferramentas/fotos-leves']
from textos import *
from commons import chave
opt=lambda k,d='':next((a.split('=',1)[1] for a in sys.argv if a.startswith(f'--{k}=')),d)
VER=opt('ver','1.1.0'); DATA=opt('data','2026-12-28')          # dia da publicação: conferir antes de gerar (--data=AAAA-MM-DD)
DATAS={s:'2026-12-28' for s in ('haeckel-maclay-human-races','wallace-hampden-flat-earth','agassiz-hartt-muller-amazon-glacier','newton-cassini-shape-of-the-earth','wegener-geologists-continental-drift','muir-pinchot-hetch-hetchy')}   # o dia dos que já estavam no ar
ORDEM=list(CLASSE)                       # ordem da entrada: a de CLASSE, em textos.py. O que não estiver lá entra depois, em ordem de nome
OG='1.0.0'                               # número da foto de compartilhamento da entrada, que não mudou
TX=opt('textos',A+'/../textos'); NOVO=f'{A}/v1-novos/{VER}'; SAI=opt('sai',NOVO+'/series/duelos')
L=opt('linguas','pt,en,es,fr').split(','); N='\u00a0'; PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}; BCP={'pt':'pt-BR','en':'en','es':'es','fr':'fr'}
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}   # línguas do CMS
LOCP={'en':'6b084c5316d65d07bf2c66d0','es':'6b084c5316d65d07bf2c66d1','fr':'6b0db0cbbd280a2da6c9d11a'}                              # línguas das páginas
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'; SITE='https://www.worldadventuresociety.org'; PASTA='/duel-of-ideas'
MINI='v1/mini/mini-mapa-reportagens-v8.js'
IDX={i['p']:i for i in json.load(open(R+'/v1/busca/indice.json',encoding='utf8'))['itens']}
ORG={'@type':'Organization','name':'World Adventure Society','url':SITE+'/'}
avisos=[]; erros=[]
av=lambda *x:avisos.append(' '.join(map(str,x))); er=lambda *x:erros.append(' '.join(map(str,x)))

# ---------- leitura do .md ----------
def raso(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
def nome_campo(t): return re.sub(r'[^a-z0-9]+','-',raso(t)).strip('-')
CAMPO={}
for k,v in {'titulo':'titulo title nome h1','pergunta':'pergunta question','resumo':'resumo card cartao','titulo-seo':'titulo-seo seo-titulo title-seo','descricao-seo':'descricao-seo seo-descricao description-seo',
 'lado-a':'lado-a','lado-b':'lado-b','papel-a':'papel-a quem-a','papel-b':'papel-b quem-b','frase-a':'frase-a','frase-b':'frase-b','fim':'fim final end','lugar':'lugar onde place','anos':'anos quando datas years',
 'tempo':'linha-do-tempo linha-tempo tempo timeline linea-de-tiempo cronologia chronologie','errado':'contam-errado o-que-se-conta-errado conta-errado what-people-get-wrong lo-que-se-cuenta-mal lo-que-se-cuenta-errado ce-que-l-on-raconte-de-travers',
 'fontes':'fontes sources fuentes','ligacoes':'ligacoes links enlaces liens paginas-nossas para-ir-mais-longe read-on para-seguir-leyendo para-saber-mas pour-aller-plus-loin','imagens':'imagens images imagenes imagem',
 'decidiu':'o-que-decidiu decidiu','chapeu':'chapeu','tribunal':'tribunal','publicado':'publicado','atualizado':'atualizado','slug':'slug endereco','lingua':'lingua idioma','nota':'nota notas estado escrito situacao ligacoes-internas imagem-que-falta internal-links enlaces-internos liens-internes'}.items():
    for x in v.split(): CAMPO[x]=k
LISTAS={'tempo','fontes','ligacoes','imagens','tribunal'}
def plano(v):
    """valor do YAML em lista de linhas; '- 1687: texto' sem aspas vira dicionário, aqui volta a ser texto. Ficha de imagem fica como dicionário"""
    if v is None: return []
    if isinstance(v,list): return [x if isinstance(x,dict) and 'arquivo' in x else '; '.join(f'{a}: {b}' for a,b in x.items()) if isinstance(x,dict) else str(x) for x in v]
    if isinstance(v,dict): return [f'{a}: {b}' for a,b in v.items()]
    return [str(v)]
def separa(t):
    """devolve (campos, corpo). Cabeçalho entre --- e ---, ou tudo que vem antes do primeiro '## '."""
    t=t.replace('\r','').lstrip('\ufeff\n '); m=re.match(r'---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)(.*)',t,re.S)
    if m: return m[1],m[2]
    m=re.search(r'^## ',t,re.M); return (t[:m.start()],t[m.start():]) if m else (t,'')
def campos(cab):
    """o cabeçalho é YAML. Se não for YAML certo, lê linha a linha, com menos rigor"""
    try:
        y=yaml.safe_load(cab)
        if isinstance(y,dict):
            d={}
            for a,v in y.items():
                c=CAMPO.get(nome_campo(str(a)))
                if c: d[c]=plano(v)
                else: av('campo que não conheço:',a)
            return d
    except yaml.YAMLError as e: av('cabeçalho não é YAML certo, li linha a linha:',str(e).split(chr(10))[0])
    d={}; k=None
    for li in cab.split('\n'):
        m=re.match(r'^(?:[-*]\s+)?\**`?([A-Za-zÀ-ÿ][\wÀ-ÿ’\' -]{1,40}?)`?\**\s*:\**(?:\s+(.*)|\s*)$',li) if not li.startswith((' ','\t')) else None
        c=CAMPO.get(nome_campo(m[1])) if m else None
        if c and not (k in LISTAS and re.match(r'^[-*]\s',li)): k=c; d[k]=[(m[2] or '').strip()]
        elif li.startswith('# ') and 'titulo' not in d: d['titulo']=[li[2:].strip()]; k=None
        elif k and li.strip() and not re.match(r'^\s*(---+|```.*)\s*$',li): d[k].append(li.strip())
        elif m and not c and not k: av('campo que não conheço:',m[1])
    return {k:[x for x in v if x not in ('','|','>','>-')] for k,v in d.items()}
tira=lambda x:re.sub(r'^(?:[-*]|\d+[.)])\s+','',x).strip()
def aspas(x): x=x.strip(); return x[1:-1].strip() if len(x)>1 and x[0]==x[-1] and x[0] in '"\'' else x
def blocos(corpo):
    """[('h2',t),('h3',t),('p',t),('q',t),('l',[t])]"""
    o=[]
    for p in re.split(r'\n\s*\n|\n(?=#{1,4} )|(?<=\n)(?=#{1,4} )',corpo.strip()):
        p=p.strip()
        if not p or re.match(r'^(---+|<!--.*?-->)$',p,re.S): continue
        m=re.match(r'^(#{2,4}) (.*?)(?:\n(.*))?$',p,re.S)
        if m:
            o.append(('h2' if len(m[1])==2 else 'h3',m[2].strip(' #')))
            if m[3] and m[3].strip(): o+=blocos(m[3])
        elif p.startswith('# '): continue
        elif p.startswith('>'): o.append(('q',' '.join(x.lstrip('> ').strip() for x in p.split('\n'))))
        elif all(re.match(r'^(?:[-*]|\d+[.)]) ',x) or x.startswith('  ') for x in p.split('\n')): o.append(('l',[tira(x) for x in p.split('\n')]))
        else: o.append(('p',' '.join(x.strip() for x in p.split('\n'))))
    return o
def le_um(arq):
    cab,corpo=separa(open(arq,encoding='utf8').read()); d=campos(cab); b=blocos(corpo); b2=[]; fora=None
    for t,x in b:   # seção do corpo que é campo (linha do tempo, contam errado, fontes...) sai do corpo
        if t=='h2':
            c=CAMPO.get(nome_campo(x)); fim_=fora in ('fontes','nota'); fora=c if c in LISTAS|{'errado','nota'} else 'nota' if fim_ else None   # depois das fontes, o que não é campo é recado de redação
            if fim_ and not c: av(os.path.basename(arq),'seção depois das fontes ficou fora da página:',x)
            if fora: d.setdefault(fora,[]); continue
        if fora: d[fora]+=x if t=='l' else [x]
        else: b2.append((t,x))
    if b2 and b2[0][0]=='p' and re.match(r'^\*[^*]+ · [^*]+\*$',b2[0][1]): b2=b2[1:]   # a linha do cartão repetida no alto do texto
    d['corpo']=b2; return d

# ---------- texto em HTML ----------
def existe(p,slugs): return p in IDX or p==PASTA or (p.startswith(PASTA+'/') and p[len(PASTA)+1:] in slugs)
def linha(x,l,slugs=()):
    """negrito, itálico e ligação do markdown. Ligação nossa que ainda não está no ar vira texto simples, e o aviso diz qual."""
    def lig(m):
        t,u=m[1],m[2].strip(); u=u.replace(SITE,'') if u.startswith(SITE) else u; u=re.sub(r'^/(en|es|fr)(?=/)','',u) if u.startswith('/') else u
        if u.startswith('/'):
            if not existe(u.split('#')[0],slugs): av('ligação ainda fora do ar, ficou como texto:',u); return t
            return f'<a href="{PRE[l]}{u}" class="dw-link">{t}</a>'
        return f'<a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a>'
    x=E(x,quote=False); x=re.sub(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)',lig,x)
    x=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',x); x=re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])',r'<em>\1</em>',x); x=re.sub(r'(?<![\w/])_([^_\n]+?)_(?![\w/])',r'<em>\1</em>',x)
    return nbsp(x,l)
def nbsp(x,l):
    x=re.sub(r'(?<=\d) (?=\d{3}\b)',N,x)
    if l=='fr': x=re.sub(r' ([:;?!»])',N+r'\1',x).replace('« ','«'+N)
    return x
limpo=lambda h:unescape(re.sub(r'<[^>]+>','',h))
def um(d,k): return aspas(' '.join(tira(x) if len(d.get(k,[]))>1 else x for x in d.get(k,[])))
def dupla(x):
    """'Isaac Newton (1642 a 1727), matemático inglês' -> ('Isaac Newton','Matemático inglês, 1642 a 1727'). Aceita também | e ;. Duas pessoas no mesmo lado: 'Hartt (1840 a 1878), geólogo, e Müller (1822 a 1897), naturalista' -> uma frase para cada uma"""
    v=re.split(r',?\s+(?:e|and|y|et)\s+(?=[A-ZÀ-Ý][^,()]*\([^)]*\d)',x)
    if len(v)>1 and all(re.match(r'^[^(,]+\([^)]*\d[^)]*\)\s*,',i) for i in v):
        g=[re.match(r'^([^(]+?)\s*\(([^)]*)\)\s*,\s*(.+)$',i).groups() for i in v]; return ' + '.join(a for a,_,_ in g),'; '.join(f"{a.split()[-1] if len({q[0].split()[-1] for q in g})==len(g) else a}, {c.strip(' *.')}, {b.replace(' ',N)}" for a,b,c in g)
    m=re.match(r'^([^(,|;]+?)\s*\(([^)]*\d[^)]*)\)\s*[,;|]\s*(.+)$',x)
    if m: return m[1].strip(' *'),m[3][0].upper()+m[3][1:].strip(' *.')+', '+m[2].replace(' ',N)
    for s in ('|',';',' · ',', '):
        if s in x: a,b=x.split(s,1); return a.strip(' *'),b.strip(' *')
    return x.strip(' *'),''
def data_texto(x):
    x=tira(x).strip('|').strip(); m=re.match(r'^\**(.{2,40}?)\**\s*(?::\**|\||·|\u2013|\u2014)\s+(.+)$',x) or re.match(r'^\**([^,*]{2,30})\**[,.]\s+(.+)$',x)
    return (m[1].strip(' *'),m[2].strip()[:1].upper()+m[2].strip()[1:]) if m else None
def fonte(x):
    x=tira(x).strip('|').strip(); m=re.search(r'\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)',x)
    if m: return m[1],m[2]
    m=re.search(r'<?(https?://[^\s>|]+)>?',x)
    if not m: return x,''
    return (x[:m.start()].strip(' |:·,<(') or urllib.parse.urlparse(m[1]).netloc),m[1].rstrip('.,;)')
def fim_de(x):
    r=raso(x); o=[k for k,p in (('aberto','abert|abiert|open|ouvert'),('valores','valor|value|valeur'),('pedacos','pedaco|parte|partly|partie|piece|part of|raison|razon'),('prova','prova|prueba|preuve|evidence|proof')) if re.search(p,r)]
    return o[0] if o else None

# ---------- juntar as 4 línguas ----------
def carrega():
    G={}
    for a in sorted(os.listdir(TX)) if os.path.isdir(TX) else []:
        m=re.match(r'^([a-z0-9-]+)\.(pt|en|es|fr)\.md$',a)
        if m: G.setdefault(m[1],{})[m[2]]=le_um(f'{TX}/{a}')
    so=[x for x in opt('so').split(',') if x]; ordem=so or [s for s in ORDEM if s in G]+[s for s in sorted(G) if s not in ORDEM]; ordem=[s for s in ordem if s in so or s not in SEGURADOS]; D=[]
    for s in ordem:
        if s not in G: er(s,'não achei os textos'); continue
        falta=[l for l in L if l not in G[s]]
        if falta: av(f'{s}: ainda sem',', '.join(falta),'(fica de fora desta vez)'); continue
        D.append(junta(s,G[s]))
    return D
def junta(s,g):
    d={'slug':s,'imagens_ficha':[x for x in g['pt'].get('imagens',[]) if isinstance(x,dict)],'imagens_pedidas':[f"{x['arquivo']} ({x.get('uso','')})" if isinstance(x,dict) else tira(x) for x in g['pt'].get('imagens',[])]}
    for k in ('titulo','pergunta','titulo-seo','descricao-seo','frase-a','frase-b','lugar','anos'):
        d[k]={l:um(g[l],k) for l in L}
        for l in L:
            if not d[k][l]: er(s,l,'sem o campo',k)
    d['resumo']={l:um(g[l],'resumo') or d['descricao-seo'][l] for l in L}
    for z in 'ab':
        q={l:dupla(um(g[l],'lado-'+z)) for l in L}; d['nome-'+z]={l:q[l][0] for l in L}; d['papel-'+z]={l:(lambda x:x[:1].upper()+x[1:])(um(g[l],'papel-'+z) or q[l][1]) for l in L}
        for l in L:
            if not q[l][0]: er(s,l,'sem o campo lado-'+z)
    f={l:fim_de(um(g[l],'fim')) for l in L}; d['fim']=f['pt']
    if len(set(f.values()))>1 or not f['pt']: er(s,'etiqueta do fim não bate nas 4 línguas ou não é uma das três:',f)
    d['errado']={l:g[l].get('errado',[]) for l in L}; d['tempo']={l:[data_texto(x) for x in g[l].get('tempo',[]) if not re.match(r'^[|\s:-]+$',x)] for l in L}
    d['fontes']={l:[tira(x).strip('| ') for x in g[l].get('fontes',[]) if x.strip('|- :')] for l in L}
    d['longe']={l:[tira(x) for x in g[l].get('ligacoes',[])] for l in L}
    for k in ('decidiu','chapeu'): d[k]={l:um(g[l],k) for l in L}
    tb=lambda l:[x for x in d['longe'][l]+[tira(x) for x in g[l].get('tribunal',[])] if '/court-of-history/' in x]   # a linha do Tribunal vira o bloco próprio
    d['trib']={l:tb(l) for l in L}; d['tribunal']=list(dict.fromkeys(p for x in d['trib']['pt'] for p in re.findall(r'/court-of-history/[a-z0-9-]+',x))); d['longe']={l:[x for x in d['longe'][l] if x not in d['trib'][l]] for l in L}
    d['corpo']={l:g[l]['corpo'] for l in L}; d['lados']={}; d['antes']={}; d['depois']={}
    for l in L: d['antes'][l],d['lados'][l],d['depois'][l]=parte(d,l)
    return d
def parte(d,l):
    """acha a parte 'os dois lados': a primeira seção com dois ### (ou com 'dois lados' no título); sem ###, dois parágrafos."""
    b=d['corpo'][l]; ini=[i for i,(t,_) in enumerate(b) if t=='h2']+[len(b)]; pre=b[:ini[0]]; S=[b[ini[i]:ini[i+1]] for i in range(len(ini)-1)]
    k=next((i for i,s in enumerate(S) if sum(t=='h3' for t,_ in s)==2),None)
    if k is None: k=next((i for i,s in enumerate(S) if re.search('dois lados|two sides|dos lados|dos bandos|deux cotes|deux camps',raso(s[0][1]))),None)
    if k is None: er(d['slug'],l,'não achei a parte "Os dois lados" (## com dois ### dentro)'); return b,None,[]
    s=S[k]; h=[i for i,(t,_) in enumerate(s) if t=='h3']
    if len(h)==2:
        a,z=s[h[0]+1:h[1]],s[h[1]+1:]; intro=s[1:h[0]]
        for x,y in ((h[0],'a'),(h[1],'b')): d['nome-'+y][l]=s[x][1]   # o nome do quadro é o do ###
    else:
        p=s[1:]; intro=[]
        if len(p)%2: er(d['slug'],l,'"Os dois lados" sem ### e com número ímpar de parágrafos: não sei onde separar')
        a,z=p[:len(p)//2],p[len(p)//2:]
    ig=lambda x:re.sub(r'[^a-z0-9]','',raso(x))
    for v,y in ((a,'a'),(z,'b')):   # a frase justa repetida no começo do lado: já aparece no quadro
        if v and v[0][0] in 'pq' and ig(v[0][1])==ig(d['frase-'+y][l]): del v[0]
    return pre+[x for q in S[:k] for x in q],{'h':s[0][1],'intro':intro,'a':a,'b':z},[x for q in S[k+1:] for x in q]

# ---------- fotos e mapas (escolhidos e conferidos à mão) ----------
FOTOS=json.load(open(opt('imagens',A+'/imagens.json'),encoding='utf8')); MAPAS=json.load(open(opt('mapas',A+'/mapas.json'),encoding='utf8'))
def acha(base,w):
    """a foto leve no disco: em v1/ ou, se for recorte ou desenho nosso que ainda não subiu, em v1-novos/"""
    return next((x for x in (f'{R}/v1/{base}-{w}.webp',f'{NOVO}/{base}-{w}.webp') if os.path.exists(x)),None)
def foto(d,papel):
    """'casa' = arquivo nosso (recorte, desenho); com 'arquivo' junto, a legenda leva a ligação do original. 'reserva' = ficha usada enquanto a principal não tem versão leve"""
    return ficha(d,papel,FOTOS.get(d['slug'],{}).get(papel))
def ficha(d,papel,f):
    if not f: return None
    f=dict(f); f['base']=f.get('casa') or 'leves-h/'+chave(f['arquivo'])
    if f.get('teste'): return f
    x=acha(f['base'],1600)
    if not x: av(d['slug'],papel,'foto sem versão leve ainda:',f['base'],'(usei a reserva)' if f.get('reserva') else ''); return ficha(d,papel,f.get('reserva'))
    if 'v1-novos' in x: av(d['slug'],papel,'foto só em v1-novos/, copiar para v1/ junto com as páginas:',f['base'])
    if '@' in json.dumps([f['leg'],f['alt']],ensure_ascii=False): av(d['slug'],papel,'legenda com marca @ por resolver'); return None
    return f
def tam(f):
    from PIL import Image
    return Image.open(f['teste'].replace('@',A) if f.get('teste') else acha(f['base'],1600)).size
def url_foto(f,w=1600): return f['teste'].replace('@/','https://teste.local/') if f.get('teste') else f"{W}{f['base']}-{w}.webp"
def menor(f): return None if f.get('teste') else next((w for w in (800,960) if acha(f['base'],w)),None)
def srcset(f,sizes):
    m=menor(f); w,h=tam(f)
    if not m or m>=w: return f'src="{url_foto(f)}" width="{w}" height="{h}"'
    return f'src="{url_foto(f)}" srcset="{url_foto(f,m)} {m}w, {url_foto(f)} {w}w" sizes="{sizes}" width="{w}" height="{h}"'
def commons(f): return '' if not f.get('arquivo') or f.get('teste') else f' <a href="https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(f["arquivo"].replace(" ","_"))}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.'
def abertura(d,l):
    f=foto(d,'abertura')
    if not f: return ''
    w,h=tam(f); alta=h>w*.8; peq=w<1000   # em pé ou quase quadrada: inteira, sem ocupar a tela toda
    return f'<figure class="dw-fig rd-abertura{" du-alta" if alta else " du-pequena" if peq else ""}"><img {srcset(f,"(max-width:820px) 100vw, "+("820px" if alta or peq else "1220px"))} alt="{E(f["alt"][l])}" class="dw-img" fetchpriority="high"><figcaption class="dw-cap">{nbsp(f["leg"][l],l)}{commons(f)}</figcaption></figure>'
SETAS='<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 32h17M9 17l13 15L9 47M60 32H43M55 17 42 32l13 15"/><circle cx="32" cy="32" r="5" fill="currentColor" stroke="none"/></svg>'
def html(b,l,sl): 
    o=''
    for t,x in b:
        if t=='h2': o+=f'<h2 class="dw-h2">{linha(x,l,sl)}</h2>'
        elif t=='h3': o+=f'<h3 class="dw-h3">{linha(x,l,sl)}</h3>'
        elif t=='q': o+=f'<div class="ds-note">{linha(x,l,sl)}</div>'
        elif t=='l': o+='<ul class="ds-list">'+''.join(f'<li>{linha(i,l,sl)}</li>' for i in x)+'</ul>'
        else: o+=f'<p class="dw-p">{linha(x,l,sl)}</p>'
    return o
def no_corpo(d,l,sl):
    """a parte de depois dos lados; a foto 'corpo', se houver, fecha a primeira seção ('O que decidiu')"""
    b=d['depois'][l]; f=foto(d,'corpo'); i=[k for k,(t,_) in enumerate(b) if t=='h2'][1:2]
    if not f or not i: return html(b,l,sl)
    w,h=tam(f); return html(b[:i[0]],l,sl)+f'<figure class="dw-fig du-foto{" du-alta" if h>w*.8 else ""}"><img {srcset(f,"(max-width:820px) 100vw, 820px")} alt="{E(f["alt"][l])}" class="dw-img" loading="lazy" decoding="async"><figcaption class="dw-cap">{nbsp(f["leg"][l],l)}{commons(f)}</figcaption></figure>'+html(b[i[0]:],l,sl)
def lados(d,l,sl):
    s=d['lados'][l]; f={z:foto(d,z) for z in 'ab'}; par=all(f.values())   # retrato só entra se houver os dois: lados iguais
    o=f'<h2 class="dw-h2" id="lados">{linha(s["h"],l,sl)}</h2>'+html(s['intro'],l,sl)+'<div class="du-lados">'
    for z in 'ab':
        im=f'<img {srcset(f[z],"164px")} alt="{E(f[z]["alt"][l])}" loading="lazy" decoding="async"{chr(32)+"style="+chr(34)+"object-position:"+f[z]["pos"]+chr(34) if f[z].get("pos") else ""}>' if par else ''
        pp=f'<p class="du-papel">{linha(d["papel-"+z][l],l,sl)}</p>' if d['papel-'+z][l] else ''
        o+=f'<section class="du-lado" aria-labelledby="lado-{z}"><div class="du-quem">{im}<div><h3 class="du-nome" id="lado-{z}">{linha(d["nome-"+z][l],l,sl)}</h3>{pp}</div></div><p class="du-ideia"><span class="du-rot">{IDEIA[l]}</span>{linha(d["frase-"+z][l],l,sl)}</p><div>{html(s[z],l,sl)}</div></section>'
        if z=='a': o+=f'<div class="du-meio" aria-hidden="true">{SETAS}</div>'
    o+='</div>'
    if par: o+=f'<p class="du-cred"><strong>{RETRATOS[l]}{N if l=="fr" else ""}:</strong> '+' '.join(nbsp(f[z]['leg'][l],l)+commons(f[z]) for z in 'ab')+'</p>'
    return o
def dia(l,s=''): a,m,d=DATAS.get(s,DATA).split('-'); return f'{int(d)} {MES[l].split()[int(m)-1]} {a}'
def selo(k,l,lido=True): return f'<span class="sr-selo du-{k}">'+(f'<span class="du-lido">{COMO[l]} </span>' if lido else '')+FIM[k][0][l]+'</span>'
def sem(t): return raso(unescape(re.sub('<[^>]+>','',t)))
def citado(n,h):   # a mesma busca do mini-mapa: se o lugar aparece no texto, a ficha ganha o botão 'Ler na página'
    n=re.sub(r'\s*\([^)]*\)\s*$','',sem(n)).strip(); r=re.compile('(^|[^a-z0-9])'+re.escape(n)+'($|[^a-z0-9])')
    return any(r.search(x) and len(x)>20 for b in re.findall(r'<(?:p|li|figcaption)[ >].*?</(?:p|li|figcaption)>',h,re.S) for x in re.split(r'(?<=[.!?])\s+',sem(b)))
def mapa(d,l,resto):
    """igual ao dos Encontros. mapas.json: {slug:{v,cap{4},pts:[[lat,lon,'poi'|'cid',nome{4},data{4}|null,texto{4}]],lin:[[[lon,lat]...],cor,'line'|'dash',nome{4},texto{4},[pontos]]}}"""
    m=MAPAS.get(d['slug'])
    if not m: return ''
    ln=m.get('lin',[]); de=lambda i:[r for r,x in enumerate(ln) if i in x[5]] or -1
    c={'k':'V','so':1,'ord':1,'nm':1,'mg':1,'kt':LUGAR[l],'tk':LUGAR[l],**m['v'],'alt':m['cap'][l]+' '+LUGARES[l]+'; '.join(p[3][l] for p in m['pts'])+'.','pts':[[p[1],p[0],p[3][l],p[2],p[4] and p[4][l],p[5][l]]+([de(i)] if ln else []) for i,p in enumerate(m['pts'])]}
    if ln: c['lin']=[{'n':n[l],'c':cor,'t':t,'d':x[l],'p':p} for p,cor,t,n,x,_ in ln]
    j=E(json.dumps(c,ensure_ascii=False,separators=(',',':'))).replace('&quot;','"')
    p=m['pts'][0]; nome=p[3][l]; cap=f'<figcaption class="dw-cap"@K@>{m["cap"][l]} {CREDITO[l]}</figcaption>'
    f='\n'.join([LUGAR[l],nome]+([chr(160)] if len(nome)>30 else [])+([p[4][l]] if p[4] else [])+[p[5][l]]); k='\n'.join([LUGAR[l]]+[x[3][l] for x in ln]) if ln else ''
    e=lambda t:E(t).replace('\n','&#10;'); g=' style="--en-g:64px"' if citado(nome,resto+cap) else ''
    return f'<h2 class="dw-h2" id="mapa">{NOMAPA[l]}</h2><figure class="ds-fig-map wmm-espera"{g} data-f="{e(f)}" data-mm=\'{j}\'>'+cap.replace('@K@',f' data-k="{e(k)}"' if k else '')+'</figure>'

# ---------- ponte com o Tribunal, nos dois sentidos ----------
CASOS=[p for p in IDX if p.startswith('/court-of-history/')]
c=lambda s:'/court-of-history/'+s
# casos que conversam com cada duelo, por palavra do endereço. Se o texto trouxer ligação para o Tribunal, ela vem primeiro
PAR=[('haeckel|maclay',['when-did-the-first-people-reach-the-americas','darwin-or-wallace-evolution']),('hampden|flat|plana',['first-around-the-world-elcano-or-enrique','where-was-columbus-born','darwin-or-wallace-evolution']),
 ('agassiz|hartt|muller',['darwin-or-wallace-evolution','who-reached-brazil-first']),('newton|cassini',['who-found-the-source-of-the-nile','peary-cook-north-pole']),('wegener',['who-saw-antarctica-first-1820','peary-cook-north-pole']),
 ('muir|pinchot',['who-discovered-machu-picchu','when-did-the-first-people-reach-the-americas']),('merian',['darwin-or-wallace-evolution']),('zimbabwe|caton',['who-discovered-machu-picchu','is-the-vinland-map-a-fake']),('hokule|sharp',['norse-in-america-where-was-vinland','first-around-the-world-elcano-or-enrique']),
 ('tharp',['piri-reis-map-antarctica']),('messner|habeler',['everest-first-summit-1924-or-1953','bonatti-k2-1954-oxygen']),('rondon|ihering',['who-reached-brazil-first'])]
def rico(x,l,sl):
    """item de lista: endereço solto (/explorers/x) vira ligação com o nome da página"""
    x=re.sub(r'(?<![\w(./:])(/(?:[a-z0-9-]+/)+[a-z0-9-]+)',lambda m:f'[{limpo(h1(m[1],l))}]({m[1]})' if m[1] in IDX else m[1],x); return linha(x,l,sl)
def casos(d,todos):
    o=[p for p in d['tribunal'] if p in IDX]+[c(x) for r,v in PAR if re.search(r,d['slug']) for x in v]; o=[p for p in dict.fromkeys(o) if p in IDX]
    i=[x['slug'] for x in todos].index(d['slug']); resto=[p for p in CASOS if p not in o]
    return (o+[resto[(i*3+k)%len(resto)] for k in range(0 if o else 2)])[:3]
def h1(p,l): return nbsp(E((IDX[p]['l'].get(l) or IDX[p]['l']['pt'])[2] or IDX[p]['l'][l][0],quote=False).replace(N,' '),l)
def ponte(l,icone,h,p,itens,todos_t,todos_u,idd): return f'<aside class="du-ponte" id="{idd}"><img src="{W}icones-cabecalho/{icone}-1.svg" width="72" height="72" alt="" loading="lazy" decoding="async"><div><h2>{h}</h2><p>{p}</p><ul>'+''.join(f'<li><a href="{PRE[l]}{u}">{t}</a></li>' for u,t in itens)+f'<li><a class="du-todos" href="{PRE[l]}{todos_u}">{todos_t}</a></li></ul></div></aside>'
def para_tribunal(l,ps,d=None):
    """se o texto do duelo trouxe a sua frase sobre o Tribunal ('**No Tribunal da História:** frase. [título](/court-of-history/x)'), vale ela"""
    p,nomes=TRIB_P[l],{}
    if d and d['trib'][l]:
        x=d['trib'][l][0]; nomes={u:t for y in d['trib'][l] for t,u in re.findall(r'\[([^\]]+)\]\((/court-of-history/[a-z0-9-]+)\)',y)}
        q=re.sub(r'^\*\*[^*]+\*\*\s*:?\s*','',x); q=re.sub(r'\[[^\]]+\]\([^)]+\)[.]?','',q).strip(); p=linha(q[0].upper()+q[1:],l) if len(q)>20 else p
    return ponte(l,'tribunal',TRIB[l],p,[(u,linha(nomes[u],l) if u in nomes else h1(u,l)) for u in ps],TRIB_T[l],'/court-of-history','no-tribunal')
def volta(l,caso,todos):
    """o bloco que vai no fim de cada página do Tribunal: os duelos que ligam para aquele caso primeiro, até três"""
    i=CASOS.index(caso) if caso else 0; o=[d for d in todos if caso and caso in casos(d,todos)]; o+=[d for d in todos[i%len(todos):]+todos[:i%len(todos)] if d not in o]
    st=re.sub(r'/\*.*?\*/\n?','',PONTE_CSS.replace('@@ID','#was-duelos-volta'),flags=re.S).replace('\n','')
    return f'<div id="was-duelos-volta" class="dw-section" lang="{BCP[l]}"><style>{VOLTA_CORES}{st}</style><div class="dw-wrap">'+ponte(l,'duelos',VOLTA[l],VOLTA_P[l],[(f'{PASTA}/{d["slug"]}',linha(d["titulo"][l],l)) for d in o[:3]],VOLTA_T[l],PASTA,'nos-duelos')+'</div></div>'

# ---------- páginas ----------
def url(l,s=''): return f'{SITE}{PRE[l]}{PASTA}'+('/'+s if s else '')
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
def migalha(l,*x): return {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':u} for i,(n,u) in enumerate([({'pt':'Início','en':'Home','es':'Inicio','fr':'Accueil'}[l],SITE+(PRE[l] or '/')),(NOME[l],url(l)),*x])]}
def duelo(d,l,todos):
    sl=[x['slug'] for x in todos]; ab=abertura(d,l); alta='du-alta' in ab; h=f'<section id="inicio" class="dw-section"><div class="dw-wrap"><div class="du-topo{" du-topo-alta" if alta else ""}">{ab}<div>'
    h+=f'<div class="dw-kicker">{linha(d["chapeu"][l],l) or NOME[l]+" · "+linha(d["lugar"][l],l)} · {linha(d["anos"][l],l)}</div><p class="du-selos">{selo(d["fim"],l)}{" <span>"+linha(d["decidiu"][l],l)+"</span>" if d["decidiu"][l] else ""}</p><p class="du-pergunta">{linha(d["pergunta"][l],l)}</p>'
    b=d['antes'][l]; k=len(b) if alta and all(t=='p' for t,_ in b) else 1   # foto em pé: a cena inteira ao lado dela
    if b and b[0][0]=='p': h+=f'<p class="dw-lead">{linha(b[0][1],l,sl)}</p>'+html(b[1:k],l,sl)+'</div></div>'+html(b[k:],l,sl)
    else: h+='</div></div>'+html(b,l,sl)
    h+=lados(d,l,sl)+no_corpo(d,l,sl)
    h+=f'<aside class="du-errado"><h2>{ERRADO[l]}</h2>'+''.join(f'<p>{linha(tira(x),l,sl)}</p>' for x in d['errado'][l])+'</aside>'
    h+=f'<h2 class="dw-h2" id="tempo">{TEMPO[l]}</h2><ol class="du-tl">'+''.join(f'<li><b>{linha(a,l)}</b><span>{linha(b,l,sl)}</span></li>' for a,b in filter(None,d['tempo'][l]))+'</ol><!--MAPA-->'
    if d['longe'][l]: h+=f'<h2 class="dw-h2">{LONGE[l]}</h2><ul class="du-mais du-longe">'+''.join(f'<li>{rico(x,l,sl)}</li>' for x in d['longe'][l])+'</ul>'
    h+=para_tribunal(l,casos(d,todos),d)
    i=sl.index(d['slug']); r=todos[i+1:]+todos[:i]; ar=set(CLASSE.get(d['slug'],([],))[0]); o=r[:2]; o+=[x for x in r[2:] if ar&set(CLASSE.get(x['slug'],([],))[0])][:2]
    if o: h+=f'<h2 class="dw-h2">{MAIS[l]}</h2><ul class="du-mais">'+''.join(f'<li><a class="dw-link" href="{PRE[l]}{PASTA}/{x["slug"]}">{linha(x["titulo"][l],l)}</a></li>' for x in o)+'</ul>'
    h+=f'<h2 class="dw-h2" id="fontes">{FONTES[l]}</h2><ul class="du-fontes">'+''.join(f'<li>{linha(x,l,sl) if "](" in x else (lambda n,u:f"<a href={chr(34)}{E(u)}{chr(34)} class={chr(34)}dw-link{chr(34)} target={chr(34)}_blank{chr(34)} rel={chr(34)}noopener{chr(34)}>{linha(n,l)}</a>" if u else linha(n,l))(*fonte(x))}</li>' for x in d['fontes'][l])+'</ul>'
    h+=f'<p class="dw-small">World Adventure Society · {AS[l].format(dia(l,d["slug"]))}</p>'
    h=h.replace('<!--MAPA-->',mapa(d,l,h)); f=foto(d,'abertura'); m=MAPAS.get(d['slug'])
    a={'@context':'https://schema.org','@type':'Article','@id':url(l,d['slug'])+'#article','headline':limpo(linha(d['titulo'][l],l)).replace(N,' '),'alternativeHeadline':limpo(linha(d['pergunta'][l],l)).replace(N,' '),'description':d['descricao-seo'][l].replace(N,' '),'datePublished':DATAS.get(d['slug'],DATA),'inLanguage':BCP[l],'mainEntityOfPage':url(l,d['slug']),'isPartOf':{'@type':'CollectionPage','@id':url(l)+'#webpage','name':NOME[l]},'about':[{'@type':'Thing','name':limpo(linha(d['nome-'+z][l],l))} for z in 'ab'],'author':ORG,'publisher':ORG}
    if m: a['contentLocation']={'@type':'Place','name':d['lugar'][l],'geo':{'@type':'GeoCoordinates','latitude':m['pts'][0][0],'longitude':m['pts'][0][1]}}
    if f and not f.get('teste'): a['image']=url_foto(f)
    return f'<article id="was-duelos" lang="{BCP[l]}">{h}</div></section>{ld(a)}{ld({"@context":"https://schema.org",**migalha(l,(a["headline"],url(l,d["slug"])))})}</article>'
def mini(d,z,f):
    """miniatura do cartão (webp de 384x480 para retrato, 768x480 para a foto): já no corte de 'pos', sem subir a foto grande na entrada"""
    from PIL import Image
    n=f'cartao-{d["slug"]}-{z}-{VER}.webp'; x=f'{SAI}/{n}'
    if '--gera' in sys.argv and n not in MINIS:
        MINIS.add(n); os.makedirs(SAI,exist_ok=True); im=Image.open(acha(f['base'],1600)).convert('RGB'); w,h=im.size; W_,H_=(768,480) if z=='abertura' else (384,480)
        if f.get('inteira'):   # peça que não se corta: cabe toda, sobre a cor da borda da foto
            c=im.resize((1,1),box=(0,0,w//12,h)).getpixel((0,0)); o=Image.new('RGB',(W_,H_),c); r=im.copy(); r.thumbnail((W_,H_),Image.LANCZOS); o.paste(r,((W_-r.width)//2,(H_-r.height)//2)); o.save(x,quality=72,method=6); return f'{W}series/duelos/{n}'
        px,py=[float(v)/100 for v in re.findall(r'[\d.]+',f.get('pos') or '50% 0%' )][:2]; k=max(W_/w,H_/h); cw,ch=W_/k,H_/k; X,Y=max(0,(w-cw)*px),max(0,(h-ch)*py); cw,ch=min(cw,w-X),min(ch,h-Y)
        im.resize((W_,H_),Image.LANCZOS,box=(X,Y,X+cw,Y+ch)).save(x,quality=72,method=6)
    return f'{W}series/duelos/{n}'
MINIS=set()
def cartao(d,l):
    f={z:foto(d,z) for z in ('a','b','abertura')}; teste=any(x and x.get('teste') for x in f.values())
    im=lambda z,cl='':f'<img{cl} src="{url_foto(f[z]) if teste else mini(d,z,f[z])}" width="{768 if z=="abertura" else 384}" height="480" alt="" loading="lazy" decoding="async">'
    if f['a'] and f['b']: return '<div class="du-par">'+im('a')+im('b')+'</div>'
    return im('abertura',' class="ds-card-img"') if f['abertura'] else ''
def filtros(l,todos):
    """a barra só aparece com script (hidden). As opções são só as que existem"""
    o=lambda k,T,i:f'<label><span>{FILTRO[k][l]}</span><select data-k="{k}"><option value="">{FILTRO["todos"][l]}</option>'+''.join(f'<option value="{v}">{n[l]}</option>' for v,n in T.items() if any(v in (CLASSE.get(d["slug"],([],[],[]))[i] if i<3 else [d["fim"]]) for d in todos))+'</select></label>'
    dd=E(json.dumps({k:FILTRO[k][l] for k in ('conta','conta1','nada')},ensure_ascii=False))
    return f'<form id="du-filtro" class="du-filtro" role="search" hidden data-t="{dd}"><label class="du-busca"><span>{FILTRO["busca"][l]}</span><input type="search" autocomplete="off" enterkeyhint="search"></label><details class="du-mf"><summary>{FILTRO["mais"][l]}</summary><div class="du-sel">{o("area",AREA,0)}{o("epoca",EPOCA,1)}{o("lugar",ONDE,2)}{o("final",{k:v[0] for k,v in FIM.items()},3)}</div></details><p class="du-conta"><output aria-live="polite"></output><button type="button" hidden>{FILTRO["limpa"][l]}</button></p></form>'
def entrada(l,todos):
    h=f'<section id="inicio" class="dw-section"><div class="dw-wrap"><p class="du-pergunta">{SUB[l]}</p><p class="dw-lead">{LEAD[l]}</p></div></section>'
    h+=f'<section id="casos" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{H_LISTA[l]}</h2>{filtros(l,todos)}<div class="dw-cards">'
    for d in todos:
        im=cartao(d,l); C=CLASSE.get(d['slug'],([],[],[])); tx=' '.join(dict.fromkeys(re.sub(r'[^a-z0-9]+',' ',raso(' '.join([d['nome-a'][l],d['nome-b'][l],d['papel-a'][l],d['papel-b'][l]]+[AREA[x][l] for x in C[0]]+[ONDE[x][l] for x in C[2]]))).split()))
        h+=f'<a class="ds-card{"" if "ds-card-img" in im else " sr-sem"}" data-slug="{d["slug"]}" data-area="{" ".join(C[0])}" data-epoca="{" ".join(C[1])}" data-lugar="{" ".join(C[2])}" data-final="{d["fim"]}" data-b="{tx}" href="{PRE[l]}{PASTA}/{d["slug"]}">{im}<div class="ds-card-body"><div>{selo(d["fim"],l)}</div><div class="ds-meta">{linha(d["lugar"][l],l)} · {linha(d["anos"][l],l)}</div><h3 class="dw-card-h">{linha(d["titulo"][l],l)}</h3><p class="du-q">{linha(d["pergunta"][l],l)}</p><p class="dw-card-p">{linha(d["resumo"][l],l)}</p></div></a>'
    h+=f'</div></div></section><section id="finais" class="dw-section"><div class="dw-wrap"><h2 class="dw-h2">{H_FINS[l]}</h2><ul class="du-fins">'+''.join(f'<li>{selo(k,l,False)}<br>{FIM[k][1][l]}</li>' for k in FIM)+'</ul>'
    ps=list(dict.fromkeys(x for i in range(3) for d in todos for x in casos(d,todos)[i:i+1]))[:3]
    h+=para_tribunal(l,ps)+f'<h2 class="dw-h2">{H_OUTRAS[l]}</h2><ul class="du-mais">'+''.join(f'<li><a class="dw-link" href="{PRE[l]}{p}">{n[l]}</a></li>' for p,n in SERIES.items())+'</ul></div></section>'
    pg={'@context':'https://schema.org','@type':'CollectionPage','@id':url(l)+'#webpage','url':url(l),'name':NOME[l],'description':SEO_D[l],'inLanguage':BCP[l],'publisher':ORG,'breadcrumb':migalha(l),'mainEntity':{'@type':'ItemList','numberOfItems':len(todos),'itemListElement':[{'@type':'ListItem','position':i+1,'url':url(l,d['slug']),'name':limpo(linha(d['titulo'][l],l)).replace(N,' ')} for i,d in enumerate(todos)]}}
    return f'<article id="was-duelos" lang="{BCP[l]}">{h}{ld(pg)}</article>'

# ---------- css e js ----------
le=lambda p:open(p,encoding='utf8').read()
PONTE_CSS=le(A+'/ponte.css').strip()
VOLTA_CORES='#was-duelos-volta{--du-t:#fff;--du-s:#c9d0d8;--du-l:#39434f;--du-a:#64aaff;padding-top:0;padding-bottom:20px}html[data-tema="claro"] #was-duelos-volta{--du-t:#1a1d21;--du-s:#4a5361;--du-l:#d0cabd;--du-a:#a3180f}#was-duelos-volta .du-ponte h2{margin:0 0 10px;padding:0;border:0;color:var(--du-t);font:700 23px/1.25 Montserrat,system-ui,sans-serif}#was-duelos-volta a:focus-visible{outline:3px solid #ffb4ab;outline-offset:3px}html[data-tema="claro"] #was-duelos-volta a:focus-visible{outline-color:#7a0d0d}'
def css():
    enc=le(R+'/v1/series/encontros/encontros-1.2.3.css'); base,resto=enc.split('*/',1)[1].split('/* ---- só da série Encontros ---- */')
    mp=resto[resto.index('/* mapa: a caixa de espera'):resto.index('#was-encontros a:focus-visible')].replace('#was-encontros','#was-duelos').strip()
    cor='\n'.join(f'html:not(#sr_a):not(#sr_b):not(#sr_c):not(#sr_d):not(#sr_e) #was-duelos .sr-selo.du-{k}{{background:{v[2]}!important}}' for k,v in FIM.items())
    s=le(A+'/duelos.css').replace('@@CORES@@',cor).replace('@@PONTE@@','#was-duelos{--du-a:#64aaff}\nhtml[data-tema="claro"] #was-duelos{--du-a:#a3180f}\n'+PONTE_CSS.replace('@@ID','#was-duelos')).replace('@@MAPA@@',mp)
    return f'/* duelos {VER} ({DATA}): cartões e caixa do mapa de encontros-1.2.3.css + o que é só do Duelo de ideias. Gerado por ferramentas/series/duelos/estrutura/montar.py. Nunca editar: versão nova. */\n{base.strip()}\n{s.strip()}\n'
def js(): return le(A+'/entra.js').replace('@@VER',VER).replace('@@MINI',MINI)

# ---------- conferência ----------
def luz(c): v=[int(c[i:i+2],16)/255 for i in (1,3,5)]; v=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
def pal(b): return sum(len(' '.join(x) .split()) if t=='l' else len(x.split()) for t,x in b if t in 'plq')
def confere(D,P):
    for l in L:
        for k,t,m in (('SEO da entrada',SEO_T[l],65),('descrição da entrada',SEO_D[l],160)):
            if len(t)>m: er(l,k,len(t))
    for d in D:
        s=d['slug']
        for l in L:
            for k,m in (('titulo-seo',65),('descricao-seo',160),('pergunta',70),('resumo',300)):
                if len(d[k][l])>m: er(s,l,k,f'{len(d[k][l])} letras, o limite é {m}')
            if not d['titulo-seo'][l].endswith('| WAS'): av(s,l,'titulo-seo sem "| WAS" no fim')
            if not 4<=len(d['tempo'][l])<=6: av(s,l,'linha do tempo com',len(d['tempo'][l]),'datas (o molde pede de 4 a 6)')
            if None in d['tempo'][l]: er(s,l,'linha do tempo: não entendi a data de uma linha')
            if len(d['fontes'][l])<3: er(s,l,'menos de 3 fontes')
            for x in d['fontes'][l]:
                if 'http' not in x: av(s,l,'fonte sem endereço:',x[:60])
            if not d['errado'][l]: er(s,l,'sem "O que se conta errado"')
            for a,b in (('antes','antes'),('depois','depois')):
                if [t for t,_ in d[a][l]]!=[t for t,_ in d[b]['pt']]: av(s,l,f'blocos diferentes do português na parte "{a}"')
            if len(d['tempo'][l])!=len(d['tempo']['pt']): av(s,l,'linha do tempo com outro número de datas')
            x=d['lados'][l]
            if x:
                a,b=pal(x['a']),pal(x['b'])
                if not a or not b: er(s,l,'um dos lados está vazio')
                elif max(a,b)>min(a,b)*1.35: av(s,l,f'os dois lados têm tamanhos diferentes: {a} e {b} palavras')
        n=pal(d['corpo']['pt'])+len(d['frase-a']['pt'].split())+len(d['frase-b']['pt'].split())+sum(len(x.split()) for x in d['errado']['pt'])
        d['palavras']=n
        if not 600<=n<=900: av(s,f'{n} palavras em português (o molde pede de 600 a 900)')
        if s not in MAPAS: av(s,'falta o mapa em mapas.json')
        ft=[z for z in ('abertura',) if not foto(d,z)]; s in CLASSE or er(s,'sem linha em CLASSE, em textos.py')
        if ft: av(s,'falta foto em imagens.json:',', '.join(ft)+'. O texto pede:',' / '.join(d['imagens_pedidas']) or 'nada')
    for (n,l),h in P.items():
        t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',h,flags=re.S); v=re.sub(r'<[^>]+>','\n',t)
        if re.search('[\u2013\u2014]',v): er(n,l,'travessão:',re.search('.{0,30}[\u2013\u2014].{0,30}',v)[0])
        if re.search(r'@@|\*\*|\]\(|\[(?:lida|trecho)|\(mem[óo]ria|\((?:aguardar|awaiting|pendiente|en attente)',v): er(n,l,'marca de rascunho no texto:',re.search(r'.{0,30}(?:@@|\*\*|\]\(|\[(?:lida|trecho)|\(mem[óo]ria|\((?:aguardar|awaiting|pendiente|en attente)).{0,30}',v)[0])
        for x in re.findall(r'href="(/[^"#]*)"',h):
            p=re.sub(r'^/(en|es|fr)(?=/)','',x)
            if (x!=p)!=(l!='pt'): er(n,l,'língua da ligação',x)
            if not existe(p,[d['slug'] for d in D]): er(n,l,'ligação que não existe',p)
        for tag in 'section div p ul ol li a article aside figure strong em h2 h3 span b'.split():
            if len(re.findall(f'<{tag}[ >]',h))!=h.count(f'</{tag}>'): er(n,l,'etiqueta aberta',tag)
        if re.search(r'<img(?![^>]* alt=)',h): er(n,l,'foto sem alt')
        for j in re.findall(r'ld\+json">(.*?)</script>',h,re.S): json.loads(j)
        if h.count('ds-fig-map')>1: er(n,l,'mais de um mapa')
        for j in re.findall(r"data-mm='([^']*)'",h):
            c=json.loads(unescape(j))
            if any(len(p[5])>280 for p in c['pts']): er(n,l,'texto de ponto do mapa passa de 280')
    for k,(_,_,c) in FIM.items():
        if 1.05/(luz(c)+.05)<4.5: er('contraste da etiqueta',k)

# ---------- Webflow e fila ----------
def campos_cms(d,l):
    f=foto(d,'abertura') or foto(d,'a')
    return {'name':limpo(linha(d['titulo'][l],l)),'chapeu':d['chapeu'][l] or f"{NOME[l]} · {d['lugar'][l]}",'resumo':d['resumo'][l],'titulo-seo':d['titulo-seo'][l],'descricao-seo':d['descricao-seo'][l],'quando':d['anos'][l],'onde':d['lugar'][l],'foto-de-compartilhamento-worker':url_foto(f) if f and not f.get('teste') else 'FALTA A FOTO'}
def webflow(D):
    p=f'{W}series/duelos/'; css_=f'<link rel="stylesheet" href="{p}duelos-{VER}.css">'; js_=f'<script src="{p}duelos-{VER}.js" defer></script>'
    og='<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\\} }}">'
    return {'leia':'Nada foi gravado. Passos em WEBFLOW.md.','colecao':{'displayName':'Duelo de ideias','singularName':'Duelo','slug':'duel-of-ideas','campos (todos PlainText)':['chapeu','resumo','titulo-seo','descricao-seo','quando','onde','foto-de-compartilhamento-worker']},
     'modelo':{'head':css_+'\n'+og,'footer':js_},
     'entrada':{'criar':{'site_id':'5c8fb586e1e6032286bcf1ef','title':NOME['pt'],'slug':'duel-of-ideas','duplicateOf':'6b317b7d564f46cadb4c9b90','draft':True,'seo':{'title':SEO_T['pt'],'description':SEO_D['pt']},'openGraph':{'titleCopied':True,'descriptionCopied':True,'imageUrl':None}},'h1':NOME['pt'],'head':css_+f'\n<meta property="og:image" content="{p}og-entrada-{OG}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">','footer':js_,
      'linguas':{l:{'localeId':LOCP[l],'title':NOME[l],'seo':{'title':SEO_T[l],'description':SEO_D[l]},'h1':f'<h1 class="pg-avex-head-title">{NOME[l]}</h1>'} for l in ('en','es','fr')}},
     'criar_itens':{'cmsLocaleIds':'todas','isDraft':True,'items':[{'fieldData':{'name':campos_cms(d,'pt')['name'],'slug':d['slug']}} for d in novos(D)]},
     'cartoes':{d['slug']:{'novo':d in novos(D),'mudou':d in mudou(D),'linguas':{l:campos_cms(d,l) for l in L}} for d in D}}
def mudou(D):
    f=R+'/ferramentas/cms/fila/duelos-1.json'; j={(i['slug'],i['lingua']):i['fieldData'] for i in json.load(open(f,encoding='utf8'))['itens']} if os.path.exists(f) else {}
    return [d for d in D if any((d['slug'],l) in j and j[d['slug'],l]!=campos_cms(d,l) for l in L)]
def novos(D):
    ids=json.load(open(A+'/ids.json')) if os.path.exists(A+'/ids.json') else {}; f=R+'/ferramentas/cms/fila/duelos-1.json'; ja={i['slug'] for i in json.load(open(f))['itens']} if os.path.exists(f) else set()
    return [d for d in D if d['slug'] not in ja]   # os seis da primeira leva já estão no CMS e na fila 1
def fila(D,n):
    ids=json.load(open(A+'/ids.json')); col=ids.pop('colecao'); it=[]
    if n!='1': D=novos(D)+mudou(D)   # os novos e, dos que já estão no ar, só os que mudaram no cartão ou no SEO
    for d in D:
        if not ids.get(d['slug']): er('sem id em ids.json:',d['slug']); continue
        for l in L:
            c=campos_cms(d,l)
            if c['foto-de-compartilhamento-worker']=='FALTA A FOTO': er(d['slug'],'sem foto de compartilhamento: não entra na fila')
            it.append({'id':ids[d['slug']],'cmsLocaleId':LOC[l],'slug':d['slug'],'lingua':l,'fieldData':c})
    if erros: return
    os.makedirs(A+'/fila',exist_ok=True); json.dump({'colecao':col,'aviso':f'Duelo de ideias {VER}: {len(D)} duelos. Só cartão e SEO; o texto mora no Worker.','itens':it},open(f'{A}/fila/duelos-{n}.json','w',encoding='utf8'),ensure_ascii=False); print('fila',len(it),'itens')

def paginas(D):
    P={('entrada',l):entrada(l,D) for l in L}; P.update({(d['slug'],l):duelo(d,l,D) for d in D for l in L})
    P.update({('volta-'+(p.split('/')[-1] if p else 'entrada'),l):volta(l,p,D) for p in ['']+CASOS for l in L}); return P
if __name__=='__main__':
    D=carrega()
    if not D: print('Nenhum duelo com as 4 línguas em',os.path.normpath(TX)); [print(' aviso:',x) for x in avisos]; sys.exit(1)
    if erros and any(not d['lados'][l] for d in D for l in L): [print(' ERRO:',x) for x in erros]; sys.exit(1)
    P=paginas(D); confere(D,P); testando=any(f.get('teste') for v in FOTOS.values() for f in v.values())
    if '--gera' in sys.argv:
        if os.path.exists(f'{R}/v1/series/duelos/duelos-{VER}.css') and not opt('sai'): sys.exit(f'{VER} já está em v1/: mudar VER')
        os.makedirs(SAI,exist_ok=True); [os.remove(f'{SAI}/{x}') for x in os.listdir(SAI) if x.endswith('.html') and f'-{VER}-' in x]
        for (n,l),h in P.items(): open(f'{SAI}/{n}-{VER}-{l}.html','w',encoding='utf8').write(h)
        open(f'{SAI}/duelos-{VER}.css','w',encoding='utf8').write(css()); open(f'{SAI}/duelos-{VER}.js','w',encoding='utf8').write(js())
        if not testando: json.dump(webflow(D),open(A+'/webflow.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
        [os.remove(f'{SAI}/{x}') for x in os.listdir(SAI) if x.startswith('cartao-') and x.endswith(f'-{VER}.webp') and x not in MINIS]
        print(len(P),'páginas em',os.path.relpath(SAI,R),'; maior',max(len(h.encode()) for h in P.values())//1024,'KB')
    if opt('fila'): fila(D,opt('fila'))
    if '--rascunho-imagens' in sys.argv:
        o={}
        for d in D:
            for x in d['imagens_ficha']:
                u=raso(x.get('uso','')); k='a' if 'lado a' in u else 'b' if 'lado b' in u else 'corpo' if u.startswith('corpo') else 'abertura' if 'abertura' in u else 'outra: '+x['arquivo']
                o.setdefault(d['slug'],{})[k]={'arquivo':x['arquivo'],'leg':{l:f"@{x.get('uso','')}. {x.get('autor','')}, {x.get('licenca','')}." for l in L},'alt':{l:'@' for l in L},'conferida':x.get('conferida','')}
        json.dump(o,open(A+'/imagens-RASCUNHO.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print('imagens-RASCUNHO.json: tirar o @ de cada legenda e alt depois de escrever e conferir')
    for d in D: print(f"{d['slug']}: {d.get('palavras')} palavras, fim {d['fim']}, {len(d['fontes']['pt'])} fontes")
    for x in dict.fromkeys(avisos): print(' aviso:',x)
    for x in dict.fromkeys(erros): print(' ERRO:',x)
    print('OK' if not erros else f'{len(dict.fromkeys(erros))} erros'); sys.exit(bool(erros))
