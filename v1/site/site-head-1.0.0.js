/* WAS site-head (scripts) 1.0.0 (21/12/2026, chat 70): código que ficava escrito no head do site (Site settings > Custom code), agora num arquivo do Worker para cada página ficar mais leve (tráfego do Webflow). Conteúdo igual, na mesma ordem. Versões novas: nunca editar este arquivo; fazer 1.0.1. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/site-head-antes.html.
 * Histórico (comentários que estavam no código):
 * 20/12 19h50 Tema 1.1.35 = 1.1.34 + ponte também para as 69 páginas da leva 3 (/world e /content em inglês). Desfazer: voltar para tema-1.1.34.js.
 * 20/12 15h40 Tema 1.1.34 = 1.1.33 + ponte também para as 18 páginas renomeadas de About, Content, Contact e Membership. Desfazer: voltar a tema-1.1.33.js
 * 20/12 12h05 Tema 1.1.33 = 1.1.32 + ponte dos endereços em inglês (pastas world/content/about/contact/membership). Desfazer: voltar a tema-1.1.32.js
 * 19/12 21h44 Tema 1.1.32 = 1.1.31 + camada de fundo no tema claro ao trocar o tema (busca ficava preta). Desfazer: voltar a tema-1.1.31.js
 * 19/12 20h55 Tema 1.1.31 = 1.1.30 + pagina 404 legivel no tema claro (titulo e aviso #1a1d21, link #a3180f) + fundo relido depois de trocar o tema (desfazer: voltar para tema-1.1.30.js)
 * 19/12 17h58 Tema 1.1.30 = 1.1.29 + semaforo no Quando ir dos Destinos (verde melhor, amarelo possivel, laranja pior, vermelho so impedimento; sinais ✓ ! − ✕) (desfazer: voltar para tema-1.1.29.js)
 * 17/12 19h05 Tema 1.1.29 = 1.1.28 + abas nao selecionadas do Radar e dos Destinos com a mesma cor no claro (desfazer: voltar para tema-1.1.28.js)
 * 15/12 Tema 1.1.28: igual a 1.1.27 + botao com 3 modos (claro: sol branco; escuro: lua azul-noite; auto: sol/lua + AUTO, segue o sistema). Primeira visita no automatico. Desfazer: trocar 1.1.28 por 1.1.27 na linha abaixo e publicar so o espelho
 * 13/12 WAS menu: "Territórios de Aventura" em Destinos e mapas > Explore, nos 4 idiomas (o menu v3.24 continua no footer; este bloco so acrescenta o link). Desfazer: apagar daqui ate "fim menu territorios". Backup: backup-webflow/menu-territorios-2026-12-13
 * fim menu territorios
 * 13/12 WAS menu: "Heróis Invisíveis" em Gente > Grandes exploradores, nos 4 idiomas (o menu v3.25 continua no footer; este bloco so acrescenta o link). Desfazer: apagar daqui ate "fim menu herois". Backup: backup-webflow/herois-invisiveis-2026-12-13/site-head-antes-menu-herois.html
 * fim menu herois
 * WAS foco das fotos v1 (26/11/2026): enquadramento revisado por assistente de design. Para desfazer, apagar daqui ate "fim foco das fotos". Lista completa em /mnt/project-files/enquadramento-fotos/
 * fim foco das fotos
 * WAS menu: Mapa da aventura so com o icone (27/11/2026, pedido do Alberto). Ao passar o mouse (ou focar com o teclado) abre uma gavetinha por cima do item seguinte com o nome. O nome continua no aria-label e no title. Para desfazer, apagar daqui ate "fim mapa so icone". Detalhes em /mnt/project-files/backup-webflow/menu-mapa-icone-2026-11-27/LEIA.md
 * fim mapa so icone
 * WAS foco das fotos v2 (item 50, 05/12/2026): cabeca e olhos inteiros nas 22 fotos B da auditoria (relatorio https://claude.ai/artifact/CTywyBtVkBobNnvysyH4vS). Sobrepoe a v1 acima. Para desfazer, apagar daqui ate "fim foco v2". Registro backup-webflow/item50-fotos-2026-12-05/LEIA.md
 * fim foco v2
 * WAS fotos leves 1.0.2 (08/12/2026; 1.0.2 = nao mexe em imagens com versao por idioma, nome terminado em -pt/-en/-es/-fr, ex. infograficos das reportagens; 1.0.1 = + Galerias e pagina do Radar, trafego do Webflow; pedido do Alberto): em perfis, destinos, reportagens, Perrengues, Descobertas e Radar, as fotos "lazy" sem srcset viram copia WebP 960/1600 px servida pela Cloudflare (repo was-mapa-dados v1/leves). Se a copia faltar, tenta o outro tamanho e depois volta sozinha ao original. Desfazer: apagar daqui ate "fim fotos leves". Registro backup-webflow/trafego-fotos-paginas-2026-12-07/LEIA.md
 * fim fotos leves
 */
