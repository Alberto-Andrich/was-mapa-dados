"""Monta serie-home-1.6.0.js (= 1.5.0 + faixa dos Encontros) e rodizio-capas-2.5.0.js (= 2.4.0 + lugar da faixa na ordem) em v1-novos/home/.
Uso: python3 -B ferramentas/home-encontros-2026-12-28/monta.py    Depois de publicado: nunca regravar, versão nova. Guia: LEIA.md ao lado."""
import os,hashlib,base64,gzip
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(A)); s=''
def abre(f):
    global s; s=open(f'{R}/v1/home/{f}',encoding='utf-8').read()
def troca(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
def grava(f,velho):
    b=s.encode(); open(f'{A}/v1-novos/home/{f}','wb').write(b); g=lambda x:len(gzip.compress(x,9))
    print(f,len(b),'bytes, gzip',g(b),'| antes',g(open(f'{R}/v1/home/{velho}','rb').read()),'\n  integrity sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode())

# ---------- 1. a faixa ----------
abre('serie-home-1.5.0.js')
# alturas guardadas: calculadas por testes/alturas.py (cada linha entra logo depois da linha de Mistérios do mesmo tamanho de tela)
for a,b in(('1060px','1080px'),('1050px','1060px'),):
    troca("K+' .wsh-mis.wsh-vz{min-height:%s}'+\n"%a,"K+' .wsh-mis.wsh-vz{min-height:%s}'+\nK+' .wsh-enc.wsh-vz{min-height:%s}'+\n"%(a,b))
P="K+' .wsh-mis.wsh-vz{min-height:1430px}'+\n"; assert s.count(P)==2   # tablet e celular, nesta ordem
i=s.index(P)+len(P); s=s[:i]+"K+' .wsh-enc.wsh-vz{min-height:1440px}'+\n"+s[i:]
i=s.index(P,i)+len(P); s=s[:i]+"K+' .wsh-enc.wsh-vz{min-height:1430px}'+\n"+s[i:]
# selos: as mesmas cores da página /encounters (TIPO em ferramentas/series/encontros/aprovados/molde/textos.py)
troca("Q+'.wsh-sem::before{display:none}'+\n","Q+'.wsh-sem::before{display:none}'+\n"+''.join("Q+'.wsh-en-t%d{background:%s!important}'+\n"%x for x in enumerate(['#1f6b3a','#1f4e79','#6b3f7f','#8a3b12','#0f5f66','#3d4654','#5a2a2a'])))
troca("aberto:/^(em aberto|open|abierto|ouvert|non résolu)/i,quase:/^(quase|nearly|almost|casi|presque)/i,disputa:/^(em disputa|disputed|en disputa|contesté|débattu)/i}}],",
"""aberto:/^(em aberto|open|abierto|ouvert|non résolu)/i,quase:/^(quase|nearly|almost|casi|presque)/i,disputa:/^(em disputa|disputed|en disputa|contesté|débattu)/i}},
/* 1.6.0: lista própria (9 escolhidas à mão); reserva = a página de entrada guardada no Worker, nunca o Webflow */
{c:'encontros',id:'faixa-encontros',cl:' wsh-enc',path:'/encounters',ic:'icones-cabecalho/encontros-1.svg',lista:'series/lista-encontros-home-1.json',res:'series/encontros/entrada-1.2.3-',k:['Encontros','Encounters','Encuentros','Rencontres'],sub:['Quando dois caminhos se cruzam','When two paths cross','Cuando dos caminos se cruzan','Quand deux chemins se croisent'],
 tg:['Tipo de encontro: ','Kind of encounter: ','Tipo de encuentro: ','Type de rencontre\\u00a0: '],tv:['Ver todos os encontros','See all the encounters','Ver todos los encuentros','Voir toutes les rencontres']}],""")
troca("TP={'where-was-columbus-born'","TP={'sacagawea-cameahwait':'50% 50%','tupaia-turanganui-uawa':'50% 0%','cambridge-bay-igloo-fraternidade':'40% 50%','goss-dinelli-southern-ocean':'50% 50%','where-was-columbus-born'")
troca("var LST;function pronta(c){LST=LST||fetch(W+'series/listas-home-1.json')","var LST={};function pronta(c){var u=c.lista||'series/listas-home-1.json',p=LST[u]=LST[u]||fetch(W+u)")
troca("return Promise.race([LST,","return Promise.race([p,")
troca("console.warn('serie-home '+c.c+': lista pela página',e);return pelaPagina(c)})}","""console.warn('serie-home '+c.c+': lista pela página',e);return c.res?pelaEntrada(c):pelaPagina(c)})}
/* 1.6.0, Encontros: se a lista falhar, os 9 primeiros da entrada que está no Worker, só os que têm foto */
function pelaEntrada(c){return prazo(fetch(W+c.res+LG+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()})).then(function(h){
 var A=[].slice.call(new DOMParser().parseFromString(h,'text/html').querySelectorAll('#casos a.ds-card[data-slug]')),x=function(a,q){var e=a.querySelector(q);return e?e.textContent.replace(/[ \\n\\t]+/g,' ').trim():''},
 L=A.map(function(a){var i=a.querySelector('img'),f=((i&&i.getAttribute('src')||'').match(/\\/v1\\/([\\w.\\/%-]+\\.webp)$/)||[])[1],b=a.querySelector('.sr-selo');return {s:a.getAttribute('data-slug'),n:x(a,'.dw-card-h'),fr:frase(x(a,'.dw-card-p')),t:x(a,'.sr-selo'),k:((b&&b.className||'').match(/en-t\\d/)||[''])[0],f:f?W+f:''}}).filter(function(y){return y.n&&y.f&&/^[\\w-]+$/.test(y.s)});
 if(!L.length)throw 'entrada sem histórias';return {n:A.length,L:L.slice(0,9)}})}""")
troca("esc(t(trib?C.bal:C.sit))","esc(t(trib?C.bal:c.tg||C.sit))")
s='''/* 1.6.0 (28/12/2026, sim do Alberto): faixa "Encontros: quando dois caminhos se cruzam" (#faixa-encontros), no mesmo desenho das outras séries. O resto não muda. O lugar na home vem do rodizio-capas-2.5.0.
   Fonte: ferramentas/home-encontros-2026-12-28/monta.py. Guia: LEIA.md na mesma pasta. Desfazer: 1.5.0. */
'''+s
grava('serie-home-1.6.0.js','serie-home-1.5.0.js')

# ---------- 2. o lugar na home ----------
abre('rodizio-capas-2.4.0.js')
troca("var sobraR = R.slice(10), sobraG = G.slice(6); /* 2.3.0: 10 reportagens e 6 guias */","var sobraR = R.slice(11), sobraG = G.slice(6); /* 2.5.0: 11 reportagens e 6 guias */")
troca("'faixa-misterios', 'faixa-filmes'].forEach","'faixa-misterios', 'faixa-filmes', 'faixa-encontros'].forEach")
troca("r(2), '#faixa-planeje',","r(2), '#faixa-encontros', r(10), '#faixa-planeje',")
s='''/* WAS · rodízio das capas da home · 2.5.0 (28/12/2026) = 2.4.0 + a faixa dos Encontros (#faixa-encontros, do serie-home-1.6.0) depois de "Neste dia" e de uma capa, e mais uma reportagem do sorteio entre ela e "Para onde ir". Nada mais muda de ordem.
   Fonte: ferramentas/home-encontros-2026-12-28/monta.py. Guia: LEIA.md na mesma pasta. Desfazer: rodizio-capas-2.4.0.js. */
'''+s
grava('rodizio-capas-2.5.0.js','rodizio-capas-2.4.0.js')
