/* waslivrobotoes 1.2.9 - WAS 08/12/2026 (1.2.9: menu da WAS por cima do leitor tambem no celular; 1.2.7: no celular (<=767 px) os cards da estante Leia gratis ficam no mesmo formato horizontal das outras estantes; 1.2.6: pagina do livro com capa a esquerda e dados a direita em telas >=768 px, aprovado pelo Alberto; 1.2.5: em telas >=768 px o leitor fica abaixo da barra do menu, menu e logo por cima; clicar na capa abre o leitor) (itens 160, 162, 163 + Ler online gratis com leitor do Internet Archive dentro do site + estante Leia gratis na Literatura)
   Pagina de livro: "Voltar" so quando o leitor veio da Literatura, senao "Ver a Biblioteca";
   "Conheca o explorador / a exploradora / os exploradores" conforme o perfil; textos FR.
   Perfis com bloco Para ler: botao "Ver a Biblioteca da WAS" (08/12: Literatura recomendada virou Biblioteca). */
(function(){
var p=location.pathname,m=p.match(/^\/(en|es|fr)(\/|$)/),L=m?m[1]:'pt',pre=m?'/'+L:'';
var LIT=pre+'/conteudo/literatura-recomendada';
var F=' amelia-earhart ella-maillart florence-dixie gertrude-bell isabelle-eberhardt jane-goodall junko-tabei mary-kingsley sylvia-earle valentina-tereshkova wanda-rutkiewicz ';
var P=' harper-and-stuck hillary-and-tenzing lewis-and-clark villas-boas-brothers oleg-and-sophie-belly ';
var N=' ',A='’';
var T={
pt:{lit:'Biblioteca',an:'Análise',mais:'Saiba mais',rep:'Leia a reportagem',m:'Conheça o explorador',f:'Conheça a exploradora',p:'Conheça os exploradores',volta:'Voltar à Biblioteca',ver:'Ver a Biblioteca',perfil:'Ver a Biblioteca da WAS'},
en:{lit:'Library',an:'Review',mais:'Learn more',rep:'Read the story',m:'Meet the explorer',f:'Meet the explorer',p:'Meet the explorers',volta:'Back to the Library',ver:'See the Library',perfil:'See the WAS Library'},
es:{lit:'Biblioteca',an:'Análisis',mais:'Más información',rep:'Lee el reportaje',m:'Conoce al explorador',f:'Conoce a la exploradora',p:'Conoce a los exploradores',volta:'Volver a la Biblioteca',ver:'Ver la Biblioteca',perfil:'Ver la Biblioteca de la WAS'},
fr:{lit:'Bibliothèque',an:'Analyse',mais:'En savoir plus',rep:'Lire le reportage',m:'Découvrez l'+A+'explorateur',f:'Découvrez l'+A+'exploratrice',p:'Découvrez les explorateurs',volta:'Retour à la Bibliothèque',ver:'Voir la Bibliothèque',perfil:'Voir la Bibliothèque de la WAS'}}[L];
function veioDaLit(){try{var r=document.referrer;if(!r)return false;var u=new URL(r);return u.host===location.host&&/^\/((en|es|fr)\/)?conteudo\/literatura-recomendada\/?$/.test(u.pathname);}catch(e){return false;}}
function livro(R){
 function q(s){return R.querySelector('[data-lv="'+s+'"]');}
 var vt=q('voltar-topo'),vb=q('voltar'),ha=q('h-analise'),mm=q('mais');
 if(vt){vt.textContent=T.lit;vt.setAttribute('href',LIT);}
 if(ha)ha.textContent=T.an;
 if(vb){vb.setAttribute('href',LIT);
  if(veioDaLit()){vb.textContent=T.volta;
   if(!vb.getAttribute('data-wlb')){vb.setAttribute('data-wlb','1');vb.addEventListener('click',function(e){if(history.length>1){e.preventDefault();history.back();}});}}
  else vb.textContent=T.ver;}
 if(mm){var h=(mm.getAttribute('data-href')||'').trim();
  if(h){var s=(h.match(/\/explorers\/([a-z0-9-]+)/)||[])[1];
   mm.textContent=s?(P.indexOf(' '+s+' ')>=0?T.p:F.indexOf(' '+s+' ')>=0?T.f:T.m):/\/mundo-was\//.test(h)?T.rep:T.mais;
   if(h.charAt(0)==='/'&&pre&&h.indexOf(pre+'/')!==0)h=pre+h;mm.setAttribute('href',h);}}
}
var LO={"farthest-north":["farthestnorthbei01nans",1897,"en",1],"the-south-pole":["southpoleaccount01amun",1912,"en",1],"scotts-last-expedition":["ScottquotslasteIScot",1913,"en",1],"across-arctic-america":["acrossarcticamer006641mbp",1927,"en"],"south-shackleton":["cu31924032382529",1919,"en"],"three-voyages-of-william-barents":["cihm_18652",1876,"en"],"a-negro-explorer-at-the-north-pole":["cu31924029882739",1912,"en"],"the-north-pole-peary":["thenorthpole18975gut",1910,"en"],"voyage-southern-antarctic-regions":["voyagediscoveryVol1Ross",1847,"en",1],"voyage-au-pole-sud":["voyageaupolesude11841dumo",1842,"fr",1],"the-north-west-passage-amundsen":["roaldamundsensth01amun",1908,"en",1],"the-heart-of-the-antarctic":["heartofantarctic01shacuoft",1909,"en",1],"vingt-deux-mois-dans-les-glaces":["otto-nordenskjold-antarctica-or-two-years-amongst-the-ice-of-the-south-pole",1905,"en"],"first-on-the-antarctic-continent":["FirstonAntarcti00Borc",1901,"en"],"to-the-south-polar-regions":["tosouthpolarregi00bern",1901,"en"],"the-first-crossing-of-greenland":["firstcrossingofg00nansiala",1919,"en"],"arctic-researches-and-life-among-the-esquimaux":["arcticresearches00hall",1865,"en"],"new-lands-within-the-arctic-circle":["newlandswithinar00payerich",1877,"en"],"die-metamorphosen-des-polareises":["diemetamorphose00weypgoog",1879,"de"],"henry-hudson-the-navigator":["henryhudsonnavig27ashe",1860,"en"],"first-crossing-of-the-polar-sea":["firstcrossingofp00amun",1928,"en"],"sozinho-ao-redor-do-mundo":["sailingalonearou00slocuoft",1901,"en"],"a-primeira-viagem-ao-redor-do-mundo":["firstvoyageround00piga",1874,"en"],"os-lusiadas":["oslusiadas00camo_0",1865,"pt"],"peregrinacao":["peregrinaamdef00pint",1614,"pt"],"historia-tragico-maritima":["historiatragicom01brituoft",1735,"pt",1],"the-world-encompassed":["worldencompassed16drak",1854,"en"],"voyages-of-abel-tasman":["abeljanszoontas00tasmgoog",1896,"en"],"voyage-of-discovery-north-pacific":["voyageofdiscover01vanc",1798,"en",1],"island-of-capri-gregorovius":["islandofcapri00greg",1879,"en"],"naples-riviera-vaughan":["thenaplesriviera30634gut",1907,"en"],"story-of-san-michele-munthe":["storyofsanmichel005356mbp",1929,"en"],"the-journal-of-christopher-columbus":["cihm_05312",1893,"en"],"spanish-exploration-in-the-southwest-1542-1706":["spanishexplorati00bolt",1916,"en"],"across-east-african-glaciers":["acrosseastafrica00meye",1891,"en"],"the-ascent-of-denali":["AscentOfDenaliMountMcKinleyNorthAmericaTheHudsonStuck",1918,"en"],"the-highest-andes":["highestandesreco00fitzuoft",1899,"en"],"climbs-in-the-new-zealand-alps":["climbsinnewzeal00fitzgoog",1896,"en"],"from-the-alps-to-the-andes":["fromalpstoandes0000matt",1899,"en"],"climbing-and-exploration-in-the-karakoram-himalayas":["in.ernet.dli.2015.47215",1894,"en"],"os-meus-baloes":["myairshipsthesto42344gut",1904,"en"],"o-que-eu-vi-o-que-nos-veremos":["o-que-eu-vi-o-que-nos-veremos-1918",1918,"pt"],"20-hrs-40-min":["20hrs40minourfli0000amel",1928,"en"],"through-the-brazilian-wilderness":["throughbrazilian00roosuoft",1914,"en"],"os-sertoes":["004518-completo",1903,"pt"],"duas-viagens-ao-brasil":["captivityhansst00burtgoog",1874,"en"],"viagem-aos-planaltos-do-brasil":["explorationsofhi01burt",1869,"en",1],"descobrimento-do-rio-das-amazonas":["descubrimientod00carvgoog",1894,"es"],"novo-descobrimento-do-grande-rio-das-amazonas":["nuevodescubrimi00acugoog",1641,"es"],"viagem-ao-tapajos":["voyageautapajoz00coudgoog",1897,"fr"],"viagem-de-um-naturalista-ao-redor-do-mundo":["journalofresearc00darwuoft",1860,"en"],"um-naturalista-no-rio-amazonas":["naturalistonrive01bate",1863,"en",1],"viagens-pelos-rios-amazonas-e-negro":["narrativeoftrave00walluoft",1889,"en"],"viagem-pelo-brasil":["mobot31753002754593",1823,"de",1],"my-first-summer-in-the-sierra":["myfirstsummerins00muir",1911,"en"],"viagem-pelas-provincias-do-rio-de-janeiro-e-minas-gerais":["voyagedanslespro01sain",1830,"fr",1],"cultura-e-opulencia-do-brasil":["culturaeopulenci00anto",1711,"pt"],"viagens-ao-interior-do-brasil":["travelsininteri00mawegoog",1812,"en"],"notes-of-a-botanist":["notesofbotanisto00spruuoft",1908,"en"],"scouting-for-boys":["in.ernet.dli.2015.247715",1908,"en"],"the-yosemite-muir":["yosemite00muirgoog",1912,"en"],"the-malay-archipelago":["malayarchipelago00wall",1869,"en"],"die-balearen-ludwig-salvator":["diebalearengesc00salvgoog",1897,"de"],"story-of-majorca-and-minorca-markham":["storymajorcaand01markgoog",1908,"en"],"fortunate-isles-boyd":["fortunateislesli00boydiala",1911,"en"],"o-livro-das-maravilhas":["bookofsermarcopo01polo",1871,"en",1],"a-rihla":["bub_gb_22IbAQAAMAAJ",1829,"en"],"revolt-in-the-desert":["in.ernet.dli.2015.103291",1927,"en"],"os-sete-pilares-da-sabedoria":["dli.bengal.10689.22106",1922,"en"],"how-i-found-livingstone":["howifoundlivings00stanuoft",1872,"en"],"missionary-travels":["missionarytrave00livi",1899,"en"],"the-lake-regions-of-central-africa":["lakeregionscent01burtgoog",1860,"en",1],"discovery-of-the-source-of-the-nile":["journaldiscover02spekgoog",1864,"en"],"travels-in-west-africa":["travelsinwestafr00kingrich",1900,"en"],"verdadeira-informacao-preste-joao":["verdadeirainform00alvauoft",1889,"pt"],"travels-researches-missionary-labours":["travelsresearch00ravegoog",1860,"en"],"viaje-a-la-patagonia-austral":["viajelapatagoni00moregoog",1879,"es"],"across-patagonia-dixie":["acrosspatagonia00dixiuoft",1880,"en"],"gloriana-or-the-revolution-of-1900":["glorianaorrevolu00dixi",1890,"en"],"celebrated-women-travellers-of-the-nineteenth-century":["celebratedwoment00adamrich",1903,"en"],"the-discovery-settlement-and-present-state-of-kentucke":["discoverysettlem00fils",1784,"en"],"la-florida-del-inca":["gri_33125011113889",1723,"es"],"on-the-indian-tribes-and-languages-of-costa-rica":["onindiantribesla00gabb",1875,"en"],"manual-de-las-plantas-usuales-de-venezuela":["manualdelasplant00pitt",1926,"es"],"ensayo-sobre-las-plantas-usuales-de-costa-rica":["ensayosobrelaspl00pitt",1908,"es"],"history-of-the-discovery-and-conquest-of-costa-rica":["historyofdiscove00fern",1913,"en"],"de-orbe-novo-peter-martyr":["deorbenovoeightd01angh",1912,"en",1],"a-description-of-british-guiana":["adescriptionbri00schogoog",1840,"en"],"the-lost-world-conan-doyle":["lostworld00doyluoft",1912,"en"],"the-jungle-book":["junglebook00kipl2",1910,"en"],"the-desert-and-the-sown":["TheDesertAndTheSown",1907,"en"],"travels-to-discover-the-source-of-the-nile":["travelstodiscove01bruc",1790,"en",1],"personal-narrative-humboldt":["personalnarrati00humbgoog",1814,"en"],"cosmos-humboldt":["cosmossketchofph185601humb",1850,"en",1],"travels-in-the-interior-of-brazil-gardner":["travelbrazil00gardrich",1846,"en"],"brazil-and-the-brazilians":["brazilbrazilians00kidd",1857,"en"],"geology-and-physical-geography-of-brazil":["cihm_03016",1870,"en"],"travels-in-brazil-koster":["travelsinbrazil00inkost",1816,"en"],"voyage-aux-sources-du-rio-de-s-francisco":["voyageauxsource00hilgoog",1847,"fr"],"lagoa-santa-warming":["lagoasantaetbid00warmgoog",1892,"da"],"die-ehre-dess-hertzogthums-crain":["ldpd_11151396_001",1877,"de",1]};
var LT={
pt:{b:'Leia grátis',e:'Edição de ',em:', em ',dp:', em domínio público, no Internet Archive',v:' (volume 1)',fe:'Fechar',ab:'Abrir no Internet Archive',eh:'Leia grátis',dq:'Destaque',vt:'Ver os 100 livros',ep:'Clássicos da exploração que já estão em domínio público. Abra a página do livro e leia a obra inteira, de graça, sem sair do site da WAS.',l:{en:'inglês',fr:'francês',de:'alemão',es:'espanhol',pt:'português',da:'dinamarquês'}},
en:{b:'Read for free',e:'',em:' edition in ',dp:', in the public domain, at the Internet Archive',v:' (volume 1)',fe:'Close',ab:'Open at the Internet Archive',eh:'Read for free',dq:'Featured',vt:'See all 100 books',ep:'Classics of exploration now in the public domain. Open the book'+A+'s page and read the whole work for free, without leaving the WAS website.',l:{en:'English',fr:'French',de:'German',es:'Spanish',pt:'Portuguese',da:'Danish'}},
es:{b:'Lee gratis',e:'Edición de ',em:', en ',dp:', de dominio público, en el Internet Archive',v:' (volumen 1)',fe:'Cerrar',ab:'Abrir en el Internet Archive',eh:'Lee gratis',dq:'Destacado',vt:'Ver los 100 libros',ep:'Clásicos de la exploración que ya están en dominio público. Abre la página del libro y lee la obra completa, gratis, sin salir del sitio de la WAS.',l:{en:'inglés',fr:'francés',de:'alemán',es:'español',pt:'portugués',da:'danés'}},
fr:{b:'Lire gratuitement',e:'Édition de ',em:', en ',dp:', dans le domaine public, sur l'+A+'Internet Archive',v:' (volume 1)',fe:'Fermer',ab:'Ouvrir sur l'+A+'Internet Archive',eh:'Lire gratuitement',dq:'À la une',vt:'Voir les 100 livres',ep:'Des classiques de l'+A+'exploration désormais dans le domaine public. Ouvrez la page du livre et lisez l'+A+'œuvre entière, gratuitement, sans quitter le site de la WAS.',l:{en:'anglais',fr:'français',de:'allemand',es:'espagnol',pt:'portugais',da:'danois'}}}[L];
function lerOnline(R){
 if(R.querySelector('[data-wlb-ler]'))return;
 var s=(location.pathname.match(/\/indicacoes-de-literatura\/([a-z0-9-]+)/)||[])[1],d=s&&LO[s];if(!d)return;
 var w=document.createElement('div');w.setAttribute('data-wlb-ler','1');w.className='wlb-ler';
 w.style.cssText='margin:24px 0 8px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px';
 var a=document.createElement('a');a.className='dw-btn';a.href='https://archive.org/details/'+d[0];a.target='_blank';a.rel='noopener';a.textContent=LT.b;
 var n=document.createElement('p');n.style.cssText='margin:0;font-size:14px;line-height:1.5;opacity:.75';
 n.textContent=(L==='en'?d[1]+LT.em+LT.l[d[2]]:LT.e+d[1]+LT.em+LT.l[d[2]])+LT.dp+(d[3]?LT.v:'')+'.';
 a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();leitor(d[0]);});
 w.appendChild(a);w.appendChild(n);
 var cp=R.querySelector('[data-lv="capa"]')||R.querySelector('[data-lv="capa-img"]');
 if(cp&&!cp.hasAttribute('data-wlb-capa')){cp.setAttribute('data-wlb-capa','1');cp.style.cursor='pointer';cp.setAttribute('role','button');cp.setAttribute('tabindex','0');cp.setAttribute('title',LT.b);cp.setAttribute('aria-label',LT.b);
  cp.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();leitor(d[0]);});
  cp.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();leitor(d[0]);}});}
 var p=R.querySelector('[data-lv="porque"]');
 if(p&&p.parentNode)p.parentNode.insertBefore(w,p.nextSibling);else{var b=R.querySelector('.dw-btns');if(b)b.parentNode.insertBefore(w,b);}
}
function leitor(id){
 var o=document.createElement('div');o.setAttribute('data-wlb-leitor','1');o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');
 o.style.cssText='position:fixed;inset:0;z-index:2147483000;background:#000;display:flex;flex-direction:column';
 var mb=document.querySelector('.menu-topbar'),tp=0;
 if(mb){var r=mb.getBoundingClientRect();if(r.height>0&&r.bottom>0&&getComputedStyle(mb).position==='fixed')tp=Math.round(r.bottom);}
 if(tp){o.style.top=tp+'px';o.style.zIndex='85';}
 var b=document.createElement('div');b.style.cssText='display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 16px;flex:0 0 auto';
 var x=document.createElement('a');x.href='https://archive.org/details/'+id;x.target='_blank';x.rel='noopener';x.textContent=LT.ab;x.style.cssText='color:#fff;font-size:14px;text-decoration:underline;opacity:.85';
 var c=document.createElement('button');c.type='button';c.className='dw-btn';c.textContent='× '+LT.fe;c.setAttribute('aria-label',LT.fe);
 var GP={pt:['Ir para a página','Ir'],en:['Go to page','Go'],es:['Ir a la página','Ir'],fr:['Aller à la page','OK']}[L]||['Go to page','Go'];
 var g=document.createElement('form');g.setAttribute('data-wlb-pag','1');g.style.cssText='display:flex;align-items:center;gap:6px;margin:0;color:#fff;font-size:14px';
 var gl=document.createElement('label');gl.textContent=GP[0];gl.htmlFor='wlb-pag';
 var gi=document.createElement('input');gi.id='wlb-pag';gi.type='number';gi.min='1';gi.inputMode='numeric';gi.setAttribute('aria-label',GP[0]);gi.style.cssText='width:72px;padding:6px 8px;border:1px solid #666;border-radius:4px;background:#111;color:#fff;font-size:16px';
 var gb=document.createElement('button');gb.type='submit';gb.className='dw-btn';gb.textContent=GP[1];
 g.appendChild(gl);g.appendChild(gi);g.appendChild(gb);
 g.addEventListener('submit',function(e){e.preventDefault();var v=parseInt(gi.value,10);if(v>0){f.src='https://archive.org/embed/'+id+'/page/'+v;x.href='https://archive.org/details/'+id+'/page/'+v;}});
 var bl=document.createElement('div');bl.style.cssText='display:flex;align-items:center;flex-wrap:wrap;gap:8px 24px';bl.appendChild(x);bl.appendChild(g);b.appendChild(bl);b.appendChild(c);
 var f=document.createElement('iframe');f.src='https://archive.org/embed/'+id;f.title=LT.b;f.setAttribute('allowfullscreen','');f.setAttribute('allow','fullscreen');
 f.style.cssText='flex:1 1 auto;width:100%;border:0;background:#111';
 o.appendChild(b);o.appendChild(f);
 var ov=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden';
 function fecha(){document.removeEventListener('keydown',k);document.documentElement.style.overflow=ov;if(o.parentNode)o.parentNode.removeChild(o);}
 function k(e){if(e.key==='Escape')fecha();}
 c.addEventListener('click',fecha);document.addEventListener('keydown',k);
 document.body.appendChild(o);c.focus();
}
function estanteGratis(){
 if(!/\/conteudo\/literatura-recomendada\/?$/.test(location.pathname)||document.getElementById('leia-gratis'))return;
 var ini=document.getElementById('inicio'),ref=ini&&ini.nextElementSibling;if(!ref||!ref.parentNode)return;
 var sec=document.createElement('section');sec.id='leia-gratis';sec.className='ds-sec-alt';sec.setAttribute('data-bib-gratis','1');
 sec.style.cssText='border-top:3px solid #c8102e;border-bottom:3px solid #c8102e';
 var w=document.createElement('div');w.className='dw-wrap';
 var e=document.createElement('div');e.textContent=LT.dq;e.style.cssText='display:inline-block;vertical-align:middle;background:#c8102e;color:#fff;font-size:12px;line-height:1;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:5px 10px;border-radius:3px;margin-left:14px';
 var h=document.createElement('h2');h.className='dw-h2';h.textContent=LT.eh;
 var p=document.createElement('p');p.className='dw-p';p.textContent=LT.ep;
 var l=document.createElement('div');l.className='w-dyn-list';var g=document.createElement('div');g.setAttribute('role','list');g.className='dw-cards w-dyn-items';
 var PRI=['south-shackleton','farthest-north','um-naturalista-no-rio-amazonas','os-sertoes','viagem-de-um-naturalista-ao-redor-do-mundo','sozinho-ao-redor-do-mundo','the-south-pole','travels-in-west-africa'];
 var vis={},cs=[];
 document.querySelectorAll('[data-bib-lista] a[data-livro]').forEach(function(a){var s=a.getAttribute('data-livro');if(!LO[s]||vis[s])return;vis[s]=1;
  var k=a.closest('.dw-card');if(!k)return;var q=k.cloneNode(true);var qa=q.querySelector('a[data-livro]');if(qa)qa.setAttribute('href',pre+'/indicacoes-de-literatura/'+s);
  q.querySelectorAll('[id]').forEach(function(x){x.removeAttribute('id');});q.querySelectorAll('.was-sh,[class^="was-sh"],[class*=" was-sh"]').forEach(function(x){x.parentNode.removeChild(x);});var r=PRI.indexOf(s);cs.push([r<0?99:r,cs.length,q]);});
 if(!cs.length)return;
 cs.sort(function(a,b){return a[0]-b[0]||a[1]-b[1];});
 cs.forEach(function(c,i){if(i>=8)c[2].style.display='none';g.appendChild(c[2]);});
 l.appendChild(g);h.appendChild(e);w.appendChild(h);w.appendChild(p);w.appendChild(l);
 if(cs.length>8){var bx=document.createElement('div');bx.className='dw-btns';bx.style.cssText='display:flex;justify-content:center;margin-top:32px';
  var bt=document.createElement('button');bt.type='button';bt.className='dw-btn';bt.textContent=LT.vt.replace('100',cs.length);
  bt.addEventListener('click',function(){g.querySelectorAll('.dw-card').forEach(function(c){c.style.display='';});bx.parentNode.removeChild(bx);});
  bx.appendChild(bt);w.appendChild(bx);}
 var st=document.createElement('style');st.textContent='#leia-gratis .dw-cards{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important}@media (max-width:991px){#leia-gratis .dw-cards{grid-template-columns:repeat(2,minmax(0,1fr))!important}}@media (max-width:767px){#leia-gratis .dw-cards{grid-template-columns:minmax(0,1fr)!important}#leia-gratis .dw-card-link{display:grid!important;grid-template-columns:112px minmax(0,1fr);grid-template-areas:"m t" "m h" "m i" "m c" "p p" "s s";column-gap:16px;align-items:start}#leia-gratis .dw-card-link>.was-mos{grid-area:m;aspect-ratio:2/3!important;width:112px!important;display:block!important;margin:0!important}#leia-gratis .dw-card-link>.was-mos>img:first-child{width:100%!important;height:100%!important}#leia-gratis .dw-card-link>.was-mos+.ds-card-cred+div{grid-area:t;display:flex!important;flex-wrap:wrap;gap:0 6px}#leia-gratis .dw-card-link>.dw-card-h{grid-area:h}#leia-gratis .dw-card-link>.was-idi{grid-area:i}#leia-gratis .dw-card-link>.was-idi+div{grid-area:c}#leia-gratis .dw-card-link>.dw-card-p{grid-area:p}#leia-gratis .dw-card-link>.dw-card-more{grid-area:s}}';sec.appendChild(st);
 sec.appendChild(w);ref.parentNode.insertBefore(sec,ref);
 var nav=document.querySelector('[data-bib="nav"]');if(nav){var na=document.createElement('a');na.href='#leia-gratis';na.className='dw-nav-a';na.textContent=LT.eh;na.style.fontWeight='700';nav.insertBefore(na,nav.firstChild);}
 if(location.hash==='#leia-gratis')sec.scrollIntoView();
}
function perfil(s){
 if(s.querySelector('[data-wlb-perfil]')||!s.querySelector('.dw-card-link'))return;
 var w=s.querySelector('.dw-wrap')||s;
 var d=document.createElement('div');d.setAttribute('data-wlb-perfil','1');
 d.style.cssText='display:flex;justify-content:center;margin-top:32px';
 var a=document.createElement('a');a.className='dw-btn';a.href=LIT;a.textContent=T.perfil;
 d.appendChild(a);w.appendChild(d);
}
function run(){
 var R=document.querySelector('[data-lv="pagina"]');if(R){if(!document.getElementById('wlb-lay')){var ly=document.createElement('style');ly.id='wlb-lay';ly.textContent='@media (min-width:768px){.lv-topo>.dw-wrap{display:grid!important;grid-template-columns:minmax(0,34%) minmax(0,1fr);column-gap:56px;align-items:start;text-align:left;max-width:1200px;margin-left:auto;margin-right:auto}.lv-topo>.dw-wrap>*{grid-column:2;margin-left:0!important;margin-right:0!important;max-width:none}.lv-topo>.dw-wrap>.lv-mosaico{grid-column:1;grid-row:1/span 9;aspect-ratio:auto!important;height:auto!important;width:100%!important;margin:0!important}.lv-topo>.dw-wrap>.lv-cred{grid-column:1;grid-row:10;text-align:left}.lv-topo .lv-capa{height:auto!important;width:100%!important;display:block!important}.lv-topo .lv-capa img{width:100%!important;max-width:100%!important;height:auto!important}.lv-topo .wlb-ler{align-items:flex-start!important;text-align:left!important;margin-top:16px!important}.lv-topo .dw-btns,.lv-topo .wl-shb{justify-content:flex-start}}@media (min-width:768px){.lv-topo>.dw-wrap>*:not(.lv-mosaico),.lv-topo>.dw-wrap>*:not(.lv-mosaico) *{text-align:left!important}.lv-topo .lv-meta,.lv-topo .lv-selo{justify-content:flex-start!important}.lv-topo .lv-h1{font-size:clamp(32px,3.4vw,52px)}.lv-topo .lv-mosaico{margin-top:8px!important}}';document.head.appendChild(ly);}livro(R);lerOnline(R);}
 estanteGratis();
 var s=document.querySelector('#para-ler[data-xc="livros"]');if(s&&s.style.display!=='none')perfil(s);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
window.addEventListener('load',run);
})();