try{
(function(){var m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',PF=m?'/'+m[1]:'',N={pt:'Territórios de Aventura',en:'Adventure Territories',es:'Territorios de Aventura',fr:'Territoires d’aventure'}[L],H=PF+'/mundo-was/territorios-de-aventura',here=location.pathname.replace(/\/$/,'');
function lk(){var a=document.createElement('a');a.setAttribute('data-terr-av','1');a.setAttribute('href',H);if(here===H)a.setAttribute('aria-current','page');var s=document.createElement('span');s.textContent=N;a.appendChild(s);return a}
function go(){var r=document.querySelector('.wn');if(!r)return false;if(r.querySelector('[data-terr-av]'))return true;
var a=r.querySelector('#wn-p-terr .wn-col li a[href$="/mundo-was/mapa-da-aventura"]');
if(a){var li=document.createElement('li');li.appendChild(lk());a.parentNode.parentNode.insertBefore(li,a.parentNode.nextSibling)}
var acc=r.querySelector('.wn-acs .wn-acc'),p=acc&&acc.querySelector('p');if(p)p.parentNode.insertBefore(lk(),p.nextSibling);
return true}
function start(){if(go())return;var o=new MutationObserver(function(){if(go())o.disconnect()});o.observe(document.documentElement,{childList:true,subtree:true});setTimeout(function(){o.disconnect()},10000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start()})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
(function(){var m=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=m?m[1]:'pt',PF=m?'/'+m[1]:'',N={pt:'Heróis Invisíveis',en:'Invisible Heroes',es:'Héroes Invisibles',fr:'Héros invisibles'}[L],NV={pt:'novo',en:'new',es:'nuevo',fr:'nouveau'}[L],H=PF+'/mundo-was/herois-invisiveis',here=location.pathname.replace(/\/$/,'');
function lk(){var a=document.createElement('a');a.setAttribute('data-herois','1');a.setAttribute('href',H);if(here===H)a.setAttribute('aria-current','page');var s=document.createElement('span');s.textContent=N;a.appendChild(s);var b=document.createElement('span');b.className='wn-new';b.textContent=NV;a.appendChild(b);return a}
function go(){var r=document.querySelector('.wn');if(!r)return false;if(r.querySelector('[data-herois]'))return true;
var ul=r.querySelector('#wn-p-expl .wn-col ul');if(ul){var li=document.createElement('li');li.appendChild(lk());ul.appendChild(li)}
var ac=[].slice.call(r.querySelectorAll('.wn-acs .wn-ac')).filter(function(x){return x.querySelector('a[href*="grandes-exploradores"]')})[0];
if(ac){var v=[].slice.call(ac.querySelectorAll('.wn-acc a')).filter(function(a){return /grandes-exploradores$/.test(a.getAttribute('href')||'')})[0];if(v)v.parentNode.insertBefore(lk(),v)}
return true}
function start(){if(go())return;var o=new MutationObserver(function(){if(go())o.disconnect()});o.observe(document.documentElement,{childList:true,subtree:true});setTimeout(function(){o.disconnect()},10000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start()})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
  // Wait for the Webflow components to initialize
  document.addEventListener('DOMContentLoaded', function() {
    // Wait a bit to ensure Webflow's scripts have run
    setTimeout(function() {
      var sliders = document.querySelectorAll('.cpg-explorers-slider');
      sliders.forEach(function(slider) {
        var lastSlide = slider.querySelector('.cpg-explorers-slide:last-of-type');
        if (lastSlide) {
          lastSlide.style.display = 'none';
        }
      });
    }, 500); // waiting 500ms; you can adjust this as needed
  });
}catch(e){if(window.console)console.error("WAS site",e)}
try{
(function(){var F={"5c9d5d6eb44d147f97b27552":"42% 6%","5c9d5f275b1cab837e9d685b":"48% 16%","5c9f9583b9de9cf8b8b13232":"50% 10%","5c9f9e1c4ccfeb5a56bce233":"50% 15%","5cb4900729b25d847afe5282":"32% 18%","5cb7bb8c5426f2486daced17":"48% 8%","5ce0b4aa7e30fb1ac71bd4fc":"32% 20%","5ce1c6c3d0cadbd9712ea964":"20% 26%","5ce2d4fe0b5f0b0e1a28e528":"0% 34%","5cef715b323d3ac26f7799f8":"0% 30%","5cf3d726ee1b52cb9099891a":"50% 16%","5cfda91aba6e265287e857d9":"60% 44%","5cfdaacb71000af4155382cf":"86% 28%","5cfdeadf69080768f2275fa5":"30% 2%","5d065b45851892f519fd4c0c":"34% 26%","5d0702da85f49b1bfba8c1ee":"26% 8%","5d0a0e2a9c7900a8ecdb74b6":"96% 50%","5d0c5b7fe8ded0a4eb6d088e":"0% 34%","5d0c61480dc5c6ed8d24032a":"80% 34%","5d0c65580157184dacf6c7e2":"28% 44%","5d0c69e20dc5c619fa241a07":"50% 20%","5d0d29aed5108c8d91a22c24":"74% 34%","5d0d2da2aa22f342bda673cf":"0% 34%","5d0d2e16aa22f36dbea67549":"20% 34%","5d0d2f3cf829e12d785649cf":"26% 92%","5d0d2fb4945f9b8d7e90f842":"34% 32%","5d0d37d31f96f18f98b6e944":"0% 34%","5d0d43fb1f96f1fde0b7524d":"34% 20%","5d4f3973326ec1382044c1d8":"78% 38%","5d4f3982326ec185db44c1dc":"18% 50%","5d4f39928620ae1fdc432100":"14% 34%","5d4f39a1ee94c3541e02f02a":"40% 50%","5d4f3c81326ec13bef44c914":"0% 34%","5d4f3e08ee94c3f6ef02fdba":"86% 34%","5d4f3e45326ec1310b44ce01":"100% 50%","5d4f3e588620ae24dc432c29":"15% 50%","5d4f3ff6326ec1a9c444d4dd":"100% 18%","5d4f40208ab9f5dd110a439e":"0% 34%","5d4f4029a53fc702d5a96043":"68% 34%","5d4f43c58620ae0750433426":"18% 50%","5ed31ebd3643bc30a7d0c814":"26% 26%","5f40786e793e6a209fcda5b1":"26% 28%"};
function run(){var els=document.querySelectorAll('body *');for(var i=0;i<els.length;i++){var b=getComputedStyle(els[i]).backgroundImage;if(!b||b==='none'||b.indexOf('url(')<0)continue;for(var k in F){if(b.indexOf(k)>-1){els[i].style.backgroundPosition=F[k];break;}}}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();window.addEventListener('load',run);})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
/* WAS fotos sem filete 29/11/2026: troca no corpo dos perfis as fotos com filete pelas recortadas. Desfazer: apagar este script. */
(function(){var B="https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/",S={"6b09963ee638428c4c885cb9":"6b0c6b6e6245e4c633779f36_william-beebe","6b09963c6a9f926efd369685":"6b0c6b9d6237a729ad4a6af2_alexander-von-frantzius","6b09963dd6a6128e58fd182f":"6b0c6b9dd9551283e4378f17_juan-vazquez-de-coronado","6b08c0da135c4b20a931edf0":"6b0c6b9d77d6d4459f519174_jules-dumont-durville","6b08b4744c4662bd5518c72c":"6b0c6b9d905b8748909775bb_johannes-rebmann","6b087e672788e174a5ad0500":"6b0c6b9dd9551283e4378f38_peter-freuchen","6b0768b4b74605dfcfe84ff9":"6b0c6b9dd276a2e89a28bb56_junko-tabei","6b07886824dcb7cb00fc0080":"6b0c6b9e01bb4a25ba91eb15_wilfred-thesiger","6b07400f3de981040a80a180":"6b0c6b9eac6dd2f88e456cf2_robert-peary","6b07718fa99327ecb4bbf706":"6b0c6b9eb5e18eae10006692_richard-byrd","6b080dd65b43c707d2fc86bb":"6b0c6b9dd276a2e89a28bb38_fernao-mendes-pinto","6b0829fa95a64f25142a5f01":"6b0c6b9e905b87489097762b_stephen-bishop"};
function run(){var im=document.querySelectorAll("img");for(var i=0;i<im.length;i++){var s=im[i].getAttribute("src")||"";for(var k in S){if(s.indexOf(k)>-1&&s.indexOf("-sem-filete")<0){im[i].removeAttribute("srcset");im[i].removeAttribute("sizes");im[i].src=B+S[k]+"-sem-filete.jpg";break;}}}}
var t;function go(){clearTimeout(t);t=setTimeout(run,60);}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",run);else run();window.addEventListener("load",run);if(window.MutationObserver)new MutationObserver(go).observe(document.documentElement,{childList:true,subtree:true});})();
}catch(e){if(window.console)console.error("WAS site",e)}
try{
(function(){if(!/^\/(?:(?:en|es|fr)\/)?(?:(?:explorers|destinations|mundo-was|aventureiros-e-exploradores|mishaps|accidental-discoveries|radar|galerias)\/|radar\/?$)/.test(location.pathname)||!window.MutationObserver)return;
var W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/',RX=/^https:\/\/cdn\.prod\.website-files\.com\/[^?#]+\.(?:jpe?g|png|webp)$/i,BIG=/gal|dw-img|dw-fig|hero|abertura|capa/i;
function key(u){var b;try{b=decodeURIComponent(u.split('/').pop())}catch(e){return null}return b.replace(/\.[A-Za-z0-9]+$/,'').replace(/[^A-Za-z0-9_-]/g,'_')}
function fix(im){if(im.getAttribute('loading')!=='lazy'||im.hasAttribute('srcset'))return;var s=im.getAttribute('src')||'';if(!RX.test(s)||/-p-\d+\./.test(s)||im.getAttribute('data-leve')===s)return;var k=key(s);if(!k||/-(?:pt|en|es|fr)$/.test(k))return;
var a=BIG.test(im.className+' '+(im.parentNode&&im.parentNode.className||''))?[1600,960]:[960,1600],i=0;
im.onerror=function(){i++;if(i<2){im.setAttribute('data-leve',W+k+'-'+a[i]+'.webp');im.src=W+k+'-'+a[i]+'.webp'}else{im.onerror=null;im.setAttribute('data-leve',s);im.src=s}};
im.setAttribute('data-orig',s);im.setAttribute('data-leve',W+k+'-'+a[0]+'.webp');im.src=W+k+'-'+a[0]+'.webp'}
function scan(n){if(n.nodeType!==1)return;if(n.tagName==='IMG')fix(n);else if(n.getElementsByTagName){var l=n.getElementsByTagName('img');for(var j=0;j<l.length;j++)fix(l[j])}}
new MutationObserver(function(ms){for(var x=0;x<ms.length;x++){var m=ms[x];if(m.type==='attributes')fix(m.target);else for(var y=0;y<m.addedNodes.length;y++)scan(m.addedNodes[y])}}).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['src']});
})();
}catch(e){if(window.console)console.error("WAS site",e)}
