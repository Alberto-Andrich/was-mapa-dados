/* uma-foto/entrada 1.1.8 (27/12/2026) = 1.1.7 + As Aparências Enganam (12 histórias) e crédito "arquivo pessoal de Arthur Simões". Gerador e guia: ferramentas/arthur-iemen-2026-12-27/. Desfazer: 1.1.7. */
/* uma-foto/entrada 1.1.7 (26/12/2026) = 1.1.6 + abertura "Fotografias de exploradores e aventureiros", nas 4 línguas. Gerador e guia: ferramentas/respostas-2159-2026-12-26/. Desfazer: 1.1.6. */
/* uma-foto/entrada 1.1.6 (26/12/2026) = 1.1.5 + aviso de segurança no cartão "Nos Trilhos da Vida", nas 4 línguas. Gerador e guia: ferramentas/sobras-2026-12-26/. Desfazer: 1.1.5. */
/* uma-foto/entrada 1.1.5 (26/12/2026): página de entrada "Uma foto, uma história" (/world/one-photo-one-story, 4 línguas).
   Monta cabeçalho e grade dentro de .pg-umafoto-section e só então esconde as listas antigas. Se algo falhar, a página antiga continua como estava.
   Novo na 1.1: a cada visita um destaque diferente em cima e o resto em ordem sorteada; os cartões vêm dentro deste arquivo, sem .json à parte.
   1.1.0 = 10 histórias; 1.1.1 = 11, com Caiaque vs Lava. O código é o mesmo. Desfazer: 1.0.2 (ou 1.0.3, se ela estiver no ar).
   1.1.5 = 1.1.3 + Paepalanthus (16:9) preenche o quadro (igual à 1.1.4, com 11 histórias: entra Caiaque vs Lava). Desfazer: 1.1.4.
   1.1.3 = 1.1.1 + as fotos que vinham do Webflow agora vêm da Cloudflare, em 480, 960 e 1600. SÓ usar depois de elas existirem em v1/leves. Desfazer: 1.1.1.
   Gerado por ferramentas/consertos-2026-12-26-tarde2/monta.py, a partir de ferramentas/uma-foto/sorteio/monta.py. Teste: teste_sorteio.py, na mesma pasta. Nunca editar depois de publicado: fazer versão nova. */
