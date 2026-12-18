/* Alerta WAS 1.1.4 (18/12/2026 14h38): = 1.1.3 + 2 correções vistas no espelho:
   1) cards e níveis escondidos pelos filtros continuavam na tela (o display:flex do card vencia o atributo hidden; vinha desde a 1.1.0): regra .aw [hidden]{display:none!important};
   2) quem digitava antes de os dados dos países chegarem via "Nenhum país com esse nome": agora as sugestões aparecem quando os dados chegam.
   Desfazer: no rodapé da página /alerta-was, voltar para alerta-was-1.1.3.js. */
/* Alerta WAS 1.1.3 (18/12/2026 14h40, pedido do Alberto 14h09): = 1.1.2 + busca por país e continente na página /alerta-was.
   - Botões de continente (Todos, África, América do Sul, América do Norte e Central, Europa, Ásia, Oceania, Antártica) filtram a lista e as sugestões.
   - Um campo "Busque um país" com sugestões enquanto digita (combobox ARIA): nomes nas 4 línguas, sem acento, código ISO e apelidos (EUA, Inglaterra, Holanda…).
     O texto digitado continua filtrando os cards como antes (lugar, vulcão…).
   - Escolhido o país: quadro com bandeira, nome, número de alertas e nível máximo; sem alerta, "Nenhum alerta para X agora", com a hora da última atualização;
     nos dois casos, links para os destinos da WAS no país. Endereço compartilhável ?pais=BR (ISO alfa-2); o ?p= antigo continua valendo.
   - Dados novos: paises-busca.json (continentes e destinos por país; gerador ferramentas/alerta/gerar_paises_busca.py). Transcontinentais nos dois continentes.
   Desfazer: no rodapé da página /alerta-was, voltar para alerta-was-1.1.2.js. */
/* Alerta WAS 1.1.2 (18/12/2026 14h03): = 1.1.1 + fundo próprio da seção da lista na página /alerta-was ([data-alerta="pagina"]): claro #e9e4d8, escuro #0d1117, com a regra de 3 IDs; com o tema claro escolhido no botão, a seção ficava com fundo preto e o título escuro quase sumia. Desfazer: voltar para a 1.1.1.
   Alerta WAS 1.1.1 (18/12/2026 13h58): = 1.1.0 + o triângulo de atenção entra NO LUGAR da imagem da montanha (troca o src da imagem por um SVG), com o mesmo tamanho e posição; na 1.1.0 ele saía gigante, fora do quadrado vermelho. Desfazer: voltar para a 1.1.0 ou a 1.0.9.
   Alerta WAS 1.1.0 (18/12/2026 13h50, pedido do Alberto 13h29): = 1.0.9 +
   1) no alto da página /alerta-was, o ícone herdado dos Recordes (montanha com bandeira) vira o símbolo de atenção (triângulo com exclamação);
   2) a lista da página fica separada por nível (máximo, médio, mínimo), cada um com faixa, título, contagem e explicação; filtros e busca escondem o nível vazio;
   3) minimapas novos (pasta mapas2, gerador ferramentas/alerta/gerar_mapas2.py): o país um pouco à esquerda e abaixo, e no alto à direita um minimapa do continente com o país marcado;
   4) as bandeiras passam para o canto de baixo à direita (o país agora fica mais à esquerda).
   Desfazer: no rodapé da página e nos scripts registrados, voltar para a 1.0.9 (as pastas mapas e mapas2 ficam). */
/* Alerta WAS 1.0.9 (18/12/2026 00h40, pedido do Alberto 23h13): = 1.0.7 + troca do texto de abertura e da nota de rodape herdados da pagina de Recordes mais robusta: acha o bloco logo abaixo do cabecalho e tenta de novo por ate 10 s (o botao Compartilhar e criado depois pelo livros-1.3.0.js, e a 1.0.7 desistia antes; ficava o texto dos Recordes). Desfazer: voltar a 1.0.7. (A 1.0.8 tentou so uma vez e falhou no celular.)
   Alerta WAS 1.0.7 (17/12/2026): = 1.0.5 + regras do minimapa e do nivel com prioridade maior que as do passe automatico do tema claro (a 1.0.6 usou a classe was-tema-solto, que e do botao do tema, e quebrou o layout): o tema pintava de #1a1d21 o mar e a terra claros do minimapa; texto do nivel medio/minimo com cor de contraste no claro. */
/* Alerta WAS 1.0.5 (17/12/2026 23h25) = 1.0.4 + cores do minimapa por tema sem variáveis CSS (os primeiros cards saíam com as cores do tema escuro no claro) e minimapas desenhados só depois do load da página. Desfazer: voltar a 1.0.4.
   Alerta WAS 1.0.4 (17/12/2026 23h10) = 1.0.3 + cores do minimapa à prova de outros estilos do site (classes aw-o, aw-l, aw-k, aw-r e !important): na 1.0.3 o mar e as terras saíam escuros no tema claro. Desfazer: voltar a 1.0.3.
   Alerta WAS 1.0.3 (17/12/2026 23h00, pedido do Alberto 21h45): seção "Alerta WAS" na Home com 6 cards, logo antes da Linha do tempo
   (no lugar da faixa curta no alto do Radar), e cards novos na página /alerta-was. Cada card: minimapa do país (Natural Earth),
   bandeira (flagcdn.com), 3 barrinhas de gravidade como as do Radar (nível mínimo, médio, máximo), tipo, data, texto e fontes.
   Mantém o que a 1.0.2 fazia: ⚠ nos links de destinos de países com aviso e caixa de alerta na página do destino (agora com o nome do país).
   Dados (mesma pasta): alertas.json (a cada 3 horas, GitHub Actions), mapas/<iso>.svg, mapas/mundo.svg, bandeiras/<iso>.png,
   paises-geo.json e destinos-paises.json. Desfazer: voltar a página e os scripts registrados para 1.0.2 (e o rodapé da página para 1.0.1). */
