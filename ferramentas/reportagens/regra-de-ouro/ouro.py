"""Motor da REGRA DE OURO (29/12/2026): o bloco "Quem esteve lá" + "Lugares desta história" do fim de cada reportagem, e os links do texto.
Quem usa: montagem/montar.py de cada reportagem. Os dados ficam em montagem/ouro_dados.py; retratos, nomes e datas em gente.py; os guias em lugares.py. Guia: ../REGRA-DE-OURO.md.
Pessoa ou lugar com página em v1/busca/indice.json sai com link. Pessoa sem página sai sem link, com o endereço previsto guardado em gente.py (ligar.py liga quando a página existir)."""
import os,re,sys
from html import escape as E
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(B+'/../../..')
if B not in sys.path: sys.path.insert(0,B)
from gente import GENTE
from lugares import LUGAR
from PIL import Image
L=('pt','en','es','fr'); W='https://was-mapa-dados.albertoandrich.workers.dev/'
q=lambda *a: dict(zip(L,a))
ROT={'k':q('Pessoas e lugares','People and places','Personas y lugares','Personnes et lieux'),
 'h':q('Quem esteve lá','Who was there','Quién estuvo allí','Qui y était'),
 's':q('Gente que passou pelos lugares desta reportagem. Toque no nome para ler a história de cada um.','People who passed through the places in this story. Tap a name to read each life.','Gente que pasó por los lugares de este reportaje. Toque un nombre para leer cada historia.','Ceux qui sont passés par les lieux de ce reportage. Touchez un nom pour lire leur histoire.'),
 'l':q('Lugares desta história','Places in this story','Lugares de esta historia','Les lieux de cette histoire'),
 'ls':q('Os guias do site para quem quer ir, ou conhecer melhor.','Our guides for anyone who wants to go, or to know the place better.','Las guías del sitio para quien quiera ir, o conocer mejor.','Les guides du site pour qui veut y aller, ou mieux connaître.'),
 'c':q('Créditos dos retratos','Portrait credits','Créditos de los retratos','Crédits des portraits'),
 'cl':q('As fotos dos lugares têm o crédito na página de cada guia.','Photos of the places are credited on each guide’s page.','Las fotos de los lugares llevan su crédito en la página de cada guía.','Les photos des lieux sont créditées sur la page de chaque guide.'),
 'dp':q('domínio público','public domain','dominio público','domaine public'),'rec':q('recorte da WAS','cropped by WAS','recorte de la WAS','recadrage de la WAS'),
 'ret':q('Retrato de {}','Portrait of {}','Retrato de {}','Portrait de {}')}
def nome(s,l): n=GENTE[s]['n']; return n if isinstance(n,str) else n[l]
def datas(s,l): d=GENTE[s]['d']; return d if isinstance(d,str) else d[l]
def temos(s): f=GENTE[s].get('f'); return bool(f) and os.path.exists(f'{R}/v1/{f}')
def recorta(s,sai):
    """retrato 4:5 com a cabeça inteira: centro x, topo e altura em fração da foto"""
    g=GENTE[s]; im=Image.open(f"{R}/v1/{g['f']}").convert('RGB'); w,h=im.size; cx,t,a=g['r']; a=min(a*h,h-t*h); la=a*.8; assert la<=w,s
    x=min(max(0,cx*w-la/2),w-la); im.crop((round(x),round(t*h),round(x+la),round(t*h+a))).resize((256,320),Image.LANCZOS).save(sai,quality=80,method=6)
def iniciais(s,l):
    n=GENTE[s].get('i') or ''.join(p[0] for p in nome(s,'pt').split() if p[0].isupper())[:2]
    raios=''.join(f'<path d="M80 22v{9 if i%3 else 15}" transform="rotate({i*15} 80 100)"/>' for i in range(24))
    return f'<svg class="wnro-i" viewBox="0 0 160 200" aria-hidden="true" focusable="false"><rect width="160" height="200" fill="#1d2a3a"/><g stroke="#c9a45c" stroke-width="1.6" fill="none"><circle cx="80" cy="100" r="54"/><circle cx="80" cy="100" r="78" stroke-opacity=".55"/>{raios}</g><text x="80" y="{116 if len(n)<3 else 112}" text-anchor="middle" fill="#f4ecd8" font-family="Montserrat,Arial,sans-serif" font-weight="800" font-size="{46 if len(n)<3 else 34}">{n}</text></svg>'
