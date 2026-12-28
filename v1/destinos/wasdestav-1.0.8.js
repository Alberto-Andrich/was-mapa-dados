/* WAS wasdestav 1.0.8 (28/12/2026): = 1.0.7 com wasdestav-dados-8 (perfis fora do ar até ficarem completos: alcides-falanghe-e-tatiana-zanardi, allan-piccinin, alvanir-jornada-oliveira, carolina-schrappe, fernando-barros, gustavo-ziller, karina-oliani, liz-parkinson, madhusudan-deepak-patidar, max-fercondini, maximo-kausch). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.0.7. */
/* WAS wasdestav 1.0.7 (26/12/2026): = 1.0.6 com wasdestav-dados-7 (perfis fora do ar até ficarem completos: karina-oliani, max-fercondini, maximo-kausch). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.0.6. */
/* WAS wasdestav 1.0.6 (26/12/2026): = 1.0.5 com wasdestav-dados-6 (perfis fora do ar até ficarem completos: karina-oliani). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.0.5. */
/* WAS wasdestav 1.0.5 (26/12/2026): = 1.0.4 com os dados-5 (Arthur, Max, Mike e Sanner como Exploradores WAS). Gerador e guia: ferramentas/exploradores-2200-2026-12-26/. Desfazer: 1.0.4. */
/* WAS wasdestav 1.0.4 (26/12/2026): = 1.0.3 com os dados-4 (Exploradores WAS com o rótulo certo). Gerador e guia: ferramentas/sobras-2026-12-26/. Desfazer: 1.0.3. */
/* WAS wasdestav 1.0.3 (26/12/2026): = 1.0.2 com igor-bely no lugar de igor-belly (dados-3), em Cidade do Cabo, Passagem de Drake e Passagem Noroeste. Desfazer: 1.0.2. */
/* WAS wasdestav 1.0.2 (23/12/2026: descricao do Alberto, dados-2) = 1.0.1 (21/12/2026, chat 70): = 1.0.0 (CDN do Webflow) com os dados no Worker: v1/destinos/wasdestav-dados-1.json (13 KB, só os 21 aventureiros usados aqui; antes baixava o wassugestoes01.json inteiro, 212 KB, do CDN em toda visita a um destino). Desfazer: script de página wasdestav 1.0.0 no modelo Destinos. */
/* WAS 07/12/2026 · wasdestav 1.0.0 · item 6 (aprovado pelo Alberto 07/12): aventureiros da WAS no bloco
   "Exploradores que passaram por aqui" dos guias de destino, completando até 4 cards (Grandes exploradores do CMS vêm antes).
   Só pares conferidos (o aventureiro esteve lá): /mnt/project-files/aventureiros-nos-destinos/pares-aventureiros-destinos.json.
   Cards (retrato, nome, frase, crédito em 4 idiomas) vêm do wassugestoes01.json (item 161, dados P). */