(function(){
if(window.__wasAlerta14)return;window.__wasAlerta14=1;window.__wasAlerta13=1;window.__wasAlerta12=1;window.__wasAlerta11=1;window.__wasAlerta10=1;window.__wasAlerta9=1;window.__wasAlerta8=1;window.__wasAlerta7=1;window.__wasAlerta6=1;window.__wasAlerta5=1;window.__wasAlerta4=1;window.__wasAlerta3=1;window.__wasAlerta=1;window.__wasAlerta2=1;
var SRC=(document.currentScript&&document.currentScript.src)||'';
if(!/alerta-was-/.test(SRC)){var ss=document.querySelectorAll('script[src*="alerta-was-1.1.2"]');if(ss.length)SRC=ss[ss.length-1].src;}
var BASE=/alerta-was-/.test(SRC)?SRC.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/alerta/';
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
var LOC=['pt-BR','en-GB','es-ES','fr-FR'][L];
var T={
h1:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
kick:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
h2:['Antes de embarcar, confira duas vezes','Before you set off, check twice','Antes de embarcar, compruébelo dos veces','Avant de partir, vérifiez deux fois'],
h2home:['Onde o viajante precisa de cuidado extra agora','Where travellers need extra care right now','Dónde el viajero necesita un cuidado extra ahora','Là où le voyageur doit redoubler de prudence en ce moment'],
inhome:['Conflitos, avisos de viagem, terremotos, vulcões, furacões e epidemias, reunidos de fontes oficiais e atualizados várias vezes por dia.','Conflicts, travel advisories, earthquakes, volcanoes, hurricanes and epidemics, gathered from official sources and updated several times a day.','Conflictos, avisos de viaje, terremotos, volcanes, huracanes y epidemias, reunidos de fuentes oficiales y actualizados varias veces al día.','Conflits, avis aux voyageurs, séismes, volcans, ouragans et épidémies, réunis à partir de sources officielles et mis à jour plusieurs fois par jour.'],
intro:['Guerras e conflitos, avisos de viagem de governos, terremotos, vulcões, furacões, inundações e epidemias: os lugares onde o viajante precisa de cuidado extra agora. A lista se atualiza sozinha várias vezes por dia, a partir de fontes oficiais, e cada alerta traz o link da fonte.',
 'Wars and conflicts, government travel advisories, earthquakes, volcanoes, hurricanes, floods and epidemics: the places where travellers need extra care right now. The list updates itself several times a day from official sources, and every alert links to its source.',
 'Guerras y conflictos, avisos de viaje de gobiernos, terremotos, volcanes, huracanes, inundaciones y epidemias: los lugares donde el viajero necesita un cuidado extra ahora. La lista se actualiza sola varias veces al día a partir de fuentes oficiales, y cada alerta lleva el enlace de su fuente.',
 'Guerres et conflits, avis aux voyageurs des gouvernements, séismes, volcans, ouragans, inondations et épidémies : les endroits où le voyageur doit redoubler de prudence en ce moment. La liste se met à jour d’elle-même plusieurs fois par jour à partir de sources officielles, et chaque alerte renvoie à sa source.'],
aviso:['A WAS não substitui os avisos oficiais. Antes de viajar, confira sempre o governo do seu país, as autoridades locais e um serviço de saúde do viajante.',
 'WAS does not replace official advice. Before travelling, always check your own government, the local authorities and a travel health service.',
 'La WAS no sustituye los avisos oficiales. Antes de viajar, consulte siempre al gobierno de su país, a las autoridades locales y a un servicio de salud del viajero.',
 'La WAS ne remplace pas les avis officiels. Avant de partir, consultez toujours le gouvernement de votre pays, les autorités locales et un service de santé du voyageur.'],
atual:['Atualizado em ','Updated ','Actualizado el ','Mis à jour le '],
todos:['Todos','All','Todos','Tous'],
busca:['Buscar país ou lugar','Search a country or place','Buscar país o lugar','Chercher un pays ou un lieu'],
nada:['Nenhum alerta com esse filtro.','No alerts match this filter.','Ninguna alerta con ese filtro.','Aucune alerte pour ce filtre.'],
fonte:['Fonte','Source','Fuente','Source'],fontes:['Fontes','Sources','Fuentes','Sources'],
rev:['Texto revisado pela WAS','Text reviewed by WAS','Texto revisado por la WAS','Texte relu par la WAS'],
auto:['Texto automático, a partir da fonte oficial','Automatic text, from the official source','Texto automático, a partir de la fuente oficial','Texte automatique, d’après la source officielle'],
nvt:[['','Nível mínimo','Nível médio','Nível máximo'],['','Lowest level','Medium level','Highest level'],['','Nivel mínimo','Nivel medio','Nivel máximo'],['','Niveau minimal','Niveau moyen','Niveau maximal']],
nvd:[['','Situações para acompanhar: vulcões em atividade e tempestades tropicais.','Cuidado redobrado: governos pedem para reconsiderar a viagem ou evitar partes do país, alertas laranja de desastre, furacões e surtos notificados pela OMS.','Perigo alto: governos pedem que não se viaje (nível 4 de 4), alertas vermelhos de desastre e terremotos muito fortes.'],
 ['','Situations to watch: active volcanoes and tropical storms.','Extra care: governments advise reconsidering travel or avoiding parts of the country, orange disaster alerts, hurricanes and outbreaks reported by the WHO.','High danger: governments advise against all travel (level 4 of 4), red disaster alerts and very strong earthquakes.'],
 ['','Situaciones a seguir: volcanes en actividad y tormentas tropicales.','Cuidado redoblado: los gobiernos piden reconsiderar el viaje o evitar partes del país, alertas naranjas de desastre, huracanes y brotes notificados por la OMS.','Peligro alto: los gobiernos piden no viajar (nivel 4 de 4), alertas rojas de desastre y terremotos muy fuertes.'],
 ['','Situations à suivre : volcans en activité et tempêtes tropicales.','Prudence accrue : les gouvernements conseillent de reconsidérer le voyage ou d’éviter certaines régions du pays, alertes orange de catastrophe, ouragans et épidémies signalées par l’OMS.','Danger élevé : les gouvernements déconseillent tout voyage (niveau 4 sur 4), alertes rouges de catastrophe et séismes très forts.']],
nv:[['','Nível mínimo','Nível médio','Nível máximo'],['','Low level','Medium level','Highest level'],['','Nivel mínimo','Nivel medio','Nivel máximo'],['','Niveau minimal','Niveau moyen','Niveau maximal']],
gravidade:['Gravidade do alerta','Alert severity','Gravedad de la alerta','Gravité de l’alerte'],
ver:['Ver todos os alertas','See all alerts','Ver todas las alertas','Voir toutes les alertes'],
vermais:['Ver o alerta','See the alert','Ver la alerta','Voir l’alerte'],
marca:['Há aviso de viagem ou alerta para este país. Confira antes de ir.','There is a travel advisory or alert for this country. Check before you go.','Hay un aviso de viaje o una alerta para este país. Compruébelo antes de ir.','Il existe un avis aux voyageurs ou une alerte pour ce pays. Vérifiez avant de partir.'],
caixa:['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
vejap:['Veja os alertas deste país','See the alerts for this country','Vea las alertas de este país','Voir les alertes de ce pays'],
creditos:['Mapas: WAS, sobre Natural Earth (domínio público). Bandeiras: Flagpedia (flagcdn.com).','Maps: WAS, based on Natural Earth (public domain). Flags: Flagpedia (flagcdn.com).','Mapas: WAS, sobre Natural Earth (dominio público). Banderas: Flagpedia (flagcdn.com).','Cartes : WAS, d’après Natural Earth (domaine public). Drapeaux : Flagpedia (flagcdn.com).'],
erro:['Não foi possível carregar os alertas agora. Tente de novo em alguns minutos.','The alerts could not be loaded right now. Please try again in a few minutes.','No se pudieron cargar las alertas ahora. Inténtelo de nuevo en unos minutos.','Impossible de charger les alertes pour le moment. Réessayez dans quelques minutes.']
};
var T2={
bp:['Busque um país','Search for a country','Busque un país','Cherchez un pays'],
bpd:['Escolha um continente ou digite o nome de um país (ou de um lugar).','Pick a continent or type the name of a country (or a place).','Elija un continente o escriba el nombre de un país (o de un lugar).','Choisissez un continent ou tapez le nom d’un pays (ou d’un lieu).'],
ct:['Continente','Continent','Continente','Continent'],
sug:['Sugestões de países','Country suggestions','Sugerencias de países','Suggestions de pays'],
limpar:['Limpar','Clear','Borrar','Effacer'],
um:['1 alerta para ','1 alert for ','1 alerta para ','1 alerte pour '],
n:[' alertas para ',' alerts for ',' alertas para ',' alertes pour '],
max:['Nível mais alto: ','Highest level: ','Nivel más alto: ','Niveau le plus élevé : '],
sem:['Nenhum alerta para %s agora.','No alerts for %s right now.','Ninguna alerta para %s ahora.','Aucune alerte pour %s en ce moment.'],
semd:['Mesmo assim, confira o governo do seu país antes de viajar. Última atualização da lista: ','Even so, check your own government before travelling. List last updated: ','Aun así, consulte al gobierno de su país antes de viajar. Última actualización de la lista: ','Vérifiez tout de même auprès de votre gouvernement avant de partir. Dernière mise à jour de la liste : '],
dest:['Destinos da WAS neste país: ','WAS destinations in this country: ','Destinos de la WAS en este país: ','Destinations WAS dans ce pays : '],
nadap:['Nenhum país com esse nome.','No country by that name.','Ningún país con ese nombre.','Aucun pays de ce nom.']};
var CTS=[['','Todos','All','Todos','Tous'],['af','África','Africa','África','Afrique'],['sa','América do Sul','South America','América del Sur','Amérique du Sud'],['na','América do Norte e Central','North and Central America','América del Norte y Central','Amérique du Nord et centrale'],['eu','Europa','Europe','Europa','Europe'],['as','Ásia','Asia','Asia','Asie'],['oc','Oceania','Oceania','Oceanía','Océanie'],['an','Antártica','Antarctica','Antártida','Antarctique']];
var APEL={us:'eua usa estados unidos america united states eeuu etats-unis',gb:'reino unido inglaterra escocia pais de gales irlanda do norte uk gra-bretanha gran bretana grande-bretagne britain england scotland wales angleterre ecosse',nl:'holanda paises baixos holland netherlands pays-bas hollande',kr:'coreia do sul corea del sur south korea coree du sud',kp:'coreia do norte north korea corea del norte coree du nord',cz:'tchequia republica tcheca chequia czech czechia tcheque',mm:'birmania burma myanmar birmanie',ci:'costa do marfim ivory coast cote divoire costa de marfil',sz:'suazilandia swaziland eswatini',mk:'macedonia macedonia do norte north macedonia',tl:'timor leste east timor timor oriental',cd:'congo kinshasa rdc drc republica democratica do congo zaire',cg:'congo brazzaville',ae:'emirados dubai abu dhabi uae eau',ru:'russia russie rusia',cn:'china chine',va:'vaticano vatican',tr:'turquia turkey turkiye turquie',ps:'palestina gaza cisjordania west bank',xk:'kosovo',bo:'bolivia',ve:'venezuela',ir:'ira persia iran',sy:'siria syria syrie',la:'laos',vn:'vietna vietnam viet nam',ba:'bosnia',cv:'cabo verde cape verde',st:'sao tome',kn:'sao cristovao saint kitts',lc:'santa lucia saint lucia',vc:'sao vicente saint vincent',fo:'faroe feroe',gl:'groenlandia greenland',pf:'taiti tahiti polinesia',aq:'antartida antartica antarctica polo sul south pole',mf:'sao martinho saint martin',sx:'sint maarten',bl:'sao bartolomeu saint barthelemy st barths',bq:'bonaire saba santo eustaquio sint eustatius',tw:'taiwan formosa',hk:'hong kong',mo:'macau macao'};
var TIPOS={conflito:['Conflitos e avisos de viagem','Conflicts and travel advisories','Conflictos y avisos de viaje','Conflits et avis aux voyageurs'],
terremoto:['Terremotos','Earthquakes','Terremotos','Séismes'],vulcao:['Vulcões','Volcanoes','Volcanes','Volcans'],
ciclone:['Furacões e tempestades','Hurricanes and storms','Huracanes y tormentas','Ouragans et tempêtes'],
inundacao:['Inundações','Floods','Inundaciones','Inondations'],epidemia:['Epidemias e surtos','Epidemics and outbreaks','Epidemias y brotes','Épidémies et flambées'],
outros:['Secas e incêndios','Droughts and wildfires','Sequías e incendios','Sécheresses et feux']};
var TIPO1={aviso:['Aviso de viagem','Travel advisory','Aviso de viaje','Avis aux voyageurs'],conflito:['Conflito','Conflict','Conflicto','Conflit'],
terremoto:['Terremoto','Earthquake','Terremoto','Séisme'],vulcao:['Vulcão','Volcano','Volcán','Volcan'],ciclone:['Furacão ou tempestade','Hurricane or storm','Huracán o tormenta','Ouragan ou tempête'],
inundacao:['Inundação','Flood','Inundación','Inondation'],epidemia:['Epidemia ou surto','Epidemic or outbreak','Epidemia o brote','Épidémie ou flambée'],seca:['Seca','Drought','Sequía','Sécheresse'],incendio:['Incêndio florestal','Wildfire','Incendio forestal','Feu de forêt']};
var ICO={conflito:'⚠',aviso:'⚠',terremoto:'〰',vulcao:'▲',ciclone:'◎',inundacao:'≈',epidemia:'✚',seca:'☀',incendio:'♨'};
function grupo(t){return t==='aviso'?'conflito':(t==='seca'||t==='incendio')?'outros':t;}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function data(s,h){try{var d=new Date(s);if(isNaN(d))return '';return d.toLocaleDateString(LOC,{day:'numeric',month:'long',year:'numeric'})+(h?(L===1?', ':' ')+d.toLocaleTimeString(LOC,{hour:'2-digit',minute:'2-digit'}):'');}catch(e){return '';}}
function dcurta(s){try{var d=new Date(s+'T12:00:00Z');if(isNaN(d))return '';return d.toLocaleDateString(LOC,{day:'numeric',month:'short'});}catch(e){return '';}}
function css(){if(document.getElementById('aw-css5'))return;var s=document.createElement('style');s.id='aw-css5';s.textContent=
/* variáveis por tema */
'.aw,.aw-home,.aw-cx,.aw-mk{--aw-tx:#1a1d21;--aw-mu:#4a5361;--aw-bg:#fff;--aw-bd:#d9dde3;--aw-ch:#eef0f3;--aw-oc:#d6e4ec;--aw-ld:#f3efe6;--aw-lb:#b9c3cb;--aw-s3:#c62828;--aw-s2:#d97706;--aw-s1:#a88400;--aw-off:rgba(26,29,33,.14);--aw-sh:0 1px 2px rgba(0,0,0,.06),0 6px 18px rgba(0,0,0,.06)}'+
'html[data-tema="escuro"] .aw,html[data-tema="escuro"] .aw-home,html[data-tema="escuro"] .aw-cx,html[data-tema="escuro"] .aw-mk{--aw-tx:#eef1f5;--aw-mu:#b4bcc8;--aw-bg:#161b22;--aw-bd:#2c3440;--aw-ch:#222a35;--aw-oc:#0d1822;--aw-ld:#2a3541;--aw-lb:#46525f;--aw-s3:#ff6b5e;--aw-s2:#f0a940;--aw-s1:#e2c35a;--aw-off:rgba(255,255,255,.18);--aw-sh:0 1px 2px rgba(0,0,0,.4),0 8px 22px rgba(0,0,0,.35)}'+
/* página */
'[data-alerta="pagina"]{background:#e9e4d8}html[data-tema="escuro"] [data-alerta="pagina"]{background:#0d1117}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) [data-alerta="pagina"]{background:#e9e4d8!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) [data-alerta="pagina"]{background:#0d1117!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) [data-alerta="pagina"] .aw h2{color:#1a1d21!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) [data-alerta="pagina"] .aw-up{color:#4a5361!important}'+
'.aw{color:var(--aw-tx);max-width:1200px;margin:0 auto;padding:40px 20px 56px;box-sizing:border-box}'+
'.aw-k{font:700 13px/1.2 Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--aw-s3);margin:0 0 8px}'+
'.aw h2,.aw-home h2{font:700 clamp(26px,4vw,38px)/1.15 Montserrat,sans-serif;margin:0 0 14px;color:var(--aw-tx)}'+
'.aw-in{font:300 18px/1.6 Lato,sans-serif;margin:0 0 10px;color:var(--aw-tx);max-width:820px}'+
'.aw-av{font:400 15px/1.5 Lato,sans-serif;color:var(--aw-mu);margin:0 0 6px;max-width:820px}.aw-up{font:400 14px/1.4 Lato,sans-serif;color:var(--aw-mu);margin:0 0 22px}'+
'.aw-fl{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.aw-fl button{font:600 14px/1 Montserrat,sans-serif;border:1px solid var(--aw-bd);background:var(--aw-ch);color:var(--aw-tx);border-radius:999px;padding:9px 14px;cursor:pointer}'+
'.aw-fl button[aria-pressed="true"]{background:var(--aw-tx);color:var(--aw-bg);border-color:var(--aw-tx)}'+
'.aw-bu{font:400 16px/1.3 Lato,sans-serif;width:100%;max-width:420px;padding:10px 14px;border:1px solid var(--aw-bd);border-radius:10px;background:var(--aw-bg);color:var(--aw-tx);margin:0 0 22px;box-sizing:border-box}'+
'html:not([data-tema="escuro"]) .aw-mp .aw-qo{fill:#ffffff!important;fill-opacity:.94!important;stroke:none!important}html:not([data-tema="escuro"]) .aw-mp .aw-ql{fill:#d9d2c3!important;stroke:none!important}html:not([data-tema="escuro"]) .aw-mp .aw-qb{fill:none!important;stroke:#4a5361!important;stroke-width:.9px!important}html:not([data-tema="escuro"]) .g3 .aw-mp .aw-qc{fill:#c62828!important;stroke:#c62828!important;stroke-width:.4px!important}html:not([data-tema="escuro"]) .g3 .aw-mp .aw-qp{fill:#c62828!important;stroke:#ffffff!important;stroke-width:1px!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-qc{fill:#d97706!important;stroke:#d97706!important;stroke-width:.4px!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-qp{fill:#d97706!important;stroke:#ffffff!important;stroke-width:1px!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-qc{fill:#a88400!important;stroke:#a88400!important;stroke-width:.4px!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-qp{fill:#a88400!important;stroke:#ffffff!important;stroke-width:1px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-qo{fill:#ffffff!important;fill-opacity:.94!important;stroke:none!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-ql{fill:#d9d2c3!important;stroke:none!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-qb{fill:none!important;stroke:#4a5361!important;stroke-width:.9px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-qc{fill:#c62828!important;stroke:#c62828!important;stroke-width:.4px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-qp{fill:#c62828!important;stroke:#ffffff!important;stroke-width:1px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-qc{fill:#d97706!important;stroke:#d97706!important;stroke-width:.4px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-qp{fill:#d97706!important;stroke:#ffffff!important;stroke-width:1px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-qc{fill:#a88400!important;stroke:#a88400!important;stroke-width:.4px!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-qp{fill:#a88400!important;stroke:#ffffff!important;stroke-width:1px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-qo{fill:#0b131b!important;fill-opacity:.94!important;stroke:none!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-ql{fill:#3d4a59!important;stroke:none!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-qb{fill:none!important;stroke:#8a95a3!important;stroke-width:.9px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-qc{fill:#ff6b5e!important;stroke:#ff6b5e!important;stroke-width:.4px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-qp{fill:#ff6b5e!important;stroke:#0b131b!important;stroke-width:1px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-qc{fill:#f0a940!important;stroke:#f0a940!important;stroke-width:.4px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-qp{fill:#f0a940!important;stroke:#0b131b!important;stroke-width:1px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-qc{fill:#e2c35a!important;stroke:#e2c35a!important;stroke-width:.4px!important}html[data-tema="escuro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-qp{fill:#e2c35a!important;stroke:#0b131b!important;stroke-width:1px!important}.aw-lv{margin:0 0 8px}.aw-lv+.aw-lv{margin-top:44px;padding-top:30px;border-top:1px solid var(--aw-bd)}.aw-lh{display:flex;align-items:flex-start;gap:14px;margin:0 0 18px;padding:14px 18px;border-radius:12px;border-left:6px solid var(--aw-sv);background:var(--aw-ch)}.aw-lv.g3{--aw-sv:var(--aw-s3)}.aw-lv.g2{--aw-sv:var(--aw-s2)}.aw-lv.g1{--aw-sv:var(--aw-s1)}.aw-lh .aw-bars{flex:0 0 auto;margin-top:4px}.aw-lh h3{font:800 clamp(20px,2.6vw,26px)/1.2 Montserrat,sans-serif;margin:0 0 4px;color:var(--aw-tx)}.aw-lh h3 span{font-weight:600;color:var(--aw-mu);font-size:.75em}.aw-lh p{font:400 15px/1.5 Lato,sans-serif;margin:0;color:var(--aw-mu)}.aw-lh b.aw-lt{color:var(--aw-sv)}html:not([data-tema="escuro"]) .aw-lv.g2 .aw-lh b.aw-lt{color:#b45309!important}html:not([data-tema="escuro"]) .aw-lv.g1 .aw-lh b.aw-lt{color:#7a6200!important}html:not([data-tema="escuro"]) .aw-lv.g3 .aw-lh b.aw-lt{color:#c62828!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-lv.g2 .aw-lh b.aw-lt{color:#b45309!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-lv.g1 .aw-lh b.aw-lt{color:#7a6200!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-lv.g3 .aw-lh b.aw-lt{color:#c62828!important}.aw-hero-ico{display:block;width:56%;height:56%;margin:auto}'+
'.aw-ls{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}'+
/* card */
'.aw [hidden],.aw-home [hidden]{display:none!important}'+
'.aw-pb{background:var(--aw-bg);border:1px solid var(--aw-bd);border-radius:14px;padding:18px 18px 16px;margin:0 0 24px;box-shadow:var(--aw-sh)}.aw-pb h3{font:700 18px/1.3 Montserrat,sans-serif;margin:0 0 4px;color:var(--aw-tx)}.aw-pb>p{font:400 14px/1.45 Lato,sans-serif;margin:0 0 12px;color:var(--aw-mu)}'+'.aw-ct{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.aw-ct button{font:600 13px/1 Montserrat,sans-serif;border:1px solid var(--aw-bd);background:var(--aw-ch);color:var(--aw-tx);border-radius:999px;padding:8px 12px;cursor:pointer}.aw-ct button[aria-pressed="true"]{background:var(--aw-s3);color:#fff;border-color:var(--aw-s3)}'+'.aw-cbx{position:relative;max-width:520px}.aw-pb .aw-bu{max-width:none;margin:0}.aw-sg{position:absolute;z-index:30;left:0;right:0;top:calc(100% + 4px);list-style:none;margin:0;padding:4px;background:var(--aw-bg);border:1px solid var(--aw-bd);border-radius:10px;box-shadow:var(--aw-sh);max-height:320px;overflow:auto}'+'.aw-sg li{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:7px;cursor:pointer;font:400 16px/1.3 Lato,sans-serif;color:var(--aw-tx)}.aw-sg li img{width:24px;height:16px;object-fit:cover;border-radius:2px;box-shadow:0 0 0 1px var(--aw-bd)}.aw-sg li span{flex:1}.aw-sg li b{font:700 12px/1 Montserrat,sans-serif}.aw-sg li b.g3{color:var(--aw-s3)}.aw-sg li b.g2{color:var(--aw-s2)}.aw-sg li b.g1{color:var(--aw-s1)}.aw-sg li[aria-selected="true"],.aw-sg li[data-k]:hover{background:var(--aw-ch)}.aw-sg li.aw-sv0{cursor:default;color:var(--aw-mu)}'+'.aw-rs{margin:14px 0 0;padding:14px;border-radius:10px;background:var(--aw-ch);border:1px solid var(--aw-bd)}.aw-rh{display:flex;align-items:center;gap:12px}.aw-rh img{width:48px;height:32px;object-fit:cover;border-radius:3px;box-shadow:0 0 0 1px var(--aw-bd)}.aw-rh>div{flex:1}.aw-rt{font:700 17px/1.3 Montserrat,sans-serif;margin:0;color:var(--aw-tx)}.aw-rn,.aw-rm{font:400 14px/1.45 Lato,sans-serif;margin:4px 0 0;color:var(--aw-mu)}.aw-rn{display:flex;align-items:center;gap:6px;font-weight:600}.aw-rn.g3{--aw-sv:var(--aw-s3)}.aw-rn.g2{--aw-sv:var(--aw-s2)}.aw-rn.g1{--aw-sv:var(--aw-s1)}'+'.aw-rx{font:600 13px/1 Montserrat,sans-serif;border:1px solid var(--aw-bd);background:var(--aw-bg);color:var(--aw-tx);border-radius:999px;padding:8px 12px;cursor:pointer}.aw-rd{font:400 15px/1.5 Lato,sans-serif;margin:10px 0 0;color:var(--aw-tx)}.aw-rd a{color:inherit;text-decoration:underline}'+'html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-pb,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-sg,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-pb .aw-bu,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-rx{background:#fff!important;color:#1a1d21!important;border-color:#d9dde3!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-rs,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-ct button[aria-pressed="false"]{background:#eef0f3!important;color:#1a1d21!important;border-color:#d9dde3!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-ct button[aria-pressed="true"]{background:#c62828!important;color:#fff!important;border-color:#c62828!important}'+'html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-pb h3,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-rt,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-rd,html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-sg li{color:#1a1d21!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-sg li[aria-selected="true"]{background:#eef0f3!important}'+'html[data-tema="escuro"] .aw-ct button[aria-pressed="true"]{background:#c62828;border-color:#c62828}'+
'.aw-c{position:relative;display:flex;flex-direction:column;background:var(--aw-bg);border:1px solid var(--aw-bd);border-radius:14px;overflow:hidden;box-shadow:var(--aw-sh);color:var(--aw-tx);text-decoration:none;transition:transform .18s ease,box-shadow .18s ease}'+
'a.aw-c:hover,a.aw-c:focus-visible{transform:translateY(-3px);box-shadow:0 2px 4px rgba(0,0,0,.08),0 14px 30px rgba(0,0,0,.14)}'+
'.aw-c.g3{--aw-sv:var(--aw-s3)}.aw-c.g2{--aw-sv:var(--aw-s2)}.aw-c.g1{--aw-sv:var(--aw-s1)}'+
'.aw-c:before{content:"";position:absolute;left:0;top:0;right:0;height:4px;background:var(--aw-sv);z-index:2}'+
'.aw-mp{position:relative;aspect-ratio:240/140;background:var(--aw-oc);overflow:hidden}.aw-mp svg{display:block;width:100%;height:100%}'+
'html:not([data-tema="escuro"]) .aw-mp .aw-o{fill:#d6e4ec!important;stroke:none!important}html[data-tema="escuro"] .aw-mp .aw-o{fill:#0d1822!important;stroke:none!important}'+
'html:not([data-tema="escuro"]) .aw-mp .aw-l{fill:#f3efe6!important;stroke:#b9c3cb!important}html[data-tema="escuro"] .aw-mp .aw-l{fill:#2a3541!important;stroke:#46525f!important}.aw-mp .aw-l{stroke-width:.6px!important;stroke-linejoin:round}'+
'html:not([data-tema="escuro"]) .g3 .aw-mp .aw-k{fill:#c62828!important;stroke:#c62828!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-k{fill:#d97706!important;stroke:#d97706!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-k{fill:#a88400!important;stroke:#a88400!important}'+
'html[data-tema="escuro"] .g3 .aw-mp .aw-k{fill:#ff6b5e!important;stroke:#ff6b5e!important}html[data-tema="escuro"] .g2 .aw-mp .aw-k{fill:#f0a940!important;stroke:#f0a940!important}html[data-tema="escuro"] .g1 .aw-mp .aw-k{fill:#e2c35a!important;stroke:#e2c35a!important}.aw-mp .aw-k{stroke-width:.8px!important;fill-opacity:.9!important}'+
'html:not([data-tema="escuro"]) .g3 .aw-mp .aw-r{stroke:#c62828!important}html:not([data-tema="escuro"]) .g2 .aw-mp .aw-r{stroke:#d97706!important}html:not([data-tema="escuro"]) .g1 .aw-mp .aw-r{stroke:#a88400!important}html[data-tema="escuro"] .aw-mp .aw-r{stroke:#ff6b5e!important}.aw-mp .aw-r{fill:none!important;stroke-width:2px!important}'+
'.aw-pt{position:absolute;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--aw-sv);box-shadow:0 0 0 2px var(--aw-bg)}'+
'.aw-pt:after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid var(--aw-sv);opacity:.7;animation:awpulso 2.2s ease-out infinite}'+
'@keyframes awpulso{0%{transform:scale(.5);opacity:.8}100%{transform:scale(1.8);opacity:0}}@media (prefers-reduced-motion:reduce){.aw-pt:after{animation:none}}'+
'.aw-fg{position:absolute;left:auto;right:10px;bottom:10px;display:flex;gap:5px;z-index:2}.aw-fg img{display:block;height:24px;width:auto;border-radius:3px;box-shadow:0 0 0 1px rgba(0,0,0,.15),0 2px 6px rgba(0,0,0,.25)}'+
'.aw-cb{display:flex;flex-direction:column;gap:8px;padding:14px 16px 16px;flex:1}'+
'.aw-tg{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:700 12px/1.2 Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--aw-mu)}.aw-tg b{color:var(--aw-sv);font-weight:700}'+
'.aw-c h3{font:700 18px/1.3 Montserrat,sans-serif;margin:0;color:var(--aw-tx)}.aw-c p{font:400 15px/1.5 Lato,sans-serif;margin:0;color:var(--aw-tx)}'+
'.aw-home .aw-c p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'+
'.aw-nv{display:flex;align-items:center;gap:8px;margin-top:auto;padding-top:6px;font:600 13px/1 Montserrat,sans-serif;color:var(--aw-sv)}html:not([data-tema="escuro"]) .aw-c.g2 .aw-nv span{color:#b45309}html:not([data-tema="escuro"]) .aw-c.g1 .aw-nv span{color:#7a6200}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-o{fill:#d6e4ec!important;stroke:none!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-mp .aw-l{fill:#f3efe6!important;stroke:#b9c3cb!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g3 .aw-mp .aw-k{fill:#c62828!important;stroke:#c62828!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g2 .aw-mp .aw-k{fill:#d97706!important;stroke:#d97706!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .g1 .aw-mp .aw-k{fill:#a88400!important;stroke:#a88400!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g3 .aw-nv span{color:#c62828!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g2 .aw-nv span{color:#b45309!important}html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c) .aw-c.g1 .aw-nv span{color:#7a6200!important}'+
'.aw-bars{display:inline-flex;align-items:flex-end;gap:3px}.aw-bars i{display:block;width:6px;border-radius:1px;background:var(--aw-off)}.aw-bars i.on{background:var(--aw-sv)}'+
'.aw-ft{font:400 13px/1.45 Lato,sans-serif;color:var(--aw-mu)}.aw-ft a{color:inherit;text-decoration:underline}.aw-nd{font:400 16px/1.4 Lato,sans-serif;color:var(--aw-mu)}.aw-cr{font:400 13px/1.4 Lato,sans-serif;color:var(--aw-mu);margin:26px 0 0}'+
/* home */
'.aw-home{color:var(--aw-tx);padding:64px 0 72px}.aw-hw{max-width:1200px;margin:0 auto;padding:0 20px;box-sizing:border-box}'+
'.aw-hh{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:12px 24px;margin:0 0 24px}.aw-hh p.aw-in{margin:0;max-width:640px;font-size:17px}'+
'.aw-hg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}'+
'.aw-bt{display:inline-block;font:600 15px/1 Montserrat,sans-serif;background:#b90000;color:#fff!important;text-decoration:none;border-radius:6px;padding:14px 20px;white-space:nowrap}.aw-bt:hover{background:#930000}'+
'.aw-hp{margin:22px 0 0;font:400 13px/1.4 Lato,sans-serif;color:var(--aw-mu)}'+
'@media (max-width:991px){.aw-hg{grid-template-columns:repeat(2,minmax(0,1fr))}}'+
'@media (max-width:640px){.aw-hg{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding:4px 20px 10px;margin:0 -20px}.aw-hg>.aw-c{flex:0 0 82%;scroll-snap-align:center}.aw-home{padding:44px 0 52px}}'+
/* destinos */
'.aw-mk{display:inline-block;margin-left:.35em;font-size:.85em;line-height:1;color:var(--aw-s3);cursor:help}.aw-mk.g2{color:var(--aw-s2)}'+
'.aw-cx{border-left:4px solid var(--aw-s3);padding:12px 16px;margin:16px 0;border-radius:4px;background:rgba(198,40,40,.08)}.aw-cx.g2{border-left-color:var(--aw-s2);background:rgba(217,119,6,.10)}.aw-cx p{margin:0 0 6px}.aw-cx a{text-decoration:underline}';
document.head.appendChild(s);}
var CACHE={};
function jget(u){if(!CACHE[u])CACHE[u]=fetch(u,{cache:'no-cache'}).then(function(r){if(!r.ok)throw r.status;return r.json();});return CACHE[u];}
function tget(u){if(!CACHE[u])CACHE[u]=fetch(u).then(function(r){if(!r.ok)throw r.status;return r.text();});return CACHE[u];}
function carregar(cb){jget(BASE+'alertas.json').then(cb).catch(function(){jget('https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@main/v1/alerta/alertas.json').then(cb).catch(function(){cb(null);});});}
function bars(g){var h='';for(var j=0;j<3;j++)h+='<i'+(j<g?' class="on"':'')+' style="height:'+(7+5*j)+'px"></i>';return '<span class="aw-bars" role="img" aria-label="'+T.gravidade[L]+': '+T.nv[L][g]+'">'+h+'</span>';}
/* minimapa: inline SVG do país; sem mapa do país, o mapa-múndi com um ponto */
var GEO=null;function geo(){if(!GEO)GEO=jget(BASE+'paises-geo.json').catch(function(){return {p:{}};});return GEO;}
function cls(t){return t.replace(/class="(o|l|c|r|iq|io|il|ic|ip|ib)"/g,function(m,k){return 'class="aw-'+({o:'o',l:'l',c:'k',r:'r',iq:'qq',io:'qo',il:'ql',ic:'qc',ip:'qp',ib:'qb'})[k]+'"';});}
function mundo(el,ll){tget(BASE+'mapas/mundo.svg').then(function(t){el.insertAdjacentHTML('afterbegin',cls(t));solta(el);if(ll){var d=document.createElement('span');d.className='aw-pt';d.style.left=((ll[0]+180)/360*100)+'%';
var y=Math.max(0,Math.min(1,(90-ll[1])/180));d.style.top=((10+y*120)/140*100)+'%';el.appendChild(d);}}).catch(function(){});}
function solta(el){[].forEach.call(el.querySelectorAll('[data-tcf],[data-tcs],[data-tct]'),function(k){k.removeAttribute('data-tcf');k.removeAttribute('data-tcs');k.removeAttribute('data-tct');});}
function desenhar(el){if(el.__aw)return;el.__aw=1;var c=el.getAttribute('data-p'),ll=el.getAttribute('data-ll');ll=ll?ll.split(',').map(Number):null;
if(c){tget(BASE+'mapas2/'+c+'.svg').then(function(t){el.insertAdjacentHTML('afterbegin',cls(t));solta(el);}).catch(function(){geo().then(function(g){mundo(el,(g.p||{})[c]||ll);});});}
else mundo(el,ll);}
var IO=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){IO.unobserve(e.target);desenhar(e.target);}});},{rootMargin:'300px'}):null;
var CARREGOU=document.readyState==='complete';window.addEventListener('load',function(){setTimeout(function(){CARREGOU=true;FILA.forEach(function(f){f();});FILA=[];},300);});var FILA=[];
function observar(raiz){function vai(){raiz.querySelectorAll('.aw-mp').forEach(function(m){if(IO)IO.observe(m);else desenhar(m);});}if(CARREGOU)vai();else FILA.push(vai);}
function cartao(x,home){var g=x.g||1,ps=x.p||[],c=ps[0]||'';
var fl=ps.slice(0,3).map(function(k){return '<img src="'+BASE+'bandeiras/'+k+'.png" alt="" loading="lazy" onerror="this.remove()">';}).join('');
var ll=(x.lat!=null&&x.lon!=null)?(x.lon+','+x.lat):'';
var tipo=(TIPO1[x.t]||[x.t,x.t,x.t,x.t])[L];var dt=(x.t!=='aviso'&&x.t!=='conflito'&&x.d)?' · '+esc(dcurta(x.d)):'';
var mapa='<div class="aw-mp" data-p="'+c+'" data-ll="'+ll+'">'+(fl?'<div class="aw-fg">'+fl+'</div>':'')+'</div>';
var corpo='<div class="aw-cb"><div class="aw-tg"><b>'+(ICO[x.t]||'⚠')+'</b>'+esc(tipo)+dt+'</div><h3>'+esc(x.tit[L])+'</h3><p>'+esc(x.txt[L])+'</p>'+
'<div class="aw-nv">'+bars(g)+'<span>'+T.nv[L][g]+'</span></div>';
if(home)return '<a class="aw-c g'+g+'" href="'+PRE+'/alerta-was#a-'+esc(x.id)+'">'+mapa+corpo+'</div></a>';
var fs=(x.f||[]).map(function(f){return '<a href="'+esc(f.u)+'" target="_blank" rel="noopener">'+esc(f.n)+'</a>';}).join(' · ');
var ex=(x.t==='aviso'||x.t==='conflito')?'<br>'+(x.rev?T.rev[L]:T.auto[L]):'';
return '<article class="aw-c g'+g+'" id="a-'+esc(x.id)+'" data-g="'+grupo(x.t)+'" data-p="'+ps.join(' ')+'" data-q="'+esc((x.tit[L]+' '+x.txt[L]+' '+ps.join(' ')).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,''))+' '+ps.join(' ')+'">'+mapa+corpo+
'<div class="aw-ft">'+(((x.f||[]).length>1)?T.fontes[L]:T.fonte[L])+': '+fs+ex+'</div></div></article>';}
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’'`´.&-]/g,' ').replace(/\s+/g,' ').trim();}
function paisBusca(el,d,it,api){var inp=el.querySelector('.aw-bu'),ul=el.querySelector('.aw-sg'),rs=el.querySelector('.aw-rs'),cb=el.querySelectorAll('.aw-ct button');
var PN=null,BX={c:{},d:{}},ativo=-1,lista=[],escolhido='';
var porP={};it.forEach(function(x){(x.p||[]).forEach(function(k){(porP[k]=porP[k]||[]).push(x);});});
function nome(k){return (PN&&PN[k]&&PN[k].n[L])||k.toUpperCase();}
function chaves(k){var v=PN[k];return norm(v.n.join(' ')+' '+k+' '+(v.a3||'')+' '+(APEL[k]||''));}
var IX=[];
function prep(){IX=Object.keys(PN).filter(function(k){return BX.c[k];}).map(function(k){return {k:k,n:norm(nome(k)),t:' '+chaves(k)};});IX.sort(function(a,b){return a.n<b.n?-1:1;});}
function acha(q){if(!q)return [];var a=[],b=[];IX.forEach(function(o){if(api.ctv&&(BX.c[o.k]||[]).indexOf(api.ctv)<0)return;if(o.n.indexOf(q)===0||o.k===q)a.push(o);else if(o.t.indexOf(' '+q)>=0)a.push(o);else if(q.length>2&&o.t.indexOf(q)>=0)b.push(o);});return a.concat(b).slice(0,8);}
function fecha(){ul.hidden=true;inp.setAttribute('aria-expanded','false');inp.removeAttribute('aria-activedescendant');ativo=-1;}
function mostra(){var q=norm(inp.value);if(!PN){fecha();return;}lista=acha(q);if(!q){fecha();return;}
ul.innerHTML=lista.length?lista.map(function(o,i){var n=(porP[o.k]||[]).length;return '<li role="option" id="aw-op'+i+'" data-k="'+o.k+'" aria-selected="false"><img src="'+BASE+'bandeiras/'+o.k+'.png" alt="" onerror="this.remove()"><span>'+esc(nome(o.k))+'</span>'+(n?'<b class="g'+gmax(o.k)+'">⚠ '+n+'</b>':'')+'</li>';}).join(''):'<li class="aw-sv0" role="option" aria-disabled="true">'+T2.nadap[L]+'</li>';
ul.hidden=false;inp.setAttribute('aria-expanded','true');ativo=-1;}
function gmax(k){var g=0;(porP[k]||[]).forEach(function(x){g=Math.max(g,x.g||1);});return g;}
function marca(i){var os=ul.querySelectorAll('li[data-k]');if(!os.length)return;ativo=(i+os.length)%os.length;os.forEach(function(o,j){o.setAttribute('aria-selected',j===ativo?'true':'false');});inp.setAttribute('aria-activedescendant','aw-op'+ativo);os[ativo].scrollIntoView({block:'nearest'});}
function url(k){try{var u=new URL(location.href);if(k)u.searchParams.set('pais',k.toUpperCase());else u.searchParams.delete('pais');u.searchParams.delete('p');history.replaceState(null,'',u.pathname+u.search+u.hash);}catch(e){}}
function quadro(k){var xs=porP[k]||[],nm=esc(nome(k)),ds=BX.d[k]||[];
var h='<div class="aw-rh"><img src="'+BASE+'bandeiras/'+k+'.png" alt="" onerror="this.remove()"><div>';
if(xs.length){var g=gmax(k);h+='<p class="aw-rt g'+g+'">'+(xs.length===1?T2.um[L]:xs.length+T2.n[L])+nm+'</p><p class="aw-rn g'+g+'">'+bars(g)+' '+T.nv[L][g]+'</p>';}
else h+='<p class="aw-rt">'+T2.sem[L].replace('%s',nm)+'</p><p class="aw-rm">'+T2.semd[L]+esc(data(d.atualizado,1))+'</p>';
h+='</div><button type="button" class="aw-rx">'+T2.limpar[L]+'</button></div>';
if(ds.length)h+='<p class="aw-rd">'+T2.dest[L]+ds.map(function(v){return '<a href="'+PRE+'/destinations/'+esc(v[0])+'">'+esc(v[1][L]||v[1][0])+'</a>';}).join(' · ')+'</p>';
rs.innerHTML=h;rs.hidden=false;rs.querySelector('.aw-rx').addEventListener('click',limpa);}
function escolhe(k){escolhido=k;inp.value=nome(k);fecha();quadro(k);url(k);api.set({pa:k,q:''});}
function limpa(){escolhido='';inp.value='';rs.hidden=true;rs.innerHTML='';fecha();url('');api.set({pa:'',q:''});inp.focus();}
inp.addEventListener('input',function(){if(escolhido){escolhido='';rs.hidden=true;url('');}api.set({pa:'',q:norm(inp.value)});mostra();});
inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();if(ul.hidden)mostra();marca(ativo+1);}else if(e.key==='ArrowUp'){e.preventDefault();marca(ativo-1);}
else if(e.key==='Enter'){var os=ul.querySelectorAll('li[data-k]');if(!ul.hidden&&os.length){e.preventDefault();escolhe(os[ativo>=0?ativo:0].getAttribute('data-k'));}}else if(e.key==='Escape'){if(!ul.hidden){e.preventDefault();fecha();}}});
inp.addEventListener('blur',function(){setTimeout(function(){if(document.activeElement!==inp)fecha();},150);});
ul.addEventListener('mousedown',function(e){var li=e.target.closest('li[data-k]');if(li){e.preventDefault();escolhe(li.getAttribute('data-k'));}});
cb.forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-c');api.ctv=c;cb.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});
if(escolhido&&c&&(BX.c[escolhido]||[]).indexOf(c)<0){escolhido='';inp.value='';rs.hidden=true;url('');api.set({pa:'',q:''});}api.set({ct:c});if(!ul.hidden)mostra();});});
Promise.all([jget(BASE+'paises.json'),jget(BASE+'paises-busca.json')]).then(function(r){PN=r[0].p;BX=r[1];api.bx(BX);prep();
var qp=(location.search.match(/[?&]pais=([A-Za-z]{2})/)||[])[1];if(qp&&PN[qp.toLowerCase()])escolhe(qp.toLowerCase());else if(inp.value&&document.activeElement===inp)mostra();}).catch(function(){});}
function pagina(el,d){css();
var it=(d&&d.itens)||[];var gr={};it.forEach(function(x){gr[grupo(x.t)]=1;});
var ordem=['conflito','terremoto','vulcao','ciclone','inundacao','epidemia','outros'].filter(function(k){return gr[k];});
el.innerHTML='<section class="aw" id="alerta-was"><p class="aw-k">⚠ '+T.kick[L]+'</p><h2>'+T.h2[L]+'</h2>'+(el.getAttribute('data-sem-intro')?'':'<p class="aw-in">'+T.intro[L]+'</p><p class="aw-av">'+T.aviso[L]+'</p>')+
(d?'<p class="aw-up">'+T.atual[L]+esc(data(d.atualizado,1))+'</p>':'<p class="aw-nd">'+T.erro[L]+'</p>')+
(d?'<div class="aw-fl" role="group"><button type="button" data-f="" aria-pressed="true">'+T.todos[L]+' ('+it.length+')</button>'+ordem.map(function(k){var n=it.filter(function(x){return grupo(x.t)===k;}).length;return '<button type="button" data-f="'+k+'" aria-pressed="false">'+TIPOS[k][L]+' ('+n+')</button>';}).join('')+'</div>'+
'<div class="aw-pb"><h3>'+T2.bp[L]+'</h3><p>'+T2.bpd[L]+'</p><div class="aw-ct" role="group" aria-label="'+T2.ct[L]+'">'+CTS.map(function(c){return '<button type="button" data-c="'+c[0]+'" aria-pressed="'+(c[0]?'false':'true')+'">'+c[L+1]+'</button>';}).join('')+'</div>'+'<div class="aw-cbx"><input class="aw-bu" type="search" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="aw-sg" autocomplete="off" placeholder="'+T2.bp[L]+'" aria-label="'+T2.bp[L]+'"><ul class="aw-sg" id="aw-sg" role="listbox" aria-label="'+T2.sug[L]+'" hidden></ul></div><div class="aw-rs" aria-live="polite" hidden></div></div>'+[3,2,1].map(function(g){var xs=it.filter(function(x){return (x.g||1)===g;});if(!xs.length)return '';return '<div class="aw-lv g'+g+'" data-nv="'+g+'"><div class="aw-lh">'+bars(g)+'<div><h3><b class="aw-lt">'+T.nvt[L][g]+'</b> <span>('+xs.length+')</span></h3><p>'+T.nvd[L][g]+'</p></div></div><div class="aw-ls">'+xs.map(function(x){return cartao(x,0);}).join('')+'</div></div>';}).join('')+'<p class="aw-nd aw-nd2" hidden>'+T.nada[L]+'</p><p class="aw-cr">'+T.creditos[L]+'</p>':'')+'</section>';
if(!d)return;observar(el);var f='',q='',bs=el.querySelectorAll('.aw-fl button'),cs=el.querySelectorAll('.aw-ls>.aw-c'),nd=el.querySelector('.aw-nd2'),lvs=el.querySelectorAll('.aw-lv');
function niv(){lvs.forEach(function(v){var t=0,sp=v.querySelector('.aw-lh h3 span');v.querySelectorAll('.aw-ls>.aw-c').forEach(function(c){if(!c.hidden)t++;});v.hidden=t===0;if(sp)sp.textContent='('+t+')';});}
var ct='',pa='',BX=null;function noCt(k){return !ct||((BX&&BX.c[k])||[]).indexOf(ct)>=0;}
function aplica(){var n=0;cs.forEach(function(c){var ps=(c.getAttribute('data-p')||'').split(' ').filter(Boolean);var ok=(!f||c.getAttribute('data-g')===f)&&(pa?ps.indexOf(pa)>=0:(!q||c.getAttribute('data-q').indexOf(q)>=0))&&(!ct||ps.some(noCt));c.hidden=!ok;if(ok)n++;});nd.hidden=n>0;niv();}
bs.forEach(function(b){b.addEventListener('click',function(){f=b.getAttribute('data-f');bs.forEach(function(o){o.setAttribute('aria-pressed',o===b?'true':'false');});aplica();});});
paisBusca(el,d,it,{set:function(o){if('q' in o)q=o.q;if('ct' in o)ct=o.ct;if('pa' in o)pa=o.pa;aplica();},bx:function(b){BX=b;}});
var qp=(location.search.match(/[?&]p=([a-z,]+)/)||[])[1];if(qp&&!/[?&]pais=/.test(location.search)){var ps_=qp.split(',');cs.forEach(function(c){c.hidden=!ps_.some(function(x){return (' '+c.getAttribute('data-q')+' ').indexOf(' '+x+' ')>=0;});});niv();}
if(location.hash&&location.hash.length>1){var a=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(a){a.hidden=false;var lv=a.closest('.aw-lv');if(lv)lv.hidden=false;setTimeout(function(){a.scrollIntoView({block:'center'});a.style.outline='3px solid var(--aw-sv)';},60);}}}
function embaralha(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function escolher(it){var out=[],tipos={};
var nat=it.filter(function(x){return x.t!=='aviso'&&x.t!=='conflito'&&x.g>=2&&((x.p||[]).length||x.lat!=null);}).sort(function(a,b){return (b.g-a.g)||((b.d||'')>(a.d||'')?1:-1);});
nat.forEach(function(x){if(out.length<3&&!tipos[x.t]){out.push(x);tipos[x.t]=1;}});
nat.forEach(function(x){if(out.length<3&&out.indexOf(x)<0)out.push(x);});
var rev=embaralha(it.filter(function(x){return x.t==='conflito'&&x.g>=3;})),av=embaralha(it.filter(function(x){return x.t==='aviso'&&x.g>=3;}));
rev.concat(av).forEach(function(x){if(out.length<6)out.push(x);});
embaralha(it.filter(function(x){return out.indexOf(x)<0&&(x.t==='aviso'||x.t==='conflito'||x.novo)&&x.g>=1;})).forEach(function(x){if(out.length<6)out.push(x);});
return out.slice(0,6);}
function secaoHome(){var box=document.getElementById('materias-home');if(!box||!box.parentNode)return null;
document.querySelectorAll('[data-alerta="home"]').forEach(function(e){e.remove();});
var sec=document.createElement('section');sec.className='aw-home';sec.id='alerta-was-home';sec.setAttribute('data-alerta','home3');sec.style.minHeight='420px';
sec.innerHTML='<div class="aw-hw"><p class="aw-k">⚠ '+T.kick[L]+'</p><div class="aw-hh"><div><h2>'+T.h2home[L]+'</h2><p class="aw-in">'+T.inhome[L]+'</p></div><a class="aw-bt" href="'+PRE+'/alerta-was">'+T.ver[L]+' →</a></div><div class="aw-hg"></div><p class="aw-hp"></p></div>';
box.parentNode.insertBefore(sec,box.nextSibling);return sec;}
function home(sec,d){if(!sec)return;if(!d){sec.remove();return;}css();var it=escolher(d.itens||[]);
sec.querySelector('.aw-hg').innerHTML=it.map(function(x){return cartao(x,1);}).join('');
sec.querySelector('.aw-bt').textContent=T.ver[L]+' ('+(d.itens||[]).length+') →';
sec.querySelector('.aw-hp').textContent=T.atual[L]+data(d.atualizado,1)+'. '+T.creditos[L];sec.style.minHeight='';observar(sec);}
/* ⚠ nos destinos */
function niveis(d){var n={};(d.itens||[]).forEach(function(x){if(!(x.t==='aviso'||x.t==='conflito'||x.g>=3))return;(x.p||[]).forEach(function(c){n[c]=Math.max(n[c]||0,x.g);});});return n;}
function marcar(d,dp){var N=niveis(d),D=(dp&&dp.d)||{};
document.querySelectorAll('a[href*="/destinations/"]').forEach(function(a){if(a.__aw)return;a.__aw=1;var m=/\/destinations\/([^\/?#]+)/.exec(a.getAttribute('href')||'');if(!m)return;
var cs=D[m[1]]||[],g=0;cs.forEach(function(c){g=Math.max(g,N[c]||0);});if(g<2)return;
var alvo=a.querySelector('h3,h2,h4,[class*="title"],[class*="nome"]')||(a.textContent.trim().length<90?a:null);if(!alvo||a.closest('nav'))return;
var sp=document.createElement('span');sp.className='aw-mk g'+g;sp.textContent='⚠';sp.title=T.marca[L];sp.setAttribute('aria-label',T.marca[L]);alvo.appendChild(sp);});
var mm=/^(?:\/(?:en|es|fr))?\/destinations\/([^\/?#]+)/.exec(p);if(!mm)return;var cs=D[mm[1]]||[];var its=(d.itens||[]).filter(function(x){return (x.t==='aviso'||x.t==='conflito'||x.g>=3)&&(x.p||[]).some(function(c){return cs.indexOf(c)>=0;});});
if(!its.length||document.querySelector('.ds-alerta,.aw-cx'))return;var g=Math.max.apply(null,its.map(function(x){return x.g;}));
var box=document.createElement('div');box.className='aw-cx g'+g;box.setAttribute('role','note');
box.innerHTML=its.slice(0,2).map(function(x,i){return '<p class="dw-p">'+(i?'':'<strong>⚠ '+T.caixa[L]+'.</strong> ')+'<strong>'+esc(x.tit[L])+'.</strong> '+esc(x.txt[L])+'</p>';}).join('')+'<p class="dw-small"><a class="dw-link" href="'+PRE+'/alerta-was?p='+esc(cs.join(','))+'">'+T.vejap[L]+' →</a></p>';
var lead=document.querySelector('.dw-lead');if(lead&&lead.parentNode)lead.parentNode.insertBefore(box,lead.nextSibling);}
var TRI='<svg class="aw-hero-ico" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M32 7 L60 56 H4 Z" fill="none" stroke="#fff" stroke-width="4.5" stroke-linejoin="round"/><path d="M32 24 V40" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="48" r="3.2" fill="#fff"/></svg>';
function icone(){var h=document.querySelector('[role="banner"] h1, header h1');if(!h)return false;var b=h.closest('[role="banner"],header')||h.parentElement;if(!b)return false;
if(b.querySelector('.aw-hero-ok'))return true;var hr=h.getBoundingClientRect(),achou=null;
[].forEach.call(b.querySelectorAll('img,svg,div,span,figure'),function(e){if(achou||e===h||h.contains(e)||e.contains(h))return;var r=e.getBoundingClientRect();if(r.width<24||r.width>220||r.right>hr.left+4)return;
var bg=getComputedStyle(e).backgroundImage;if(e.tagName==='IMG'||e.tagName==='svg'||e.tagName==='SVG'||(bg&&bg!=='none'))achou=e;});
if(!achou)return false;var uri='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(TRI.replace('class="aw-hero-ico" ','xmlns="http://www.w3.org/2000/svg" '));
if(achou.tagName==='IMG'){achou.removeAttribute('srcset');achou.removeAttribute('sizes');achou.src=uri;achou.alt='';achou.classList.add('aw-hero-ok');}
else if(/svg/i.test(achou.tagName)){var im=document.createElement('img');im.src=uri;im.alt='';im.className=(achou.getAttribute('class')||'')+' aw-hero-ok';im.setAttribute('style',achou.getAttribute('style')||'');var r0=achou.getBoundingClientRect();im.width=Math.round(r0.width);im.height=Math.round(r0.height);achou.parentNode.replaceChild(im,achou);}
else{achou.style.backgroundImage='url("'+uri+'")';achou.classList.add('aw-hero-ok');}
return true;}
function cabeca(){var h=document.querySelector('[role="banner"] h1, header h1, h1');if(h)h.textContent=T.h1[L];
function boas(el){return [].filter.call(el.querySelectorAll('p'),function(x){return !x.closest('[data-alerta],.aw-c,.aw-cx,footer,nav,[role="region"]')&&(x.textContent||'').trim().length>20;});}
var ps=null,ban=document.querySelectorAll('header,[role="banner"]'),c=ban.length?ban[ban.length-1].nextElementSibling:null;
while(c&&!ps){if(!c.hasAttribute('data-alerta')&&!c.querySelector('[data-alerta]')){var q=boas(c);if(q.length>=2)ps=q;}c=c.nextElementSibling;}
if(!ps){var bt=null;document.querySelectorAll('button,[role="button"],a').forEach(function(b){if(!bt&&/Compartilh|Share|Compart|Partag/i.test(b.textContent||''))bt=b;});
var bx=bt?bt.parentElement:null;while(bx&&boas(bx).length<2&&bx.parentElement&&bx!==document.body)bx=bx.parentElement;if(bx&&bx!==document.body){var q2=boas(bx);if(q2.length>=2)ps=q2;}}
if(ps){ps[0].textContent=T.intro[L];ps[ps.length-1].textContent=T.aviso[L];return true;}return false;}
function cabecaDepois(pg){var n=0;(function tenta(){if(cabeca()){pg.setAttribute('data-sem-intro','1');if(!document.getElementById('aw-si')){var st=document.createElement('style');st.id='aw-si';st.textContent='[data-alerta="pagina"][data-sem-intro] .aw-in,[data-alerta="pagina"][data-sem-intro] .aw-av{display:none!important}';document.head.appendChild(st);}return;}if(++n<25)setTimeout(tenta,400);})();}
function iniciar(){css();var pg=null,hm=null;
if(/\/alerta-was\/?$/.test(p)){pg=document.querySelector('[data-alerta="pagina"],[data-recordes="pagina"]');
if(!pg){pg=document.createElement('div');var ban=document.querySelectorAll('header,[role="banner"]');var ref=ban.length?ban[ban.length-1]:null;var h=document.querySelector('main')||document.body;
if(ref&&ref.parentNode)ref.parentNode.insertBefore(pg,ref.nextSibling);else h.insertBefore(pg,h.firstChild);}
pg.setAttribute('data-alerta','pagina');pg.removeAttribute('data-recordes');cabecaDepois(pg);(function ti(n){if(!icone()&&n<25)setTimeout(function(){ti(n+1);},400);})(0);}
if(/^\/(en|es|fr)?\/?$/.test(p))hm=secaoHome();
var temDest=/\/destinations\//.test(p)||document.querySelector('a[href*="/destinations/"]');
if(!pg&&!hm&&!temDest)return;
carregar(function(d){if(pg)pagina(pg,d);if(hm)home(hm,d);
if(d&&temDest){jget(BASE+'destinos-paises.json').then(function(dp){marcar(d,dp);setTimeout(function(){marcar(d,dp);},2500);setTimeout(function(){marcar(d,dp);},6000);}).catch(function(){});}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
