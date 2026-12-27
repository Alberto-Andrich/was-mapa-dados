"""Monta v1/home/serie-home-1.4.0.js = 1.3.0 com Mistérios e Sobreviventes no formato do Tribunal (src/serie36.js), sem o bloco antigo de setas.
Uso: python3 -B ferramentas/home/monta-serie36.py    Depois de publicado: nunca regravar, fazer versão nova. Guia: ferramentas/home/SERIES-3-6-2026-12-27.md"""
import os,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
SAI='v1/home/serie-home-1.4.0.js'
# altura guardada antes de carregar, medida nas 4 línguas (ver o guia): computador, até 1180, tablet, celular
ALT={'sob':('985px','950px','calc(1170px + 20vw)','1300px'),'mis':('1060px','1050px','1430px','1430px')}
def troca(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
def corta(s,a,b,novo=''):
    """tira de a (inclusive) até b (exclusive)"""
    assert s.count(a)==1,(s.count(a),a[:90]); i=s.index(a); j=s.index(b,i); return s[:i]+novo+s[j:]
s=open('v1/home/serie-home-1.3.0.js').read()
# dados e textos
s=corta(s,"var C={rnd:","bal:['A balança","var C={")
s=corta(s,"var SER=[","/* os mesmos nomes do menu")
# estilo do bloco antigo
s=corta(s,"/* série */\n","Q+'.wsh-tag{")
s=corta(s,"Q+'.wsh-nav{display:flex;flex-wrap","/* títulos das faixas compactas */")
s=troca(s,"Q+'.wsh-s,'+Q+'.wsh-inv,'+Q+'.wsh-pl{grid-template-columns:minmax(0,1fr)}'+Q+'.wsh-inv .wsh-foto{order:0}'+","Q+'.wsh-pl{grid-template-columns:minmax(0,1fr)}'+")
s=troca(s,"K+' .wsh-serie.wsh-vz{min-height:650px}'+","")
s=troca(s,"K+' .wsh-serie.wsh-vz{min-height:calc(590px + 57vw)}'+K+' #faixa-sobreviventes.wsh-vz{min-height:calc(500px + 57vw)}'+","")
s=troca(s,"K+' .wsh-serie.wsh-vz{min-height:calc(745px + 57vw)}'+K+' #faixa-sobreviventes.wsh-vz{min-height:calc(615px + 57vw)}'+","")
s=troca(s,"+Q+'.wsh-sh{display:none}'","")
s=troca(s,"+Q+'.wsh-r{font-size:16px}'+Q+'.wsh-nav{gap:4px 8px;justify-content:space-between}'","")
s=troca(s,"+Q+'.wsh-nav{gap:4px 0}'+Q+'.wsh-cont{min-width:44px}","+'")
s=troca(s,"+Q+'a.wsh-fig:hover img{transform:none}}'","+'}'")
# altura guardada das duas faixas, sempre logo depois da do Tribunal
for i,a in enumerate(('1015px','945px','calc(895px + 54vw)','1310px')):
    l=f"K+' .wsh-trib.wsh-vz{{min-height:{a}}}'+"
    s=troca(s,l,l+''.join(f"\nK+' .wsh-{k}.wsh-vz{{min-height:{ALT[k][i]}}}'+" for k in ALT))
# as funções: sai serie() com setas e a do Tribunal; entra a única para as três
s=corta(s,"/* ---------- séries ---------- */","/* ---------- serviços: só texto",open('ferramentas/home/src/serie36.js').read())
s=troca(s,"function go(){servicos();tribunal();SER.forEach(serie)","function go(){servicos();SER.forEach(serie)")
s='''/* 1.4.0 (27/12/2026, pedido do Alberto às 13h54): Mistérios sem Resposta e Sobreviventes no formato do Tribunal: 3 em cima com foto, 6 embaixo só de texto e o botão para todos.
   As listas vêm das páginas /unsolved-mysteries e /survivors. Tribunal e as outras faixas não mudam. Fonte: ferramentas/home/monta-serie36.py. Guia: ferramentas/home/SERIES-3-6-2026-12-27.md. Desfazer: 1.3.0. */
'''+s
for x in('wsh-s{','wsh-inv','wsh-fig','wsh-pilha','wsh-nav','wsh-cont','wsh-menu','wsh-serie','wsh-kick','wsh-leg','wsh-it ','wsh-sh','wsh-r{','C.rnd','C.sh'): assert x not in s,x
open(SAI,'w').write(s); print(SAI,os.path.getsize(SAI))
