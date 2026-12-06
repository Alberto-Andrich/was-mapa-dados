/* WAS Literatura: busca por assunto 1.0.0 (06/12/2026, aprovada pelo Alberto). Índice: was-mapa-dados v1/literatura/busca-assunto-indice.json */
(function(){
if(window.__wasBA)return;window.__wasBA=1;
var nav=document.querySelector('[data-bib=nav]');if(!nav)return;
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0;
var IDX='https://was-mapa-dados.albertoandrich.workers.dev/v1/literatura/busca-assunto-indice.json';
var N=' ',T={
h:['Procure por assunto','Search by topic','Busca por tema','Chercher par thème'],
s:['Escreva um tema com as suas palavras. A busca entende o assunto, mesmo sem a palavra exata do título.','Type a topic in your own words. The search understands the subject, even without the exact words of the title.','Escribe un tema con tus propias palabras. La búsqueda entiende el asunto, aunque no uses las palabras exactas del título.','Écrivez un thème avec vos propres mots. La recherche comprend le sujet, même sans les mots exacts du titre.'],
ph:['Ex.: travessias no gelo, naufrágios, Amazônia','E.g. crossings on the ice, shipwrecks, Amazon','Ej.: travesías en el hielo, naufragios, Amazonia','Ex.'+N+': traversées sur la glace, naufrages, Amazonie'],
b:['Buscar','Search','Buscar','Chercher'],
c:['Limpar','Clear','Borrar','Effacer'],
n1:['1 livro sobre','1 book about','1 libro sobre','1 livre sur'],
nn:['{n} livros sobre','{n} books about','{n} libros sobre','{n} livres sur'],
as:['Assuntos ligados:','Related topics:','Temas relacionados:','Thèmes liés'+N+':'],
no:['Nenhum livro encontrado. Tente outro assunto.','No books found. Try another topic.','No encontramos libros. Prueba otro tema.','Aucun livre trouvé. Essayez un autre thème.'],
ex:['Experimente:','Try:','Prueba:','Essayez'+N+':'],
m:['Mostrar mais','Show more','Mostrar más','Afficher plus'],
er:['A busca está indisponível agora. Navegue pelas estantes abaixo.','Search is unavailable right now. Browse the shelves below.','La búsqueda no está disponible ahora. Recorre las estanterías abajo.','La recherche est indisponible pour le moment. Parcourez les étagères ci-dessous.']};
var EX=[['travessias no gelo','naufrágios','mulheres exploradoras','Amazônia','cavernas','volta ao mundo'],['crossings on the ice','shipwrecks','women explorers','Amazon','caves','around the world'],['travesías en el hielo','naufragios','mujeres exploradoras','Amazonia','cuevas','vuelta al mundo'],['traversées sur la glace','naufrages','femmes exploratrices','Amazonie','grottes','tour du monde']][L];
var Q=L==3?['«'+N,N+'»']:['“','”'];
var SW=' de da do das dos e o a os as em no na nos nas num numa um uma uns umas para pra por pelo pela com sem sobre que ao aos the of and in on at to for with about an from into el la los las en y del al un una unos con sin sobre por para le les des du et au aux dans pour avec sur une un d l livro livros book books libro libros livre livres historia historias story stories quero want quiero veux ';
function n(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
function ws(s){return n(s).match(/[a-z0-9]+/g)||[]}
function st(w){return w.length>4&&/oes$/.test(w)?w.slice(0,-2):w.length>4&&/s$/.test(w)?w.slice(0,-1):w}
function e(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var CARDS={};
document.querySelectorAll('[data-bib-lista] .dw-card').forEach(function(c){var a=c.querySelector('a[data-livro]');if(!a)return;var sl=a.getAttribute('data-livro');if(!sl||CARDS[sl])return;
var t=[].map.call(c.querySelectorAll('.dw-card-h,[data-bib=autor],.dw-card-p'),function(x){return x.textContent}).join(' ');CARDS[sl]={el:c,w:ws(t)}});
var st0=document.createElement('style');st0.textContent='.bq{margin:34px 0 30px;padding:26px 26px 22px;background:#11161d;border:1px solid #262d37;border-radius:4px;font-family:Lato,sans-serif;color:#e6e6e6}.bq h2{font:700 24px/1.2 Montserrat,sans-serif;color:#fff;margin:0 0 8px;text-transform:none}.bq-s{font-size:15px;line-height:1.5;color:#aeb8c3;margin:0 0 16px}.bq-f{display:flex;gap:10px}.bq-f input{flex:1;min-width:0;height:52px;padding:0 16px;background:#0c1117;border:1px solid #3a434e;border-radius:3px;color:#fff;font:400 17px Lato,sans-serif}.bq-f input:focus{outline:none;border-color:#64aaff;box-shadow:0 0 0 2px rgba(100,170,255,.25)}.bq-f button{height:52px;padding:0 20px;border-radius:3px;border:1px solid #b90000;background:#b90000;color:#fff;font:600 14px Montserrat,sans-serif;cursor:pointer}.bq-f button.bq-c{background:none;border-color:#3a434e}.bq-x{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px;font-size:13px;color:#8794a1}.bq-x button{padding:6px 12px;border:1px solid #3a434e;border-radius:999px;background:none;color:#e6e6e6;font:400 13px Lato,sans-serif;cursor:pointer}.bq-x button:hover,.bq-x button:focus-visible{border-color:#c9d1d9;color:#fff}.bq-r{margin-top:22px}.bq-r[hidden]{display:none}.bq-n{font:700 19px/1.3 Montserrat,sans-serif;color:#fff;margin:0 0 6px}.bq-a{font-size:13px;color:#8794a1;margin:0}.bq-r .dw-cards{margin-top:20px}.bq-m{margin-top:18px;height:46px;padding:0 20px;border:1px solid #3a434e;border-radius:3px;background:none;color:#fff;font:600 14px Montserrat,sans-serif;cursor:pointer}@media(max-width:600px){.bq{padding:20px 16px}.bq-f{flex-wrap:wrap}.bq-f input{flex-basis:100%}}';document.head.appendChild(st0);
var box=document.createElement('section');box.className='bq';box.setAttribute('role','search');
box.innerHTML='<h2>'+e(T.h[L])+'</h2><p class="bq-s">'+e(T.s[L])+'</p><form class="bq-f"><label for="bq-i" style="position:absolute;left:-9999px">'+e(T.h[L])+'</label><input id="bq-i" type="search" autocomplete="off" enterkeyhint="search" placeholder="'+e(T.ph[L])+'"><button type="submit">'+e(T.b[L])+'</button><button type="button" class="bq-c" hidden>'+e(T.c[L])+'</button></form><div class="bq-x"><span>'+e(T.ex[L])+'</span>'+EX.map(function(x){return '<button type="button">'+e(x)+'</button>'}).join('')+'</div><div class="bq-r" aria-live="polite" hidden></div>';
nav.parentNode.insertBefore(box,nav);
var inp=box.querySelector('input'),fm=box.querySelector('form'),R=box.querySelector('.bq-r'),cl=box.querySelector('.bq-c'),D=null,ld=null,tm;
function load(){if(!ld)ld=fetch(IDX).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){D=j;return j});return ld}
function busca(q){
var nq=' '+ws(q).join(' ')+' ',tk=ws(q).filter(function(w){return w.length>1&&SW.indexOf(' '+w+' ')<0}).map(st);
if(!tk.length)return null;var cs=[],sc={};
D.c.forEach(function(c){var hit={};c[2].forEach(function(t){if(t.indexOf(' ')>0){if(nq.indexOf(' '+t+' ')>=0)tk.forEach(function(k,i){if(t.indexOf(k)>=0)hit[i]=1})}else tk.forEach(function(k,i){if(k==t||(t.length>=4&&k.indexOf(t)==0&&k.length-t.length<=3)||(k.length>=4&&t.indexOf(k)==0))hit[i]=1})});
var hk=Object.keys(hit);if(hk.length){cs.push(c[1][L]);c[3].forEach(function(b){var s=D.b[b];sc[s]=sc[s]||{};hk.forEach(function(i){sc[s][i]=Math.max(sc[s][i]||0,2)})})}});
Object.keys(CARDS).forEach(function(s){var w=CARDS[s].w;tk.forEach(function(k,i){if(w.some(function(x){return x==k||(k.length>=4&&x.indexOf(k)==0)})){sc[s]=sc[s]||{};sc[s][i]=3}})});
var rs=Object.keys(sc).filter(function(s){return CARDS[s]}).map(function(s){var o=sc[s],k=Object.keys(o);return{s:s,n:k.length,v:k.reduce(function(a,i){return a+o[i]},0)}});
rs.sort(function(a,b){return b.n-a.n||b.v-a.v});
var top=rs.length&&rs[0].n;if(tk.length>1){var all=rs.filter(function(r){return r.n==top});if(all.length>=4)rs=all}
return{r:rs,c:cs}}
function mostra(q){q=(q||'').trim();cl.hidden=!q;if(q.length<3){R.hidden=true;R.innerHTML='';return}
load().then(function(){var o=busca(q);if(!o){R.hidden=true;return}R.hidden=false;
if(!o.r.length){R.innerHTML='<p class="bq-n">'+e(T.no[L])+'</p>';return}
var h='<p class="bq-n">'+e((o.r.length==1?T.n1[L]:T.nn[L].replace('{n}',o.r.length))+' '+Q[0]+q+Q[1])+'</p>'+(o.c.length?'<p class="bq-a">'+e(T.as[L]+' '+o.c.slice(0,5).join(' · '))+'</p>':'');
R.innerHTML=h+'<div data-bib-lista="busca"><div class="dw-cards"></div></div>';var g=R.querySelector('.dw-cards'),i=0;
function mais(){o.r.slice(i,i+12).forEach(function(r){var k=CARDS[r.s].el.cloneNode(true);k.querySelectorAll('.was-sh').forEach(function(x){x.remove()});g.appendChild(k)});i+=12;var mb=R.querySelector('.bq-m');if(mb)mb.remove();
if(i<o.r.length){var b=document.createElement('button');b.type='button';b.className='bq-m';b.textContent=T.m[L]+' ('+(o.r.length-i)+')';b.onclick=mais;R.appendChild(b)}}
mais()}).catch(function(){R.hidden=false;R.innerHTML='<p class="bq-a">'+e(T.er[L])+'</p>'})}
fm.addEventListener('submit',function(ev){ev.preventDefault();clearTimeout(tm);mostra(inp.value)});
inp.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){mostra(inp.value)},300)});
inp.addEventListener('focus',load,{once:true});
cl.addEventListener('click',function(){inp.value='';mostra('');inp.focus()});
box.querySelector('.bq-x').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;inp.value=b.textContent;mostra(inp.value)});
var u=new URLSearchParams(location.search).get('q');if(u){inp.value=u;mostra(u)}
})();
