/* herois-1.0.4 (25/12/2026, chat 76): = 1.0.3 + três heróis sem data de nascimento conhecida mostravam os anos de atividade como se fossem nascimento e morte. Desfazer: voltar para 1.0.3. */
/* herois 1.0.3 (13/12, 23h10): heroi sem foto no 1o desenho mostra a inicial em vez de img quebrada; a foto entra quando chegam os dados do CMS. Base 1.0.2. */
/* WAS — Heróis Invisíveis 1.0.2 (13/12/2026, 22h40): a lista aparece na hora com os dados do herois.json; resumo e foto do CMS (Worker) entram depois, sem esperar (quando o Worker demorava ~15 s para montar a lista do CMS, a página ficava vazia esse tempo todo). Base 1.0.1 (13/12/2026, 22h05): a lista ficava vazia porque 27 heróis não tinham resumo/foto no herois.json. Agora resumo, foto e 'publicado' vêm do CMS (Worker exploradores-home-1) quando faltam, e nenhum campo ausente quebra a lista. Base 1.0.0 (13/12/2026). Monta a lista da página /mundo-was/herois-invisiveis
   a partir de v1/herois/herois.json (Worker). Contagens calculadas dos dados, nunca escritas à mão.
   Desfazer: tirar o <script> do rodapé da página. */
