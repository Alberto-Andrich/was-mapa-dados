# Teaser 3.1.7 (24/12/2026, chat 74, autorizado pelo Alberto às 11h21): 243 vira 239 "com telefones de emergência".
# A lista tem 243 lugares, mas 4 não têm número público: Antártida, Coreia do Norte, Tokelau e Geórgia do Sul. Uso, na raiz: python3 ferramentas/teaser/versao_3_1_7.py
import json
A,V='3.1.6','3.1.7'
le=lambda p:open(p,encoding='utf-8').read()
def grava(p,s): open(p,'w',encoding='utf-8').write(s)
P=json.load(open('v1/emergencia/paises-3.json'))['paises']
n=sum(any(v.get(k) for k in('geral','policia','ambulancia','bombeiros','resgate_montanha','resgate_mar')) for v in P.values())
assert (len(P),n)==(243,239),(len(P),n)
j=le(f'v1/teaser/teaser-{A}.js')
def troca(a,b,q=1):
    global j
    assert j.count(a)==q,(j.count(a),a); j=j.replace(a,b)
troca('v3.1.6 · 24/12/2026','v3.1.7 · 24/12/2026')
troca('versao_3_1_6.py, a partir da 3.1.5.','versao_3_1_7.py, a partir da 3.1.6.')
troca('[243,"",["países e territórios com','[239,"",["países e territórios com')
for a in ('de 243 países e territórios','for 243 countries and territories','de 243 países y territorios','de 243 pays et territoires'): troca(a,a.replace('243','239'))
assert '243' not in j.replace('#','')[:0]+''.join(x for x in j.split('\n') if 'territ' in x)
grava(f'v1/teaser/teaser-{V}.js',j)
grava(f'v1/teaser/teaser-{V}.css',le(f'v1/teaser/teaser-{A}.css'))
for x in('head','footer'): grava(f'ferramentas/teaser/{x}-{V}.html',le(f'ferramentas/teaser/{x}-{A}.html').replace(A,V))
