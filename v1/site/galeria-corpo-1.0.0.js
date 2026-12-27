/* WAS galeria-corpo 1.0.0 (27/12/2026): galerias com as fotos no próprio texto (campo descricao-rte), servidas pelo Worker, sem campo de imagem do CMS. Primeira: /galerias/leonardo-papini.
   A caixa "Créditos e licenças" (ajustes) escreve "as imagens pertencem à WAS" quando a galeria não tem autor ligado no CMS. Aqui o aviso certo, que vem no atributo data-direitos do bloco .lpg, entra no lugar.
   O visor em tela cheia é o emb-galeria-1.0.2.js. Nunca editar: fazer versão nova. Desfazer: tirar a linha deste script do fim do campo descricao-rte. */
(function(){
var g=document.querySelector('.lpg[data-direitos]');if(!g||window.__wasGalCorpo)return;window.__wasGalCorpo=1;var t=g.getAttribute('data-direitos'),n=0;
function faz(){var p=document.querySelector('.was-cred>p:not(.was-cred-f)');if(!p)return false;if(p.textContent!==t)p.textContent=t;return true}
var iv=setInterval(function(){if(faz()||++n>80)clearInterval(iv)},150);
})();