(function(){
var BASE='https://was-mapa-dados.albertoandrich.workers.dev/v1/herois/';
var p=location.pathname, L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0, PRE=['','/en','/es','/fr'][L];
var T={
 intro:['Nem todo mundo que mudou o mapa do mundo partiu em expedição. Cartógrafos que desenharam terras que nunca viram, cientistas que inventaram os instrumentos, patronos que financiaram as viagens, religiosos, botânicos e, sobretudo, guias, intérpretes e navegadores nativos sem os quais muitos exploradores não teriam voltado. Muitos ficaram em segundo plano, ou foram esquecidos, e só depois a história reconheceu o seu papel.',
  'Not everyone who changed the map of the world set out on an expedition. Cartographers who drew lands they never saw, scientists who invented the instruments, patrons who paid for the voyages, clergy, botanists and, above all, guides, interpreters and native navigators without whom many explorers would never have come home. Many stayed in the background, or were forgotten, and only later did history recognise their part.',
  'No todos los que cambiaron el mapa del mundo partieron en una expedición. Cartógrafos que dibujaron tierras que nunca vieron, científicos que inventaron los instrumentos, mecenas que pagaron los viajes, religiosos, botánicos y, sobre todo, guías, intérpretes y navegantes nativos sin los cuales muchos exploradores no habrían vuelto. Muchos quedaron en segundo plano, o fueron olvidados, y solo después la historia reconoció su papel.',
  'Tous ceux qui ont changé la carte du monde ne sont pas partis en expédition. Des cartographes qui dessinèrent des terres qu’ils ne virent jamais, des savants qui inventèrent les instruments, des mécènes qui payèrent les voyages, des religieux, des botanistes et, surtout, des guides, des interprètes et des navigateurs autochtones sans lesquels bien des explorateurs ne seraient jamais revenus. Beaucoup sont restés dans l’ombre, ou ont été oubliés, et l’histoire n’a reconnu leur rôle que plus tard.'],
 met:['Em cada perfil, a WAS separa o que é fato confirmado, o que ainda é dúvida e o que é especulação, para que você saiba exatamente em que pé está a história.',
  'In every profile, WAS separates confirmed fact from what is still doubtful and from what is speculation, so you know exactly where the story stands.',
  'En cada perfil, la WAS separa lo que es hecho confirmado, lo que aún es duda y lo que es especulación, para que sepas exactamente en qué punto está la historia.',
  'Dans chaque portrait, la WAS distingue le fait confirmé, le doute et la spéculation, pour que vous sachiez exactement où en est l’histoire.'],
 cont:['{p} de {t} perfis publicados','{p} of {t} profiles published','{p} de {t} perfiles publicados','{p} portraits publiés sur {t}'],
 breve:['Em breve','Coming soon','Próximamente','Bientôt'],
 ler:['Ler o perfil','Read the profile','Leer el perfil','Lire le portrait']};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function css(){if(document.getElementById('hi-css'))return;var s=document.createElement('style');s.id='hi-css';s.textContent=
'.hi-cont{font:600 13px/1.4 Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.75;margin:8px 0 28px}'+
'.hi-g{margin:36px 0 8px}.hi-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}'+
'.hi-c{display:flex;flex-direction:column;border:1px solid rgba(127,127,127,.28);border-radius:6px;overflow:hidden;text-decoration:none;color:inherit;min-height:100%}'+
'.hi-c img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}.hi-ph{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;background:rgba(127,127,127,.12);font:700 34px Montserrat,sans-serif;opacity:.55}'+
'.hi-b{padding:12px 14px 14px}.hi-n{font:700 17px/1.25 Montserrat,sans-serif;margin:0 0 4px}.hi-a{font-size:13px;opacity:.7;margin:0 0 8px}.hi-r{font-size:15px;line-height:1.45;margin:0 0 8px}'+
'.hi-s{display:inline-block;font:600 12px Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#a3180f}a.hi-c:hover{border-color:#a3180f}'+
'.hi-off{opacity:.62}';document.head.appendChild(s)}
function draw(d){var box=document.getElementById('herois-lista');if(!box)return;css();
 var hs=d.herois,pub=hs.filter(function(h){return h.pub}).length,o='';
 o+='<p class="dw-p">'+T.intro[L]+'</p><p class="dw-p">'+T.met[L]+'</p>';
 o+='<div class="hi-cont">'+T.cont[L].replace('{p}',pub).replace('{t}',hs.length)+'</div>';
 d.grupos.forEach(function(g){var it=hs.filter(function(h){return h.g===g.id});if(!it.length)return;
  o+='<h2 class="dw-h2 hi-g">'+esc(g.nome[L])+' <span style="opacity:.55;font-weight:500">('+it.length+')</span></h2><div class="hi-grid">';
  it.forEach(function(h){var nm=esc(h.nome[L]);
   if(h.pub){o+='<a class="hi-c" href="'+PRE+'/explorers/'+h.slug+'">'+(h.img?'<img loading="lazy" src="'+esc(h.img)+'" alt="'+nm+'">':'<div class="hi-ph">'+esc(h.nome[L].charAt(0))+'</div>')+'<div class="hi-b"><p class="hi-n">'+nm+'</p><p class="hi-a">'+esc(h.anos)+'</p><p class="hi-r">'+esc(h.resumo[L])+'</p><span class="hi-s">'+T.ler[L]+' →</span></div></a>';}
   else{o+='<div class="hi-c hi-off"><div class="hi-ph">'+esc(h.nome[L].charAt(0))+'</div><div class="hi-b"><p class="hi-n">'+nm+'</p><p class="hi-a">'+esc(h.anos)+'</p><span class="hi-s">'+T.breve[L]+'</span></div></div>';}
  });o+='</div>';});
 box.innerHTML=o;}
var ANOS={'james-chuma':['morreu em 1882','died in 1882','murió en 1882','mort en 1882'],'abdullah-susi':['morreu em 1891','died in 1891','murió en 1891','mort en 1891'],'kintup':['no Tibete de 1880 a 1884','in Tibet, 1880 to 1884','en el Tíbet, de 1880 a 1884','au Tibet, de 1880 à 1884']};
var LC=['pt','en','es','fr'][L],WV='https://was-mapa-dados.albertoandrich.workers.dev/v1/';
function chv(u){var b;try{b=decodeURIComponent(String(u).split('/').pop())}catch(e){return ''}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
function prep(d,M){d.herois.forEach(function(h){var c=M[h.slug];
  if(!Array.isArray(h.nome))h.nome=[h.nome||h.slug,h.nome||h.slug,h.nome||h.slug,h.nome||h.slug];
  if(!Array.isArray(h.resumo))h.resumo=['','','',''];
  if(c){h.pub=true;if(!h.resumo[L])h.resumo[L]=c.r||'';if(!h.img&&c.f){var k=chv(c.f);h.img=k?WV+'leves/'+k+'-480.webp':c.f;h.imgf=c.f}}
  h.anos=(ANOS[h.slug]||[])[L]||h.anos||'';});return d}
function fallbackImgs(d){[].forEach.call(document.querySelectorAll('#herois-lista img'),function(im){var h=null;d.herois.forEach(function(x){if(x.img===im.getAttribute('src'))h=x});if(h&&h.imgf)im.onerror=function(){im.onerror=null;im.src=h.imgf}})}
fetch(BASE+'herois.json?v=3').then(function(r){return r.json()}).then(function(d){
 var base=JSON.parse(JSON.stringify(d));
 try{draw(prep(JSON.parse(JSON.stringify(base)),{}))}catch(e){console.warn('herois',e)}
 fetch(WV+'cms/exploradores-home-1.json?l='+LC).then(function(r){return r.ok?r.json():{itens:[]}}).then(function(j){var M={};(j.itens||[]).forEach(function(x){M[x.s]=x});var d2=prep(JSON.parse(JSON.stringify(base)),M);draw(d2);fallbackImgs(d2)}).catch(function(){});
}).catch(function(e){console.warn('herois',e)});
})();
