/* 1.0.1 (16/12/2026): ignora texto escondido só para leitores de tela (1x1 px ou clip rect 0 / clip-path inset 50%) e espera 1,5 s depois de trocar o tema (a transição dava falso positivo em links e botões). Base 1.0.0.
   WAS — verificação de contraste nos dois temas (rodar no navegador, na página publicada no espelho).
   Uso: cole o conteúdo, ou carregue o arquivo, e chame await wasVerificarTemas() — devolve {claro:[...], escuro:[...]}
   Cada item: [texto, cor, fundo, razão]. Mínimo exigido: 4,5 (texto comum) e 3,0 (texto grande, >= 18,66 px negrito ou 24 px).
   Fundo com imagem (background-image ou <img> atrás) não é medido: aparece como "imagem" para conferência a olho. */
window.wasVerificarTemas = async function(raiz){
  raiz = raiz || document.body;
  function rgb(s){var m=(s||'').match(/[\d.]+/g);if(!m)return null;return {r:+m[0],g:+m[1],b:+m[2],a:m[3]===undefined?1:+m[3]};}
  function lum(c){function f(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4);}return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b);}
  function razao(a,b){var x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);}
  function fundo(el){var e=el;while(e&&e.nodeType===1){var cs=getComputedStyle(e);if(cs.backgroundImage&&cs.backgroundImage!=='none'&&!/gradient/.test(cs.backgroundImage))return 'imagem';var c=rgb(cs.backgroundColor);if(c&&c.a>.5)return c;e=e.parentElement;}var h=rgb(getComputedStyle(document.documentElement).backgroundColor);return h&&h.a>.5?h:{r:255,g:255,b:255,a:1};}
  function medir(){var out=[];var w=document.createTreeWalker(raiz,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.nodeValue.trim().length>1?1:3;}});var vistos=new Set(),n;
    while((n=w.nextNode())){var el=n.parentElement;if(!el||vistos.has(el))continue;vistos.add(el);var r=el.getBoundingClientRect();if(!r.width||!r.height||(r.width<=1&&r.height<=1))continue;var cs=getComputedStyle(el);if(cs.visibility==='hidden'||+cs.opacity===0)continue;if(/rect\(0(px)?,? ?0(px)?,? ?0(px)?,? ?0(px)?\)/.test(cs.clip)||/inset\(50%/.test(cs.clipPath))continue;
      var svg=el.closest('svg');var c=rgb(svg?cs.fill:cs.color);if(!c||c.a<.3)continue;var f=fundo(svg?svg:el);var t=n.nodeValue.trim().slice(0,50);
      if(f==='imagem'){continue;}var q=razao(c,f),fs=parseFloat(cs.fontSize),grande=fs>=24||(fs>=18.66&&+cs.fontWeight>=700),min=grande?3:4.5;
      if(q<min)out.push([t,'rgb('+c.r+','+c.g+','+c.b+')','rgb('+f.r+','+f.g+','+f.b+')',Math.round(q*100)/100]);}
    return out;}
  var h=document.documentElement,orig=h.getAttribute('data-tema'),res={};
  for (const t of ['claro','escuro']){h.setAttribute('data-tema',t);await new Promise(r=>setTimeout(r,1500));res[t]=medir();}
  if(orig===null)h.removeAttribute('data-tema');else h.setAttribute('data-tema',orig);
  return res;
};
