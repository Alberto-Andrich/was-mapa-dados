"""O gráfico da reportagem "Everest sem oxigênio": cumes por mês. É uma tabela de verdade (leitor de tela lê linha por linha) em que a barra e a bolinha são só desenho.
Dados: meses.json (Matthews e colegas, iScience, 2020, tabela 1). Cores e tamanhos em base.css (.wnel-ms)."""
import json,os
from html import escape as E
L=['pt','en','es','fr']
def q(*a): return dict(zip(L,a))
D=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/meses.json',encoding='utf8'))
assert sum(n for _,n,_ in D['linhas'])==D['total']==208 and len(D['linhas'])==12
MES=q('jan fev mar abr mai jun jul ago set out nov dez'.split(),'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(),'ene feb mar abr may jun jul ago sep oct nov dic'.split(),'janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.'.split())
T=q('Em que mês se chega sem oxigênio','In which month people reach the top without oxygen','En qué mes se llega sin oxígeno','En quel mois arrive-t-on au sommet sans oxygène')
S=q('Cumes sem oxigênio engarrafado, por mês, de 1979 a 2019. Total: 208. Maio tem 82% deles.','Summits without bottled oxygen, by month, 1979 to 2019. Total: 208. May has 82% of them.','Cumbres sin oxígeno embotellado, por mes, de 1979 a 2019. Total: 208. Mayo reúne el 82%.','Sommets sans oxygène en bouteille, par mois, de 1979 à 2019. Total : 208. Mai en réunit 82 %.')
H=q(('Mês','Cumes','Pressão média (hPa)'),('Month','Summits','Mean pressure (hPa)'),('Mes','Cumbres','Presión media (hPa)'),('Mois','Sommets','Pression moyenne (hPa)'))
N=q('Não inclui 1978, o ano de Messner e Habeler. Pressão média no cume: mais pressão é mais ar.<span class="so-largo"> A linha da bolinha vai de 320 a 340 hPa.</span>','Does not include 1978, the year of Messner and Habeler. Mean pressure at the summit: more pressure means more air.<span class="so-largo"> The line with the dot runs from 320 to 340 hPa.</span>','No incluye 1978, el año de Messner y Habeler. Presión media en la cumbre: más presión es más aire.<span class="so-largo"> La línea del punto va de 320 a 340 hPa.</span>','Ne comprend pas 1978, l’année de Messner et Habeler. Pression moyenne au sommet : plus de pression, c’est plus d’air.<span class="so-largo"> La ligne du point va de 320 à 340 hPa.</span>')
K=q('Infográfico','Infographic','Infografía','Infographie'); RF=q('Fontes','Sources','Fuentes','Sources')
def meses(l,fo):
    mx=max(n for _,n,_ in D['linhas']); li=''
    for m,(_,n,p) in zip(MES[l],D['linhas']):
        li+=f'<tr><th scope="row">{m}</th><td><span{"" if n else " class=z"} style="--w:{round(100*n/mx,1)}%"><i aria-hidden="true"></i><b>{n}</b></span></td><td><div class="p">{p}<u aria-hidden="true" style="--x:{(p-320)*5}%"></u></div></td></tr>'
    a,b,c=H[l]; n,u=fo['iscience']
    return (f'<figure class="wnel-i" id="wnel-meses" role="group" aria-labelledby="wnel-meses-t"><p class="wnel-ik">{K[l]}</p><h3 id="wnel-meses-t">{T[l]}</h3><p class="wnel-is" id="wnel-meses-s">{S[l]}</p>'
      f'<table class="wnel-ms" aria-labelledby="wnel-meses-t" aria-describedby="wnel-meses-s"><thead><tr><th scope="col">{a}</th><th scope="col">{b}</th><th scope="col">{c}</th></tr></thead><tbody>{li}</tbody></table>'
      f'<p class="wnel-in">{N[l]}</p><div class="wnel-ir"><details><summary>{RF[l]}</summary><a href="{E(u)}" target="_blank" rel="noopener">{E(n,quote=False)}</a>.</details><strong>World Adventure Society</strong></div></figure>')
