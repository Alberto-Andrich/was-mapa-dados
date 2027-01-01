#!/usr/bin/env python3
"""Página de pré-visualização num arquivo só por língua, para abrir com dois cliques, sem rede: css, retratos e fotos vão dentro do arquivo. Não é o que vai ao ar.
O mapa aparece como foto da tela (feita antes com olha.py ... mapa). Foto que ainda não foi gerada: quadro cinza, ou uma parecida que já temos, sempre com a etiqueta "foto provisória".
Uso: python3 -B previa.py <pasta com as telas do mapa> <pasta de saída>"""
import base64,io,json,os,re,sys,urllib.parse
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(A); R=os.path.abspath(F+'/../../..'); TELA,SAI=sys.argv[1:3]
sys.path[:0]=[A,R+'/ferramentas/fotos-leves']
import olha,rotulos; from commons import chave
W='https://was-mapa-dados.albertoandrich.workers.dev/'; V=olha.VER; cache={}
def emb(im,larg=1200):
    im=im.convert('RGB')
    if im.width>larg: im=im.resize((larg,round(im.height*larg/im.width)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=74); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def uri(u):
    u=urllib.parse.unquote(u); u=u[len(W):] if u.startswith(W) else u
    if u not in cache:
        if u.endswith('.svg'): cache[u]='data:image/svg+xml;base64,'+base64.b64encode(open(R+'/'+u,'rb').read()).decode(); return cache[u]
        p=F+'/publicar/'+os.path.basename(u) if '/reportagens/' in u else R+'/'+u
        g=re.search(r'leves-h/(.+)-(?:1600|800)\.webp$',u)
        if os.path.isfile(p): cache[u]=emb(Image.open(p))
        elif g and g[1] in olha.PARECIDA: cache[u]=emb(Image.open(f'{R}/v1/leves-h/{olha.PARECIDA[g[1]]}-1600.webp'))
        elif g: cache[u]='data:image/svg+xml;base64,'+base64.b64encode(olha.vaga(g[1]).encode()).decode()
        else: raise SystemExit('falta '+p)
    return cache[u]
prov={chave(f['arquivo']) for f in rotulos.FOTOS.values() if not os.path.exists(f"{R}/v1/leves-h/{chave(f['arquivo'])}-1600.webp")}
T=dict(pt=('PRÉVIA, NÃO PUBLICADA','foto provisória','tema','Aqui entra o mapa interativo'),en=('PREVIEW, NOT PUBLISHED','placeholder photo','theme','The interactive map goes here'),es=('VISTA PREVIA, NO PUBLICADA','foto provisional','tema','Aquí va el mapa interactivo'),fr=('APERÇU, NON PUBLIÉ','photo provisoire','thème','La carte interactive vient ici'))
os.makedirs(SAI,exist_ok=True)
for l in rotulos.L:
    h=open(f'{F}/publicar/corpo-{V}-{l}.html',encoding='utf8').read(); css=open(f'{F}/publicar/conservar-preservar-{V}.css',encoding='utf8').read()
    h=re.sub(r'<script.*?</script>','',h,flags=re.S); h=re.sub(r' srcset="[^"]*" sizes="[^"]*"','',h); h=re.sub(r' onerror="[^"]*"','',h)
    for k in prov: h=re.sub(r'(<figure class="wnel-ft[^"]*")(>(?:(?!</figure>).)*?'+re.escape(k)+')',r'\1 data-prov="'+T[l][1]+r'"\2',h,count=1,flags=re.S)
    h=re.sub(r'(<img src=")([^"]+)',lambda m:m[1]+uri(m[2]),h)
    m=Image.open(f'{TELA}/{l}-1280-escuro-mapa.png').crop((140,82,1140,582)); h=re.sub(r'<figure class="ds-fig-map" data-mm="[^"]*">',f'<figure class="ds-fig-map"><img src="{emb(m)}" alt="{T[l][3]}" style="display:block;width:100%;height:auto">',h)
    h=re.sub(r'href="(/[^"]*)"',r'href="https://www.worldadventuresociety.org\1"',h)
    css=re.sub(r'url\((https:[^)]+)\)',lambda m:'url('+uri(m[1])+')',css); css=re.sub(r'@media\(max-width:640px\)\{header\.pg-avex-section\{[^}]*\}\}','',css,count=1)
    capa=' · '+dict(pt='foto de abertura provisória',en='placeholder opening photo',es='foto de apertura provisional',fr='photo d’ouverture provisoire')[l] if chave(rotulos.FOTOS['capa']['arquivo']) in prov else ''
    nav=' '.join(f'<a href="conservar-{x}.html"{" aria-current=page" if x==l else ""}>{x.upper()}</a>' for x in rotulos.L)
    open(f'{SAI}/conservar-{l}.html','w',encoding='utf8').write(f'''<!doctype html><html lang="{l}" data-tema="escuro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{T[l][0]}: {olha.TIT[l]}</title>
<style>*{{box-sizing:border-box}}body{{margin:0;background:#000;font-family:Lato,system-ui,sans-serif}}.pv{{position:sticky;top:0;z-index:9;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center;padding:8px 16px;background:#ffd166;color:#111;font:700 14px/1.4 system-ui,sans-serif}}.pv a,.pv button{{color:#111;font:inherit}}.pv button{{margin-left:auto;min-height:32px;padding:4px 12px;border:1px solid #111;border-radius:4px;background:#fff;cursor:pointer}}.pv [aria-current]{{text-decoration:none}}.pg-avex-container-a{{max-width:1200px;margin:0 auto;padding:0 20px}}.pg-avex-head-title{{font:800 clamp(30px,5vw,56px)/1.08 Montserrat,system-ui,sans-serif;margin:0}}.pg-avex-head-div{{display:flex;align-items:center;gap:22px}}.pg-avex-head-div:before{{content:'';flex:none;width:96px;height:96px;background:#b90000}}@media(max-width:991px){{.pg-avex-head-div:before{{width:66px;height:66px}}}}@media(max-width:767px){{.pg-avex-head-div:before{{width:6px;height:auto;align-self:stretch}}}}[data-prov]{{position:relative}}[data-prov]:before{{content:attr(data-prov);position:absolute;left:10px;top:10px;padding:3px 8px;background:#ffd166;color:#111;font:700 13px/1.4 system-ui,sans-serif;border-radius:3px}}
{css}</style></head><body><div class="pv"><span>{T[l][0]}{capa}</span>{nav}<button type="button" onclick="var d=document.documentElement;d.dataset.tema=d.dataset.tema=='claro'?'escuro':'claro'">{T[l][2]}</button></div>
<header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div"><h1 class="pg-avex-head-title">{olha.TIT[l]}</h1></div></div></header>{h}</body></html>''')
    print(l,os.path.getsize(f'{SAI}/conservar-{l}.html')//1024,'KB')