(function(){
  var MAX=4,M={"aconcagua":["waldemar-niclevicz","al-andrich"],"alaska":["marco-brotto","roy-rudnick-e-michelle-weiss"],"antarctic-peninsula":["beto-pandiani"],"cape-horn":["beto-pandiani"],"cape-town":["beto-pandiani","igor-bely"],"cappadocia-hot-air-balloons":["arthur-simoes","danilo-espana-e-luah-galvao"],"chapada-diamantina-national-park":["al-andrich","alexandre-socci","sanner-moraes"],"chapada-dos-veadeiros-national-park":["sanner-moraes"],"drake-passage":["beto-pandiani","igor-bely"],"etosha-national-park":["marcio-lisa"],"fernando-de-noronha-marine-national-park":["cristian-dimitrius"],"galapagos-national-park":["cristian-dimitrius","marcio-lisa"],"iguazu-national-park":["waldemar-niclevicz"],"itatiaia-national-park":["waldemar-niclevicz"],"jalapao-state-park":["al-andrich"],"kilauea":["alexandre-socci"],"kilimanjaro-national-park":["mike-oshea"],"moremi-game-reserve":["marcio-lisa","cristian-dimitrius"],"mount-everest":["waldemar-niclevicz"],"northeast-greenland-national-park":["mike-oshea"],"northwest-passage":["beto-pandiani","igor-bely","al-andrich","alexandre-socci"],"pantanal-matogrossense-national-park":["valter-patrial","al-andrich","cristian-dimitrius","alexandre-socci","marcio-lisa","arthur-simoes"],"raja-ampat":["marcio-lisa"],"sagarmatha-national-park":["waldemar-niclevicz","mike-oshea"],"salvador":["arthur-simoes"],"santorini-volcano":["al-andrich"],"serengeti-national-park":["marcio-lisa"],"torres-del-paine-national-park":["valter-patrial","arthur-simoes"],"ushuaia":["beto-pandiani"],"vinson-massif":["waldemar-niclevicz"],"yemen":["arthur-simoes"]};
  var DATA='https://was-mapa-dados.albertoandrich.workers.dev/v1/destinos/wasdestav-dados-8.json',CDN='https://cdn.prod.website-files.com/';
  var m=location.pathname.match(/^\/(?:(en|es|fr)\/)?destinations\/([^\/?#]+)/);if(!m||!M[m[2]])return;
  var LG=m[1]||'pt',PF=m[1]?'/'+m[1]:'',K={pt:0,en:1,es:2,fr:3}[LG],MORE=['Ler a história','Read the story','Leer la historia','Lire l’histoire'][K],RET=['Retrato de ','Portrait of ','Retrato de ','Portrait de '][K];
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function go(D){
    var sec=document.getElementById('exploradores-que-passaram-por-aqui');if(!sec)return;
    var g=sec.querySelector('.dw-cards');
    if(!g){var l=sec.querySelector('.w-dyn-list');if(!l)return;var e=l.querySelector('.w-dyn-empty');if(e)e.parentNode.removeChild(e);g=el('div','dw-cards ge-4col w-dyn-items');g.setAttribute('role','list');l.appendChild(g)}
    var tem=g.querySelectorAll('.dw-card').length,n=MAX-tem;if(n<=0)return;
    M[m[2]].filter(function(k){return D.P[k]}).slice(0,n).forEach(function(k){
      var p=D.P[k],t=p[3][K]||p[3][0],cr=p[4]?(p[4][K]||p[4][0]):'';
      var d=el('div','dw-card was-dav');d.setAttribute('role','listitem');var a=el('a','dw-card-link w-inline-block');a.href=PF+'/aventureiros-e-exploradores/'+k;
      var i=el('img','dw-card-img ge-quadrada');i.src=CDN+p[2];i.loading='lazy';i.alt=RET+t[1];a.appendChild(i);
      if(cr)a.appendChild(el('p','ds-card-cred dw-card-cred',cr));
      a.appendChild(el('div','dw-kicker',t[0]));a.appendChild(el('h3','dw-card-h',t[1]));a.appendChild(el('p','dw-card-p',t[2]));
      var mo=el('div','dw-card-more');mo.appendChild(el('div','',MORE));a.appendChild(mo);d.appendChild(a);g.appendChild(d)});
    var st=el('style');st.textContent='#exploradores-que-passaram-por-aqui .was-dav .dw-card-img{object-fit:contain!important;object-position:50% 50%!important;background:#0b1016}#exploradores-que-passaram-por-aqui .dw-card-cred{color:#9aa3ad;font-family:Lato,sans-serif;font-size:12px;line-height:1.4;margin:8px 0 0;overflow-wrap:anywhere}#exploradores-que-passaram-por-aqui .was-dav .dw-kicker{margin-top:10px}';
    sec.appendChild(st);
  }
  function start(){fetch(DATA).then(function(r){return r.json()}).then(go).catch(function(){})}
  if(document.readyState!='loading')start();else document.addEventListener('DOMContentLoaded',start);
})();
