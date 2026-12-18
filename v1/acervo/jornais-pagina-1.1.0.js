/* WAS · Conteúdo › Acervo › Jornais e revistas 1.1.0 · 18/12/2026 16h40 (1.1.0, pedidos do Alberto de 15h16 e 15h18: resumo da notícia e manchete em cada cartão; seletor de modo Por tema / Por data (linha do tempo); campo de busca por jornal, cidade, país, língua, pessoa, assunto ou ano; 1.0.2: se a imagem não carrega, mostra o cabeçalho desenhado, sem o "?" do navegador; 1.0.1: selo Capa embaixo; links em vermelho claro no escuro, para contraste AA) · Dados: v1/acervo/jornais.json (gerado por hemeroteca/gerar_jornais.py). Classes "wnj-": o script do tema não repinta (prefixo "wn"), as cores dos 2 temas estão aqui. */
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
".wnj-ctl{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin:26px 0 0}.wnj-md{display:inline-flex;border:1px solid var(--ln);border-radius:22px;padding:3px;background:var(--pn)}.wnj-md button{appearance:none;border:0;background:transparent;color:var(--tx);font:700 13px/1 Montserrat,sans-serif;min-height:36px;padding:0 16px;border-radius:18px;cursor:pointer}.wnj-md button[aria-pressed=true]{background:var(--r);color:#fff}.wnj-md button:focus-visible,.wnj-q input:focus-visible{outline:2px solid var(--lk);outline-offset:2px}.wnj-q{flex:1 1 280px;position:relative;max-width:520px}.wnj-q input{width:100%;min-height:42px;padding:0 14px 0 40px;border:1px solid var(--ln);border-radius:22px;background:var(--pn);color:var(--tx);font:400 15px/1.2 Lato,sans-serif}.wnj-q input::placeholder{color:var(--mu);opacity:1}.wnj-q svg{position:absolute;left:14px;top:50%;width:16px;height:16px;margin-top:-8px;fill:none;stroke:var(--mu);stroke-width:2}.wnj-cnt{font-size:14px;color:var(--mu)}.wnj-vz{padding:40px 0;font-size:17px;color:var(--sc)}.wnj-sub{margin:34px 0 16px;font:800 20px/1.25 Montserrat,sans-serif;color:var(--tx);text-transform:none}.wnj-sub{text-transform:capitalize}.wnj-sub span{color:var(--r);margin-right:10px}.wnj-mt{font:700 11px/1.3 Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--lk)}.wnj-hd{font:italic 15px/1.35 Georgia,'Times New Roman',serif;color:var(--tx)}.wnj-rs{font-size:14px;line-height:1.55;color:var(--sc);margin:2px 0 0}.wnj-tm{padding:46px 0 0;border-top:2px solid var(--r);margin-top:30px}.wnj-tm:first-child{margin-top:0}.wnj-tm>h3{font:800 clamp(26px,3vw,40px)/1.1 Montserrat,sans-serif;color:var(--tx);margin:0 0 6px;text-transform:none}.wnj-tm>p{font-size:15px;color:var(--mu);margin:0 0 10px}[hidden].wnj-c,[hidden].wnj-m,[hidden].wnj-tm,[hidden].wnj-mes,[hidden].wnj-nav,[hidden].wnj-vt,[hidden].wnj-vd,[hidden].wnj-vz{display:none!important}"+
"@media (max-width:767px){.wnj-st{grid-template-columns:repeat(2,1fr)}.wnj-st div:nth-child(2){border-right:0}.wnj-st div:nth-child(-n+2){border-bottom:1px solid var(--ln)}.wnj-mh{grid-template-columns:1fr}.wnj-g{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.wnj-ctl{align-items:stretch}.wnj-md{align-self:flex-start}.wnj-rs{font-size:13px}.wnj-ms b{font-size:17px}}";
document.head.appendChild(s)})();
(function(){
if(window.__wasJornais)return;window.__wasJornais=2;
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
n3:['Cada página foi localizada pela busca no texto digitalizado do jornal. A coleção cresce aos poucos, sempre com a origem e os direitos conferidos. Achou um erro? Escreva para a WAS.','Each page was located by searching the newspaper’s digitized text. The collection grows little by little, always with its source and rights checked. Found a mistake? Write to WAS.','Cada página se localizó buscando en el texto digitalizado del periódico. La colección crece poco a poco, siempre con el origen y los derechos verificados. ¿Encontraste un error? Escribe a la WAS.','Chaque page a été repérée par une recherche dans le texte numérisé du journal. La collection s’enrichit peu à peu, toujours avec l’origine et les droits vérifiés. Une erreur ? Écrivez à la WAS.'],
mt:['Por tema','By topic','Por tema','Par thème'],
md:['Por data','By date','Por fecha','Par date'],
mdl:['Organizar','Arrange','Organizar','Classer'],
q:['Busque jornal, cidade, país, língua, pessoa, assunto ou ano','Search newspaper, city, country, language, person, subject or year','Busca periódico, ciudad, país, idioma, persona, tema o año','Cherchez un journal, une ville, un pays, une langue, une personne, un sujet ou une année'],
ql:['Buscar nos jornais','Search the newspapers','Buscar en los periódicos','Chercher dans les journaux'],
cnt:['{n} de {t} páginas','{n} of {t} pages','{n} de {t} páginas','{n} pages sur {t}'],
vz:['Nenhuma página encontrada para “{q}”. Tente outra palavra, um ano (1912) ou o nome de um explorador.','No pages found for “{q}”. Try another word, a year (1912) or an explorer’s name.','No se encontró ninguna página para «{q}». Prueba otra palabra, un año (1912) o el nombre de un explorador.','Aucune page trouvée pour « {q} ». Essayez un autre mot, une année (1912) ou le nom d’un explorateur.'],
nl:['A WAS ainda não leu esta matéria: a página foi achada pela busca de “{t}” no texto digitalizado do jornal.','WAS has not read this article yet: the page was found by searching for “{t}” in the newspaper’s digitized text.','La WAS aún no ha leído esta nota: la página se encontró buscando «{t}» en el texto digitalizado del periódico.','La WAS n’a pas encore lu cet article : la page a été repérée en cherchant « {t} » dans le texte numérisé du journal.'],
lng2:{pt:['em português','in Portuguese','en portugués','en portugais'],es:['em espanhol','in Spanish','en español','en espagnol'],de:['em alemão','in German','en alemán','en allemand'],nl:['em holandês','in Dutch','en neerlandés','en néerlandais'],da:['em dinamarquês','in Danish','en danés','en danois'],no:['em norueguês','in Norwegian','en noruego','en norvégien'],sv:['em sueco','in Swedish','en sueco','en suédois'],ru:['em russo','in Russian','en ruso','en russe'],zh:['em chinês','in Chinese','en chino','en chinois']},
pais2:{gb:['Reino Unido','United Kingdom','Reino Unido','Royaume-Uni'],br:['Brasil','Brazil','Brasil','Brésil'],au:['Austrália','Australia','Australia','Australie'],nz:['Nova Zelândia','New Zealand','Nueva Zelanda','Nouvelle-Zélande'],de:['Alemanha','Germany','Alemania','Allemagne'],at:['Áustria','Austria','Austria','Autriche'],es:['Espanha','Spain','España','Espagne'],pt:['Portugal','Portugal','Portugal','Portugal'],it:['Itália','Italy','Italia','Italie'],nl:['Holanda','Netherlands','Países Bajos','Pays-Bas'],dk:['Dinamarca','Denmark','Dinamarca','Danemark'],no:['Noruega','Norway','Noruega','Norvège'],ru:['Rússia','Russia','Rusia','Russie'],cn:['China','China','China','Chine'],ar:['Argentina','Argentina','Argentina','Argentine'],cl:['Chile','Chile','Chile','Chili'],fi:['Finlândia','Finland','Finlandia','Finlande'],lu:['Luxemburgo','Luxembourg','Luxemburgo','Luxembourg']}
};

var MES=[['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],['January','February','March','April','May','June','July','August','September','October','November','December'],['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']];
function dt(d){var a=d.split('-'),m=MES[L][+a[1]-1],dd=+a[2];if(L==1)return m+' '+dd+', '+a[0];if(L==3)return (dd==1?'1er':dd)+' '+m+' '+a[0];return dd+' de '+m+' de '+a[0]}
function pn(p){return g((T.pais[p]||T.pais2[p])||p)}
function ln(l){return g((T.lng[l]||T.lng2[l])||l)}
var GO={loc:['Ver a página na Library of Congress ↗','View the page at the Library of Congress ↗','Ver la página en la Library of Congress ↗','Voir la page à la Library of Congress ↗'],gallica:['Ver a página na Gallica (BnF) ↗','View the page on Gallica (BnF) ↗','Ver la página en Gallica (BnF) ↗','Voir la page sur Gallica (BnF) ↗']};
var GOX=['Ver a página em {f} ↗','View the page at {f} ↗','Ver la página en {f} ↗','Voir la page sur {f} ↗'];
function go(it){return GO[it.f]?g(GO[it.f]):g(GOX).replace('{f}',it.fn||it.f)}
function sa(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’'“”«»"]/g,' ')}
var dn=0;
function ld(u,nx){fetch(u,{cache:'no-cache'}).then(function(r){return r.ok?r.json():null}).then(function(x){if(x&&x.momentos&&!dn){dn=1;build(x)}else if(!x&&nx)nx()},function(){if(nx)nx()})}
ld('https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/jornais.json',function(){ld('https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/acervo/jornais.json')});
window.wnjFalha=function(i){try{var m=i.nextElementSibling;i.remove();if(m)m.hidden=false}catch(x){}};
function card(it,m,comMom){
var ttl=it.j+' · '+dt(it.d);
var ms='<div class="wnj-ms" aria-hidden="true"><b>'+e(it.j)+'</b><i>'+e(it.c)+' · '+e(dt(it.d))+'</i><span></span><span></span><span></span></div>';
var im=it.img?'<img src="'+e(it.img)+'" alt="'+e(it.j+', '+dt(it.d)+', '+g(T.pg)+' '+it.pg)+'" loading="lazy" onerror="wnjFalha(this)">'+ms.replace('class="wnj-ms"','class="wnj-ms" hidden'):ms;
var rs=it.r?g(it.r):g(T.nl).replace('{t}',it.t);
var txt=[it.j,it.c,pn(it.p),ln(it.l),dt(it.d),it.d.slice(0,4),it.t,it.h,rs,g(m.tt),it.fn||it.f].concat(it.k||[]).join(' ');
return '<a class="wnj-c" data-q="'+e(sa(txt))+'" data-d="'+e(it.d)+'" href="'+e(it.u)+'" target="_blank" rel="noopener" aria-label="'+e(ttl+' — '+go(it))+'"><div class="wnj-im">'+im+(it.pg==1?'<span class="wnj-cap">'+e(g(T.cap))+'</span>':'')+'</div><div class="wnj-b">'+(comMom?'<span class="wnj-mt">'+e(m.ano+' · '+g(m.tt))+'</span>':'')+'<strong>'+e(it.j)+'</strong><small>'+e(it.c)+', '+e(pn(it.p))+' · '+e(ln(it.l))+'</small><small>'+e(dt(it.d))+' · '+e(g(T.pg))+' '+it.pg+'</small>'+(it.h?'<span class="wnj-hd" lang="'+e(it.l)+'">“'+e(it.h)+'”</span>':'')+'<p class="wnj-rs">'+e(rs)+'</p><span class="wnj-go">'+e(go(it))+'</span></div></a>'}
function cab(m){return '<div class="wnj-mh"><div class="wnj-yr">'+e(m.ano)+'</div><div><h3>'+e(g(m.tt))+'</h3><p>'+e(g(m.tx))+'</p><div class="wnj-lk">'+(m.lk||[]).map(function(k){return '<a href="'+PRE+k[0]+'">'+e(g(k[1]))+' →</a>'}).join('')+'</div></div></div>'}
function build(D){
var M=D.momentos,TM=D.temas||[];
var h1=document.querySelector('.pg-avex-head-title');if(h1)h1.textContent=g(T.h1);
var n=0,J={},P={},TODOS=[];M.forEach(function(m){m.it.forEach(function(i){n++;J[i.j]=1;P[i.p]=1;TODOS.push([i,m])})});
var nj=Object.keys(J).length,np=Object.keys(P).length;
var hl=D.hl?g(D.hl):g(T.hl);
var h='<div class="wnj"><div class="wnj-hero"><span class="wnj-k">'+e(g(T.k))+'</span><h2>'+g(T.ht)+'</h2><p class="wnj-hl">'+e(hl.replace('{n}',n))+'</p>';
h+='<div class="wnj-st"><div><b>'+n+'</b><span>'+e(g(T.s1))+'</span></div><div><b>'+nj+'</b><span>'+e(g(T.s2))+'</span></div><div><b>'+M.length+'</b><span>'+e(g(T.s3))+'</span></div><div><b>'+np+'</b><span>'+e(g(T.s4))+'</span></div></div>';
h+='<div class="wnj-ctl"><div class="wnj-md" role="group" aria-label="'+e(g(T.mdl))+'"><button type="button" data-m="tema" aria-pressed="true">'+e(g(T.mt))+'</button><button type="button" data-m="data" aria-pressed="false">'+e(g(T.md))+'</button></div>';
h+='<label class="wnj-q"><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">'+e(g(T.ql))+'</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" autocomplete="off" placeholder="'+e(g(T.q))+'"></label><span class="wnj-cnt" aria-live="polite"></span></div>';
h+='<nav class="wnj-nav" aria-label="'+e(g(T.h1))+'">'+M.map(function(m){return '<a href="#j-'+m.id+'">'+e(m.ano+' · '+g(m.tt))+'</a>'}).join('')+'</nav></div>';
/* modo Por tema: temas (se houver) > momentos > cartões */
h+='<div class="wnj-vt">';
var usados={};
function blocoMom(m){usados[m.id]=1;return '<section class="wnj-m" id="j-'+m.id+'">'+cab(m)+'<div class="wnj-g">'+m.it.map(function(i){return card(i,m,0)}).join('')+'</div></section>'}
TM.forEach(function(t){var ms=M.filter(function(m){return m.tm==t.id});if(!ms.length)return;h+='<div class="wnj-tm"><h3>'+e(g(t.tt))+'</h3>'+(t.tx?'<p>'+e(g(t.tx))+'</p>':'')+ms.map(blocoMom).join('')+'</div>'});
M.forEach(function(m){if(!usados[m.id])h+=blocoMom(m)});
h+='</div>';
/* modo Por data: linha do tempo por mês */
var ord=TODOS.slice().sort(function(a,b){return a[0].d<b[0].d?-1:a[0].d>b[0].d?1:0}),grp=[],ult='';
ord.forEach(function(x){var k=x[0].d.slice(0,7);if(k!=ult){grp.push([k,[]]);ult=k}grp[grp.length-1][1].push(x)});
h+='<div class="wnj-vd" hidden>'+grp.map(function(gx){return '<section class="wnj-mes"><h3 class="wnj-sub"><span>'+e(gx[0].slice(0,4))+'</span>'+e(MES[L][+gx[0].slice(5,7)-1])+'</h3><div class="wnj-g">'+gx[1].map(function(x){return card(x[0],x[1],1)}).join('')+'</div></section>'}).join('')+'</div>';
h+='<p class="wnj-vz" hidden></p>';
h+='<div class="wnj-nota"><h4>'+e(g(T.nt))+'</h4><p>'+e(g(T.n1))+'</p><p>'+e(g(T.n2))+'</p><p>'+e(g(T.n3))+'</p></div></div>';
var d=document.createElement('div');d.innerHTML=h;var W=d.firstChild;wr.appendChild(W);
var VT=W.querySelector('.wnj-vt'),VD=W.querySelector('.wnj-vd'),NAV=W.querySelector('.wnj-nav'),IN=W.querySelector('.wnj-q input'),CN=W.querySelector('.wnj-cnt'),VZ=W.querySelector('.wnj-vz'),BT=W.querySelectorAll('.wnj-md button');
var modo='tema';
try{var u=new URLSearchParams(location.search);if(u.get('modo')=='data')modo='data';if(u.get('q'))IN.value=u.get('q')}catch(x){}
function filtra(){
var q=sa(IN.value).trim(),ps=q?q.split(/\s+/):[],V=modo=='data'?VD:VT,vis=0;
V.querySelectorAll('.wnj-c').forEach(function(c){var ok=ps.every(function(p){return c.getAttribute('data-q').indexOf(p)>=0});c.hidden=!ok;if(ok)vis++});
V.querySelectorAll('.wnj-m,.wnj-mes,.wnj-tm').forEach(function(s){s.hidden=!s.querySelector('.wnj-c:not([hidden])')});
CN.textContent=q?g(T.cnt).replace('{n}',vis).replace('{t}',n):'';
VZ.hidden=!(q&&!vis);if(q&&!vis)VZ.textContent=g(T.vz).replace('{q}',IN.value.trim());
NAV.hidden=modo=='data'||!!q}
function poe(m){modo=m;VT.hidden=m!='tema';VD.hidden=m!='data';BT.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-m')==m?'true':'false')});filtra();
try{var u=new URL(location.href);if(m=='data')u.searchParams.set('modo','data');else u.searchParams.delete('modo');history.replaceState(null,'',u.pathname+u.search+u.hash)}catch(x){}}
BT.forEach(function(b){b.addEventListener('click',function(){poe(b.getAttribute('data-m'))})});
var tq;IN.addEventListener('input',function(){clearTimeout(tq);tq=setTimeout(filtra,120)});
poe(modo)}
})();
