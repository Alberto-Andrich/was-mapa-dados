/* outros-servicos-1.0.12 (25/12/2026, chat 77) = 1.0.11 + crédito das fotos dos cards em inglês e francês ("Photo"; saía "Foto"). Desfazer: voltar para outros-servicos-1.0.11.js. Nunca editar: fazer versão nova. */
/* outros-servicos-1.0.11 (24/12/2026, pedido do Alberto 20h18): = outros-servicos-1.0.10.js + o card da Burocracia passa a se chamar "Antes de embarcar". Gerado por ferramentas/burocracia/antes_de_embarcar.py. Desfazer: voltar para outros-servicos-1.0.10.js. */
/* outros-servicos-1.0.10 (23/12/2026, chat 73): = 1.0.9 + Para onde ir (/when-to-go), Calendário (/adventure-calendar) e Calculadoras (/adventure-calculators). Desfazer: 1.0.9. */
/* outros-servicos-1.0.9 (23/12/2026, chat 73): = 1.0.8 + Se eu não voltar (/trip-plan) e Listas de equipamento (/packing-lists). Desfazer: 1.0.8. */
/* outros-servicos-1.0.8 (23/12/2026, chat 73): = 1.0.7 + Resgate e emergência (/emergency-numbers) e foto no card da Saúde. Desfazer: 1.0.7. */
/* outros-servicos-1.0.7 (23/12/2026, chat 73, pedido do Alberto 12h03): = 1.0.6 + Saúde do viajante (/travel-health). Desfazer: voltar para 1.0.6. */
/* outros-servicos-1.0.6 (20/12/2026 23h44, pedido do Alberto 23h41): = 1.0.5 + foto no card da Burocracia de viagem (carimbos de passaporte, Jesse Edwards, CC BY 2.0, Wikimedia Commons; arquivo no Worker v1/leves-h) com crédito no canto. Desfazer: voltar para 1.0.5. */
/* outros-servicos-1.0.5 (20/12/2026 23h24, pedido do Alberto 23h23): = 1.0.4 + botão de cada card preso ao canto inferior direito do card (não mais a uma distância fixa do texto); cards da mesma linha com a mesma altura. Desfazer: voltar para 1.0.4. */
/* outros-servicos-1.0.4 (20/12/2026 23h14, chat "WAS Inicial 62", pedido do Alberto 23h14): = 1.0.3 + até 4 cards por linha (mais linhas quando houver mais serviços), coluna de 1440 px, cards centralizados; texto nunca sai do card (Radar cortava, Alerta encostava na borda): min-width 0, quebra de palavra, respiro de 22 px. Desfazer: voltar para 1.0.3. */
/* Outros serviços 1.0.3 (20/12/2026 23h08, chat "WAS Inicial 62", pedido do Alberto 23h08): = 1.0.2 + Plantão WAS (/news-now). Cada página de serviço mostra todos os outros: Plantão, Radar, Alerta e Burocracia. Desfazer: voltar o rodapé para 1.0.2. */
/* Outros serviços 1.0.2 (20/12/2026, chat 57): = 1.0.1 + endereços novos em inglês: /alerts e /travel-requirements (as fichas /travel-requirements-<país> contam como a Burocracia). Antes: 1.0.1. */
/* Outros serviços da WAS 1.0.1 (19/12/2026 23h57, Brasília): = 1.0.0 + Burocracia de viagem (/burocracia, ícone de passaporte, sem foto) e as fichas /burocracia-<país> contam como a própria Burocracia.
   Outros serviços da WAS 1.0.0 (18/12/2026 14h20, Brasília)
   Seção curta e chamativa no fim de cada página de serviço, com um card para cada um dos OUTROS serviços.
   Hoje: /radar mostra o Alerta WAS; /alerta-was mostra o Radar WAS. Para um serviço novo, basta um item a mais em SV.
   Entra antes da barra final de compartilhar (.wl-shb.wl-shp-f) ou, se ela não existir, antes do rodapé do site.
   Cor própria nos dois temas (vinho #6e1010), diferente do painel anterior (bege #e9e4d8 / #0d1117) e do seguinte
   (barra de compartilhar #f7f5f0 / #000), com a regra de 3 IDs para o tema não repintar.
   Desfazer: tirar a linha deste script do rodapé da página. */
