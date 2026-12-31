"""Gera v1/legal/*. Uso: python3 -I gera.py <pasta dos textos> VERSAO. Os textos-fonte ficam fora do repositório."""
import re,sys,os
P,V=sys.argv[1:3]; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); O=R+'/v1/legal'; os.makedirs(O,exist_ok=True)
A={'privacidade':'privacy','termos':'terms','retirada':'removal-request','criancas':'children-and-families'}
D={'pt':'31 de dezembro de 2026','en':'31 December 2026','es':'31 de diciembre de 2026','fr':'31 décembre 2026'}
CL={'pt':('o mecanismo previsto são as cláusulas-padrão da ANPD.','pretendemos adotar as cláusulas-padrão da ANPD, ainda não assinadas.'),
'en':("the intended mechanism is the ANPD's standard contractual clauses.","we intend to adopt the ANPD's standard contractual clauses, which have not been signed yet."),
'es':('el mecanismo previsto son las cláusulas tipo de la ANPD.','tenemos previsto adoptar las cláusulas tipo de la ANPD, aún sin firmar.'),
'fr':('le mécanisme prévu est celui des clauses types de l’ANPD.','nous prévoyons d’adopter les clauses types de l’ANPD, qui ne sont pas encore signées.')}
# o cartão do CNPJ (2023) traz outro endereço: não dizer 'sede' até a atualização
EN={'pt':('com sede na Rua','com endereço na Rua'),'en':('with its registered office at Rua','with its address at Rua'),'es':('con sede en Rua','con dirección en Rua'),'fr':('dont le siège est situé Rua','dont l’adresse est Rua')}
PR={'pt':('por ','pela '),'en':('by ','by the '),'es':('por ','por la '),'fr':('par ','par la ')}
for f,s in A.items():
  for l in D:
    t=open(f'{P}/{f}-{l}.html',encoding='utf-8').read(); t=re.sub(r'<!--.*?-->\s*','',t,flags=re.S)
    if f in('retirada','criancas'): t=re.sub(r'<h2>.*?</h2>\s*','',t,count=1)
    if f=='privacidade':
      a,b=CL[l]; assert t.count(a)==1,(l,a); t=t.replace(a,b)
      a,b=EN[l]; assert t.count(a)==1,(l,a); t=t.replace(a,b)
    if f=='privacidade':
      a,b=PR[l]; assert t.count(a+'{{RAZAO')==1,l; t=t.replace(a+'{{RAZAO',b+'{{RAZAO')
    t=t.replace('{{RAZAO_SOCIAL}}','World Adventure Society').replace('{{CNPJ}}','26.052.573/0001-52').replace('{{DATA_VERSAO}}',D[l]).replace('{{EMAIL}}','<a href="mailto:contact@worldadventuresociety.org">contact@worldadventuresociety.org</a>')
    assert '{{' not in t and '[' not in t,(f,l)
    if f=='termos': # aviso de risco em destaque
      p=t.split('<h2>'); p[2]='<h2>'+p[2]; p[2]='<div class="wl-risco" id="aviso-de-risco">'+p[2].strip()+'</div>\n'; t='<h2>'.join([p[0],p[1]])+p[2]+'<h2>'+'<h2>'.join(p[3:])
    open(f'{O}/{s}-{V}-{l}.html','w',encoding='utf-8').write(f'<section id="was-legal" class="wl"><div class="wl-w">\n{t.strip()}\n</div></section>\n')
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
open(f'{O}/legal-{V}.css','w').write(f'''/* legal {V} (31/12/2026): páginas /about/privacy, /terms, /removal-request e /children-and-families. Fonte: ferramentas/legal-2026-12-31. Nunca editar: versão nova. */
.pg-avex-head-div .ds-head-icon{{display:none}}
@media (min-width:768px){{html[data-wf-page] .pg-avex-head-div::before{{background:#b90000 url("{W}icones-cabecalho/legal-1.svg") 50% 50%/62.5% 62.5% no-repeat}}}}
#was-legal.wl{{--f:#000;--c:#14181d;--t:#fff;--s:#d3d6da;--l:#3a4049;--k:#ffb4ab;box-sizing:border-box;width:100%;min-height:50vh;margin:0;padding:44px 0 72px;background:var(--f);color:var(--s);font:400 18px/1.65 Lato,"Open Sans",system-ui,sans-serif;text-align:left}}
html[data-tema="claro"] #was-legal.wl{{--f:#f7f5f0;--c:#fff;--t:#1a1d21;--s:#3c444f;--l:#cfc9bc;--k:#8a0f0f}}
#was-legal .wl-w{{box-sizing:border-box;max-width:884px;margin:0 auto;padding:0 32px}}
#was-legal :is(p,ul,li){{margin:0 0 16px;padding:0;color:var(--s);font:inherit;background:none}}
#was-legal ul{{list-style:disc;padding-left:24px}}#was-legal li{{margin-bottom:10px}}
#was-legal strong{{color:var(--t);font-weight:700}}
#was-legal h2{{margin:40px 0 14px;color:var(--t);font:700 26px/1.25 Montserrat,system-ui,sans-serif;text-align:left;text-transform:none;letter-spacing:0}}
#was-legal a{{color:var(--k);text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}}#was-legal a:focus-visible{{outline:3px solid var(--k);outline-offset:3px}}
#was-legal .wl-risco{{margin:36px 0;padding:24px 26px 10px;background:var(--c);border:1px solid var(--l);border-left:6px solid #b90000;scroll-margin-top:110px}}#was-legal .wl-risco h2{{margin-top:0}}
@media (max-width:640px){{#was-legal.wl{{padding:28px 0 48px}}#was-legal .wl-w{{padding:0 20px}}#was-legal h2{{font-size:22px}}}}
''')
open(f'{O}/legal-{V}.js','w').write('''/* legal %V% (31/12/2026): põe o texto da página legal no espelho. No domínio oficial o Worker já põe (worker/corpos.js). Fonte: ferramentas/legal-2026-12-31. Nunca editar: versão nova. */
(function(){
var m=location.pathname.match(/^(?:\\/(en|es|fr))?\\/(?:about|sobre-a-was)\\/(privacy|terms|removal-request|children-and-families)\\/?$/);if(!m)return;
var s=document.currentScript,B=(s&&s.src||'').split('/v1/')[0]||'https://was-mapa-dados.albertoandrich.workers.dev',n=0,indo=0;
function outra(){if(n++<12)setTimeout(vai,n<4?300:1200)}
function vai(){if(indo||document.getElementById('was-legal'))return;var h=document.querySelector('header.pg-avex-section,.pg-avex-section');if(!h)return outra();indo=1;
 fetch(B+'/v1/legal/'+m[2]+'-%V%-'+(m[1]||'pt')+'.html').then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){indo=0;if(!document.getElementById('was-legal'))h.insertAdjacentHTML('afterend',t)}).catch(function(){indo=0;outra()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',vai);else vai();
})();
'''.replace('%V%',V))
open(R+'/v1/icones-cabecalho/legal-1.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M38 7H16a4 4 0 0 0-4 4v42a4 4 0 0 0 4 4h32a4 4 0 0 0 4-4V21zM38 7v14h14M21 33h22M21 41h22M21 49h13"/></svg>\n')
