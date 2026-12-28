/* WAS wascontinue 1.1.10 (28/12/2026): = 1.1.9, com os dados em wassugestoes09 (perfis fora do ar até ficarem completos: alcides-falanghe-e-tatiana-zanardi, allan-piccinin, alvanir-jornada-oliveira, carolina-schrappe, fernando-barros, gustavo-ziller, liz-parkinson, madhusudan-deepak-patidar). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.1.9. */
/* WAS wascontinue 1.1.9 (26/12/2026): = 1.1.8, com os dados em wassugestoes08 (perfis fora do ar até ficarem completos: max-fercondini, maximo-kausch). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.1.8. */
/* WAS wascontinue 1.1.8 (26/12/2026): = 1.1.7, com os dados em wassugestoes07 (perfis fora do ar até ficarem completos: karina-oliani). Gerador e guia: ferramentas/perfis-lancamento-2026-12-26/ESCONDER.md. Desfazer: 1.1.7. */
/* WAS wascontinue 1.1.7 (26/12/2026): = 1.1.6, com os dados em wassugestoes06 (mais 7 Exploradores WAS: Arthur, Celso, Marcos, Max, Mike, Sanner e Silvio). Gerador e guia: ferramentas/exploradores-2200-2026-12-26/. Desfazer: 1.1.6. */
/* WAS wascontinue 1.1.6 (26/12/2026): = 1.1.5, com os dados em wassugestoes05 (os 11 Exploradores WAS deixam de aparecer como "Aventureiro da WAS"; 9 cartões de Grandes exploradores que estavam em português em inglês e espanhol foram traduzidos; Rota Polar é viagem, não travessia). Gerador e guia: ferramentas/sobras-2026-12-26/. Desfazer: 1.1.5. */
/* WAS wascontinue 1.1.5 (26/12/2026): = 1.1.4, com os dados em wassugestoes04 (igor-belly vira igor-bely: a faixa volta no perfil do Igor e os cartoes vao direto ao endereco certo; nome "Igor Bely" na Rota Polar). Desfazer: 1.1.4. */
/* WAS wascontinue 1.1.4 (26/12/2026): = 1.1.3 + cartao de aventureiro sem frase recebe o resumo do perfil, na lingua da pagina. Desfazer: 1.1.3. */
/* WAS wascontinue 1.1.3 (24/12/2026): = 1.1.2, com os dados em wassugestoes03 (descricao de Socotra sem convite a ir). Desfazer: 1.1.2. */
/* WAS wascontinue 1.1.2 (23/12/2026: descricao do Alberto, wassugestoes02) = 1.1.1 (21/12/2026, chat 70): = 1.1.0 (CDN do Webflow) com os dados no Worker (v1/sugestoes/wassugestoes01.json, mesma informação; antes baixava 212 KB do CDN do Webflow em cada visita). Desfazer: script de página wascontinue 1.1.0. */
/* WAS 07/12/2026 · wascontinue 1.1.0 · bloco "Continue a aventura" no fim dos perfis (Grandes exploradores e Aventureiros da WAS).
   1) Reportagens que citam o explorador (dados R, iguais à 1.0.1).
   2) Item 161 (aprovado pelo Alberto 07/12): sugestões FIXAS de 4 exploradores/aventureiros (dados S, gerados por
      /mnt/project-files/sugestoes-exploradores/gerar.py). Perfil de homem/casal: 1 bloco de 4 ligado ao trabalho (normalmente 3 H + 1 M).
      Perfil de mulher: 2 blocos (trabalho, só homens) + (só mulheres). Retrato com crédito embaixo (dados P[5]).
   P[slug] = [tipo e|a, gênero m|f|c, imagem, [pt,en,es,fr]=[kicker,nome,frase], crédito[pt,en,es,fr]]. Gênero serve ao item 162. */