(function () {
  'use strict';
  var W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/';
  var m = location.pathname.match(/^\/(en|es|fr)(?:\/|$)/), LG = m ? m[1] : 'pt', PRE = m ? '/' + LG : '';
  var T = {
    pt: { h: 'Uma foto, uma história', i: 'Fotografias de exploradores e aventureiros, com a história por trás de cada uma.', c: 'Foto: ', l: 'Ler a história', v: 'Voltar ao topo', o: 'Início' },
    en: { h: 'One photo, one story', i: 'Photographs by explorers and adventurers, with the story behind each one.', c: 'Photo: ', l: 'Read the story', v: 'Back to top', o: 'Home' },
    es: { h: 'Una foto, una historia', i: 'Fotografías de exploradores y aventureros, con la historia detrás de cada una.', c: 'Foto: ', l: 'Leer la historia', v: 'Volver arriba', o: 'Inicio' },
    fr: { h: 'Une photo, une histoire', i: 'Des photographies d’explorateurs et d’aventuriers, avec l’histoire derrière chacune.', c: 'Photo\u00a0: ', l: 'Lire l’histoire', v: 'Retour en haut', o: 'Accueil' }
  }[LG];
  /* máximo de cartões por linha em cada largura, sem contar o destaque, que ocupa a primeira linha inteira */
  var FAIXAS = [{ c: 2, q: '(min-width:600px) and (max-width:991px)' }, { c: 3, q: '(min-width:992px) and (max-width:1359px)' }, { c: 4, q: '(min-width:1360px)' }];

  /* os :not(#...) só dão força às regras, para vencer o CSS do Webflow e o passo automático do tema */
  var N = 'html' + [1, 2, 3, 4, 5, 6, 7, 8, 9].map(function (n) { return ':not(#uf' + n + ')'; }).join(''), C = N + '[data-tema="claro"]';
  var F = 'Montserrat,system-ui,sans-serif', LATO = 'Lato,system-ui,sans-serif';
  var CSS = [
    N + ' .uf-sec{display:block!important;height:auto!important;padding-left:0!important;padding-right:0!important;background:#000!important}',
    C + ' .uf-sec{background:#f7f5f0!important}',
    N + ' .uf-velho{display:none!important}',
    N + ' .uf{--uf-tx:#fff;--uf-sc:#c9d1d9;--uf-mu:#aeb8c3;--uf-card:#11161d;--uf-ln:#2f3844;--uf-lk:#ffb4ab;--uf-faixa:#11161d;--uf-foto:#1c2330;display:block;width:100%;box-sizing:border-box;text-align:left;color:var(--uf-tx);font:400 17px/1.5 ' + LATO + '}',
    C + ' .uf{--uf-tx:#1a1d21;--uf-sc:#4a5361;--uf-mu:#5f6873;--uf-card:#fff;--uf-ln:#d9d4ca;--uf-lk:#a3180f;--uf-faixa:#efece5;--uf-foto:#d9d4ca;color:var(--uf-tx)}',
    N + ' .uf *{box-sizing:border-box}',
    N + ' .uf-cab{background:var(--uf-faixa);border-bottom:1px solid var(--uf-ln)}',
    N + ' .uf-lim{max-width:1504px;margin:0 auto;padding:0 16px}',
    N + ' .uf-tit{display:flex;align-items:stretch;gap:16px;padding-top:92px;padding-bottom:24px}',
    N + ' .uf-ic{flex:none;width:6px;background:#b90000}',
    N + ' .uf-ic img{display:none}',
    N + ' .uf-h1{margin:0;padding:0;color:var(--uf-tx);font:700 28px/1.2 ' + F + ';letter-spacing:0;text-transform:none}',
    N + ' .uf-intro{margin:8px 0 0;padding:0;max-width:62ch;color:var(--uf-sc);font:400 17px/1.5 ' + LATO + '}',
    N + ' .uf-grade{list-style:none;padding-top:24px;padding-bottom:32px;display:grid;grid-template-columns:minmax(0,1fr);gap:24px}',
    N + ' .uf-c{position:relative;display:flex;flex-direction:column;min-width:0;margin:0;padding:0;background:var(--uf-card);border:1px solid var(--uf-ln);border-radius:6px;overflow:hidden}',
    N + ' .uf-c::before{content:none}',
    N + ' .uf-f{position:relative;flex:none;width:100%;aspect-ratio:3/2;background:var(--uf-foto);overflow:hidden}',
    N + ' .uf-f img{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;margin:0;object-fit:cover}',
    N + ' .uf-f img.uf-inteira{object-fit:contain;background:#000}',
    N + ' .uf-b{display:flex;flex-direction:column;flex:1;min-width:0;padding:16px}',
    N + ' .uf-h2{margin:0;padding:0;color:var(--uf-tx);font:700 20px/1.25 ' + F + ';letter-spacing:0;text-transform:none;overflow-wrap:break-word}',
    N + ' .uf-h2 a{color:inherit;text-decoration:none}',
    N + ' .uf-h2 a:focus{outline:none}',
    N + ' .uf-h2 a::after{content:"";position:absolute;inset:0;z-index:1}',
    N + ' .uf-cr{margin:4px 0 0;padding:0;color:var(--uf-mu);font:400 14px/1.4 ' + LATO + '}',
    N + ' .uf-r{margin:12px 0 16px;padding:0;color:var(--uf-sc);font:400 16px/1.5 ' + LATO + '}',
    N + ' .uf-c:first-child .uf-h2{font-size:24px}',
    N + ' .uf-l{margin-top:auto;color:var(--uf-lk);font:600 15px/1.4 ' + F + '}',
    N + ' .uf-c:focus-within{outline:3px solid var(--uf-lk);outline-offset:2px}',
    '@media (hover:hover){' + N + ' .uf-c:hover{border-color:var(--uf-lk)}' + N + ' .uf-c:hover .uf-l{text-decoration:underline;text-underline-offset:3px}}',
    N + ' .uf-pe{padding-bottom:48px;text-align:center}',
    N + ' .uf-topo{display:inline-block;min-height:44px;padding:10px 22px;border:1px solid var(--uf-mu);border-radius:5px;background:transparent;color:var(--uf-tx);font:600 15px/22px ' + F + ';cursor:pointer;-webkit-user-select:none;user-select:none}',
    N + ' .uf-topo:is(:hover,:focus-visible){background:#a3180f;border-color:#a3180f;color:#fff}',
    N + ' .uf-topo:focus-visible{outline:3px solid var(--uf-lk);outline-offset:3px}',
    '@media (min-width:768px){' + N + ' .uf-tit{align-items:center;gap:20px;padding-top:32px;padding-bottom:32px}' + N + ' .uf-ic{display:flex;align-items:center;justify-content:center;width:66px;height:66px}' + N + ' .uf-ic img{display:block;width:42px;height:42px;max-width:none}' + N + ' .uf-h1{font-size:34px}' + N + ' .uf-grade{padding-top:32px}}',
    '@media (min-width:992px){' + N + ' .uf-tit{gap:24px}' + N + ' .uf-ic{width:96px;height:96px}' + N + ' .uf-ic img{width:60px;height:60px}' + N + ' .uf-h1{font-size:42px}}'
  ];

  /* quantos cartões vão em cada linha depois do destaque: nunca sobra vão, e as linhas mais cheias vêm antes (10 em 4 colunas = 4+3+3) */
  function linhas(resto, c) {
    var n = Math.ceil(resto / c), r = [];
    for (var i = 0; i < n; i++) r.push(Math.floor(resto / n) + (i < resto % n ? 1 : 0));
    return r;
  }
  /* cartão deitado (linha inteira): foto 3:2 ao lado do texto. A foto nunca muda de proporção, então nenhum assunto é cortado */
  function deitado(P, foto) { return P + '{flex-direction:row}' + P + ' .uf-f{width:' + foto + '%;align-self:center}' + P + ' .uf-b{justify-content:center;padding:16px 24px}' + P + ' .uf-l{margin-top:0}'; }
  function grade(total) {
    var G = N + ' .uf-grade', D = N + ' .uf-c:first-child';
    return FAIXAS.map(function (f) {
      var r = G + '{grid-template-columns:repeat(12,minmax(0,1fr))}' + D + '{grid-column:1/-1}', de = 2, so = '';
      linhas(total - 1, f.c).forEach(function (k) {
        var P = N + ' .uf-c:nth-child(n+' + de + '):nth-child(-n+' + (de + k - 1) + ')'; de += k;
        r += P + '{grid-column:span ' + 12 / k + '}'; if (k === 1) so += deitado(P, 50);
      });
      return '@media ' + f.q + '{' + r + '}' + (so ? '@media ' + f.q + ' and (min-width:768px){' + so + '}' : '');
    }).concat(
      '@media (min-width:768px){' + deitado(D, 60) + D + ' .uf-h2{font-size:26px}}',
      '@media (min-width:992px){' + D + ' .uf-b{padding:24px 32px}' + D + ' .uf-h2{font-size:32px}' + D + ' .uf-r{font-size:18px}}',
      '@media (min-width:1360px){' + D + ' .uf-f{width:50%}' + D + ' .uf-b{padding:24px 48px}}');
  }
  /* largura da foto de cada cartão, para o navegador baixar o tamanho certo */
  function tamanho(n, total) {
    if (!n) return '(min-width:1504px) 736px,(min-width:1360px) 49vw,(min-width:768px) 58vw,94vw';
    var v = FAIXAS.map(function (f) { var k, i = 0, a = linhas(total - 1, f.c), q = n; while (q > (k = a[i])) { q -= k; i++; } return k; });
    return '(min-width:1504px) ' + Math.round(1472 / v[2]) + 'px,(min-width:1360px) ' + Math.round(97 / v[2]) + 'vw,(min-width:992px) ' + Math.round(97 / v[1]) + 'vw,(min-width:600px) ' + Math.round(97 / v[0]) + 'vw,94vw';
  }

  /* ---- sorteio ---- */
  var VISTAS = 'wasUfVistas', ORDEM = 'wasUfOrdem'; /* localStorage: destaques já dados nesta volta; sessionStorage: a ordem que está na tela */
  function le(onde, k) { try { var v = JSON.parse(window[onde].getItem(k)); return Array.isArray(v) ? v : []; } catch (e) { return []; } }
  function grava(onde, k, v) { try { window[onde].setItem(k, JSON.stringify(v)); } catch (e) { /* sem armazenamento: fica o sorteio simples */ } }
  function acaso(n) { return Math.floor(Math.random() * n); }
  function embaralha(a) { for (var i = a.length - 1; i > 0; i--) { var j = acaso(i + 1), t = a[i]; a[i] = a[j]; a[j] = t; } return a; } /* Fisher-Yates */
  function voltou() { try { return performance.getEntriesByType('navigation')[0].type === 'back_forward'; } catch (e) { return false; } }

  function sorteia(itens) {
    var por = {}, todos = itens.map(function (x) { por[x.s] = x; return x.s; }), ha = function (s) { return todos.indexOf(s) >= 0; };
    /* botão Voltar: a mesma ordem que a pessoa viu, se as histórias ainda são as mesmas */
    var antes = voltou() ? le('sessionStorage', ORDEM) : [];
    if (antes.length === todos.length && todos.every(function (s) { return antes.indexOf(s) >= 0; })) return antes.map(function (s) { return por[s]; });
    /* destaque: sai de quem ainda não apareceu; quando todos já apareceram, começa outra volta sem repetir o último */
    var vistas = le('localStorage', VISTAS).filter(ha), livres = todos.filter(function (s) { return vistas.indexOf(s) < 0; });
    if (!livres.length) { var u = vistas[vistas.length - 1]; vistas = []; livres = todos.filter(function (s) { return s !== u || todos.length === 1; }); }
    var d = livres[acaso(livres.length)], ordem = [d].concat(embaralha(todos.filter(function (s) { return s !== d; })));
    grava('localStorage', VISTAS, vistas.concat(d)); grava('sessionStorage', ORDEM, ordem);
    return ordem.map(function (s) { return por[s]; });
  }

  /* cartões, na ordem fixa */
  var ITENS = [
    {"s":"uma-manha-especial","pronta":true,"c":"Valter Patrial / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd57eeffdf7e5ac8c00f1e9_4V0A9903_4000px%20-%20THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd7dc843d256b4f9fef93ea_4V0A9903_4000px%20-%2019x9.jpg","pos":"38% 50%","w":"6b0870274471991e841d1781_5d0d29b9e4c7713728370231_02_4V0A9903_20-_202100x1400","pt":{"t":"Uma Manhã Especial","r":"Depois de dois dias sem ver as torres, o céu limpa e o amanhecer tinge de laranja o granito do Fitz Roy.","a":"Torres de granito do Fitz Roy ao amanhecer, no Parque Nacional Los Glaciares, Argentina","h":"/historias/uma-manha-especial"},"en":{"t":"A Special Morning","r":"After two days without seeing the towers, the sky clears and dawn turns Fitz Roy’s granite orange.","a":"Granite towers of Fitz Roy at dawn, Los Glaciares National Park, Argentina","h":"/en/historias/uma-manha-especial"},"es":{"t":"Una mañana especial","r":"Tras dos días sin ver las torres, el cielo se despeja y el amanecer tiñe de naranja el granito del Fitz Roy.","a":"Torres de granito del Fitz Roy al amanecer, Parque Nacional Los Glaciares, Argentina","h":"/es/historias/uma-manha-especial"},"fr":{"t":"Un matin d’exception","r":"Après deux jours sans voir les tours, le ciel se dégage et l’aube teinte d’orange le granit du Fitz Roy.","a":"Tours de granit du Fitz Roy à l’aube, parc national Los Glaciares, Argentine","h":"/fr/historias/uma-manha-especial"}},
    {"s":"porta-aberta-nas-alturas","pronta":true,"c":"Alberto Andrich / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd606753d256b573feb5cea_aa_20130325_093716__G0A7105_THUMB%202.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd7d74d1cfc8a9cd9ac874e_aa_20130325_093716__G0A7105%20-%2019x9.jpg","pos":"35% 50%","w":"6b087086af8603712b0c9233_5d4f3709ee94c3a07902e45d_aa_20130325_093716__G0A7105","pt":{"t":"Porta Aberta nas Alturas","r":"Alberto Andrich fotografou o cume do Aconcágua da porta aberta de um helicóptero de resgate, a cerca de -20 °C.","a":"Vista aérea do Monte Aconcágua, em Mendoza, Argentina, fotografado de um helicóptero","h":"/historias/porta-aberta-nas-alturas"},"en":{"t":"An Open Door at High Altitude","r":"Alberto Andrich photographed the summit of Aconcagua from the open door of a rescue helicopter, at around -20 °C.","a":"Aerial view of Mount Aconcagua, in Mendoza, Argentina, photographed from a helicopter","h":"/en/historias/porta-aberta-nas-alturas"},"es":{"t":"Puerta abierta en las alturas","r":"Alberto Andrich fotografió la cumbre del Aconcagua desde la puerta abierta de un helicóptero de rescate, a unos -20 °C.","a":"Vista aérea del monte Aconcagua, en Mendoza, Argentina, fotografiado desde un helicóptero","h":"/es/historias/porta-aberta-nas-alturas"},"fr":{"t":"Porte ouverte en altitude","r":"Alberto Andrich a photographié le sommet de l’Aconcagua depuis la porte ouverte d’un hélicoptère de secours, par environ -20 °C.","a":"Vue aérienne du mont Aconcagua, à Mendoza, en Argentine, photographié depuis un hélicoptère","h":"/fr/historias/porta-aberta-nas-alturas"}},
    {"s":"pedalando-na-agua","pronta":true,"c":"Arthur Simões / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfda99343526310a9b02fee_Estrada%20alagada%2C%20I%CC%81ndia%2C%202007%20-%20THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfda87171000a12f4537b8c_Estrada%20alagada%2C%20I%CC%81ndia%2C%202007%20-%2017x9.jpg","pos":"45% 50%","w":"6b086f3d39a16d2427af9038_5d0d434ec50b903bdf102393_27_Estrada_20alagada_2C_20I_CC_81ndia_2C_202007_20-_202100x1400","pt":{"t":"Pedalando na Água","r":"Um cartão perdido atrasou a viagem em um mês, e as monções alcançaram Arthur Simões até as estradas alagadas da Índia.","a":"Arthur Simões com a bicicleta em uma estrada alagada na Índia, durante as monções","h":"/historias/pedalando-na-agua"},"en":{"t":"Pedaling Through Water","r":"A lost card set the trip back a month, and the monsoon followed Arthur Simões all the way to India’s flooded roads.","a":"Arthur Simões with his bicycle on a flooded road in India, during the monsoon","h":"/en/historias/pedalando-na-agua"},"es":{"t":"Pedaleando en el agua","r":"Una tarjeta perdida atrasó el viaje un mes, y los monzones siguieron a Arthur Simões hasta las carreteras inundadas de la India.","a":"Arthur Simões con su bicicleta en una carretera inundada de la India, durante los monzones","h":"/es/historias/pedalando-na-agua"},"fr":{"t":"Pédaler dans l’eau","r":"Une carte perdue a retardé le voyage d’un mois, et la mousson a suivi Arthur Simões jusqu’aux routes inondées de l’Inde.","a":"Arthur Simões avec son vélo sur une route inondée en Inde, pendant la mousson","h":"/fr/historias/pedalando-na-agua"}},
    {"s":"vestidos-e-tubaroes","pronta":true,"c":"Alexandre Socci / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cb7649c61ced2e40e49920b_AleSocci-GreenPixel_Bahamas-8090_THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cf6b038b803c0346b154b66_AleSocci-GreenPixel_Bahamas-8090%20-%2017x9.jpg","pt":{"t":"Vestidos e Tubarões","r":"Nas Bahamas, Karina Oliani posou de vestido entre tubarões para chamar a atenção para a matança desses animais.","a":"Karina Oliani, de vestido, debaixo d’água com tubarões nas Bahamas","h":"/historias/vestidos-e-tubaroes"},"en":{"t":"Dresses and Sharks","r":"In the Bahamas, Karina Oliani posed in a dress among sharks to draw attention to the killing of these animals.","a":"Karina Oliani, wearing a dress, underwater with sharks in the Bahamas","h":"/en/historias/vestidos-e-tubaroes"},"es":{"t":"Vestidos y tiburones","r":"En las Bahamas, Karina Oliani posó con vestido entre tiburones para llamar la atención sobre la matanza de estos animales.","a":"Karina Oliani, con vestido, bajo el agua con tiburones en las Bahamas","h":"/es/historias/vestidos-e-tubaroes"},"fr":{"t":"Robes et requins","r":"Aux Bahamas, Karina Oliani a posé en robe parmi les requins pour attirer l’attention sur le massacre de ces animaux.","a":"Karina Oliani, en robe, sous l’eau avec des requins aux Bahamas","h":"/fr/historias/vestidos-e-tubaroes"},"w":"5cb7649027e778a59aae9629_AleSocci-GreenPixel_Bahamas-8090"},
    {"s":"onca-pintada","pronta":true,"c":"Valter Patrial / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd5f966f33c7e27f5f40333_4V0A5627-Editar_4000px%20-%20THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cb4e9a23d6e713c7edb4130_4V0A5627-Editar_4000px.jpg","pt":{"t":"Onça-pintada","r":"Depois de horas sem avistar onças, Valter Patrial fotografa um casal no Pantanal, com a luz do fim do dia.","a":"Duas onças-pintadas (Panthera onca) no capim alto, sob a luz do fim do dia, no Pantanal, em Mato Grosso","h":"/historias/onca-pintada"},"en":{"t":"Jaguar","r":"After hours without spotting a jaguar, Valter Patrial photographs a pair in the Pantanal in the last light of the day.","a":"Two jaguars (Panthera onca) in tall grass in late afternoon light, in the Pantanal, Mato Grosso, Brazil","h":"/en/historias/onca-pintada"},"es":{"t":"Jaguar","r":"Después de horas sin ver jaguares, Valter Patrial fotografía una pareja en el Pantanal, con la luz del final del día.","a":"Dos jaguares (Panthera onca) entre la hierba alta, con la luz del final del día, en el Pantanal, Mato Grosso, Brasil","h":"/es/historias/onca-pintada"},"fr":{"t":"Jaguar","r":"Après des heures sans voir de jaguar, Valter Patrial photographie un couple dans le Pantanal, à la lumière de fin de journée.","a":"Deux jaguars (Panthera onca) dans les hautes herbes, à la lumière de fin de journée, dans le Pantanal, Mato Grosso, Brésil","h":"/fr/historias/onca-pintada"},"pos":"40% 50%","w":"6b0870164471991e841d1030_5d0cee540dc5c61ed5267093_4V0A5627-2100x1400"},
    {"s":"nos-trilhos-da-vida","pronta":true,"c":"Arthur Simões / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cb7454f18183335a98bed04_Boli%CC%81via%20-%20Salar%20de%20Uyuni_THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cefcceaab1c280fcb9eed5d_Salar%20de%20Uyuni%2C%20Bol%C3%ADvia%2C%202006%20-%20FULLSCREEN.jpg","pt":{"t":"Nos Trilhos da Vida","r":"Era uma piada para os amigos, no Salar de Uyuni. O público viu liberdade, e a foto de Arthur Simões ganhou outro sentido. Não repita: deitar ou andar em trilhos mata.","a":"Arthur Simões deitado sobre trilhos de trem no Salar de Uyuni, na Bolívia","h":"/historias/nos-trilhos-da-vida"},"en":{"t":"On the Tracks of Life","r":"It was a joke for friends, at the Salar de Uyuni. People saw freedom, and Arthur Simões’s photo took on another meaning. Do not copy this: lying or walking on train tracks kills.","a":"Arthur Simões lying on train tracks at the Salar de Uyuni, Bolivia","h":"/en/historias/nos-trilhos-da-vida"},"es":{"t":"Sobre los rieles de la vida","r":"Era una broma para los amigos, en el Salar de Uyuni. El público vio libertad, y la foto de Arthur Simões cobró otro sentido. No lo repitas: acostarse o caminar sobre las vías del tren mata.","a":"Arthur Simões acostado sobre los rieles del tren en el Salar de Uyuni, Bolivia","h":"/es/historias/nos-trilhos-da-vida"},"fr":{"t":"Sur les rails de la vie","r":"C’était une blague pour les amis, au salar d’Uyuni. Le public y a vu la liberté, et la photo d’Arthur Simões a pris un autre sens. Ne l’imitez pas : s’allonger ou marcher sur une voie ferrée tue.","a":"Arthur Simões allongé sur des rails de chemin de fer au salar d’Uyuni, en Bolivie","h":"/fr/historias/nos-trilhos-da-vida"},"w":"5cb745476a197654ecddafd1_Boli_via_-_Salar_de_Uyuni"},
    {"s":"o-arco-de-pedras-secas","pronta":true,"c":"Ruver Bandeira / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/64ffb0dfff014b35efb81dc0_Ruver%20Bandeira%20DSC_2003%20(720x480px).jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/64ffb08c0289912dbd98f809_Ruver%20Bandeira%20DSC_2003%20(17x9).jpg","pt":{"t":"O Arco de Pedras Secas","r":"De volta a Noronha após 14 anos, Ruver Bandeira fotografa os arcos de Pedras Secas só com luz natural.","a":"Mergulho entre as formações rochosas de Pedras Secas, em Fernando de Noronha, com luz natural","h":"/historias/o-arco-de-pedras-secas"},"en":{"t":"The Arch of Pedras Secas","r":"Back in Noronha after 14 years, Ruver Bandeira photographs the arches of Pedras Secas using only natural light.","a":"Diving among the rock formations of Pedras Secas, Fernando de Noronha, in natural light","h":"/en/historias/o-arco-de-pedras-secas"},"es":{"t":"El arco de Pedras Secas","r":"De vuelta en Noronha tras 14 años, Ruver Bandeira fotografía los arcos de Pedras Secas solo con luz natural.","a":"Buceo entre las formaciones rocosas de Pedras Secas, en Fernando de Noronha, con luz natural","h":"/es/historias/o-arco-de-pedras-secas"},"fr":{"t":"L’arche de Pedras Secas","r":"De retour à Noronha après 14 ans, Ruver Bandeira photographie les arches de Pedras Secas à la seule lumière naturelle.","a":"Plongée parmi les formations rocheuses de Pedras Secas, à Fernando de Noronha, en lumière naturelle","h":"/fr/historias/o-arco-de-pedras-secas"},"w":"64ffac1fbf1516259b8d62cb_Ruver_Bandeira_DSC_2003__2400px_"},
    {"s":"caiaque-vs-lava","pronta":true,"c":"Alexandre Socci / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cb7c02e79853b05bf808d0b_AleSocci-GreenPixel_Kayak_13-3939_THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cd7d94d3d256b2fd9ef926c_AleSocci-GreenPixel_Kayak_13-3939%20-%2019x9.jpg","pt":{"t":"Caiaque vs Lava","r":"O plano era só ver a lava de barco. Pedro Oliva pôs o caiaque na água, e Alexandre Socci fez a foto de improviso.","a":"Pedro Oliva de caiaque no mar, perto da lava do Kilauea, no Havaí","h":"/historias/caiaque-vs-lava"},"en":{"t":"Kayak vs Lava","r":"The plan was just to see the lava by boat. Pedro Oliva put his kayak in the water, and Alexandre Socci improvised the photo.","a":"Pedro Oliva kayaking in the sea near lava from Kilauea, Hawaii","h":"/en/historias/caiaque-vs-lava"},"es":{"t":"Kayak vs. lava","r":"El plan era solo ver la lava en barco. Pedro Oliva puso el kayak en el agua y Alexandre Socci improvisó la foto.","a":"Pedro Oliva en kayak en el mar, cerca de la lava del Kilauea, en Hawái","h":"/es/historias/caiaque-vs-lava"},"fr":{"t":"Kayak contre lave","r":"Il s’agissait juste de voir la lave en bateau. Pedro Oliva a mis son kayak à l’eau, et Alexandre Socci a improvisé la photo.","a":"Pedro Oliva en kayak sur la mer, près de la lave du Kilauea, à Hawaï","h":"/fr/historias/caiaque-vs-lava"},"w":"5cb7c02779853b2120808d07_AleSocci-GreenPixel_Kayak_13-3939"},
    {"s":"de-volta-as-origens-da-terra","pronta":true,"c":"Alberto Andrich / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfc77a471000a46b050a83f_WAS_EXPOMETRO_AL%20ANDRICH%20-%2001%20-%20THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfc777871000a131850a82a_WAS_EXPOMETRO_AL%20ANDRICH%20-%2001%20-%2017x9.jpg","pt":{"t":"De Volta às Origens da Terra","r":"Alberto Andrich caminha entre centenas de vulcões em La Payunia, na Argentina, com frio intenso e vento forte.","a":"Paisagem vulcânica de La Payunia, em Mendoza, Argentina","h":"/historias/de-volta-as-origens-da-terra"},"en":{"t":"Back to the Origins of the Earth","r":"Alberto Andrich walks among hundreds of volcanoes in La Payunia, Argentina, in intense cold and strong wind.","a":"Volcanic landscape of La Payunia, in Mendoza, Argentina","h":"/en/historias/de-volta-as-origens-da-terra"},"es":{"t":"De vuelta a los orígenes de la Tierra","r":"Alberto Andrich camina entre cientos de volcanes en La Payunia, Argentina, con frío intenso y viento fuerte.","a":"Paisaje volcánico de La Payunia, en Mendoza, Argentina","h":"/es/historias/de-volta-as-origens-da-terra"},"fr":{"t":"Retour aux origines de la Terre","r":"Alberto Andrich marche parmi des centaines de volcans à La Payunia, en Argentine, dans un froid intense et un vent fort.","a":"Paysage volcanique de La Payunia, à Mendoza, en Argentine","h":"/fr/historias/de-volta-as-origens-da-terra"},"w":"5cfc766471000ae19450a75f_WAS_EXPOMETRO_AL_ANDRICH_-_01"},
    {"s":"escoltado-no-iemen","pronta":true,"c":"Arthur Simões / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfdab8071000a8f3c538453_Escoltado%20pelo%20exe%CC%81rcito%2C%20Ie%CC%82men%2C%202008%20-%20THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cfdab641c26ab2e2206ad70_Escoltado%20pelo%20exe%CC%81rcito%2C%20Ie%CC%82men%2C%202008%20-%2017x9.jpg","pt":{"t":"As Aparências Enganam","r":"Em março de 2008, soldados escoltaram Arthur Simões por uns 200 km no Iêmen. Bastou apontar a câmera para virem os sorrisos. Hoje há conflito armado no país, e os governos desaconselham a viagem.","a":"Soldados do exército do Iêmen que escoltaram Arthur Simões posam ao lado da bicicleta e no carro","h":"/historias/escoltado-no-iemen","c":"arquivo pessoal de Arthur Simões / WAS"},"en":{"t":"Appearances Can Be Deceiving","r":"In March 2008, soldiers escorted Arthur Simões for about 200 km in Yemen. He only had to point the camera to get smiles. Today there is armed conflict there, and governments advise against travel.","a":"Yemeni army soldiers pose beside a bicycle and on the car that escorted Arthur Simões","h":"/en/historias/escoltado-no-iemen","c":"Arthur Simões personal archive / WAS"},"es":{"t":"Las apariencias engañan","r":"En marzo de 2008, unos soldados escoltaron a Arthur Simões unos 200 km en Yemen. Bastó con apuntar la cámara para que sonrieran. Hoy hay conflicto armado en el país y los gobiernos desaconsejan viajar.","a":"Soldados del ejército de Yemen posan junto a la bicicleta y en el vehículo que escoltó a Arthur Simões","h":"/es/historias/escoltado-no-iemen","c":"archivo personal de Arthur Simões / WAS"},"fr":{"t":"Les apparences sont trompeuses","r":"En mars 2008, des soldats ont escorté Arthur Simões sur environ 200 km au Yémen. Il a suffi de pointer l’appareil pour les faire sourire. Aujourd’hui, le pays est en conflit armé et les gouvernements déconseillent le voyage.","a":"Des soldats de l’armée yéménite posent près du vélo et sur la voiture qui a escorté Arthur Simões","h":"/fr/historias/escoltado-no-iemen","c":"archives personnelles d’Arthur Simões / WAS"}},
    {"s":"sol-sob-a-agua","pronta":true,"c":"Alexandre Socci / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cb764f89e80450c02bda8b1_AleSocci-GreenPixel_Kaiak_HAWAII2013-0445_THUMB.jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/5cf87e4e4a09be735fdc38e8__MG_0445%20-%2017x9.jpg","pt":{"t":"Upside Down","r":"Na volta da lava do Kilauea, um rolamento de caiaque no mar cristalino do Havaí virou uma foto de ponta-cabeça.","a":"Ben Stookesberry durante um rolamento de caiaque no mar do Havaí, em imagem invertida","h":"/historias/sol-sob-a-agua"},"en":{"t":"Upside Down","r":"On the way back from Kilauea’s lava, a kayak roll in Hawaii’s crystal-clear sea became an upside-down photo.","a":"Ben Stookesberry during a kayak roll in the sea off Hawaii, in an inverted image","h":"/en/historias/sol-sob-a-agua"},"es":{"t":"Upside Down","r":"A la vuelta de la lava del Kilauea, un esquimotaje en el mar cristalino de Hawái se convirtió en una foto cabeza abajo.","a":"Ben Stookesberry durante un esquimotaje en kayak en el mar de Hawái, en una imagen invertida","h":"/es/historias/sol-sob-a-agua"},"fr":{"t":"Upside Down","r":"Au retour de la lave du Kilauea, un esquimautage dans la mer cristalline d’Hawaï est devenu une photo à l’envers.","a":"Ben Stookesberry pendant un esquimautage en kayak dans la mer à Hawaï, sur une image inversée","h":"/fr/historias/sol-sob-a-agua"},"w":"5cb764ec61ced2039b4994fb_AleSocci-GreenPixel_Kaiak_HAWAII2013-0445"},
    {"s":"paepalanthus","pronta":true,"pos":"55% 50%","c":"Alberto Andrich / WAS","f":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/64fa23db140eb5798a5b5cd1_aa_20050421_103243-Enhanced-NR%20(720x480px).jpg","g":"https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/64fa2421bd598808adcc004e_aa_20050421_103243-Enhanced-NR%20(17x9).jpg","pt":{"t":"Paepalanthus","r":"Sempre-vivas que parecem brotar da rocha na Serra da Calçada, em Minas: um retrato da tenacidade da natureza.","a":"Agrupamento de sempre-vivas (Paepalanthus) entre as pedras da Serra da Calçada, em Minas Gerais","h":"/historias/paepalanthus"},"en":{"t":"Paepalanthus","r":"Everlasting flowers that seem to grow from the rock in Brazil’s Serra da Calçada: a portrait of nature’s tenacity.","a":"Cluster of everlasting flowers (Paepalanthus) among the rocks of the Serra da Calçada, Minas Gerais, Brazil","h":"/en/historias/paepalanthus"},"es":{"t":"Paepalanthus","r":"Siemprevivas que parecen brotar de la roca en la Serra da Calçada, en Brasil: un retrato de la tenacidad de la naturaleza.","a":"Grupo de siemprevivas (Paepalanthus) entre las rocas de la Serra da Calçada, Minas Gerais, Brasil","h":"/es/historias/paepalanthus"},"fr":{"t":"Paepalanthus","r":"Des immortelles qui semblent jaillir de la roche dans la Serra da Calçada, au Brésil : la ténacité de la nature en image.","a":"Groupe d’immortelles (Paepalanthus) parmi les rochers de la Serra da Calçada, Minas Gerais, Brésil","h":"/fr/historias/paepalanthus"},"w":"64fa230dea0a8bbd1f082a5a_aa_20050421_103243-Enhanced-NR__16x9_"}
  ];

  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; }

  function foto(x, n, total) {
    var i = el('img'), d = x[LG], fila = [x.f, x.g];
    i.alt = d.a; i.width = 720; i.height = 480; i.decoding = 'async';
    if (n) i.loading = 'lazy'; else i.setAttribute('fetchpriority', 'high'); /* só o destaque tem pressa */
    if (x.pos) i.style.objectPosition = x.pos;
    /* foto que não é 3:2 e não tem ponto escolhido aparece inteira, para nunca cortar o assunto */
    i.onload = function () { var r = i.naturalWidth / i.naturalHeight / 1.5; i.classList.toggle('uf-inteira', !x.pos && Math.min(r, 1 / r) < 0.96); };
    i.onerror = function () { i.removeAttribute('srcset'); i.removeAttribute('sizes'); var u = fila.shift(); if (u) i.src = u; else { i.onerror = null; i.style.visibility = 'hidden'; } };
    if (x.w) {
      var b = W + 'leves/' + encodeURIComponent(x.w);
      i.sizes = tamanho(n, total);
      i.srcset = b + '-480.webp 480w,' + b + '-960.webp 960w,' + b + '-1600.webp 1600w'; i.src = b + '-960.webp';
    } else i.src = fila.shift();
    return i;
  }

  function cartao(x, n, total) {
    var d = x[LG], li = el('li', 'uf-c'), f = el('div', 'uf-f'), b = el('div', 'uf-b'), h = el('h2', 'uf-h2'), a = el('a', '', d.t), l = el('span', 'uf-l', T.l);
    f.appendChild(foto(x, n, total)); a.href = d.h; h.appendChild(a); l.setAttribute('aria-hidden', 'true');
    b.appendChild(h); b.appendChild(el('p', 'uf-cr', T.c + (d.c || x.c))); b.appendChild(el('p', 'uf-r', d.r)); b.appendChild(l);
    li.appendChild(f); li.appendChild(b); return li;
  }

  /* para os buscadores a lista fica sempre na ordem fixa dos cartões, não na sorteada */
  function dados(itens) {
    var o = location.origin, u = o + PRE + '/world/one-photo-one-story';
    var j = {
      '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': u + '#webpage', url: u, name: T.h, description: T.i, inLanguage: LG === 'pt' ? 'pt-BR' : LG,
      isPartOf: { '@id': 'https://www.worldadventuresociety.org/#website' }, publisher: { '@id': 'https://www.worldadventuresociety.org/#organization' },
      breadcrumb: { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: T.o, item: o + (PRE || '/') }, { '@type': 'ListItem', position: 2, name: T.h, item: u }] },
      mainEntity: { '@type': 'ItemList', numberOfItems: itens.length, itemListElement: itens.map(function (x, n) { return { '@type': 'ListItem', position: n + 1, url: o + x[LG].h, name: x[LG].t, image: x.w ? W + 'leves/' + encodeURIComponent(x.w) + '-1600.webp' : x.g }; }) }
    };
    var s = el('script'); s.type = 'application/ld+json'; s.id = 'uf-ld'; s.textContent = JSON.stringify(j).replace(/</g, '\\u003c'); return s;
  }

  function monta() {
    var secs = document.querySelectorAll('.pg-umafoto-section'), sec = secs[0];
    if (!sec || document.querySelector('.uf')) return;
    var itens = ITENS.filter(function (x) { return x.pronta === true; }); if (!itens.length) throw new Error('sem histórias prontas');
    /* tema-escuro: o passo automático do tema não repinta nada aqui dentro; as cores dos dois temas estão no CSS acima */
    var uf = el('div', 'uf tema-escuro'), cab = el('div', 'uf-cab'), tit = el('div', 'uf-lim uf-tit'), ic = el('div', 'uf-ic'), im = el('img'), tx = el('div'), g = el('ul', 'uf-lim uf-grade');
    im.alt = ''; im.width = 60; im.height = 60; im.src = W + 'icones-cabecalho/uma-foto-uma-historia-1.svg'; ic.appendChild(im);
    /* se a página já tiver um H1 próprio fora da seção, o título daqui vira parágrafo com a mesma cara */
    var outro = [].some.call(document.querySelectorAll('h1'), function (h) { return !h.closest('.pg-umafoto-section'); });
    tx.appendChild(el(outro ? 'p' : 'h1', 'uf-h1', T.h)); tx.appendChild(el('p', 'uf-intro', T.i));
    tit.appendChild(ic); tit.appendChild(tx); cab.appendChild(tit); uf.appendChild(cab);
    g.setAttribute('role', 'list'); sorteia(itens).forEach(function (x, n) { g.appendChild(cartao(x, n, itens.length)); }); uf.appendChild(g);
    /* o botão antigo some com a seção; se ele estiver fora dela, continua e não repetimos */
    var fora = [].some.call(document.querySelectorAll('.was-button-default'), function (b) { return !b.closest('.pg-umafoto-section') && /voltar ao topo/i.test(b.textContent); });
    if (!fora) {
      var pe = el('div', 'uf-lim uf-pe'), v = el('button', 'uf-topo', T.v); v.type = 'button';
      v.onclick = function () { scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); };
      pe.appendChild(v); uf.appendChild(pe);
    }
    var ld = dados(itens), st = el('style'); st.id = 'uf-css'; st.textContent = CSS.concat(grade(itens.length)).join('\n');
    /* daqui para baixo tudo já deu certo: entra o novo e some o antigo, no mesmo quadro */
    document.head.appendChild(st); document.head.appendChild(ld);
    [].forEach.call(secs, function (s, n) { if (n) s.classList.add('uf-velho'); else [].forEach.call(s.children, function (c) { if (!/^(SCRIPT|STYLE)$/.test(c.tagName)) c.classList.add('uf-velho'); }); });
    sec.classList.add('uf-sec'); sec.insertBefore(uf, sec.firstChild);
  }

  function comeca() {
    try { monta(); } catch (e) { console.warn('uma-foto', e); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', comeca); else comeca();
})();
