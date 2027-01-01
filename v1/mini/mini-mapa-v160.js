/* mini-mapa-v160 (2027-01-01): = mini-mapa-v159 + 35 mapas (eugenie-clark, anna-mani, wangari-maathai, sophia-hinerangi, gan-ying, otto-lilienthal, nuno-tristao, aziz-ab-saber, william-of-rubruck, adelmar-coimbra-filho, antonio-raimondi, bernard-moitessier, ella-deloria, herodotus, joao-barbosa-rodrigues, katsuko-saruhashi, marie-dorion, tatiana-proskouriakoff, afanasy-nikitin, carlos-finlay, delia-akeley, georg-wilhelm-steller, hans-staden, maria-czaplicka, nicolas-baudin, paulo-vanzolini, salim-ali, shen-kuo, tevake, victor-hess, orundellico, yuranigh, patyegarang, tommy-windich, cristina-calderon). Só o índice muda; os mapas estão em v1/mini/dados-1/. Guia: ferramentas/exploradores-30b-2027-01-01. Desfazer: voltar para mini-mapa-v159.js. */
(function(){
'use strict';
// configuração por página: atributo data-mm na figura ou tabela CFG pelo slug da URL (gerada por config_paginas.py)
// v158: os mapas ficam em dados-1/<chave>-<versão>.json, um por página, e só vêm quando o mapa chega perto da tela.
// IDX: chave -> versão (início do sha256 do arquivo). CASCA: só as páginas com mais de uma figura ou com marca (figsvg, figtall, esc, px). TXT: textos por língua, para figura com data-mm.
// Não mexer à mão nestas linhas: somar.py
const DADOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/dados-1/';
const IDX={"abel-tasman":"18b5ddba","aconcagua":"c13e8784","adrien-de-gerlache":"e280ddbb","al-andrich":"35ff8ec8","alaska":"8ae918b8","alberto-andrich":"35ff8ec8","alberto-de-agostini":"bf4c0f34","alberto-santos-dumont":"d6e9ffa1","aleixo-belov":"3243c933","aleutian-islands":"568e04ac","alexander-von-frantzius":"90103d40","alexander-von-humboldt":"f6af0ad8","alexandre-socci":"915b97e2","alfred-russel-wallace":"e9996648","alfred-wegener":"3fc2de5e","amelia-earhart":"a8695852","amerigo-vespucci":"8bd528d1","amyr-klink":"0172b026","annapurna-i":"20414c12","antarctic-peninsula":"ee6c08a0","antarctica":"6f1721bc","antoine-de-saint-exupery":"d12cab86","arthur-simoes":"81becc79","auda-abu-tayi":"eee2a0e8","auguste-piccard":"6909cc68","augusto-ruschi":"f78b193c","azores":"9884834f","bali":"97857e7c","banff-national-park":"9e1f7c43","bartolomeu-dias":"05bb1be5","bering-strait":"5197cc75","beto-pandiani":"6a7efbe2","blue-grotto-capri":"85bbf91a","borge-ousland":"81d65327","broad-peak":"af60c9b7","bwindi-mountain-gorillas":"2b5c96b4","cambridge-bay":"8edda300","canaima-national-park":"8a7ea501","candido-rondon":"b00b4f51","cape-chelyuskin":"04793ca3","cape-horn":"87cb7c07","cape-town":"4bc31ea0","cappadocia-hot-air-balloons":"9816fee3","carl-von-martius":"3c087f5e","carlsbad-caverns":"f2ec78bc","carsten-borchgrevink":"1fd8c1af","carstensz-pyramid":"d477710a","caves-of-drach":"bb434b39","chapada-diamantina-national-park":"f5bd77ef","chapada-dos-veadeiros-national-park":"38be9f88","charles-darwin":"fcf22cde","charles-francis-hall":"20128938","charles-lindbergh":"c705212e","cho-oyu":"4d8eb1ab","chris-bonington":"78f2c1b2","christopher-columbus":"89601256","churchill-manitoba":"bd746e38","corcovado-national-park":"75331f44","costa-rica":"e0779ff2","cristian-dimitrius":"f9d6cf42","daniel-boone":"4a8f588a","daniel-janzen":"87714295","danilo-espana-e-luah-galvao":"e6a02d29","david-livingstone":"31f90368","denali-national-park-and-preserve":"1d6aa804","dhaulagiri":"0342f000","didier-daurat":"3173e028","douglas-mawson":"529b4bc5","drake-passage":"0042e90b","edouard-alfred-martel":"4c1b2f68","eisriesenwelt":"2902e2d6","ejnar-mikkelsen":"21f0808b","ella-maillart":"9f2e19e3","eric-shipton":"285329fb","ernest-shackleton":"39963a53","erta-ale":"a20bb34e","etosha-national-park":"23b43721","fabian-von-bellingshausen":"7971dbf0","faisal-i":"efa6e821","ferdinand-hayden":"ff73703e","ferdinand-magellan":"bf30b98e","fernando-de-noronha-marine-national-park":"3eb60bc2","fernao-mendes-pinto":"71bc9317","fimmvorduhals-eyjafjallajokull":"6ac59f86","fiordland-national-park":"dbd57cf5","flavio-leao":"fee0f204","florence-dixie":"9b03e8fd","francis-drake":"6f2e5477","francisco-de-orellana":"a7155ca5","francisco-moreno":"e2dcb32f","frank-hurley":"cd3f7b47","frank-wild":"f3023a66","frank-worsley":"3b6293a2","frasassi-caves":"755cd3bd","fridtjof-nansen":"61f72238","galapagos-national-park":"fcc7781f","gasherbrum-i":"105c66ff","gaspar-corte-real":"374a0a31","george-vancouver":"5242f29e","gertrude-bell":"4cf15afb","gil-gonzalez-davila":"2c266317","grand-canyon-national-park":"d07ab634","great-barrier-reef-marine-park":"2ed530c7","guilherme-kodja":"58d4e739","gunung-mulu-national-park":"1ea5a1a3","gustavo-ziller":"3afc1787","hang-son-doong":"da24d60b","hans-meyer":"8f681ee9","harper-and-stuck":"00661f28","hekla":"b756d9b2","henri-coudreau":"add4d477","henri-guillaumet":"79d1679d","henri-pittier":"2ca8a07b","henry-hudson":"4d90b72a","henry-morton-stanley":"fee0b2ce","henry-walter-bates":"4f766df2","hernando-de-soto":"01d65f24","hillary-and-tenzing":"593160ae","huni-kuin":"2ece2967","ibn-battuta":"fe805b9b","igor-belly":"737a77db","iguazu-national-park":"01926c89","isabelle-eberhardt":"76456844","itatiaia-national-park":"6b40f448","jacques-cartier":"1baee3b7","jacques-cousteau":"74cf311c","jalapao-state-park":"cf285b0a","james-bruce":"486bb379","james-clark-ross":"ed39effc","james-cook":"2add2dcc","jane-goodall":"bf0083ed","jean-mermoz":"67681ecd","johannes-rebmann":"bc8013df","john-cabot":"02184b9b","john-franklin":"782dd6f7","john-hanning-speke":"54515459","john-muir":"ab36e8c3","john-rae":"f2009521","joseph-banks":"e19d0b2b","juan-rodriguez-cabrillo":"3ea84f0e","juan-sebastian-elcano":"81b97d74","juan-vazquez-de-coronado":"d821ed4a","jules-dumont-durville":"d7d3aa1b","julius-payer":"d88a1a4a","junko-tabei":"4b03f312","k2":"189eb44f","kakadu-national-park":"d0e91e11","kangchenjunga":"9b08b926","karina-oliani":"083fc8d6","kawah-ijen":"5138c7fc","kaziranga-national-park":"5ac2f557","kilauea":"4f58e11d","kilimanjaro-national-park":"7f6cf842","knud-rasmussen":"22dddcc8","komodo-national-park":"45ad8eb1","krakatoa":"78fe36ac","kruger-national-park":"da9c20a7","leif-erikson":"fd39033f","lencois-maranhenses-national-park":"ec289f6d","lewis-and-clark":"77e945b7","lhotse":"7297c022","liz-parkinson":"c72b0779","los-glaciares-national-park":"834632ff","ludvig-mylius-erichsen":"1ff419b4","madhusudan-deepak-patidar":"318da9a7","makalu":"6da0948f","mammoth-cave":"a38b6605","manaslu":"5ca2f378","manu-national-park":"223dd0a5","marcio-lisa":"7ef1b6ba","marco-polo":"e1360414","marcos-pontes":"7e3d251c","marquesas-islands":"2dead06a","martin-frobisher":"0ea4fcd4","mary-kingsley":"728247a8","matthew-henson":"de0b86a8","matthias-zurbriggen":"d5ff7f40","max-fercondini":"2753831e","maximo-kausch":"20d85663","michel-siffre":"27f231f8","mike-oshea":"1f07d6f9","milford-track":"a6eed506","moremi-game-reserve":"c3b0121d","mount-bromo":"fd69e386","mount-elbrus":"8edd84ee","mount-etna":"f935ca2e","mount-everest":"53bc9c32","mount-kosciuszko":"bce11e02","mount-nyiragongo":"7f0c3615","mount-pico":"9c30b95f","mount-rinjani":"e4d06b12","mount-teide":"43e3791d","mount-vesuvius":"77f7b81d","mount-yasur":"6e309519","mundo-was--a-saga-da-aeropostale":"7187464c","mundo-was--a-saga-da-navegacao-portuguesa":"f886f6af","mundo-was--brejoes-connection":"8ecc4927","mundo-was--incendios-do-pantanal-2020":"a0ac25e9","mundo-was--inuit":"09fd9a3c","mundo-was--mundo-por-terra":"fe6d7641","mundo-was--northeast-greenland":"c34a6a2a","mundo-was--northwest-passage":"a81d9ac0","mundo-was--o-salto":"9714140d","mundo-was--pantanal":"87307af4","mundo-was--rota-polar":"d13d60a2","mundo-was--socotra":"ed8f3682","mundo-was--yellowstone":"ba215604","murmansk":"96733a3c","nanga-parbat":"ccb71958","nasib-al-bakri":"d363a4f2","neil-armstrong":"09c62f59","new-caledonia":"6613b6ea","norbert-casteret":"5d70f84c","northeast-greenland-national-park":"db167608","northeast-passage":"b5c20f53","northwest-passage":"7e8d860f","ojos-del-salado":"c39579c6","ol-doinyo-lengai":"75973b6d","oleg-and-sophie-belly":"d3b3b338","otto-nordenskjold":"228a8662","panama-canal":"416041c3","pantanal-matogrossense-national-park":"a2d2b824","pedro-alvares-cabral":"b5b26b9d","pedro-teixeira":"f31fc224","percy-fawcett":"3f53a2c3","pero-da-covilha":"ceb399a9","peter-freuchen":"f0940a95","piton-de-la-fournaise":"8e9bb329","plitvice-lakes-national-park":"71127872","port-lockroy":"e470a9a9","postojna-cave":"65833cc3","prince-henry-the-navigator":"7d5fa9e4","raja-ampat":"21274436","reinhold-messner":"7196750a","richard-burton":"fc59cb2d","richard-byrd":"f4543299","richard-spruce":"ca1a4104","roald-amundsen":"f91a3f93","robert-falcon-scott":"14f44d08","robert-fitzroy":"08443a37","robert-peary":"18ad5c02","robert-schomburgk":"d489667b","roy-rudnick-e-michelle-weiss":"bc2e1521","sagarmatha-national-park":"8f1523df","sakurajima":"c0108289","salvador":"859f66c0","santorini-volcano":"e227d7cc","sarek-national-park":"ae694cdd","serengeti-national-park":"ac9c753e","serra-da-capivara-national-park":"69caf10e","skocjan-caves":"e8762a2e","sri-lanka":"25669dff","ss-thistlegorm":"73ab11f2","stephen-bishop":"12575148","stromboli":"52ff5eb8","suez-canal":"0e789557","sydney-possuelo":"fdd4bbfa","sylvia-earle":"3b588267","t-e-lawrence":"3b3d8232","tahiti":"55ecfca9","thor-heyerdahl":"9e334333","timanfaya-national-park":"29b20fc7","torres-del-paine-national-park":"e03eaa17","torres-strait":"6af0d5f3","uluru-kata-tjuta-national-park":"59c97e97","umberto-nobile":"8b800e75","ushuaia":"afba43c1","utqiagvik":"78d79086","valdes-peninsula":"bd6db0bb","valentina-tereshkova":"067eb964","valter-patrial":"c71f914e","vasco-da-gama":"927456f6","vasco-nunez-de-balboa":"c71d09cd","vatnajokull-national-park":"9e2d7314","vernadsky-station":"e952454b","villarrica-volcano":"e7d1c325","villas-boas-brothers":"a7af39a4","vinson-massif":"3f09ce21","virunga-national-park":"99346dcc","vitus-bering":"2f9a42e0","vivian-fuchs":"024bd9e0","wadi-rum-protected-area":"1722d011","waitomo-caves":"a6e51c13","waldemar-niclevicz":"a1d9fc8b","walter-bonatti":"30dcbdb3","wanda-rutkiewicz":"c05e0c6d","wilfred-thesiger":"7839048b","willem-barentsz":"20dda092","william-beebe":"17bdcacf","william-more-gabb":"ef17ee72","wrangel-island":"ec792da9","yellowstone-national-park":"553c11f4","yemen":"8b03cb06","yosemite-national-park":"f0aaf4d1","yuri-gagarin":"d754f1a3","zhangjiajie-national-forest-park":"72b10fb8","zheng-he":"f27d429e","igor-bely":"737a77db","barao-de-langsdorff":"931fa776","jacques-piccard":"a09f655e","lincoln-ellsworth":"cd7f5ca1","francisco-pizarro":"ff777e60","luis-vaz-de-torres":"7748e879","don-walsh":"d96d63ca","hjalmar-johansen":"75c1d8d3","theodore-roosevelt":"476855e4","james-weddell":"dd77b14a","aime-bonpland":"e11b120b","hercule-florence":"d5ce485d","euclides-da-cunha":"131b57fd","emilie-snethlage":"ddd536a3","alexandre-rodrigues-ferreira":"41e631b9","hiram-bingham":"62f510ab","alvar-nunez-cabeza-de-vaca":"6fdbce14","victor-vescovo":"edebe3ad","bill-stone":"d21e09e1","nellie-bly":"681e4973","annie-smith-peck":"28635a5a","gertrude-ederle":"cb7efb5e","beryl-markham":"6520951c","lynne-cox":"fb8dfdd7","felicity-aston":"425f009e","hermann-buhl":"06d90938","jerzy-kukuczka":"b95c702d","nirmal-purja":"2e92e934","aleksander-doba":"81a6c09d","salomon-august-andree":"99b1a66e","michael-collins":"bae20fbe","alexei-leonov":"ed9d2aca","nikolai-przhevalsky":"879bcd47","sven-hedin":"2df4be2d","freya-stark":"5c3db9b2","marie-tharp":"947d8a67","bruce-heezen":"ae7483a9","maya-gabeira":"9adea48f","kristin-harila":"b95a6d1b","tenjen-lama-sherpa":"2e972614","alan-eustace":"181a36d0","ahmed-gabr":"cb9a5eb4","alexey-molchanov":"0ce9cd0c","francois-gabart":"8b1be73a","oleg-kononenko":"d2cff9e7","bertrand-piccard":"b2f40974","brian-jones":"600f1a4f","george-mallory":"18a3da96","andrew-irvine":"bc28ded8","maurice-herzog":"53094497","louis-lachenal":"1e703cee","edmund-hillary":"9530d630","tenzing-norgay":"0b8ca6ff","meriwether-lewis":"1ecf850b","william-clark":"a3da32cc","walter-harper":"39dc6cd5","hudson-stuck":"6acebe48","nain-singh":"8a315504","kintup":"75107edc","james-chuma":"2e0d5c51","abdullah-susi":"b6a959da","edward-whymper":"a81d45d1","sally-ride":"fc0dc8e7","louis-bleriot":"edae3734","samuel-de-champlain":"51641741","martin-alonso-pinzon":"d416041b","vicente-yanez-pinzon":"cee1e7f9","ada-blackjack":"8367214a","sidi-mubarak-bombay":"c2250ce5","hans-hendrik":"7b2729aa","taqulittuq":"d005ffbc","thanadelthur":"6ca1fc8c","matonabbee":"df377185","estevanico":"f5a3ec31","york":"6de4c3d3","fanny-bullock-workman":"5e12dd89","isabella-bird":"8529c85d","bessie-coleman":"a66c7101","ynes-mexia":"ab78b9da","jackey-jackey":"0c160eb0","teodoro-sampaio":"e368fccb","hasekura-tsunenaga":"7c87fc01","nakahama-manjiro":"b1843874","ada-rogato":"f9d93555","couto-de-magalhaes":"a21fa5ea","mau-piailug":"c767a27d","samuel-ajayi-crowther":"4adc566b","pasang-lhamu-sherpa":"f19a2eec","ang-tharkay":"1180d311","zhang-qian":"49e0eec5","xu-xiake":"e88f9e98","arnarulunnguaq":"243accbe","dersu-uzala":"3b7ac3d9","rabban-bar-sauma":"bda51fb0","hyecho":"c0955043","pedro-joao-baptista":"e8292072","isabel-godin-des-odonais":"2bafc912","ghulam-rassul-galwan":"fb7ef6ad","kalpana-chawla":"56e58ddf","niede-guidon":"d99ec37e","keish-skookum-jim":"f90a8207","ahmed-hassanein":"a7400a30","al-biruni":"f0ed5f1b","ali-wallace":"6f979434","alonso-de-hojeda":"dafaddd2","annette-laming-emperaire":"7652f8da","auguste-mariette":"e72ae820","dorothy-garrod":"af1f3db7","duarte-pacheco-pereira":"88d248aa","emil-racovita":"5bc85746","ida-pfeiffer":"6de80268","jean-philippe-lauer":"f4eed763","julio-c-tello":"d416b4a7","khaemwaset":"bf68da33","leo-africanus":"8e329b11","odoric-of-pordenone":"edaad33c","ootah-egingwah-seegloo-ooqueah":"cb9dca09","radhanath-sikdar":"8cc7a86e","ralph-plaisted":"218ba9dd","shoqan-walikhanov":"607e235c","te-rangi-hiroa":"71e820dc","wally-herbert":"aeb2f3a8","wright-brothers":"e116da2e","zakaria-goneim":"60db5c53","karl-weyprecht":"155e87e6","luis-pardo":"ed6376ae","jose-maria-sobral":"496151f8","heinrich-barth":"f209e1fe","dorugu":"c3dc9b1e","marianne-north":"ad558d03","luiz-cruls":"1dfc7a62","edgard-roquette-pinto":"75dff44b","evliya-celebi":"f675aa0c","faxian":"8a42cfec","ibn-fadlan":"a48f3c8c","ibn-jubayr":"fe3cd51d","enrique-of-malacca":"75de4ecc","isabel-barreto":"2be325d7","nobu-shirase":"39847e3f","naomi-uemura":"a148de50","therese-of-bavaria":"0ea2282a","joao-ribeiro-de-barros":"f33e2899","aida-de-acosta":"a5757b3f","tom-crean":"19b50c4a","octavie-coudreau":"83a810cd","curt-nimuendaju":"9dbcd4c3","manuel-urbano-da-encarnacao":"84f9b88e","luiz-thomaz-reis":"5782dbc7","felipe-guaman-poma-de-ayala":"54979e44","amir-mehdi":"04c87cdc","agustin-lizarraga":"4ad02ea9","maria-reiche":"ec854900","katia-krafft":"9fc68729","maurice-krafft":"033f7c53","ernst-haeckel":"5492ea3f","nikolai-miklouho-maclay":"262d6065","alexandre-de-serpa-pinto":"6f7b59c6","hermenegildo-capelo":"72cb375a","roberto-ivens":"0b1911aa","charles-marie-de-la-condamine":"512d7eff","pierre-louis-maupertuis":"d65c25df","joseph-dalton-hooker":"0322cb47","gertrude-caton-thompson":"6a2b16e0","louis-agassiz":"3e6b9da0","charles-frederick-hartt":"e7c35141","fritz-muller":"20b2b4ff","carlos-chagas":"d027efc2","peter-habeler":"1b288d16","alexander-kellas":"132c1ff9","anna-curtenius-roosevelt":"a95daa2f","betty-meggers":"921cdc03","max-uhle":"6148d1e2","elisha-kent-kane":"ac45ecd6","isaac-israel-hayes":"344cb84d","george-w-de-long":"3d257ef5","ben-finney":"0e06a204","j-harlen-bretz":"2b5a3f8f","henrique-morize":"539b7c6e","llewellyn-ivor-price":"d221044c","charles-doolittle-walcott":"725f56da","barnum-brown":"25663edb","jules-janssen":"9be1ccd1","jennifer-clack":"9eb56cc4","kathryn-sullivan":"dd2d60f8","william-lambton":"3a766128","ang-rita-sherpa":"0ed3c1d1","yeda-pessoa-de-castro":"dcbd0323","kamoya-kimeu":"21bc747d","mary-leakey":"10eb809c","sydney-parkinson":"958e5b95","luigi-balugani":"03d0df47","shaikh-zain-ud-din":"296d43ef","govindoo":"43fd59ce","kawahara-keiga":"c5c97cd8","john-sakeouse":"3a4426b1","jose-joaquim-freire":"9c4dee30","elizabeth-gould":"ca795f85","adela-breton":"974c53db","frances-anne-hopkins":"48c1e9b4","gil-eanes":"f285c0b5","rene-caillie":"e132bbc0","ludwig-leichhardt":"8c2f51cd","maria-graham":"71744089","johann-baptist-von-spix":"c888a965","auguste-de-saint-hilaire":"9e2b514f","johann-ludwig-burckhardt":"4971526f","hester-stanhope":"fbfaf320","alexine-tinne":"93af810a","pytheas":"8fda5e7a","anesia-pinheiro-machado":"a2dc5491","antonio-pigafetta":"da3fe110","apsley-cherry-garrard":"9cc2a4b3","diogo-cao":"1cb77d49","jacob-wainwright":"613875e3","jean-francois-de-la-perouse":"8832f663","ma-huan":"d8dea1d9","margaret-mee":"8dc36232","mary-anning":"266582d1","mina-hubbard":"073cfd2f","annie-londonderry":"828ec1dd","barbara-hillary":"11b6e654","ekai-kawaguchi":"13e14f88","francisco-jose-de-caldas":"c7b7f730","james-beckwourth":"659e64da","louise-boyd":"2eb4d80e","luis-piedrabuena":"ac352961","mamiya-rinzo":"c0278547","nasir-khusraw":"e71a63b7","pedro-vicente-maldonado":"37d1938a","selim-aga":"2b58315e","yijing":"7c7ddb55","zhou-daguan":"15a7e37a","lucy-walker":"441cef51","alexander-mackenzie":"e8ab41fe","vilhjalmur-stefansson":"da1d5aa3","raymonde-de-laroche":"1d1ee8fd","dian-fossey":"ed6ff6fe","phanthog":"ecf27b1c","bertha-lutz":"f7931ced","florence-baker":"85750ec1","gudrid-thorbjarnardottir":"205c3cc0","harkhuf":"65bcd3c7","ipiirvik":"08b80d45","jean-de-lery":"4bc1b9f1","johanna-dobereiner":"82f2480d","john-ross":"5526558c","matthew-flinders":"8cb94d3e","nawang-gombu":"434c2cd8","alain-bombard":"fecb9f59","amy-johnson":"e42fff31","antonio-raposo-tavares":"f4d7fa8b","edith-ronne":"eca8e8e8","francisco-jose-de-lacerda-e-almeida":"85e4b45c","ibn-al-haytham":"e61e70d2","lois-jones":"f2ce664d","luis-valcarcel":"8a765cc4","rachel-carson":"68bbf338","wu-lien-teh":"fe36e8bd","babu-chiri-sherpa":"9c7a55a8","darcy-ribeiro":"a8ed8cd9","egeria":"1982f6d6","hanno-the-navigator":"c9578830","inge-lehmann":"194e64fc","jean-batten":"7ab09ce0","john-wesley-powell":"4ed0b11b","maria-klenova":"47bba406","poon-lim":"205423d7","vital-brazil":"e648b817","berta-ribeiro":"b98bfe3d","cecilia-payne":"95a601fb","erik-the-red":"54085899","ermanno-stradelli":"3e9b4a4f","graziela-maciel-barroso":"9c55be9a","jean-francois-champollion":"78ea5899","jeannette-piccard":"48a9956c","kishen-singh":"fe17722b","saman-kunan":"5b32a271","al-masudi":"88e96ae8","ann-davison":"f36745d8","antonio-de-andrade":"71ae5271","bento-de-gois":"4c598feb","janaki-ammal":"ccd5dda3","katherine-johnson":"e7cc6adb","lotfia-el-nadi":"72c87074","mabel-purefoy-fitzgerald":"8d2f039f","sheck-exley":"64e36b32","eugenie-clark":"30734a53","anna-mani":"75a6a607","wangari-maathai":"4502ea24","sophia-hinerangi":"fddcef12","gan-ying":"df57fe88","otto-lilienthal":"09a4b4cc","nuno-tristao":"4dc53a57","aziz-ab-saber":"936675ca","william-of-rubruck":"4c4e23bc","adelmar-coimbra-filho":"6ca02cc1","antonio-raimondi":"3b7e5577","bernard-moitessier":"aa036d3e","ella-deloria":"91bbb6c0","herodotus":"bd408747","joao-barbosa-rodrigues":"e9763284","katsuko-saruhashi":"f08b9f32","marie-dorion":"ee73ed73","tatiana-proskouriakoff":"026f7827","afanasy-nikitin":"447b1cf2","carlos-finlay":"f07ab386","delia-akeley":"5a9e67b1","georg-wilhelm-steller":"0db90012","hans-staden":"ca8f3f9b","maria-czaplicka":"46c9e296","nicolas-baudin":"1d06c201","paulo-vanzolini":"7971b581","salim-ali":"1ddbfe86","shen-kuo":"2de1a1eb","tevake":"eef06419","victor-hess":"0fbb5cce","orundellico":"3f391c53","yuranigh":"b3180009","patyegarang":"de297dd2","tommy-windich":"5a6c4276","cristina-calderon":"c6b248d2"};
const CASCA={"alexandre-socci":[{},"oculta"],"antarctica":[{},"oculta","oculta"],"beto-pandiani":["oculta","oculta",{}],"borge-ousland":[{},"oculta"],"chapada-dos-veadeiros-national-park":[{},"oculta"],"charles-darwin":[{"figsvg":1},"oculta"],"flavio-leao":{"esc":"img[src*=\"flavio-leao-info-etapas\"]","px":1},"guilherme-kodja":[{},"oculta"],"huni-kuin":[{},"oculta"],"iguazu-national-park":[{"figtall":1},"oculta","oculta"],"mundo-was--brejoes-connection":[{},"oculta"],"mundo-was--mundo-por-terra":[{},"oculta"],"mundo-was--northeast-greenland":[{},"oculta"],"mundo-was--northwest-passage":[{},"oculta"],"mundo-was--o-salto":[{},"oculta"],"mundo-was--pantanal":[{},"oculta"],"mundo-was--rota-polar":[{},"oculta"],"mundo-was--socotra":[{},"oculta"],"mundo-was--yellowstone":[{},"oculta","oculta"],"northeast-greenland-national-park":[{},"oculta"],"richard-burton":[{},"oculta"],"roald-amundsen":[{},"oculta"],"roy-rudnick-e-michelle-weiss":[{},"oculta"],"valter-patrial":[{},"oculta"]};
const TXT={"en":["632429de","cdc58a86","bc7d7cb5"],"es":["26817a01","1e5f48ed","1bb78763"],"fr":["017e5b26","19538310","eb278be4"]};
const tem=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const PSLUG=location.pathname.replace(/\/+$/,'').split('/').pop();
// v8: CFG[slug] pode ser uma lista, um item por mapa da página, na ordem em que aparecem (null = deixa o mapa estático)
// v41: reportagens em /mundo-was/ podem ter config própria (arquivo mundo-was--<slug>.json), sem colidir com /destinations/<slug>
const CHAVE=/\/mundo-was\//.test(location.pathname)&&tem(IDX,'mundo-was--'+PSLUG)?'mundo-was--'+PSLUG:tem(IDX,PSLUG)?PSLUG:'';
const C0=CHAVE?(tem(CASCA,CHAVE)?CASCA[CHAVE]:{}):null,cfgDe=(i)=>Array.isArray(C0)?C0[i]:(i===0?C0:null);
// v42: cfg.figsvg=1 inclui também figuras dw-fig com mapa SVG antigo (perfil de Darwin, que não usa dw-fig-map)
const C00=Array.isArray(C0)?C0[0]:C0,FSEL='figure.ds-fig-map, figure.dw-fig-map'+(C00&&C00.figsvg?', figure.dw-fig':'')+(C00&&C00.figtall?', figure.ds-fig-tall':''); // v64: cfg.figtall=1 inclui figure.ds-fig-tall com mapa SVG (trilhas do Iguaçu)
const FIGS=[...document.querySelectorAll(FSEL)].filter(f=>!f.matches('.dw-fig')||f.matches('.dw-fig-map,.ds-fig-map')||/mapa[^/]*\.svg/i.test((f.querySelector('img')||{}).src||'')).map((f,i)=>(f.__mmi=i,f.matches('.ds-fig-map')||f.classList.add('dw-fig-map'),f)).filter(f=>{if(cfgDe(f.__mmi)==='oculta'){f.style.display='none';return false}return f.hasAttribute('data-mm')||cfgDe(f.__mmi)});
const p0=location.pathname,hl=(document.documentElement.lang||'').toLowerCase();
const L=/^\/en(\/|$)/.test(p0)?'en':/^\/es(\/|$)/.test(p0)?'es':/^\/fr(\/|$)/.test(p0)?'fr':hl.startsWith('en')?'en':hl.startsWith('es')?'es':hl.startsWith('fr')?'fr':'pt';
const PFX=L==='pt'?'':'/'+L;
const TX={
 'O mapa interativo não abriu neste aparelho.':['The interactive map did not open on this device.','El mapa interactivo no se abrió en este dispositivo.','La carte interactive ne s’est pas ouverte sur cet appareil.'],
 'Explore o Mapa da aventura':['Explore the Adventure Map','Explore el Mapa de la aventura','Explorez la Carte de l’aventure'],
 'Carregando o mapa…':['Loading the map…','Cargando el mapa…','Chargement de la carte…'],
 'Mundo':['World','Mundo','Monde'],'Ver o mundo inteiro':['See the whole world','Ver el mundo entero','Voir le monde entier'],
 'Aqui':['Here','Aquí','Ici'],'Voltar para perto':['Back to the area','Volver a la zona','Revenir à la zone'],
 'Aproximar':['Zoom in','Acercar','Zoomer'],'Nível de zoom':['Zoom level','Nivel de zoom','Niveau de zoom'],'Aproximar no mapa':['Zoom in on the map','Acercar en el mapa','Zoomer sur la carte'],'Afastar e ver tudo':['Zoom out to see everything','Alejar y ver todo','Dézoomer pour tout voir'],'Tela cheia':['Full screen','Pantalla completa','Plein écran'],'Sair da tela cheia':['Exit full screen','Salir de pantalla completa','Quitter le plein écran'],'Ver a rota inteira':['See the whole route','Ver la ruta entera','Voir tout l’itinéraire'],'Afastar':['Zoom out','Alejar','Dézoomer'],
 'Anterior':['Previous','Anterior','Précédent'],'Próximo':['Next','Siguiente','Suivant'],'de':['of','de','sur'],
 'Fechar':['Close','Cerrar','Fermer'],'Ártico':['Arctic','Ártico','Arctique'],'Antártica':['Antarctica','Antártida','Antarctique'],'Outros lugares':['Other places','Otros lugares','Autres lieux'],'Rota':['Route','Ruta','Itinéraire'],'Trechos':['Stages','Tramos','Étapes'],'Ver o perfil':['See the profile','Ver el perfil','Voir le profil'],'Ler na página':['Read on this page','Leer en esta página','Lire sur cette page'],'Globo':['Globe','Globo','Globe'],'Plano':['Flat','Plano','Carte plane'],'No plano, o trecho perto do polo não aparece. Use o globo para ver a rota inteira.':['The flat map cannot show the area near the pole. Use the globe to see the whole route.','En el plano no aparece el tramo cerca del polo. Use el globo para ver la ruta entera.','Sur la carte plane, la zone proche du pôle n’apparaît pas. Utilisez le globe pour voir tout l’itinéraire.'],'Ler o guia completo':['Read the full guide','Leer la guía completa','Lire le guide complet'],
 'Esta página':['This page','Esta página','Cette page'],
 'Ver no Mapa da aventura':['View on the Adventure Map','Ver en el Mapa de la aventura','Voir sur la Carte de l’aventure'],
 'Foto:':['Photo:','Foto:','Photo :'],'Cidade':['Town','Ciudad','Ville'],'Citado nesta página':['Mentioned on this page','Citado en esta página','Cité sur cette page'],
 'Mapa interativo: arraste para mover, use os botões ou Ctrl + roda para aproximar.':['Interactive map: drag to move, use the buttons or Ctrl + scroll to zoom.','Mapa interactivo: arrastre para mover, use los botones o Ctrl + rueda para acercar.','Carte interactive : faites glisser pour vous déplacer, utilisez les boutons ou Ctrl + molette pour zoomer.'],
 'Use Ctrl + roda do mouse para aproximar o mapa':['Use Ctrl + scroll to zoom the map','Use Ctrl + rueda del ratón para acercar el mapa','Utilisez Ctrl + molette pour zoomer sur la carte'],
 'Use ⌘ + roda do mouse para aproximar o mapa':['Use ⌘ + scroll to zoom the map','Use ⌘ + rueda del ratón para acercar el mapa','Utilisez ⌘ + molette pour zoomer sur la carte'],
 'Use dois dedos para mover o mapa':['Use two fingers to move the map','Use dos dedos para mover el mapa','Utilisez deux doigts pour déplacer la carte'],
 'Mergulho':['Diving','Buceo','Plongée'],'Trekkings':['Treks','Trekkings','Treks'],'Grandes cumes':['Great summits','Grandes cumbres','Grands sommets'],'Vulcões':['Volcanoes','Volcanes','Volcans'],
 'Atividades de aventura':['Adventure activities','Actividades de aventura','Activités d’aventure'],'Observação de fauna':['Wildlife watching','Observación de fauna','Observation de la faune'],
 'Naufrágios':['Shipwrecks','Naufragios','Épaves'],'Cavernas':['Caves','Cuevas','Grottes'],'Baleias':['Whales','Ballenas','Baleines'],'Grandes trilhas':['Long-distance trails','Grandes senderos','Grands sentiers'],
 'Polos':['Poles','Polos','Pôles'],'Travessias':['Crossings','Travesías','Traversées'],'Bike':['Bike','Bici','Vélo'],'Off-road':['Off-road','Off-road','Tout-terrain'],'Expedições':['Expeditions','Expediciones','Expéditions'],
 'Destaques WAS':['WAS highlights','Destacados WAS','Coups de cœur de la WAS'],'Rotas':['Routes','Rutas','Itinéraires'],
 'Dificuldade {n} de 5':['Difficulty {n} of 5','Dificultad {n} de 5','Difficulté {n} sur 5'],'Melhores meses':['Best months','Mejores meses','Meilleurs mois']
};
const t=s=>L==='pt'||!TX[s]?s:TX[s][L==='en'?0:L==='es'?1:2];
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sem=s=>String(s||'').normalize('NFD').replace(/\p{M}/gu,'').toLowerCase();
// v8: textos da configuração podem vir por idioma {pt,en,es}; longitudes além de 180° voltam ao intervalo
const lo=v=>v&&typeof v==='object'&&!Array.isArray(v)?(v[L]||v.pt||''):(v||'');
const nx=x=>((x+180)%360+360)%360-180;
const slug=s=>sem(s).replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');
const MLV='5.24.0',MLB='https://cdn.jsdelivr.net/npm/maplibre-gl@'+MLV+'/dist/maplibre-gl';
const GHB='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@387bc7d62ac1901ed1b5a3cda5eba5259d13d9fc/v1/',GHF='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@73de87dc31deb36f193edea8bc9255fb58f93418/v1/',MINI='https://cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados@32dc150bd65e96efc2ad6b0a007b9c6173788246/v1/mini/',WF='https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/';
const URLS={
 base:[MINI+'mini-base.json'],bat:[GHB+'mapa-batimetria.json',WF+'6b075398265e18baec641588_mapa-batimetria-v1.json'],
 relO:[GHB+'mapa-relevo-oeste.png',WF+'6b074cbae389b55c067b5273_mapa-relevo-oeste-v1.png'],
 relL:[GHB+'mapa-relevo-leste.png',WF+'6b074cc21041671607c29050_mapa-relevo-leste-v1.png'],
 rot:[GHB+'mapa-rotas.json'],
 dest:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-destaques-v5.json'],bal:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-baleias-v2.json'],
 cum:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-cumes-v5.json'],mt:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-mergulho-trekking-v4.json'],
 c2:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-camadas2-v4.json'],vu:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-vulcoes-v5.json'],
 fa:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-fauna-ativ-v6.json'],nf:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-naufragios-v3.json'],
 cv:['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-cavernas-v6.json']
};
// letra da camada -> [arquivo, chave dentro dele]
const CAMF={G:['mt','merg'],T:['mt','trek'],C:['cum',''],B:['bal',''],L:['c2','L'],P:['c2','P'],X:['c2','X'],K:['c2','B2'],O:['c2','O'],V:['c2','E2'],Z:['vu','VU'],W:['fa','FA'],Q:['fa','AT'],H:['nf','NF'],Y:['cv','CV'],D:['dest','']};
const CAT={D:['Destaques WAS','#b90000'],C:['Grandes cumes','#eef2f6'],G:['Mergulho','#ff7a45'],T:['Trekkings','#ffd23f'],L:['Grandes trilhas','#9be15d'],P:['Polos','#e8f4ff'],X:['Travessias','#c792ea'],K:['Bike','#ff5fa2'],O:['Off-road','#d4a373'],V:['Expedições','#7b8cff'],Z:['Vulcões','#ff6a2b'],W:['Observação de fauna','#ffb38a'],Q:['Atividades de aventura','#3fe0f0'],Y:['Cavernas','#d99bff'],H:['Naufrágios','#e8c77a'],B:['Baleias','#7fd6d2']};
const LUGPAG={"etna":"mount-etna","aconcagua":"aconcagua","raja-ampat":"raja-ampat","milford-track":"milford-track","gorilas-das-montanhas-em-bwindi":"bwindi-mountain-gorillas","baloes-da-capadocia":"cappadocia-hot-air-balloons","naufragio-do-thistlegorm":"ss-thistlegorm","peninsula-valdes":"valdes-peninsula","churchill":"churchill-manitoba","jalapao":"jalapao-state-park","stromboli":"stromboli","vesuvio":"mount-vesuvius","santorini":"santorini-volcano","teide":"mount-teide","kilauea":"kilauea","bromo":"mount-bromo","ijen":"kawah-ijen","villarrica":"villarrica-volcano","erta-ale":"erta-ale","yasur":"mount-yasur","timanfaya":"timanfaya-national-park","montanha-do-pico":"mount-pico","hekla":"hekla","eyjafjallajokull-e-fimmvor-uhals":"fimmvorduhals-eyjafjallajokull","nyiragongo":"mount-nyiragongo","ol-doinyo-lengai":"ol-doinyo-lengai","piton-de-la-fournaise":"piton-de-la-fournaise","rinjani":"mount-rinjani","krakatoa":"krakatoa","sakurajima":"sakurajima"};
const MESES={pt:['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez'],en:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],es:['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],fr:['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.']}[L];

// ---------- carregamento ----------
const cacheJ={};
function pegaU(us){let p=Promise.reject();us.forEach(u=>{p=p.catch(()=>fetch(u).then(r=>{if(!r.ok) throw 0;return r.json()}))});return p}
const DICD=L==='pt'?Promise.resolve(null):pegaU(['https://was-mapa-dados.albertoandrich.workers.dev/v1/i18n/dados-v9-'+L+'.json',(L==='fr'?GHF:GHB)+'i18n/dados-'+L+'.json']).catch(()=>null);
const SKIPD=new Set(['foto','fa','fl','fp','w','q','g','perfil','id','c','link','per','esp','pts','pc']);
function trD(x,tt,key){if(SKIPD.has(key))return x;if(Array.isArray(x))return x.map(v=>trD(v,tt,key));if(x&&typeof x==='object'){if(typeof x.n==='string')x.npt=x.n;for(const k in x)if(k!=='npt')x[k]=trD(x[k],tt,k);return x}if(typeof x==='string'){const v=tt[x.trim()];return v||x}return x}
function pega(k){if(cacheJ[k]) return cacheJ[k];if(k==='cv') return cacheJ[k]=Promise.all([pegaU(URLS[k]),L==='fr'?DICD:null]).then(([d,td])=>{const tt=(d.i18n&&d.i18n[L])||td;delete d.i18n;return tt&&L!=='pt'?trD(d,tt,''):d});const tr=!['base','bat'].includes(k);
  return cacheJ[k]=Promise.all([pegaU(URLS[k]),tr?DICD:null]).then(([d,tt])=>{if(!tt) return d;return trD(d,tt,'')})}
function carregaML(){if(window.maplibregl) return Promise.resolve();if(carregaML.p) return carregaML.p;
  const c=document.createElement('link');c.rel='stylesheet';c.href=MLB+'.css';document.head.appendChild(c);
  return carregaML.p=new Promise((ok,no)=>{const s=document.createElement('script');s.src=MLB+'.js';s.onload=ok;s.onerror=no;document.head.appendChild(s)})}

// ---------- estilo ----------
(function(){const st=document.createElement('style');st.textContent=`
.wmm{position:relative;width:100%;aspect-ratio:3/2;max-height:82vh;min-height:300px;background:#0a1622;overflow:hidden;color:#e9eef3;font-family:inherit;isolation:isolate;border:1px solid #1d2630}
.wmm.estreito{aspect-ratio:4/5;max-height:78vh}
.wmm .wmm-c{position:absolute;inset:0}
.wmm .wmm-poster{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .6s}
.wmm.pronto .wmm-poster{opacity:0;pointer-events:none}
.wmm .wmm-car{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:rgba(10,14,19,.85);padding:10px 16px;font-size:14px;z-index:3}
.wmm.pronto .wmm-car{display:none}
.wmm .maplibregl-ctrl-attrib{font-size:10px;background:rgba(10,14,19,.6)!important;color:#9aa6b2}
.wmm .maplibregl-ctrl-attrib a{color:#9aa6b2}
.wmm .maplibregl-ctrl-attrib-button{filter:invert(1)}
/* v55 (Alberto 28/11): ao rolar a página com o cursor sobre o mapa a tela não escurece; aviso de zoom só com texto (mesma regra do Mapa da aventura) */
.wmm .maplibregl-cooperative-gesture-screen{background:none!important;color:#fff;font-size:17px;z-index:6;text-shadow:0 1px 3px #000,0 0 10px rgba(0,0,0,.9);pointer-events:none}
.wmm-bts{position:absolute;left:12px;bottom:58px;z-index:4;display:flex;flex-direction:column;gap:8px}
.wmm-bt{all:unset;box-sizing:border-box;cursor:pointer;width:44px;height:44px;display:flex;align-items:center;justify-content:center;background:rgba(17,22,29,.92);border:1px solid #2a3340;color:#fff;transition:background .15s}
.wmm-zs{position:relative;width:44px;box-sizing:border-box;background:rgba(17,22,29,.92);border:1px solid #2a3340;cursor:pointer;touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
.wmm-zs:focus-visible{outline:2px solid #64aaff;outline-offset:2px}
.wmm-zs i{position:absolute;display:block;pointer-events:none}
.wmm-zs .tr{left:20px;width:4px;top:10px;bottom:10px;background:#3a4656;border-radius:2px}
.wmm-zs .fi{left:20px;width:4px;bottom:10px;max-height:calc(100% - 20px);background:#b90000;border-radius:2px}
.wmm-zs .th{left:12px;width:20px;height:20px;border-radius:50%;background:#fff;border:3px solid #b90000;box-sizing:border-box;box-shadow:0 1px 4px rgba(0,0,0,.5);transition:transform .12s}
.wmm-zs:hover .th,.wmm-zs.on .th{transform:scale(1.2)}
.wmm-bt:hover{background:#1d2631}.wmm-bt:focus-visible{outline:2px solid #64aaff;outline-offset:2px}
.wmm-bt svg{width:22px;height:22px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.wmm-leg{position:absolute;left:12px;top:12px;z-index:4;display:flex;flex-wrap:wrap;gap:6px;max-width:calc(100% - 90px);pointer-events:none}
.wmm-leg span{color:#e9eef3;font-family:inherit;background:rgba(17,22,29,.9);border:1px solid #2a3340;font-size:13px;line-height:1;padding:7px 10px;display:flex;align-items:center;gap:7px;white-space:nowrap}
.wmm-leg i{display:inline-block;width:11px;height:11px}
.wmm.estreito .wmm-leg{gap:4px;max-width:calc(100% - 76px)}.wmm.estreito .wmm-leg span{font-size:11.5px;padding:5px 7px;gap:5px}.wmm.estreito .wmm-leg .ct{display:none}
.wmm-leg i.lin{height:3px;width:18px}
.wmm-pj{position:absolute;left:12px;bottom:12px;z-index:4;display:flex;background:rgba(17,22,29,.92);border:1px solid #2a3340}
.wmm-pj button{all:unset;box-sizing:border-box;cursor:pointer;min-height:36px;padding:0 14px;color:#cfd6dd;font-size:13.5px;display:flex;align-items:center}
.wmm-pj button.on{background:#b90000;color:#fff}.wmm-vs{left:auto;right:56px;bottom:12px}.wmm-vs button.on{background:#2b3a4a}@media (max-width:639px){.wmm-vs{right:auto;left:12px;bottom:58px}.wmm.tem-vs .wmm-bts{bottom:104px}}.wmm-pj button:focus-visible{outline:2px solid #64aaff}
.wmm-av{position:absolute;left:68px;bottom:58px;z-index:4;max-width:min(360px,calc(100% - 80px));background:rgba(17,22,29,.92);border:1px solid #2a3340;color:#e9eef3;font-size:13px;line-height:1.4;padding:8px 10px}.wmm-av[hidden]{display:none}
.wmm-pol{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:hidden}
.wmm .maplibregl-popup{z-index:3}
.wmm-fs{position:absolute;right:12px;top:12px;z-index:4}
.wmm-cheia{position:fixed!important;inset:0!important;z-index:2147483000!important;max-width:none!important;width:auto!important;margin:0!important;padding:0 0 6px!important;background:#0b0f14;display:flex!important;flex-direction:column;overflow:hidden}
.wmm.wmm-sangra{border-left:0;border-right:0;max-width:none}
.wmm-cheia>.wmm{flex:1 1 auto;aspect-ratio:auto;max-height:none;min-height:0;height:auto;border:0}
.wmm-cheia>.wmm-key{flex:none;padding:10px 16px 4px;max-height:30vh;overflow:auto}
.wmm-cheia>figcaption,.wmm-cheia>.ds-fig-cap,.wmm-cheia>p{display:none!important}
html.wmm-trava,html.wmm-trava body{overflow:hidden!important}
.wmm-f .fguia{position:sticky;top:0;z-index:2;background:#0b1119;min-height:64px;padding:10px 56px 10px 16px;box-sizing:border-box;display:flex;align-items:center}
.wmm-f .fguia a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;background:#b90000;color:#fff;text-decoration:none;font-size:15px;font-weight:600;border-radius:5px}.wmm-f .fguia a:hover{background:#d10000}
.wmm-pol path{fill:none;stroke-linecap:round;stroke-linejoin:round}.wmm-pol path.s{stroke:rgba(5,8,12,.55)}
.wmm-pol .m{pointer-events:auto;cursor:pointer}.wmm-pol text{font:600 12.5px 'Open Sans',Arial,sans-serif;fill:#fff;paint-order:stroke;stroke:rgba(4,7,11,.9);stroke-width:3.2px}
.wmm-key{display:flex;flex-wrap:wrap;gap:8px 20px;padding:12px 2px 4px;font-size:13.5px;line-height:1.35;color:#d5dce3}
.wmm-key span{display:flex;align-items:center;gap:8px;color:#d5dce3!important;font-size:13.5px!important;line-height:1.35!important;font-family:inherit}
.wmm-key i{flex:none;display:inline-block}.wmm-key i.sq{width:11px;height:11px}.wmm-key i.ln{width:24px;height:3px}
@media (max-width:639px){.wmm-key{gap:6px 14px}.wmm-key span{font-size:12.5px!important}}
.wmm-f{position:absolute;z-index:5;right:12px;bottom:12px;top:auto;width:min(360px,calc(100% - 80px));max-height:calc(100% - 76px);overflow:auto;overscroll-behavior:contain;background:#11161d;border-top:4px solid #b90000;box-shadow:0 10px 30px rgba(0,0,0,.55);animation:wmm-in .22s ease}
.wmm-f[hidden]{display:none}
.wmm.estreito .wmm-f{left:8px;right:8px;top:auto;bottom:8px;width:auto;max-height:58%}
@keyframes wmm-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.wmm-f img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#1a222c}
.wmm.estreito .wmm-f img,.wmm.estreito .wmm-f .cap{display:none}.wmm.estreito .wmm-f .cp{padding:12px 14px 10px;gap:6px}.wmm.estreito .wmm-f h3{font-size:19px;padding-right:34px}.wmm.estreito .wmm-f p{font-size:14.5px;line-height:1.5}
.wmm-f .cap{font-size:11px;color:#8e9aa6;padding:5px 16px 0;line-height:1.35}
.wmm-f .cap a{color:#8e9aa6}
.wmm-f .cp{padding:12px 16px 14px;display:flex;flex-direction:column;gap:8px}
/* v33 (Alberto, 27/11): categoria em destaque na ficha, sem moldura de botão, com o ícone da camada no mapa em tamanho bem visível */
.wmm-f .kk{font-size:13px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:#fff;display:flex;align-items:center;gap:10px}
.wmm-f .kk img{height:28px;width:auto;display:block;flex:none}
.wmm-f h3{margin:0;font-size:21px;line-height:1.15;color:#fff;font-weight:700}.wmm-lat .wmm-f h3{padding-right:46px}
.wmm-f .mt{font-size:14px;color:#aeb8c2;margin:-2px 0 0}
.wmm-f p{margin:0;font-size:15px;line-height:1.55;color:#dfe5ea}
.wmm-f .wmm-al{border:1px solid #ff8f86;border-left-width:5px;border-radius:5px;background:#2a1214;padding:12px 14px;margin:2px 0}
.wmm-f .wmm-al b{display:block;color:#fff!important;font-size:15px;line-height:1.3;margin:0 0 6px}.wmm-f .wmm-al p{margin:0!important;color:#fbe9e7!important;font-size:14.5px!important;line-height:1.5!important}
.wmm-f .wmm-al .fo{font-size:12.5px!important;color:#e3c9c6!important;margin-top:8px!important}.wmm-f .wmm-al a{color:#ffc9c3!important;text-decoration:underline}.wmm-f .wmm-al a:focus-visible{outline:2px solid #64aaff;outline-offset:2px}
.wmm-f .aq{font-size:12px;color:#fff;background:#b90000;align-self:flex-start;padding:3px 8px;letter-spacing:.04em}
.wmm-f .ac{display:flex;justify-content:center;margin-top:4px}
.wmm-f .ac a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;background:#b90000;color:#fff;text-decoration:none;font-size:15px;font-weight:600}
.wmm-f .ac a:hover{background:#d10000}
.wmm-f{display:flex;flex-direction:column}.wmm-f>*{flex-shrink:0}.wmm-f .cp{flex:1 0 auto}
.wmm-f .nv{position:sticky;bottom:0;margin-top:auto;display:flex;align-items:center;justify-content:center;gap:8px;padding:10px 10px;background:#0d1117;border-top:1px solid #222a34}
.wmm-f .nv button{all:unset;box-sizing:border-box;cursor:pointer;min-height:44px;padding:0 11px;border:1px solid #39434f;color:#fff;font-size:14px;display:flex;align-items:center;gap:6px}
.wmm-f .nv button:hover{background:#1d2631}.wmm-f .nv button.zm{width:44px;height:44px;padding:0;justify-content:center;background:#b90000;border-color:#b90000;border-radius:5px;margin-left:auto}.wmm-f .nv button.zm:hover{background:#d10000}.wmm-f .nv.so1{justify-content:flex-end}.wmm-f .nv:not(.so1) button.zm{margin-left:0}.wmm-f .nv button:focus-visible{outline:2px solid #64aaff}
.wmm.estreito .wmm-f .nv span b{display:none}.wmm-f .nv .tl{font-style:normal}@media (max-width:399px){.wmm-f .nv .tl{display:none}.wmm-f .nv button{min-width:52px;justify-content:center}}.wmm.estreito .wmm-f .nv{gap:6px;padding:8px}.wmm.estreito .wmm-f .nv button{padding:0 8px}
.wmm-f .nv span{flex:1 1 0;min-width:0;font-size:13px;color:#aeb8c2;white-space:nowrap;text-align:center;line-height:1.3}.wmm-f .nv span b{display:block;font-weight:600;color:#fff;font-size:12.5px;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.wmm-f .nv span b i{display:inline-block;width:12px;height:3px;margin:0 6px 3px 0;vertical-align:middle}
.wmm-f .x{all:unset;cursor:pointer;position:sticky;align-self:flex-end;margin:6px 6px -42px 0;top:6px;z-index:3;width:36px;height:36px;display:flex;align-items:center;justify-content:center;background:rgba(10,14,19,.75);color:#fff;font-size:22px}
.wmm-f .x:focus-visible{outline:2px solid #64aaff}
.wmm-alvo{width:0;height:0;pointer-events:none}
.wmm-alvo i{position:absolute;left:-26px;top:-26px;width:52px;height:52px;border-radius:50%;border:2px solid #fff;opacity:0;animation:wmm-radar 1.6s ease-out infinite}
.wmm-alvo i+i{animation-delay:.8s}
@keyframes wmm-radar{0%{transform:scale(.3);opacity:.95}100%{transform:scale(1.9);opacity:0}}
.wmm .maplibregl-popup-content{background:#11161d;color:#fff;border:1px solid #2a3340;border-radius:0;padding:7px 11px;font-size:13px;line-height:1.3;box-shadow:0 4px 14px rgba(0,0,0,.5)}
.wmm .maplibregl-popup-tip{display:none}
.wmm .maplibregl-popup-content small{display:block;color:#aeb8c2;font-size:11px}
.ds-fig-map.wmm-on>img,.dw-fig-map.wmm-on>img{display:none}
/* quadro liso (destinos-v83; em todos desde 26/12/2026): o desenho nunca aparece; no lugar, um quadro liso do tamanho do mapa e, se o mapa não abrir, a caixa .wmm-nao */
.wmm-espera>img,.wmm-espera>:not(.wmm) img,.wmm-falha>img,.wmm-falha>:not(.wmm) img,.wmm-falha>figcaption{display:none!important}
.wmm-espera:not(.wmm-on)::before{content:"";display:block;box-sizing:border-box;width:100%;aspect-ratio:3/2;max-height:82vh;min-height:300px;background:#0a1622;border:1px solid #1d2630}
@media (max-width:640px){.wmm-espera:not(.wmm-on)::before{aspect-ratio:4/5;max-height:78vh}}
.wmm-nao{box-sizing:border-box;padding:28px 24px;border:1px solid rgba(255,255,255,.18);border-radius:5px;background:#1a212b;text-align:center}
.wmm-nao p{margin:0 0 18px!important;font-size:17px;line-height:1.5;color:#e9ecef!important}
.wmm-nao a.wmm-ir{display:inline-flex;align-items:center;justify-content:center;min-height:44px;box-sizing:border-box;padding:8px 20px;border-radius:5px;background:#b90000!important;color:#fff!important;text-decoration:none!important;font-size:16px;font-weight:600;line-height:1.3}
.wmm-nao a.wmm-ir:hover{background:#d10000!important}.wmm-nao a.wmm-ir:focus-visible{outline:2px solid currentColor;outline-offset:3px;outline-color:#64aaff}
html[data-tema="claro"] .wmm-nao{background:#fff;border-color:#cfc8bc}html[data-tema="claro"] .wmm-nao p{color:#1a1d21!important}html[data-tema="claro"] .wmm-nao a.wmm-ir:focus-visible{outline-color:#1a1d21}
.dw-fig-map.wmm-on,.ds-fig-map.wmm-on{max-width:none!important;margin-left:auto;margin-right:auto}
.dw-fig-map .wmm-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.ds-fig-map .wmm-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
/* v68 (Alberto 13/12 15h02): ficha fixa à direita, altura toda, sem fechar; tela cheia no canto da ficha; no celular a ficha vai para baixo do mapa */
.wmm{--wf:clamp(280px,32%,380px)}
.wmm.wmm-lat .wmm-c{right:var(--wf)}
.wmm.wmm-lat .wmm-car{left:calc((100% - var(--wf))/2)}
.wmm.wmm-lat .wmm-vs{right:calc(var(--wf) + 12px)}
.wmm.wmm-lat .wmm-leg{max-width:calc(100% - var(--wf) - 30px)}
.wmm.wmm-lat .wmm-av{max-width:min(360px,calc(100% - var(--wf) - 90px))}
.wmm-fw{position:absolute;z-index:5;top:0;right:0;bottom:0;width:var(--wf);background:#11161d;border-top:4px solid #b90000;border-left:1px solid #1d2630;box-sizing:border-box}
.wmm-fw .wmm-f{position:absolute;inset:0;width:auto;max-height:none;box-shadow:none;border-top:0;animation:none}
.wmm-fw .wmm-f .x{display:none!important}
.wmm-fw .wmm-fs{position:absolute;right:8px;top:8px;z-index:6;background:rgba(10,14,19,.82)}
.wmm-fw .wmm-f .kk,.wmm-fw .wmm-f .fguia{padding-right:56px}
.wmm-fw.baixo{position:relative;top:auto;right:auto;bottom:auto;width:auto;border-left:0;border:1px solid #1d2630;border-top:4px solid #b90000;min-height:60px}
.wmm-fw.baixo .wmm-f{position:relative;inset:auto;overflow:visible}
.wmm-fw.baixo .wmm-f .nv{position:static}
.wmm-fw{container-type:inline-size}
.wmm-fw .wmm-f .nv span{overflow:hidden;text-overflow:ellipsis}
@container (max-width:350px){.wmm-fw .wmm-f .nv .tl{display:none}.wmm-fw .wmm-f .nv button{min-width:46px;justify-content:center}.wmm-fw .wmm-f .nv{gap:6px}}
.wmm-fw.baixo.sangra{border-left:0;border-right:0}
.wmm-cheia>.wmm-fw{flex:none;max-height:46vh;overflow:auto}
.wmm-cheia>.wmm-fw .wmm-f .nv{position:sticky}
@media (prefers-reduced-motion:reduce){.wmm-alvo i{animation:none;opacity:.8;transform:scale(1.2)}.wmm-alvo i+i{display:none}.wmm-f{animation:none}}
`;document.head.appendChild(st)})();

// ---------- ícones (mesmas formas do Mapa da aventura) ----------
const PR=2,E='#14181d';
const DIMS={D:[16,16],B:[15,15],G:[15,15],C:[20,18],T:[18,18],P:[19,19],L:[22,11],X:[19,19],K:[16,16],O:[19,19],V:[16,20],Z:[20,16],W:[19,18],Q:[16,22],H:[22,14],Y:[18,16]};
const POL={P:'50 0,61 35,98 35,68 57,79 91,50 70,21 91,32 57,2 35,39 35',X:'0 0,100 50,0 100',O:'25 3,75 3,100 50,75 97,25 97,0 50',Z:'30 0,70 0,100 100,0 100',W:'50 0,100 38,82 100,18 100,0 38',Q:'58 0,8 58,44 58,32 100,92 40,56 40,72 0',H:'0 30,100 30,80 100,20 100',T:'50 0,100 50,50 100,0 50'};
function tela(w,h){const c=document.createElement('canvas');c.width=Math.ceil(w*PR);c.height=Math.ceil(h*PR);const x=c.getContext('2d');x.scale(PR,PR);return [c,x]}
function poli(x,k,l,tp,w,h){x.beginPath();POL[k].split(',').forEach((s,i)=>{const [a,b]=s.trim().split(' ').map(Number),X=l+a/100*w,Y=tp+b/100*h;i?x.lineTo(X,Y):x.moveTo(X,Y)});x.closePath()}
function rret(x,l,tp,w,h,r){x.beginPath();if(x.roundRect) x.roundRect(l,tp,w,h,r);else x.rect(l,tp,w,h)}
function caixa(x,k,l,tp,w,h,ex){if(k==='B'){x.beginPath();x.arc(l+w/2,tp+h/2,w/2,0,7)}else if(k==='G') rret(x,l,tp,w,h,3+ex);else{x.beginPath();x.rect(l,tp,w,h)}}
function forma(k,x,o){const [w,h]=DIMS[k],cor=CAT[k][1];
  if(k==='Y'){const arco=(l,tp,ww,hh)=>{const r=ww/2;x.beginPath();x.moveTo(l,tp+hh);x.lineTo(l,tp+r);x.arc(l+r,tp+r,r,Math.PI,0);x.lineTo(l+ww,tp+hh);x.closePath()};x.fillStyle=E;arco(o,o,w,h);x.fill();x.fillStyle=cor;arco(o+2,o+2,w-4,h-3);x.fill();x.fillStyle=E;arco(o+w/2-3.5,o+h-8,7,8);x.fill()}
  else if(k==='D'){x.fillStyle='#fff';x.fillRect(o,o,w,h);x.fillStyle=cor;x.fillRect(o+2,o+2,w-4,h-4)}
  else if(k==='B'){x.fillStyle='#fff';x.beginPath();x.arc(o+w/2,o+h/2,w/2,0,7);x.fill();x.fillStyle=cor;x.beginPath();x.arc(o+w/2,o+h/2,w/2-2,0,7);x.fill()}
  else if(k==='G'){x.fillStyle='#fff';rret(x,o,o,w,h,3);x.fill();const g=x.createLinearGradient(o+1.5,o+1.5,o+w-1.5,o+h-1.5);
    [[0,cor],[.36,cor],[.36,'#fff'],[.64,'#fff'],[.64,cor],[1,cor]].forEach(([a,c])=>g.addColorStop(a,c));x.fillStyle=g;rret(x,o+1.5,o+1.5,w-3,h-3,1.5);x.fill()}
  else if(k==='C'){x.fillStyle=cor;x.beginPath();x.moveTo(o,o+18);x.lineTo(o+10,o);x.lineTo(o+20,o+18);x.closePath();x.fill();x.fillStyle='#5c6a78';x.beginPath();x.moveTo(o+6,o+14);x.lineTo(o+10,o+7);x.lineTo(o+14,o+14);x.closePath();x.fill()}
  else if(k==='L'){x.fillStyle=E;rret(x,o,o,w,h,6);x.fill();x.fillStyle=cor;rret(x,o+2,o+2,w-4,h-4,4);x.fill()}
  else if(k==='K'){x.fillStyle=E;x.beginPath();x.arc(o+8,o+8,9.5,0,7);x.fill();x.fillStyle=cor;x.beginPath();x.arc(o+8,o+8,8,0,7);x.fill();x.fillStyle=E;x.beginPath();x.arc(o+8,o+8,4,0,7);x.fill()}
  else if(k==='V'){x.fillStyle=E;x.fillRect(o-1,o-1,5,22);x.fillStyle='#fff';x.fillRect(o,o,3,20);x.fillStyle=cor;poli(x,'X',o+3,o+1,13,11);x.fill()}
  else{const n={X:[3,4,3,2],Z:[3,3,2,3],H:[3,3,2,3]}[k]||[3,3,3,3];x.fillStyle=E;poli(x,k,o,o,w,h);x.fill();
    if(k==='Z'){const g=x.createLinearGradient(0,o+n[0],0,o+h-n[2]);[[0,'#ffd23f'],[.26,'#ffd23f'],[.26,cor],[1,cor]].forEach(([a,c])=>g.addColorStop(a,c));x.fillStyle=g}else x.fillStyle=cor;
    poli(x,k,o+n[3],o+n[0],w-n[1]-n[3],h-n[0]-n[2]);x.fill()}}
const ICOU={};function icoURL(k){if(ICOU[k]) return ICOU[k];const [w,h]=DIMS[k],e=1.6,p=3,c=document.createElement('canvas');c.width=Math.ceil((w+2*p)*e*2);c.height=Math.ceil((h+2*p)*e*2);const x=c.getContext('2d');x.scale(e*2,e*2);forma(k,x,p);return ICOU[k]=c.toDataURL()}
function icone(k,brilho,esc){const [w0,h0]=DIMS[k],pad=brilho?22:8,W=w0+2*pad,H=h0+2*pad;const [c,x]=tela(W,H),[s,sx]=tela(W,H);forma(k,sx,pad);
  if('DBG'.includes(k)){
    if(brilho){x.save();x.shadowColor='rgba(255,255,255,.55)';x.shadowBlur=14*PR;x.shadowOffsetX=1e4*PR;x.fillStyle='#000';caixa(x,k,pad-4-1e4,pad-4,w0+8,h0+8,4);x.fill();x.restore()}
    const ex=brilho?3:4;x.fillStyle=brilho?'#fff':{D:'rgba(185,0,0,.25)',B:'rgba(127,214,210,.22)',G:'rgba(255,122,69,.25)'}[k];caixa(x,k,pad-ex,pad-ex,w0+2*ex,h0+2*ex,ex);x.fill();x.drawImage(s,0,0,W,H)}
  else{const [m,mx]=tela(W,H);mx.shadowColor='#000';mx.shadowBlur=1.5*PR;mx.drawImage(s,0,0,W,H);
    x.shadowColor=brilho?'rgba(255,255,255,.95)':k==='C'?'rgba(238,242,246,.35)':k==='T'?'rgba(255,210,63,.35)':'rgba(255,255,255,.25)';x.shadowBlur=(brilho?8:4)*PR;x.drawImage(m,0,0,W,H)}
  return x.getImageData(0,0,c.width,c.height)}
function marcaCitado(tipo){const S=tipo==='cid'?14:14,[c,x]=tela(S,S),m=S/2;
  if(tipo==='cid'){x.fillStyle=E;x.beginPath();x.arc(m,m,5.5,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(m,m,4,0,7);x.fill()}
  else{x.fillStyle=E;x.fillRect(m-5.5,m-5.5,11,11);x.fillStyle='#fff';x.fillRect(m-4,m-4,8,8);x.fillStyle='#b90000';x.fillRect(m-2.2,m-2.2,4.4,4.4)}
  return x.getImageData(0,0,c.width,c.height)}
const ICO={
 mais:'<svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>',
 menos:'<svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg>',
 mundo:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.7 3.9 5.7 3.9 9s-1.3 6.3-3.9 9c-2.6-2.7-3.9-5.7-3.9-9S9.4 5.7 12 3z"/></svg>',
 aqui:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v4M12 17.5v4M2.5 12h4M17.5 12h4"/><circle cx="12" cy="12" r="7.2"/></svg>',
 cheia:'<svg viewBox="0 0 24 24"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg>',
 sair:'<svg viewBox="0 0 24 24"><path d="M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5"/></svg>',
 ant:'<svg viewBox="0 0 24 24" width="16" height="16" style="fill:none;stroke:#fff;stroke-width:2"><path d="M15 5l-7 7 7 7"/></svg>',
 prox:'<svg viewBox="0 0 24 24" width="16" height="16" style="fill:none;stroke:#fff;stroke-width:2"><path d="M9 5l7 7-7 7"/></svg>'
};

// ---------- geometria ----------
const mercY=l=>0.5-Math.log(Math.tan(Math.PI/4+Math.max(-85.05,Math.min(85.05,l))*Math.PI/360))/(2*Math.PI);
const yLat=y=>360/Math.PI*Math.atan(Math.exp((0.5-y)*2*Math.PI))-90;
// curva suave (Catmull-Rom centrípeta) para os traçados citados: rotas sempre vetoriais e limpas (regra de 26/11)
// v8: suavização no plano polar (azimutal), para rotas que passam pelo polo não darem voltas
function suaveP(pts,n){const sg=pts.reduce((a,p)=>a+p[1],0)<0?-1:1,R=Math.PI/180;
  const ida=pts.map(p=>{const r=90-sg*p[1],a=p[0]*R;return [r*Math.cos(a),r*Math.sin(a)]});
  return suave(ida,n).map(([x,y])=>{const r=Math.hypot(x,y);return [r<1e-6?0:Math.atan2(y,x)/R,sg*(90-r)]}).map((p,i,a)=>{if(i&&Math.abs(p[0]-a[i-1][0])>180){p[0]+=p[0]<a[i-1][0]?360:-360}return p})}
// v25 (REGRA 27/11 do Alberto): nenhuma rota com quinas, em todos os mapas. Mesmo método do mapa principal (suavizar.py):
// reamostra a passo uniforme (km), média gaussiana dos vetores 3D na esfera, pontas fixas, meia-volta (porto e volta) vira ponto fixo.
function suaveG(pts,alvos){if(!pts||pts.length<3) return pts;const R=Math.PI/180;
  // v26: igual ao suavizar.py do mapa principal (v58): reflexão nas pontas, meia-volta em 3 escalas, linha puxada até as paradas (alvos)
  const km=(a,b)=>{const p1=a[1]*R,p2=b[1]*R,dl=(b[0]-a[0])*R,dp=p2-p1,h=Math.sin(dp/2)**2+Math.cos(p1)*Math.cos(p2)*Math.sin(dl/2)**2;return 12742*Math.asin(Math.min(1,Math.sqrt(h)))};
  const vv=p=>{const lo=p[0]*R,la=p[1]*R;return [Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la)]};
  const ll=(v,ref)=>{const n=Math.hypot(v[0],v[1],v[2])||1;let lo=Math.atan2(v[1]/n,v[0]/n)/R;const la=Math.asin(Math.max(-1,Math.min(1,v[2]/n)))/R;while(lo-ref>180)lo-=360;while(lo-ref<-180)lo+=360;return [lo,la]};
  const u=[];let pv=null;for(const q of pts){let x=q[0];if(pv!=null){while(x-pv>180)x-=360;while(x-pv<-180)x+=360}u.push([x,q[1]]);pv=x}
  const xs=u.map(p=>p[0]),ys=u.map(p=>p[1]),lm=(Math.max(...ys)+Math.min(...ys))/2;
  const diag=Math.hypot((Math.max(...xs)-Math.min(...xs))*111*Math.cos(lm*R),(Math.max(...ys)-Math.min(...ys))*111);
  const L=Math.max(15,Math.min(250,diag*0.02));
  const cs=[0];for(let i=1;i<u.length;i++) cs.push(cs[i-1]+km(u[i-1],u[i]));
  let s=L/8;if(cs[cs.length-1]/s>6000) s=cs[cs.length-1]/6000;
  const retornos=LL=>{const ids=[];for(let i=1;i<u.length-1;i++){let a=0,b=u.length-1;for(let j=i-1;j>=0;j--) if(cs[i]-cs[j]>=LL*0.7){a=j;break}for(let j=i+1;j<u.length;j++) if(cs[j]-cs[i]>=LL*0.7){b=j;break}
    if(a===i||b===i) continue;const c=Math.cos(u[i][1]*R),h1=Math.atan2(u[i][1]-u[a][1],(u[i][0]-u[a][0])*c),h2=Math.atan2(u[b][1]-u[i][1],(u[b][0]-u[i][0])*c);
    const t=Math.abs(((h2-h1+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI)/R;if(t>140&&(!ids.length||cs[i]-cs[ids[ids.length-1]]>LL)) ids.push(i)}return ids};
  const cortes=[...new Set([0,u.length-1].concat(retornos(L),retornos(L*0.4),retornos(L*0.15)))].sort((a,b)=>a-b);
  const ream=w=>{const o=[w[0].slice()];let resto=0;for(let k=1;k<w.length;k++){const a=w[k-1],b=w[k],d=km(a,b);if(!d) continue;let t=s-resto;while(t<d){const f=t/d;o.push([a[0]+f*(b[0]-a[0]),a[1]+f*(b[1]-a[1])]);t+=s}resto=d-(t-s)}
    if(km(o[o.length-1],w[w.length-1])>s*0.2) o.push(w[w.length-1].slice());else o[o.length-1]=w[w.length-1].slice();return o};
  const gauss=r=>{const n=r.length;if(n<3) return r;const ss=km(r[0],r[1])||1,sg=L/2,K=Math.ceil(2*sg/ss),V=r.map(vv),o=[r[0]];
    const P=j=>{if(j<0){const a=V[0],b=V[Math.min(-j,n-1)];return [2*a[0]-b[0],2*a[1]-b[1],2*a[2]-b[2]]}if(j>n-1){const a=V[n-1],b=V[Math.max(2*(n-1)-j,0)];return [2*a[0]-b[0],2*a[1]-b[1],2*a[2]-b[2]]}return V[j]};
    for(let i=1;i<n-1;i++){let x=0,y=0,z=0;for(let j=i-K;j<=i+K;j++){const w=Math.exp(-0.5*((j-i)*ss/sg)**2),q=P(j);x+=w*q[0];y+=w*q[1];z+=w*q[2]}o.push(ll([x,y,z],r[i][0]))}
    o.push(r[n-1]);return o};
  let out=[],cru=[];for(let k=1;k<cortes.length;k++){const rr=ream(u.slice(cortes[k-1],cortes[k]+1));cru=cru.concat(rr);const tr=gauss(rr);out=out.length?out.concat(tr.slice(1)):tr}
  // paradas: só os pontos que estão a menos de L km do traçado original
  const al=(alvos||[]).filter(t=>cru.some(q=>km(q,t)<L));
  if(al.length){const n=out.length,c2=[0];for(let i=1;i<n;i++) c2.push(c2[i-1]+km(out[i-1],out[i]));const sg=L*0.6;
    for(let it=0;it<3;it++) for(const t of al){const V=out.map(vv),T=vv(t);let j=0,bd=-2;for(let i=0;i<n;i++){const d=V[i][0]*T[0]+V[i][1]*T[1]+V[i][2]*T[2];if(d>bd){bd=d;j=i}}
      const D=[T[0]-V[j][0],T[1]-V[j][1],T[2]-V[j][2]];if(D[0]*D[0]+D[1]*D[1]+D[2]*D[2]<1e-12) continue;
      for(let i=0;i<n;i++){const d=Math.abs(c2[i]-c2[j]);if(d>3*sg) continue;let w=Math.exp(-0.5*(d/sg)**2);if((i===0||i===n-1)&&j!==0&&j!==n-1) w=0;if(!w) continue;out[i]=ll([V[i][0]+w*D[0],V[i][1]+w*D[1],V[i][2]+w*D[2]],out[i][0])}}}
  return out}
function suave(pts,n){if(pts.length<3) return pts;const o=[],P=[pts[0]].concat(pts,[pts[pts.length-1]]);
  for(let i=1;i<P.length-2;i++){const [p0,p1,p2,p3]=[P[i-1],P[i],P[i+1],P[i+2]];
    const d=(a,b)=>Math.pow(Math.hypot(b[0]-a[0],b[1]-a[1]),0.5)||1e-6,t1=d(p0,p1),t2=t1+d(p1,p2),t3=t2+d(p2,p3);
    for(let j=0;j<n;j++){const tt=t1+(t2-t1)*j/n,L=(a,b,ta,tb)=>[(tb-tt)/(tb-ta)*a[0]+(tt-ta)/(tb-ta)*b[0],(tb-tt)/(tb-ta)*a[1]+(tt-ta)/(tb-ta)*b[1]];
      const A1=L(p0,p1,0,t1),A2=L(p1,p2,t1,t2),A3=L(p2,p3,t2,t3),B1=L(A1,A2,0,t2),B2=L(A2,A3,t1,t3);o.push(L(B1,B2,t1,t2))}}
  o.push(pts[pts.length-1]);return o}

// ---------- ficha ----------
// v137: aviso da ficha (campo al), igual ao do Mapa da aventura
const TAL={pt:['Aviso de viagem','Fontes: ','Conferido em','pt-BR'],en:['Travel advisory','Sources: ','Checked on','en-US'],es:['Aviso de viaje','Fuentes: ','Consultado el','es-ES'],fr:['Avis aux voyageurs','Sources\u00a0: ','Vérifié le','fr-FR']}[L];
function avisoFicha(a,tit){if(!a||!a.t) return '';let q='';if(a.d) try{q=TAL[2]+' '+new Date(a.d+'T12:00:00').toLocaleDateString(TAL[3],{day:'numeric',month:'long',year:'numeric'})}catch(_){}
  const f=(a.f||[]).map(x=>'<a href="'+esc(x[1])+'" target="_blank" rel="noopener">'+esc(x[0])+'</a>').join(' · ');
  return '<div class="wmm-al" role="note"><b>⚠ '+(tit||TAL[0])+'</b><p>'+esc(a.t[L]||a.t.pt)+'</p>'+(f||q?'<p class="fo">'+(f?TAL[1]+f:'')+(f&&q?' · ':'')+q+'</p>':'')+'</div>'}
function textoFicha(k,d){
  const meta=[d.reg||d.cord,d.pais].filter(Boolean).join(', ')+(d.alt?' · '+Number(d.alt).toLocaleString(L==='en'?'en-US':L==='fr'?'fr-FR':'pt-BR')+(L==='fr'?'\u00a0m':' m'):'');
  let tx=d.vida||(d.info&&d.info[0]&&d.info[0][1])||(d.rg?'':d.fazer)||d.txt||d.hist||'';
  if(tx.length>230){const c=tx.slice(0,230);tx=c.slice(0,Math.max(c.lastIndexOf('. ')+1,c.lastIndexOf(' ')))+(c.lastIndexOf('. ')>120?'':'…')}
  const ext=[];if(d.d) ext.push(t('Dificuldade {n} de 5').replace('{n}',d.d));
  if((!d.al||d.al.lv)&&d.meses&&d.meses.length&&d.meses.length<12) ext.push(t('Melhores meses')+': '+d.meses.slice().sort((a,b)=>a-b).map(m=>MESES[m-1]).join(', '));
  return {meta,tx,ext:ext.join(' · ')}}

// v54: pinça do trackpad (Safari no iPad e no Mac). O WebKit manda gesturestart/gesturechange/gestureend, às vezes com alvo fora do mapa;
// guardamos a última posição do cursor e, se ela estiver sobre a caixa de um mapa da WAS, a pinça vai para esse mapa e a página não amplia.
let GG=null;
function gestoGlobal(){if(GG) return;GG={x:null,y:null,M:null};const d=document;
  const pos=e=>{GG.x=e.clientX;GG.y=e.clientY};d.addEventListener('pointermove',pos,{passive:true,capture:true});d.addEventListener('mousemove',pos,{passive:true,capture:true});
  const acha=(x,y)=>{if(x==null||y==null) return null;const el=d.elementFromPoint(x,y);const b=el&&el.closest&&el.closest('.wmm');return b?(window.__wmm||[]).find(m=>m.box===b&&m.gesto):null};
  d.addEventListener('gesturestart',e=>{const x=e.clientX||GG.x,y=e.clientY||GG.y;let M=acha(e.clientX||null,e.clientY||null)||acha(GG.x,GG.y);
    if(!M&&e.target&&e.target.closest){const b=e.target.closest('.wmm');M=b?(window.__wmm||[]).find(m=>m.box===b&&m.gesto):null}
    if(!M){GG.M=null;GG.on=0;return}e.preventDefault();GG.on=1;GG.M=M.gesto.ini(x,y)?M:null},{passive:false,capture:true});
  // com dedos na tela (nt>0) o MapLibre faz o zoom; aqui só impedimos o zoom da página
  d.addEventListener('gesturechange',e=>{if(!GG.on) return;e.preventDefault();if(GG.M) GG.M.gesto.muda(e.scale)},{passive:false,capture:true});
  d.addEventListener('gestureend',e=>{if(!GG.on) return;e.preventDefault();if(GG.M) GG.M.gesto.fim();GG.M=null;GG.on=0},{passive:false,capture:true});
}

// v56/v57: diagnóstico de gestos (só com ?wmmdiag na URL): painel fixo com os eventos que o navegador entrega e se a página bloqueou o zoom
if(/wmmdiag/.test(location.search)&&!window.__wmmDiag){window.__wmmDiag=1;const pn=document.createElement('pre');
  pn.style.cssText='position:fixed;left:8px;bottom:8px;z-index:2147483647;max-width:min(620px,94vw);max-height:50vh;overflow:auto;margin:0;background:rgba(0,0,0,.9);color:#9f9;font:12px/1.35 monospace;padding:8px;border:1px solid #3a3;white-space:pre-wrap;pointer-events:none';
  const L=[];const mv=document.querySelector('meta[name=viewport]');const cab='WAS diag v57 | '+navigator.userAgent.replace(/^.*?\) /,'').slice(0,60)+'\nviewport: '+(mv?mv.content:'(sem meta)')+' | toque:'+matchMedia('(pointer:coarse)').matches+'/'+matchMedia('(any-pointer:fine)').matches;
  const vv=window.visualViewport;let ult='';
  const zm=()=>{const M=(window.__wmm||[]).find(m=>m.map&&m.box&&m.box.isConnected);return M?M.map.getZoom().toFixed(2):'?'};
  const pinta=()=>{pn.textContent=cab+'\nzoom da PÁGINA: '+(vv?vv.scale.toFixed(2):'?')+' | zoom do MAPA: '+zm()+' | cursor: '+(GG&&GG.x!=null?Math.round(GG.x)+','+Math.round(GG.y):'?')+'\n'+L.join('\n')};
  const sobre=(x,y)=>{if(x==null) return 'sem posição';const el=document.elementFromPoint(x,y);return el&&el.closest&&el.closest('.wmm')?'MAPA':'fora'};
  const reg=e=>{const t=e.type;setTimeout(()=>{const x=e.clientX!=null?e.clientX:(e.touches&&e.touches[0]?e.touches[0].clientX:null),y=e.clientY!=null?e.clientY:(e.touches&&e.touches[0]?e.touches[0].clientY:null);
    const lin=t+(t==='wheel'?' ctrl='+e.ctrlKey+' meta='+e.metaKey+' dx='+Math.round(e.deltaX)+' dy='+Math.round(e.deltaY)+' modo='+e.deltaMode:'')+(e.scale!=null?' scale='+(+e.scale).toFixed(2):'')+(e.touches?' dedos='+e.touches.length:'')+(e.pointerType?' tipo='+e.pointerType:'')+' | '+(x!=null?Math.round(x)+','+Math.round(y)+' ':'')+sobre(x,y)+' | bloqueado='+e.defaultPrevented;
    if(lin===ult&&L.length){L[0]=L[0].replace(/ x(\d+)$/,(a,n)=>' x'+(+n+1));if(!/ x\d+$/.test(L[0])) L[0]+=' x2'}else{L.unshift(lin);ult=lin}L.length=Math.min(L.length,16);pinta()},0)};
  ['wheel','gesturestart','gesturechange','gestureend','touchstart','touchmove','touchend','pointerdown','pointerup'].forEach(k=>addEventListener(k,reg,{capture:true,passive:true}));
  if(vv){vv.addEventListener('resize',()=>{L.unshift('>> zoom da página mudou: '+vv.scale.toFixed(2));ult='';pinta()})}setInterval(pinta,500);
  const pr=()=>{document.body.appendChild(pn);pinta()};document.body?pr():addEventListener('DOMContentLoaded',pr)}

function MiniMapa(fig,cfg){
  const S={fig,cfg,pts:[],ordem:[],aberto:-1,alvo:null};
  const img=fig.querySelector('img');
  const box=document.createElement('div');box.className='wmm';box.setAttribute('role','region');
  box.setAttribute('aria-label',t('Mapa interativo: arraste para mover, use os botões ou Ctrl + roda para aproximar.'));
  if(img&&!fig.classList.contains('wmm-espera')){const pi=document.createElement('img');pi.className='wmm-poster';pi.src=img.currentSrc||img.src;pi.alt='';pi.setAttribute('aria-hidden','true');box.appendChild(pi)}
  const car=document.createElement('div');car.className='wmm-car';car.textContent=t('Carregando o mapa…');box.appendChild(car);
  const cont=document.createElement('div');cont.className='wmm-c';box.appendChild(cont);
  fig.insertBefore(box,fig.firstChild);
  // v52 (Alberto 28/11): em telas até 1440 px (celular, iPad, notebook) o mapa ocupa a largura toda da tela, de borda a borda; legenda e texto continuam na coluna
  const sangra=()=>{const vw=document.documentElement.clientWidth;
    if(fig.classList.contains('wmm-cheia')||vw>600){box.style.marginLeft='';box.style.width='';box.classList.remove('wmm-sangra');lado(box);return}
    const l=Math.round(fig.getBoundingClientRect().left);box.style.marginLeft=(-l)+'px';box.style.width=vw+'px';box.classList.add('wmm-sangra');lado(box)};
  sangra();addEventListener('resize',sangra);if(window.ResizeObserver) new ResizeObserver(sangra).observe(fig);
  const estreito=()=>box.classList.toggle('estreito',box.clientWidth<640);if(!box.__fw){const fw=document.createElement('div');fw.className='wmm-fw';box.__fw=fw}estreito();lado(box);
  // a descrição do mapa estático continua para leitores de tela
  const desc=lo(cfg.alt)||(img&&(img.getAttribute('data-mapa-alt')||img.alt));if(desc){const sr=document.createElement('span');sr.className='wmm-sr';sr.textContent=desc;fig.appendChild(sr)}
  fig.classList.add('wmm-on');
  // v41: o aviso antigo "Toque ou clique no mapa para ampliar" (que abria o SVG) não vale para o Mapa da WAS
  const tira=()=>fig.querySelectorAll('figcaption span').forEach(s=>{if(/ampliar/i.test(s.textContent)) s.remove()});tira();setTimeout(tira,1500);
  // botão "Ver no Mapa da aventura" leva direto ao lugar
  const sec=fig.closest('section')||fig.parentNode;
  return {S,fig,box,cont,car,sec,sangra};
}

function montar(M){
  const {S,box,cont,car,sec}=M,cfg=S.cfg,k=cfg.k;
  const temSul=(cfg.pts||[]).some(p=>p[1]<-58)||(cfg.c&&cfg.c[1]<-58)||k==='P';
  const LAT_N=84,LAT_S=temSul?-85:-60,FAIXA=mercY(LAT_S)-mercY(LAT_N);
  // v7 (Alberto, 27/11): afastando, o mapa vira globo; aproximando, volta a ser plano. Zoom mínimo = globo inteiro na janela
  const zMin=()=>{const w=cont.clientWidth||600,h=cont.clientHeight||400;return Math.max(0.2,Math.log2(0.9*Math.min(w,h)*Math.PI/512))};
  // v8: mapas polares (cfg.pol) ficam sempre em globo, porque o plano corta tudo além de 85° de latitude
  const proj=z0=>cfg.pol?{type:'vertical-perspective'}:({type:['interpolate',['linear'],['zoom'],z0+0.9,'vertical-perspective',z0+2.3,'mercator']});
  // v8: no globo do MapLibre o número do zoom muda com a latitude do centro (perto do polo o mesmo tamanho tem zoom menor)
  const zAt=lat=>M.plano?visZmin(M):Math.max(-2,zMin()+(cfg.pol?Math.log2(Math.max(Math.cos(Math.max(-85.05,Math.min(85.05,lat||0))*Math.PI/180),0.06)):0));M.zAt=zAt;
  const toque=matchMedia('(pointer:coarse)').matches&&!matchMedia('(pointer:fine)').matches;
  const mac=/Mac|iPhone|iPad/.test(navigator.platform||navigator.userAgent);
  const map=new maplibregl.Map({container:cont,
    style:{version:8,projection:proj(zMin()),sky:{'atmosphere-blend':['interpolate',['linear'],['zoom'],0,0.55,5,0.2,7,0]},glyphs:GHB+'fonts/{fontstack}/{range}.pbf',sources:{},layers:[{id:'fundo',type:'background',paint:{'background-color':'#0a1622'}}]},
    center:cfg.c?cfg.c.slice(0,2):[0,15],zoom:zAt(cfg.c?cfg.c[1]:15),minZoom:cfg.pol?Math.max(-2,zMin()-4.2):zMin(),maxZoom:cfg.mz||11,renderWorldCopies:true,canvasContextAttributes:{preserveDrawingBuffer:!!cfg.pol},
    cooperativeGestures:false,dragRotate:false,pitchWithRotate:false,touchPitch:false,clickTolerance:6,
    attributionControl:{compact:true,customAttribution:'NASA · Natural Earth · WAS'},
    locale:{'CooperativeGesturesHandler.WindowsHelpText':t('Use Ctrl + roda do mouse para aproximar o mapa'),'CooperativeGesturesHandler.MacHelpText':t('Use ⌘ + roda do mouse para aproximar o mapa'),'CooperativeGesturesHandler.MobileHelpText':t('Use dois dedos para mover o mapa')}
  });
  // 05/12 (Alberto): no celular e no tablet o mapa mexe com UM dedo; dois dedos = pinça (escala). Para rolar a página, tocar fora do mapa.
  M.map=map;M.coop=false;(window.__wmm=window.__wmm||[]).push(M);
  map.touchZoomRotate.disableRotation();map.scrollZoom.setWheelZoomRate(1/300);
  // 27/12/2026 (Alberto: o globo ficou pequeno e parado): até o fim da abertura, a roda e um dedo rolam a página, não mexem no mapa
  M.abre=1;map.scrollZoom.disable();map.dragPan.disable();
  let ur=0;box.addEventListener('wheel',()=>{ur=Date.now()},{passive:true,capture:true});
  M.fimAb=()=>{if(!M.abre) return;M.abre=0;try{map.dragPan.enable()}catch(e){}const lib=()=>{const f=Date.now()-ur;if(f<350){setTimeout(lib,360-f);return}try{map.scrollZoom.enable()}catch(e){}};lib()};
  // v20 (Alberto 27/11): pinça no trackpad do iPad chega como gesturestart/gesturechange do Safari (sem toques); o MapLibre não trata esses eventos
  // v53 (Alberto 28/11): com o cursor ou os dedos em QUALQUER parte do mapa (também sobre a ficha, a legenda e os botões) a pinça dá zoom só no mapa, nunca na página.
  //  - trackpad no Chrome/Edge/Firefox e Ctrl+roda: evento wheel com ctrlKey; - trackpad no Safari (Mac e iPad): gesture*; - dedos na tela fora do desenho do mapa: pinça própria.
  {let nt=0,g=null,tp=null,wt=0;const cv=map.getCanvasContainer();
   const pto=(x,y)=>{const r=cont.getBoundingClientRect();return [Math.max(0,Math.min(r.width,(x==null?r.left+r.width/2:x)-r.left)),Math.max(0,Math.min(r.height,(y==null?r.top+r.height/2:y)-r.top))]};
   const vai=(z,pt)=>{M.mexeu=1;z=Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),z));try{map.stop()}catch(e){}map.jumpTo({zoom:z,around:map.unproject(pt)})};
   const fim=()=>{clearTimeout(wt);wt=setTimeout(()=>map.fire('moveend'),180)};
   const dist=t=>Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY)||1;
   const meio=t=>pto((t[0].clientX+t[1].clientX)/2,(t[0].clientY+t[1].clientY)/2);
   const noDesenho=t=>[...t].every(x=>cv.contains(x.target));
   box.addEventListener('touchstart',e=>{nt=e.touches.length;
     if(nt>=2&&!noDesenho(e.touches)){e.preventDefault();tp={d:dist(e.touches),z:map.getZoom()}}else tp=null},{passive:false,capture:true});
   box.addEventListener('touchmove',e=>{if(!tp||e.touches.length<2) return;e.preventDefault();vai(tp.z+Math.log2(dist(e.touches)/tp.d),meio(e.touches))},{passive:false,capture:true});
   const solta=e=>{nt=e.touches?e.touches.length:0;if(nt<2&&tp){tp=null;fim()}};
   box.addEventListener('touchend',solta,{passive:true,capture:true});box.addEventListener('touchcancel',solta,{passive:true,capture:true});
   // v54 (Alberto 28/11: no trackpad do iPad a pinça ainda dava zoom na página): os gesture* do Safari são tratados no documento (gestoGlobal), pelo mapa que está sob o cursor
   M.gesto={ini:(x,y)=>{if(nt) return 0;g={z:map.getZoom(),pt:pto(x,y)};return 1},muda:sc=>{if(!g||nt) return;vai(g.z+Math.log2(sc||1),g.pt)},fim:()=>{if(g){g=null;fim()}},ativo:()=>!!g};gestoGlobal();
   box.addEventListener('wheel',e=>{if(!e.ctrlKey) return;e.preventDefault();e.stopPropagation();if(g) return;
     const dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?400:1);
     vai(map.getZoom()-Math.max(-1,Math.min(1,dy*(Math.abs(dy)<50?0.012:0.004))),pto(e.clientX,e.clientY));fim()},{passive:false,capture:true});}
  const ajusta=()=>{estreitoM();if(M.plano){const z=zAt(0);if(Math.abs(z-map.getMinZoom())>0.02) map.setMinZoom(z);return}if(cfg.pol){const z=zAt(map.getCenter().lat);if(Math.abs(z-map.getMinZoom())>0.02) map.setMinZoom(z);return}const z=zMin();if(Math.abs(z-map.getMinZoom())>0.02){map.setMinZoom(z);try{map.setProjection(proj(z))}catch(e){}}};
  if(cfg.pol) map.on('moveend',ajusta);
  const estreitoM=()=>{const a=box.classList.contains('wmm-lat');box.classList.toggle('estreito',box.clientWidth<640);lado(box);if(a!==box.classList.contains('wmm-lat')) setTimeout(()=>map.resize(),0)};
  if(window.ResizeObserver) new ResizeObserver(()=>{map.resize();ajusta()}).observe(box);
  map.once('idle',()=>box.querySelectorAll('.maplibregl-compact-show').forEach(e=>e.classList.remove('maplibregl-compact-show')));

  // base: satélite NASA com oceano, batimetria e relevo, como no Mapa da aventura
  const pronto=new Promise(r=>map.isStyleLoaded()?r():map.once('style.load',r));
  const precisa=['base','bat',CAMF[k][0]].concat(cfg.rot&&cfg.rot.length?['rot']:[]);
  Promise.all([pronto].concat(precisa.map(pega))).then(([_,base,bat,cam,rot])=>{
    const VZ={type:'FeatureCollection',features:[]};
    map.setPaintProperty('fundo','background-color',cfg.pol?'#d2d8dd':'#b9c0c7');
    const TOM={'raster-brightness-max':0.8,'raster-saturation':0.18,'raster-contrast':0.12,'raster-fade-duration':150,'raster-resampling':'linear'};
    map.addSource('gelo',{type:'geojson',data:{type:'FeatureCollection',features:base.ice.features.concat(base.shelves.features)}});
    map.addLayer({id:'gelo',type:'fill',source:'gelo',paint:{'fill-color':'#28323d'}});
    map.addSource('bmng',{type:'raster',tileSize:256,maxzoom:8,tiles:['https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/BlueMarble_NextGeneration/default/GoogleMapsCompatible_Level8/{z}/{y}/{x}.jpeg']});
    map.addLayer({id:'bmng',type:'raster',source:'bmng',paint:TOM});
    // v50 (Alberto 28/11): imagem aproximada Sentinel-2 cloudless 2016 (EOX, CC BY 4.0) no lugar do Landsat WELD, que tinha faixas escuras serrilhadas
    map.addSource('weld',{type:'raster',tileSize:256,minzoom:6,maxzoom:14,bounds:[-180,-85,180,85],tiles:['https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'],attribution:'Sentinel-2 cloudless 2016 © EOX (CC BY 4.0)'});
    map.addLayer({id:'weld',type:'raster',source:'weld',minzoom:6.5,paint:Object.assign({},TOM,{'raster-brightness-max':0.95,'raster-opacity':['interpolate',['linear'],['zoom'],6.5,0,7.5,1]})});
    const OPM=['interpolate',['linear'],['zoom'],5,1,7,0.25];
    map.addSource('oceano',{type:'geojson',data:base.ocean});
    map.addLayer({id:'oceano',type:'fill',source:'oceano',paint:{'fill-color':'#2d6283','fill-opacity':OPM,'fill-antialias':false}});
    map.addSource('bati',{type:'geojson',data:bat,tolerance:0.6});
    map.addLayer({id:'bati',type:'fill',source:'bati',paint:{'fill-antialias':false,'fill-opacity':OPM,'fill-color':['step',['get','d'],'#2d6283',200,'#225373',1000,'#1c4866',2000,'#183f5b',3000,'#143651',4000,'#112f48',5000,'#0e283f',6000,'#0c2237',7000,'#0a1d2f']}});
    try{map.setLight({anchor:'viewport',position:[1.15,210,0],intensity:0.5})}catch(e){}
    const Y=85.0511;
    // v22 (Alberto 27/11 11h59): no globo, uma imagem de 180° (image source) é esticada como um quadrilátero só e sai deslocada
    // (o relevo do norte do Alasca aparecia sobre o mar). Agora as duas imagens viram ladrilhos 256 px (protocolo wasrel://), que o globo curva certo.
    relevoProto();map.addSource('relevo',{type:'raster',tiles:['wasrel://{z}/{x}/{y}'],tileSize:256,minzoom:0,maxzoom:4,bounds:[-180,-Y,180,Y]});
    map.addLayer({id:'relevo',type:'raster',source:'relevo',paint:{'raster-opacity':['interpolate',['linear'],['zoom'],4.5,1,7,0],'raster-fade-duration':0,'raster-resampling':'linear'}});
    const cal=[];(cfg.pol?[[-84.75,.5],[-84.95,1]]:[[-82.8,.25],[-83.8,.5],[-84.5,.8],[-84.95,1]]).forEach(([a,o])=>{for(let l=-180;l<180;l+=30)cal.push({type:'Feature',properties:{o},geometry:{type:'Polygon',coordinates:[[[l,a],[l+30,a],[l+30,-85.06],[l,-85.06],[l,a]]]}})});
    map.addSource('calota',{type:'geojson',data:{type:'FeatureCollection',features:cal}});
    if(!cfg.pol) map.addLayer({id:'calota',type:'fill',source:'calota',maxzoom:4,paint:{'fill-color':cfg.pol?'#d2d8dd':'#bcc1c7','fill-opacity':['get','o'],'fill-antialias':false}});
    map.addSource('lagos',{type:'geojson',data:base.lakes});map.addLayer({id:'lagos',type:'fill',source:'lagos',paint:{'fill-color':'#225373'}});
    map.addSource('rios',{type:'geojson',data:base.rivers});map.addLayer({id:'rios',type:'line',source:'rios',paint:{'line-color':'#2a5878','line-width':['interpolate',['linear'],['zoom'],1,0.4,6,1.2]}});
    map.addSource('costa',{type:'geojson',data:base.coast});map.addLayer({id:'costa',type:'line',source:'costa',paint:{'line-color':'#33404e','line-width':['interpolate',['linear'],['zoom'],1,0.5,6,1]}});
    map.addSource('fronteiras',{type:'geojson',data:base.borders});map.addLayer({id:'fronteiras',type:'line',source:'fronteiras',paint:{'line-color':'#3a4553','line-width':0.7,'line-dasharray':[3,2]}});

    // rotas do Mapa da aventura ligadas à página
    const corR={RM:'#5ec8ff',RT:'#ffcf6b',RA:'#ff8fb1',RH:'#e0a96d'},leg=[];
    const linhas=[];
    if(rot&&cfg.rot) rot.rotas.filter(r=>cfg.rot.includes(r.id)).forEach(r=>{linhas.push({type:'Feature',properties:{c:corR[r.c]||'#ffcf6b',n:r.n,d:r.c==='RA'?1:0},geometry:{type:'LineString',coordinates:r.pts}});leg.push([r.n,corR[r.c],1])});
    (cfg.lin||[]).forEach(l=>{const nm=lo(l.n);linhas.push({type:'Feature',id:linhas.length,properties:{c:l.c||'#ff5a4a',n:nm,d:l.t==='dash'?1:0,r:linhas.length},geometry:{type:'LineString',coordinates:l.cru?(cfg.pol?suaveP(l.p,8):suave(l.p,8)):suaveG(l.p,l.al||(cfg.pts||[]).map(q=>[q[0],q[1]]))}});if(nm&&!l.nl) leg.push([lo(l.lg)||nm,l.c||'#ff5a4a',1])});
    // nos mapas polares, o trecho além de 85° S/N sai da camada (o MapLibre o achataria na borda) e vai para a capa SVG
    const corta=f=>{if(!cfg.pol) return f;const out=[];let cur=[];f.geometry.coordinates.forEach(p=>{if(Math.abs(p[1])>84.95){if(cur.length>1) out.push(cur);cur=[]}else cur.push(p)});if(cur.length>1) out.push(cur);return {type:'Feature',properties:f.properties,geometry:{type:'MultiLineString',coordinates:out}}};
    // v10 (27/11, Huni Kuin): rios finos (cfg.rio), áreas (cfg.ar) e rótulos de texto (cfg.tx), para não perder nada dos mapas antigos
    if(cfg.rio&&cfg.rio.length){map.addSource('rio',{type:'geojson',data:{type:'FeatureCollection',features:cfg.rio.map(r=>({type:'Feature',properties:{n:lo(r.n)||'',w:r.w||1,c:r.c||'#4f8fbf',o:r.o||.95,mz:r.mz||0,xz:r.xz||24},geometry:{type:'LineString',coordinates:r.p}}))}});
      map.addLayer({id:'rio',type:'line',source:'rio',filter:['all',['>=',['zoom'],['get','mz']],['<',['zoom'],['get','xz']]],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-opacity':['get','o'],'line-width':['interpolate',['linear'],['zoom'],4,['*',1.1,['get','w']],8,['*',1.8,['get','w']],12,['*',3.6,['get','w']]]}})}
    if(cfg.ar&&cfg.ar.length){map.addSource('ar',{type:'geojson',data:{type:'FeatureCollection',features:cfg.ar.map(a=>({type:'Feature',properties:{n:lo(a.n)||'',c:a.c||'#d9b44a'},geometry:{type:'Polygon',coordinates:[a.p]}}))}});
      map.addLayer({id:'ar',type:'fill',source:'ar',maxzoom:cfg.arz||24,paint:{'fill-color':['get','c'],'fill-opacity':.22}});
      map.addLayer({id:'ar-l',type:'line',source:'ar',maxzoom:cfg.arz||24,paint:{'line-color':['get','c'],'line-opacity':.85,'line-width':1.5}})}
    if(cfg.tx&&cfg.tx.length){const TS={pais:['#c9d1d9',14,.25],reg:['#c9d1d9',12.5,.12],rio:['#8fc6ea',12,0],nota:['#aeb8c2',12,0],area:['#e3c463',12.5,0]};
      map.addSource('tx',{type:'geojson',data:{type:'FeatureCollection',features:cfg.tx.map(x=>{const st=TS[x[3]]||TS.reg;let tt=lo(x[2]);if(x[3]==='pais') tt=tt.toUpperCase();return {type:'Feature',properties:{t:tt,c:st[0],s:st[1],l:st[2],mz:x[4]||0,xz:x[5]||24},geometry:{type:'Point',coordinates:[x[0],x[1]]}}})}});
      map.addLayer({id:'tx',type:'symbol',source:'tx',filter:['all',['>=',['zoom'],['get','mz']],['<',['zoom'],['get','xz']]],layout:{'text-field':['get','t'],'text-font':['Open Sans Semibold'],'text-size':['get','s'],'text-letter-spacing':['get','l'],'text-max-width':14,'text-optional':true},paint:{'text-color':['get','c'],'text-halo-color':'rgba(4,7,11,.9)','text-halo-width':1.5}})}
    if(linhas.length){map.addSource('lin',{type:'geojson',data:{type:'FeatureCollection',features:linhas.map(corta)}});
      map.addLayer({id:'lin-s',type:'line',source:'lin',layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#05080c','line-opacity':.55,'line-width':['interpolate',['linear'],['zoom'],1,3.6,5,4.6,9,6.5]}});
      map.addLayer({id:'lin',type:'line',source:'lin',filter:['==',['get','d'],0],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':['get','c'],'line-width':['interpolate',['linear'],['zoom'],1,2,5,2.6,9,3.8]}});
      map.addLayer({id:'lin-d',type:'line',source:'lin',filter:['==',['get','d'],1],layout:{'line-cap':'butt','line-join':'round'},paint:{'line-color':['get','c'],'line-dasharray':[2.2,1.6],'line-width':['interpolate',['linear'],['zoom'],1,2,5,2.6,9,3.5]}});
      // v15 (Alberto 27/11 10h18): rota clicável, com destaque da rota aberta e área de toque larga
      map.addLayer({id:'lin-sel',type:'line',source:'lin',filter:['==',['get','r'],-1],layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#ffffff','line-opacity':.35,'line-width':['interpolate',['linear'],['zoom'],1,7,5,9,9,12]}},'lin-s');
      map.addLayer({id:'lin-hit',type:'line',source:'lin',layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#000','line-opacity':0.001,'line-width':16}});
      map.addLayer({id:'lin-n',type:'symbol',source:'lin',minzoom:(cfg.globo||cfg.pl)?3.2:5,layout:{'symbol-placement':'line','text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'symbol-spacing':420,'text-max-angle':12,'text-keep-upright':true,'text-padding':4},paint:{'text-color':['get','c'],'text-halo-color':'rgba(4,7,11,.9)','text-halo-width':1.6}})}

    // pontos da camada do assunto
    const bloco=CAMF[k][1]?cam[CAMF[k][1]]:cam,lista=((bloco&&bloco.pontos)||(Array.isArray(bloco)?bloco:[])).filter(p=>k!=='Q'||!(p.g||[]).includes('esp')); // v49: as cavernas saíram de Atividades (camada Y)
    const gs=cfg.g&&cfg.g.length?new Set(cfg.g):null;
    const alvoN=cfg.p?slug(cfg.p):null;
    // mapa polar mostra só a camada do próprio hemisfério (cfg.hem 'N'|'S'|'*' força outra escolha): nada de Svalbard no mapa da Antártica
    const hem=cfg.hem||((cfg.pol||k==='P')&&cfg.globo?(cfg.globo[1]<0?'S':'N'):'*');
    // REGRA 27/11 10h13 (Alberto): no mapa de um explorador/aventureiro só entra o que tem ligação com ele. A camada genérica do assunto
    // fica de fora; aparecem só os lugares citados (cfg.pts) e as rotas, cada um com ficha que explica a ligação. cfg.so=0 força a camada.
    const SO=cfg.so!=null?!!cfg.so:/^\/(?:(?:en|es|fr)\/)?(explorers|aventureiros-e-exploradores)\//.test(location.pathname);S.so=SO;
    if(!SO) lista.forEach(d=>{if(d.x==null||d.y==null) return;if(hem!=='*'&&(hem==='S'?d.y>=0:d.y<0)) return;const eu=alvoN&&(slug(d.npt||d.n)===alvoN||slug(d.n)===alvoN);
      if(gs&&!eu&&!(d.g||[]).some(g=>gs.has(g))) return;S.pts.push({d,xy:[d.x,d.y],eu})});
    if(!S.pts.some(p=>p.eu)&&cfg.c){S.pts.push({d:{n:cfg.c[2]||'',x:cfg.c[0],y:cfg.c[1]},xy:cfg.c.slice(0,2),eu:true,sem:true})}
    S.pts.forEach((p,i)=>p.i=i);
    // REGRA 27/11 (Alberto): Anterior/Próximo nunca intercalam hemisférios nem expedições. Ver gruposP/gruposC.
    S.gP=gruposP(S,cfg,k);S.ordem=[].concat(...S.gP.map(g=>g.ids));
    S.alvo=S.pts.find(p=>p.eu)||null;
    map.addImage('mk',icone(k,false),{pixelRatio:PR});map.addImage('mk-g',icone(k,true),{pixelRatio:PR});
    map.addImage('ct-cid',marcaCitado('cid'),{pixelRatio:PR});map.addImage('ct-poi',marcaCitado('poi'),{pixelRatio:PR});
    const fcP={type:'FeatureCollection',features:S.pts.filter(p=>!cfg.pol||Math.abs(p.xy[1])<84.95).map(p=>({type:'Feature',id:p.i,properties:{n:p.d.n,eu:p.eu?1:0,o:p.eu?1e4:p.i},geometry:{type:'Point',coordinates:p.xy}}))};
    map.addSource('mk',{type:'geojson',data:fcP});
    map.addLayer({id:'mk',type:'symbol',source:'mk',layout:{'icon-image':['case',['==',['get','eu'],1],'mk-g','mk'],'icon-allow-overlap':true,'icon-ignore-placement':true,'symbol-sort-key':['get','o']}});
    map.addLayer({id:'mk-sel',type:'symbol',source:'mk',filter:['==',['id'],-1],layout:{'icon-image':'mk-g','icon-allow-overlap':true,'icon-ignore-placement':true}});
    map.addLayer({id:'mk-n',type:'symbol',source:'mk',minzoom:(cfg.globo||cfg.pl)?0:3.4,layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12.5,'text-anchor':'left','text-offset':[1.1,0],'text-optional':true,'symbol-sort-key':['-',0,['get','o']]},paint:{'text-color':'#fff','text-halo-color':'rgba(4,7,11,.9)','text-halo-width':1.6}});
    // nome do lugar da página sempre visível
    map.addLayer({id:'mk-eu',type:'symbol',source:'mk',filter:['==',['get','eu'],1],layout:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':14,'text-anchor':'left','text-offset':[1.2,0],'text-allow-overlap':true},paint:{'text-color':'#fff','text-halo-color':'rgba(4,7,11,.95)','text-halo-width':2}});

    // tudo o que a página cita
    S.cit=(cfg.pts||[]).map((q,i)=>({i,xy:[nx(q[0]),q[1]],n:lo(q[2]),t:q[3]||'poi',d:lo(q[4]),x:lo(q[5]),z:q[7],sk:q[8]}));
    S.gC=gruposC(S,cfg);S.ordC=S.cit.map(p=>p.i);
    // REGRA 05/12 (Alberto, ilha Wrangel): ponto citado que repete o lugar da página (mesmo nome, a menos de 0,05°) não é desenhado: um nome sobre o outro.
    const euP=S.alvo,euN=euP?[euP.d.n,euP.d.npt,cfg.c&&cfg.c[2]].filter(Boolean).map(v=>slug(typeof v==='string'?v:lo(v))):[];
    const dup=q=>euP&&Math.abs(q.xy[0]-euP.xy[0])<0.05&&Math.abs(q.xy[1]-euP.xy[1])<0.05&&(()=>{const a=slug(q.n||'');return a&&euN.some(b=>b&&(a===b||a.includes(b)||b.includes(a)))})();
    const cit=S.cit.filter(q=>(!cfg.pol||Math.abs(q.xy[1])<84.95)&&!dup(q)).map(q=>({type:'Feature',id:q.i,properties:{n:q.n,t:q.t,x:(q.sk!=null?q.sk:q.xy[0])},geometry:{type:'Point',coordinates:q.xy}}));
    if(cit.length){map.addSource('ct',{type:'geojson',data:{type:'FeatureCollection',features:cit}});
      map.addLayer({id:'ct',type:'symbol',source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:3,layout:{'icon-image':['concat','ct-',['get','t']],'icon-allow-overlap':true,'icon-ignore-placement':true}});
      map.addLayer({id:'ct-sel',type:'circle',source:'ct',filter:['==',['id'],-1],paint:{'circle-radius':11,'circle-color':'rgba(255,255,255,.18)','circle-stroke-color':'#fff','circle-stroke-width':2}},'ct');
      map.addLayer({id:'ct-n',type:'symbol',source:'ct',minzoom:(cfg.globo||cfg.pl||cfg.nm)?0:4.5,layout:cfg.mg?{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'text-variable-anchor':['left','top','bottom','right'],'symbol-sort-key':['get','x'],'text-radial-offset':0.9,'text-justify':'auto','text-optional':true}:{'text-field':['get','n'],'text-font':['Open Sans Semibold'],'text-size':12,'text-anchor':'left','text-offset':[0.9,0],'text-optional':true},paint:{'text-color':'#e9eef3','text-halo-color':'rgba(4,7,11,.9)','text-halo-width':1.5}})}
    // nome do lugar da página por cima e colocado primeiro: rótulo citado vizinho cede o lugar em vez de sobrepor
    if(map.getLayer('mk-eu')) map.moveLayer('mk-eu');

    // legenda discreta
    const lg=document.createElement('div');lg.className='wmm-leg';lg.setAttribute('aria-hidden','true');
    lg.innerHTML=(S.so?'':'<span><i style="background:'+CAT[k][1]+'"></i>'+esc(t(CAT[k][0]))+'</span>')+(cit.length?'<span class="ct"><i style="background:#fff;outline:2px solid #14181d"></i>'+esc(lo(cfg.kt)||t('Citado nesta página'))+'</span>':'')+
      '';
    box.appendChild(lg);
    // v8 (Alberto, 27/11): legenda completa embaixo do mapa: camada, lugares citados, cada rota com o nome inteiro e itens extras (cfg.kx)
    const kk=document.createElement('div');kk.className='wmm-key';
    let kx=cfg.kl&&!S.so?1:0;let kh=S.so?'':'<span><i class="sq" style="background:'+CAT[k][1]+'"></i>'+esc(t(CAT[k][0]))+(cfg.kl?' ('+esc(lo(cfg.kl))+')':'')+'</span>';
    if(cit.length) kh+='<span><i class="sq" style="background:#fff;outline:2px solid #14181d"></i>'+esc(lo(cfg.kt)||t('Citado nesta página'))+'</span>';
    const lvis={};(cfg.lin||[]).forEach(l=>{const nm=lo(l.n);if(!nm) return;const c=l.c||'#ff5a4a';const lk=nm+'|'+c.toLowerCase();if(lvis[lk]) return;lvis[lk]=1;kx++;kh+='<span><i class="ln" style="'+(l.t==='dash'?'background:repeating-linear-gradient(90deg,'+c+' 0 6px,transparent 6px 10px)':'background:'+c)+'"></i>'+esc(nm)+'</span>'});
    if(rot&&cfg.rot) rot.rotas.filter(r=>cfg.rot.includes(r.id)).forEach(r=>{kx++;kh+='<span><i class="ln" style="background:'+(corR[r.c]||'#ffcf6b')+'"></i>'+esc(r.n)+'</span>'});
    (cfg.ar||[]).filter(a=>a.lg).forEach(a=>{kx++;kh+='<span><i class="sq" style="background:'+(a.c||'#d9b44a')+'55;outline:1.5px solid '+(a.c||'#d9b44a')+';width:20px;border-radius:6px"></i>'+esc(lo(a.lg))+'</span>'});
    (cfg.kx||[]).forEach(x=>{kx++;kh+='<span><i class="'+(x[0]==='ln'?'ln':'sq')+'" style="background:'+x[1]+'"></i>'+esc(lo(x[2]))+'</span>'});
    // v47 (Alberto, 27/11): legenda nunca repetida. Se a de baixo só repete a do canto (sem rotas, áreas ou itens extras), ela não entra.
    // v51: quando a legenda de baixo entra, a do canto sai (ela repetiria camada e citados); a de baixo também aparece na tela cheia
    if(kx){kk.innerHTML=kh;const fc=M.fig.querySelector('figcaption');M.fig.insertBefore(kk,fc&&fc.parentNode===M.fig?fc:null);lg.remove()}

    M.linhas=linhas;if(cfg.pol) capaPolar(M);
    botoes(M);eventos(M);projecao(M);visao(M);
    // vistas nomeadas (cfg.vs: [{n,bb}]): juntam num só mapa o que antes eram mapas separados (região e detalhe)
    if(cfg.vs&&cfg.vs.length){box.classList.add('tem-vs');const v=document.createElement('div');v.className='wmm-pj wmm-vs';
      v.innerHTML=cfg.vs.map((x,i)=>'<button type="button" data-i="'+i+'">'+esc(lo(x.n))+'</button>').join('');
      v.addEventListener('click',e=>{const b=e.target.closest('button');if(!b) return;e.stopPropagation();M.mexeu=1;const x=cfg.vs[+b.dataset.i];
        v.querySelectorAll('button').forEach(q=>q.classList.toggle('on',q===b));if(x.c){map.flyTo({center:x.c.slice(0,2),zoom:x.z!=null?x.z:map.getZoom(),duration:1600,essential:true})}else map.fitBounds([[x.bb[0],x.bb[2]],[x.bb[1],x.bb[3]]],{padding:30,duration:1600,essential:true,maxZoom:cfg.mz||11});if(x.r!=null){try{abreR(M,x.r,false)}catch(_){}}});
      box.appendChild(v)}
    box.classList.add('pronto');
    // abre no mundo inteiro, com o radar no lugar, e aproxima até a vista local
    const loc=vistaLocal(M);M.local=loc;
    if(S.alvo||cfg.c||(!cfg.globo&&!cfg.pl&&cfg.k!=='V')) radar(M,S.alvo?S.alvo.xy:(cfg.c||loc.center));// v123: sem radar no meio do retângulo (perfis e Plano)
    const reduz=matchMedia('(prefers-reduced-motion:reduce)').matches;
    const centro=S.alvo?S.alvo.xy:cfg.c?cfg.c.slice(0,2):null;
    if(centro) map.jumpTo({center:centro,zoom:zAt(centro[1])});
    // v22 (Alberto 27/11 11h57): mapas de lugares e destinos já abrem com o lugar da página selecionado e a ficha aberta (cfg.sel: índice em cfg.pts; -1 desliga)
    // 05/12 (Alberto): no celular (até 767 px) a ficha não abre sozinha; abre ao tocar no ponto
    const autoSel=()=>{if(M.mexeu||S.so||cfg.sel===-1||(M.f&&!M.f.hidden)) return;const sg=slug(decodeURIComponent(location.pathname.split('/').filter(Boolean).pop()||''));let j=cfg.sel!=null?cfg.sel:S.cit.findIndex(c=>slug(c.n)===sg||(cfg.c&&cfg.c[2]&&slug(c.n)===slug(lo(cfg.c[2])||'')));
      if(j>=0&&S.cit[j]) abreC(M,j,false);else if(S.alvo&&S.alvo.i!=null){if(S.alvo.sem&&!S.alvo.d.txt){const md=document.querySelector('meta[name="description"]');S.alvo.d.txt=md?md.content:''}abre(M,S.alvo.i,false)}};
    const garante=()=>{if(M.f&&!M.f.hidden) return;try{if(S.cit&&S.cit.length) abreC(M,0,false);else if(S.pts&&S.pts.length) abre(M,S.alvo&&S.alvo.i!=null?S.alvo.i:0,false)}catch(e){}};
    setTimeout(()=>M.fimAb&&M.fimAb(),12000);
    let nv=0;const alvoZ=()=>Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),loc.zoom));
    const fecha=()=>setTimeout(()=>{autoSel();garante();if(M.fimAb) M.fimAb()},150);
    const voa=ms=>{map.once('moveend',chega);map.flyTo(Object.assign({},loc,{duration:ms,essential:true,curve:1.3}))};
    const chega=()=>{if(M.mexeu||Math.abs(map.getZoom()-alvoZ())<0.12||nv>=3){fecha();return}nv++;setTimeout(()=>{if(M.mexeu){fecha();return}if(nv<3) voa(1600);else{map.jumpTo(loc);fecha()}},120)};
    setTimeout(()=>{if(M.mexeu){garante();if(M.fimAb) M.fimAb();return}if(reduz){map.jumpTo(loc);autoSel();garante();if(M.fimAb) M.fimAb()}else voa(3200)},reduz?0:1300);
  }).catch(e=>{(window.__wmmErr=window.__wmmErr||[]).push(String(e&&e.stack||e));car.textContent='';box.classList.add('pronto');M.fig.classList.remove('wmm-on');box.remove();if(box.__fw) box.__fw.remove();const kk=M.fig.querySelector('.wmm-key');if(kk) kk.remove();falha(M.fig,cfg)});
}

// v8: o globo do MapLibre não desenha nada além de 85° de latitude. Nos mapas polares, o trecho final das rotas e os pontos
// perto do polo (Polo Sul, 88°23′ S etc.) são desenhados numa camada SVG por cima, reprojetada a cada quadro.
function capaPolar(M){const {map,S,box}=M,NS='http://www.w3.org/2000/svg',LIM=84.7,fora=y=>Math.abs(y)>=LIM;
  const sv=document.createElementNS(NS,'svg');sv.setAttribute('class','wmm-pol');map.getCanvasContainer().appendChild(sv);M.pol=sv;
  // calota: o MapLibre não pinta além de 85°; cobrimos o polo com a cor da imagem logo antes da borda, em anéis com transparência, para não aparecer o disco
  // v9c: a calota é um recorte da própria imagem de satélite da NASA (GIBS, projeção polar EPSG:3031/3413), esfumado na borda,
  // posicionado sobre o globo; assim o polo tem textura de gelo e não aparece disco liso nem os "raios" do MapLibre
  const gC=document.createElementNS(NS,'g');sv.appendChild(gC);const HM=700000,WI=1024,RT=6371000;
  const df=document.createElementNS(NS,'defs');df.innerHTML='<radialGradient id="wmmcg" gradientUnits="userSpaceOnUse" cx="'+WI/2+'" cy="'+WI/2+'" r="'+WI/2+'"><stop offset=".76" stop-color="#fff"/><stop offset=".9" stop-color="#fff" stop-opacity=".55"/><stop offset=".99" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="wmmcm" maskUnits="userSpaceOnUse" x="0" y="0" width="'+WI+'" height="'+WI+'"><rect width="'+WI+'" height="'+WI+'" fill="url(#wmmcg)"/></mask>'+
    '<radialGradient id="wmmng" gradientUnits="userSpaceOnUse" cx="'+WI/2+'" cy="'+WI/2+'" r="'+WI/2+'"><stop offset=".70" stop-color="#fff"/><stop offset=".745" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="wmmnm" maskUnits="userSpaceOnUse" x="0" y="0" width="'+WI+'" height="'+WI+'"><rect width="'+WI+'" height="'+WI+'" fill="url(#wmmng)"/></mask>';sv.appendChild(df);
  const caps=[{sg:-1,E:3031,ts:71,l0:0,hm:HM,D:250000},{sg:1,ts:90,l0:0,hm:900000,D:634000,url:WF+'6b0960409f2263c9023e4008_calota-norte-v1.png'}].map(c=>{const e=document.createElementNS(NS,'image');
    e.setAttribute('href',c.url||'https://gibs.earthdata.nasa.gov/wms/epsg'+c.E+'/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0&LAYERS=BlueMarble_ShadedRelief_Bathymetry&STYLES=&CRS=EPSG:'+c.E+'&BBOX=-'+HM+',-'+HM+','+HM+','+HM+'&WIDTH='+WI+'&HEIGHT='+WI+'&FORMAT=image/jpeg');
    e.setAttribute('width',WI);e.setAttribute('height',WI);e.setAttribute('preserveAspectRatio','none');e.setAttribute('mask','url(#wmmcm)');e.style.display='none';if(!c.url) e.style.filter='brightness(.8) contrast(1.15)';gC.appendChild(e);
    // metros da projeção polar → lon/lat (esfera; erro de poucos km, invisível nesta escala)
    c.ll=(x,y)=>{const r=Math.hypot(x,y),k=RT*(1+Math.sin(c.ts*DG)),la=90-2*Math.atan(r/k)/DG,lo_=c.l0+Math.atan2(x,c.sg<0?y:-y)/DG;return [lo_,c.sg*la]};c.e=e;return c});
  // no Ártico (mar), a imagem da NASA tem outro tom de azul: lá a calota é a cor do mar amostrada logo antes de 85°, em anéis esfumados
  const AN=[],cn={cor:'#2b5a86',el:AN.map(([a,o])=>{const e=document.createElementNS(NS,'path');e.setAttribute('opacity',o);gC.appendChild(e);return [a,e]})};
  const cv2=document.createElement('canvas');cv2.width=cv2.height=1;const c2=cv2.getContext('2d',{willReadFrequently:true});
  map.on('idle',()=>{const gl=map.getCanvas(),r=gl.width/gl.clientWidth;let n=0,R=0,G=0,B=0;for(let l=-180;l<180;l+=15){const ll=[l,83.4];if(occ(ll)) continue;const q=map.project(ll);if(q.x<0||q.y<0||q.x>gl.clientWidth||q.y>gl.clientHeight) continue;
    try{c2.clearRect(0,0,1,1);c2.drawImage(gl,q.x*r,q.y*r,1,1,0,0,1,1);const d=c2.getImageData(0,0,1,1).data;if(d[3]<200) continue;R+=d[0];G+=d[1];B+=d[2];n++}catch(e){return}}
    if(n>=3){const nc='rgb('+Math.round(R/n)+','+Math.round(G/n)+','+Math.round(B/n)+')';if(nc!==cn.cor){cn.cor=nc;desenha()}}});
  // ids únicos por mapa (pode haver vários na página)
  const uid='wmm'+Math.random().toString(36).slice(2,7);df.querySelector('radialGradient').id=uid+'g';df.querySelector('rect').setAttribute('fill','url(#'+uid+'g)');df.querySelector('mask').id=uid+'m';df.querySelectorAll('radialGradient')[1].id=uid+'ng';df.querySelectorAll('rect')[1].setAttribute('fill','url(#'+uid+'ng)');df.querySelectorAll('mask')[1].id=uid+'nm';caps.forEach(c=>c.e.setAttribute('mask','url(#'+uid+(c.url?'nm':'m')+')'));
  const cl=p=>[p[0],Math.max(-89.99,Math.min(89.99,p[1]))];
  const occ=ll=>{ll=cl(ll);try{return map.transform.isLocationOccluded&&map.transform.isLocationOccluded(new maplibregl.LngLat(ll[0],ll[1]))}catch(e){return false}};
  const segs=[];(M.linhas||[]).forEach(f=>{const c=f.geometry.coordinates;let cur=null;
    c.forEach((p,i)=>{const dentro=fora(p[1])||(c[i+1]&&fora(c[i+1][1]))||(c[i-1]&&fora(c[i-1][1]));if(dentro){if(!cur){cur={p:[],c:f.properties.c,d:f.properties.d};segs.push(cur)}cur.p.push(p)}else cur=null})});
  const pts=[];S.pts.forEach(p=>{if(fora(p.xy[1])) pts.push({xy:p.xy,n:p.d.n,cor:CAT[S.cfg.k][1],f:()=>abre(M,p.i,false)})});
  (S.cit||[]).forEach(c=>{if(fora(c.xy[1])) pts.push({xy:c.xy,n:c.n,cor:'#fff',f:()=>abreC(M,c.i,false)})});
  const g1=document.createElementNS(NS,'g'),g2=document.createElementNS(NS,'g');sv.appendChild(g1);sv.appendChild(g2);
  const linhas=segs.map(sg=>{const a=document.createElementNS(NS,'path'),b=document.createElementNS(NS,'path');a.setAttribute('class','s');b.setAttribute('stroke',sg.c);if(sg.d) b.setAttribute('stroke-dasharray','7 5');g1.appendChild(a);g1.appendChild(b);return [sg,a,b]});
  const marcas=pts.map(q=>{const g=document.createElementNS(NS,'g');g.setAttribute('class','m');g.innerHTML='<rect x="-6" y="-6" width="12" height="12" fill="'+q.cor+'" stroke="#14181d" stroke-width="2"/><text x="11" y="4.5"></text>';
    g.querySelector('text').textContent=q.n;g.addEventListener('click',e=>{e.stopPropagation();M.clicou=0;q.f()});g2.appendChild(g);return [q,g]});
  const desenha=()=>{if(M.plano) return;
    cn.el.forEach(([a,e])=>{let d='',vis=0;for(let l=-180;l<=180;l+=3){const ll=[l,a];if(occ(ll)) continue;const q=map.project(ll);d+=(d?'L':'M')+q.x.toFixed(1)+' '+q.y.toFixed(1);vis++}e.setAttribute('d',vis>8?d+'Z':'');e.style.fill=cn.cor});
    caps.forEach(c=>{const D=c.D,u=D*WI/(2*c.hm),g0=c.ll(0,0),ga=c.ll(D,0),gb=c.ll(0,-D);if(occ(g0)||occ(ga)||occ(gb)||occ(c.ll(-D,0))||occ(c.ll(0,D))){c.e.style.display='none';return}
      const s0=map.project(cl(g0)),sa=map.project(ga),sb=map.project(gb),A=(sa.x-s0.x)/u,B=(sa.y-s0.y)/u,C=(sb.x-s0.x)/u,Dd=(sb.y-s0.y)/u;
      c.e.setAttribute('transform','matrix('+[A,B,C,Dd,s0.x-(A+C)*WI/2,s0.y-(B+Dd)*WI/2].map(v=>v.toFixed(4)).join(' ')+')');c.e.style.display=''});
    const z=map.getZoom()-M.zAt(map.getCenter().lat),w=z<1?2.2:z<3?2.8:3.6;
    linhas.forEach(([sg,a,b])=>{let d='';sg.p.forEach((p,i)=>{if(occ(p)){return}const q=map.project(cl(p));d+=(d&&!occ(sg.p[i-1]||p)?'L':'M')+q.x.toFixed(1)+' '+q.y.toFixed(1)});a.setAttribute('d',d);b.setAttribute('d',d);a.setAttribute('stroke-width',w+2.4);b.setAttribute('stroke-width',w)});
    marcas.forEach(([q,g])=>{if(occ(q.xy)){g.style.display='none';return}g.style.display='';const p=map.project(cl(q.xy));g.setAttribute('transform','translate('+p.x.toFixed(1)+' '+p.y.toFixed(1)+')')})};
  map.on('render',desenha);desenha()}

// v9 (Alberto, 27/11): opção Globo | Plano em todos os mapas. Nos polares, o plano (Mercator) não mostra além de 85°: aviso discreto.
function projecao(M){const {map,box,S}=M,cfg=S.cfg;const d=document.createElement('div');d.className='wmm-pj';
  d.innerHTML='<button type="button" data-p="g">'+esc(t('Globo'))+'</button><button type="button" data-p="p">'+esc(t('Plano'))+'</button>';
  const av=document.createElement('div');av.className='wmm-av';av.textContent=t('No plano, o trecho perto do polo não aparece. Use o globo para ver a rota inteira.');av.hidden=true;box.appendChild(av);
  const marca=()=>d.querySelectorAll('button').forEach(b=>b.classList.toggle('on',(b.dataset.p==='p')===!!M.plano));
  const temPolo=()=>(M.linhas||[]).some(f=>f.geometry.coordinates.some(p=>Math.abs(p[1])>84.9))||(S.cit||[]).some(c=>Math.abs(c.xy[1])>84.9);
  d.addEventListener('click',e=>{const b=e.target.closest('button');if(!b) return;e.stopPropagation();const pl=b.dataset.p==='p';if(pl===!!M.plano) return;M.plano=pl;M.mexeu=1;marca();
    const c=map.getCenter();
    if(pl){map.setProjection({type:'mercator'});const z=M.zAt(0);map.setMinZoom(z);const lc=vistaLocal(M);lc.zoom=Math.max(z,lc.zoom);map.jumpTo(lc)}
    else{const z0=Math.log2(0.9*Math.min(M.cont.clientWidth,M.cont.clientHeight)*Math.PI/512);map.setProjection(cfg.pol?{type:'vertical-perspective'}:{type:['interpolate',['linear'],['zoom'],z0+0.9,'vertical-perspective',z0+2.3,'mercator']});
      const loc=vistaLocal(M);map.setMinZoom(cfg.pol?M.zAt(loc.center[1]):Math.max(0.2,z0));map.jumpTo(loc)}
    av.hidden=!(pl&&cfg.pol&&temPolo());if(M.pol) M.pol.style.display=pl?'none':'';
    // v65 (Alberto 06/12): as faixas da calota só servem no globo (escondem o furo do Polo Sul); no plano viravam 3 linhas em degradê na Antártica
    if(map.getLayer('calota')) map.setLayoutProperty('calota','visibility',pl?'none':'visible');map.triggerRepaint()});
  marca();box.appendChild(d);
  // v11 (27/11, Fernão Mendes Pinto): cfg.pl = abre no plano (rotas longas que o globo não mostra inteiras)
  if(cfg.pl){const go=()=>{const b=d.querySelector('[data-p="p"]');if(b&&!M.plano) b.click()};map.once('idle',go)}}

// v131 (20/12/2026, Alberto, REGRA DE OURO dos mapas): no Plano, com o mapa afastado, o mundo aparece achatado nos polos, como no Mapa da aventura
// (projeção cilíndrica de Patterson, imagem pré-projetada do Worker); Groenlândia e Antártica no tamanho certo. Ao aproximar, entra o plano detalhado.
const VPAT=f=>{const f2=f*f;return f*(1.0148+f2*f2*(0.23185+f2*(-0.14499+f2*0.02406)))},
  VdPAT=f=>{const f2=f*f;return 1.0148+f2*f2*(1.15925+f2*(-1.01493+f2*0.21654))},
  ViPAT=y=>{let f=y/1.0148;for(let i=0;i<12;i++)f-=(VPAT(f)-y)/VdPAT(f);return Math.max(-Math.PI/2,Math.min(Math.PI/2,f))},
  VYM=VPAT(Math.PI/2),VR=Math.PI/180,VT=2*Math.PI;
const VURL=['https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-visao-mundial-v1-2048.jpg','https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-visao-mundial-v1-4096.jpg'];
const s2zV=s=>Math.log2(s*VT/512),z2sV=z=>512*Math.pow(2,z)/VT;
const VYV=VPAT(83*VR);/* v133: a imagem tem faixas com defeito perto dos polos; a visão para em 83° N e 83° S */
function visSmin(M){const w=M.cont.clientWidth||600,h=M.cont.clientHeight||400;return Math.max(h/(2*VYV),w/VT)}
function visZmin(M){return s2zV(visSmin(M))}
function visZT(M){return Math.max(3,visZmin(M)+0.6)}
const VIMG=[null,null];function visImg(i,cb){if(VIMG[i]){if(VIMG[i].complete) cb();else VIMG[i].addEventListener('load',cb);return VIMG[i]}const a=new Image();a.decoding='async';a.addEventListener('load',cb);a.src=VURL[i];return VIMG[i]=a}
TX['Mapa plano do mundo, do Polo Norte à Antártica']=['Flat world map, from the North Pole to Antarctica','Mapa plano del mundo, del Polo Norte a la Antártida','Carte plane du monde, du pôle Nord à l’Antarctique'];
let VCSS=0;
function visao(M){const {map,cont,box,S}=M,cfg=S.cfg;
  if(!VCSS){VCSS=1;const st=document.createElement('style');st.textContent='.wmm .wmm-vis{position:absolute;inset:0;z-index:1;background:#0a1622;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent}.wmm .wmm-vis[hidden]{display:none}.wmm .wmm-vis.arrasta{cursor:grabbing}.wmm .wmm-vis canvas{position:absolute;left:0;top:0;width:100%;height:100%;display:block}.wmm.wmm-vis-on .wmm-av{display:none}';document.head.appendChild(st)}
  const V=M.vis={on:false,l0:0,yc:0,s:1,w:1,h:1,raf:0,eu:0};
  const el=document.createElement('div');el.className='wmm-vis';el.hidden=true;
  const cv=document.createElement('canvas');cv.setAttribute('role','img');cv.setAttribute('aria-label',t('Mapa plano do mundo, do Polo Norte à Antártica'));el.appendChild(cv);cont.appendChild(el);const x=cv.getContext('2d');
  const IC={};const ico=nm=>{if(IC[nm]) return IC[nm];const d=nm==='mk'?icone(cfg.k,false):nm==='mk-g'?icone(cfg.k,true):marcaCitado(nm.slice(3));const c=document.createElement('canvas');c.width=d.width;c.height=d.height;c.getContext('2d').putImageData(d,0,0);return IC[nm]=c};
  const pre=ll=>({lx:ll[0]*VR,y:VPAT(Math.max(-90,Math.min(90,ll[1]))*VR)});
  const XY=c=>{let d=c.lx-V.l0;d-=VT*Math.round(d/VT);return [V.w/2+d*V.s,V.h/2-(c.y-V.yc)*V.s]};
  const cop=(x0,m)=>{const W=VT*V.s,r=[x0];for(let k=1;k<4;k++){if(x0+k*W<V.w+m) r.push(x0+k*W);if(x0-k*W>-m) r.push(x0-k*W)}return r};
  const limita=()=>{const sm=visSmin(M);if(V.s<sm) V.s=sm;const meio=V.h/2/V.s;V.yc=VYV-meio<=meio-VYV?0:Math.max(meio-VYV,Math.min(VYV-meio,V.yc));V.l0=((V.l0+Math.PI)%VT+VT)%VT-Math.PI};
  // linhas: longitudes contínuas (rotas que cruzam o antimeridiano não dão a volta ao mundo)
  const LN=()=>V.ln||(V.ln=(M.linhas||[]).map(f=>{const cs=f.geometry.coordinates;let px=null;const q=cs.map(p=>{let lo=p[0];if(px!=null){lo=px+(((lo-px)%360+540)%360-180)}px=lo;return [lo*VR,VPAT(Math.max(-90,Math.min(90,p[1]))*VR)]});return {f,q}}));
  const PTS=()=>V.pt||(V.pt=[].concat((S.pts||[]).map(p=>Object.assign({t:'mk',i:p.i,n:p.d&&p.d.n,eu:p.eu},pre(p.xy))),(S.cit||[]).map(c=>Object.assign({t:'ct',i:c.i,n:c.n,k:c.t},pre(c.xy)))));
  // v132: camadas de preenchimento da página (ex.: países pintados da Burocracia) também na visão, com clique
  const BASEF=new Set(['gelo','oceano','bati','lagos','calota']);let FX=[];
  const caminhos=d=>(d.features||[]).map(f=>{const g=f.geometry;if(!g) return null;const pl=g.type==='Polygon'?[g.coordinates]:g.type==='MultiPolygon'?g.coordinates:[];if(!pl.length) return null;const P2=new Path2D();
    pl.forEach(pg=>pg.forEach(r=>{r.forEach((q,i)=>{const X=q[0]*VR*1000,Y=-VPAT(Math.max(-90,Math.min(90,q[1]))*VR)*1000;i?P2.lineTo(X,Y):P2.moveTo(X,Y)});P2.closePath()}));return {P:P2,f}}).filter(Boolean);
  let FLc=null;const fills=()=>FLc||(FLc=fills0());
  const fills0=()=>{let ls;try{ls=(map.getLayersOrder?map.getLayersOrder():[]).map(id=>{const l=map.getLayer(id);return l&&{id,type:l.type,source:l.source,layout:{visibility:map.getLayoutProperty(id,'visibility')},paint:l.type==='fill'?{'fill-color':map.getPaintProperty(id,'fill-color'),'fill-opacity':map.getPaintProperty(id,'fill-opacity')}:{}}}).filter(Boolean)}catch(_){return []}
    return ls.filter(l=>l.type==='fill'&&!BASEF.has(l.id)&&!(l.layout&&l.layout.visibility==='none')).map(l=>{const so=map.getSource(l.source);if(!so||so.type!=='geojson') return null;
      let d=so._data&&so._data.geojson;if(!d){try{d=so.serialize().data}catch(_){}}if(!d||typeof d!=='object') return null;
      let o=FX.find(q=>q.id===l.id);if(!o||o.ref!==d){o={id:l.id,src:l.source,ref:d,f:caminhos(d)};FX=FX.filter(q=>q.id!==l.id).concat(o)}
      const pc=l.paint&&l.paint['fill-color'],po=l.paint&&l.paint['fill-opacity'];o.cor=pc;o.op=typeof po==='number'?po:0.6;return o}).filter(Boolean)};
  const corDe=(o,f)=>{const c=o.cor;if(typeof c==='string') return c;if(Array.isArray(c)&&c[0]==='get') return (f.properties||{})[c[1]]||'#888';return '#888'};
  const naArea=(px,py)=>{const FL=fills();if(!FL.length) return null;let lx=V.l0+(px-V.w/2)/V.s;lx=((lx+Math.PI)%VT+VT)%VT-Math.PI;const X=lx*1000,Y=-(V.yc-(py-V.h/2)/V.s)*1000;
    x.save();x.setTransform(1,0,0,1,0,0);let r=null;for(let i=FL.length-1;i>=0&&!r;i--){for(const q of FL[i].f){if(x.isPointInPath(q.P,X,Y,'evenodd')){r={o:FL[i],q,lx};break}}}x.restore();return r};
  const selF=l=>{try{const f=map.getLayer(l)&&map.getFilter(l);return f&&f[2]!=null?f[2]:-1}catch(_){return -1}};
  const desenha=()=>{V.raf=0;if(!V.on) return;const w=cont.clientWidth||600,h=cont.clientHeight||400,dpr=Math.min(devicePixelRatio||1,2),cw=Math.round(w*dpr),ch=Math.round(h*dpr);
    if(cv.width!==cw||cv.height!==ch){cv.width=cw;cv.height=ch}V.w=w;V.h=h;limita();
    const s=V.s,W=VT*s,Ht=2*VYM*s;x.setTransform(dpr,0,0,dpr,0,0);x.fillStyle='#0a1622';x.fillRect(0,0,w,h);
    const top=h/2-(VYM-V.yc)*s;let x0=w/2-(V.l0+Math.PI)*s;x0=((x0%W)+W)%W;if(x0>0) x0-=W;
    const im=(VIMG[1]&&VIMG[1].complete&&VIMG[1].naturalWidth)?VIMG[1]:VIMG[0];
    if(W*dpr>2300&&!VIMG[1]) visImg(1,pede);
    if(im&&im.complete&&im.naturalWidth){x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.save();x.filter='brightness(.86) saturate(1.1)';for(let X=x0;X<w;X+=W) x.drawImage(im,X,top,W+0.6,Ht);x.restore()}
    {const FL=fills();if(FL.length){const e0=w/2-V.l0*s;for(const o of FL){for(let k=-2;k<=2;k++){const ox=e0+k*W;if(ox+Math.PI*s<0||ox-Math.PI*s>w) continue;
      x.setTransform(dpr*s/1000,0,0,dpr*s/1000,dpr*ox,dpr*(h/2+V.yc*s));x.globalAlpha=o.op;for(const q of o.f){x.fillStyle=corDe(o,q.f);x.fill(q.P,'evenodd')}
      x.globalAlpha=1;x.strokeStyle='rgba(255,255,255,.45)';x.lineWidth=600/s;for(const q of o.f) x.stroke(q.P)}}x.globalAlpha=1;x.setTransform(dpr,0,0,dpr,0,0)}}
    // rotas
    const rs=selF('lin-sel'),Lz=LN();x.lineCap='round';x.lineJoin='round';
    const tr=(o,dx)=>{x.beginPath();o.q.forEach((p,i)=>{const X=w/2+(p[0]-V.l0)*s+dx,Y=h/2-(p[1]-V.yc)*s;i?x.lineTo(X,Y):x.moveTo(X,Y)})};
    for(const o of Lz){if(!o.q.length) continue;let a=o.q[0][0]-V.l0;const sh=-VT*Math.round(a/VT)*s;const P=o.f.properties||{};
      for(const k of [-1,0,1]){const dx=sh+k*W;
        if(P.r!=null&&P.r===rs){x.setLineDash([]);x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=8;tr(o,dx);x.stroke()}
        x.setLineDash([]);x.strokeStyle='rgba(5,8,12,.55)';x.lineWidth=4;tr(o,dx);x.stroke();
        x.setLineDash(P.d?[5,4]:[]);x.strokeStyle=P.c||'#ff5a4a';x.lineWidth=2.2;tr(o,dx);x.stroke()}}
    x.setLineDash([]);
    // pontos (camada do assunto e citados) e nomes
    const cs=selF('ct-sel'),ps=S.aberto!=null?S.aberto:-1,P=PTS(),nomes=P.filter(p=>p.t==='ct').length<=14;V.hit=[];
    x.font='600 12px "Open Sans",system-ui,sans-serif';x.textBaseline='middle';
    const ordem=P.slice().sort((a,b)=>(a.eu?1:0)-(b.eu?1:0));
    for(const p of ordem){const [X0,Y]=XY(p);if(Y<-20||Y>h+20) continue;const sel=p.t==='ct'?p.i===cs:p.i===ps;
      const c=ico(p.t==='mk'?(p.eu||sel?'mk-g':'mk'):'ct-'+(p.k==='cid'?'cid':'poi')),cw2=c.width/PR,ch2=c.height/PR;
      for(const X of cop(X0,30)){if(X<-30||X>w+30) continue;
        if(p.t==='ct'&&sel){x.beginPath();x.arc(X,Y,11,0,7);x.fillStyle='rgba(255,255,255,.18)';x.fill();x.lineWidth=2;x.strokeStyle='#fff';x.stroke()}
        x.drawImage(c,X-cw2/2,Y-ch2/2,cw2,ch2);V.hit.push([X,Y,p]);
        if(p.n&&(p.eu||sel||(p.t==='ct'&&nomes))){x.lineWidth=3;x.strokeStyle='rgba(4,7,11,.9)';x.strokeText(p.n,X+10,Y);x.fillStyle='#fff';x.fillText(p.n,X+10,Y)}}}
  };
  const pede=()=>{if(V.on&&!V.raf) V.raf=requestAnimationFrame(desenha)};
  let meu=0;
  const sincroniza=()=>{meu=1;try{map.jumpTo({center:[V.l0/VR,ViPAT(V.yc)/VR],zoom:Math.max(map.getMinZoom(),s2zV(V.s))})}catch(_){}meu=0};
  const entra=()=>{if(V.on||!M.plano) return;visImg(0,pede);const c=map.getCenter();V.l0=c.lng*VR;V.yc=VPAT(Math.max(-85.05,Math.min(85.05,c.lat))*VR);V.s=z2sV(map.getZoom());
    V.on=true;V.ln=null;V.pt=null;el.hidden=false;box.classList.add('wmm-vis-on');desenha()};
  const sai=()=>{if(!V.on) return;V.on=false;el.hidden=true;el.classList.remove('arrasta');box.classList.remove('wmm-vis-on')};
  const zoomEm=(px,py,f)=>{const s0=V.s,lx=V.l0+(px-V.w/2)/s0,y=V.yc-(py-V.h/2)/s0;V.s=Math.max(visSmin(M),s0*f);V.l0=lx-(px-V.w/2)/V.s;V.yc=y+(py-V.h/2)/V.s;limita();M.mexeu=1;
    if(V.s>=z2sV(visZT(M))){const z=s2zV(V.s);sai();meu=1;try{map.jumpTo({center:[V.l0/VR,ViPAT(V.yc)/VR],zoom:z})}catch(_){}meu=0;return}sincroniza();pede()};
  V.entra=entra;V.sai=sai;V.pede=pede;
  // o mapa do MapLibre manda: botões, barra de zoom, pinça, Ctrl+roda e "ver tudo" mexem nele; a visão acompanha
  map.on('move',()=>{if(meu) return;if(!M.plano){sai();return}const z=map.getZoom(),ZT=visZT(M);
    if(V.on){if(z>=ZT){sai();return}const c=map.getCenter();V.l0=c.lng*VR;V.yc=VPAT(Math.max(-85.05,Math.min(85.05,c.lat))*VR);V.s=z2sV(z);pede()}
    else if(z<ZT-0.15) entra()});
  map.on('resize',pede);map.on('sourcedata',e=>{if(e&&e.sourceDataType==='content'||e&&e.dataType==='source'&&!e.tile){FLc=null;if(V.on) pede()}});map.on('styledata',()=>{FLc=null;if(V.on) pede()});
  // gestos na visão: arrastar com um dedo ou o mouse, roda, duplo clique; a pinça de dois dedos fica com o gesto do mini mapa (zoom do MapLibre)
  const loc=e=>{const r=el.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]};
  const P=new Map();let ini=null,moveu=false;
  el.addEventListener('pointerdown',e=>{if(e.button>0) return;P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size===1){ini=[e.clientX,e.clientY];moveu=false}else moveu=true});
  el.addEventListener('pointermove',e=>{if(!P.has(e.pointerId)){if(e.pointerType==='mouse'){const q=loc(e),h=acha(q[0],q[1]),a=h?null:naArea(q[0],q[1]);el.style.cursor=h||a?'pointer':'';el.title=h?(h.n||''):a?((a.q.f.properties||{}).n||''):''}return}
    const pv=P.get(e.pointerId);P.set(e.pointerId,[e.clientX,e.clientY]);if(P.size!==1) return;
    if(!moveu&&Math.hypot(e.clientX-ini[0],e.clientY-ini[1])>6){moveu=true;M.mexeu=1;try{el.setPointerCapture(e.pointerId)}catch(_){}el.classList.add('arrasta')}
    if(moveu){V.l0-=(e.clientX-pv[0])/V.s;V.yc+=(e.clientY-pv[1])/V.s;limita();sincroniza();pede()}});
  const acha=(px,py)=>{let b=null,bd=(matchMedia('(pointer:coarse)').matches?16:9);for(const [X,Y,p] of (V.hit||[])){const d=Math.hypot(X-px,Y-py);if(d<=bd){bd=d;b=p}}return b};
  const rota=(px,py)=>{const s=V.s,W=VT*s,tol=matchMedia('(pointer:coarse)').matches?12:6;let best=null,bd=tol;
    for(const o of LN()){const r=(o.f.properties||{}).r;if(r==null) continue;const sh=-VT*Math.round((o.q[0][0]-V.l0)/VT)*s;
      for(const k of [-1,0,1]){let a=null;for(const p of o.q){const b=[V.w/2+(p[0]-V.l0)*s+sh+k*W,V.h/2-(p[1]-V.yc)*s];if(a){const dx=b[0]-a[0],dy=b[1]-a[1],L2=dx*dx+dy*dy||1,u=Math.max(0,Math.min(1,((px-a[0])*dx+(py-a[1])*dy)/L2)),d=Math.hypot(a[0]+u*dx-px,a[1]+u*dy-py);if(d<bd){bd=d;best=r}}a=b}}}return best};
  const fim=e=>{if(!P.has(e.pointerId)) return;P.delete(e.pointerId);if(P.size) return;el.classList.remove('arrasta');
    if(e.type==='pointerup'&&!moveu&&V.on){const q=loc(e),p=acha(q[0],q[1]);M.clicou=0;
      if(p){if(p.t==='mk') abre(M,p.i,false);else abreC(M,p.i,false);pede();return}
      const r=rota(q[0],q[1]);if(r!=null){abreR(M,r,false);pede();return}
      const a=naArea(q[0],q[1]);if(a){const L=((map._delegatedListeners||{}).click||[]).filter(d=>d.layers&&d.layers.includes(a.o.id));
        if(L.length){const ev={type:'click',target:map,point:{x:q[0],y:q[1]},lngLat:{lng:a.lx/VR,lat:ViPAT(V.yc-(q[1]-V.h/2)/V.s)/VR},originalEvent:e,features:[{type:'Feature',properties:a.q.f.properties||{},geometry:a.q.f.geometry,layer:{id:a.o.id},source:a.o.src}],preventDefault(){}};
          L.forEach(d=>{try{d.listener.call(map,ev)}catch(_){}});pede();return}}
      fecha(M);pede()}};
  el.addEventListener('pointerup',fim);el.addEventListener('pointercancel',fim);
  el.addEventListener('wheel',e=>{if(e.ctrlKey) return;e.preventDefault();e.stopPropagation();const q=loc(e),dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?400:1);zoomEm(q[0],q[1],Math.pow(2,-dy/300))},{passive:false});
  el.addEventListener('dblclick',e=>{const q=loc(e);zoomEm(q[0],q[1],2)});
  // a ficha aberta pelo Anterior/Próximo muda o destaque
  const mo=new MutationObserver(pede);const obs=()=>{if(M.f) mo.observe(M.f,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});else setTimeout(obs,800)};obs();
  if(M.plano&&map.getZoom()<visZT(M)-0.15) entra()}

function vistaLocal(M){const S=M.S,cfg=S.cfg,map=M.map;let bb=cfg.bb;
  if(M.plano){const xs=[],ys=[];(S.cit||[]).forEach(c=>{xs.push(c.xy[0]);ys.push(c.xy[1])});(M.linhas||[]).forEach(f=>f.geometry.coordinates.forEach(p=>{xs.push(nx(p[0]));ys.push(Math.max(-80,Math.min(82,p[1])))}));if(xs.length){// menor faixa de longitude que contém tudo (rotas que cruzam o antimeridiano não viram o mundo inteiro)
      const o=[...new Set(xs.map(x=>((x+180)%360+360)%360-180))].sort((a,b)=>a-b);let gi=o.length-1,gm=o[0]+360-o[o.length-1];for(let i=0;i<o.length-1;i++){if(o[i+1]-o[i]>gm){gm=o[i+1]-o[i];gi=i}}
      const W=o[(gi+1)%o.length],E=gi===o.length-1?o[gi]:o[gi]+360;bb=[W,E,Math.max(-80,Math.min(...ys)),Math.min(82,Math.max(...ys))]}}
  // v8: páginas polares e viagens oceânicas abrem em globo virado para o lugar (cfg.globo=[lng,lat], cfg.gz = quanto aproxima)
  if(cfg.globo&&!M.plano) return {center:[nx(cfg.globo[0]),cfg.globo[1]],zoom:M.zAt(cfg.globo[1])+(cfg.gz==null?0.5:cfg.gz)};
  if(!bb){const xs=[],ys=[];(cfg.pts||[]).forEach(p=>{xs.push(p[0]);ys.push(p[1])});(cfg.lin||[]).forEach(l=>l.p.forEach(p=>{xs.push(p[0]);ys.push(p[1])}));
    const a=S.alvo?S.alvo.xy:cfg.c;if(a){xs.push(a[0]);ys.push(a[1])}
    if(!xs.length) return {center:a||[0,15],zoom:5};
    bb=[Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys)]}
  const w=M.cont.clientWidth||600,h=M.cont.clientHeight||400,pad=Math.min(70,w*.1);
  // v40: mapas de área pequena (cfg.mz>11) enquadram o bbox inteiro, como o mapa antigo
  const mn=cfg.mz>11?0.01:0.3,dx=Math.max(bb[1]-bb[0],mn),dy=Math.max(mercY(bb[2])-mercY(bb[3]),mn/360);
  const ex=cfg.mg?[56,48]:[0,0];// 16/12: cfg.mg = margem extra para os botões (esq.) e os rótulos (dir.)
  const z=Math.min(Math.max(10,(cfg.mz||11)-1),Math.log2(Math.min(Math.max(80,w-2*pad-ex[0]-ex[1])/(512*dx/360),(h-2*pad)/(512*dy))));const zz=Math.max(map.getMinZoom()+(M.plano?0:1),z);
  return {center:[(bb[0]+bb[1])/2-(ex[0]-ex[1])/2*360/(512*Math.pow(2,zz)),yLat((mercY(bb[2])+mercY(bb[3]))/2)],zoom:zz}}

function radar(M,xy){if(!xy) return;const el=document.createElement('div');el.className='wmm-alvo';el.innerHTML='<i></i><i></i>';
  if(M.radar) M.radar.remove();M.radar=new maplibregl.Marker({element:el}).setLngLat(xy).addTo(M.map);
  clearTimeout(M.radarT);M.radarT=setTimeout(()=>{if(M.radar){M.radar.remove();M.radar=null}},5200)}

// v21 (Alberto 27/11 11h49): barra de zoom entre + e −; tocar num ponto ou arrastar dá zoom direto (resolve a confusão de gestos no iPad). Mesmo componente do Mapa da aventura.
// relevo em ladrilhos: corta as duas imagens Mercator (oeste −180..0 e leste 0..180, 2048×4096 cada) em ladrilhos 256 px sob demanda
let RELP=null;
function relevoProto(){if(RELP) return;RELP={};
 const carrega=u=>{const tenta=i=>fetch(URLS[u][i]).then(r=>{if(!r.ok) throw 0;return r.blob()}).then(b=>createImageBitmap(b)).catch(e=>{if(i+1<URLS[u].length) return tenta(i+1);throw e});return tenta(0)};
 const imgs=()=>RELP.p||(RELP.p=Promise.all([carrega('relO'),carrega('relL')]));
 maplibregl.addProtocol('wasrel',async(params)=>{const m=params.url.match(/wasrel:\/\/(\d+)\/(\d+)\/(\d+)/);const z=+m[1],x=+m[2],y=+m[3];
  const [O,L]=await imgs();const W=O.width*2,H=O.height,n=1<<z,sc=W/(256*n),sx=x*256*sc,sy=y*256*sc*(H/W);
  const cv=typeof OffscreenCanvas!=='undefined'?new OffscreenCanvas(256,256):Object.assign(document.createElement('canvas'),{width:256,height:256});const g=cv.getContext('2d');g.imageSmoothingQuality='high';
  [[O,0],[L,O.width]].forEach(([im,ox])=>{const a=Math.max(sx,ox),b=Math.min(sx+256*sc,ox+im.width);if(b<=a) return;const hh=256*sc*(H/W);
    g.drawImage(im,a-ox,sy,b-a,hh,(a-sx)/sc,0,(b-a)/sc,256)});
  const bl=cv.convertToBlob?await cv.convertToBlob({type:'image/png'}):await new Promise(r=>cv.toBlob(r,'image/png'));return {data:await bl.arrayBuffer()}})}
function barraZoom(M,b){const map=M.map;const z=document.createElement('div');z.className='wmm-zs';z.tabIndex=0;z.setAttribute('role','slider');z.setAttribute('aria-orientation','vertical');z.setAttribute('aria-label',t('Nível de zoom'));z.title=t('Nível de zoom');
 z.innerHTML='<i class="tr"></i><i class="fi"></i><i class="th"></i>';b.appendChild(z);
 const fi=z.querySelector('.fi'),th=z.querySelector('.th');
 let ez=null,tz=0;const z0=map.getZoom();const lim=()=>{if(ez==null&&tz++<20){try{const c=camExt(M);if(c&&isFinite(c.zoom)) ez=c.zoom}catch(_){}}if(ez==null&&tz>=20) ez=z0;const a0=map.getMinZoom(),c0=map.getMaxZoom();if(ez==null) return [a0,c0];const a=Math.max(a0,Math.min(ez,z0)-1.5);return [a,Math.min(c0,Math.max(ez+5,a+3))]};
 const atu=()=>{const [a,c]=lim(),f=Math.max(0,Math.min(1,(map.getZoom()-a)/((c-a)||1)));th.style.bottom='calc((100% - 20px)*'+f.toFixed(4)+')';fi.style.height='calc((100% - 20px)*'+f.toFixed(4)+')';z.setAttribute('aria-valuemin',a.toFixed(1));z.setAttribute('aria-valuemax',c.toFixed(1));z.setAttribute('aria-valuenow',map.getZoom().toFixed(1))};
 const vai=(ev,anima)=>{const r=z.getBoundingClientRect(),f=1-Math.max(0,Math.min(1,(ev.clientY-r.top-10)/((r.height-20)||1))),[a,c]=lim(),nz=a+f*(c-a);M.mexeu=1;anima?map.easeTo({zoom:nz,duration:350}):map.jumpTo({zoom:nz})};
 let arr=false;
 z.addEventListener('pointerdown',e=>{e.preventDefault();e.stopPropagation();arr=true;z.classList.add('on');try{z.setPointerCapture(e.pointerId)}catch(_){}vai(e,true)});
 z.addEventListener('pointermove',e=>{if(!arr) return;e.preventDefault();map.stop();vai(e,false)});
 const fim=e=>{if(!arr) return;arr=false;z.classList.remove('on');try{z.releasePointerCapture(e.pointerId)}catch(_){}map.fire('moveend')};
 z.addEventListener('pointerup',fim);z.addEventListener('pointercancel',fim);
 ['click','dblclick','wheel','touchstart'].forEach(k=>z.addEventListener(k,e=>e.stopPropagation(),{passive:true}));
 z.addEventListener('keydown',e=>{const d={ArrowUp:.5,ArrowRight:.5,ArrowDown:-.5,ArrowLeft:-.5,PageUp:2,PageDown:-2}[e.key];if(d==null) return;e.preventDefault();M.mexeu=1;map.easeTo({zoom:map.getZoom()+d,duration:200})});
 map.on('zoom',atu);map.on('load',atu);atu();
 // altura: cabe entre a legenda do topo e os botões de baixo; some se o mapa for baixo demais
 const alt=()=>{const h=M.box.clientHeight||0,bt=parseFloat(getComputedStyle(b).bottom)||58,n=b.querySelectorAll('.wmm-bt').length,livre=h-bt-n*52-64,v=Math.max(0,Math.min(200,livre));z.style.display=v<72?'none':'';z.style.height=v+'px';atu()};
 alt();map.on('resize',alt);setTimeout(alt,0);setTimeout(alt,600)}
function botoes(M){const {box,map}=M;const b=document.createElement('div');b.className='wmm-bts';
  const mk=(ic,rot,fn)=>{const x=document.createElement('button');x.type='button';x.className='wmm-bt';x.innerHTML=ICO[ic];x.title=rot;x.setAttribute('aria-label',rot);x.onclick=e=>{e.stopPropagation();M.mexeu=1;fn()};b.appendChild(x)};
  mk('mais',t('Aproximar'),()=>map.zoomIn());barraZoom(M,b);mk('menos',t('Afastar'),()=>map.zoomOut());
  mk('mundo',t('Ver o mundo inteiro'),()=>map.flyTo({center:map.getCenter(),zoom:map.getMinZoom(),duration:1400}));
  mk('aqui',t('Voltar para perto'),()=>{map.flyTo(Object.assign({},M.local,{duration:1600}));const a=M.S.alvo;if(a) radar(M,a.xy)});
  box.appendChild(b);
  map.on('moveend',()=>{if(M.f&&!M.f.hidden) zmAtu(M)});
  // v18 (Alberto 27/11): tela cheia. Onde a API existe (computador, Android, iPad recente) usa tela cheia de verdade; senão (iPhone) o mapa ocupa a página inteira, com o mesmo botão para sair
  const fs=document.createElement('button');fs.type='button';fs.className='wmm-bt wmm-fs';(box.__fw||box).appendChild(fs);
  const rot=()=>{const on=M.fig.classList.contains('wmm-cheia'),l=t(on?'Sair da tela cheia':'Tela cheia');fs.innerHTML=on?ICO.sair:ICO.cheia;fs.title=l;fs.setAttribute('aria-label',l);fs.setAttribute('aria-pressed',on?'true':'false')};
  const fsEl=()=>document.fullscreenElement||document.webkitFullscreenElement;
  const sai=(ns)=>{ns=ns===1;M.fig.classList.remove('wmm-cheia');if(M.sangra) M.sangra();try{if(M.coop) map.cooperativeGestures.enable()}catch(e){}document.documentElement.classList.remove('wmm-trava');if(fsEl()){try{(document.exitFullscreen||document.webkitExitFullscreen).call(document)}catch(e){}}rot();setTimeout(()=>{map.resize();if(!ns)try{M.fig.scrollIntoView({block:'center'})}catch(e){}},80)};M.sai=sai;
  const entra=()=>{M.fig.classList.add('wmm-cheia');if(M.sangra) M.sangra();try{map.cooperativeGestures.disable()}catch(e){}document.documentElement.classList.add('wmm-trava');const r=M.fig.requestFullscreen||M.fig.webkitRequestFullscreen;if(r){try{const q=r.call(M.fig);if(q&&q.catch) q.catch(()=>{})}catch(e){}}rot();setTimeout(()=>map.resize(),80)};
  fs.onclick=e=>{e.stopPropagation();M.fig.classList.contains('wmm-cheia')?sai():entra()};
  ['fullscreenchange','webkitfullscreenchange'].forEach(ev=>document.addEventListener(ev,()=>{if(!fsEl()&&M.fig.classList.contains('wmm-cheia')&&M.fsR) sai();M.fsR=!!fsEl();setTimeout(()=>map.resize(),80)}));
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&M.fig.classList.contains('wmm-cheia')&&!fsEl()) sai()});
  rot()}

function eventos(M){const {map,S,box}=M;const cv=map.getCanvas();let dica=null;
  ['dragstart','zoomstart'].forEach(ev=>map.on(ev,e=>{if(e.originalEvent) M.mexeu=1}));
  const topo=fs=>fs.reduce((a,f)=>!a||f.properties.o>a.properties.o?f:a,null);
  map.on('click','mk',e=>{const f=topo(e.features);if(f){e.preventDefault&&e.preventDefault();M.clicou=1;abre(M,f.id,false)}});
  map.on('click','ct',e=>{const f=e.features[0];if(!f||map.queryRenderedFeatures(e.point,{layers:['mk']}).length) return;M.clicou=1;if(dica){dica.remove();dica=null}abreC(M,f.id,false)});
  let hovC=null;map.on('mousemove','ct',e=>{const f=e.features[0];if(!f||f.id===hovC||map.queryRenderedFeatures(e.point,{layers:['mk']}).length) return;hovC=f.id;if(dica) dica.remove();
    dica=new maplibregl.Popup({closeButton:false,closeOnClick:false,offset:10}).setLngLat(f.geometry.coordinates).setHTML(esc(f.properties.n)).addTo(map)});
  map.on('mouseleave','ct',()=>{hovC=null;if(dica){dica.remove();dica=null}});
  // v8: nome da rota ao passar o mouse sobre o traçado
  ['lin-hit'].forEach(l=>{if(!map.getLayer(l)) return;map.on('mousemove',l,e=>{const f=e.features[0];if(!f||map.queryRenderedFeatures(e.point,{layers:['mk','ct'].filter(x=>map.getLayer(x))}).length) return;if(dica) dica.remove();
    dica=new maplibregl.Popup({closeButton:false,closeOnClick:false,offset:8}).setLngLat(e.lngLat).setHTML(esc(f.properties.n)).addTo(map)});
    map.on('mouseleave',l,()=>{if(dica){dica.remove();dica=null}})});
  if(map.getLayer('lin-hit')&&S.gC){map.on('click','lin-hit',e=>{const f=e.features[0],tt=matchMedia('(pointer:coarse)').matches?14:5,pp=e.point;if(!f||map.queryRenderedFeatures([[pp.x-tt,pp.y-tt],[pp.x+tt,pp.y+tt]],{layers:['mk','ct'].filter(x=>map.getLayer(x))}).length||map.queryRenderedFeatures([[pp.x-2,pp.y-2],[pp.x+2,pp.y+2]],{layers:['mk-n','mk-eu','ct-n'].filter(x=>map.getLayer(x))}).length) return;M.clicou=1;if(dica){dica.remove();dica=null}abreC(M,-(f.properties.r+1),false)});
    map.on('mouseenter','lin-hit',()=>cv.style.cursor='pointer');map.on('mouseleave','lin-hit',()=>cv.style.cursor='')}
  // v24 (27/11): tocar no NOME abre a ficha; em tela de toque, área de toque maior em volta das bolinhas
  const tol=()=>{try{return matchMedia('(pointer:coarse)').matches?14:5}catch(_){return 5}};
  const cam=ls=>ls.filter(l=>map.getLayer(l)&&map.getLayoutProperty(l,'visibility')!=='none');
  const caixa=(p,t)=>[[p.x-t,p.y-t],[p.x+t,p.y+t]];
  const perto=(p,fs)=>{let b=null,bd=1e9;for(const f of fs){const q=map.project(f.geometry.coordinates),d=Math.hypot(q.x-p.x,q.y-p.y);if(d<bd){bd=d;b=f}}return b};
  const solto=e=>{const p=e.point;let ls=cam(['mk-eu','mk-n']),fs=ls.length?map.queryRenderedFeatures(caixa(p,2),{layers:ls}):[];if(fs.length){abre(M,topo(fs).id,false);return 1}
    ls=cam(['ct-n']);fs=ls.length?map.queryRenderedFeatures(caixa(p,2),{layers:ls}):[];if(fs.length){abreC(M,fs[0].id,false);return 1}
    ls=cam(['mk']);fs=ls.length?map.queryRenderedFeatures(caixa(p,tol()),{layers:ls}):[];if(fs.length){abre(M,perto(p,fs).id,false);return 1}
    ls=cam(['ct']);fs=ls.length?map.queryRenderedFeatures(caixa(p,tol()),{layers:ls}):[];if(fs.length){abreC(M,perto(p,fs).id,false);return 1}
    return 0};
  map.on('click',e=>{if(M.clicou){M.clicou=0;return}if(dica){dica.remove();dica=null}if(!solto(e)) fecha(M)});
  ['mk-n','mk-eu','ct-n'].forEach(l=>{if(!map.getLayer(l)) return;map.on('mouseenter',l,()=>cv.style.cursor='pointer');map.on('mouseleave',l,()=>cv.style.cursor='')});
  ['mk','ct'].forEach(l=>{map.on('mouseenter',l,()=>cv.style.cursor='pointer');map.on('mouseleave',l,()=>cv.style.cursor='')});
  let hov=null;map.on('mousemove','mk',e=>{const f=topo(e.features);if(!f||f.id===hov) return;hov=f.id;if(dica) dica.remove();
    dica=new maplibregl.Popup({closeButton:false,closeOnClick:false,offset:14}).setLngLat(S.pts[f.id].xy).setHTML(esc(S.pts[f.id].d.n)).addTo(map)});
  map.on('mouseleave','mk',()=>{hov=null;if(dica){dica.remove();dica=null}});
  box.addEventListener('keydown',e=>{if(e.key==='Escape') fecha(M)})}

function lado(box){const fw=box.__fw;if(!fw) return;const est=box.classList.contains('estreito');box.classList.toggle('wmm-lat',!est);if(!est){if(fw.parentNode!==box) box.appendChild(fw);fw.classList.remove('baixo')}else{if(box.nextSibling!==fw) box.after(fw);fw.classList.add('baixo')}const sg=est&&box.classList.contains('wmm-sangra');fw.classList.toggle('sangra',sg);fw.style.marginLeft=sg?box.style.marginLeft:'';fw.style.width=sg?box.style.width:''}
function fecha(M){if(M.box&&M.box.__fw) return;if(!M.f||M.f.hidden) return;M.f.hidden=true;M.S.aberto=-1;if(M.map.getLayer('lin-sel')) M.map.setFilter('lin-sel',['==',['get','r'],-1]);M.map.setFilter('mk-sel',['==',['id'],-1]);if(M.map.getLayer('ct-sel')) M.map.setFilter('ct-sel',['==',['id'],-1])}
function caixaF(M){if(!M.f){M.f=document.createElement('div');M.f.className='wmm-f';M.f.setAttribute('role','dialog');(M.box.__fw||M.box).appendChild(M.f);M.f.addEventListener('click',e=>e.stopPropagation())}return M.f}
function voaPara(M,xy){const {map,box}=M,w=M.cont.clientWidth,est=box.classList.contains('estreito'),fh=0,fw=0;
  const pad=est?{top:20,bottom:Math.min(fh+16,M.cont.clientHeight*.6),left:20,right:20}:{top:20,bottom:20,left:76,right:28};
  return pad}
// o que a própria página diz do lugar citado: o cartão com o mesmo nome (texto e foto) ou a frase que o menciona (27/11)
function doPagina(M,nome){const n=sem(nome).trim();if(!n) return {};const re=new RegExp('(^|[^a-z0-9])'+n.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^a-z0-9])');
  const fora=el=>el.closest('.wmm');
  for(const h of document.querySelectorAll('h3,h4')){if(fora(h)) continue;const ht=sem(h.textContent).trim();if(!ht||!(re.test(ht)||(ht.length>3&&n.includes(ht)))) continue;
    const card=h.closest('.ds-card,.dw-card,.ds-near,.ds-item')||h.parentElement;const p=card&&[...card.querySelectorAll('p')].find(x=>x.textContent.trim().length>30);
    const im=card&&card.querySelector('img');const meta=card&&card.querySelector('.ds-meta');
    if(p) return {tx:p.textContent.trim(),img:im?(im.currentSrc||im.src):'',meta:meta?meta.textContent.trim():'',alvo:card}}
  let ab=null;const abre=el=>!!el.closest('#inicio,header,.dw-hero,.ds-hero,[class*="hero"]');
  const n2=n.replace(/\s*\([^)]*\)\s*$/,'').trim(),re2=n2&&n2!==n&&n2.length>3?new RegExp('(^|[^a-z0-9])'+n2.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'($|[^a-z0-9])'):re;
  for(const p of document.querySelectorAll('section p, section figcaption, section li')){if(fora(p)) continue;const tx=p.textContent;if(!re2.test(sem(tx))) continue;
    const fr=tx.split(/(?<=[.!?])\s+/).find(x=>re2.test(sem(x)));if(fr&&fr.length>20){const r={tx:fr.trim(),alvo:p};if(abre(p)){if(!ab) ab=r;continue}return r}}
  if(ab) return ab;
  return {}}
// ---- REGRA DE NAVEGAÇÃO DAS FICHAS (Alberto, 27/11) ----
// As fichas andam em GRUPOS, nunca misturados:
//  - pontos da camada: num mapa polar (ou camada Polos) com lugares nos dois hemisférios, um grupo por hemisfério
//    (o do mapa primeiro); Anterior/Próximo dão a volta DENTRO do hemisfério. Fora disso, um grupo só, oeste→leste.
//  - lugares citados: um grupo por expedição/rota (na ordem de cfg.lin), em ordem AO LONGO DA ROTA; o ponto entra
//    na rota que passa a até ~170 km dele (ou na indicada em pts[i][6]: índice da rota, lista de índices ou -1 = nenhuma).
//    Um ponto que serve a duas rotas (largada comum, o polo) aparece nas duas. Os que não são de rota ficam num grupo
//    final, separado por hemisfério quando há os dois. Próximo no fim de uma expedição passa para a seguinte (o rótulo
//    da expedição aparece no contador).
const DG=Math.PI/180;
function dist(a,b){const d=Math.abs(((a[0]-b[0])%360+540)%360-180)*DG,p1=a[1]*DG,p2=b[1]*DG;
  return Math.acos(Math.min(1,Math.sin(p1)*Math.sin(p2)+Math.cos(p1)*Math.cos(p2)*Math.cos(d)))/DG}
function hemiG(itens,xy,pol,lab){// itens: [{i,xy}] já ordenados; separa por hemisfério quando há os dois
  // v39 (Alberto, 27/11): só mapas polares separam Ártico/Antártica; antes qualquer mapa com lugares ao norte e ao sul do equador ganhava o rótulo 'Antártica'
  const N=itens.filter(p=>p.xy[1]>=0),S_=itens.filter(p=>p.xy[1]<0);
  if(!pol||!N.length||!S_.length) return [{lab:lab||'',ids:itens.map(p=>p.i),volta:1}];
  const gs=[{lab:t('Ártico'),ids:N.map(p=>p.i),volta:1},{lab:t('Antártica'),ids:S_.map(p=>p.i),volta:1}];
  return xy&&xy[1]<0?gs.reverse():gs}
function gruposP(S,cfg,k){const os=S.pts.slice().sort((a,b)=>a.xy[0]-b.xy[0]||b.xy[1]-a.xy[1]);
  if(!(cfg.pol||k==='P')) return [{lab:'',ids:os.map(p=>p.i),volta:1}];
  const ref=cfg.globo||(S.alvo&&S.alvo.xy)||cfg.c;return hemiG(os,ref,1)}
function gruposC(S,cfg){const L=cfg.lin||[],gs=L.map(l=>({lab:lo(l.lg)||lo(l.n)||'',c:l.c||'#ff5a4a',it:[]})),sobra=[];
  const rot=L.map(l=>{const o=[];const p=l.p||[];for(let a=0;a<p.length;a++){o.push(p[a]);if(a<p.length-1) for(let s=1;s<6;s++) o.push([p[a][0]+(p[a+1][0]-p[a][0])*s/6,p[a][1]+(p[a+1][1]-p[a][1])*s/6])}return o});
  // v23: limiar de 'perto da rota' proporcional ao tamanho das rotas (em mapas locais 1,5° pegava todos os pontos)
  let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;rot.forEach(r=>r.forEach(v=>{x0=Math.min(x0,v[0]);x1=Math.max(x1,v[0]);y0=Math.min(y0,v[1]);y1=Math.max(y1,v[1])}));
  const bb=cfg.bb;if(bb&&bb.length===4){x0=bb[0];x1=bb[1];y0=bb[2];y1=bb[3]}
  const LIM=x1>x0?Math.min(1.5,Math.max(0.05,Math.hypot(x1-x0,y1-y0)*0.04)):1.5;
  S.cit.forEach((c,o)=>{const q=(cfg.pts||[])[c.i]||[];let us=q[6];
    if(us==null){us=[];rot.forEach((r,ri)=>{let m=1e9,mi=0;r.forEach((v,vi)=>{const d=dist(v,c.xy);if(d<m){m=d;mi=vi}});if(m<LIM) us.push([ri,mi])})}
    else us=[].concat(us).filter(x=>x>=0&&x<L.length).map(ri=>{let m=1e9,mi=0;rot[ri].forEach((v,vi)=>{const d=dist(v,c.xy);if(d<m){m=d;mi=vi}});return [ri,mi]});
    if(!us.length) sobra.push(Object.assign({o},c));else us.forEach(([ri,mi])=>gs[ri].it.push({i:c.i,o,mi}))});
  // v15: a ficha da própria rota abre o grupo (id -(r+1)); depois vêm os lugares na ordem do trajeto
  const out=gs.map((g,ri)=>({lab:g.lab,c:g.c,r:ri,ids:[-(ri+1)].concat(g.it.sort((a,b)=>a.mi-b.mi||a.o-b.o).map(x=>x.i))}));
  const so=cfg.ord?sobra:sobra.slice().sort((a,b)=>a.xy[0]-b.xy[0]||b.xy[1]-a.xy[1]);
  if(so.length) hemiG(so,cfg.globo||cfg.c,cfg.pol,out.length?t('Outros lugares'):'').forEach(g=>{g.volta=0;out.push(g)});
  if(out.length===1) out[0].volta=1;return out}
function qualG(gs,id,pref){if(pref!=null&&gs[pref]&&gs[pref].ids.includes(id)) return pref;const k=gs.findIndex(g=>g.ids.includes(id));return k<0?0:k}
const ZM='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><line x1="15.5" y1="15.5" x2="21" y2="21"/><line x1="7.5" y1="10.5" x2="13.5" y2="10.5"/><line x1="10.5" y1="7.5" x2="10.5" y2="13.5"/></svg>';
const ZMm=ZM.replace(/<line x1="10.5" y1="7.5"[^>]*>/,'');
function zmB(){return '<button type="button" class="zm">'+ZM+'</button>'}
// v18 (Alberto 27/11): a lupa alterna: aproxima quando o mapa está afastado e afasta (enquadrando tudo do explorador) quando está aproximado
function todosC(M){const {S}=M,cs=[];(S.cit||[]).forEach(c=>cs.push(c.xy));(S.cfg.lin||[]).forEach(l=>(l.p||[]).forEach(p=>cs.push(p)));return cs}
function camExt(M){const cs=todosC(M);if(cs.length>1){const c=camPara(M,cs);if(c) return c}return M.local?{center:M.local.center,zoom:M.local.zoom}:null}
function perto(M){const e=camExt(M);return !!e&&M.map.getZoom()>e.zoom+0.6}
function zmAtu(M){const b=M.f&&M.f.querySelector('.nv .zm');if(!b) return;const p=perto(M),lab=t(p?'Afastar e ver tudo':'Aproximar no mapa');b.innerHTML=p?ZMm:ZM;b.setAttribute('aria-label',lab);b.title=lab}
function zmVai(M,xy,cs){const {map,S}=M;M.mexeu=1;if(perto(M)){const e=camExt(M);if(e) map.flyTo(Object.assign({},e,{padding:voaPara(M),duration:1400,essential:true}));return}
  let c=cs&&cs.length>1?camPara(M,cs):null;const z0=map.getZoom(),mz=(S.cfg.mz||11)-0.5;
  if(!c||c.zoom<z0+0.8) c={center:xy||(c&&c.center)||map.getCenter(),zoom:Math.min(mz,Math.max(z0+2,(camExt(M)||{zoom:z0}).zoom+2.5))};
  map.flyTo({center:c.center,zoom:Math.min(mz,c.zoom),padding:voaPara(M),duration:1400,essential:true});if(xy) radar(M,xy)}
function camPara(M,cs){const {map,S}=M,cfg=S.cfg;cs=cs.filter(p=>!cfg.pol||Math.abs(p[1])<84.95);if(!cs.length) return null;const pad=voaPara(M),w=M.cont.clientWidth||600,h=M.cont.clientHeight||400;
  if(cfg.pol&&!M.plano){const R=Math.PI/180;let X=0,Y=0,Z=0;cs.forEach(p=>{const a=p[0]*R,b=p[1]*R;X+=Math.cos(b)*Math.cos(a);Y+=Math.cos(b)*Math.sin(a);Z+=Math.sin(b)});
    const n=Math.hypot(X,Y,Z)||1,cl=[Math.atan2(Y,X)/R,Math.asin(Z/n)/R];let dmax=0;const c0=cl[0]*R,c1=cl[1]*R;
    cs.forEach(p=>{const a=p[0]*R,b=p[1]*R;dmax=Math.max(dmax,Math.acos(Math.max(-1,Math.min(1,Math.sin(b)*Math.sin(c1)+Math.cos(b)*Math.cos(c1)*Math.cos(a-c0))))/R)});
    const fr=Math.max(.3,Math.min((w-pad.left-pad.right)/w,(h-pad.top-pad.bottom)/h)),z=M.zAt(cl[1])+Math.log2(fr*120/Math.max(dmax,2));
    return {center:cl,zoom:Math.max(z,map.getMinZoom())}}
  let W=1e9,E=-1e9,Sx=1e9,N=-1e9;cs.forEach(p=>{const x=nx(p[0]);W=Math.min(W,x);E=Math.max(E,x);Sx=Math.min(Sx,p[1]);N=Math.max(N,p[1])});
  if(E-W>180&&!cfg.pol){const xs=cs.map(p=>((nx(p[0])%360)+360)%360);W=Math.min(...xs);E=Math.max(...xs)}
  try{const c=map.cameraForBounds([[W,Sx],[E,N]],{padding:pad,maxZoom:(cfg.mz||11)-1});if(c) return {center:c.center,zoom:c.zoom}}catch(e){}return null}
function navH(gs,gi,id){const g=gs[gi];const tot=g?gs.reduce((a,x)=>a+x.ids.length,0):0;if(!g||tot<2) return '<div class="nv so1">'+zmB()+'</div>';
  const pos=g.ids.indexOf(id),lab=g.lab?'<b>'+(g.c?'<i style="background:'+esc(g.c)+'"></i>':'')+esc(g.lab)+'</b>':'';
  return '<div class="nv"><button type="button" data-v="-1" aria-label="'+esc(t('Anterior'))+'">'+ICO.ant+'<em class="tl">'+esc(t('Anterior'))+'</em></button><span>'+lab+(pos+1)+' '+esc(t('de'))+' '+g.ids.length+'</span><button type="button" data-v="1" aria-label="'+esc(t('Próximo'))+'"><em class="tl">'+esc(t('Próximo'))+'</em>'+ICO.prox+'</button>'+zmB()+'</div>'}
function navL(M,gs,gi,id,abrir,zoom){const zb=M.f.querySelector('.nv .zm');if(zb){zb.onclick=e=>{e.stopPropagation();if(zoom) zoom()};zmAtu(M)}M.f.querySelectorAll('.nv button[data-v]').forEach(b=>b.onclick=()=>{const v=Number(b.dataset.v),g=gs[gi],n=g.ids.length;let p=g.ids.indexOf(id)+v,h=gi;
  // grupos com volta (hemisférios da camada, ou grupo único) giram dentro de si; expedições seguem para a próxima/anterior
  if(p<0||p>=n){if(g.volta||gs.length<2) p=(p+n)%n;else{h=(gi+v+gs.length)%gs.length;p=v>0?0:gs[h].ids.length-1}}
  M.mexeu=1;abrir(gs[h].ids[p],h);const nb=M.f.querySelector('.nv button[data-v="'+b.dataset.v+'"]');if(nb) nb.focus()})}
function abreC(M,j,voa,gi){if(j<0) return abreR(M,-j-1,voa,gi);const {S,map}=M,c=S.cit[j];if(!c) return;if(map.getLayer('lin-sel')) map.setFilter('lin-sel',['==',['get','r'],-1]);S.aberto=-1;const f=caixaF(M);
  gi=qualG(S.gC,j,gi==null?S.gCi:gi);S.gCi=gi;
  const info=doPagina(M,c.n),tx=c.x||info.tx||'',mt=c.d||info.meta||'';let txc=tx;
  if(txc.length>280){const a=txc.slice(0,280);txc=a.slice(0,Math.max(a.lastIndexOf('. ')+1,a.lastIndexOf(' ')))+(a.lastIndexOf('. ')>150?'':'…')}
  let h='<button type="button" class="x" aria-label="'+esc(t('Fechar'))+'">×</button>';
  if(info.img) h+='<img src="'+esc(info.img)+'" alt="" loading="lazy">';
  if(info.alvo) h+='<div class="fguia"><a href="#" class="ir">'+esc(t('Ler na página'))+'</a></div>';
  h+='<div class="cp"><div class="kk"><i style="background:#fff;outline:2px solid #14181d"></i>'+esc(c.t==='cid'?(lo(S.cfg.tk)||t('Cidade')):(lo(S.cfg.kt)||t('Citado nesta página')))+'</div>'+
    '<h3>'+esc(c.n)+'</h3>'+(mt?'<div class="mt">'+esc(mt)+'</div>':'')+(txc?'<p>'+esc(txc)+'</p>':'')+
    '</div>';
  h+=navH(S.gC,gi,j);
  f.innerHTML=h;f.hidden=false;f.scrollTop=0;
  f.querySelector('.x').onclick=()=>fecha(M);
  const ir=f.querySelector('.ir');if(ir) ir.onclick=e=>{e.preventDefault();const vai=()=>{info.alvo.scrollIntoView({behavior:'smooth',block:'center'});info.alvo.animate&&info.alvo.animate([{outline:'2px solid #b90000',outlineOffset:'6px'},{outline:'2px solid rgba(185,0,0,0)',outlineOffset:'6px'}],{duration:2600})};if(M.fig.classList.contains('wmm-cheia')&&M.sai){M.sai(1);setTimeout(vai,450)}else vai()};
  navL(M,S.gC,gi,j,(k,g)=>abreC(M,k,true,g),()=>zmVai(M,c.xy));
  map.setFilter('mk-sel',['==',['id'],-1]);map.setFilter('ct-sel',['==',['id'],j]);
  if(voa){map.flyTo({center:c.xy,zoom:c.z?c.z:S.cfg.globo?M.zAt(c.xy[1])+Math.max(S.cfg.gzc==null?1.1:S.cfg.gzc,map.getZoom()-M.zAt(map.getCenter().lat)):Math.max(map.getZoom(),Math.min(9,(M.local&&M.local.zoom)||7)),padding:voaPara(M,c.xy),duration:1300,essential:true});radar(M,c.xy)}}

function abreR(M,ri,voa,gi){const {S,map}=M,cfg=S.cfg,l=(cfg.lin||[])[ri];if(!l) return;S.aberto=-1;const f=caixaF(M),id=-(ri+1);
  gi=qualG(S.gC,id,gi==null?S.gCi:gi);S.gCi=gi;const g=S.gC[gi]||{ids:[]};
  const nomes=g.ids.filter(x=>x>=0).map(x=>S.cit[x]&&S.cit[x].n).filter(Boolean);
  const tx=lo(l.d)||'',c=l.c||'#ff5a4a';
  let h='<button type="button" class="x" aria-label="'+esc(t('Fechar'))+'">×</button>';
  // v23: rota com perfil próprio (campo u) ganha a faixa 'Ver o perfil'
  if(l.u) h+='<div class="fguia"><a href="'+esc(/^\//.test(l.u)?PFX+l.u:l.u)+'">'+esc(t('Ver o perfil'))+'</a></div>';
  h+='<div class="cp"><div class="kk"><i style="background:'+esc(c)+';border-radius:2px;height:4px;width:18px;'+(l.t==='dash'?'background:repeating-linear-gradient(90deg,'+esc(c)+' 0 5px,transparent 5px 8px)':'')+'"></i>'+esc(t('Rota'))+'</div>'+
    '<h3>'+esc(lo(l.n)||lo(l.lg)||'')+'</h3>'+(tx?'<p>'+esc(tx)+'</p>':'')+
    (nomes.length?'<div class="mt">'+esc(t('Trechos'))+': '+esc(nomes.join(' → '))+'</div>':'')+'</div>';
  h+=navH(S.gC,gi,id);
  f.innerHTML=h;f.hidden=false;f.scrollTop=0;f.querySelector('.x').onclick=()=>fecha(M);
  navL(M,S.gC,gi,id,(k,gg)=>abreC(M,k,true,gg),()=>zmVai(M,null,l.p));
  map.setFilter('mk-sel',['==',['id'],-1]);if(map.getLayer('ct-sel')) map.setFilter('ct-sel',['==',['id'],-1]);if(map.getLayer('lin-sel')) map.setFilter('lin-sel',['==',['get','r'],ri]);
  if(voa){const c=camPara(M,l.p);if(c) map.flyTo({center:c.center,zoom:c.zoom,padding:voaPara(M),duration:1400,essential:true})}}

function abre(M,i,voa){const {S,map,box}=M,p=S.pts[i];if(!p) return;S.aberto=i;
  caixaF(M);if(map.getLayer('ct-sel')) map.setFilter('ct-sel',['==',['id'],-1]);
  const d=p.d,k=S.cfg.k,{meta,tx,ext}=textoFicha(k,d),gi=qualG(S.gP,i,S.gPi);S.gPi=gi;
  const pg=LUGPAG[slug(d.npt||d.n)];const aqui=p.eu;
  let h='<button type="button" class="x" aria-label="'+esc(t('Fechar'))+'">×</button>';
  if(d.foto) h+='<img src="'+esc(d.foto)+'" alt="" loading="lazy">'+(d.fa?'<div class="cap">'+esc(t('Foto:'))+' '+esc(d.fa)+(d.fl?', '+esc(d.fl):'')+(d.fp?' · <a href="'+esc(d.fp)+'" target="_blank" rel="noopener">Commons</a>':'')+'</div>':'');
  if(pg&&!aqui) h+='<div class="fguia"><a href="'+PFX+'/destinations/'+esc(pg)+'">'+esc(t('Ler o guia completo'))+'</a></div>';
  h+='<div class="cp"><div class="kk"><img src="'+icoURL(k)+'" alt="">'+esc(t(CAT[k][0]))+'</div>'+(aqui?'<span class="aq">'+esc(t('Esta página'))+'</span>':'')+
    '<h3>'+esc(d.n)+'</h3>'+(meta?'<div class="mt">'+esc(meta)+'</div>':'')+(d.al?avisoFicha(d.al):d.rg&&d.fazer?avisoFicha({d:d.rg,t:{[L]:d.fazer}},{pt:'Regras e riscos',en:'Rules and risks',es:'Reglas y riesgos',fr:'Règles et risques'}[L]):'')+(tx?'<p>'+esc(tx)+'</p>':'')+(ext?'<div class="mt">'+esc(ext)+'</div>':'')+
    '</div>';
  h+=navH(S.gP,gi,i);
  M.f.innerHTML=h;M.f.hidden=false;M.f.scrollTop=0;
  M.f.querySelector('.x').onclick=()=>fecha(M);
  navL(M,S.gP,gi,i,(j)=>abre(M,j,true),()=>zmVai(M,p.xy));
  map.setFilter('mk-sel',['==',['id'],i]);
  if(voa){const w=M.cont.clientWidth,est=box.classList.contains('estreito'),fh=0,fw=0;
    const pad=est?{top:20,bottom:Math.min(fh+16,M.cont.clientHeight*.6),left:20,right:20}:{top:20,bottom:20,left:76,right:28};
    const z=S.cfg.pol?M.zAt(p.xy[1])+Math.max(S.cfg.gzc==null?1.1:S.cfg.gzc,map.getZoom()-M.zAt(map.getCenter().lat)):Math.max(Math.min(5,Math.max(2,Math.log2(w/512*360/70))),map.getMinZoom()+0.3);
    map.flyTo({center:p.xy,zoom:z,padding:pad,duration:1500,essential:true});radar(M,p.xy)}}

// ---------- início: só carrega quando a seção chega perto da tela ----------
// tabela pt -> texto no idioma da página, montada uma vez a partir de todas as configs (CFG)
// v158: a tabela vem pronta em textos-<língua>-<versão>.json, e só quando falta mesmo algum texto
let TPT=null,PTX=null;
// duas tentativas, 15 s cada (60 s na tabela de textos, maior); a segunda não usa a cópia guardada no navegador
function baixa(nome,ms){const uma=o=>{const c=window.AbortController?new AbortController():null,r=c&&setTimeout(()=>c.abort(),ms||15000);if(c) o.signal=c.signal;
    return fetch(DADOS+nome+'.json',o).then(x=>{if(!x.ok) throw 0;return x.json()}).then(j=>{clearTimeout(r);if(!j||typeof j!=='object') throw 0;return j},e=>{clearTimeout(r);throw e})};
  return uma({}).catch(()=>new Promise(ok=>setTimeout(ok,1000)).then(()=>uma({cache:'reload'})))}
let PDD=null;const dadosPg=()=>PDD||(PDD=baixa(CHAVE+'-'+IDX[CHAVE]));
const textosL=()=>PTX||(PTX=Promise.all((TXT[L]||[]).map(v=>baixa('textos-'+L+'-'+v,60000))).then(ps=>{TPT=new Map();ps.forEach(p=>Object.entries(p).forEach(([a,b])=>{if(!TPT.has(a)) TPT.set(a,b)}))}));
const faltaL=v=>Array.isArray(v)?v.some(faltaL):!!v&&typeof v==='object'&&(typeof v.pt==='string'&&('en' in v||'es' in v)?!v[L]:Object.values(v).some(faltaL));
function completaIdioma(cfg){
  if(!TPT) TPT=new Map();
  const f=v=>{if(Array.isArray(v)) return v.map(f);if(v&&typeof v==='object'){if(typeof v.pt==='string'&&('en' in v||'es' in v)){if(!v[L]){const x=TPT.get(v.pt)||TPT.get(v.pt.trim());if(x) v[L]=x}return v}for(const k in v) v[k]=f(v[k]);return v}return v};
  return f(cfg);
}
const temGL=()=>{try{const c=document.createElement('canvas'),g=c.getContext('webgl2')||c.getContext('webgl');if(!g) return false;const x=g.getExtension('WEBGL_lose_context');if(x) x.loseContext();return true}catch(e){return false}};
// v83: o mapa não abriu. No lugar dele, a caixa com o aviso e o botão
function falha(fig,cfg){TROCA('');
  fig.querySelectorAll('.wmm-sr').forEach(e=>e.remove());
  if(!fig.classList.contains('wmm-espera')||fig.querySelector('.wmm-nao')) return;
  fig.classList.remove('wmm-espera');fig.classList.add('wmm-falha');
  // o botão da própria seção vem para dentro da caixa, para não haver dois iguais
  const sec=fig.closest('section')||fig.parentNode,vz=[...sec.querySelectorAll('a[href*="adventure-map"],a[href*="mapa-da-aventura"]')].find(a=>a.matches('.dw-btn')&&!fig.contains(a));
  const d=document.createElement('div');d.className='wmm-nao';const p=document.createElement('p');p.textContent=t('O mapa interativo não abriu neste aparelho.');
  const a=document.createElement('a');a.className='wmm-ir';a.textContent=vz?vz.textContent.trim():t('Explore o Mapa da aventura');
  let h=vz?vz.getAttribute('href'):'/world/adventure-map';if(PFX&&/^\/(world|mundo-was)\//.test(h)) h=PFX+h;const nm=cfg&&(cfg.p||(cfg.c&&cfg.c[2]));
  if(typeof nm==='string'&&nm&&!/lugar=/.test(h)) h+=(h.includes('?')?'&':'?')+'lugar='+slug(nm);
  a.href=h;d.append(p,a);fig.insertBefore(d,fig.firstChild);
  if(vz){const c=vz.parentNode;(c.matches('.dw-btns')&&c.children.length===1?c:vz).style.display='none'}
}
// 26/12 (regra do Alberto, 19h06): toda figura que vira o mapa da WAS espera com o quadro liso, em todas as línguas; o desenho não aparece nem antes nem se o mapa falhar.
// Figura que NÃO vira mapa da WAS (mapa histórico ou de referência, sem configuração) não entra em FIGS e continua à vista; se a linha de espera do rodapé a escondeu, volta aqui.
FIGS.forEach(f=>f.classList.add('wmm-espera'));document.querySelectorAll('figure.wmm-espera').forEach(f=>{if(!FIGS.includes(f)) f.classList.remove('wmm-espera')});
// cfg.esc (26/12): figura que o mapa da WAS substitui sai da página; se o mapa não abrir, volta
const TROCA=v=>{const c=cfgDe(0);if(c&&c.esc) document.querySelectorAll(c.esc).forEach(i=>{const g=i.closest('figure');if(g) g.style.display=v})};TROCA('none');
// v158: o arquivo da página não veio: a mesma caixa de quando o motor não vem
const daPagina=f=>{const c=cfgDe(f.__mmi);return !f.hasAttribute('data-mm')||!!(c&&c.px)};
let SEMD=0;function semDados(){if(SEMD) return;SEMD=1;TROCA('');const F=FIGS.filter(daPagina);
  if(typeof window.wasSemMapa==='function'&&F.length===FIGS.length) window.wasSemMapa();else F.forEach(f=>falha(f))}
function inicia(fig){
  // 05/12: data-mm da figura (CMS) vem sem o idioma da página: completa pelas configs do build (texto PT igual) e, se houver, pela config da página
  const vai=cfg=>{if(L==='pt'||!fig.hasAttribute('data-mm')||!faltaL(cfg)) return segue(fig,cfg);textosL().catch(()=>{}).then(()=>segue(fig,completaIdioma(cfg)))};
  if(!daPagina(fig)){let cfg;try{cfg=JSON.parse(fig.getAttribute('data-mm'))}catch(e){falha(fig);return}vai(cfg);return}
  if(temGL()) carregaML().catch(()=>{}); // o MapLibre vem junto com os dados, sem fila
  dadosPg().then(D=>vai(Array.isArray(D)?D[fig.__mmi]:fig.__mmi===0?D:null),semDados)}
function segue(fig,cfg){
   // v71: cfg.cap troca o texto da legenda do mapa (o crédito, em span, fica)
   if(cfg&&cfg.cap){try{const fc=fig.querySelector('figcaption'),tn=fc&&[...fc.childNodes].find(n=>n.nodeType===3&&n.textContent.trim());if(tn) tn.textContent=(typeof cfg.cap==='string'?cfg.cap:(cfg.cap[L]||cfg.cap.pt))+' '}catch(_){}}
  // 05/12: 6 destinos (Taiti, Bali, Marquesas, Nova Caledônia, Estreito de Torres, Cidade do Cabo) vieram com k 'M', que não existe; vale como Mergulho (G)
  if(cfg&&cfg.k==='M') cfg.k='G';
  if(!cfg||!cfg.k||!CAMF[cfg.k]||!temGL()){falha(fig,cfg);return}
  const M=MiniMapa(fig,cfg);
  // o botão "Ver no Mapa da aventura" da seção abre o mapa geral já no lugar
  const a=M.sec&&M.sec.querySelector('a[href*="mapa-da-aventura"]');if(a){const nm=cfg.p||(cfg.c&&cfg.c[2]);if(nm&&!/lugar=/.test(a.href)) a.href=a.getAttribute('href')+(a.getAttribute('href').includes('?')?'&':'?')+'lugar='+slug(nm)}
  carregaML().then(()=>{ if(!window.maplibregl||!maplibregl.Map) throw 0; montar(M)}).catch(()=>{M.box.remove();if(M.box.__fw) M.box.__fw.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}
const io=('IntersectionObserver' in window)?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);inicia(e.target)}}),{rootMargin:'400px 0px'}):null;
FIGS.forEach(f=>io?io.observe(f):inicia(f));
// v39 (27/11, pedido da página Rotas e caminhos): API para montar o mini mapa por código, sem figura fixa na página.
// WASmini.monta(figure, cfg) devolve {pronto, map, troca(cfg), destroi()}; cfg no mesmo formato das configs (k, pts, lin, tx, bb...)
window.WASmini={monta:function(fig,cfg){
  let M=null;const o={pronto:null,get map(){return M&&M.map},get M(){return M}};
  const tira=()=>{if(!M) return;const w=window.__wmm;if(w){const i=w.indexOf(M);if(i>=0) w.splice(i,1)}try{M.map&&M.map.remove()}catch(e){}M.box&&M.box.remove();fig.querySelectorAll('.wmm-sr,.wmm-key').forEach(e=>e.remove());fig.classList.remove('wmm-on');M=null};
  const faz=c=>{if(!c||!c.k||!CAMF[c.k]) c=Object.assign({},c,{k:'V'});M=MiniMapa(fig,c);const m0=M;o.pronto=carregaML().then(()=>{if(!window.maplibregl||!maplibregl.Map) throw 0;if(M===m0) montar(m0);return o}).catch(e=>{if(M===m0) tira();throw e});return o};
  o.troca=c=>{tira();return faz(c)};o.destroi=tira;
  return faz(cfg)}};
// pré-carrega os dados leves quando a página fica ociosa
})();
