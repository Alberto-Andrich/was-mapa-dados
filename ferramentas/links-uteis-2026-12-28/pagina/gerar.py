# Gera a página Links úteis. Uso: python3 gerar.py . Lê ../links.json, correcoes.py, segunda_leitura.py, textos.py, conferidos.py, modelo.js e ../../aviso-aventura/TEXTO.md.
import json,os,re,sys,html
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);sys.path.insert(0,D)
from textos import *
from correcoes import FRASES,CAMPOS
from segunda_leitura import FRASES2,FORA,URLS,LINGUAS,TROCAS_HOME
import conferidos as CF
e=lambda s:html.escape(s,quote=True)
def nb(s,g): return re.sub(r' ([?!:;»])','\u00a0\\1',s).replace('« ','«\u00a0') if g=='fr' else s
# uma ideia por frase: ponto no lugar do ponto e vírgula
def ponto(s): return re.sub(r' ?; (\w)',lambda m:'. '+m[1].upper(),s)
def url(o,g): return o['url_por_lingua'].get(g,o['url'])
base=json.load(open('../links.json'))
S_DE={t:k for k,(n,ts) in ASSUNTO.items() for t in ts}; L_DE={r:k for k,(n,rs) in LUGAR.items() for r in rs}
def dono(d):
    if d in DONO: x=DONO[d]; return dict(zip(LG,[x[0],d,x[1],x[2]]))
    m=re.match(r'^(.*) \(([^()]+)\)$',d)
    if m and m[2] in REG: return {g:m[1]+' ('+REG[m[2]][i]+')' for i,g in enumerate(LG)}
    return {g:d for g in LG}
HOMES={g:HOME if g=='pt' else [TROCAS_HOME.get(x,x) for x in HOME] for g in LG}
todos=[]
for o in base:
    o=dict(o);o.update(CAMPOS.get(o['id'],{}));f=FRASES2.get(o['id']) or FRASES.get(o['id']);o['linguas']=LINGUAS.get(o['id'],o['linguas'])
    fr={'en':f[1],'pt':f[0],'es':f[2],'fr':f[3]} if f else {g:o['frase_'+g] for g in LG}
    fr={g:ponto(x) for g,x in fr.items()}
    at=['toda'] if len(o['atividades'])==9 else o['atividades']
    todos.append(dict(id=o['id'],na_pagina=o['estado']!='nao_aberto' and o['id'] not in FORA,momento=o['momento'],assunto=S_DE.get(o['tema'],''),tema=o['tema'],atividades=at,lugar=L_DE.get(o['regiao'],''),regiao=dict(zip(LG,REG[o['regiao']])),nome=o['nome'],dono=dono(o['dono']),url=o['url'],url_por_lingua=URLS.get(o['id'],{}),linguas=o['linguas'],salva_a_viagem=o['id'] in SALVA,profissionais=o['id'] in PRO,home=[g for g in LG if o['id'] in HOMES[g]],primeira_versao=o['primeira_versao'],frase=fr,frase_corrigida=bool(f),aberto_em=o['aberto_em']))
P=[o for o in todos if o['na_pagina']];ids={o['id'] for o in P};N=len(P)
for lst in (SALVA,PRO,HOME,TROCAS_HOME.values(),FRASES,FRASES2,CAMPOS): assert set(lst)<=ids,set(lst)-ids
for o in P:
    assert o['assunto'] and o['lugar'],o['id']
    for g in LG:
        for t in (o['frase'][g],o['dono'][g]): assert t.strip() and '—' not in t and '–' not in t and ';' not in t,(o['id'],g)
json.dump(dict(conferido_em='2026-12-28',total_na_pagina=N,links=todos),open('links-uteis.json','w'),ensure_ascii=False,indent=1)
avs={};b=open('../../aviso-aventura/TEXTO.md').read()
for g in LG:
    m=re.search(r'^'+g+r'\n[^\n:]*?: ?([^\n]+)\n([^\n]+)\n([^\n]+)',b,re.M);avs[g]=m.groups()
def linguas(ls,g,i):
    ls=sorted(ls,key=lambda x:x!=g) if g in ls else ls
    ns=[IDI[x][i] for x in ls]
    if len(ns)==1: return ns[0]
    y=TX['e'][i]
    if g=='es' and ns[-1].startswith('i'): y='e'
    return ', '.join(ns[:-1])+' '+y+' '+ns[-1]
