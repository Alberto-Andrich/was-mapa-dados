#!/usr/bin/env python3
"""Monta ../previa.html (um arquivo só) com TEXTO-PT.md e os infográficos. Uso: python3 previa.py [pasta node_modules/@fontsource]"""
import re,os,sys,base64,json
from html import escape as E
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A); import gera
S=gera.monta('pt'); s=open(A+'/../TEXTO-PT.md').read(); M=json.load(open(A+'/mapa.json'))
FO=sys.argv[1] if len(sys.argv)>1 else '/tmp/fo/node_modules/@fontsource'
def ff(n,p,w,st,sub):
    f=f'{FO}/{p}/files/{p}-{sub}-{w}-{st}.woff2'
    if not os.path.exists(f): print('sem fonte',f); return ''
    u='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+2000-206F,U+20AC,U+2122,U+2212' if sub=='latin' else 'U+0100-0130,U+0132-0151,U+0154-024F'
    return f"@font-face{{font-family:{n};font-weight:{w};font-style:{st};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(f,'rb').read()).decode()}) format('woff2');unicode-range:{u}}}"
FF=''.join(ff(*a) for a in [('Lato','lato',400,'normal','latin'),('Lato','lato',700,'normal','latin'),('Lato','lato',400,'italic','latin'),('Lato','lato',400,'normal','latin-ext'),('Montserrat','montserrat',700,'normal','latin'),('Montserrat','montserrat',800,'normal','latin')])
SITE='https://www.worldadventuresociety.org'
def inl(t):
    t=E(t,quote=False).replace(' °C','\u00a0°C')
    t=re.sub(r'\s*\[REPARO: ([^\]]+)\]',lambda m:f'<sup class="rp">{m[1]}</sup>',t)
    t=re.sub(r'\[([^\]]+)\]\((/[^)]+)\)',lambda m:f'<a href="{SITE}{m[2]}">{m[1]}</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t); return re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
def sec(t,nivel): 
    m=re.search(r'^'+nivel+' '+re.escape(t)+r'\n(.*?)(?=^#{2,3} |^---|\Z)',s,re.M|re.S); return m[1].strip()
ficha={k:sec('FICHA '+k,'###') for k in '12345789'}
leg=dict(re.findall(r'^- \*\*(CAPA|FIM|\d+b?):\*\* (.+)$',sec('Legendas de foto (sugestões; nenhuma foto foi vista)','##'),re.M))
def foto(k,c=''): return f'<figure class="ft {c}"><div><span>Espaço para foto</span></div><figcaption>{inl(leg[k][0].upper()+leg[k][1:])}</figcaption></figure>'
def lista(t): return '<ul>'+''.join(f'<li>{inl(l[2:])}</li>' for l in t.split('\n') if l.startswith('- '))+'</ul>'
inf={h[0:2]:re.search(r'<!--peça-->(.*?)<!--/peça-->',v,re.S)[1] for h,v in S.items()}
base=re.search(r'<style>(.*?)</style>',inf['01'],re.S)[1].split('#wfm-')[0]
corpo=s.split('<!-- corpo:início -->')[1].split('<!-- corpo:fim -->')[0].strip()
o=[]; ult=None; nav=[]
for b in re.split(r'\n\n+',corpo):
    b=b.strip()
    if b.startswith('## '):
        h=b[3:]; m=re.match(r'(\d)\. (.+)',h); ult=m[1] if m else None; idx=f'c{m[1]}' if m else re.sub(r'\W+','-',h.lower())
        if h=='Quem mora lá': o.append(foto('FIM','lg'))
        nav.append((idx,m[1] if m else '',m[2] if m else h)); o.append(f'<h2 id="{idx}">'+(f'<span>{m[1]}</span>{E(m[2])}' if m else E(h))+'</h2>')
    elif b.startswith('### '): o.append(f'<h3 class="sb">{E(b[4:])}</h3>')
    elif re.fullmatch(r'\*[^*]+\*',b): o.append(f'<p class="lu">{E(b[1:-1])}</p>'); ult in leg and o.append(foto(ult,'lg'))
    elif b.startswith('[INFOGRÁFICO'): 
        k='0'+re.search(r'\d',b)[0]; o.append(re.sub(re.escape(base),'',inf[k],count=1))
    elif b.startswith('[FICHA'): k=re.search(r'\d',b)[0]; o.append(f'<aside class="fi"><h3>Para saber antes</h3>{lista(ficha[k])}</aside>')
    elif b.startswith('[AVISO'): o.append(f'<aside class="av"><p>{inl(sec("AVISO russia","###"))}</p></aside>')
    elif b.startswith('[AQUI'): o.append(f'<aside class="nao"><p>{inl(sec("AQUI NÃO VAMOS","###"))}</p></aside>')
    elif b.startswith('[MAPA'): o.append(f'<div class="mp"><p><strong>Aqui entra o mapa da WAS</strong>, com {len(M["pontos"])} pontos. Os povos isolados ficam fora.</p><p>'+' · '.join(E(p['nome']['pt']) for p in M['pontos'])+'</p></div>')
    else:
        o.append(f'<p>{inl(b)}</p>')
        if "Mike O'Shea" in b: o.append(foto('5b'))
tit=re.search(r'^# (.+)$',s,re.M)[1]; lf=re.search(r'\*\*Linha fina:\*\* (.+)',s)[1]; ch=re.search(r'\*\*Chapéu:\*\* (.+)',s)[1]
nrp=len(re.findall(r'\[REPARO',s)); pal=len(re.sub(r'\[[A-ZÁ-Ú][^\]]*\]|\]\([^)]*\)|[#*]','',corpo).split())
CSS='''*{box-sizing:border-box}html{--f:#080b0f;--f2:#11161d;--l:#262d37;--t:#e6e6e6;--s:#a9b2bc;--v:#ff6b61;--b:#e0483c;color-scheme:dark;scroll-behavior:smooth}html[data-tema="claro"]{--f:#f7f5f0;--f2:#fff;--l:#d9d4ca;--t:#1a1d21;--s:#4a5361;--v:#a3180f;--b:#b90000;color-scheme:light}
body{margin:0;background:var(--f);color:var(--t);font:400 19px/1.62 Lato,system-ui,sans-serif;font-variant-numeric:lining-nums}main>*{max-width:700px;margin:0 auto 22px}main{padding:0 20px 60px}a{color:var(--v);text-underline-offset:3px}
.br{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;padding:10px 20px;background:var(--f2);border-bottom:1px solid var(--l);font-size:15px;line-height:1.3;color:var(--s)}.br strong{font:800 13px/1 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--t);margin-right:auto}.br button{font:700 14px/1 Lato,sans-serif;color:var(--t);background:none;border:1px solid var(--s);border-radius:4px;padding:0 14px;min-height:44px;cursor:pointer}.br button[aria-pressed=true]{background:var(--b);border-color:var(--b);color:#fff}html:not([data-tema="claro"]) .br button[aria-pressed=true]{background:#c43a2f}:focus-visible{outline:3px solid var(--v);outline-offset:2px}
main>.ft{max-width:none}main>.ft.lg{max-width:1000px}main>.ft:not(.lg):not(.cp){max-width:700px}.ft div{aspect-ratio:16/9;display:grid;place-items:center;background:repeating-linear-gradient(135deg,var(--f2) 0 14px,transparent 14px 28px);border:1px dashed var(--s);border-radius:4px;color:var(--s)}.ft span{background:var(--f);padding:6px 14px;font-size:15px}.ft figcaption{font-size:15px;line-height:1.4;color:var(--s);margin-top:8px}main>.ft.cp{max-width:1200px;margin-top:20px}.cp div,.lg div{aspect-ratio:21/9}main>h2+p:not(.lu){margin-top:22px}
.ch{font:700 13px/1.4 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--v);margin-top:36px}main>h1{max-width:1000px;font:800 clamp(38px,6.6vw,84px)/1.02 Montserrat,sans-serif;letter-spacing:-.02em;margin-bottom:20px;text-wrap:balance}main>.ch,main>.lf{max-width:1000px}.lf{font-size:23px;line-height:1.45;color:var(--s)}main>.lf{max-width:1000px}.lf span{display:block;max-width:760px}
nav{border-top:3px solid var(--b);padding-top:14px}main>nav{max-width:1000px;margin:36px auto 44px}nav ol{list-style:none;margin:0;padding:0;columns:3;column-gap:28px;font-size:16px;line-height:1.3}nav li{break-inside:avoid;display:grid;grid-template-columns:22px 1fr}nav a{color:var(--t);text-decoration:none;padding:7px 0;display:block}nav a:hover{text-decoration:underline}nav b{font:800 15px/1.3 Montserrat,sans-serif;color:var(--v);padding:7px 0}
main>h2{max-width:1000px;font:800 clamp(28px,4vw,44px)/1.1 Montserrat,sans-serif;letter-spacing:-.01em;margin-top:84px;margin-bottom:10px;scroll-margin-top:80px;text-wrap:balance;border-top:1px solid var(--l);padding-top:30px}main>h2 span{display:inline-block;min-width:1.05em;color:var(--v)}main>.lu{max-width:1000px;color:var(--s);font-size:17px;margin-bottom:26px}.sb{font:700 23px/1.25 Montserrat,sans-serif;margin-top:40px;margin-bottom:12px}
main>.wfm{max-width:1000px;margin:40px auto}main>style{display:none}
.fi,.av,.mp{background:var(--f2);border:1px solid var(--l);border-radius:6px;padding:20px 24px;font-size:17px;line-height:1.5}main>.fi{margin-top:34px}.fi h3{font:700 16px/1.3 Montserrat,sans-serif;margin:0 0 8px}.fi ul,.fi p,.av p,.nao p,.mp p{margin:0;padding:0;list-style:none}.fi li{padding:9px 0;border-top:1px solid var(--l)}.av{border:2px solid var(--b)}.mp p+p{margin-top:8px;font-size:15px;color:var(--s)}main>.mp{max-width:1000px;border-style:dashed;padding:40px 30px;margin:36px auto}main>.nao{max-width:1000px;background:#1a1d21;color:#fff;padding:64px 30px;text-align:center;font-size:20px;border-radius:6px;margin:40px auto}.nao p{max-width:620px;margin:0 auto}.nao strong{display:block;font:800 clamp(28px,5vw,44px)/1.15 Montserrat,sans-serif;margin-bottom:14px}html:not([data-tema="claro"]) .nao{border:1px solid var(--l)}
.rp{display:none;font:700 12px/1 Lato,sans-serif;color:var(--v);margin-left:3px;white-space:normal}.ver .rp{display:inline}.fim h3{font:700 19px/1.3 Montserrat,sans-serif;margin:0 0 8px}.fim ul{margin:0;padding-left:20px}main>.fim{margin-top:44px;font-size:17px}
@media(max-width:640px){body{font-size:18px}main{padding:0 16px 40px}nav ol{columns:1}.lf{font-size:20px}main>h2{margin-top:60px}.cp div{aspect-ratio:4/3}.lg div{aspect-ratio:16/9}.br{padding:8px 12px;gap:8px}.br strong{flex-basis:100%;font-size:11px}.br .in{display:none}.br button{flex:1;padding:0 8px}.fi,.av{padding:16px}}
@media print{.br{display:none}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
navh='<nav aria-label="Capítulos"><ol>'+''.join(f'<li><b>{n}</b><a href="#{i}">{E(t)}</a></li>' for i,n,t in nav)+'</ol></nav>'
html=f'''<!doctype html><html lang="pt-BR" data-tema="claro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{E(tit)} · prévia · WAS</title><style>{FF}{base}{CSS}</style></head><body>
<div class="br"><strong>World Adventure Society</strong><span class="in">Primeira versão, para leitura. {nrp} trechos ainda esperam a fonte aberta.</span><button id="bt" type="button" aria-pressed="false">Tema escuro</button><button id="br" type="button" aria-pressed="false">Mostrar o que falta conferir</button></div>
<main><p class="ch">{E(ch)}</p><h1>{E(tit)}</h1><p class="lf"><span>{E(lf)}</span></p>{foto('CAPA','cp')}{navh}
{chr(10).join(o)}
<section class="fim"><h3>Aventure-se com responsabilidade</h3><p style="margin:0">{inl(sec('Aventure-se com responsabilidade','###'))}</p></section>
<section class="fim"><h3>Leia também</h3>{lista(sec('Leia também','###'))}</section></main>
<script>(function(){{var h=document.documentElement,t=document.getElementById('bt'),r=document.getElementById('br');t.onclick=function(){{var e=h.dataset.tema==='claro';h.dataset.tema=e?'escuro':'claro';t.setAttribute('aria-pressed',e)}};r.onclick=function(){{r.setAttribute('aria-pressed',h.classList.toggle('ver'))}}}})()</script></body></html>'''
open(A+'/../previa.html','w').write(html); print(len(html)//1024,'KB',pal,'palavras no corpo',nrp,'reparos')
