/* WAS · Conteúdo › Acervo › Jornais e revistas 1.0.2 · 18/12/2026 (1.0.2: se a imagem não carrega, mostra o cabeçalho desenhado, sem o "?" do navegador; 1.0.1: selo Capa embaixo; links em vermelho claro no escuro, para contraste AA) · Dados: v1/acervo/jornais.json (gerado por hemeroteca/gerar_jornais.py). Classes "wnj-": o script do tema não repinta (prefixo "wn"), as cores dos 2 temas estão aqui. */
(function(){if(document.getElementById('wnj-css'))return;var s=document.createElement('style');s.id='wnj-css';s.textContent=
"#inicio .dw-lead,#inicio .dw-small{display:none}"+
".wnj{--r:#b90000;--rh:#d41a1a;--tx:#e6e6e6;--sc:#c9d1d9;--mu:#9aa3ad;--ln:#262d37;--pn:#11161d;--pa:#e9dfc8;--ink:#1a1d21;--lk:#ef5a48;color:var(--tx);font-family:Lato,sans-serif;padding:10px 0 40px}"+
"html[data-tema=claro] .wnj{--r:#a3180f;--rh:#8a140c;--tx:#1a1d21;--sc:#4a5361;--mu:#5f6873;--ln:#d9d4ca;--pn:#fff;--pa:#f3ecdc;--lk:#a3180f}"+
".wnj *{box-sizing:border-box}.wnj a{text-decoration:none}"+
".wnj-hero{padding:30px 0 34px;border-bottom:1px solid var(--ln);margin-bottom:20px}"+
".wnj-k{display:inline-block;font:700 12px/1 Montserrat,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#fff;background:var(--r);padding:7px 12px;border-radius:2px;margin:0 0 22px}"+
".wnj-hero h2{font:800 clamp(36px,5vw,72px)/1.04 Montserrat,sans-serif;color:var(--tx);margin:0 0 20px;letter-spacing:-.02em;text-transform:none}"+
".wnj-hero h2 em{font-style:normal;color:var(--r)}"+
".wnj-hl{font-size:clamp(17px,1.4vw,20px);line-height:1.6;color:var(--sc);margin:0 0 26px;max-width:760px}"+
".wnj-st{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);margin:26px 0 0}"+
".wnj-st div{padding:18px 18px 16px;border-right:1px solid var(--ln)}.wnj-st div:last-child{border-right:0}"+
".wnj-st b{display:block;font:700 24px/1.1 Montserrat,sans-serif;color:var(--tx);margin-bottom:6px}.wnj-st span{font-size:13px;color:var(--mu)}"+
".wnj-nav{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0}"+
".wnj-nav a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--ln);border-radius:20px;color:var(--tx);font:600 13px/1.2 Montserrat,sans-serif}"+
".wnj-nav a:hover,.wnj-nav a:focus-visible{background:var(--r);border-color:var(--r);color:#fff}"+
".wnj-m{padding:46px 0 10px;border-top:1px solid var(--ln);scroll-margin-top:90px}.wnj-m:first-of-type{border-top:0}"+
".wnj-mh{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 26px;align-items:start;margin-bottom:26px}"+
".wnj-yr{font:900 clamp(54px,7vw,96px)/.85 Montserrat,sans-serif;color:var(--r);letter-spacing:-.04em}"+
".wnj-mh h3{font:800 clamp(24px,2.6vw,36px)/1.15 Montserrat,sans-serif;color:var(--tx);margin:4px 0 12px;text-transform:none}"+
".wnj-mh p{font-size:17px;line-height:1.65;color:var(--sc);margin:0 0 12px;max-width:760px}"+
".wnj-lk{display:flex;flex-wrap:wrap;gap:6px 18px}.wnj-lk a{color:var(--lk);font:700 14px/1.4 Montserrat,sans-serif}.wnj-lk a:hover{text-decoration:underline}"+
".wnj-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:18px}"+
".wnj-c{display:flex;flex-direction:column;background:var(--pn);border:1px solid var(--ln);border-radius:3px;overflow:hidden;color:var(--tx);transition:transform .15s,border-color .15s}"+
".wnj-c:hover,.wnj-c:focus-visible{transform:translateY(-2px);border-color:var(--r)}"+
".wnj-im{position:relative;aspect-ratio:3/4;background:var(--pa);overflow:hidden;border-bottom:1px solid var(--ln)}"+
".wnj-im img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}"+
".wnj-ms[hidden]{display:none!important}"+
".wnj-ms{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:22px 14px;text-align:center;color:var(--ink)}"+
".wnj-ms b{font:700 22px/1.1 Georgia,'Times New Roman',serif;border-bottom:3px double var(--ink);padding-bottom:8px;margin-bottom:10px;width:100%}"+
".wnj-ms i{font:italic 13px/1.3 Georgia,serif;opacity:.8}"+
".wnj-ms span{display:block;width:100%;height:7px;margin-top:9px;background:repeating-linear-gradient(90deg,rgba(26,29,33,.28) 0 30%,transparent 30% 34%)}"+
".wnj-cap{position:absolute;left:10px;bottom:10px;background:var(--r);color:#fff;font:700 11px/1 Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:6px 8px;border-radius:2px}"+
".wnj-b{padding:14px 14px 16px;display:flex;flex-direction:column;gap:5px;flex:1}"+
".wnj-b strong{font:700 16px/1.25 Montserrat,sans-serif;color:var(--tx)}"+
".wnj-b small{font-size:13px;line-height:1.45;color:var(--mu)}"+
".wnj-go{margin-top:auto;padding-top:8px;color:var(--lk);font:700 13px/1.3 Montserrat,sans-serif}"+
".wnj-nota{margin:50px 0 0;padding:22px 24px;border:1px solid var(--ln);border-radius:3px;background:var(--pn)}"+
".wnj-nota h4{font:700 15px/1.3 Montserrat,sans-serif;color:var(--tx);margin:0 0 10px;text-transform:none}"+
".wnj-nota p{font-size:14px;line-height:1.6;color:var(--sc);margin:0 0 8px}.wnj-nota a{color:var(--lk);text-decoration:underline}"+
"@media (max-width:767px){.wnj-st{grid-template-columns:repeat(2,1fr)}.wnj-st div:nth-child(2){border-right:0}.wnj-st div:nth-child(-n+2){border-bottom:1px solid var(--ln)}.wnj-mh{grid-template-columns:1fr}.wnj-g{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.wnj-ms b{font-size:17px}}";
document.head.appendChild(s)})();
(function(){
if(window.__wasJornais)return;window.__wasJornais=1;
var ini=document.getElementById('inicio');if(!ini)return;var wr=ini.querySelector('.dw-wrap')||ini;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
function fr(s){return L==3?String(s).replace(/ ([:;?!»])/g,'\u202f$1').replace(/« /g,'«\u202f'):s}
function g(a){return a==null?'':fr(Array.isArray(a)?a[L]:a)}
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var T={
h1:['Jornais e revistas','Newspapers and magazines','Periódicos y revistas','Journaux et magazines'],
k:['Acervo · Jornais e revistas','Collection · Newspapers and magazines','Acervo · Periódicos y revistas','Collections · Journaux et magazines'],
ht:['Quando a aventura <em>virou notícia</em>.','When adventure <em>made the news</em>.','Cuando la aventura <em>fue noticia</em>.','Quand l’aventure <em>faisait la une</em>.'],
hl:['A hemeroteca histórica da WAS: as páginas de jornal em que o mundo leu, no dia seguinte, as grandes notícias da exploração. Começamos pela corrida ao Polo Sul e pela odisseia do Endurance, em {n} páginas de jornais dos Estados Unidos e da França.','WAS’s historical newspaper archive: the pages where the world read, the next morning, the great news of exploration. We start with the race to the South Pole and the Endurance odyssey, in {n} pages from newspapers in the United States and France.','La hemeroteca histórica de la WAS: las páginas de periódico en las que el mundo leyó, al día siguiente, las grandes noticias de la exploración. Empezamos por la carrera al Polo Sur y la odisea del Endurance, en {n} páginas de periódicos de Estados Unidos y Francia.','Les archives de presse historiques de la WAS : les pages où le monde lut, le lendemain, les grandes nouvelles de l’exploration. Nous commençons par la course au pôle Sud et l’odyssée de l’Endurance, en {n} pages de journaux des États-Unis et de France.'],
s1:['páginas de jornal','newspaper pages','páginas de periódico','pages de journaux'],
s2:['jornais','newspapers','periódicos','journaux'],
s3:['grandes notícias','big stories','grandes noticias','grands événements'],
s4:['países','countries','países','pays'],
cap:['Capa','Front page','Portada','À la une'],
pg:['página','page','página','page'],
men:['Menciona {t}','Mentions {t}','Menciona a {t}','Mentionne {t}'],
pais:{us:['Estados Unidos','United States','Estados Unidos','États-Unis'],fr:['França','France','Francia','France']},
lng:{en:['em inglês','in English','en inglés','en anglais'],fr:['em francês','in French','en francés','en français'],it:['em italiano','in Italian','en italiano','en italien']},
gol:['Ver a página na Library of Congress ↗','View the page at the Library of Congress ↗','Ver la página en la Library of Congress ↗','Voir la page à la Library of Congress ↗'],
gog:['Ver a página na Gallica (BnF) ↗','View the page on Gallica (BnF) ↗','Ver la página en Gallica (BnF) ↗','Voir la page sur Gallica (BnF) ↗'],
nt:['Sobre esta coleção','About this collection','Sobre esta colección','À propos de cette collection'],
n1:['Os jornais americanos vêm da coleção Chronicling America, da Library of Congress, que os considera de domínio público ou sem restrição conhecida de direitos. Crédito: Library of Congress, Chronicling America.','The American newspapers come from the Library of Congress’s Chronicling America collection, which considers them to be in the public domain or to have no known copyright restrictions. Credit: Library of Congress, Chronicling America.','Los periódicos estadounidenses vienen de la colección Chronicling America, de la Library of Congress, que los considera de dominio público o sin restricciones de derechos conocidas. Crédito: Library of Congress, Chronicling America.','Les journaux américains proviennent de la collection Chronicling America de la Library of Congress, qui les considère comme relevant du domaine public ou sans restriction de droits connue. Crédit : Library of Congress, Chronicling America.'],
n2:['Os jornais franceses estão na Gallica, a biblioteca digital da Biblioteca Nacional da França. Aqui mostramos apenas o link para cada página; a leitura é feita no site da Gallica. Fonte: gallica.bnf.fr / BnF.','The French newspapers are on Gallica, the digital library of the National Library of France. Here we only link to each page; you read it on the Gallica site. Source: gallica.bnf.fr / BnF.','Los periódicos franceses están en Gallica, la biblioteca digital de la Biblioteca Nacional de Francia. Aquí solo mostramos el enlace a cada página; la lectura se hace en el sitio de Gallica. Fuente: gallica.bnf.fr / BnF.','Les journaux français sont sur Gallica, la bibliothèque numérique de la Bibliothèque nationale de France. Nous ne donnons ici que le lien vers chaque page ; la lecture se fait sur le site de Gallica. Source : gallica.bnf.fr / BnF.'],
n3:['Cada página foi localizada pela busca no texto digitalizado do jornal. A coleção cresce aos poucos, sempre com a origem e os direitos conferidos. Achou um erro? Escreva para a WAS.','Each page was located by searching the newspaper’s digitized text. The collection grows little by little, always with its source and rights checked. Found a mistake? Write to WAS.','Cada página se localizó buscando en el texto digitalizado del periódico. La colección crece poco a poco, siempre con el origen y los derechos verificados. ¿Encontraste un error? Escribe a la WAS.','Chaque page a été repérée par une recherche dans le texte numérisé du journal. La collection s’enrichit peu à peu, toujours avec l’origine et les droits vérifiés. Une erreur ? Écrivez à la WAS.']
};
var MES=[['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],['January','February','March','April','May','June','July','August','September','October','November','December'],['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']];
function dt(d){var a=d.split('-'),m=MES[L][+a[1]-1],dd=+a[2];if(L==1)return m+' '+dd+', '+a[0];if(L==3)return (dd==1?'1er':dd)+' '+m+' '+a[0];return dd+' de '+m+' de '+a[0]}
var dn=0;
function ld(u,nx){fetch(u,{cache:'no-cache'}).then(function(r){return r.ok?r.json():null}).then(function(x){if(x&&x.momentos&&!dn){dn=1;build(x.momentos)}else if(!x&&nx)nx()},function(){if(nx)nx()})}
ld('https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/jornais.json',function(){ld('https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/acervo/jornais.json')});
window.wnjFalha=function(i){try{var m=i.nextElementSibling;i.remove();if(m)m.hidden=false}catch(x){}};
function card(it){
var ttl=it.j+' · '+dt(it.d);
var ms='<div class="wnj-ms" aria-hidden="true"><b>'+e(it.j)+'</b><i>'+e(it.c)+' · '+e(dt(it.d))+'</i><span></span><span></span><span></span></div>';
var im=it.img?'<img src="'+e(it.img)+'" alt="'+e(it.j+', '+dt(it.d)+', '+g(T.pg)+' '+it.pg)+'" loading="lazy" onerror="wnjFalha(this)">'+ms.replace('class="wnj-ms"','class="wnj-ms" hidden'):ms;
return '<a class="wnj-c" href="'+e(it.u)+'" target="_blank" rel="noopener" aria-label="'+e(ttl+' — '+(it.f=='loc'?g(T.gol):g(T.gog)))+'"><div class="wnj-im">'+im+(it.pg==1?'<span class="wnj-cap">'+e(g(T.cap))+'</span>':'')+'</div><div class="wnj-b"><strong>'+e(it.j)+'</strong><small>'+e(it.c)+', '+e(g(T.pais[it.p]))+' · '+e(g(T.lng[it.l]))+'</small><small>'+e(dt(it.d))+' · '+e(g(T.pg))+' '+it.pg+' · '+e(g(T.men).replace('{t}',it.t))+'</small><span class="wnj-go">'+e(it.f=='loc'?g(T.gol):g(T.gog))+'</span></div></a>'}
function build(M){
var h1=document.querySelector('.pg-avex-head-title');if(h1)h1.textContent=g(T.h1);
var n=0,J={},P={};M.forEach(function(m){m.it.forEach(function(i){n++;J[i.j]=1;P[i.p]=1})});
var nj=Object.keys(J).length,np=Object.keys(P).length;
var h='<div class="wnj"><div class="wnj-hero"><span class="wnj-k">'+e(g(T.k))+'</span><h2>'+g(T.ht)+'</h2><p class="wnj-hl">'+e(g(T.hl).replace('{n}',n))+'</p>';
h+='<div class="wnj-st"><div><b>'+n+'</b><span>'+e(g(T.s1))+'</span></div><div><b>'+nj+'</b><span>'+e(g(T.s2))+'</span></div><div><b>'+M.length+'</b><span>'+e(g(T.s3))+'</span></div><div><b>'+np+'</b><span>'+e(g(T.s4))+'</span></div></div>';
h+='<nav class="wnj-nav" aria-label="'+e(g(T.h1))+'">'+M.map(function(m){return '<a href="#j-'+m.id+'">'+e(m.ano+' · '+g(m.tt))+'</a>'}).join('')+'</nav></div>';
M.forEach(function(m){
h+='<section class="wnj-m" id="j-'+m.id+'"><div class="wnj-mh"><div class="wnj-yr">'+e(m.ano)+'</div><div><h3>'+e(g(m.tt))+'</h3><p>'+e(g(m.tx))+'</p><div class="wnj-lk">'+(m.lk||[]).map(function(k){return '<a href="'+PRE+k[0]+'">'+e(g(k[1]))+' →</a>'}).join('')+'</div></div></div>';
h+='<div class="wnj-g">'+m.it.map(card).join('')+'</div></section>'});
h+='<div class="wnj-nota"><h4>'+e(g(T.nt))+'</h4><p>'+e(g(T.n1))+'</p><p>'+e(g(T.n2))+'</p><p>'+e(g(T.n3))+'</p></div></div>';
var d=document.createElement('div');d.innerHTML=h;wr.appendChild(d.firstChild)}
})();