(function(){
  var DATA='https://was-mapa-dados.albertoandrich.workers.dev/v1/sugestoes/wassugestoes09.json';
  var CDN='https://cdn.prod.website-files.com/';
  var m=location.pathname.match(/^\/(?:(en|es|fr)\/)?(explorers|aventureiros-e-exploradores)\/([^\/?#]+)/);if(!m)return;
  var LG=m[1]||'pt',SL=m[3],PF=m[1]?'/'+m[1]:'',K={pt:0,en:1,es:2,fr:3}[LG];
  var T={pt:['Continue a aventura','Nas grandes reportagens','Exploradores com trabalho parecido','Leia a reportagem','Ler a história','Outras exploradoras e aventureiras','Retrato de '],
         en:['Continue the adventure','In our feature stories','Explorers with similar work','Read the story','Read the story','More women explorers and adventurers','Portrait of '],
         es:['Sigue la aventura','En los grandes reportajes','Exploradores con un trabajo parecido','Lee el reportaje','Leer la historia','Otras exploradoras y aventureras','Retrato de '],
         fr:['Poursuivez l’aventure','Dans les grands reportages','Explorateurs au parcours proche','Lire le reportage','Lire l’histoire','D’autres exploratrices et aventurières','Portrait de ']}[LG];
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function card(href,img,pos,alt,kick,h,p,more,cr,ret){
    var d=el('div','dw-card'+(ret?' was-ca-ret':'')),a=el('a','dw-card-link w-inline-block');a.href=href;
    var i=el('img','dw-card-img');i.src=img;i.loading='lazy';i.alt=alt||'';if(pos)i.style.objectPosition=pos;a.appendChild(i);
    if(cr)a.appendChild(el('p','ds-card-cred dw-card-cred',cr));
    if(kick)a.appendChild(el('div','dw-kicker',kick));a.appendChild(el('h3','dw-card-h',h));if(p)a.appendChild(el('p','dw-card-p',p));
    a.appendChild(el('div','dw-card-more',more));d.appendChild(a);return d}
  function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
  function bloco(D,w,tit,lista,cls){var ok=lista.filter(function(k){return D.P[k]});if(!ok.length)return;
    w.appendChild(el('h3','was-ca-sub',tit));var g=el('div','dw-cards '+cls);
    ok.forEach(function(k){var e=D.P[k],t=e[3][K]||e[3][0],cr=e[4]?(e[4][K]||e[4][0]):'';
      var href=PF+(e[0]=='a'?'/aventureiros-e-exploradores/':'/explorers/')+k;
      g.appendChild(card(href,CDN+e[2],'',T[6]+t[1],t[0],t[1],t[2],T[4],cr,e[0]=='a'));if(e[0]=='a'&&!t[2])g.lastChild.setAttribute('data-sem-frase',k)});w.appendChild(g)}
  /* 1.1.4: aventureiro sem frase nos dados recebe o resumo do proprio perfil (a mesma fonte de "Outros exploradores") */
  function frases(sec){var v=sec.querySelectorAll('[data-sem-frase]');if(!v.length)return;
    fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/cms/aventureiros-frases-1.json?l='+LG).then(function(r){return r.json()}).then(function(j){var F=j.f||{};
      [].forEach.call(v,function(d){var t=F[d.getAttribute('data-sem-frase')],h=d.querySelector('.dw-card-h');if(t&&h&&!d.querySelector('.dw-card-p'))h.parentNode.insertBefore(el('p','dw-card-p',t),h.nextSibling)})}).catch(function(){})}
  function go(D){
    var reps=shuffle(D.R.filter(function(r){return r.x.indexOf(SL)>=0})).slice(0,4);
    var me=D.P[SL],S=D.S[SL]||[];
    if(!reps.length&&!S.length)return;
    var sec=el('div','dw-section');sec.id='continue-a-aventura';var ww=el('div','dw-wrap');sec.appendChild(ww);
    ww.appendChild(el('h2','dw-h2',T[0]));var w=el('div','was-ca-in');ww.appendChild(w);
    if(reps.length){w.appendChild(el('h3','was-ca-sub',T[1]));var g=el('div','dw-cards was-ca-rep');
      reps.forEach(function(r){var t=r.t[LG]||r.t.pt;g.appendChild(card(PF+'/mundo-was/'+r.s,CDN+'5c8fb586e1e6032286bcf1ef/'+r.i,r.p,t[0],'',t[0],t[1],T[3]))});w.appendChild(g)}
    if(S[0])bloco(D,w,T[2],S[0],'was-ca-ex');
    if(S[1])bloco(D,w,T[5],S[1],'was-ca-ex was-ca-mu');
    var st=el('style');st.textContent='#continue-a-aventura{background:#141b24}#continue-a-aventura .was-ca-sub{font-family:Lato,sans-serif;font-size:14px;letter-spacing:.08em;text-transform:uppercase;color:#aeb8c3;margin:28px 0 14px;font-weight:700}#continue-a-aventura .was-ca-in{max-width:820px;margin:0 auto}#continue-a-aventura .dw-cards{display:grid;gap:24px;grid-template-columns:repeat(2,minmax(0,1fr))}#continue-a-aventura .dw-card-link{display:flex;flex-direction:column;height:100%}#continue-a-aventura .dw-card-img{aspect-ratio:3/2;object-fit:cover;width:calc(100% + 52px);max-width:none;height:auto}#continue-a-aventura .dw-card-more{margin-top:auto}#continue-a-aventura .was-ca-ret .dw-card-img{object-fit:contain!important;object-position:50% 50%!important;background:#0b1016}#continue-a-aventura .dw-card-cred{color:#9aa3ad;font-family:Lato,sans-serif;font-size:12px;line-height:1.4;margin:8px 0 0;overflow-wrap:anywhere}#continue-a-aventura .dw-card-cred+.dw-kicker,#continue-a-aventura .dw-card-cred+.dw-card-h{margin-top:10px}@media (max-width:600px){#continue-a-aventura .dw-cards{grid-template-columns:1fr}}';
    sec.appendChild(st);frases(sec);
    var ref=document.getElementById('para-ler')||document.getElementById('lugares-por-onde-passou');
    if(m[2]=='aventureiros-e-exploradores'){var o=document.querySelector('.cpg-explorers-outros-title');ref=null;
      if(o){var x=o;while(x.parentNode&&x.parentNode!==document.body&&!x.parentNode.contains(document.getElementById('av2')))x=x.parentNode;
        if(x.parentNode&&x.parentNode!==document.body){x.parentNode.insertBefore(sec,x);return}}}
    if(ref&&ref.parentNode)ref.parentNode.insertBefore(sec,ref.nextSibling);else{var f=document.querySelector('.footer-masterdiv');if(f)f.parentNode.insertBefore(sec,f)}
  }
  function start(){fetch(DATA).then(function(r){return r.json()}).then(go).catch(function(){})}
  if(document.readyState!='loading')start();else document.addEventListener('DOMContentLoaded',start);
})();