ORD={'durante':['resgate','animais','saude','agua']}
def corpo(g):
    i=LG.index(g);pre='' if g=='pt' else '/'+g;T=lambda k:e(nb(TX[k][i],g))
    def fichas(p,pares): return '<div class="lu-fs"><button type="button" class="lu-bt" data-v="" aria-pressed="'+('true' if p=='momento' else 'false')+'">'+T('todos')+'</button>'+''.join(f'<button type="button" class="lu-bt" data-v="{k}" aria-pressed="false">{e(nb(n,g))}</button>' for k,n in pares)+'</div>'
    pn={'momento':fichas('momento',[(k,v[1][i]) for k,v in MOMENTO.items()]),'assunto':fichas('assunto',[(k,v[0][i]) for k,v in ASSUNTO.items()]),'atividade':fichas('atividade',[(k,v[i]) for k,v in ATIV.items()]),'lugar':fichas('lugar',[(k,v[0][i]) for k,v in LUGAR.items()]),'salva':'','pro':''}
    h=f'<article id="was-links-uteis" lang="{"pt-BR" if g=="pt" else g}" data-aviso-aventura><div class="lu"><p class="lu-topo"><a class="lu-bt lu-vm" href="{pre}/emergency-numbers">{T("topo")}</a></p>'
    h+=f'<nav class="lu-busca" id="lu-busca" aria-labelledby="lu-como"><h2 id="lu-como">{T("como")}</h2><div class="lu-js">'+''.join(f'<button type="button" class="lu-bt" data-jeito="{k}" aria-pressed="{"true" if k=="momento" else "false"}">{T(k)}</button>' for k in pn)+'</div>'
    h+=''.join(f'<div class="lu-pn" data-painel="{k}"{"" if k=="momento" else " hidden"}><p>{T("d_"+k)}</p>{v}</div>' for k,v in pn.items())
    h+=f'<div class="lu-st"><p class="lu-conta" role="status" data-t="{T("mostra")}">{T("mostra").replace("%a",str(N)).replace("%n",str(N))}</p><button type="button" class="lu-bt lu-limpa" hidden>{T("limpa")}</button></div></nav><p id="lu-nova" hidden>{T("nova")}</p>'
    vistos=0
    for m,(tit,curto,des,casa,cn) in MOMENTO.items():
        h+=f'<section class="lu-mo" id="{m}" aria-labelledby="lu-{m}"><h2 id="lu-{m}">{e(nb(tit[i],g))}</h2>'
        if m=='durante': h+=f'<div class="lu-pe" role="note"><h3>{T("perigo_t")}</h3><p>{T("perigo")}</p><p><a class="lu-bt lu-vm" href="{pre}/emergency-numbers">{T("perigo_b")}</a></p></div>'
        h+=f'<p class="lu-de">{e(des[i])}</p>'
        if casa: h+=f'<p class="lu-ca">{T("casa")} <a class="lu-bt" href="{pre}{casa}">{e(cn[i])}</a></p>'
        for a in ORD.get(m,[])+[k for k in ASSUNTO if k not in ORD.get(m,[])]:
            g_=sorted([o for o in P if o['momento']==m and o['assunto']==a],key=lambda o:not o['primeira_versao'])
            if not g_: continue
            h+=f'<div class="lu-as"><h3>{e(ASSUNTO[a][0][i])}</h3><ul>'
            for o in g_:
                vistos+=1;p=' '.join(x for x,c in (('salva',o['salva_a_viagem']),('pro',o['profissionais'])) if c)
                h+=f'<li class="lu-li" data-s="{a}" data-a="{" ".join(o["atividades"])}" data-l="{o["lugar"]}"'+(f' data-p="{p}"' if p else '')+f'><h4><a href="{e(url(o,g))}" target="_blank" rel="noopener" aria-describedby="lu-nova">{e(o["nome"])}</a></h4><p>{e(nb(o["frase"][g],g))}</p><p class="lu-me">{e(o["dono"][g])}. {T("site")} {e(linguas(o["linguas"],g,i))}.</p></li>'
            h+='</ul></div>'
        h+=f'<p class="lu-vo"><a href="#lu-busca">{T("volta")}</a></p></section>'
    assert vistos==N
    a=avs[g];h+=f'<p class="lu-cf">{T("conf")}</p><aside class="was-aviso-aventura" aria-labelledby="was-av-t"><h2 id="was-av-t">{e(a[0])}</h2><p>{e(nb(a[1],g))}</p><p>{e(nb(a[2],g))}</p></aside></div>'
    h+='<script type="application/ld+json">'+json.dumps(ld(g),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script></article>'
    return h
O='https://www.worldadventuresociety.org'
def ld(g):
    i=LG.index(g);pre='' if g=='pt' else '/'+g;u=O+pre+'/useful-links'
    v=[o for o in P if o['primeira_versao']]
    return {'@context':'https://schema.org','@type':'CollectionPage','@id':u+'#webpage','url':u,'name':TX['h1'][i],'description':SEO[g][1],'inLanguage':{'en':'en','pt':'pt-BR','es':'es','fr':'fr'}[g],'lastReviewed':'2026-12-28','publisher':{'@type':'Organization','name':'World Adventure Society','url':O+'/'},
     'breadcrumb':{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':TX['ini'][i],'item':O+(pre or '/')},{'@type':'ListItem','position':2,'name':TX['h1'][i],'item':u}]},
     'mainEntity':{'@type':'ItemList','numberOfItems':len(v),'itemListElement':[{'@type':'ListItem','position':n+1,'name':o['nome'],'url':url(o,g)} for n,o in enumerate(v)]}}
# ---- estilo: cada regra sai com força bastante para ganhar do passo automático do tema (mesma ideia do aviso-aventura)
F='html:not('+'#lu'*9+')';A=F+' #was-links-uteis';C=F+'[data-tema="claro"] #was-links-uteis'
def r(sel,esc,cla=''):
    j=lambda b:','.join(b+(' '+x.strip() if x.strip() and not x.startswith('&') else x.replace('&','')) for x in sel.split(','))
    return j(A)+'{'+esc+'}'+(j(C)+'{'+cla+'}' if cla else '')+'\n'
BT='background:#1c2330!important;color:#fff!important;border-color:#7b8798!important';BTC='background:#fff!important;color:#1a1d21!important;border-color:#757060!important'
VM='background:#b90000!important;color:#fff!important;border-color:#b90000!important'
css='/* Links úteis 1.0.0 (28/12/2026). Gerado por ferramentas/links-uteis-2026-12-28/pagina/gerar.py. Nunca editar: versão nova. */\n'
css+=r('','display:block;background:#0d1117!important;color:#e6edf3!important;padding:32px 0 48px;font:400 17px/1.55 Lato,system-ui,sans-serif;overflow-wrap:break-word','background:#e9e4d8!important;color:#1a1d21!important')
css+=r('*','box-sizing:border-box')+r('[hidden]','display:none!important')+r('.lu','max-width:1472px;margin:0 auto;padding:0 16px')
css+=r('section,nav','background:transparent!important;padding:0;border:0')
css+=r('h2,h3,h4','font-family:Montserrat,system-ui,sans-serif;letter-spacing:normal;text-transform:none;padding:0;border:0;color:#e6edf3!important','color:#1a1d21!important')
css+=r('h2','font-size:clamp(23px,2.6vw,30px);line-height:1.2;font-weight:700;margin:0 0 12px')+r('h3','font-size:20px;line-height:1.3;font-weight:700;margin:28px 0 12px')+r('h4','font-size:18px;line-height:1.3;font-weight:700;margin:0')
css+=r('p','margin:0 0 12px;font-size:inherit;line-height:inherit;color:#e6edf3!important','color:#1a1d21!important')
css+=r('a','color:#ff8a80!important;text-decoration:underline;text-underline-offset:3px','color:#a3180f!important')+r('a:hover','color:#fff!important','color:#1a1d21!important')
css+=r('.lu-bt','display:inline-flex;align-items:center;justify-content:center;min-height:44px;margin:0;padding:8px 16px;border-radius:5px;border:2px solid;font:700 16px/1.25 Montserrat,system-ui,sans-serif;text-align:center;text-decoration:none!important;cursor:pointer;-webkit-user-select:none;user-select:none;transition:background-color .15s,border-color .15s;'+BT,BTC)
css+=r('.lu-vm,.lu-bt[aria-pressed="true"],.lu-bt:hover',VM,VM)+r('.lu-vm:hover','background:#8f0000!important;border-color:#8f0000!important','background:#8f0000!important;border-color:#8f0000!important')
css+=r('a:focus-visible,button:focus-visible','outline:3px solid #ffb4ab;outline-offset:2px','outline-color:#7a0d0d')
css+=r('.lu-topo','margin:0 0 28px')+r('.lu-busca','margin:0 0 48px;scroll-margin-top:90px')
css+=r('.lu-js','display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin:0 0 20px')+r('.lu-js .lu-bt','min-height:60px;padding:8px 12px')
css+=r('.lu-pn','background:#161b22!important;border:1px solid #2d3748;border-radius:10px;padding:18px 20px','background:#fff!important;border-color:#d8d1c2')+r('.lu-pn p','max-width:80ch')+r('.lu-pn>:last-child','margin-bottom:0')
css+=r('.lu-fs','display:flex;flex-wrap:wrap;gap:8px')+r('.lu-st','display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;min-height:44px;margin:12px 0 0')+r('.lu-conta','margin:0;font-weight:700')
css+=r('.lu-mo','margin:0 0 56px;scroll-margin-top:90px')+r('.lu-de','max-width:75ch;font-size:19px')+r('.lu-ca','display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px')
css+=r('.lu-pe','max-width:980px;background:#3a1214!important;border:2px solid #e05a4f;border-radius:10px;padding:18px 20px;margin:0 0 20px','background:#fbe9e6!important;border-color:#b90000')+r('.lu-pe h3','margin:0 0 8px;font-size:22px')+r('.lu-pe>:last-child','margin-bottom:0')
css+=r('ul','list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,400px),1fr));gap:14px')
css+=r('.lu-li','margin:0;background:#161b22!important;border:1px solid #2d3748;border-radius:10px;padding:10px 18px 14px','background:#fff!important;border-color:#d8d1c2')
css+=r('.lu-li h4 a','display:block;padding:10px 0;min-height:44px')+r('.lu-li h4 a::after','content:"\\2197";display:inline-block;margin-left:8px;font-size:.9em;text-decoration:none')
css+=r('.lu-li p','margin:0 0 8px')+r('.lu-li .lu-me','margin:0;font-size:16px;line-height:1.4;color:#aeb8c5!important','color:#4a5360!important')
css+=r('.lu-vo','margin:20px 0 0')+r('.lu-vo a','display:inline-flex;align-items:center;min-height:44px')+r('.lu-cf','max-width:80ch;font-size:16px;color:#aeb8c5!important','color:#4a5360!important')
css+=r('.was-aviso-aventura','display:block;max-width:860px;margin:40px auto 0;padding:20px 24px;background:#11161d!important;border:0;border-left:4px solid #b90000','background:#fff!important;border-left-color:#a3180f;box-shadow:0 0 0 1px #d9d4ca')+r('.was-aviso-aventura h2','font-size:20px;font-weight:600;margin:0 0 10px')+r('.was-aviso-aventura p:last-child','margin:0')
css+='@media (max-width:1100px){'+r('.lu-js','grid-template-columns:repeat(3,minmax(0,1fr))')+'}\n@media (max-width:600px){'+r('.lu-js','grid-template-columns:repeat(2,minmax(0,1fr))')+r('.lu-topo .lu-bt,.lu-pe .lu-bt,.lu-ca .lu-bt','width:100%')+r('.lu-de','font-size:17px')+r('.lu-pn','padding:14px')+r('.lu-fs .lu-bt','padding:8px 12px')+'}\n'
css+='@media (scripting:none){'+r('.lu-busca,.lu-vo','display:none')+'}\n@media (prefers-reduced-motion:reduce){'+r('.lu-bt','transition:none')+'}\n@media print{'+r('.lu-busca,.lu-vo,.lu-topo','display:none')+'}\n'
os.makedirs('v1-links-uteis',exist_ok=True);W=lambda n,t:open(n,'w').write(t)
ic=open('icones/2-placa.svg').read().strip();js=open('modelo.js').read()  # ícone 2, escolha do Alberto em 28/12/2026
for g in LG: W(f'v1-links-uteis/entrada-1.0.0-{g}.html',corpo(g))
W('v1-links-uteis/links-uteis-1.svg',ic+'\n');W('v1-links-uteis/links-uteis-1.0.0.css',css);W('v1-links-uteis/links-uteis-1.0.0.js',js)
for g,(t,d) in SEO.items(): assert len(t)<=60 and len(d)<=155,(g,len(t),len(d))
W('seo.json',json.dumps({g:dict(endereco=('' if g=='pt' else '/'+g)+'/useful-links',h1=TX['h1'][i],abertura=TX['intro'][i].replace('%n',str(N)),titulo=SEO[g][0],titulo_letras=len(SEO[g][0]),descricao=SEO[g][1],descricao_letras=len(SEO[g][1]),dados_estruturados=ld(g)) for i,g in enumerate(LG)},ensure_ascii=False,indent=1))
W('home.json',json.dumps({g:[dict(id=o['id'],nome=o['nome'],url=url(o,g),linguas=o['linguas'],dono=o['dono'][g],frase=nb(o['frase'][g],g)) for x in HOMES[g] for o in P if o['id']==x] for g in LG},ensure_ascii=False,indent=1))
# ---- CONFERENCIA.md
nm={o['id']:o for o in todos};w=['# Conferência de 28/12/2026: saúde, resgate e lei','',
'Cada link foi pedido hoje com o WebFetch. A ferramenta lê a página e devolve um resumo, muitas vezes de uma cópia guardada: a coluna "Cópia" mostra a data dela. Falta uma pessoa abrir no navegador as frases de saúde.','',
'CERTO: a frase bate. MUDAR: a frase não batia ou dizia mais do que a página; já troquei nas 4 línguas (`correcoes.py`). Os originais continuam em `../links.json`.','']
for t,l in (('Saúde',CF.SAUDE),('Resgate e avalanche',CF.RESGATE),('Lei, licença e conduta',CF.LEI),('Tentados de novo e não abertos',CF.FALHOU)):
    w+=[f'## {t}','','| Link | O que diz | Cópia | Resultado |','|---|---|---|---|']+[f"| [{nm[a]['nome']}](<{nm[a]['url']}>) | {b} | {c} | {d} |" for a,b,c,d in l]+['']
    for a,b,c,d in l:
        mud=a in FRASES or a in CAMPOS
        if d=='MUDAR': assert mud,a
        if d=='CERTO': assert not (a in FRASES),a
assert set(FRASES)<={x[0] for l in (CF.SAUDE,CF.RESGATE,CF.LEI) for x in l}
w+=['## Segunda leitura (28/12/2026, noite)','','Textos relidos nas 4 línguas (`segunda_leitura.py`). Reabertos nesta leitura: Animais Peçonhentos, Snakebite envenoming, Rip Current Safety, Severe Weather Information Centre, Travel in Svalbard, Heat exhaustion and heatstroke, Cold water shock e Leave No Trace (en, pt já conferido, es e fr). O que mudou por causa da fonte: Animais Peçonhentos agora manda ao pronto-socorro e dá os telefones 192 e 193, como a página; Snakebite envenoming diz para levar a pessoa logo a um serviço de saúde; os vulcões do Chile não citam mais a Conaf; a frase das baleias só fala da mudança de agosto de 2026.','',
'A página de parques da Conaf (Chile) saiu até alguém confirmar: abriu com a lista vazia e as áreas protegidas estão mudando de órgão.','']
w+=['## Baleias','','O texto da Portaria Conjunta Ibama/ICMBio 4, de 7 de agosto de 2026, não foi lido: o Diário Oficial não permite leitura automática e a página de legislação do ICMBio (cópia de 01/12/2026) ainda mostra a regra de 1996. A lista de leis de fauna da Secretaria de Meio Ambiente de Mato Grosso, aberta hoje, confirma que a portaria existe e diz que foi alterada pela Portaria Conjunta 6, de 17 de setembro de 2026: <https://www.sema.mt.gov.br/site/phocadownload/Fauna_RecursosPesqueiros/FAUNA%20e%20PESCA%20-%20Legislacao%20Federal.pdf>. Uma segunda fonte, o Atlas Público, também noticia a portaria de agosto e a troca da regra de 1996: <https://atlaspublico.com.br/noticias/ibama-e-icmbio-editam-nova-regra-para-observacao-de-78988>. Por isso a página não dá distância nenhuma.','',
'## Aurora','','O endereço antigo, <https://www.swpc.noaa.gov/products/aurora-30-minute-forecast>, leva ao novo, <https://www.spaceweather.gov/products/aurora-30-minute-forecast>, que abriu (cópia de 27/12/2026): previsão de 30 a 90 minutos, nos dois polos. CERTO.','',
'## O que não foi reaberto hoje por mim','',f'Os outros links da página (tempo, parques, mapas, céu, plantas) ficaram com a leitura da rodada anterior, do mesmo dia. São {N-len({x[0] for l in (CF.SAUDE,CF.RESGATE,CF.LEI) for x in l}|{"noaa-aurora"})} dos {N}.','']
W('CONFERENCIA.md','\n'.join(w))
# ---- previa.html
cp=corpo('pt').replace('href="/','href="'+O+'/')
W('previa.html',f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Prévia: Links úteis</title>
<style>/* só da prévia: imita o cabeçalho do site */
body{{margin:0;background:#0d1117;color:#e6edf3;font-family:Lato,system-ui,sans-serif}}html[data-tema="claro"] body{{background:#e9e4d8;color:#1a1d21}}
.pv{{background:#ffd84d;color:#000;padding:12px 16px;font-size:16px;line-height:1.5}}.pv button{{font:700 16px system-ui;min-height:44px;padding:8px 16px;border:2px solid #000;border-radius:5px;background:#fff;color:#000;cursor:pointer;user-select:none}}.pv button:hover{{background:#b90000;border-color:#b90000;color:#fff}}
.pv div{{display:flex;flex-wrap:wrap;gap:12px 24px;margin-top:10px}}.pv span{{display:flex;align-items:center;gap:10px}}.pv i{{display:flex;width:56px;height:56px;padding:9px;background:#b90000}}.pv i svg{{width:100%;height:100%}}
.cab{{max-width:1472px;margin:0 auto;padding:40px 16px 0;box-sizing:border-box}}.cab div{{display:flex;align-items:center;gap:20px}}.cab i{{flex:0 0 96px;height:96px;background:#b90000;display:flex;align-items:center;justify-content:center}}.cab img{{width:60px;height:60px}}.cab h1{{font:700 clamp(30px,4vw,44px)/1.15 Montserrat,system-ui,sans-serif;margin:0}}.cab p{{font-size:19px;line-height:1.55;max-width:75ch;margin:20px 0 0}}
@media(max-width:991px){{.cab i{{flex-basis:66px;height:66px}}.cab img{{width:42px;height:42px}}}}@media(max-width:767px){{.cab i{{flex-basis:6px}}.cab img{{display:none}}}}</style><style>{css}</style></head><body>
<div class="pv"><b>PRÉVIA, nada foi publicado.</b> Os botões para páginas da WAS só abrem o site depois do lançamento. <button type="button" id="pv-t">Trocar tema claro / escuro</button></div>
<header class="cab"><div><i><img class="ds-head-icon" alt="" src="v1-links-uteis/links-uteis-1.svg"></i><h1>{TX['h1'][1]}</h1></div><p>{e(TX['intro'][1].replace('%n',str(N)))}</p></header>
{cp}
<script>document.getElementById('pv-t').onclick=function(){{var h=document.documentElement;if(h.getAttribute('data-tema')==='claro')h.removeAttribute('data-tema');else h.setAttribute('data-tema','claro')}};if(/tema=claro/.test(location.search))document.documentElement.setAttribute('data-tema','claro')</script>
<script>{js}</script></body></html>''')
for f in ['v1-links-uteis/'+x for x in sorted(os.listdir('v1-links-uteis'))]+['previa.html','CONFERENCIA.md','links-uteis.json','home.json','seo.json']:
    t=open(f).read();print(f,len(t.encode()),'TRAVESSAO' if re.search('[—–]',t) else '')
print('na página',N,'fora',len(todos)-N,{m:sum(o['momento']==m for o in P) for m in MOMENTO},'salva',len(SALVA),'pro',len(PRO))