def ligado(u,IDX): return u in IDX
def bloco(l,D,inl,PRE,IDX,PASTA,VER):
    p=''; cr=[]
    for s,t in sorted(D.PESSOAS,key=lambda x:not ligado('/explorers/'+x[0],IDX)):  # com página primeiro
        u='/explorers/'+s; n=E(nome(s,l),quote=False)
        if temos(s):
            f=f'<img src="{W}{PASTA}/retrato-{s}-{VER}.webp" width="256" height="320" alt="{E(ROT["ret"][l].format(nome(s,l)))}" loading="lazy" decoding="async">'
            c=GENTE[s]['c']; cr.append(f'{n}{" :" if l=="fr" else ":"} {E(ROT["dp"][l] if c=="pd" else c.replace("pd",ROT["dp"][l]),quote=False)}')
        else: f=iniciais(s,l)
        tt=f'<a href="{PRE[l]}{u}">{n}</a>' if ligado(u,IDX) else n
        p+=f'<li class="wnro-c{"" if ligado(u,IDX) else " so"}">{f}<div><h3 class="wnro-n">{tt}</h3><p class="wnro-d">{E(datas(s,l),quote=False)}</p><p class="wnro-f">{inl(t[l],l)}</p></div></li>'
    g=''
    for s,t in D.LUGARES:
        u='/destinations/'+s; assert u in IDX,('guia fora do índice',u); x=LUGAR[s]
        with Image.open(f"{R}/v1/{x['f']}") as i: w,a=i.size
        g+=f'<li class="wnro-g"><img src="{W}v1/{x["f"]}" width="{w}" height="{a}" alt="" loading="lazy" decoding="async" style="object-position:{x.get("p","50% 50%")}"><div><h3 class="wnro-n"><a href="{PRE[l]}{u}">{E(x["n"][l],quote=False)}</a></h3><p class="wnro-f">{inl(t[l],l)}</p></div></li>'
    t=lambda k:E(ROT[k][l],quote=False)
    cred=f'<details class="wnro-cr"><summary>{t("c")}</summary><p>{"; ".join(cr)}. Wikimedia Commons, {t("rec")}. {t("cl")}</p></details>'
    return f'<div class="wnro"><p class="wnro-k">{t("k")}</p><h2 class="wnro-h">{t("h")}</h2><p class="wnro-s">{t("s")}</p><ul class="wnro-p">{p}</ul><h2 class="wnro-h dois" id="lugares-desta-historia">{t("l")}</h2><p class="wnro-s">{t("ls")}</p><ul class="wnro-l{" seis" if len(D.LUGARES) in (5,6) else ""}">{g}</ul>{cred}</div>'
def secao(l,D,inl,PRE,IDX,PASTA,VER,k): return f'<section class="{k}-s" id="quem-esteve-la">{bloco(l,D,inl,PRE,IDX,PASTA,VER)}</section>'
def item_nav(l): return f'<li><b></b><a href="#quem-esteve-la">{E(ROT["h"][l],quote=False)}</a></li>'
def mencoes(l,D,PRE,IDX,SITE):
    o=[]
    for s,_ in D.PESSOAS:
        m={'@type':'Person','name':nome(s,l)}
        if ligado('/explorers/'+s,IDX): m['url']=f'{SITE}{PRE[l]}/explorers/{s}'
        o.append(m)
    return o+[{'@type':'Place','name':LUGAR[s]['n'][l],'url':f'{SITE}{PRE[l]}/destinations/{s}'} for s,_ in D.LUGARES]
def liga_texto(s,l,D,IDX):
    """primeira vez que cada nome aparece no texto corrido vira link; quem já tem link no texto, ou ainda não tem página, fica como está"""
    bl=re.split(r'(\n\n+)',s)
    for u,f in D.LINKS:
        if f']({u})' in s: raise SystemExit(f'{l}: {u} já tem link no texto, tirar de LINKS')
        achou=False
        for i,b in enumerate(bl):
            if b.startswith(('#','@','[FOTO','[INFO','[MAPA','[TEMPO')) or not b.strip(): continue
            ini=b.find(' | ')+3 if b.startswith(('[CRIANCA]','[FUNDO]')) else 0
            livre=[(m.start(),m.end()) for m in re.finditer(r'\[[^\]]+\]\([^)]*\)',b)]
            for m in re.finditer(r'(?<!\w)'+re.escape(f[l])+r'(?!\w)',b):
                if m.start()<ini or any(x<=m.start()<y for x,y in livre): continue
                achou=True
                if u in IDX: bl[i]=b[:m.start()]+f'[{f[l]}]({u})'+b[m.end():]
                break
            if achou: break
        assert achou,(l,u,f[l],'não achei no texto')
    return ''.join(bl)
def css(k): return open(B+'/ouro.css',encoding='utf8').read().replace('@@K',k)
def retratos(D,P,VER):
    for s,_ in D.PESSOAS:
        if temos(s): recorta(s,f'{P}/retrato-{s}-{VER}.webp')
def confere(l,D,h,IDX,k):
    e=[]; b=re.search(r'<section class="'+k+r'-s" id="quem-esteve-la">.*?</section>',h,re.S)
    if not b: return ['sem o bloco da regra de ouro']
    b=b[0]; lig=sum(('/explorers/'+s) in IDX for s,_ in D.PESSOAS)
    if not 6<=len(D.PESSOAS)<=10: e.append(f'pessoas {len(D.PESSOAS)}')
    if not 4<=len(D.LUGARES)<=8: e.append(f'lugares {len(D.LUGARES)}')
    if lig<4: e.append(f'só {lig} pessoas com página')
    if h.find(b)>h.find('id="fontes"'): e.append('bloco depois das fontes')
    for s,t in D.PESSOAS+D.LUGARES:
        if not all(t[x] for x in L): e.append('língua faltando '+s)
        if len({tuple(sorted(re.findall(r'\(#([^)]+)\)',t[x]))) for x in L})!=1: e.append('fontes diferentes entre as línguas: '+s)
        if re.search(r'\.\s+\S',re.sub(r'\b(St|Mt)\.','',t[l])): e.append('mais de uma frase: '+s)
    for s,t in D.PESSOAS:
        if '](#' not in t[l]: e.append('pessoa sem fonte: '+s)
    return e