(function () {
  if (window.__wasOutrosServ) return; window.__wasOutrosServ = 1; window.__wasOutrosServ103 = 1;
  var p = location.pathname, L = /^\/en(\/|$)/.test(p) ? 1 : /^\/es(\/|$)/.test(p) ? 2 : /^\/fr(\/|$)/.test(p) ? 3 : 0;
  var PRE = ['', '/en', '/es', '/fr'][L], rel = p.replace(/^\/(en|es|fr)(?=\/|$)/, '') || '/';
  var C = 'https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/';
  var ICO = {
    plantao: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="1.6" fill="currentColor"/><path d="M12 10.5 8.5 21M12 10.5l3.5 10.5M9.6 17.6h4.8M8.2 5.6a5.5 5.5 0 0 0 0 6.8M15.8 5.6a5.5 5.5 0 0 1 0 6.8M5.6 3.4a9 9 0 0 0 0 11.2M18.4 3.4a9 9 0 0 1 0 11.2"/></svg>',
    radar: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/><path d="M12 12 L19 5"/></svg>',
    alerta: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 L22 20 H2 Z"/><path d="M12 9.5 v5"/><circle cx="12" cy="17.3" r=".9" fill="currentColor"/></svg>',
    buro: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="2"/><circle cx="12" cy="10" r="3.6"/><path d="M8.4 10h7.2M12 6.4c-1.4 1.9-1.4 5.3 0 7.2M12 6.4c1.4 1.9 1.4 5.3 0 7.2M9 17h6"/></svg>',
    saude: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/><path d="M5.5 12H9l1.5-2.5 2.2 5L14.500 11l1 1h3"/></svg>',
    emerg: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.8"/><path d="M9.4 3.4l.9 5.200M14.600 3.400l-.9 5.200M9.400 20.600l.9-5.200M14.600 20.600l-.9-5.200"/></svg>',
    plano: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h10l4 4v14H5z"/><path d="M8.5 9h5M8.5 12.500h4"/><circle cx="15" cy="16" r="3.600"/><path d="M15 14v2l1.300 1"/></svg>',
    listas: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7V5.500a4 3 0 0 1 8 0V7"/><rect x="5" y="7" width="14" height="14" rx="3"/><path d="M9 14.500l2.200 2.200L15.500 12"/></svg>',
    quando: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/></svg>',
    calendario: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="5" width="16" height="16" rx="2"/><path d="M4 10h16M8.500 3v4M15.500 3v4"/><circle cx="12" cy="15.500" r="2" fill="currentColor"/></svg>',
    calc: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.500 20l6.500-12 4 6.500 2.200-3.500L21.500 20z"/><path d="M9 8V3.500l4 1.500-4 1.500"/></svg>'
  };
  var SV = [
    { k: 'plantao', path: '/news-now', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/plantao/img/efb79c180f-960.webp',
      n: ['Plantão WAS', 'WAS Newswire', 'Plantão WAS', 'Fil WAS'],
      t: ['Notícias de agora da exploração e da aventura', 'Breaking news from exploration and adventure', 'Noticias de ahora de la exploración y la aventura', 'L’actualité de l’exploration et de l’aventure'],
      d: ['As notícias do dia em exploração, oceanos, espaço, aventura, ciência e história, com resumo da WAS em 4 línguas e link para a fonte.', 'The day’s news in exploration, oceans, space, adventure, science and history, summarised by WAS in 4 languages with a link to the source.', 'Las noticias del día en exploración, océanos, espacio, aventura, ciencia e historia, con resumen de la WAS en 4 idiomas y enlace a la fuente.', 'L’actualité du jour en exploration, océans, espace, aventure, science et histoire, résumée par la WAS en 4 langues avec le lien vers la source.'],
      b: ['Abrir o Plantão WAS', 'Open WAS Newswire', 'Abrir el Plantão WAS', 'Ouvrir le Fil WAS'] },
    { k: 'radar', path: '/radar', img: C + '6b09937196f9d3645c8dd4ed_rdr-him-abertura.jpg',
      n: ['Radar WAS', 'WAS Radar', 'Radar WAS', 'Radar WAS'],
      t: ['Altos e baixos do mundo da aventura', 'Highs and lows of the adventure world', 'Altibajos del mundo de la aventura', 'Hauts et bas du monde de l’aventure'],
      d: ['Os assuntos do momento para quem viaja e explora: temporadas, regras, clima, fauna, custos e segurança.', 'What is changing now for those who travel and explore: seasons, rules, weather, wildlife, costs and safety.', 'Lo que está cambiando ahora para quien viaja y explora: temporadas, reglas, clima, fauna, costos y seguridad.', 'Ce qui change en ce moment pour ceux qui voyagent et explorent : saisons, règles, météo, faune, coûts et sécurité.'],
      b: ['Abrir o Radar WAS', 'Open WAS Radar', 'Abrir el Radar WAS', 'Ouvrir le Radar WAS'] },
    { k: 'alerta', path: '/alerts', img: C + '6b084c8f2f17e79e3b228df3_lugar-etna-iss-p-800.jpg',
      n: ['Alerta WAS', 'WAS Alert', 'Alerta WAS', 'Alerte WAS'],
      t: ['Onde ter cuidado extra antes de viajar', 'Where to take extra care before you travel', 'Dónde tener cuidado extra antes de viajar', 'Où redoubler de prudence avant de partir'],
      d: ['Guerras, avisos de viagem, desastres e epidemias, de fontes oficiais, atualizados a cada 3 horas.', 'Wars, travel advisories, disasters and epidemics, from official sources, updated every 3 hours.', 'Guerras, avisos de viaje, desastres y epidemias, de fuentes oficiales, actualizados cada 3 horas.', 'Guerres, avis aux voyageurs, catastrophes et épidémies, de sources officielles, mis à jour toutes les 3 heures.'],
      b: ['Abrir o Alerta WAS', 'Open WAS Alert', 'Abrir la Alerta WAS', 'Ouvrir l’Alerte WAS'] },
    { k: 'buro', path: '/travel-requirements', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Passport_stamps-ea265c69-1600.webp', cr: 'Foto: Jesse Edwards, CC BY 2.0 (Wikimedia Commons)',
      n: ['Antes de embarcar', 'Before you board', 'Antes de embarcar', 'Avant d’embarquer'],
      t: ['Visto, passaporte e regras de entrada em cada país e território', 'Visa, passport and entry rules for each country and territory', 'Visado, pasaporte y reglas de entrada en cada país y territorio', 'Visa, passeport et règles d’entrée dans chaque pays et territoire'],
      d: ['O que vale para o seu passaporte: validade, vacinas exigidas, seguro e formulários, com fonte oficial e data.', 'What applies to your passport: validity, required vaccinations, insurance and forms, with official source and date.', 'Lo que vale para tu pasaporte: validez, vacunas exigidas, seguro y formularios, con fuente oficial y fecha.', 'Ce qui vaut pour votre passeport : validité, vaccins exigés, assurance et formulaires, avec source officielle et date.'],
      b: ['Ver as regras de entrada', 'See the entry rules', 'Ver las reglas de entrada', 'Voir les règles d’entrée'] },
    { k: 'saude', path: '/travel-health', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Got_Water___12071031845_-97ed8fff-800.webp', cr: 'Foto: Arches National Park (NPS)',
      n: ['Saúde do viajante', 'Travel health', 'Salud del viajero', 'Santé du voyageur'],
      t: ['Vacinas, malária e guias de saúde para a aventura', 'Vaccines, malaria and health guides for adventure', 'Vacunas, malaria y guías de salud para la aventura', 'Vaccins, paludisme et guides santé pour l’aventure'],
      d: ['Febre amarela, malária e vacinas por país, com fonte oficial e data, e guias curtos de altitude, frio, calor, água e mergulho.', 'Yellow fever, malaria and vaccines by country, with official source and date, plus short guides to altitude, cold, heat, water and diving.', 'Fiebre amarilla, malaria y vacunas por país, con fuente oficial y fecha, y guías cortas de altitud, frío, calor, agua y buceo.', 'Fièvre jaune, paludisme et vaccins par pays, avec source officielle et date, et guides courts : altitude, froid, chaleur, eau et plongée.'],
      b: ['Abrir a Saúde do viajante', 'Open Travel health', 'Abrir la Salud del viajero', 'Ouvrir la Santé du voyageur'] },
    { k: 'emerg', path: '/emergency-numbers', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Helicopter_rescue_on_Dog_Mountain__29942070966_-31f369d4-800.webp', cr: 'Foto: David Abercrombie, CC BY-SA 2.0 (Wikimedia Commons)',
      n: ['Resgate e emergência', 'Rescue and emergency', 'Rescate y emergencia', 'Secours et urgences'],
      t: ['Para quem ligar em cada país', 'Who to call in each country', 'A quién llamar en cada país', 'Qui appeler dans chaque pays'],
      d: ['Polícia, ambulância, bombeiros e resgate por país, com fonte e data, e guias para pedir ajuda na montanha e no mar.', 'Police, ambulance, fire and rescue by country, with source and date, plus guides to calling for help in the mountains and at sea.', 'Policía, ambulancia, bomberos y rescate por país, con fuente y fecha, y guías para pedir ayuda en la montaña y en el mar.', 'Police, ambulance, pompiers et secours par pays, avec source et date, et des guides pour demander de l’aide en montagne et en mer.'],
      b: ['Abrir Resgate e emergência', 'Open Rescue and emergency', 'Abrir Rescate y emergencia', 'Ouvrir Secours et urgences'] },
    { k: 'plano', path: '/trip-plan', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Mt__Washburn_Dunraven_Pass_Trailhead__9321bafd-7544-4e97-9e0-34733b91-800.webp', cr: 'Foto: Diane Renkin, NPS',
      n: ['Se eu não voltar', 'If I’m not back', 'Si no vuelvo', 'Si je ne reviens pas'],
      t: ['O plano que diz quando e como pedir ajuda', 'The plan that says when and how to call for help', 'El plan que dice cuándo y cómo pedir ayuda', 'Le plan qui dit quand et comment appeler les secours'],
      d: ['Preencha para onde vai e quando volta, imprima e deixe com alguém de confiança. Nada sai do seu aparelho.', 'Write down where you are going and when you will be back, print it and leave it with someone you trust. Nothing leaves your device.', 'Escribe adónde vas y cuándo vuelves, imprímelo y déjaselo a alguien de confianza. Nada sale de tu dispositivo.', 'Notez où vous allez et quand vous rentrez, imprimez et confiez le plan à un proche. Rien ne quitte votre appareil.'],
      b: ['Fazer o meu plano', 'Make my plan', 'Hacer mi plan', 'Faire mon plan'] },
    { k: 'listas', path: '/packing-lists', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Woman_packing_backpack_before_a_hike__50730228403_-6318304f-800.webp', cr: 'Foto: Emily Hassell, NPS',
      n: ['Listas de equipamento', 'Packing lists', 'Listas de equipo', 'Listes d’équipement'],
      t: ['O que levar em cada aventura, e por quê', 'What to take on each adventure, and why', 'Qué llevar en cada aventura y por qué', 'Quoi emporter pour chaque aventure, et pourquoi'],
      d: ['Oito listas, da trilha de um dia à alta montanha, com o motivo de cada item. Marque o que já está na mochila.', 'Eight lists, from a day hike to high mountains, with the reason for each item. Tick off what is packed.', 'Ocho listas, de la caminata de un día a la alta montaña, con el motivo de cada cosa. Marca lo que ya está en la mochila.', 'Huit listes, de la randonnée d’un jour à la haute montagne, avec la raison de chaque objet. Cochez ce qui est dans le sac.'],
      b: ['Abrir as listas', 'Open the lists', 'Abrir las listas', 'Ouvrir les listes'] },
    { k: 'quando', path: '/when-to-go', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Autumn_at_Bohinj_lake-87540c01-800.webp', cr: 'Foto: Dreamy Pixel, CC BY 4.0 (Wikimedia Commons)',
      n: ['Para onde ir em cada mês', 'Where to go each month', 'Adónde ir cada mes', 'Où partir chaque mois'],
      t: ['A melhor época de mais de 400 lugares', 'The best season for more than 400 places', 'La mejor época de más de 400 lugares', 'La meilleure saison de plus de 400 lieux'],
      d: ['Escolha o mês e a região do mundo e veja os lugares que estão na melhor época, com o guia completo de cada um.', 'Choose the month and the part of the world and see which places are at their best, with a full guide to each one.', 'Elige el mes y la región del mundo y mira qué lugares están en su mejor época, con la guía completa de cada uno.', 'Choisissez le mois et la région du monde et découvrez les lieux à leur meilleure saison, avec le guide complet de chacun.'],
      b: ['Escolher o mês', 'Choose a month', 'Elegir el mes', 'Choisir le mois'] },
    { k: 'calendario', path: '/adventure-calendar', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/018_Human_looking_at_the_stars_during_Perseids_with_the_Milk-6c38cc78-800.webp', cr: 'Foto: Giles Laurent, CC BY-SA 4.0 (Wikimedia Commons)',
      n: ['Calendário 2027', '2027 calendar', 'Calendario 2027', 'Calendrier 2027'],
      t: ['Eclipses, corridas, regatas e festas', 'Eclipses, races, regattas and festivals', 'Eclipses, carreras, regatas y fiestas', 'Éclipses, courses, régates et fêtes'],
      d: ['Os eventos do ano para quem gosta de aventura, com data conferida, fonte e um botão para pôr na sua agenda.', 'The year’s events for people who love adventure, with checked dates, sources and a button to add them to your calendar.', 'Los eventos del año para quien ama la aventura, con fecha comprobada, fuente y un botón para añadirlos a tu agenda.', 'Les événements de l’année pour les amoureux d’aventure, avec dates vérifiées, sources et un bouton pour les ajouter à votre agenda.'],
      b: ['Abrir o calendário', 'Open the calendar', 'Abrir el calendario', 'Ouvrir le calendrier'] },
    { k: 'calc', path: '/adventure-calculators', img: 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/Hiking_to_Karthala_crater-e472e8a3-800.webp', cr: 'Foto: Rokaso, CC BY-SA 4.0 (Wikimedia Commons)',
      n: ['Calculadoras de aventura', 'Adventure calculators', 'Calculadoras de aventura', 'Calculatrices d’aventure'],
      t: ['Tempo de trilha, água e altitude', 'Hiking time, water and altitude', 'Tiempo de caminata, agua y altitud', 'Temps de marche, eau et altitude'],
      d: ['Quanto tempo leva a trilha, quanta água levar e quantas noites você precisa para se acostumar à altitude.', 'How long the hike will take, how much water to carry and how many nights you need to get used to the altitude.', 'Cuánto tarda la caminata, cuánta agua llevar y cuántas noches necesitas para acostumbrarte a la altitud.', 'Combien de temps dure la randonnée, combien d’eau emporter et combien de nuits il faut pour s’habituer à l’altitude.'],
      b: ['Fazer a conta', 'Do the sums', 'Hacer la cuenta', 'Faire le calcul'] }
  ];
  var T = {
    k: ['Serviços da WAS', 'WAS services', 'Servicios de la WAS', 'Services de la WAS'],
    h: ['Consulte também os outros serviços da WAS', 'Check out the other WAS services too', 'Consulta también los otros servicios de la WAS', 'Découvrez aussi les autres services de la WAS'],
    p: ['Informação com data e fonte para planejar a sua próxima aventura.', 'Dated, sourced information to plan your next adventure.', 'Información con fecha y fuente para planificar tu próxima aventura.', 'Des informations datées et sourcées pour préparer votre prochaine aventure.']
  };
  var atual = SV.filter(function (s) { return rel === s.path || rel.indexOf(s.path + '/') === 0 || rel.indexOf(s.path + '-') === 0; })[0];
  if (!atual) return;
  var outros = SV.filter(function (s) { return s !== atual; });
  if (!outros.length) return;

  var A = 'html:not(#os_x):not(#os_y):not(#os_z) ';
  var css = '' +
    A + '.os-sec{background:#6e1010!important;color:#fff!important;padding:56px 24px 60px;margin:0;font-family:Lato,system-ui,sans-serif;border-top:4px solid #b90000}' +
    A + '.os-sec *{box-sizing:border-box}' +
    A + '.os-in{max-width:1100px;margin:0 auto}' +
    A + '.os-k{font:700 12px/1 Montserrat,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#ffd7cc!important;margin:0 0 10px}' +
    A + '.os-h{font:700 clamp(24px,3.2vw,34px)/1.2 Montserrat,system-ui,sans-serif;color:#fff!important;margin:0 0 8px}' +
    A + '.os-p{font-size:17px;line-height:1.5;color:#f3e3df!important;margin:0 0 26px;max-width:640px}' +
    A + '.os-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}' +
    A + '.os-c{display:grid;grid-template-columns:1fr;background:#2a0707!important;border:1px solid rgba(255,255,255,.18);border-radius:8px;overflow:hidden;color:#fff!important;text-decoration:none!important;transition:transform .2s,box-shadow .2s}' +
    A + '.os-c:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(0,0,0,.35)}' +
    A + '.os-c:focus-visible{outline:3px solid #fff;outline-offset:3px}' +
    A + '.os-f{position:relative;aspect-ratio:16/9;background:#1a0505 center/cover no-repeat}' +
    A + '.os-i{position:absolute;left:14px;bottom:14px;width:48px;height:48px;border-radius:8px;background:#b90000!important;display:grid;place-items:center;box-shadow:0 4px 12px rgba(0,0,0,.4)}' +
    A + '.os-i svg{width:28px;height:28px;stroke:#fff;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;color:#fff}' +
    A + '.os-t{padding:18px 20px 20px;display:flex;flex-direction:column;gap:6px}' +
    A + '.os-n{font:700 22px/1.2 Montserrat,system-ui,sans-serif;color:#fff!important;margin:0}' +
    A + '.os-tg{font:700 12px/1.3 Montserrat,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#ffb8a8!important}' +
    A + '.os-d{font-size:16px;line-height:1.5;color:#ecdcd8!important;margin:2px 0 10px}' +
    A + '.os-b{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:5px;background:#fff!important;color:#6e1010!important;font:700 15px/1 Montserrat,system-ui,sans-serif}' +
    A + '.os-c:hover .os-b{background:#ffe9e3!important}' +
    '@media (min-width:760px){' + A + '.os-g.os-1{grid-template-columns:1fr}' + A + '.os-1 .os-c{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}' + A + '.os-1 .os-f{aspect-ratio:auto;min-height:250px}' + A + '.os-1 .os-t{justify-content:center;padding:28px 30px}}' +
    '@media (prefers-reduced-motion:reduce){' + A + '.os-c{transition:none}' + A + '.os-c:hover{transform:none}}';
  css += A + '.os-in{max-width:1440px}' + A + '.os-g{display:flex;flex-wrap:wrap;justify-content:center;gap:20px}' + A + '.os-g>.os-c{flex:0 1 calc((100% - 60px)/4);min-width:0;grid-template-columns:minmax(0,1fr)}' + A + '.os-t{min-width:0;padding:18px 22px 22px}' + A + '.os-n,' + A + '.os-tg,' + A + '.os-d{overflow-wrap:break-word;min-width:0;max-width:100%}' + A + '.os-b{max-width:100%;white-space:normal;line-height:1.2;padding:10px 16px}' + '@media (max-width:1099px){' + A + '.os-g>.os-c{flex-basis:calc((100% - 20px)/2)}}' + '@media (max-width:640px){' + A + '.os-g>.os-c{flex-basis:100%}}' + '@media (min-width:760px){' + A + '.os-g.os-1>.os-c{flex-basis:100%;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)}}';
  css += A + '.os-g>.os-c{display:flex;flex-direction:column}' + A + '.os-g>.os-c>.os-t{flex:1 1 auto}' + A + '.os-g>.os-c .os-d{margin-bottom:16px}' + A + '.os-g>.os-c .os-b{margin-top:auto;align-self:flex-end}' + '@media (min-width:760px){' + A + '.os-g.os-1>.os-c{display:grid}}';
  css += A + '.os-cr{position:absolute;right:8px;bottom:6px;font:400 10px/1.2 Lato,system-ui,sans-serif;color:#fff!important;background:rgba(0,0,0,.55);padding:2px 6px;border-radius:3px}';
  var st = document.createElement('style'); st.id = 'os-css'; st.textContent = css; (document.head || document.documentElement).appendChild(st);

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var sec = document.createElement('section');
  sec.className = 'os-sec'; sec.setAttribute('data-outros-servicos', '1.0.0'); sec.setAttribute('aria-labelledby', 'os-h');
  sec.innerHTML = '<div class="os-in"><p class="os-k">' + esc(T.k[L]) + '</p><h2 class="os-h" id="os-h">' + esc(T.h[L]) + '</h2><p class="os-p">' + esc(T.p[L]) + '</p>' +
    '<div class="os-g' + (outros.length === 1 ? ' os-1' : '') + '">' + outros.map(function (s) {
      return '<a class="os-c" href="' + PRE + s.path + '"><span class="os-f"' + (s.img ? ' style="background-image:url(\'' + s.img + '\')"' : ' style="background:linear-gradient(135deg,#8a1414,#3a0909)"') + '><span class="os-i">' + ICO[s.k] + '</span>' + (s.cr ? '<span class="os-cr">' + s.cr.replace(/^Foto: /, ['Foto: ', 'Photo: ', 'Foto: ', 'Photo\u00a0: '][L]) + '</span>' : '') + '</span>' +
        '<span class="os-t"><span class="os-tg">' + esc(s.t[L]) + '</span><span class="os-n">' + esc(s.n[L]) + '</span><span class="os-d">' + esc(s.d[L]) + '</span><span class="os-b">' + esc(s.b[L]) + ' <span aria-hidden="true">→</span></span></span></a>';
    }).join('') + '</div></div>';

  function lugar() {
    var sh = document.querySelector('.wl-shb.wl-shp-f');
    var ft = document.querySelector('footer,[role="contentinfo"]');
    var alvo = sh || (ft && ft.parentElement === document.body ? ft : null);
    if (alvo) { if (sec.nextElementSibling !== alvo) alvo.parentElement.insertBefore(sec, alvo); return !!sh; }
    if (!sec.parentElement) document.body.appendChild(sec);
    return false;
  }
  function go() {
    /* 1.0.3: espera o conteúdo principal da página de serviço ficar pronto (ficha da Burocracia, Plantão, Alerta), para a seção não aparecer primeiro e ser empurrada para baixo */
    var t0 = Date.now();
    (function espera() {
      var app = document.querySelector('[data-buro],[data-plantao="pagina"],[data-alerta="pagina"],[data-radar]');
      var pronto = !app || app.getBoundingClientRect().height > 500 || Date.now() - t0 > 7000;
      if (!pronto) { setTimeout(espera, 250); return; }
      segue();
    })();
  }
  function segue() {
    var ok = lugar(); if (ok) return;
    var t0 = Date.now(), mo = new MutationObserver(function () { if (lugar() || Date.now() - t0 > 8000) mo.disconnect(); });
    mo.observe(document.body, { childList: true });
    setTimeout(function () { mo.disconnect(); lugar(); }, 8000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
