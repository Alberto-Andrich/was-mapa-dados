/* burocracia-1.0.11 (20/12/2026 23h25, pedido do Alberto 23h24): = 1.0.10 + coluna de 1440 px de conteúdo (1472 com 16 px de margem, a mesma do Plantão WAS e do Mapa da home) e 5 fichas por linha (4, 3, 2 e 1 em telas menores). Desfazer: voltar para 1.0.10. */
/* burocracia-1.0.10 (20/12/2026 23h21, chat "WAS Inicial 62", pedido do Alberto 23h19): = 1.0.9 + bloco "Viajando com equipamento: Carnê ATA" (o que é, como funciona, drones, fontes oficiais) na página principal, antes das fichas (âncora #equipamento), e resumo com link para ele em cada ficha. Guia completo do Carnê ATA: na fila; quando existir, ligar os dois. Desfazer: voltar para 1.0.9. */
/* burocracia-1.0.9 (20/12/2026 23h12, chat "WAS Inicial 62", pedido do Alberto 23h12): = 1.0.8 + a lista deixa de se chamar "Países do piloto": agora "Fichas por país (199)", com os cards numerados; a busca vazia diz "na lista". Desfazer: voltar o rodapé para 1.0.8. */
/* burocracia-1.0.8 (20/12/2026 23h06, chat "WAS Inicial 62", pedido do Alberto 23h05): = 1.0.7 sem os 4 botões rápidos de passaporte (Brasil, EUA, França, Espanha já estão na lista dos 199). A escolha continua guardada no navegador (localStorage "was-buro-pass") e volta na próxima visita. Vale para a página principal e para as fichas. Desfazer: voltar o rodapé para 1.0.7 (principal) / 1.0.6 (fichas). */
/* burocracia-1.0.7 (20/12/2026, chat 58): = 1.0.6 + a página principal abre com o mundo inteiro no mapa; ícones do painel com letra branca também no tema claro. */
/* burocracia-1.0.6 (20/12/2026, chat 58): = 1.0.5 + na página principal o mapa fica no mundo inteiro (sem enquadrar), e a ficha enquadra também os países sem ficha própria. */
/* burocracia-1.0.5 (20/12/2026, chat 58, pedido do Alberto 20/12 11h31): passaporte de qualquer país (lista com os 199 passaportes, além dos 4 botões rápidos) e todos os 199 destinos; dados v2 (indice.json, pass/<XX>.json, p/<iso>.json; gerar2.py); destinos sem ficha própria abrem em /travel-requirements?pais=<iso>. Antes: 1.0.4. */
/* burocracia-1.0.4 (20/12/2026, chat 57, pedido do Alberto 12h02 e 12h04): fundo do mapa sempre escuro (#0a1622, padrão do mini mapa; no tema claro o passe do tema pintava de bege porque a seção é data-tc=alt); título, abertura e conteúdo num painel só (mesmo fundo, sem a linha e sem o sobretítulo repetido). Antes: 1.0.3. */
/* burocracia-1.0.3 (20/12/2026, chat 56, pedido do Alberto 11h31): contraste dos botões do mapa no tema claro (ícones e "Plano" legíveis), painel ao lado do mapa (embaixo no celular) com o resumo do passaporte e o país tocado; o toque no mapa mostra o resumo em vez de sair da página. Aceita também os endereços novos em inglês (/travel-requirements, /travel-requirements-<país>, /alerts): os links seguem o endereço da página aberta. Antes: 1.0.2. */
/* Burocracia WAS 1.0.2 (19/12/2026 23h53): = 1.0.1 + ícones da legenda e selos sempre com letra branca (no tema claro o passe automático do tema pintava o "?" de escuro sobre cinza, contraste 2,2).
   Burocracia WAS 1.0.1 (19/12/2026 23h50): = 1.0.0 + mapa enquadra os países do piloto (página) ou o país (ficha) depois da abertura do mini mapa, se a pessoa não mexeu; sem título repetido.
   Burocracia WAS 1.0.0 (19/12/2026, chat WAS Inicial 52): Serviço 2, piloto.
   Página /burocracia (busca, passaporte, mapa da WAS colorido pela exigência de visto, lista) e fichas /burocracia-<país>.
   Dados: dados.json (gerado por ferramentas/burocracia/gerar.py a partir do Entry Requirements Dataset,
   TravelRequirements.info, AXG Sp. z o.o., CC BY 4.0) e paises.geojson (Natural Earth 1:110m, domínio público).
   Mapa: WASmini.monta (mini-mapa da WAS) + camada de países pintada aqui. 4 línguas pelo prefixo do endereço.
   Desfazer: tirar a linha deste script do rodapé das páginas. LEIA: backup-webflow/burocracia-2026-12-19/LEIA.md */
