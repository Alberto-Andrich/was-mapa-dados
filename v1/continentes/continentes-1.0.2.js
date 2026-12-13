/* WAS — reportagem "O mundo e seus continentes" — infográficos 1.0.2 (13/12/2026; 1.0.2: fotos pelo Worker, porque o jsDelivr recusa o repositório acima de 50 MB; 1.0.1: cores dos SVG com !important, porque o tema claro pinta os SVG)
   Preenche os <div class="ci-slot" data-ci="..."> da página /mundo-was/continentes
   nas 4 línguas (pt, en, es, fr). Lê o idioma do endereço. Funciona nos temas
   escuro e claro (html[data-tema="claro"][data-tema-pag]).
   Como desfazer: tirar a linha deste arquivo do código do rodapé da página. */
(function(){
'use strict';
var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt';
var PRE=LG==='pt'?'':'/'+LG;
var CDN='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/';
function T(o){return o[LG]||o.pt;}

/* ---------- estilos ---------- */
var css=''+
'.ci{--ci-fg:#e9ecef;--ci-mu:#aab2bb;--ci-bd:rgba(255,255,255,.14);--ci-card:rgba(255,255,255,.04);--ci-sea:#16202b;--ci-red:#d8392b;--ci-an:#c9d3da;--ci-off:#3a4048;margin:36px auto;max-width:1200px;color:var(--ci-fg);font-size:15px;line-height:1.45}'+
'html[data-tema="claro"][data-tema-pag] .ci{--ci-fg:#1a1d21;--ci-mu:#5f6873;--ci-bd:#ddd8cc;--ci-card:#fff;--ci-sea:#e7eef3;--ci-red:#a3180f;--ci-an:#9fb0bc;--ci-off:#d3d0c8}'+
'.ci h3{font-size:20px;line-height:1.25;margin:0 0 6px;color:var(--ci-fg)}.ci .ci-sub{color:var(--ci-mu);margin:0 0 18px;font-size:14px}'+
'.ci .ci-note{color:var(--ci-mu);font-size:12.5px;margin-top:12px}'+
'.ci-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}.ci-g5{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}'+
'.ci-card{background:var(--ci-card);border:1px solid var(--ci-bd);border-radius:8px;padding:14px}'+
'.ci-card h4{margin:0 0 6px;font-size:16px;color:var(--ci-fg)}.ci-card .ci-k{font-size:12px;color:var(--ci-mu);text-transform:uppercase;letter-spacing:.06em;margin-bottom:8px}'+
'.ci svg{display:block;width:100%;height:auto}.ci svg text{font-family:inherit}'+
'.ci-leg{display:flex;flex-wrap:wrap;gap:6px 12px;margin-top:8px;font-size:12.5px;color:var(--ci-fg)}.ci-leg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}'+
'.ci-tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--ci-bd);border-radius:8px}'+
'.ci table{border-collapse:collapse;width:100%;min-width:720px;font-size:14px}.ci th,.ci td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--ci-bd)}'+
'.ci th{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--ci-mu);background:var(--ci-card)}.ci td b{color:var(--ci-red);font-size:18px}'+
'.ci-box{border:1px solid var(--ci-bd);border-left:4px solid var(--ci-red);border-radius:8px;background:var(--ci-card);padding:18px 20px}'+
'.ci-reg{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin-top:12px}'+
'.ci-reg div{border:1px solid var(--ci-bd);border-radius:6px;padding:10px}.ci-reg b{display:block;margin-bottom:4px}.ci-reg span{color:var(--ci-mu);font-size:13px}'+
'.ci-reg .ci-hl{border-color:var(--ci-red)}'+
'.ci-tl{position:relative;margin:0;padding:0 0 0 26px;list-style:none}.ci-tl:before{content:"";position:absolute;left:8px;top:4px;bottom:4px;width:2px;background:var(--ci-bd)}'+
'.ci-tl li{position:relative;margin:0 0 14px}.ci-tl li:before{content:"";position:absolute;left:-23px;top:5px;width:12px;height:12px;border-radius:50%;background:var(--ci-red);box-shadow:0 0 0 3px var(--ci-card)}'+
'.ci-tl .y{font-weight:700;color:var(--ci-red);margin-right:6px}.ci-tl .n{font-weight:700}.ci-tl .d{color:var(--ci-mu)}.ci-tl a{color:inherit;text-decoration:underline;text-decoration-color:var(--ci-red);text-underline-offset:3px}'+
'@media(min-width:900px){.ci-tl{columns:2;column-gap:48px}.ci-tl li{break-inside:avoid}}'+
'.ci-fig{margin:36px auto;max-width:1200px}.ci-fig img{display:block;width:100%;height:auto;border-radius:4px}.ci-fig figcaption{color:var(--ci-mu);font-size:13px;margin-top:8px}'+
'.ci-2{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center}@media(max-width:767px){.ci-2{grid-template-columns:1fr}}'+
'.ci-bars .r{display:grid;grid-template-columns:150px 1fr 70px;gap:10px;align-items:center;margin:6px 0;font-size:14px}.ci-bars .b{height:14px;border-radius:3px;background:var(--ci-mu);opacity:.55}'+
'.ci-bars .r.h .b{background:var(--ci-red);opacity:1}.ci-bars .v{text-align:right;color:var(--ci-mu)}@media(max-width:560px){.ci-bars .r{grid-template-columns:110px 1fr 60px;font-size:13px}}';
var st=document.createElement('style');st.id='ci-css';st.textContent=css;document.head.appendChild(st);

/* ---------- mapa-múndi esquemático (lon/lat → x=lon+180, y=90-lat) ---------- */
var P={
 na:[[-168,66],[-140,70],[-95,72],[-80,63],[-60,55],[-55,47],[-70,43],[-80,32],[-81,25],[-97,26],[-97,18],[-95,16],[-105,20],[-110,23],[-117,32],[-124,40],[-125,49],[-135,58],[-150,60],[-165,60]],
 gl:[[-55,60],[-43,60],[-20,70],[-18,82],[-60,83],[-72,77]],
 ca:[[-95,16],[-90,21],[-87,21],[-83,15],[-77,8],[-80,7],[-86,11],[-92,14]],
 car:[[-85,22],[-79,23],[-74,20],[-69,19],[-68,18],[-73,18],[-78,19.6],[-84,21]],
 sa:[[-77,8],[-60,10],[-50,0],[-35,-5],[-39,-15],[-48,-28],[-58,-38],[-65,-55],[-72,-50],[-75,-40],[-71,-18],[-81,-5],[-80,1]],
 eu:[[-10,36],[-9,43],[-2,47],[-5,48],[5,53],[8,57],[5,62],[15,69],[28,71],[40,68],[60,69],[60,52],[52,47],[47,42],[40,41],[28,41],[26,38],[20,40],[12,44],[15,38],[5,43],[0,38]],
 uk:[[-5,50],[2,52],[-2,58],[-6,57]],ic:[[-24,64],[-14,64],[-15,66.5],[-22,66.5]],
 as:[[60,69],[80,73],[105,78],[140,72],[180,68],[170,60],[160,58],[140,50],[130,42],[122,30],[108,20],[105,9],[100,2],[98,10],[92,20],[80,8],[77,8],[72,20],[60,25],[57,22],[52,15],[44,12],[35,28],[35,36],[28,41],[40,41],[47,42],[52,47],[60,52]],
 jp:[[130,32],[141,36],[142,44],[139,40]],id:[[95,5],[106,-6],[102,-4]],bo:[[109,1],[117,7],[119,1],[116,-4],[110,-3]],
 af:[[-17,21],[-10,30],[-5,36],[10,37],[20,32],[32,31],[35,28],[44,12],[51,12],[40,-2],[40,-15],[35,-25],[20,-35],[12,-17],[9,-1],[8,4],[-8,4],[-17,14]],
 mg:[[44,-25],[50,-15],[49,-12],[43,-17]],
 au:[[114,-22],[122,-18],[131,-12],[137,-12],[142,-11],[146,-19],[153,-26],[151,-34],[146,-39],[138,-35],[129,-31],[115,-34]],
 ng:[[131,-1],[141,-3],[150,-6],[147,-9],[141,-9],[134,-4]],nz:[[172,-35],[178,-38],[174,-41],[171,-45],[167,-46],[172,-41]],
 an:[[-180,-72],[-120,-74],[-60,-64],[-20,-71],[30,-69],[90,-66],[150,-68],[180,-72],[180,-90],[-180,-90]]
};
function pts(a){return a.map(function(p){return (p[0]+180).toFixed(1)+','+(90-p[1]).toFixed(1)}).join(' ')}
function mapa(colors,extra,h){
 var s='<svg viewBox="0 0 360 '+(h||170)+'" role="img"><rect x="0" y="0" width="360" height="'+(h||170)+'" fill="var(--ci-sea)" rx="4"/>';
 for(var k in P){s+='<polygon points="'+pts(P[k])+'" fill="'+(colors[k]||'var(--ci-off)')+'" stroke="var(--ci-sea)" stroke-width=".4"/>';}
 return s+(extra||'')+'</svg>';
}
var C={r:'#d8392b',b:'#2e86ab',a:'#e0a800',g:'#3a9d5d',p:'#8e5ea2',o:'#d9822b',an:'var(--ci-an)',x:'var(--ci-off)'};
function grp(map){var o={};for(var c in map){map[c].forEach(function(k){o[k]=c})}return o;}
var R={NA:['na','gl','ca','car'],SA:['sa'],EU:['eu','uk','ic'],AS:['as','jp','id','bo'],AF:['af','mg'],OC:['au','ng','nz'],AN:['an']};
function cols(groups,palette){var o={};groups.forEach(function(g,i){g.forEach(function(r){R[r].forEach(function(k){o[k]=palette[i]})})});return o;}

var L={
 NA:{pt:'América do Norte',en:'North America',es:'América del Norte',fr:'Amérique du Nord'},
 SA:{pt:'América do Sul',en:'South America',es:'América del Sur',fr:'Amérique du Sud'},
 AM:{pt:'América',en:'America',es:'América',fr:'Amérique'},
 EU:{pt:'Europa',en:'Europe',es:'Europa',fr:'Europe'},
 AS:{pt:'Ásia',en:'Asia',es:'Asia',fr:'Asie'},
 EA:{pt:'Eurásia',en:'Eurasia',es:'Eurasia',fr:'Eurasie'},
 AF:{pt:'África',en:'Africa',es:'África',fr:'Afrique'},
 AFEA:{pt:'Afro-Eurásia',en:'Afro-Eurasia',es:'Afroeurasia',fr:'Afro-Eurasie'},
 OC:{pt:'Oceania',en:'Oceania / Australia',es:'Oceanía',fr:'Océanie'},
 AN:{pt:'Antártida',en:'Antarctica',es:'Antártida',fr:'Antarctique'}
};
function leg(items){return '<div class="ci-leg">'+items.map(function(it){return '<span><i style="background:'+it[1]+'"></i>'+T(L[it[0]])+'</span>'}).join('')+'</div>';}

/* ---------- 1. modelos ---------- */
function modelos(){
 var M=[
  {n:'7',k:{pt:'EUA, Reino Unido, China, Índia',en:'USA, UK, China, India',es:'EE. UU., Reino Unido, China, India',fr:'États-Unis, Royaume-Uni, Chine, Inde'},
   g:[['NA'],['SA'],['EU'],['AS'],['AF'],['OC'],['AN']],c:[C.r,C.o,C.b,C.a,C.g,C.p,C.an],l:['NA','SA','EU','AS','AF','OC','AN']},
  {n:'6',k:{pt:'Brasil, América Latina, Europa latina',en:'Brazil, Latin America, Latin Europe',es:'Brasil, América Latina, Europa latina',fr:'Brésil, Amérique latine, Europe latine'},
   g:[['NA','SA'],['EU'],['AS'],['AF'],['OC'],['AN']],c:[C.r,C.b,C.a,C.g,C.p,C.an],l:['AM','EU','AS','AF','OC','AN']},
  {n:'6',k:{pt:'Rússia e antiga URSS',en:'Russia and former USSR',es:'Rusia y la antigua URSS',fr:'Russie et ex-URSS'},
   g:[['NA'],['SA'],['EU','AS'],['AF'],['OC'],['AN']],c:[C.r,C.o,C.b,C.g,C.p,C.an],l:['NA','SA','EA','AF','OC','AN']},
  {n:'5',k:{pt:'Anéis olímpicos (sem a Antártida)',en:'Olympic rings (no Antarctica)',es:'Anillos olímpicos (sin la Antártida)',fr:'Anneaux olympiques (sans l’Antarctique)'},
   g:[['NA','SA'],['EU'],['AS'],['AF'],['OC'],['AN']],c:[C.r,C.b,C.a,C.g,C.p,C.x],l:['AM','EU','AS','AF','OC']},
  {n:'4',k:{pt:'Geografia física: só massas ligadas por terra',en:'Physical geography: landmasses joined by land',es:'Geografía física: masas unidas por tierra',fr:'Géographie physique : terres reliées entre elles'},
   g:[['NA','SA'],['EU','AS','AF'],['OC'],['AN']],c:[C.r,C.b,C.p,C.an],l:['AM','AFEA','OC','AN']}
 ];
 var h='<div class="ci"><h3>'+T({pt:'Quantos continentes? Depende do mapa',en:'How many continents? It depends on the map',es:'¿Cuántos continentes? Depende del mapa',fr:'Combien de continents ? Tout dépend de la carte'})+'</h3><p class="ci-sub">'+T({pt:'As mesmas terras, cinco maneiras de dividir. Cada cor é um continente.',en:'The same lands, five ways to divide them. Each colour is a continent.',es:'Las mismas tierras, cinco maneras de dividirlas. Cada color es un continente.',fr:'Les mêmes terres, cinq façons de les découper. Chaque couleur est un continent.'})+'</p><div class="ci-grid ci-g5">';
 M.forEach(function(m){
  var colmap=cols(m.g,m.c);
  var items=m.l.map(function(x,i){var c=m.c[i];if(m.n==='5'&&i>=5)c=C.x;return [x,c]});
  h+='<div class="ci-card"><h4>'+m.n+' '+T({pt:'continentes',en:'continents',es:'continentes',fr:'continents'})+'</h4><div class="ci-k">'+T(m.k)+'</div>'+mapa(colmap)+leg(items)+'</div>';
 });
 return h+'</div><p class="ci-note">'+T({pt:'Mapas esquemáticos, sem escala. Na versão de 5 continentes, a Antártida fica em cinza: não é contada.',en:'Schematic maps, not to scale. In the 5-continent version Antarctica is grey: it is not counted.',es:'Mapas esquemáticos, sin escala. En la versión de 5 continentes, la Antártida aparece en gris: no se cuenta.',fr:'Cartes schématiques, sans échelle. Dans la version à 5 continents, l’Antarctique est en gris : il n’est pas compté.'})+'</p></div>';
}

/* ---------- 2. tabela ---------- */
function tabela(){
 var H={pt:['Modelo','Divisão','Onde se ensina ou usa','Critério'],en:['Model','Division','Where it is taught or used','Criterion'],es:['Modelo','División','Dónde se enseña o se usa','Criterio'],fr:['Modèle','Découpage','Où on l’enseigne ou l’utilise','Critère']};
 var rows={
 pt:[['7','África, Antártida, Ásia, Austrália/Oceania, Europa, América do Norte, América do Sul','Países de língua inglesa (EUA, Reino Unido, Canadá, Austrália), China, Índia, Filipinas e boa parte da Europa ocidental','Separa as Américas no istmo do Panamá e inclui a Antártida'],
  ['6 (latino)','África, América, Antártida, Ásia, Europa, Oceania','Brasil, América Hispânica, Portugal, Espanha, França, Itália, Grécia','Histórico e cultural: a América como um só “Novo Mundo”'],
  ['6 (eurasiano)','África, Antártida, América do Norte, América do Sul, Austrália/Oceania, Eurásia','Rússia e países da antiga URSS; Japão em contextos científicos','Geológico: Europa e Ásia são uma só massa de terra'],
  ['5','África, América, Ásia, Europa, Oceania','Anéis olímpicos e currículos antigos','Só as partes habitadas; deixa a Antártida de fora'],
  ['4','Afro-Eurásia, América, Antártida, Austrália/Oceania','Geografia física estrita','Ignora os canais de Suez e do Panamá, cavados por pessoas']],
 en:[['7','Africa, Antarctica, Asia, Australia/Oceania, Europe, North America, South America','English-speaking countries (USA, UK, Canada, Australia), China, India, the Philippines and much of Western Europe','Splits the Americas at the Isthmus of Panama and includes Antarctica'],
  ['6 (Latin)','Africa, America, Antarctica, Asia, Europe, Oceania','Brazil, Spanish America, Portugal, Spain, France, Italy, Greece','Historical and cultural: America as one “New World”'],
  ['6 (Eurasian)','Africa, Antarctica, North America, South America, Australia/Oceania, Eurasia','Russia and former Soviet countries; Japan in scientific contexts','Geological: Europe and Asia are one landmass'],
  ['5','Africa, America, Asia, Europe, Oceania','Olympic rings and older curricula','Only the inhabited parts; leaves Antarctica out'],
  ['4','Afro-Eurasia, America, Antarctica, Australia/Oceania','Strict physical geography','Ignores the Suez and Panama canals, dug by people']],
 es:[['7','África, Antártida, Asia, Australia/Oceanía, Europa, América del Norte, América del Sur','Países de habla inglesa (EE. UU., Reino Unido, Canadá, Australia), China, India, Filipinas y buena parte de Europa occidental','Separa las Américas en el istmo de Panamá e incluye la Antártida'],
  ['6 (latino)','África, América, Antártida, Asia, Europa, Oceanía','Brasil, Hispanoamérica, Portugal, España, Francia, Italia, Grecia','Histórico y cultural: América como un solo “Nuevo Mundo”'],
  ['6 (euroasiático)','África, Antártida, América del Norte, América del Sur, Australia/Oceanía, Eurasia','Rusia y países de la antigua URSS; Japón en contextos científicos','Geológico: Europa y Asia son una sola masa de tierra'],
  ['5','África, América, Asia, Europa, Oceanía','Anillos olímpicos y currículos antiguos','Solo las partes habitadas; deja fuera la Antártida'],
  ['4','Afroeurasia, América, Antártida, Australia/Oceanía','Geografía física estricta','Ignora los canales de Suez y de Panamá, excavados por personas']],
 fr:[['7','Afrique, Antarctique, Asie, Australie/Océanie, Europe, Amérique du Nord, Amérique du Sud','Pays anglophones (États-Unis, Royaume-Uni, Canada, Australie), Chine, Inde, Philippines et une grande partie de l’Europe de l’Ouest','Sépare les Amériques à l’isthme de Panama et inclut l’Antarctique'],
  ['6 (latin)','Afrique, Amérique, Antarctique, Asie, Europe, Océanie','Brésil, Amérique hispanique, Portugal, Espagne, France, Italie, Grèce','Historique et culturel : l’Amérique comme un seul « Nouveau Monde »'],
  ['6 (eurasien)','Afrique, Antarctique, Amérique du Nord, Amérique du Sud, Australie/Océanie, Eurasie','Russie et pays de l’ex-URSS ; Japon dans les contextes scientifiques','Géologique : l’Europe et l’Asie forment une seule masse de terre'],
  ['5','Afrique, Amérique, Asie, Europe, Océanie','Anneaux olympiques et anciens programmes','Seulement les terres habitées ; laisse l’Antarctique de côté'],
  ['4','Afro-Eurasie, Amérique, Antarctique, Australie/Océanie','Géographie physique stricte','Ignore les canaux de Suez et de Panama, creusés par l’homme']]};
 var hh=T(H),rr=T(rows);
 var s='<div class="ci"><h3>'+T({pt:'Os modelos lado a lado',en:'The models side by side',es:'Los modelos lado a lado',fr:'Les modèles côte à côte'})+'</h3><div class="ci-tw"><table><thead><tr>'+hh.map(function(x){return '<th>'+x+'</th>'}).join('')+'</tr></thead><tbody>';
 rr.forEach(function(r){s+='<tr><td><b>'+r[0]+'</b></td><td>'+r[1]+'</td><td>'+r[2]+'</td><td>'+r[3]+'</td></tr>'});
 return s+'</tbody></table></div></div>';
}

/* ---------- 3. ONU ---------- */
function onu(){
 var ALL={
  pt:{h:'Box: como a ONU organiza o mundo (padrão M49)',p:'Não é uma lista de continentes. São regiões para estatística, “sem implicar afiliação política”, segundo a própria ONU.',r:[['África','Norte da África e África Subsaariana'],['Américas','América Setentrional, América Central, Caribe e América do Sul'],['Ásia','Central, Oriental, Sudeste, Sul e Ocidental'],['Europa','Setentrional, Ocidental, Meridional e Oriental'],['Oceania','Austrália e Nova Zelândia, Melanésia, Micronésia e Polinésia'],['Antártida','à parte, sem população permanente']],
     a:'Dentro das Américas',s:[['América Setentrional','Canadá, EUA, Groenlândia, Bermudas, Saint-Pierre e Miquelon'],['América Central','México, Guatemala, Belize, Honduras, El Salvador, Nicarágua, Costa Rica, Panamá'],['Caribe','Cuba, Haiti, República Dominicana, Jamaica, Bahamas, Antilhas e outras ilhas'],['América do Sul','os 12 países sul-americanos e a Guiana Francesa']],n:'Repare: na ONU o México está na América Central.'},
  en:{h:'Box: how the UN organises the world (M49 standard)',p:'This is not a list of continents. They are statistical regions which, the UN itself says, imply no political affiliation.',r:[['Africa','Northern Africa and Sub-Saharan Africa'],['Americas','Northern America, Central America, Caribbean and South America'],['Asia','Central, Eastern, South-eastern, Southern and Western'],['Europe','Northern, Western, Southern and Eastern'],['Oceania','Australia and New Zealand, Melanesia, Micronesia and Polynesia'],['Antarctica','listed apart, no permanent population']],
     a:'Inside the Americas',s:[['Northern America','Canada, USA, Greenland, Bermuda, Saint Pierre and Miquelon'],['Central America','Mexico, Guatemala, Belize, Honduras, El Salvador, Nicaragua, Costa Rica, Panama'],['Caribbean','Cuba, Haiti, Dominican Republic, Jamaica, Bahamas, the Antilles and other islands'],['South America','the 12 South American countries and French Guiana']],n:'Note: at the UN, Mexico is in Central America.'},
  es:{h:'Recuadro: cómo organiza la ONU el mundo (norma M49)',p:'No es una lista de continentes. Son regiones estadísticas que, según la propia ONU, no implican afiliación política.',r:[['África','Norte de África y África subsahariana'],['Américas','América septentrional, América Central, Caribe y América del Sur'],['Asia','Central, Oriental, Sudoriental, Meridional y Occidental'],['Europa','Septentrional, Occidental, Meridional y Oriental'],['Oceanía','Australia y Nueva Zelanda, Melanesia, Micronesia y Polinesia'],['Antártida','aparte, sin población permanente']],
     a:'Dentro de las Américas',s:[['América septentrional','Canadá, EE. UU., Groenlandia, Bermudas, San Pedro y Miquelón'],['América Central','México, Guatemala, Belice, Honduras, El Salvador, Nicaragua, Costa Rica, Panamá'],['Caribe','Cuba, Haití, República Dominicana, Jamaica, Bahamas, las Antillas y otras islas'],['América del Sur','los 12 países sudamericanos y la Guayana Francesa']],n:'Atención: en la ONU, México está en América Central.'},
  fr:{h:'Encadré : comment l’ONU organise le monde (norme M49)',p:'Ce n’est pas une liste de continents. Ce sont des régions statistiques qui, selon l’ONU elle-même, n’impliquent aucune affiliation politique.',r:[['Afrique','Afrique du Nord et Afrique subsaharienne'],['Amériques','Amérique septentrionale, Amérique centrale, Caraïbes et Amérique du Sud'],['Asie','centrale, orientale, du Sud-Est, du Sud et occidentale'],['Europe','septentrionale, occidentale, méridionale et orientale'],['Océanie','Australie et Nouvelle-Zélande, Mélanésie, Micronésie et Polynésie'],['Antarctique','à part, sans population permanente']],
     a:'À l’intérieur des Amériques',s:[['Amérique septentrionale','Canada, États-Unis, Groenland, Bermudes, Saint-Pierre-et-Miquelon'],['Amérique centrale','Mexique, Guatemala, Belize, Honduras, Salvador, Nicaragua, Costa Rica, Panama'],['Caraïbes','Cuba, Haïti, République dominicaine, Jamaïque, Bahamas, les Antilles et d’autres îles'],['Amérique du Sud','les 12 pays sud-américains et la Guyane française']],n:'À noter : à l’ONU, le Mexique est en Amérique centrale.'}
 };var t=ALL[LG]||ALL.pt;
 var s='<div class="ci"><div class="ci-box"><h3>'+t.h+'</h3><p class="ci-sub">'+t.p+'</p><div class="ci-reg">';
 t.r.forEach(function(x){s+='<div><b>'+x[0]+'</b><span>'+x[1]+'</span></div>'});
 s+='</div><h4 style="margin:18px 0 0">'+t.a+'</h4><div class="ci-reg">';
 t.s.forEach(function(x,i){s+='<div'+(i===1?' class="ci-hl"':'')+'><b>'+x[0]+'</b><span>'+x[1]+'</span></div>'});
 return s+'</div><p class="ci-note">'+t.n+'</p></div></div>';
}

/* ---------- 4. linha do tempo ---------- */
function linha(){
 function a(slug,txt){return '<a href="'+PRE+'/explorers/'+slug+'">'+txt+'</a>'}
 var I={
 pt:[['c. 500 a.C.','Anaximandro e Hecateu','dividem o mundo conhecido em três partes separadas por águas.'],['séc. VII','Isidoro de Sevilha','difunde o mapa T-O: Ásia, Europa e África.'],['1488',a('bartolomeu-dias','Bartolomeu Dias'),'dobra o sul da África: o continente acaba e o Índico não é um mar fechado.'],['1492',a('christopher-columbus','Cristóvão Colombo'),'chega às Antilhas pensando estar perto da Ásia.'],['1498',a('vasco-da-gama','Vasco da Gama'),'abre a rota marítima da Europa à Índia.'],['1500',a('pedro-alvares-cabral','Pedro Álvares Cabral'),'chega ao Brasil.'],['1503',a('amerigo-vespucci','Américo Vespúcio'),'o folheto Mundus Novus fala num “mundo novo”.'],['1507','Martin Waldseemüller','escreve “America” num mapa.'],['1513',a('vasco-nunez-de-balboa','Vasco Núñez de Balboa'),'vê o Pacífico do istmo do Panamá.'],['1520–22',a('ferdinand-magellan','Magalhães')+' e '+a('juan-sebastian-elcano','Elcano'),'estreito no sul da América e primeira volta ao mundo.'],['1538','Gerardus Mercator','estende “America” ao norte.'],['1642',a('abel-tasman','Abel Tasman'),'mostra que a Austrália não se liga a uma terra austral.'],['1648','Semion Dejnev','contorna o extremo leste da Ásia.'],['1728',a('vitus-bering','Vitus Bering'),'passa pelo estreito entre Ásia e América.'],['c. 1730','Strahlenberg e Tatishchev','propõem os Urais como fronteira Europa–Ásia.'],['1772–78',a('james-cook','James Cook'),'desfaz o mito da Terra Australis e mapeia o estreito de Bering.'],['1803','Matthew Flinders','completa a volta à Austrália.'],['1820',a('fabian-von-bellingshausen','Bellingshausen')+', Bransfield e Palmer','avistam a Antártida.'],['1893–96',a('fridtjof-nansen','Fridtjof Nansen'),'o Fram prova que o Ártico é um oceano.'],['1912',a('alfred-wegener','Alfred Wegener'),'propõe a deriva dos continentes.'],['1959','Tratado da Antártida','o continente fica reservado à paz e à ciência.'],['2017','Zelândia','geólogos propõem um continente quase todo submerso.']],
 en:[['c. 500 BC','Anaximander and Hecataeus','divide the known world into three parts separated by water.'],['7th c.','Isidore of Seville','spreads the T-O map: Asia, Europe and Africa.'],['1488',a('bartolomeu-dias','Bartolomeu Dias'),'rounds southern Africa: the continent ends and the Indian Ocean is not enclosed.'],['1492',a('christopher-columbus','Christopher Columbus'),'reaches the Antilles believing he is near Asia.'],['1498',a('vasco-da-gama','Vasco da Gama'),'opens the sea route from Europe to India.'],['1500',a('pedro-alvares-cabral','Pedro Álvares Cabral'),'reaches Brazil.'],['1503',a('amerigo-vespucci','Amerigo Vespucci'),'the Mundus Novus pamphlet speaks of a “new world”.'],['1507','Martin Waldseemüller','writes “America” on a map.'],['1513',a('vasco-nunez-de-balboa','Vasco Núñez de Balboa'),'sees the Pacific from the Isthmus of Panama.'],['1520–22',a('ferdinand-magellan','Magellan')+' and '+a('juan-sebastian-elcano','Elcano'),'a strait at the tip of South America and the first circumnavigation.'],['1538','Gerardus Mercator','extends “America” to the north.'],['1642',a('abel-tasman','Abel Tasman'),'shows Australia is not joined to a southern land.'],['1648','Semyon Dezhnev','sails round the eastern tip of Asia.'],['1728',a('vitus-bering','Vitus Bering'),'passes the strait between Asia and America.'],['c. 1730','Strahlenberg and Tatishchev','propose the Urals as the Europe–Asia border.'],['1772–78',a('james-cook','James Cook'),'ends the Terra Australis myth and charts the Bering Strait.'],['1803','Matthew Flinders','completes the circumnavigation of Australia.'],['1820',a('fabian-von-bellingshausen','Bellingshausen')+', Bransfield and Palmer','sight Antarctica.'],['1893–96',a('fridtjof-nansen','Fridtjof Nansen'),'the Fram proves the Arctic is an ocean.'],['1912',a('alfred-wegener','Alfred Wegener'),'proposes continental drift.'],['1959','Antarctic Treaty','the continent is set aside for peace and science.'],['2017','Zealandia','geologists propose a mostly submerged continent.']],
 es:[['h. 500 a. C.','Anaximandro y Hecateo','dividen el mundo conocido en tres partes separadas por agua.'],['s. VII','Isidoro de Sevilla','difunde el mapa T-O: Asia, Europa y África.'],['1488',a('bartolomeu-dias','Bartolomeu Dias'),'dobla el sur de África: el continente termina y el Índico no es un mar cerrado.'],['1492',a('christopher-columbus','Cristóbal Colón'),'llega a las Antillas creyendo estar cerca de Asia.'],['1498',a('vasco-da-gama','Vasco da Gama'),'abre la ruta marítima de Europa a la India.'],['1500',a('pedro-alvares-cabral','Pedro Álvares Cabral'),'llega a Brasil.'],['1503',a('amerigo-vespucci','Américo Vespucio'),'el folleto Mundus Novus habla de un “mundo nuevo”.'],['1507','Martin Waldseemüller','escribe “America” en un mapa.'],['1513',a('vasco-nunez-de-balboa','Vasco Núñez de Balboa'),'ve el Pacífico desde el istmo de Panamá.'],['1520–22',a('ferdinand-magellan','Magallanes')+' y '+a('juan-sebastian-elcano','Elcano'),'un estrecho en el sur de América y la primera vuelta al mundo.'],['1538','Gerardus Mercator','extiende “America” al norte.'],['1642',a('abel-tasman','Abel Tasman'),'muestra que Australia no se une a una tierra austral.'],['1648','Semión Dezhniov','rodea el extremo oriental de Asia.'],['1728',a('vitus-bering','Vitus Bering'),'cruza el estrecho entre Asia y América.'],['h. 1730','Strahlenberg y Tatíshchev','proponen los Urales como frontera entre Europa y Asia.'],['1772–78',a('james-cook','James Cook'),'acaba con el mito de la Terra Australis y cartografía el estrecho de Bering.'],['1803','Matthew Flinders','completa la vuelta a Australia.'],['1820',a('fabian-von-bellingshausen','Bellingshausen')+', Bransfield y Palmer','avistan la Antártida.'],['1893–96',a('fridtjof-nansen','Fridtjof Nansen'),'el Fram demuestra que el Ártico es un océano.'],['1912',a('alfred-wegener','Alfred Wegener'),'propone la deriva continental.'],['1959','Tratado Antártico','el continente queda reservado a la paz y la ciencia.'],['2017','Zelandia','geólogos proponen un continente casi todo sumergido.']],
 fr:[['v. 500 av. J.-C.','Anaximandre et Hécatée','divisent le monde connu en trois parties séparées par les eaux.'],['VIIᵉ s.','Isidore de Séville','diffuse la carte en T : Asie, Europe et Afrique.'],['1488',a('bartolomeu-dias','Bartolomeu Dias'),'double le sud de l’Afrique : le continent a une fin et l’océan Indien n’est pas fermé.'],['1492',a('christopher-columbus','Christophe Colomb'),'atteint les Antilles en se croyant près de l’Asie.'],['1498',a('vasco-da-gama','Vasco de Gama'),'ouvre la route maritime de l’Europe à l’Inde.'],['1500',a('pedro-alvares-cabral','Pedro Álvares Cabral'),'arrive au Brésil.'],['1503',a('amerigo-vespucci','Amerigo Vespucci'),'le pamphlet Mundus Novus parle d’un « nouveau monde ».'],['1507','Martin Waldseemüller','écrit « America » sur une carte.'],['1513',a('vasco-nunez-de-balboa','Vasco Núñez de Balboa'),'voit le Pacifique depuis l’isthme de Panama.'],['1520–22',a('ferdinand-magellan','Magellan')+' et '+a('juan-sebastian-elcano','Elcano'),'un détroit au sud de l’Amérique et le premier tour du monde.'],['1538','Gérard Mercator','étend « America » au nord.'],['1642',a('abel-tasman','Abel Tasman'),'montre que l’Australie n’est pas reliée à une terre australe.'],['1648','Semion Dejnev','contourne l’extrémité orientale de l’Asie.'],['1728',a('vitus-bering','Vitus Béring'),'franchit le détroit entre l’Asie et l’Amérique.'],['v. 1730','Strahlenberg et Tatichtchev','proposent l’Oural comme frontière Europe–Asie.'],['1772–78',a('james-cook','James Cook'),'met fin au mythe de la Terra Australis et cartographie le détroit de Béring.'],['1803','Matthew Flinders','achève le tour de l’Australie.'],['1820',a('fabian-von-bellingshausen','Bellingshausen')+', Bransfield et Palmer','aperçoivent l’Antarctique.'],['1893–96',a('fridtjof-nansen','Fridtjof Nansen'),'le Fram prouve que l’Arctique est un océan.'],['1912',a('alfred-wegener','Alfred Wegener'),'propose la dérive des continents.'],['1959','Traité sur l’Antarctique','le continent est réservé à la paix et à la science.'],['2017','Zealandia','des géologues proposent un continent presque entièrement immergé.']]
 };
 var s='<div class="ci"><h3>'+T({pt:'Linha do tempo: quem desenhou os continentes',en:'Timeline: who drew the continents',es:'Línea de tiempo: quién dibujó los continentes',fr:'Chronologie : qui a dessiné les continents'})+'</h3><p class="ci-sub">'+T({pt:'Cada viagem respondeu a uma pergunta: esta terra continua ou acaba?',en:'Each voyage answered one question: does this land go on, or does it end?',es:'Cada viaje respondió a una pregunta: ¿esta tierra sigue o termina?',fr:'Chaque voyage a répondu à une question : cette terre continue-t-elle, ou s’arrête-t-elle ?'})+'</p><ol class="ci-tl">';
 T(I).forEach(function(x){s+='<li><span class="y">'+x[0]+'</span><span class="n">'+x[1]+'</span> <span class="d">'+x[2]+'</span></li>'});
 return s+'</ol></div>';
}

/* ---------- 5. mapa T-O ---------- */
function to(){
 var n={pt:['ÁSIA','EUROPA','ÁFRICA','Oriente','Mediterrâneo','Nilo','Don','Oceano'],en:['ASIA','EUROPE','AFRICA','East','Mediterranean','Nile','Don','Ocean'],es:['ASIA','EUROPA','ÁFRICA','Oriente','Mediterráneo','Nilo','Don','Océano'],fr:['ASIE','EUROPE','AFRIQUE','Orient','Méditerranée','Nil','Don','Océan']}[LG]||[];
 var svg='<svg viewBox="0 0 320 320" role="img"><circle cx="160" cy="160" r="150" fill="var(--ci-sea)"/><circle cx="160" cy="160" r="128" fill="var(--ci-off)"/>'+
 '<rect x="32" y="152" width="256" height="14" fill="var(--ci-sea)"/><rect x="153" y="160" width="14" height="128" fill="var(--ci-sea)"/>'+
 '<text x="160" y="105" text-anchor="middle" font-size="22" font-weight="700" fill="var(--ci-fg)">'+n[0]+'</text>'+
 '<text x="98" y="225" text-anchor="middle" font-size="17" font-weight="700" fill="var(--ci-fg)">'+n[1]+'</text>'+
 '<text x="222" y="225" text-anchor="middle" font-size="17" font-weight="700" fill="var(--ci-fg)">'+n[2]+'</text>'+
 '<text x="160" y="26" text-anchor="middle" font-size="11" fill="var(--ci-mu)">▲ '+n[3]+'</text>'+
 '<text x="160" y="250" text-anchor="middle" font-size="10" fill="var(--ci-fg)" transform="rotate(-90 160 250)">'+n[4]+'</text>'+
 '<text x="220" y="148" text-anchor="middle" font-size="10" fill="var(--ci-fg)">'+n[5]+'</text>'+
 '<text x="98" y="148" text-anchor="middle" font-size="10" fill="var(--ci-fg)">'+n[6]+'</text>'+
 '<text x="160" y="308" text-anchor="middle" font-size="10" fill="var(--ci-mu)">'+n[7]+'</text></svg>';
 var cap=T({pt:'À esquerda, o esquema do mapa T-O, com o leste no alto. À direita, o mapa T-O impresso em Augsburgo em 1472, numa edição das Etimologias de Isidoro de Sevilha, um dos primeiros mapas impressos da Europa. Domínio público, via Wikimedia Commons.',en:'Left: the T-O map scheme, with east at the top. Right: the T-O map printed in Augsburg in 1472 in an edition of Isidore of Seville’s Etymologies, one of the first printed maps in Europe. Public domain, via Wikimedia Commons.',es:'A la izquierda, el esquema del mapa T-O, con el este arriba. A la derecha, el mapa T-O impreso en Augsburgo en 1472, en una edición de las Etimologías de Isidoro de Sevilla, uno de los primeros mapas impresos de Europa. Dominio público, vía Wikimedia Commons.',fr:'À gauche, le schéma de la carte en T, avec l’est en haut. À droite, la carte en T imprimée à Augsbourg en 1472 dans une édition des Étymologies d’Isidore de Séville, l’une des premières cartes imprimées d’Europe. Domaine public, via Wikimedia Commons.'});
 return '<figure class="ci ci-fig"><div class="ci-2"><div style="max-width:360px;margin:0 auto;width:100%">'+svg+'</div><img loading="lazy" src="'+CDN+'T_and_O_map_Guntherus_Ziner_1472-43fc6e21-1600.webp" alt="'+T({pt:'Mapa T-O impresso em 1472',en:'T-O map printed in 1472',es:'Mapa T-O impreso en 1472',fr:'Carte en T imprimée en 1472'})+'"></div><figcaption>'+cap+' <a href="https://commons.wikimedia.org/wiki/File:T_and_O_map_Guntherus_Ziner_1472.jpg" rel="noopener">Commons</a></figcaption></figure>';
}

/* ---------- 6. Waldseemüller ---------- */
function waldseemuller(){
 return '<figure class="ci ci-fig"><img loading="lazy" src="'+CDN+'Waldseemuller_map_2-28fdfc9a-1600.webp" alt="'+T({pt:'Mapa-múndi de Waldseemüller, 1507',en:'Waldseemüller world map, 1507',es:'Mapa mundi de Waldseemüller, 1507',fr:'Planisphère de Waldseemüller, 1507'})+'"><figcaption>'+T({pt:'A Universalis Cosmographia de Waldseemüller, 1507. O nome America aparece na terra do sul, à esquerda. O único exemplar conhecido está na Biblioteca do Congresso dos EUA. Domínio público.',en:'Waldseemüller’s Universalis Cosmographia, 1507. The name America appears on the southern landmass, on the left. The only known copy is at the US Library of Congress. Public domain.',es:'La Universalis Cosmographia de Waldseemüller, 1507. El nombre America aparece en la tierra del sur, a la izquierda. El único ejemplar conocido está en la Biblioteca del Congreso de EE. UU. Dominio público.',fr:'L’Universalis Cosmographia de Waldseemüller, 1507. Le nom America apparaît sur la terre du sud, à gauche. Le seul exemplaire connu est à la Bibliothèque du Congrès des États-Unis. Domaine public.'})+' <a href="https://commons.wikimedia.org/wiki/File:Waldseemuller_map_2.jpg" rel="noopener">Commons</a></figcaption></figure>';
}

/* ---------- 7. Tordesilhas ---------- */
function tordesilhas(){
 /* recorte: lon -75..-5, lat 20..-40 ; x=(lon+75)*6, y=(20-lat)*6 */
 function q(a){return a.map(function(p){return ((p[0]+75)*6).toFixed(0)+','+((20-p[1])*6).toFixed(0)}).join(' ')}
 var sa=[[-75,12],[-60,11],[-50,1],[-35,-5],[-39,-15],[-48,-28],[-58,-38],[-62,-40],[-75,-40]];
 var af=[[-17,21],[-17,14],[-8,4],[-5,5],[-5,20]];
 var t={pt:['Bula de 1493: 100 léguas','Tordesilhas, 1494: 370 léguas','Cabo Verde','Castela','Portugal','Brasil','África','Porto Seguro (1500)'],
        en:['1493 bull: 100 leagues','Tordesillas, 1494: 370 leagues','Cape Verde','Castile','Portugal','Brazil','Africa','Porto Seguro (1500)'],
        es:['Bula de 1493: 100 leguas','Tordesillas, 1494: 370 leguas','Cabo Verde','Castilla','Portugal','Brasil','África','Porto Seguro (1500)'],
        fr:['Bulle de 1493 : 100 lieues','Tordesillas, 1494 : 370 lieues','Cap-Vert','Castille','Portugal','Brésil','Afrique','Porto Seguro (1500)']}[LG];
 var x100=(-33+75)*6,x370=(-46.6+75)*6;
 var s='<svg viewBox="0 0 420 360" role="img"><rect width="420" height="360" fill="var(--ci-sea)" rx="4"/>'+
 '<polygon points="'+q(sa)+'" fill="var(--ci-off)"/><polygon points="'+q(af)+'" fill="var(--ci-off)"/>'+
 '<polygon points="'+q([[-46.6,1],[-35,-5],[-39,-15],[-46.6,-23.5]])+'" fill="var(--ci-red)" opacity=".35"/>'+
 '<line x1="'+x100+'" y1="0" x2="'+x100+'" y2="360" stroke="var(--ci-mu)" stroke-width="2" stroke-dasharray="6 5"/>'+
 '<line x1="'+x370+'" y1="0" x2="'+x370+'" y2="360" stroke="var(--ci-red)" stroke-width="3"/>'+
 '<circle cx="'+((-23.6+75)*6)+'" cy="'+((20-16)*6)+'" r="5" fill="var(--ci-fg)"/>'+
 '<text x="'+((-23.6+75)*6+8)+'" y="'+((20-16)*6+4)+'" font-size="12" fill="var(--ci-fg)">'+t[2]+'</text>'+
 '<circle cx="'+((-39.1+75)*6)+'" cy="'+((20+16.4)*6)+'" r="4" fill="var(--ci-fg)"/>'+
 '<text x="'+((-39.1+75)*6+8)+'" y="'+((20+16.4)*6+4)+'" font-size="11" fill="var(--ci-fg)">'+t[7]+'</text>'+
 '<text x="'+(x370-6)+'" y="18" text-anchor="end" font-size="12" font-weight="700" fill="var(--ci-fg)">◀ '+t[3]+'</text>'+
 '<text x="'+(x370+6)+'" y="18" font-size="12" font-weight="700" fill="var(--ci-fg)">'+t[4]+' ▶</text>'+
 '<text x="'+(x370+6)+'" y="350" font-size="12" fill="var(--ci-red)" font-weight="700">'+t[1]+'</text>'+
 '<text x="'+(x100+6)+'" y="318" font-size="11" fill="var(--ci-mu)">'+t[0]+'</text>'+
 '<text x="120" y="190" font-size="16" font-weight="700" fill="var(--ci-fg)">'+t[5]+'</text>'+
 '<text x="380" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ci-fg)">'+t[6]+'</text></svg>';
 return '<div class="ci"><h3>'+T({pt:'De 100 para 370 léguas',en:'From 100 to 370 leagues',es:'De 100 a 370 leguas',fr:'De 100 à 370 lieues'})+'</h3><p class="ci-sub">'+T({pt:'A linha de Tordesilhas, mais a oeste, deixou o leste do Brasil (em vermelho) do lado português. Esquema sem escala exata: a posição das linhas varia conforme o cálculo das léguas.',en:'The Tordesillas line, further west, left eastern Brazil (in red) on the Portuguese side. Schematic, not to exact scale: where the lines fall depends on how the leagues are reckoned.',es:'La línea de Tordesillas, más al oeste, dejó el este de Brasil (en rojo) del lado portugués. Esquema sin escala exacta: la posición de las líneas varía según el cálculo de las leguas.',fr:'La ligne de Tordesillas, plus à l’ouest, a placé l’est du Brésil (en rouge) du côté portugais. Schéma sans échelle exacte : la position des lignes dépend du calcul des lieues.'})+'</p><div style="max-width:620px;margin:0 auto">'+s+'</div></div>';
}

/* ---------- 8. zonas cinzentas ---------- */
function zonas(){
 var Z={pt:[['México','América do Norte na geologia e no comércio; América Central na ONU; América Latina na cultura.'],['Caribe','região própria no Brasil e na ONU; anexado à América do Norte nos mapas em inglês.'],['Panamá','o istmo onde muitos mapas cortam as Américas em duas.'],['Groenlândia','plataforma norte-americana; território autônomo do Reino da Dinamarca.'],['Guiana Francesa','na América do Sul, mas parte da União Europeia.'],['Urais','fronteira Europa–Ásia proposta por volta de 1730.'],['Cáucaso','decide se o Elbrus é o ponto mais alto da Europa.'],['Sinai','faz do Egito um país em dois continentes.'],['Nova Guiné','metade indonésia (Ásia), metade Papua-Nova Guiné (Oceania).'],['Zelândia','continente quase todo submerso, proposto em 2017.']],
 en:[['Mexico','North America in geology and trade; Central America at the UN; Latin America in culture.'],['Caribbean','a region of its own in Brazil and at the UN; attached to North America on English-language maps.'],['Panama','the isthmus where many maps cut the Americas in two.'],['Greenland','North American shelf; autonomous territory of the Kingdom of Denmark.'],['French Guiana','in South America, yet part of the European Union.'],['Urals','Europe–Asia border proposed around 1730.'],['Caucasus','decides whether Elbrus is Europe’s highest peak.'],['Sinai','makes Egypt a two-continent country.'],['New Guinea','half Indonesian (Asia), half Papua New Guinea (Oceania).'],['Zealandia','a mostly submerged continent, proposed in 2017.']],
 es:[['México','América del Norte en geología y comercio; América Central en la ONU; América Latina en la cultura.'],['Caribe','región propia en Brasil y en la ONU; anexado a América del Norte en los mapas en inglés.'],['Panamá','el istmo donde muchos mapas parten las Américas en dos.'],['Groenlandia','plataforma norteamericana; territorio autónomo del Reino de Dinamarca.'],['Guayana Francesa','en América del Sur, pero parte de la Unión Europea.'],['Urales','frontera Europa–Asia propuesta hacia 1730.'],['Cáucaso','decide si el Elbrús es la cima más alta de Europa.'],['Sinaí','hace de Egipto un país en dos continentes.'],['Nueva Guinea','mitad indonesia (Asia), mitad Papúa Nueva Guinea (Oceanía).'],['Zelandia','continente casi todo sumergido, propuesto en 2017.']],
 fr:[['Mexique','Amérique du Nord pour la géologie et le commerce ; Amérique centrale à l’ONU ; Amérique latine par la culture.'],['Caraïbes','région à part au Brésil et à l’ONU ; rattachées à l’Amérique du Nord sur les cartes anglophones.'],['Panama','l’isthme où beaucoup de cartes coupent les Amériques en deux.'],['Groenland','plateau nord-américain ; territoire autonome du royaume de Danemark.'],['Guyane française','en Amérique du Sud, mais dans l’Union européenne.'],['Oural','frontière Europe–Asie proposée vers 1730.'],['Caucase','décide si l’Elbrouz est le plus haut sommet d’Europe.'],['Sinaï','fait de l’Égypte un pays sur deux continents.'],['Nouvelle-Guinée','moitié indonésienne (Asie), moitié Papouasie-Nouvelle-Guinée (Océanie).'],['Zealandia','continent presque entièrement immergé, proposé en 2017.']]}[LG];
 var pos=[[-102,23],[-75,19],[-80,9],[-42,72],[-53,4],[60,60],[44,43],[34,29],[140,-5],[170,-42]];
 var ex='';pos.forEach(function(p,i){var x=p[0]+180,y=90-p[1];ex+='<circle cx="'+x+'" cy="'+y+'" r="5.2" fill="var(--ci-red)" stroke="var(--ci-sea)" stroke-width="1"/><text x="'+x+'" y="'+(y+2.4)+'" text-anchor="middle" font-size="6.5" font-weight="700" fill="#fff">'+(i+1)+'</text>'});
 ex+='<line x1="240" y1="20" x2="240" y2="40" stroke="var(--ci-red)" stroke-width="1" stroke-dasharray="2 2"/>';
 var s='<div class="ci"><h3>'+T({pt:'Onde o mapa hesita',en:'Where the map hesitates',es:'Donde el mapa duda',fr:'Là où la carte hésite'})+'</h3><p class="ci-sub">'+T({pt:'Dez lugares que mudam de continente conforme o modelo.',en:'Ten places that change continent depending on the model.',es:'Diez lugares que cambian de continente según el modelo.',fr:'Dix lieux qui changent de continent selon le modèle.'})+'</p>'+mapa({},ex)+'<div class="ci-grid" style="margin-top:14px">';
 Z.forEach(function(z,i){s+='<div class="ci-card"><h4><span style="color:var(--ci-red)">'+(i+1)+'.</span> '+z[0]+'</h4><div style="font-size:14px">'+z[1]+'</div></div>'});
 return s+'</div></div>';
}

/* ---------- 9. sete cumes ---------- */
function cumes(){
 var N={pt:['Everest (Ásia)','Aconcágua (Am. do Sul)','Denali (Am. do Norte)','Kilimanjaro (África)','Elbrus (Europa)','Mont Blanc (Europa?)','Vinson (Antártida)','Carstensz (Oceania)','Kosciuszko (Austrália)'],
        en:['Everest (Asia)','Aconcagua (S. America)','Denali (N. America)','Kilimanjaro (Africa)','Elbrus (Europe)','Mont Blanc (Europe?)','Vinson (Antarctica)','Carstensz (Oceania)','Kosciuszko (Australia)'],
        es:['Everest (Asia)','Aconcagua (Am. del Sur)','Denali (Am. del Norte)','Kilimanjaro (África)','Elbrús (Europa)','Mont Blanc (¿Europa?)','Vinson (Antártida)','Carstensz (Oceanía)','Kosciuszko (Australia)'],
        fr:['Everest (Asie)','Aconcagua (Am. du Sud)','Denali (Am. du Nord)','Kilimandjaro (Afrique)','Elbrouz (Europe)','Mont Blanc (Europe ?)','Vinson (Antarctique)','Carstensz (Océanie)','Kosciuszko (Australie)']}[LG];
 var H=[8849,6961,6190,5895,5642,4806,4892,4884,2228],hl=[0,0,0,0,1,1,0,1,1];
 var ord=[0,1,2,3,4,6,7,5,8];
 var s='<div class="ci"><h3>'+T({pt:'Os Sete Cumes: duas listas',en:'The Seven Summits: two lists',es:'Las Siete Cumbres: dos listas',fr:'Les Sept Sommets : deux listes'})+'</h3><p class="ci-sub">'+T({pt:'Altitude em metros. Em vermelho, os cumes que mudam conforme a definição de continente: Kosciuszko (lista de Bass) ou Carstensz (lista de Messner); Elbrus ou Mont Blanc, conforme a fronteira no Cáucaso.',en:'Height in metres. In red, the summits that change with the definition of continent: Kosciuszko (Bass list) or Carstensz (Messner list); Elbrus or Mont Blanc, depending on the border in the Caucasus.',es:'Altitud en metros. En rojo, las cumbres que cambian según la definición de continente: Kosciuszko (lista de Bass) o Carstensz (lista de Messner); Elbrús o Mont Blanc, según la frontera en el Cáucaso.',fr:'Altitude en mètres. En rouge, les sommets qui changent selon la définition du continent : Kosciuszko (liste de Bass) ou Carstensz (liste de Messner) ; Elbrouz ou mont Blanc, selon la frontière dans le Caucase.'})+'</p><div class="ci-bars">';
 ord.forEach(function(i){s+='<div class="r'+(hl[i]?' h':'')+'"><span>'+N[i]+'</span><div><div class="b" style="width:'+(H[i]/8849*100).toFixed(1)+'%"></div></div><span class="v">'+H[i].toLocaleString(LG==='en'?'en-US':(LG==='pt'?'pt-BR':LG))+' m</span></div>'});
 return s+'</div></div>';
}

var F={modelos:modelos,tabela:tabela,onu:onu,linha:linha,to:to,waldseemuller:waldseemuller,tordesilhas:tordesilhas,zonas:zonas,cumes:cumes};
function run(){document.querySelectorAll('.ci-slot[data-ci]').forEach(function(el){var f=F[el.getAttribute('data-ci')];if(f&&!el.getAttribute('data-ci-ok')){try{el.innerHTML=f();el.querySelectorAll('svg [fill],svg [stroke]').forEach(function(n){var a=n.getAttribute('fill'),b=n.getAttribute('stroke');if(a)n.style.setProperty('fill',a,'important');if(b)n.style.setProperty('stroke',b,'important');});el.setAttribute('data-ci-ok','1');}catch(e){console.warn('ci',e)}}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
