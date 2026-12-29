/* Páginas do Plantão WAS 1.0.0 (29/12/2026, pedidos do Alberto): um arquivo só para as duas páginas, escolhidas pelo endereço (nas 4 línguas; vale também com a pasta antiga /mundo-was/):
   /world/news-highlights = todos os Destaques do Plantão (<div id="was-destaques-plantao">); /world/news-archive = todas as notícias de antes de hoje (<div id="was-noticias-plantao">).
   As duas: do mais novo ao mais antigo, com filtros de tema, período (7 e 30 dias, mês, ano) e busca por texto, que ficam no endereço (?cat=, ?per=, ?q=), "Mostrar mais" (24 notícias ou 12 destaques por vez) e link de volta ao Plantão. Em news-archive, #n-<id> abre a nota inteira no alto da lista.
   O <div> entra logo depois de header.pg-avex-section. Dados: destaques-1.json e notas.json, os mesmos arquivos vivos do Plantão. Cores, textos e desenho das notas = plantao-1.0.29.js. Desfazer: tirar a linha do rodapé das páginas. Nunca editar: fazer versão nova. */
(function(){
if(window.__wasPagPl1)return;var DEST=/\/news-highlights\/?$/.test(location.pathname);if(!DEST&&!/\/news-archive\/?$/.test(location.pathname))return;window.__wasPagPl1=1;
var SRC=(document.currentScript&&document.currentScript.src)||'',BASE=/paginas-plantao-/.test(SRC)?SRC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/plantao/';
var LG=['pt','en','es','fr'],LOC=['pt-BR','en-GB','es-ES','fr-FR'],ml=location.pathname.match(/^\/(en|es|fr)(?=\/|$)/),L=Math.max(0,LG.indexOf(ml?ml[1]:(document.documentElement.lang||'pt').slice(0,2).toLowerCase())),PRE=L?'/'+LG[L]:'';
var T={
h1:['Plantão WAS','WAS Newswire','Plantão WAS','Fil WAS'],
sub:['Notícias de agora','News right now','Noticias de ahora','L’actualité en direct'],
intro:['Notas rápidas e diárias sobre exploração, descobertas, oceanos e mergulho, espaço e esportes de aventura. Cada nota é um resumo original da WAS, com o link da fonte.',
 'Quick daily notes on exploration, discoveries, oceans and diving, space and adventure sports. Every note is an original WAS summary that links to its source.',
 'Notas rápidas y diarias sobre exploración, descubrimientos, océanos y buceo, espacio y deportes de aventura. Cada nota es un resumen original de la WAS, con el enlace de la fuente.',
 'Des brèves quotidiennes sur l’exploration, les découvertes, les océans et la plongée, l’espace et les sports d’aventure. Chaque brève est un résumé original de la WAS, avec le lien vers la source.'],
vivo:['Ao vivo','Live','En vivo','En direct'],
atual:['Atualizado ','Updated ','Actualizado ','Mis à jour '],
n24:['{n} notas nas últimas 24 horas','{n} notes in the last 24 hours','{n} notas en las últimas 24 horas','{n} brèves ces dernières 24 heures'],n241:['1 nota nas últimas 24 horas','1 note in the last 24 hours','1 nota en las últimas 24 horas','1 brève ces dernières 24 heures'],
todas:['Tudo','All','Todo','Tout'],
cat:{terra:['Terra','Earth','Tierra','Terre'],oceanos:['Oceanos','Oceans','Océanos','Océans'],espaco:['Espaço','Space','Espacio','Espace'],aventura:['Aventura','Adventure','Aventura','Aventure'],historia:['História','History','Historia','Histoire'],ciencia:['Ciência','Science','Ciencia','Science']},
catl:{terra:['Exploração e ciência de campo','Exploration and field science','Exploración y ciencia de campo','Exploration et science de terrain'],oceanos:['Oceanos e mergulho','Oceans and diving','Océanos y buceo','Océans et plongée'],espaco:['Espaço e observação da Terra','Space and Earth observation','Espacio y observación de la Tierra','Espace et observation de la Terre'],aventura:['Esportes de aventura','Adventure sports','Deportes de aventura','Sports d’aventure'],historia:['História da exploração e da natureza','History of exploration and nature','Historia de la exploración y la naturaleza','Histoire de l’exploration et de la nature'],ciencia:['Ciência e descobertas','Science and discoveries','Ciencia y descubrimientos','Science et découvertes']},
idioma:['Idioma das notas','Language of the notes','Idioma de las notas','Langue des brèves'],
filtrar:['Filtrar por tema','Filter by topic','Filtrar por tema','Filtrer par thème'],
destaque:['Em foco','In focus','En foco','En vue'],
dp:['Destaque do Plantão','Newswire Feature','Destacado del Plantão','À la une du Fil WAS'],dpler:['Ler o destaque','Read the feature','Leer el destacado','Lire l’article'],dpant:['Destaques anteriores','Earlier features','Destacados anteriores','Précédents articles à la une'],dprev:['Revisado por ','Reviewed by ','Revisado por ','Relu par '],
hoje:['Hoje','Today','Hoy','Aujourd’hui'],ontem:['Ontem','Yesterday','Ayer','Hier'],
selo:['Curadoria WAS · Fonte: ','Curated by WAS · Source: ','Curaduría WAS · Fuente: ','Sélection WAS · Source : '],
fonte:['Fonte original','Original source','Fuente original','Source originale'], ver:{nd:['Ver no Neste dia','See On this day','Ver en Este día','Voir Ce jour-là'],lt:['Ver na Linha do tempo','See on the Timeline','Ver en la Línea del tiempo','Voir la Chronologie'],dp:['Ler o destaque','Read the feature','Leer el destacado','Lire l’article']},
gant:['Foto anterior','Previous photo','Foto anterior','Photo précédente'],gprox:['Próxima foto','Next photo','Foto siguiente','Photo suivante'],gfotos:['Fotos','Photos','Fotos','Photos'],
copiar:['Compartilhar','Share','Compartir','Partager'],copiado:['Link copiado','Link copied','Enlace copiado','Lien copié'],
img:['Imagem: ','Image: ','Imagen: ','Image : '],imgi:['Imagem ilustrativa: ','Illustrative image: ','Imagen ilustrativa: ','Image d’illustration : '],
lic:{pd:['Domínio público','Public domain','Dominio público','Domaine public'],
 'cc-by-nd':['Fonte em CC BY-ND 4.0 · resumo original da WAS','Source under CC BY-ND 4.0 · original WAS summary','Fuente en CC BY-ND 4.0 · resumen original de la WAS','Source sous CC BY-ND 4.0 · résumé original de la WAS'],
 'cc-by-sa-igo':['Imagem CC BY-SA 3.0 IGO','Image CC BY-SA 3.0 IGO','Imagen CC BY-SA 3.0 IGO','Image CC BY-SA 3.0 IGO'],
 com:['Resumo original da WAS','Original WAS summary','Resumen original de la WAS','Résumé original de la WAS']},
nada:['Nenhuma nota neste tema por enquanto. Volte mais tarde: o plantão é atualizado todos os dias.','No notes on this topic yet. Check back later: the newswire is updated every day.','Todavía no hay notas sobre este tema. Vuelva más tarde: el plantão se actualiza todos los días.','Aucune brève sur ce thème pour l’instant. Revenez plus tard : le fil est mis à jour chaque jour.'],
erro:['Não foi possível carregar o plantão agora. Tente de novo em alguns minutos.','The newswire could not be loaded right now. Please try again in a few minutes.','No fue posible cargar el plantão ahora. Inténtelo de nuevo en unos minutos.','Impossible de charger le fil pour le moment. Réessayez dans quelques minutes.'],
sobre:['Como funciona','How it works','Cómo funciona','Comment ça marche'],
sobretx:['A WAS acompanha todos os dias as fontes abaixo, escolhe só o que é exploração, ciência de campo, oceanos, espaço e aventura, e escreve um resumo curto e original em quatro línguas. Textos de veículos comerciais nunca são copiados: o link leva sempre à reportagem original. Conteúdo da NASA é de domínio público; o de fontes em Creative Commons traz a licença indicada.',
 'Every day WAS follows the sources below, picks only exploration, field science, oceans, space and adventure, and writes a short, original summary in four languages. Text from commercial outlets is never copied: the link always leads to the original report. NASA content is public domain; content from Creative Commons sources carries the stated licence.',
 'La WAS sigue todos los días las fuentes de abajo, elige solo lo que es exploración, ciencia de campo, océanos, espacio y aventura, y escribe un resumen corto y original en cuatro idiomas. Nunca se copian textos de medios comerciales: el enlace lleva siempre al reportaje original. El contenido de la NASA es de dominio público; el de fuentes Creative Commons lleva la licencia indicada.',
 'Chaque jour, la WAS suit les sources ci-dessous, ne retient que l’exploration, la science de terrain, les océans, l’espace et l’aventure, et rédige un résumé court et original en quatre langues. Les textes des médias commerciaux ne sont jamais copiés : le lien mène toujours à l’article original. Les contenus de la NASA sont du domaine public ; ceux des sources Creative Commons portent la licence indiquée.'],
fontes:['Fontes acompanhadas','Sources we follow','Fuentes que seguimos','Sources suivies'],
erroAviso:['Viu um erro? Avise a WAS.','Spotted a mistake? Tell WAS.','¿Vio un error? Avise a la WAS.','Une erreur ? Prévenez la WAS.'],
mais:['Mostrar mais notas','Show more notes','Mostrar más notas','Afficher plus de brèves'],antigas:['Notícias anteriores','Earlier news','Noticias anteriores','Nouvelles précédentes'],vtodas:['Ver todas','See all','Ver todas','Tout voir'],hojeNada:['Nenhuma pauta nova hoje até agora.','No new stories yet today.','Ninguna noticia nueva hoy por ahora.','Pas encore de nouvelle aujourd’hui.'],
semAnt:['As notas mais antigas aparecem aqui.','Older notes appear here.','Las notas más antiguas aparecen aquí.','Les brèves plus anciennes apparaissent ici.']
};
var U={volta:['Voltar ao Plantão WAS','Back to the WAS Newswire','Volver al Plantão WAS','Retour au Fil WAS'],busca:['Buscar por texto','Search by text','Buscar por texto','Rechercher un texte'],bex:['Palavra, lugar ou pessoa','Word, place or person','Palabra, lugar o persona','Mot, lieu ou personne'],per:['Período','Period','Período','Période'],
sempre:['Todo o período','Any time','Todo el período','Toute la période'],d7:['Últimos 7 dias','Last 7 days','Últimos 7 días','7 derniers jours'],d30:['Últimos 30 dias','Last 30 days','Últimos 30 días','30 derniers jours'],
res:DEST?[['1 destaque','{n} destaques'],['1 feature','{n} features'],['1 destacado','{n} destacados'],['1 article','{n} articles']]:[['1 notícia','{n} notícias'],['1 story','{n} stories'],['1 noticia','{n} noticias'],['1 nouvelle','{n} nouvelles']],
limpa:['Limpar filtros','Clear filters','Borrar filtros','Effacer les filtres'],mais:['Mostrar mais','Show more','Mostrar más','Afficher plus'],fecha:['Fechar a nota','Close the story','Cerrar la nota','Fermer la nouvelle'],
nada:['Nada encontrado com estes filtros.','Nothing found with these filters.','No hay resultados con estos filtros.','Aucun résultat avec ces filtres.'],
erro:['Não foi possível carregar a lista agora. Tente de novo em alguns minutos.','The list could not be loaded right now. Please try again in a few minutes.','No fue posible cargar la lista ahora. Inténtelo de nuevo en unos minutos.','Impossible de charger la liste pour le moment. Réessayez dans quelques minutes.']};
var CATS=['terra','oceanos','espaco','aventura','historia','ciencia'];
var ICO={
terra:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 19 9 8l4 6 3-4 5 9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="17" cy="6" r="2" fill="currentColor"/></svg>',
oceanos:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 9c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 14c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
espaco:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/><ellipse cx="12" cy="12" rx="10.5" ry="3.6" transform="rotate(-20 12 12)" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
ciencia:'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="1.8" fill="currentColor"/><ellipse cx="12" cy="12" rx="10" ry="4" fill="none" stroke="currentColor" stroke-width="1.6"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)" fill="none" stroke="currentColor" stroke-width="1.6"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(-60 12 12)" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
historia:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
aventura:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M12 4l7 3-7 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M5 21h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'};
var K='html:not(#pl_a):not(#pl_b):not(#pl_c)',KC='html[data-tema="claro"]:not(#pl_a):not(#pl_b):not(#pl_c)',KE='html[data-tema="escuro"]:not(#pl_a):not(#pl_b):not(#pl_c)';
function css(){if(document.getElementById('pl-css1'))return;var s=document.createElement('style');s.id='pl-css1';
var claro='--pl-bg:#e9e4d8;--pl-card:#fffdf8;--pl-tx:#1a1d21;--pl-mu:#4a5361;--pl-bd:#d6d0c2;--pl-ch:#f1ece1;--pl-ln:#c9c1af;--pl-red:#b90000;--pl-terra:#2f6b3f;--pl-oceanos:#0a5e8f;--pl-espaco:#4b3bc4;--pl-aventura:#b33c00;--pl-historia:#7a5214;--pl-ciencia:#8a2c6d;--pl-sh:0 1px 2px rgba(0,0,0,.06),0 8px 24px rgba(40,30,10,.08)';
var escuro='--pl-bg:#0d1117;--pl-card:#161b22;--pl-tx:#eef1f5;--pl-mu:#b4bcc8;--pl-bd:#2c3440;--pl-ch:#1f2630;--pl-ln:#2f3946;--pl-red:#ff4d42;--pl-terra:#6fcf88;--pl-oceanos:#5cc2ff;--pl-espaco:#a99cff;--pl-aventura:#ff9a5c;--pl-historia:#e3bd6e;--pl-ciencia:#f08ac8;--pl-sh:0 1px 2px rgba(0,0,0,.4),0 10px 28px rgba(0,0,0,.35)';
s.textContent=
'.pl{'+claro+'}html[data-tema="escuro"] .pl{'+escuro+'}'+KC+' .pl{'+claro+'}'+KE+' .pl{'+escuro+'}'+
K+' [data-plantao="pagina"]{background:var(--pl-bg)!important;padding:28px 0 64px!important}'+
K+' .pl,'+K+' .pl *{box-sizing:border-box}'+
K+' .pl{color:var(--pl-tx)!important;font-size:16px;line-height:1.55}'+
K+' .pl :where(h2,h3,p,small,time,b){color:inherit!important;background:none}'+
/* faixa ao vivo */
K+' .pl-top{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin:0 0 18px}'+
K+' .pl-live{display:inline-flex;align-items:center;gap:7px;height:28px;box-sizing:border-box;font-weight:800;letter-spacing:.1em;text-transform:uppercase;font-size:10px;line-height:1;color:#fff!important;background:#c8102e!important;border:0;border-radius:999px;padding:0 12px 0 10px}'+
K+' .pl-live i{flex:none;width:7px;height:7px;border-radius:50%;background:#fff;animation:plp 1.6s infinite}'+
'@keyframes plp{0%{box-shadow:0 0 0 0 rgba(255,255,255,.75);opacity:1}50%{opacity:.35}70%{box-shadow:0 0 0 6px rgba(255,255,255,0)}100%{box-shadow:0 0 0 0 rgba(255,255,255,0);opacity:1}}'+
'@media (prefers-reduced-motion:reduce){.pl-live i{animation:none!important}}'+
K+' .pl-meta{color:var(--pl-mu)!important;font-size:14px}'+
K+' .pl-intro{font-size:18px;max-width:760px;margin:0 0 22px;color:var(--pl-tx)!important}'+
/* barra de filtros */
K+' .pl-bar{position:sticky;top:var(--pl-nav,0px);z-index:20;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;padding:10px 0 12px;margin:0 0 18px;background:var(--pl-bg);border-bottom:1px solid var(--pl-bd)}'+
K+' .pl-chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:2px}'+
K+' .pl-chips::-webkit-scrollbar{display:none}'+
K+' .pl-chip{flex:none;display:inline-flex;align-items:center;gap:7px;min-height:40px;padding:8px 14px;border-radius:999px;border:1.5px solid var(--pl-bd);background:var(--pl-card)!important;color:var(--pl-tx)!important;font:600 14px/1 inherit;cursor:pointer;transition:border-color .2s,background .2s}'+
K+' .pl-chip svg{width:18px;height:18px}'+K+' .pl-chip .pl-ci{display:inline-flex;color:var(--c)!important}'+K+' .pl-chip[aria-pressed="true"] .pl-ci{color:inherit!important}'+
K+' .pl-chip em{font-style:normal;font-size:12px;color:var(--pl-mu)!important;font-weight:600}'+
K+' .pl-chip[aria-pressed="true"]{background:var(--pl-tx)!important;color:var(--pl-bg)!important;border-color:var(--pl-tx)}'+
K+' .pl-chip[aria-pressed="true"] em{color:var(--pl-bg)!important;opacity:.8}'+
K+' .pl-chip:focus-visible,'+K+' .pl-lg button:focus-visible,'+K+' .pl a:focus-visible,'+K+' .pl-cp:focus-visible{outline:3px solid var(--pl-oceanos);outline-offset:2px}'+
K+' .pl-lg{display:inline-flex;border:1.5px solid var(--pl-bd);border-radius:10px;overflow:hidden;background:var(--pl-card)}'+
K+' .pl-lg button{min-width:44px;min-height:40px;border:0;background:transparent!important;color:var(--pl-mu)!important;font:700 13px/1 inherit;letter-spacing:.06em;cursor:pointer}'+
K+' .pl-lg button[aria-pressed="true"]{background:var(--pl-tx)!important;color:var(--pl-bg)!important}'+
K+' .pl-lgw{display:flex;align-items:center;gap:8px}'+K+' .pl-lgw small{font-size:12px;color:var(--pl-mu)!important}'+
/* grade */
K+' .pl-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:28px}'+'@media (min-width:1060px){'+K+' .pl-grid{grid-template-columns:minmax(0,1fr) 300px}'+'}'+K+' .pl-old{list-style:none;margin:0;padding:0}'+K+' .pl-old li{margin:0;padding:9px 0;border-top:1px solid var(--pl-bd)}'+K+' .pl-old li:first-child{border-top:0;padding-top:2px}'+K+' .pl-old a{display:block;text-decoration:none!important;color:var(--pl-tx)!important;font-weight:700;font-size:14px;line-height:1.35}'+K+' .pl-old a:hover{color:var(--c)!important;text-decoration:underline!important;text-decoration-color:var(--c)!important}'+K+' .pl-old small{display:flex;align-items:center;gap:6px;font:800 11px/1 inherit;letter-spacing:.08em;text-transform:uppercase;color:var(--c)!important;margin:0 0 4px}'+K+' .pl-old small svg{width:13px;height:13px}'+K+' .pl-old time{font-weight:600;letter-spacing:0;text-transform:none;color:var(--pl-mu)!important}'+
/* destaque */
K+' .pl-hero{position:relative;display:grid;grid-template-columns:minmax(0,1fr);border-radius:16px;overflow:hidden;background:var(--pl-card);box-shadow:var(--pl-sh);border:1px solid var(--pl-bd);margin:0 0 30px}'+
'@media (min-width:760px){'+K+' .pl-hero{grid-template-columns:1.15fr 1fr}}'+
K+' .pl-hero figure{margin:0;position:relative;min-height:220px;background:#0b0f14}'+
K+' .pl-hero img{width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:16/10}'+
K+' .pl-hero .pl-hb{padding:20px 22px 22px;display:flex;flex-direction:column;gap:10px}'+
K+' .pl-hero h2{font-size:clamp(22px,2.6vw,30px);line-height:1.18;margin:0;font-weight:800}'+
K+' .pl-ht{font:700 13px/1 inherit;color:var(--pl-mu)!important;margin:-2px 0 0}'+K+' .pl-flag{position:absolute;top:12px;left:12px;background:var(--pl-red)!important;color:#fff!important;font:800 11px/1 inherit;letter-spacing:.1em;text-transform:uppercase;padding:7px 10px;border-radius:6px}'+
/* Destaque do Plantão (1.0.24) */
K+' .pl-dp{position:relative;display:grid;grid-template-columns:minmax(0,1fr);background:var(--pl-card);border:1px solid var(--pl-bd);border-radius:16px;overflow:hidden;box-shadow:var(--pl-sh);margin:0 0 30px}'+K+' .pl-dp[hidden]{display:none}'+
K+' .pl-dp figure{position:relative;margin:0;aspect-ratio:4/3;background:#0b0f14}'+K+' .pl-dp img{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;display:block}'+
K+' .pl-dpf{position:absolute;top:14px;left:14px;background:#b90000!important;color:#fff!important;font-weight:800;font-size:13px;line-height:1;letter-spacing:.06em;text-transform:uppercase;padding:9px 13px;border-radius:6px}'+
K+' .pl-dpb{padding:22px 20px 24px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:12px}'+K+' .pl-dpb .pl-k{margin:0;font-weight:800;font-size:13px;line-height:1.3}'+
K+' .pl-dp h2{margin:0;font-size:clamp(25px,3vw,42px);line-height:1.14;font-weight:800;color:var(--pl-tx)!important}'+
K+' .pl-dp h2 a{color:var(--pl-tx)!important;text-decoration:none!important}'+K+' .pl-dp h2 a:after{content:"";position:absolute;inset:0;z-index:1}'+K+' .pl-dp h2 a:hover{text-decoration:underline!important;text-decoration-color:#b90000!important;text-decoration-thickness:3px!important;text-underline-offset:5px}'+
K+' .pl-dp:focus-within{outline:3px solid var(--pl-oceanos);outline-offset:3px}'+K+' .pl .pl-dp h2 a:focus-visible{outline:none}'+
K+' .pl-dp p{margin:0;font-size:18px;line-height:1.5;color:var(--pl-tx)!important}'+K+' .pl-dp small{font-size:13px;line-height:1.45;color:var(--pl-mu)!important}'+
K+' .pl-dpc{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:0 22px;border-radius:999px;background:#b90000!important;color:#fff!important;font-weight:700;font-size:16px;line-height:1;transition:background .2s}'+K+' .pl-dp:hover .pl-dpc{background:#8f0000!important}'+
'@media (min-width:900px){'+K+' .pl-dp{grid-template-columns:minmax(0,1.35fr) minmax(0,1fr)}'+K+' .pl-dp figure{aspect-ratio:auto;min-height:480px}'+K+' .pl-dpb{padding:32px 36px;gap:16px}}'+
/* linha do tempo */
K+' .pl-day{display:flex;align-items:center;gap:12px;margin:8px 0 14px;font:800 13px/1 inherit;letter-spacing:.12em;text-transform:uppercase;color:var(--pl-mu)!important}'+
K+' .pl-day:after{content:"";flex:1;height:1px;background:var(--pl-bd)}'+
K+' .pl-tl{list-style:none;margin:0 0 26px;padding:0;position:relative}'+
K+' .pl-tl:before{content:"";position:absolute;left:58px;top:6px;bottom:6px;width:2px;background:var(--pl-ln)}'+
K+' .pl-it{position:relative;display:grid;grid-template-columns:48px minmax(0,1fr);gap:22px;margin:0 0 16px;scroll-margin-top:90px}'+
K+' .pl-it time{font:700 13px/1.2 inherit;color:var(--pl-mu)!important;text-align:right;padding-top:18px;font-variant-numeric:tabular-nums}'+
K+' .pl-dot{position:absolute;left:52px;top:17px;width:14px;height:14px;border-radius:50%;background:var(--pl-bg);border:3px solid var(--c)}'+
K+' .pl-card{background:var(--pl-card);border:1px solid var(--pl-bd);border-radius:12px;padding:16px 18px 14px;box-shadow:var(--pl-sh);transition:box-shadow .25s,transform .25s}'+
K+' .pl-it.pl-alvo .pl-card{box-shadow:0 0 0 3px var(--c),var(--pl-sh)}'+
K+' .pl-k{display:inline-flex;align-items:center;gap:6px;font:800 12px/1 inherit;letter-spacing:.1em;text-transform:uppercase;color:var(--c)!important;margin:0 0 8px}'+
K+' .pl-k svg{width:16px;height:16px}'+
K+' .pl-card h3{font-size:clamp(18px,1.9vw,21px);line-height:1.25;margin:0 0 8px;font-weight:800}'+
K+' .pl-card p,'+K+' .pl-hero p{margin:0 0 8px;font-size:15.5px;color:var(--pl-tx)!important}'+
K+' .pl-card figure{margin:10px 0 10px;border-radius:10px;overflow:hidden;background:#0b0f14}'+
K+' .pl-card figure img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}'+
K+' .pl-gal{position:relative;margin:10px 0;border-radius:10px;overflow:hidden;background:#0b0f14}'+K+' .pl-hero .pl-gal{margin:0;border-radius:0;height:100%}'+'@media (min-width:760px){'+K+' .pl-hero .pl-gal{position:absolute;inset:0}}'+K+' .pl-gtr{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;height:100%;outline:none}'+K+' .pl-gtr::-webkit-scrollbar{display:none}'+K+' .pl-gal .pl-gs{flex:0 0 100%;margin:0;border-radius:0;position:relative;scroll-snap-align:start;background:#0b0f14}'+K+' .pl-gal .pl-gs img{display:block;width:100%;height:100%;aspect-ratio:16/9;object-fit:cover;max-width:none}'+K+' .pl-hero .pl-gal .pl-gs img{aspect-ratio:16/10}'+K+' .pl-gal figcaption{position:absolute;left:0;right:0;bottom:0;padding:18px 10px 6px;font-size:11px;line-height:1.3;color:#fff!important;background:linear-gradient(transparent,rgba(0,0,0,.72));text-shadow:0 1px 2px rgba(0,0,0,.6)}'+K+' .pl .pl-gb{position:absolute;top:50%;transform:translateY(-50%);width:38px;height:38px;border-radius:50%;border:0;background:rgba(0,0,0,.55)!important;color:#fff!important;font:700 22px/1 inherit;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;z-index:2}'+K+' .pl .pl-gb:hover{background:rgba(0,0,0,.8)!important}'+K+' .pl .pl-gb[disabled]{opacity:0;pointer-events:none}'+K+' .pl-gp{left:8px}'+K+' .pl-gn{right:8px}'+K+' .pl-gc{position:absolute;top:8px;right:8px;z-index:2;font:700 12px/1 inherit;color:#fff!important;background:rgba(0,0,0,.55);border-radius:999px;padding:5px 9px}'+K+' .pl-hero .pl-gc{right:auto;left:auto;top:auto;bottom:34px;right:8px}'+K+' .pl .pl-gb:focus-visible{outline:3px solid var(--pl-oceanos);outline-offset:2px}'+
K+' .pl-cr{display:block;font-size:12px;color:var(--pl-mu)!important;margin:4px 0 0}'+
K+' .pl-ft{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:12px 0 0;padding:10px 0 0;border-top:1px dashed var(--pl-bd)}'+
K+' .pl-seal{display:inline-flex;align-items:center;gap:6px;font:700 12.5px/1.2 inherit;color:var(--pl-tx)!important;background:var(--pl-ch)!important;border:1px solid var(--pl-bd);border-radius:999px;padding:6px 11px}'+
K+' .pl-seal b{font-weight:800}'+K+' .pl-seal svg{width:14px;height:14px;color:var(--pl-red)!important}'+
K+' .pl-lic{font-size:12px;color:var(--pl-mu)!important}'+
K+' .pl a.pl-src{margin-left:auto;display:inline-flex;align-items:center;gap:5px;min-height:36px;font:800 14px/1 inherit;color:var(--pl-tx)!important;text-decoration:underline;text-decoration-color:var(--c);text-decoration-thickness:2px;text-underline-offset:4px}'+
K+' .pl a.pl-src:hover{color:var(--c)!important}'+
K+' .pl-cp{min-height:36px;padding:0 12px;gap:6px;border:1px solid var(--pl-bd);border-radius:999px;background:transparent!important;color:var(--pl-tx)!important;font:700 13px/1 inherit;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;transition:background .2s,border-color .2s}'+K+' .pl-cp:hover,'+K+' .pl-cp:focus-visible{background:var(--pl-ch)!important;color:var(--pl-tx)!important;border-color:var(--pl-tx)!important}'+K+' .pl-cp.ok{color:var(--pl-terra)!important;border-color:var(--pl-terra)!important}'+K+' .pl-chip:hover{border-color:var(--pl-tx)!important;background:var(--pl-ch)!important;color:var(--pl-tx)!important}'+K+' .pl-chip[aria-pressed="true"]:hover{background:var(--pl-tx)!important;color:var(--pl-bg)!important}'+K+' .pl-more:hover{background:var(--pl-tx)!important;color:var(--pl-bg)!important}'+K+' .pl-hc{flex:1 1 420px;max-width:none;padding:0;margin:0;background:none}'+K+' .pl-hc{display:flex;justify-content:flex-start}'+K+' .pl-hc .pl-chips{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;gap:6px;max-width:100%}'+K+' .pl-hc .pl-chip{padding:7px 11px;gap:6px}'+'@media (min-width:900px){'+K+' .pg-avex-container-a.pl-hcw{flex-direction:column!important;align-items:stretch!important;flex-wrap:nowrap!important;gap:0!important;padding:0 16px!important;max-width:1472px!important;margin-left:auto!important;margin-right:auto!important}'+K+' .pl-hcw .pg-avex-head-div{margin:0 0 16px!important;width:auto!important;flex:none!important;min-width:0!important;align-self:flex-start!important}'+K+' .pl-hcw .pg-avex-head-title{width:auto!important;min-width:0!important;max-width:none!important;flex:0 0 auto!important;white-space:nowrap}'+K+' .pl-hcw .pg-avex-head-div{justify-content:flex-start!important}'+K+' .pl-hcw .pl-hc{flex:none!important;width:100%!important;min-width:0!important;max-width:100%!important;margin:0 0 22px!important;padding:0!important;align-self:stretch!important}'+K+' .pl-hcw .pl-hc .pl-chips{flex-wrap:nowrap!important;overflow-x:auto!important;justify-content:flex-start!important}}'+'@media (max-width:899px){'+K+' .pg-avex-container-a.pl-hcw{min-width:0!important;max-width:100%!important}'+K+' .pl-hc{flex:1 1 100%!important;width:100%!important;min-width:0!important;max-width:100%!important;justify-content:flex-start;padding:0 16px!important;overflow:hidden!important}'+K+' .pl-hc .pl-chips{flex-wrap:nowrap!important;overflow-x:auto!important;width:100%!important;min-width:0!important;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain;padding-right:16px!important}}'+
K+' .pl-cp svg{width:16px;height:16px}'+K+' .pl button svg,'+K+' .pl button:hover svg,'+K+' .pl button svg *,'+K+' .pl button:hover svg *{color:inherit!important}'+K+' .pl button svg [stroke],'+K+' .pl button:hover svg [stroke]{stroke:currentColor!important}'+K+' .pl button svg [fill="none"],'+K+' .pl button:hover svg [fill="none"]{fill:none!important}'+K+' .pl button svg [fill="currentColor"],'+K+' .pl button:hover svg [fill="currentColor"]{fill:currentColor!important}'+K+' .pl-chip .pl-ci svg,'+K+' .pl-chip:hover .pl-ci svg{color:var(--c)!important}'+K+' .pl-chip[aria-pressed="true"] .pl-ci svg{color:inherit!important}'+
K+' .pl-more{display:block;margin:6px auto 0;min-height:46px;padding:0 22px;border-radius:999px;border:1.5px solid var(--pl-tx);background:transparent!important;color:var(--pl-tx)!important;font:700 15px/1 inherit;cursor:pointer}'+
K+' .pl-empty{padding:28px;border:1px dashed var(--pl-bd);border-radius:12px;color:var(--pl-mu)!important;text-align:center}'+
/* lateral */
K+' .pl-box{background:var(--pl-card);border:1px solid var(--pl-bd);border-radius:14px;padding:18px 18px 16px;margin:0 0 16px}'+
K+' .pl-box h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;margin:0 0 10px;font-weight:800}'+
K+' .pl-box p{font-size:14px;color:var(--pl-mu)!important;margin:0}'+
K+' .pl-info .pl-h2b{margin:18px 0 12px;padding:16px 0 0;border-top:1px solid var(--pl-bd)}'+K+' .pl-src-g{margin:0 0 10px}'+K+' .pl-src-g span{display:flex;align-items:center;gap:6px;font:800 12px/1 inherit;letter-spacing:.08em;text-transform:uppercase;color:var(--c)!important;margin:0 0 4px}'+
K+' .pl-src-g span svg{width:15px;height:15px}'+K+' .pl-src-g small{display:block;font-size:13.5px;color:var(--pl-tx)!important;line-height:1.45}'+
K+' .pl-box a{color:var(--pl-tx)!important;text-decoration:underline;text-underline-offset:3px;font-weight:700;font-size:14px}'+
'@media (max-width:640px){'+K+' .pl-tl:before{left:8px}'+K+' .pl-it{grid-template-columns:minmax(0,1fr);gap:6px;padding-left:28px}'+K+' .pl-it time{text-align:left;padding:0}'+K+' .pl-dot{left:2px;top:2px}'+K+' .pl-card{padding:14px 14px 12px}'+K+' .pl-seal{flex:1 1 100%;justify-content:flex-start}'+K+' .pl a.pl-src{margin-left:auto}'+K+' .pl-intro{font-size:16.5px}'+K+' .pl-lgw small{display:none}}';
s.textContent+=
/* 1.0.29 */
K+' .pl-dp{margin-bottom:20px}'+
K+' .pl-d2s[hidden]{display:none}'+K+' .pl-d2s{margin:0 0 30px}'+
K+' .pl-d2g{display:grid;grid-template-columns:minmax(0,1fr);gap:20px}'+
K+' .pl-d2{position:relative;display:grid;grid-template-columns:minmax(0,1fr);grid-template-rows:auto 1fr;background:var(--pl-card);border:1px solid var(--pl-bd);border-radius:14px;overflow:hidden;box-shadow:var(--pl-sh)}'+
K+' .pl-d2 figure{position:relative;margin:0;aspect-ratio:16/9;background:#0b0f14}'+K+' .pl-d2 img{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;display:block}'+
K+' .pl-d2b{padding:16px 18px 18px;display:flex;flex-direction:column;align-items:flex-start;gap:8px}'+K+' .pl-d2b .pl-k{margin:0;font-weight:800;font-size:12px;line-height:1.3}'+
K+' .pl-d2 h2{margin:0;font-size:clamp(20px,1.7vw,24px);line-height:1.2;font-weight:800;color:var(--pl-tx)!important}'+
K+' .pl-d2 h2 a{color:var(--pl-tx)!important;text-decoration:none!important}'+K+' .pl-d2 h2 a:after{content:"";position:absolute;inset:0;z-index:1}'+K+' .pl-d2 h2 a:hover{text-decoration:underline!important;text-decoration-color:var(--pl-red)!important;text-decoration-thickness:2px!important;text-underline-offset:4px}'+
K+' .pl-d2:focus-within{outline:3px solid var(--pl-oceanos);outline-offset:3px}'+K+' .pl .pl-d2 h2 a:focus-visible{outline:none}'+
K+' .pl-d2 p{margin:0;font-size:15.5px;line-height:1.5;color:var(--pl-tx)!important}'+K+' .pl-d2 small{font-size:12.5px;line-height:1.45;color:var(--pl-mu)!important;margin-top:auto}'+
'@media (min-width:680px){'+K+' .pl-d2g.pl-d2n{grid-template-columns:repeat(2,minmax(0,1fr))}}'+
'@media (min-width:1200px){'+K+' .pl-d2{grid-template-columns:42% minmax(0,1fr);grid-template-rows:minmax(0,1fr)}'+K+' .pl-d2 figure{aspect-ratio:auto;min-height:250px}}'+
K+' .pl a.pl-bt{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:10px 22px;border-radius:999px;border:1.5px solid var(--pl-tx);background:transparent!important;color:var(--pl-tx)!important;font-weight:700;font-size:15px;line-height:1.2;text-align:center;text-decoration:none!important;transition:background .2s}'+
K+' .pl a.pl-bt:hover{background:var(--pl-tx)!important;color:var(--pl-bg)!important}'+
K+' .pl-btl{display:flex;justify-content:center;margin:20px 0 0}'+
K+' .pl-feed{min-width:0}'+K+' .pl-feed>.pl-day:first-child{margin-top:0}'+K+' .pl-hz{margin:0 0 26px;padding:20px}'+K+' .pl-it:focus{outline:none}'+
/* notícias anteriores */
K+' .pl-old-box{margin-bottom:16px}'+K+' .pl-vb{padding:14px 0 0;display:flex}'+K+' .pl .pl-vb a.pl-bt{flex:1}'+
K+' .pl-old a[aria-current]{text-decoration:underline!important;text-decoration-color:var(--c)!important;text-decoration-thickness:2px!important;text-underline-offset:3px}'+
'@media (max-width:1059px){'+K+' .pl-old li:nth-child(n+9){display:none}'+K+' .pl-old a{padding:4px 0;font-size:15px}'+K+' .pl-info{margin-bottom:0}}'+
'@media (min-width:680px) and (max-width:1059px){'+K+' .pl-old{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px}'+K+' .pl-old li:nth-child(2){border-top:0;padding-top:2px}'+K+' .pl-srcs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 28px}}'+
/* computador: a coluna da esquerda manda na altura; a lista rola por dentro */
'@media (min-width:1060px){'+K+' .pl-side{display:flex;flex-direction:column;min-width:0}'+K+' .pl-info{flex:none;margin-bottom:0}'+
K+' .pl-old-box{position:relative;flex:1 1 380px;min-height:380px;padding:0}'+
K+' .pl-old-in{position:absolute;inset:0;display:flex;flex-direction:column;padding:18px 0 16px}'+K+' .pl-old-in>h2{flex:none;padding:0 18px}'+K+' .pl-old-in>p{padding:0 18px}'+K+' .pl-vb{flex:none;margin:0 18px;border-top:1px solid var(--pl-bd)}'+
K+' .pl-rol{flex:1 1 0;min-height:0;overflow:hidden;padding:0 18px}'+K+' .pl-rol .pl-old{height:100%;display:flex;flex-direction:column;justify-content:space-between}'+K+' .pl-rol li{flex:none}'+K+' .pl-rol li[hidden]{display:none}'+
K+' .pl-old-box.pl-curta{flex:none;min-height:0}'+K+' .pl-curta .pl-old-in{position:static}'+K+' .pl-curta .pl-rol{flex:none;overflow:visible}'+K+' .pl-curta .pl-old{display:block;height:auto}'+K+' .pl-curta~.pl-info{position:sticky;top:var(--pl-topo,16px)}'+
K+' .pl-feed>:last-child{margin-bottom:0}'+K+' .pl-tl:last-child>.pl-it:last-child{margin-bottom:0}}'+
K+' .pl section.pl-d2s,'+K+' .pl section.pl-ab{background:transparent!important}'+K+' .pl a.pl-bt,'+K+' .pl .pl-more{border-color:var(--pl-tx)!important}'+K+' .pl-chip,'+K+' .pl-cp,'+K+' .pl a.pl-src{min-height:44px}'+K+' .pl .pl-gb{width:44px;height:44px}'+
/* só destas páginas */
K+' .pl-pag{background:transparent;padding:28px 0 64px;min-height:70vh;max-width:none}'+K+' .pl-pw{max-width:1472px;margin:0 auto;padding:0 16px}'+
K+' .pl-f{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin:0 0 20px}'+K+' .pl-f .pl-chips{gap:8px;margin:0 -2px}'+K+' .pl-fl{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}'+
'@media (min-width:640px){'+K+' .pl-fl{grid-template-columns:minmax(0,1fr) 230px auto;align-items:end}}'+
K+' .pl-fl label{display:block;font-size:13px;font-weight:700;line-height:1.3;color:var(--pl-mu)!important;margin:0 0 5px}'+
K+' .pl-fl input,'+K+' .pl-fl select{display:block;width:100%;height:46px;margin:0;padding:0 14px;border:1.5px solid var(--pl-mu)!important;border-radius:10px;background:var(--pl-card)!important;color:var(--pl-tx)!important;font-family:inherit;font-size:16px;line-height:1.2;box-shadow:none}'+
K+' .pl-fl input::placeholder{color:var(--pl-mu)!important;opacity:1}'+K+' .pl-fl input:focus-visible,'+K+' .pl-fl select:focus-visible,'+K+' .pl a.pl-bt:focus-visible,'+K+' .pl button:focus-visible{outline:3px solid var(--pl-oceanos)!important;outline-offset:2px}'+
K+' .pl-cont{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;min-height:44px;margin:0 0 16px;color:var(--pl-mu)!important;font-weight:600;font-size:15px}'+
K+' .pl-num{color:var(--pl-mu)!important}'+K+' .pl .pl-day{font-size:16px;line-height:1.3}'+
K+' .pl .pl-lim{min-height:44px;padding:0 4px;border:0;background:transparent!important;color:var(--pl-tx)!important;font-family:inherit;font-weight:700;font-size:15px;text-decoration:underline;text-underline-offset:4px;cursor:pointer}'+K+' .pl .pl-lim[hidden]{display:none}'+
K+' .pl-gr{list-style:none;margin:0 0 28px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:12px}'+K+' .pl-gr li{margin:0;display:flex}'+
K+' .pl .pl-gr a{flex:1;display:grid;grid-template-columns:104px minmax(0,1fr);gap:14px;align-items:start;padding:10px;border:1px solid var(--pl-bd);border-radius:12px;background:var(--pl-card)!important;color:var(--pl-tx)!important;text-decoration:none!important;transition:border-color .2s}'+
K+' .pl .pl-gr a:hover{border-color:var(--c)}'+K+' .pl .pl-gr a:hover b{text-decoration:underline;text-decoration-color:var(--c);text-underline-offset:3px}'+
K+' .pl-gr i{display:flex;align-items:center;justify-content:center;width:104px;height:78px;border-radius:8px;overflow:hidden;background:var(--pl-ch);color:var(--c)!important}'+K+' .pl-gr i svg{width:30px;height:30px}'+K+' .pl-gr i img{width:100%;height:100%;object-fit:cover;display:block;max-width:none}'+
K+' .pl-gr small{display:block;font-size:12px;font-weight:700;line-height:1.3;color:var(--c)!important;margin:0 0 4px}'+K+' .pl-gr b{display:block;font-size:15px;line-height:1.32;font-weight:700;color:var(--pl-tx)!important}'+
K+' .pl-dg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,380px),1fr));gap:22px;margin:0 0 28px}'+K+' .pl-dg .pl-d2{grid-template-columns:minmax(0,1fr);grid-template-rows:auto 1fr}'+K+' .pl-dg .pl-d2 figure{aspect-ratio:16/10;min-height:0}'+
K+' .pl-ab{max-width:860px;margin:0 0 34px;scroll-margin-top:90px}'+K+' .pl-ab:focus{outline:none}'+K+' .pl-ab .pl-card{box-shadow:0 0 0 3px var(--c),var(--pl-sh)}'+K+' .pl-ab .pl-btl{justify-content:flex-start;margin:16px 0 0}'+K+' .pl .pl-more[hidden]{display:none}';
document.head.appendChild(s);}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var st={cat:'tudo',per:'',q:'',lg:LG[L],alvo:null},D=[],N=[],PASSO=DEST?12:24,max=PASSO,root=null;
function txt(n){return n.t[st.lg]||n.t[LG[L]]||n.t.en||n.t.pt;}
function hora(d){return d.toLocaleTimeString(LOC[L],{hour:'2-digit',minute:'2-digit'});}
function dia(d){var h=new Date();h.setHours(0,0,0,0);var x=new Date(d);x.setHours(0,0,0,0);var df=Math.round((h-x)/864e5);if(df===0)return T.hoje[L];if(df===1)return T.ontem[L];return d.toLocaleDateString(LOC[L],{weekday:'long',day:'numeric',month:'long'});}
var SEAL='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z" fill="currentColor" opacity=".18"/><path d="m8.5 12 2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var SHARE='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6" cy="12" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="18" cy="19" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8.4 13.3l7.2 4.2M15.6 6.5l-7.2 4.2" stroke="currentColor" stroke-width="2" fill="none"/></svg>';
function gsrc(id,e){return'<img src="'+BASE+'img/'+esc(id)+'-960.webp" srcset="'+BASE+'img/'+esc(id)+'-480.webp 480w,'+BASE+'img/'+esc(id)+'-960.webp 960w" sizes="(min-width:1060px) 640px,100vw" alt="'+e.a+'" loading="'+e.l+'" decoding="async"'+(e.f!=null?' style="object-position:50% '+(+e.f)+'%"':'')+'>';}
function gal(n,cls){var a=esc(txt(n).alt||txt(n).titulo),sl=[{img:n.img,credito:n.img_credito,ilustr:n.img_ilustr,foco:n.foco}].concat(n.galeria),N=sl.length;return'<div class="pl-gal" data-gal><div class="pl-gtr" tabindex="0" role="region" aria-roledescription="carousel" aria-label="'+esc(T.gfotos[L])+': '+a+'">'+sl.map(function(g,i){return'<figure class="pl-gs" aria-label="'+(i+1)+'/'+N+'">'+gsrc(g.img,{a:a,l:(cls&&!i)?'eager':'lazy',f:g.foco})+(g.credito?'<figcaption>'+esc((g.ilustr?T.imgi:T.img)[L]+g.credito)+'</figcaption>':'')+'</figure>';}).join('')+'</div>'+'<button type="button" class="pl-gb pl-gp" aria-label="'+esc(T.gant[L])+'" disabled>‹</button><button type="button" class="pl-gb pl-gn" aria-label="'+esc(T.gprox[L])+'">›</button><span class="pl-gc" aria-hidden="true">1/'+N+'</span></div>';}
function img(n,cls){if(!n.img)return'';if(n.galeria&&n.galeria.length)return gal(n,cls);var a=esc(txt(n).alt||txt(n).titulo);return'<figure><img src="'+BASE+'img/'+esc(n.img)+'-960.webp" srcset="'+BASE+'img/'+esc(n.img)+'-480.webp 480w,'+BASE+'img/'+esc(n.img)+'-960.webp 960w" sizes="(min-width:1060px) 640px,100vw" alt="'+a+'" loading="'+(cls?'eager':'lazy')+'" decoding="async"'+(n.foco!=null?' style="object-position:50% '+(+n.foco)+'%"':'')+'></figure>';}
function rodape(n){var x=txt(n);return'<div class="pl-ft"><span class="pl-seal">'+SEAL+'<span>'+esc(T.selo[L])+'<b>'+esc(L&&n.int?String(n.fonte).replace('Linha do tempo',['','Timeline','Línea del tiempo','Chronologie'][L]).replace('Neste dia',['','On this day','Este día','Ce jour-là'][L]):n.fonte)+'</b></span></span><span class="pl-lic">'+esc((T.lic[n.lic]||T.lic.com)[L])+(n.img_credito&&!(n.galeria&&n.galeria.length)?' · '+esc((n.img_ilustr?T.imgi:T.img)[L]+n.img_credito):'')+'</span>'+
'<button type="button" class="pl-cp" data-id="'+esc(n.id)+'">'+SHARE+'<span>'+esc(T.copiar[L])+'</span></button>'+
(n.int&&/^\/[^\/]/.test(n.link)?'<a class="pl-src" href="'+esc((L?'/'+LG[L]:'')+n.link)+'">'+esc((T.ver[n.int]||T.ver.nd)[L])+' <span aria-hidden="true">→</span></a></div>':'<a class="pl-src" href="'+esc(n.link)+'" target="_blank" rel="noopener" hreflang="'+esc(n.lang_fonte||'en')+'">'+esc(T.fonte[L])+' <span aria-hidden="true">↗</span></a></div>');}
function corpo(n){var x=txt(n);return(x.resumo||[]).map(function(p){return'<p>'+esc(p)+'</p>';}).join('');}
function kick(n){return'<span class="pl-k">'+ICO[n.cat]+esc(T.cat[n.cat][L])+'</span>';}
var ALN=null;
function alinha(id){if(ALN)ALN();var vivo=true,t0=Date.now(),ro=null,iv=0,ev=['wheel','touchstart','pointerdown','keydown'];
function fim(){if(!vivo)return;vivo=false;ALN=null;clearInterval(iv);if(ro)ro.disconnect();ev.forEach(function(n){removeEventListener(n,fim,true);});}
function vai(){if(!vivo)return;if(Date.now()-t0>12000)return fim();var e=document.getElementById(id);if(!e)return;var m=0;document.querySelectorAll('.menu-topbar,.wn-bar,.w-nav,header,nav').forEach(function(x){var c=getComputedStyle(x);if(c.position!=='fixed'&&c.position!=='sticky')return;var r=x.getBoundingClientRect();if(r.top<=1&&r.bottom>m&&r.bottom<160&&r.height>0&&c.visibility!=='hidden')m=r.bottom;});var d=e.getBoundingClientRect().top-m-14;if(Math.abs(d)>2)window.scrollTo({top:Math.max(0,scrollY+d),behavior:'instant'});}
ALN=fim;setTimeout(function(){if(vivo)ev.forEach(function(n){addEventListener(n,fim,{capture:true,passive:true});});},0);
if('ResizeObserver' in window){ro=new ResizeObserver(function(){requestAnimationFrame(vai);});ro.observe(document.body);}
iv=setInterval(vai,250);vai();}
function gIdx(tr){return Math.round(tr.scrollLeft/Math.max(1,tr.clientWidth));}
function gAtu(g){var tr=g.querySelector('.pl-gtr'),n=tr.children.length,i=Math.min(n-1,gIdx(tr));g.querySelector('.pl-gc').textContent=(i+1)+'/'+n;g.querySelector('.pl-gp').disabled=i<=0;g.querySelector('.pl-gn').disabled=i>=n-1;}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.pl-gb');if(!b)return;var g=b.closest('.pl-gal'),tr=g.querySelector('.pl-gtr');e.preventDefault();e.stopPropagation();tr.scrollTo({left:(gIdx(tr)+(b.classList.contains('pl-gn')?1:-1))*tr.clientWidth,behavior:'smooth'});},true);
document.addEventListener('scroll',function(e){var t=e.target;if(t&&t.classList&&t.classList.contains('pl-gtr')){clearTimeout(t._gt);t._gt=setTimeout(function(){gAtu(t.parentNode);},60);}},true);
document.addEventListener('keydown',function(e){var t=e.target;if(!t.classList||!t.classList.contains('pl-gtr'))return;if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();t.scrollTo({left:(gIdx(t)+(e.key==='ArrowRight'?1:-1))*t.clientWidth,behavior:'smooth'});}});

/* filtros */
function limpo(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
function ym(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2);}
function prep(x){x._d=new Date(x.data);x._c=x.cats||[x.cat];var a=txt(x);x._t=limpo([a.titulo,[].concat(a.resumo||[]).join(' '),a.assunto,x.fonte].join(' ')+' '+x._c.map(function(c){return T.cat[c]?T.cat[c][L]:'';}).join(' '));}
function passa(x,semCat){if(!semCat&&st.cat!=='tudo'&&x._c.indexOf(st.cat)<0)return false;if(/^\d{1,2}$/.test(st.per)){if(Date.now()-x._d>+st.per*864e5)return false;}else if(st.per&&ym(x._d).indexOf(st.per)!==0)return false;
return!st.q||limpo(st.q).split(/\s+/).every(function(p){return x._t.indexOf(p)>=0;});}
function periodos(){var ms=[],as=[];D.forEach(function(x){var k=ym(x._d),a=k.slice(0,4);if(ms.indexOf(k)<0)ms.push(k);if(as.indexOf(a)<0)as.push(a);});var o=[['',U.sempre[L]],['7',U.d7[L]],['30',U.d30[L]]];
as.forEach(function(a){o.push([a,a]);ms.forEach(function(k){if(k.slice(0,4)===a){var t=new Date(+a,+k.slice(5)-1,15).toLocaleDateString(LOC[L],{month:'long',year:'numeric'});o.push([k,t.charAt(0).toUpperCase()+t.slice(1)]);}});});return o;}
function cartaoD(d){var x=txt(d),c=T.cat[d._c[0]]?d._c[0]:'terra';return'<article class="pl-d2" style="--c:var(--pl-'+c+')"><figure><img src="'+esc(d.foto)+'-800.webp" srcset="'+esc(d.foto)+'-800.webp 800w,'+esc(d.foto)+'-1600.webp 1600w" sizes="(min-width:1240px) 465px,(min-width:820px) 50vw,100vw" width="1600" height="1200" alt="'+esc(x.alt)+'" style="object-position:'+esc(d.foco||'50% 50%')+'" loading="lazy" decoding="async"></figure><div class="pl-d2b"><span class="pl-k">'+ICO[c]+esc(x.assunto)+'</span><h2><a href="'+esc(PRE+'/news-features/'+d.slug)+'">'+esc(x.titulo)+'</a></h2><p>'+esc(x.resumo)+'</p><small><time datetime="'+esc(d.data)+'">'+esc(d._d.toLocaleDateString(LOC[L],{day:'numeric',month:'long',year:'numeric',timeZone:'America/Sao_Paulo'}))+'</time>'+(d.revisor?' · '+esc(T.dprev[L]+d.revisor):'')+'<br>'+esc(x.credito)+'</small></div></article>';}
function titDia(d){var t=dia(d);return d.getFullYear()!==new Date().getFullYear()&&t!==T.ontem[L]?t+' · '+d.getFullYear():t;}
function cartaoN(n){return'<li style="--c:var(--pl-'+n.cat+')"><a href="#n-'+esc(n.id)+'"><i aria-hidden="true">'+(n.img?'<img src="'+BASE+'img/'+esc(n.img)+'-480.webp" alt="" width="104" height="78" loading="lazy" decoding="async"'+(n.foco!=null?' style="object-position:50% '+(+n.foco)+'%"':'')+'>':ICO[n.cat])+'</i><span><small>'+esc(T.cat[n.cat][L])+' · '+esc(hora(n._d))+'</small><b>'+esc(txt(n).titulo)+'</b></span></a></li>';}
function aberta(){var n=N.filter(function(x){return x.id===st.alvo;})[0];if(!n)return'';return'<section class="pl-ab" id="n-'+esc(n.id)+'" style="--c:var(--pl-'+n.cat+')"><h2 class="pl-day">'+esc(titDia(n._d))+' · '+esc(hora(n._d))+'</h2><article class="pl-card" lang="'+LG[L]+'">'+kick(n)+'<h3>'+esc(txt(n).titulo)+'</h3>'+img(n,1)+corpo(n)+rodape(n)+'</article><div class="pl-btl"><a class="pl-bt" href="#lista"><span aria-hidden="true">×</span> '+esc(U.fecha[L])+'</a></div></section>';}
function desenha(){var v=D.filter(function(x){return passa(x);}),h='',ult='';
root.querySelector('.pl-ab0').innerHTML=st.alvo?aberta():'';
if(!v.length)h='<div class="pl-empty">'+esc(U.nada[L])+'</div>';
else if(DEST)h='<div class="pl-dg">'+v.slice(0,max).map(cartaoD).join('')+'</div>';
else{v.slice(0,max).forEach(function(n){var dd=titDia(n._d);if(dd!==ult){h+=(ult?'</ul>':'')+'<h2 class="pl-day">'+esc(dd)+'</h2><ul class="pl-gr">';ult=dd;}h+=cartaoN(n);});h+='</ul>';}
root.querySelector('.pl-res').innerHTML=h;root.querySelector('.pl-num').textContent=v.length===1?U.res[L][0]:U.res[L][1].replace('{n}',v.length);
root.querySelector('.pl-more').hidden=v.length<=max;root.querySelector('.pl-lim').hidden=st.cat==='tudo'&&!st.per&&!st.q;
root.querySelectorAll('.pl-chip').forEach(function(b){var c=b.getAttribute('data-c');b.setAttribute('aria-pressed',c===st.cat?'true':'false');b.querySelector('em').textContent=D.filter(function(x){return passa(x,1)&&(c==='tudo'||x._c.indexOf(c)>=0);}).length;});}
function guarda(){var u=new URL(location.href);[['cat',st.cat==='tudo'?'':st.cat],['per',st.per],['q',st.q]].forEach(function(p){if(p[1])u.searchParams.set(p[0],p[1]);else u.searchParams.delete(p[0]);});if(/^#n-/.test(u.hash))u.hash='';history.replaceState(null,'',u);st.alvo=null;max=PASSO;desenha();}
function rota(ini){if(DEST)return desenha();var hs=location.hash,id='';if(/^#n-/.test(hs)){id=hs.slice(3);try{id=decodeURIComponent(id);}catch(e){}}st.alvo=N.some(function(n){return n.id===id;})?id:null;desenha();
var al=st.alvo?'n-'+st.alvo:hs==='#lista'?'lista':'';if(!al){if(ALN)ALN();return;}var el=document.getElementById(al);if(ini!==1){el.setAttribute('tabindex','-1');el.focus({preventScroll:true});}alinha(al);}
function monta(){var q=new URLSearchParams(location.search),c=q.get('cat'),ps=periodos(),pe=q.get('per')||'';if(CATS.indexOf(c)>=0)st.cat=c;if(ps.some(function(p){return p[0]===pe;}))st.per=pe;st.q=(q.get('q')||'').slice(0,80);
root.innerHTML='<div class="pl-pw"><div class="pl-f" role="search"><div class="pl-chips" role="group" aria-label="'+esc(T.filtrar[L])+'"><button type="button" class="pl-chip" data-c="tudo">'+esc(T.todas[L])+' <em></em></button>'+CATS.map(function(c){return'<button type="button" class="pl-chip" data-c="'+c+'" style="--c:var(--pl-'+c+')"><span class="pl-ci">'+ICO[c]+'</span>'+esc(T.cat[c][L])+' <em></em></button>';}).join('')+'</div>'+
'<div class="pl-fl"><div><label for="pl-q">'+esc(U.busca[L])+'</label><input id="pl-q" type="search" autocomplete="off" maxlength="80" placeholder="'+esc(U.bex[L])+'"></div><div><label for="pl-per">'+esc(U.per[L])+'</label><select id="pl-per">'+ps.map(function(p){return'<option value="'+p[0]+'">'+esc(p[1])+'</option>';}).join('')+'</select></div><a class="pl-bt" href="'+PRE+'/news-now"><span aria-hidden="true">←</span> '+esc(U.volta[L])+'</a></div></div>'+
'<div class="pl-ab0"></div><div class="pl-cont" id="lista"><span class="pl-num" role="status"></span><button type="button" class="pl-lim">'+esc(U.limpa[L])+'</button></div><div class="pl-res"></div><button type="button" class="pl-more">'+esc(U.mais[L])+'</button></div>';
var iq=root.querySelector('#pl-q'),ip=root.querySelector('#pl-per'),tq=0;iq.value=st.q;ip.value=st.per;
iq.addEventListener('input',function(){clearTimeout(tq);tq=setTimeout(function(){st.q=iq.value.trim();guarda();},220);});ip.addEventListener('change',function(){st.per=ip.value;guarda();});
root.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(a&&a.getAttribute('href')===location.hash){e.preventDefault();rota();return;}var b=e.target.closest('button');if(!b)return;
if(b.classList.contains('pl-chip')){st.cat=b.getAttribute('data-c');guarda();}
else if(b.classList.contains('pl-lim')){st.cat='tudo';st.per='';st.q='';iq.value='';ip.value='';guarda();iq.focus();}
else if(b.classList.contains('pl-more')){var k=max;max+=PASSO;desenha();var p=root.querySelectorAll('.pl-res a')[k];if(p)p.focus({preventScroll:true});}
else if(b.classList.contains('pl-cp')){var id=b.getAttribute('data-id'),n=N.filter(function(x){return x.id===id;})[0],u='https://was-mapa-dados.albertoandrich.workers.dev/v1/c/'+encodeURIComponent(id)+'?l='+LG[L]+(/webflow\.io$/.test(location.hostname)?'&e=1':''),sp=b.querySelector('span'),ti=n?txt(n).titulo:document.title;
var ok=function(){b.classList.add('ok');sp.textContent=T.copiado[L];setTimeout(function(){b.classList.remove('ok');sp.textContent=T.copiar[L];},2500);};if(navigator.share)navigator.share({title:ti,text:ti+' · '+T.h1[L],url:u}).catch(function(){});else try{navigator.clipboard.writeText(u).then(ok,function(){prompt('',u);});}catch(x){prompt('',u);}}});
rota(1);if(!DEST)addEventListener('hashchange',rota);}
function iniciar(){css();root=document.createElement('div');root.id=DEST?'was-destaques-plantao':'was-noticias-plantao';root.className='pl pl-pag';
var h=document.querySelector('header.pg-avex-section')||document.querySelector('.pg-avex-section');if(h&&h.parentNode)h.parentNode.insertBefore(root,h.nextSibling);else{var mn=document.querySelector('main')||document.body;mn.insertBefore(root,mn.firstChild);}
fetch(BASE+(DEST?'destaques-1.json':'notas.json')+'?h='+Math.floor(Date.now()/36e5),{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(x){
N=(DEST?x.destaques||[]:x.notas||[]).filter(function(i){return i&&i.t&&(DEST?i.slug&&i.noAr!==false&&i.t[LG[L]]:CATS.indexOf(i.cat)>=0);});N.forEach(prep);N.sort(function(a,b){return b._d-a._d;});D=DEST?N:N.filter(function(n){return dia(n._d)!==T.hoje[L];});if(!N.length)throw 0;monta();})
.catch(function(){root.innerHTML='<div class="pl-pw"><div class="pl-empty">'+esc(U.erro[L])+'</div><div class="pl-btl"><a class="pl-bt" href="'+PRE+'/news-now"><span aria-hidden="true">←</span> '+esc(U.volta[L])+'</a></div></div>';});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