(function(){
if(window.__buro)return;window.__buro=1;
var BASE=(document.currentScript&&document.currentScript.src)?document.currentScript.src.replace(/[^\/]*$/,''):'https://was-mapa-dados.albertoandrich.workers.dev/v1/burocracia/';
var AL=BASE.replace(/burocracia\/$/,'alerta/');
var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0,PRE=['','/en','/es','/fr'][L];
var LOC=['pt-BR','en-GB','es-ES','fr-FR'][L];
var mPag=/\/(burocracia|travel-requirements)\/?$/.test(p),mFic=p.match(/\/(?:burocracia|travel-requirements)-([a-z-]+)\/?$/);var NOVO=/travel-requirements/.test(p);function SL(k){var s=D.p[k].slug;if(!s)return (NOVO?'travel-requirements':'burocracia')+'?pais='+k;return NOVO?s.replace(/^burocracia-/,'travel-requirements-'):s;}
/* 1.0.5: qualquer destino pela página /travel-requirements?pais=<iso> */
var QP=(new URLSearchParams(location.search).get('pais')||'').toLowerCase().replace(/[^a-z]/g,'').slice(0,2);if(mPag&&QP){mPag=false;mFic=['/x'];}
if(!mPag&&!mFic)return;
function T(a){return a[L];}
var X={
h1:['Burocracia de viagem','Travel paperwork','Burocracia de viaje','Formalités de voyage'],
kick:['Serviço WAS','WAS service','Servicio WAS','Service WAS'],
intro:['O que você precisa para entrar em cada país: visto, validade do passaporte, vacinas exigidas, seguro, formulários e multas. Escolha o seu passaporte e o país.','What you need to enter each country: visa, passport validity, required vaccinations, insurance, forms and fines. Pick your passport and the country.','Lo que necesitas para entrar en cada país: visado, validez del pasaporte, vacunas exigidas, seguro, formularios y multas. Elige tu pasaporte y el país.','Ce qu’il faut pour entrer dans chaque pays : visa, validité du passeport, vaccins exigés, assurance, formulaires et amendes. Choisissez votre passeport et le pays.'],
aviso:['Confirme no consulado ou site oficial antes de viajar. As regras mudam sem aviso; cada informação traz a fonte oficial e a data em que foi conferida.','Confirm with the consulate or official website before you travel. Rules change without notice; each fact shows its official source and the date it was checked.','Confirma en el consulado o sitio oficial antes de viajar. Las reglas cambian sin aviso; cada dato trae la fuente oficial y la fecha en que se comprobó.','Vérifiez auprès du consulat ou du site officiel avant de partir. Les règles changent sans préavis ; chaque information indique sa source officielle et la date de vérification.'],
pilot:['199 países e territórios, para o passaporte de qualquer país.','199 countries and territories, for a passport from any country.','199 países y territorios, para el pasaporte de cualquier país.','199 pays et territoires, pour un passeport de n’importe quel pays.'],
pass:['Seu passaporte','Your passport','Tu pasaporte','Votre passeport'],
busca:['Busque um país','Search a country','Busca un país','Cherchez un pays'],
nada:['Nenhum país com esse nome na lista.','No country with that name in the list.','Ningún país con ese nombre en la lista.','Aucun pays de ce nom dans la liste.'],
mapa:['Mapa: exigência de visto para o passaporte escolhido. Toque num país pintado para ver o resumo.','Map: visa requirement for the chosen passport. Tap a coloured country to see a summary.','Mapa: exigencia de visado para el pasaporte elegido. Toca un país coloreado para ver el resumen.','Carte : exigence de visa pour le passeport choisi. Touchez un pays coloré pour voir le résumé.'],
pnt:['Com passaporte de %p','With a passport from %p','Con pasaporte de %p','Avec un passeport de %p'],pnn:['%n países','%n countries','%n países','%n pays'],pnd:['Toque num país pintado no mapa para ver o resumo aqui.','Tap a coloured country on the map to see its summary here.','Toca un país coloreado en el mapa para ver aquí su resumen.','Touchez un pays coloré sur la carte pour voir son résumé ici.'],pnv:['← Voltar ao resumo','← Back to the summary','← Volver al resumen','← Retour au résumé'],
paises:['Fichas por país','Country pages','Fichas por país','Fiches par pays'],
ficha:['Ver a ficha','Open the page','Ver la ficha','Voir la fiche'],
estadia:['Estadia de até %d dias','Stay up to %d days','Estancia de hasta %d días','Séjour jusqu’à %d jours'],
ext:['prorrogável por %d dias','extendable by %d days','prorrogable %d días','prolongeable de %d jours'],
casa:['É o país do seu passaporte.','This is your passport’s country.','Es el país de tu pasaporte.','C’est le pays de votre passeport.'],
visto:['Visto e estadia','Visa and stay','Visado y estancia','Visa et séjour'],
tipos:['Tipos de visto ou autorização','Visa or authorisation types','Tipos de visado o autorización','Types de visa ou d’autorisation'],
taxa:['taxa','fee','tasa','frais'],pedir:['pedir no site oficial','apply on the official site','solicitar en el sitio oficial','demander sur le site officiel'],
passp:['Validade do passaporte','Passport validity','Validez del pasaporte','Validité du passeport'],
vac:['Vacinas exigidas na entrada','Vaccinations required on entry','Vacunas exigidas en la entrada','Vaccins exigés à l’entrée'],
novac:['Nenhuma vacina exigida na entrada segundo as fontes oficiais lidas.','No vaccination required on entry according to the official sources read.','Ninguna vacuna exigida en la entrada según las fuentes oficiales leídas.','Aucun vaccin exigé à l’entrée selon les sources officielles lues.'],
seguro:['Seguro de viagem','Travel insurance','Seguro de viaje','Assurance voyage'],
volta:['Passagem de volta ou de saída','Return or onward ticket','Billete de vuelta o de salida','Billet retour ou de sortie'],
din:['Comprovação de dinheiro','Proof of funds','Prueba de fondos','Justificatif de ressources'],
forms:['Formulários e registros','Forms and registrations','Formularios y registros','Formulaires et enregistrements'],
noforms:['Nenhum formulário listado pelas fontes oficiais lidas.','No form listed by the official sources read.','Ningún formulario listado por las fuentes oficiales leídas.','Aucun formulaire listé par les sources officielles lues.'],
multa:['Ficar além do prazo','Overstaying','Quedarse más del plazo','Dépassement de séjour'],
obr:['Obrigatório','Required','Obligatorio','Obligatoire'],opc:['Opcional','Optional','Opcional','Facultatif'],
nobr:['Não obrigatório','Not required','No obligatorio','Non obligatoire'],
semfonte:['Nenhuma fonte oficial lida diz que é obrigatório.','No official source read says it is required.','Ninguna fuente oficial leída dice que sea obligatorio.','Aucune source officielle lue ne dit que c’est obligatoire.'],
todos:['para todos','for everyone','para todos','pour tous'],pedevisto:['para quem pede visto','for visa applicants','para quien solicita visado','pour les demandeurs de visa'],
antes:['antes da viagem','before travel','antes del viaje','avant le voyage'],chegada:['na chegada','on arrival','a la llegada','à l’arrivée'],
pordia:['por dia','per day','por día','par jour'],
fonte:['Fonte','Source','Fuente','Source'],conf:['conferido em','checked on','comprobado el','vérifié le'],
orig:['Texto da fonte (em inglês)','Source text','Texto de la fuente (en inglés)','Texte de la source (en anglais)'],
dest:['Destinos da WAS neste país','WAS destinations in this country','Destinos de la WAS en este país','Destinations WAS dans ce pays'],
alerta:['Veja também os avisos de segurança no Alerta WAS','See also the safety notices in WAS Alert','Mira también los avisos de seguridad en Alerta WAS','Voir aussi les avis de sécurité dans l’Alerte WAS'],
todas:['← Todos os países','← All countries','← Todos los países','← Tous les pays'],
fontes:['Fontes oficiais principais','Main official sources','Fuentes oficiales principales','Principales sources officielles'],
atual:['Ficha do país atualizada pela base em','Country record updated by the dataset on','Ficha del país actualizada por la base el','Fiche du pays mise à jour par la base le'],
cred:['Dados: ','Data: ','Datos: ','Données : '],
mud:['. Seleção, resumo e tradução dos rótulos pela WAS; textos das fontes no original.','. Selection, summary and label translation by WAS; source texts in the original.','. Selección, resumen y traducción de las etiquetas por la WAS; textos de las fuentes en el original.','. Sélection, résumé et traduction des libellés par la WAS ; textes des sources en version originale.'],
mapaf:['Contornos dos países: Natural Earth (domínio público).','Country outlines: Natural Earth (public domain).','Contornos de los países: Natural Earth (dominio público).','Contours des pays : Natural Earth (domaine public).']
};
var REQ={'visa-free':['ok',['Sem visto','No visa needed','Sin visado','Sans visa']],
'freedom-of-movement':['ok',['Livre circulação (UE e EEE)','Freedom of movement (EU/EEA)','Libre circulación (UE y EEE)','Libre circulation (UE et EEE)']],
'eta':['eta',['Autorização eletrônica (ETA)','Electronic travel authorisation (ETA)','Autorización electrónica (ETA)','Autorisation électronique (ETA)']],
'evisa':['ev',['Visto eletrônico (e-visa)','e-Visa','Visado electrónico','Visa électronique']],
'visa-on-arrival':['ev',['Visto na chegada','Visa on arrival','Visado a la llegada','Visa à l’arrivée']],
'travel-permit':['ev',['Permissão de viagem','Travel permit','Permiso de viaje','Permis de voyage']],
'embassy-visa':['vr',['Visto no consulado','Embassy visa','Visado en el consulado','Visa au consulat']],
'visa-required':['vr',['Visto exigido (consulado)','Visa required (consulate)','Visado obligatorio (consulado)','Visa obligatoire (consulat)']],
'banned':['ban',['Entrada proibida','Entry banned','Entrada prohibida','Entrée interdite']],
'unconfirmed':['unc',['Não confirmado','Unconfirmed','No confirmado','Non confirmé']]};
var CAT={ok:['#1b7f3b','✓'],eta:['#1f6fb2','e'],ev:['#a16207','!'],vr:['#c2410c','‼'],ban:['#b91c1c','✕'],unc:['#4b5563','?']};
var CATN={ok:['Sem visto','No visa','Sin visado','Sans visa'],eta:['Autorização eletrônica','e-Authorisation','Autorización electrónica','Autorisation électronique'],ev:['Visto eletrônico ou na chegada','e-Visa or on arrival','Visado electrónico o a la llegada','Visa électronique ou à l’arrivée'],vr:['Visto no consulado','Consulate visa','Visado en el consulado','Visa au consulat'],ban:['Entrada proibida','Entry banned','Entrada prohibida','Entrée interdite'],unc:['Não confirmado','Unconfirmed','No confirmado','Non confirmé']};
var REG={'6-months-on-arrival':['Validade mínima de 6 meses na chegada.','At least 6 months’ validity on arrival.','Validez mínima de 6 meses a la llegada.','Validité d’au moins 6 mois à l’arrivée.'],
'3-months-beyond-departure':['Válido por pelo menos 3 meses depois da data de saída.','Valid for at least 3 months after departure.','Válido al menos 3 meses después de la salida.','Valide au moins 3 mois après la sortie.'],
'valid-for-stay':['Válido durante toda a estadia.','Valid for the whole stay.','Válido durante toda la estancia.','Valide pendant tout le séjour.'],
'other':['Regra própria: veja o texto da fonte.','Specific rule: see the source text.','Regla propia: mira el texto de la fuente.','Règle spécifique : voir le texte de la source.']};
var VAC={'yellow-fever':['Febre amarela','Yellow fever','Fiebre amarilla','Fièvre jaune'],'polio':['Poliomielite','Polio','Poliomielitis','Poliomyélite'],'malaria':['Malária','Malaria','Malaria','Paludisme']};
var QD={'arriving-from-risk-country':['exigida de quem chega de país com risco de transmissão','required if arriving from a country with risk of transmission','exigida a quien llega de un país con riesgo de transmisión','exigé si vous arrivez d’un pays à risque de transmission'],
'recommended':['recomendada, não exigida (converse com um médico)','recommended, not required (talk to a doctor)','recomendada, no exigida (consulta a un médico)','recommandé, non exigé (parlez-en à un médecin)'],
'always':['exigida de todos','required for everyone','exigida a todos','exigé pour tous']};
var PN={BR:['Brasil','Brazil','Brasil','Brésil'],US:['Estados Unidos','United States','Estados Unidos','États-Unis'],FR:['França','France','Francia','France'],ES:['Espanha','Spain','España','Espagne']};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function dt(s){if(!s)return '';var d=new Date(s+'T12:00:00Z');return isNaN(d)?esc(s):d.toLocaleDateString(LOC,{day:'numeric',month:'short',year:'numeric'});}
function jget(u){return fetch(u,{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();});}
function fonte(f){if(!f||!f.url)return '';return '<p class="bu-f">'+T(X.fonte)+': <a href="'+esc(f.url)+'" target="_blank" rel="noopener">'+esc(f.name||f.url.replace(/^https?:\/\//,'').split('/')[0])+'</a>'+(f.lastVerified?' · '+T(X.conf)+' '+dt(f.lastVerified):'')+'</p>';}
function orig(t){return t?'<details class="bu-o"><summary>'+T(X.orig)+'</summary><p lang="en">'+esc(t)+'</p></details>':'';}
function pnome(q){return PN[q]?T(PN[q]):nomeP(q.toLowerCase());}
function nomeP(k){return (NM[k]&&NM[k][L])||(D&&D.p[k]&&D.p[k].en)||k.toUpperCase();}
function selo(r){var q=REQ[r]||REQ.unconfirmed,c=CAT[q[0]];return '<span class="bu-s" style="background:'+c[0]+'"><b aria-hidden="true">'+c[1]+'</b> '+esc(T(q[1]))+'</span>';}
function cat(r){return (REQ[r]||REQ.unconfirmed)[0];}
var D=null,NM={},BX=null,PS='BR';
try{var qs=(location.search.match(/[?&]pass=([A-Za-z]{2})/)||[])[1];PS=(qs||localStorage.getItem('was-buro-pass')||'BR').toUpperCase();}catch(e){}
function css(){if(document.getElementById('bu-css'))return;var st=document.createElement('style');st.id='bu-css';
var A='html:not(#bu_a):not(#bu_b):not(#bu_c) ',C='html[data-tema="claro"]:not(#bu_a):not(#bu_b):not(#bu_c) ';
st.textContent=
A+'[data-buro]{background:#0d1117!important;color:#e6edf3!important;padding:48px 0 56px}'+C+'[data-buro]{background:#e9e4d8!important;color:#1a1d21!important}'+
'.bu{max-width:1472px;margin:0 auto;padding:0 16px;font-size:17px;line-height:1.55}'+
A+'.bu h2,'+A+'.bu h3,'+A+'.bu p,'+A+'.bu li,'+A+'.bu summary,'+A+'.bu label{color:#e6edf3!important}'+C+'.bu h2,'+C+'.bu h3,'+C+'.bu p,'+C+'.bu li,'+C+'.bu summary,'+C+'.bu label{color:#1a1d21!important}'+
A+'.bu .bu-m,'+A+'.bu .bu-f{color:#9aa4b2!important}'+C+'.bu .bu-m,'+C+'.bu .bu-f{color:#4a5360!important}'+
A+'.bu a{color:#ff8a80!important}'+C+'.bu a{color:#a3180f!important}'+
'.bu h2{font-size:30px;margin:0 0 12px;line-height:1.2}.bu h3{font-size:21px;margin:0 0 8px}.bu-k{font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin:0 0 6px;font-weight:700}'+
A+'.bu-k{color:#ff8a80!important}'+C+'.bu-k{color:#a3180f!important}'+
'.bu-av{border-left:5px solid #b90000;padding:12px 16px;margin:16px 0 22px;border-radius:4px}'+A+'.bu-av{background:#1c2330!important}'+C+'.bu-av{background:#fff!important}'+
'.bu-pb{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0 18px}.bu-pb span{font-weight:700;margin-right:4px}.bu-pb .bu-ps{height:36px;max-width:220px;padding:0 8px;border:1px solid #3a434e;border-radius:2px;background:#11161d;color:#fff;font:inherit}'+
'.bu-pb button{display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:7px 14px;font:inherit;font-size:15px;cursor:pointer;border:2px solid transparent}'+
'.bu-pb img{width:22px;height:15px;object-fit:cover;border-radius:2px}'+
A+'.bu-pb button{background:#1c2330!important;color:#e6edf3!important;border-color:#3a4556!important}'+C+'.bu-pb button{background:#fff!important;color:#1a1d21!important;border-color:#b9b2a3!important}'+
A+'.bu-pb button[aria-pressed="true"]{background:#e6edf3!important;color:#0d1117!important;border-color:#e6edf3!important}'+C+'.bu-pb button[aria-pressed="true"]{background:#1a1d21!important;color:#fff!important;border-color:#1a1d21!important}'+
'.bu-q{position:relative;max-width:460px;margin:0 0 18px}.bu-q input{width:100%;box-sizing:border-box;padding:11px 14px;font:inherit;border-radius:8px;border:2px solid}'+
A+'.bu-q input{background:#161b22!important;color:#e6edf3!important;border-color:#3a4556!important}'+C+'.bu-q input{background:#fff!important;color:#1a1d21!important;border-color:#8a8373!important}'+
'.bu-sg{list-style:none;margin:4px 0 0;padding:0;position:absolute;left:0;right:0;z-index:5;border-radius:8px;overflow:hidden;box-shadow:0 8px 24px rgba(0,0,0,.35)}.bu-sg li{padding:9px 14px;cursor:pointer}'+
A+'.bu-sg li{background:#1c2330!important}'+C+'.bu-sg li{background:#fff!important}'+A+'.bu-sg li[aria-selected="true"]{background:#2d3748!important}'+C+'.bu-sg li[aria-selected="true"]{background:#efe9dc!important}'+
'.bu-s{display:inline-flex;align-items:center;gap:6px;color:#fff!important;border-radius:6px;padding:3px 10px;font-size:15px;font-weight:700;line-height:1.4}.bu-s b{font-size:14px}'+
'.bu-map{margin:6px 0 10px;min-height:380px}'+C+'.bu-map .wmm-bt{background:rgba(17,22,29,.92)!important;color:#fff!important;border-color:#2a3340!important}'+C+'.bu-map .wmm-bt svg,'+C+'.bu-map .wmm-bt svg path{stroke:#fff!important}'+C+'.bu-map .wmm-pj button{color:#fff!important}'+C+'.bu-map .wmm-pj{background:rgba(17,22,29,.92)!important}'+C+'.bu-map .wmm-fs{background:#fff!important}'+C+'.bu-map .wmm-fs svg,'+C+'.bu-map .wmm-fs svg path{stroke:#1a1d21!important}'+'.bu-pn{box-sizing:border-box;padding:18px 18px 16px;font-size:15px;line-height:1.45}.bu-map .wmm-fw .bu-pn{position:absolute;inset:0;overflow:auto;padding-right:58px}'+'.bu-pn>.bu-pnw{margin:0 0 14px;border-radius:10px}.bu-pn h4{font-size:18px;margin:0 0 6px;line-height:1.25;display:flex;align-items:center;gap:8px}.bu-pn h4 img{width:30px;height:20px;object-fit:cover;border-radius:3px}'+'.bu-pn ul{list-style:none;margin:10px 0;padding:0}.bu-pn li{display:flex;align-items:center;gap:8px;margin:6px 0}.bu-pn li i{display:inline-flex;width:20px;height:20px;border-radius:4px;color:#fff!important;font-style:normal;font-size:12px;font-weight:700;align-items:center;justify-content:center}.bu-pn li b{min-width:1.4em;text-align:right}'+'.bu-map .wmm-fw .bu-pnc{font-size:13px;padding:12px 48px 12px 12px}.bu-pnc h4{font-size:15px}.bu-pnc h4 img{width:22px;height:15px}.bu-pnc li i{width:16px;height:16px;font-size:10px}'+'.bu-pn button{all:unset;cursor:pointer;font-size:14px;margin-bottom:10px;display:inline-block}.bu-pn .bu-s{margin:6px 0}.bu-pn p{margin:6px 0}'+A+'.bu-pn{background:#11161d!important;color:#e6edf3!important}'+C+'.bu-pn{background:#fff!important;color:#1a1d21!important}'+A+'.bu-pn button{color:#ff8a80!important}'+C+'.bu-pn button{color:#a3180f!important}'+A+'.bu-pnb{background:#161b22!important;border:1px solid #2d3748!important;border-radius:10px;margin:0 0 14px}'+C+'.bu-pnb{background:#fff!important;border:1px solid #d8d1c2!important;border-radius:10px;margin:0 0 14px}'+
'.bu-lg{display:flex;flex-wrap:wrap;gap:8px 16px;margin:8px 0 26px;padding:0;list-style:none;font-size:15px}.bu-lg li{display:flex;align-items:center;gap:6px}.bu-lg i{display:inline-flex;width:20px;height:20px;border-radius:4px;color:#fff;font-style:normal;font-size:12px;font-weight:700;align-items:center;justify-content:center}'+
'.bu-g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin:12px 0 24px}@media (max-width:1199px){.bu-g{grid-template-columns:repeat(4,minmax(0,1fr))}}@media (max-width:959px){.bu-g{grid-template-columns:repeat(3,minmax(0,1fr))}}@media (max-width:719px){.bu-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:479px){.bu-g{grid-template-columns:1fr}}'+
'.bu-c{border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;gap:8px;text-decoration:none!important}'+A+'.bu-c{background:#161b22!important;border:1px solid #2d3748!important}'+C+'.bu-c{background:#fff!important;border:1px solid #d8d1c2!important}'+
'.bu-c .bu-cn{display:flex;align-items:center;gap:10px;font-weight:700;font-size:19px}.bu-c img{width:34px;height:23px;object-fit:cover;border-radius:3px}'+
A+'.bu-c .bu-cn{color:#e6edf3!important}'+C+'.bu-c .bu-cn{color:#1a1d21!important}'+A+'.bu-c .bu-cl{color:#ff8a80!important}'+C+'.bu-c .bu-cl{color:#a3180f!important}'+
'.bu-b{border-radius:10px;padding:16px 18px;margin:0 0 14px}'+A+'.bu-b{background:#161b22!important;border:1px solid #2d3748!important}'+C+'.bu-b{background:#fff!important;border:1px solid #d8d1c2!important}'+
'.bu-b p{margin:4px 0}.bu-f{font-size:14px;margin-top:8px!important}.bu-o{margin-top:6px;font-size:15px}.bu-o summary{cursor:pointer;font-size:14px}'+
'.bu-hd{display:flex;align-items:center;gap:14px;margin:0 0 10px}.bu-hd img{width:56px;height:38px;object-fit:cover;border-radius:4px;box-shadow:0 1px 3px rgba(0,0,0,.4)}'+
'.bu-tl{margin:6px 0;padding-left:20px}.bu-tl li{margin:4px 0}'+
'.bu-cr{font-size:14px;margin-top:22px}'+
A+'.bu-lg i,'+A+'.bu-pn li i,'+A+'.bu-s,'+A+'.bu-s b{color:#fff!important}'+'@media (max-width:600px){.bu{font-size:16px}.bu h2{font-size:25px}.bu-map{min-height:300px}}'+A+'.bu-map .wmm,'+C+'.bu-map .wmm{background:#0a1622!important}'+'html:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) header.pg-avex-section,html:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) section.dw-section,html:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) [data-buro]{background:#0d1117!important;border:0!important}'+'html[data-tema="claro"]:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) header.pg-avex-section,html[data-tema="claro"]:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) section.dw-section,html[data-tema="claro"]:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) [data-buro]{background:#e9e4d8!important;border:0!important}'+'html:has([data-buro]):not(#bu_a):not(#bu_b):not(#bu_c):not(#bu_d):not(#bu_e):not(#bu_f):not(#bu_g) section.dw-section{padding-bottom:8px!important}'+A+'[data-buro]{padding-top:8px!important}'+'.bu-k{display:none!important}';
document.head.appendChild(st);}
function pbar(){var Q=['BR','US','FR','ES'];if(Q.indexOf(PS)<0)Q=Q.concat([PS]);var outros=D.passaportes.slice().sort(function(a,b){return pnome(a).localeCompare(pnome(b),LOC);});
return '<div class="bu-pb" role="group" aria-label="'+esc(T(X.pass))+'"><span>'+T(X.pass)+':</span>'+'<select class="bu-ps" aria-label="'+esc(T(X.pass))+'">'+outros.map(function(q){return '<option value="'+q+'"'+(q===PS?' selected':'')+'>'+esc(pnome(q))+'</option>';}).join('')+'</select></div>';}
function ligaPbar(root,fn){var sl=root.querySelector('.bu-ps');function troca(q){PS=q;try{localStorage.setItem('was-buro-pass',PS);var u=new URL(location.href);u.searchParams.set('pass',PS);history.replaceState(null,'',u.pathname+u.search+u.hash);}catch(e){}
root.querySelectorAll('[data-pp]').forEach(function(x){x.setAttribute('aria-pressed',String(x.getAttribute('data-pp')===PS));});if(sl)sl.value=PS;carregaPass(PS).then(fn);}
if(sl)sl.addEventListener('change',function(){troca(sl.value);});
root.querySelectorAll('[data-pp]').forEach(function(b){b.addEventListener('click',function(){troca(b.getAttribute('data-pp'));return;PS=b.getAttribute('data-pp');try{localStorage.setItem('was-buro-pass',PS);var u=new URL(location.href);u.searchParams.set('pass',PS);history.replaceState(null,'',u.pathname+u.search+u.hash);}catch(e){}
root.querySelectorAll('[data-pp]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});fn();});});}
function linha(k){var x=D.p[k].pp[PS];if(!x)return '';if(k===PS.toLowerCase())return '<p class="bu-m">'+T(X.casa)+'</p>';
return selo(x.r)+(x.dias?'<p class="bu-m">'+T(X.estadia).replace('%d',x.dias)+(x.ext?', '+T(X.ext).replace('%d',x.ext):'')+'</p>':'');}
/* ---------- mapa ---------- */
var MP=null,GEO=null;
function cores(){return {type:'FeatureCollection',features:(GEO.features||[]).map(function(f){var k=f.properties.iso,x=D.p[k]&&D.p[k].pp[PS];var c=x?CAT[cat(x.r)][0]:'#4b5563';return {type:'Feature',properties:{iso:k,c:c,n:nomeP(k)},geometry:f.geometry};})};}
function mapa(fig,centro){if(!window.WASmini)return;var cfg={k:'D',so:1,pts:[],sel:-1};if(centro)cfg.c=centro;
var o=window.WASmini.monta(fig,cfg);if(!o||!o.pronto)return;
var poe=function(){if(PNL&&document.contains(PNL))return;var fw=fig.querySelector('.wmm-fw');PNL=document.createElement('div');PNL.className='bu-pn';PNL.setAttribute('aria-live','polite');
var fwl=fw?fw.getBoundingClientRect().width:0;if(fw&&getComputedStyle(fw).display!=='none'&&!/baixo/.test(fw.className)&&fwl>=180){if(fwl<280)PNL.className='bu-pn bu-pnc';fw.appendChild(PNL);}else{PNL.className='bu-pn bu-pnb';fig.parentNode.insertBefore(PNL,fig.nextSibling);}painel(mFic?(Object.keys(D.p).filter(function(q){return SL(q)===mFic[0].replace(/^\/|\/$/g,'');})[0]||null):null);};
o.pronto.then(poe).catch(function(){});setTimeout(poe,1500);
Promise.all([o.pronto,jget(BASE+'paises-v2.geojson')]).then(function(r){GEO=r[1];var map=o.map;if(!map)return;MP=map;
var add=function(){if(map.getSource('bu'))return;map.addSource('bu',{type:'geojson',data:cores()});
var ant=(map.getStyle().layers||[]).filter(function(l){return l.type==='symbol';})[0];
map.addLayer({id:'bu-fill',type:'fill',source:'bu',paint:{'fill-color':['get','c'],'fill-opacity':0.72}},ant&&ant.id);
map.addLayer({id:'bu-line',type:'line',source:'bu',paint:{'line-color':'#ffffff','line-width':1,'line-opacity':0.85}},ant&&ant.id);
map.on('click','bu-fill',function(e){var f=e.features&&e.features[0];if(!f)return;var k=f.properties.iso;if(!D.p[k])return;if(mFic){if(SL(k)!==mFic[0].replace(/^\/|\/$/g,''))location.href=PRE+'/'+SL(k)+(SL(k).indexOf('?')<0?'?':'&')+'pass='+PS;return;}painel(k);if(PNL&&PNL.classList.contains('bu-pnb')&&PNL.scrollIntoView)PNL.scrollIntoView({block:'nearest',behavior:'smooth'});});
map.on('mouseenter','bu-fill',function(){map.getCanvas().style.cursor='pointer';});map.on('mouseleave','bu-fill',function(){map.getCanvas().style.cursor='';});};
var mexeu=0;['dragstart','wheel','touchstart'].forEach(function(ev){map.getCanvasContainer().addEventListener(ev,function(){mexeu=1;},{passive:true});});
var bb=function(fs){var w=180,s=90,e=-180,n=-90;(function v(c){if(typeof c[0]==='number'){if(c[0]<w)w=c[0];if(c[0]>e)e=c[0];if(c[1]<s)s=c[1];if(c[1]>n)n=c[1];}else c.forEach(v);})(fs.map(function(f){return f.geometry.coordinates;}));return [[w,s],[e,n]];};
var enq=function(){if(mexeu)return;if(!mFic){try{map.fitBounds([[-170,-56],[180,76]],{padding:10,duration:1800,maxZoom:2});}catch(e){}return;}var fs=(GEO.features||[]).filter(function(f){return D.p[f.properties.iso]&&SL(f.properties.iso)===mFic[0].replace(/^\/|\/$/g,'');});if(!fs.length)return;try{map.fitBounds(bb(fs),{padding:30,duration:1800,maxZoom:mFic?5:3});}catch(e){}};
if(map.isStyleLoaded())add();else map.once('load',add);setTimeout(add,2500);setTimeout(enq,5200);}).catch(function(){});}
function pinta(){if(MP&&MP.getSource('bu')&&GEO)MP.getSource('bu').setData(cores());painel(PK);}
var PNL=null,PK=null;
function painel(k){PK=k||null;if(!PNL||!D)return;var h='';
if(PK&&D.p[PK]){var x=D.p[PK].pp[PS]||{};h=(mFic?'':'<button type="button" data-pv>'+T(X.pnv)+'</button>')+'<h4><img src="'+AL+'bandeiras/'+PK+'.png" alt="">'+esc(nomeP(PK))+'</h4>'+(PK===PS.toLowerCase()?'<p>'+T(X.casa)+'</p>':selo(x.r)+(x.dias?'<p>'+T(X.estadia).replace('%d',x.dias)+(x.ext?', '+T(X.ext).replace('%d',x.ext):'')+'.</p>':''))+(mFic?'':'<p><a href="'+PRE+'/'+SL(PK)+(SL(PK).indexOf('?')<0?'?':'&')+'pass='+PS+'">'+T(X.ficha)+' →</a></p>');}
else{var n={};Object.keys(D.p).forEach(function(q){var x=D.p[q].pp[PS];if(!x||q===PS.toLowerCase())return;var c=cat(x.r);n[c]=(n[c]||0)+1;});
h='<h4><img src="'+AL+'bandeiras/'+PS.toLowerCase()+'.png" alt="">'+esc(T(X.pnt).replace('%p',pnome(PS)))+'</h4><p class="bu-m">'+T(X.pnn).replace('%n',Object.keys(D.p).length)+'</p><ul>'+['ok','eta','ev','vr','ban','unc'].filter(function(c){return n[c];}).map(function(c){return '<li><i style="background:'+CAT[c][0]+'" aria-hidden="true">'+CAT[c][1]+'</i><b>'+n[c]+'</b> '+esc(T(CATN[c]))+'</li>';}).join('')+'</ul><p class="bu-m">'+T(X.pnd)+'</p>';}
PNL.innerHTML=h;var v=PNL.querySelector('[data-pv]');if(v)v.addEventListener('click',function(){painel(null);});}

function legenda(){return '<ul class="bu-lg">'+['ok','eta','ev','vr','ban','unc'].map(function(k){return '<li><i style="background:'+CAT[k][0]+'" aria-hidden="true">'+CAT[k][1]+'</i>'+esc(T(CATN[k]))+'</li>';}).join('')+'</ul>';}
/* ---------- página principal ---------- */
function principal(el){var ks=Object.keys(D.p).sort(function(a,b){return nomeP(a).localeCompare(nomeP(b),LOC);});
el.innerHTML='<section class="bu" id="burocracia"><p class="bu-k">'+T(X.kick)+' · '+T(X.h1)+'</p><div class="bu-av"><p><strong>'+T(X.aviso)+'</strong></p><p class="bu-m">'+T(X.pilot)+'</p></div>'+
pbar()+'<div class="bu-q"><label for="bu-in" class="bu-m">'+T(X.busca)+'</label><input id="bu-in" type="search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="bu-sg" aria-autocomplete="list" placeholder="'+esc(T(X.busca))+'…"><ul class="bu-sg" id="bu-sg" role="listbox" hidden></ul></div>'+
'<p class="bu-m">'+T(X.mapa)+'</p><figure class="bu-map" aria-label="'+esc(T(X.mapa))+'"></figure>'+legenda()+
eqBox()+'<h3>'+T(X.paises)+' ('+ks.length+')</h3><div class="bu-g"></div>'+credito()+'</section>';
var g=el.querySelector('.bu-g');
function cards(){g.innerHTML=ks.map(function(k,i){return '<a class="bu-c" href="'+PRE+'/'+SL(k)+(SL(k).indexOf('?')<0?'?':'&')+'pass='+PS+'"><span class="bu-cn"><span class="bu-nr" style="opacity:.7;font-size:.82em;font-variant-numeric:tabular-nums;min-width:2.1em">'+(i+1)+'.</span><img src="'+AL+'bandeiras/'+k+'.png" alt="">'+esc(nomeP(k))+'</span>'+linha(k)+'<span class="bu-cl">'+T(X.ficha)+' →</span></a>';}).join('');}
cards();if(location.hash==='#equipamento')setTimeout(function(){var e=document.getElementById('equipamento');if(e)e.scrollIntoView({block:'start'});},800);ligaPbar(el,function(){cards();pinta();});mapa(el.querySelector('.bu-map'));
var inp=el.querySelector('#bu-in'),sg=el.querySelector('#bu-sg'),sel=-1,hits=[];
function sa(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');}
function mostra(){var q=sa(inp.value.trim());if(!q){sg.hidden=true;inp.setAttribute('aria-expanded','false');return;}
hits=ks.filter(function(k){return (NM[k]||[]).concat([D.p[k].en,k]).some(function(n){return sa(n).indexOf(q)>=0;});});sel=hits.length?0:-1;
sg.innerHTML=hits.length?hits.map(function(k,i){return '<li role="option" id="bu-o'+i+'" aria-selected="'+(i===sel)+'" data-k="'+k+'">'+esc(nomeP(k))+'</li>';}).join(''):'<li role="option" aria-disabled="true">'+T(X.nada)+'</li>';
sg.hidden=false;inp.setAttribute('aria-expanded','true');}
function vai(k){location.href=PRE+'/'+SL(k)+(SL(k).indexOf('?')<0?'?':'&')+'pass='+PS;}
inp.addEventListener('input',mostra);
inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'||e.key==='ArrowUp'){if(!hits.length)return;e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:hits.length-1))%hits.length;sg.querySelectorAll('li').forEach(function(li,i){li.setAttribute('aria-selected',String(i===sel));});inp.setAttribute('aria-activedescendant','bu-o'+sel);}
else if(e.key==='Enter'&&sel>=0&&hits[sel]){e.preventDefault();vai(hits[sel]);}else if(e.key==='Escape'){sg.hidden=true;}});
sg.addEventListener('click',function(e){var li=e.target.closest('li[data-k]');if(li)vai(li.getAttribute('data-k'));});}
/* ---------- ficha ---------- */
function obr(o,sim){if(!o)return '';var s=o.obr===true?'<strong>'+T(X.obr)+'</strong>'+(o.quem==='all'?' '+T(X.todos):o.quem==='visa-applicants'?' '+T(X.pedevisto):''):o.obr===false?T(X.nobr):T(X.semfonte);return '<p>'+s+'</p>';}
function ficha(el,k){jget(BASE+'v2/p/'+k+'.json').then(function(c){Object.keys(c.pp).forEach(function(q){var x=c.pp[q];x.tipos=(x.tipos||[]).map(function(i){return c.vt[i];}).filter(Boolean);if(!x.fonte)x.fonte=c.fd;});c.slug=D.p[k].slug;D.p[k]=c;ficha0(el,k);}).catch(function(){});}
function ficha0(el,k){var c=D.p[k];
function corpo(){var x=c.pp[PS]||{},h='';
h+='<div class="bu-b"><h3>'+T(X.visto)+'</h3>'+(k===PS.toLowerCase()?'<p>'+T(X.casa)+'</p>':selo(x.r)+(x.dias?'<p>'+T(X.estadia).replace('%d',x.dias)+(x.ext?', '+T(X.ext).replace('%d',x.ext):'')+'.</p>':''));
if(x.tipos&&x.tipos.length&&k!==PS.toLowerCase())h+='<p class="bu-m" style="margin-top:10px">'+T(X.tipos)+':</p><ul class="bu-tl">'+x.tipos.map(function(t){return '<li lang="en">'+esc(t.n)+(t.taxa?' · '+T(X.taxa)+' '+esc(t.taxa[0])+' '+esc(t.taxa[1]):'')+(t.url?' · <a href="'+esc(t.url)+'" target="_blank" rel="noopener" lang="'+['pt','en','es','fr'][L]+'">'+T(X.pedir)+'</a>':'')+'</li>';}).join('')+'</ul>';
h+=orig(x.nota)+fonte(x.fonte)+'</div>';
var pv=c.passaporte;h+='<div class="bu-b"><h3>'+T(X.passp)+'</h3><p>'+esc(T(REG[pv.regra]||REG.other))+'</p>'+orig(pv.t)+fonte(pv.fonte)+'</div>';
var vs=(c.vac||[]).filter(function(v){return v.quando!=='recommended';}),vr=(c.vac||[]).filter(function(v){return v.quando==='recommended';});
h+='<div class="bu-b"><h3>'+T(X.vac)+'</h3>'+(vs.length?vs.map(function(v){return '<p><strong>'+esc(T(VAC[v.id]||[v.id,v.id,v.id,v.id]))+'</strong>: '+esc(T(QD[v.quando]||QD.always))+(v.cert==='ICVP'?' (CIVP)':'')+'.</p>'+orig(v.t)+fonte(v.fonte);}).join(''):'<p>'+T(X.novac)+'</p>')+
vr.map(function(v){return '<p class="bu-m">'+esc(T(VAC[v.id]||[v.id,v.id,v.id,v.id]))+': '+esc(T(QD.recommended))+'.</p>'+fonte(v.fonte);}).join('')+'</div>';
h+='<div class="bu-b"><h3>'+T(X.seguro)+'</h3>'+obr(c.seguro)+orig(c.seguro.t)+fonte(c.seguro.fonte)+'</div>';
h+='<div class="bu-b"><h3>'+T(X.volta)+'</h3>'+obr(c.volta)+orig(c.volta.t)+fonte(c.volta.fonte)+'</div>';
h+='<div class="bu-b"><h3>'+T(X.din)+'</h3>'+obr(c.dinheiro)+orig(c.dinheiro.t)+fonte(c.dinheiro.fonte)+'</div>';
h+='<div class="bu-b"><h3>'+T(X.forms)+'</h3>'+(c.forms.length?'<ul class="bu-tl">'+c.forms.map(function(f){return '<li><span lang="en">'+(f.url?'<a href="'+esc(f.url)+'" target="_blank" rel="noopener">'+esc(f.n)+'</a>':esc(f.n))+'</span> · '+(f.obr?T(X.obr):T(X.opc))+(f.quando==='before-travel'?', '+T(X.antes):f.quando==='on-arrival'?', '+T(X.chegada):'')+'</li>';}).join('')+'</ul>':'<p>'+T(X.noforms)+'</p>')+'</div>';
var m=c.multa;if(m&&(m.f||m.t)){h+='<div class="bu-b"><h3>'+T(X.multa)+'</h3>'+(m.f&&m.f.amount!=null?'<p><strong>'+esc(Number(m.f.amount).toLocaleString(LOC))+' '+esc(m.f.currency)+'</strong> '+(m.f.per==='day'?T(X.pordia):'')+'</p>':'')+orig(m.t)+fonte(m.fonte)+'</div>';}
return h;}
var ds=(BX&&BX.d&&BX.d[k])||[];
el.innerHTML='<section class="bu" id="burocracia"><p class="bu-k">'+T(X.kick)+' · '+T(X.h1)+'</p><div class="bu-hd"><img src="'+AL+'bandeiras/'+k+'.png" alt=""><h2>'+esc(nomeP(k))+'</h2></div><div class="bu-av"><p><strong>'+T(X.aviso)+'</strong></p></div>'+pbar()+
'<div class="bu-cp"></div><figure class="bu-map" aria-label="'+esc(T(X.mapa))+'"></figure>'+legenda()+
(ds.length?'<div class="bu-b"><h3>'+T(X.dest)+'</h3><p>'+ds.map(function(d){return '<a href="'+PRE+'/destinations/'+esc(d[0])+'">'+esc(d[1][L]||d[1][0])+'</a>';}).join(' · ')+'</p></div>':'')+
eqCurto()+'<div class="bu-b"><p>⚠ <a href="'+PRE+'/'+(NOVO?'alerts':'alerta-was')+'?pais='+k.toUpperCase()+'">'+T(X.alerta)+'</a></p></div>'+
'<div class="bu-b"><h3>'+T(X.fontes)+'</h3><ul class="bu-tl">'+(c.fontes||[]).filter(Boolean).map(function(f){return '<li><a href="'+esc(f.url)+'" target="_blank" rel="noopener">'+esc(f.name||f.url)+'</a>'+(f.lastVerified?' · '+T(X.conf)+' '+dt(f.lastVerified):'')+'</li>';}).join('')+'</ul><p class="bu-m">'+T(X.atual)+' '+dt(c.atual)+'.</p></div>'+
'<p><a href="'+PRE+'/'+(NOVO?'travel-requirements':'burocracia')+'?pass='+PS+'">'+T(X.todas)+'</a></p>'+credito()+'</section>';
var cp=el.querySelector('.bu-cp');cp.innerHTML=corpo();ligaPbar(el,function(){cp.innerHTML=corpo();pinta();});
var pg=(window.__paisesGeo||{})[k];mapa(el.querySelector('.bu-map'),pg?[pg[0],pg[1],nomeP(k)]:null);}
var EQ={h:['Viajando com equipamento: Carnê ATA','Travelling with equipment: the ATA Carnet','Viajar con equipo: el Cuaderno ATA','Voyager avec du matériel : le carnet ATA'],
p1:['Câmeras, lentes, computadores e outros equipamentos profissionais podem ser tratados como importação na alfândega de outro país. O Carnê ATA é um documento aduaneiro internacional que prova que o equipamento entra só por um tempo e volta com você: ele dispensa os impostos de importação por até 12 meses e vale em cerca de 80 países e territórios. No Brasil, é aceito desde 2016 e validado pela Receita Federal.','Cameras, lenses, computers and other professional equipment can be treated as an import by another country’s customs. The ATA Carnet is an international customs document showing that the equipment is only coming in for a while and will leave with you: it waives import duties for up to 12 months and is accepted in about 80 countries and territories.','Cámaras, objetivos, ordenadores y otro equipo profesional pueden tratarse como una importación en la aduana de otro país. El Cuaderno ATA es un documento aduanero internacional que demuestra que el equipo entra solo por un tiempo y sale contigo: exime de los impuestos de importación hasta 12 meses y vale en unos 80 países y territorios.','Appareils photo, objectifs, ordinateurs et autre matériel professionnel peuvent être traités comme une importation par la douane d’un autre pays. Le carnet ATA est un document douanier international qui prouve que le matériel n’entre que pour un temps et repart avec vous : il exonère des droits d’importation jusqu’à 12 mois et vaut dans environ 80 pays et territoires.'],
p2:['Como funciona: você lista cada item, com número de série e valor, deposita uma garantia, e a alfândega carimba o carnê na entrada e na saída de cada país. Nem todo país aceita o carnê para todos os usos, e alguns dão prazos menores. Onde ele não vale, o caminho é a admissão temporária feita direto na alfândega local, em geral com uma caução devolvida na saída.','How it works: you list every item with its serial number and value, lodge a guarantee, and customs stamps the carnet on entry to and exit from each country. Not every country accepts it for every use, and some set shorter limits. Where it is not accepted, the route is temporary admission arranged directly with local customs, usually against a deposit refunded on exit.','Cómo funciona: enumeras cada artículo con número de serie y valor, depositas una garantía y la aduana sella el cuaderno a la entrada y a la salida de cada país. No todos los países lo aceptan para todos los usos, y algunos fijan plazos menores. Donde no vale, la vía es la admisión temporal tramitada directamente en la aduana local, en general con una fianza devuelta a la salida.','Comment ça marche : vous listez chaque article avec son numéro de série et sa valeur, déposez une garantie, et la douane tamponne le carnet à l’entrée et à la sortie de chaque pays. Tous les pays ne l’acceptent pas pour tous les usages, et certains fixent des délais plus courts. Là où il ne vaut pas, la voie est l’admission temporaire auprès de la douane locale, en général contre une caution rendue à la sortie.'],
p3:['Drones: o carnê resolve o imposto, não as regras de voo e de rádio. Muitos países exigem registro ou licença para voar, e alguns proíbem a entrada de drones. Confira as regras de aviação do destino antes de embarcar.','Drones: the carnet deals with duties, not with flying or radio rules. Many countries require registration or a permit to fly, and some ban drones at the border. Check the destination’s aviation rules before you travel.','Drones: el cuaderno resuelve los impuestos, no las reglas de vuelo ni de radio. Muchos países exigen registro o licencia para volar, y algunos prohíben la entrada de drones. Consulta las reglas de aviación del destino antes de viajar.','Drones : le carnet règle les droits, pas les règles de vol ni de radio. Beaucoup de pays exigent un enregistrement ou une autorisation de vol, et certains interdisent l’entrée des drones. Vérifiez les règles aériennes de la destination avant de partir.'],
fo:['Fontes oficiais','Official sources','Fuentes oficiales','Sources officielles'],
cf:['conferido em 20 de dez. de 2026','checked on 20 Dec 2026','comprobado el 20 dic 2026','vérifié le 20 déc. 2026'],
cur:['Câmeras, drones ou outro equipamento profissional? O Carnê ATA dispensa os impostos de importação por até 12 meses nos países que o aceitam; drones seguem também as regras de voo do destino.','Cameras, drones or other professional equipment? The ATA Carnet waives import duties for up to 12 months in the countries that accept it; drones also follow the destination’s flying rules.','¿Cámaras, drones u otro equipo profesional? El Cuaderno ATA exime de impuestos de importación hasta 12 meses en los países que lo aceptan; los drones siguen además las reglas de vuelo del destino.','Appareils photo, drones ou autre matériel professionnel ? Le carnet ATA exonère des droits d’importation jusqu’à 12 mois dans les pays qui l’acceptent ; les drones suivent aussi les règles de vol de la destination.'],
mais:['Como funciona o Carnê ATA →','How the ATA Carnet works →','Cómo funciona el Cuaderno ATA →','Comment fonctionne le carnet ATA →']};
function eqFontes(){return '<p class="bu-m">'+T(EQ.fo)+' ('+T(EQ.cf)+'): <a href="https://www.gov.br/receitafederal/pt-br/assuntos/aduana-e-comercio-exterior/manuais/carne-ata" target="_blank" rel="noopener">Receita Federal — Carnê ATA</a> · <a href="https://iccwbo.org/business-solutions/ata-carnet/" target="_blank" rel="noopener">ICC — ATA Carnet</a> · <a href="https://www.wcoomd.org/en/topics/facilitation/instrument-and-tools/conventions/pf_ata_system_conven.aspx" target="_blank" rel="noopener">WCO — ATA System</a></p>';}
function eqBox(){return '<div class="bu-b" id="equipamento"><h3>'+T(EQ.h)+'</h3><p>'+T(EQ.p1)+'</p><p>'+T(EQ.p2)+'</p><p>'+T(EQ.p3)+'</p>'+eqFontes()+'</div>';}
function eqCurto(){return '<div class="bu-b"><h3>'+T(EQ.h)+'</h3><p>'+T(EQ.cur)+'</p><p><a href="'+PRE+'/'+(NOVO?'travel-requirements':'burocracia')+'?pass='+PS+'#equipamento">'+T(EQ.mais)+'</a></p></div>';}
function credito(){return '<p class="bu-cr bu-m">'+T(X.cred)+'<a href="https://travelrequirements.info/data/" target="_blank" rel="noopener">TravelRequirements.info — Entry Requirements Dataset</a>, AXG Sp. z o.o., <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>'+T(X.mud)+' '+T(X.mapaf)+'</p>';}
/* ---------- cabeçalho (H1, textos herdados e ícone) ---------- */
var PASSICO='<svg viewBox="0 0 64 64" width="64" height="64"><rect x="12" y="6" width="40" height="52" rx="5" fill="#7a0d0d" stroke="#fff" stroke-width="3"/><circle cx="32" cy="27" r="10" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M22 27h20M32 17c-4 5-4 15 0 20M32 17c4 5 4 15 0 20" fill="none" stroke="#fff" stroke-width="2"/><rect x="21" y="43" width="22" height="4" rx="2" fill="#fff"/></svg>';
function icone(){var h=document.querySelector('[role="banner"] h1, header h1');if(!h)return false;var b=h.closest('[role="banner"],header')||h.parentElement;if(!b||b.querySelector('.bu-ico'))return true;var hr=h.getBoundingClientRect(),achou=null;
[].forEach.call(b.querySelectorAll('img,svg,div,span,figure'),function(e){if(achou||e===h||h.contains(e)||e.contains(h))return;var r=e.getBoundingClientRect();if(r.width<24||r.width>220||r.right>hr.left+4)return;var bg=getComputedStyle(e).backgroundImage;if(e.tagName==='IMG'||/svg/i.test(e.tagName)||(bg&&bg!=='none'))achou=e;});
if(!achou)return false;var uri='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(PASSICO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '));
if(achou.tagName==='IMG'){achou.removeAttribute('srcset');achou.removeAttribute('sizes');achou.src=uri;achou.alt='';achou.classList.add('bu-ico');}
else if(/svg/i.test(achou.tagName)){var im=document.createElement('img');im.src=uri;im.alt='';im.className='bu-ico';var r0=achou.getBoundingClientRect();im.width=Math.round(r0.width);im.height=Math.round(r0.height);achou.parentNode.replaceChild(im,achou);}
else{achou.style.backgroundImage='url("'+uri+'")';achou.classList.add('bu-ico');}return true;}
var PASSC={};function aplicaPass(I,P){Object.keys(I.p).forEach(function(k){var r=P.r[k];if(!r)return;if(!I.p[k].pp)I.p[k].pp={};if(!I.p[k].vt){I.p[k].pp[P.pass]={r:r[0],dias:r[1],ext:r[2]};}});}
function carregaPass(q){if(PASSC[q]){aplicaPass(D,PASSC[q]);return Promise.resolve();}return jget(BASE+'v2/pass/'+q+'.json').then(function(P){PASSC[q]=P;aplicaPass(D,P);}).catch(function(){});}
function iniciar(){css();var pg=document.querySelector('[data-buro],[data-alerta="pagina"],[data-recordes="pagina"]');
if(!pg){pg=document.createElement('div');var ban=document.querySelectorAll('header,[role="banner"]');var ref=ban.length?ban[ban.length-1]:null;if(ref&&ref.parentNode)ref.parentNode.insertBefore(pg,ref.nextSibling);else document.body.insertBefore(pg,document.body.firstChild);}
pg.setAttribute('data-buro','pagina');pg.removeAttribute('data-recordes');pg.removeAttribute('data-alerta');
(function ti(n){if(!icone()&&n<25)setTimeout(function(){ti(n+1);},400);})(0);
Promise.all([jget(BASE+'v2/indice.json').then(function(I){var q=(PS||'BR').toUpperCase();if(I.passaportes.indexOf(q)<0)PS='BR';return jget(BASE+'v2/pass/'+PS+'.json').then(function(P){I.p=I.p||{};Object.keys(I.p).forEach(function(k){I.p[k].pp={};});PASSC[PS]=P;aplicaPass(I,P);return I;});}),jget(AL+'paises.json').catch(function(){return {p:{}};}),jget(AL+'paises-busca.json').catch(function(){return null;}),jget(AL+'paises-geo.json').catch(function(){return {p:{}};})]).then(function(r){
D=r[0];BX=r[2];window.__paisesGeo=r[3].p||{};Object.keys(D.p).forEach(function(k){NM[k]=(r[1].p[k]&&r[1].p[k].n)||null;});
if(D.passaportes.indexOf(PS)<0)PS='BR';
if(QP&&D.p[QP])mFic=['/'+SL(QP)];
if(mPag)principal(pg);else{var k=QP&&D.p[QP]?QP:Object.keys(D.p).filter(function(k){return SL(k)===mFic[0].replace(/^\/|\/$/g,'');})[0];if(k)ficha(pg,k);}}).catch(function(){});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',iniciar);else iniciar();
})();
