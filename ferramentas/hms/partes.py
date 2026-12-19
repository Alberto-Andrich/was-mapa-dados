"""Grande reportagem "Navios da ciência: os HMS da Royal Navy a serviço do conhecimento" (19/12/2026), corpo em PT.
Uso: python3 partes.py -> /tmp/hn-parts.json e pt.html (cópia de referência).
Mesmo padrão da reportagem Astrofotografia (ferramentas/astrofoto/partes.py): seções dw-section / ds-sec-alt alternadas.
Infográficos: <div class="hn-slot" data-hn="..."></div>; fotos: <div class="hn-foto" data-f="..."></div>,
preenchidos por v1/hms/hms-1.0.0.js nas 4 línguas.
Sensibilidade (regra 10): as mortes de Pringle Stokes (1828) e de Robert FitzRoy (1865) aparecem sem a causa."""
import json, os

L = lambda href, txt: f'<a class="dw-link" href="{href}" rel="noopener">{txt}</a>'
P = lambda t: f'<p class="dw-p">{t}</p>'
H2 = lambda t: f'<h2 class="dw-h2">{t}</h2>'
SLOT = lambda k: f'<div class="hn-slot" data-hn="{k}"></div>'
FOTO = lambda k: f'<div class="hn-foto" data-f="{k}"></div>'
E = lambda s, t: L('/explorers/' + s, t)
D = lambda s, t: L('/destinations/' + s, t)
LT = lambda i, t: L('/sobre-a-was/linha-do-tempo#lt-' + i, t)

secs = []
def sec(id_, *corpo):
    cls = 'dw-section' if len(secs) % 2 == 0 else 'ds-sec-alt'
    secs.append(f'<div id="{id_}" class="{cls}"><div class="dw-wrap">' + ''.join(corpo) + '</div></div>')

nav = [('por-que', 'Por que a Marinha'), ('endeavour', 'Endeavour'), ('resolution', 'Resolution'), ('bounty', 'Bounty'),
       ('discovery', 'Discovery'), ('investigator', 'Investigator'), ('beagle', 'Beagle'), ('erebus', 'Erebus e Terror'),
       ('rattlesnake', 'Rattlesnake'), ('challenger', 'Challenger'), ('balanco', 'Acertos e fracassos'), ('legado', 'O legado')]

sec('inicio',
    '<p class="dw-cap mc-abertura-cap">Na abertura, o HMS Beagle no estreito de Magalhães, com o monte Sarmiento ao fundo, em desenho de R. T. Pritchett publicado em 1890. Domínio público, via ' + L('https://commons.wikimedia.org/wiki/File:PSM_V57_D097_Hms_beagle_in_the_straits_of_magellan.png', 'Wikimedia Commons') + '.</p>',
    '<div class="dw-kicker">Grande reportagem · Mundo WAS · Oceanos e ciência</div>',
    '<p class="dw-lead">Entre 1768 e 1876, navios de guerra britânicos trocaram parte dos canhões por microscópios, cronômetros, prensas de plantas e quilômetros de corda de sondagem. Levaram astrônomos, botânicos, pintores e um jovem de 22 anos chamado Charles Darwin. Mediram o céu, desenharam as costas do mundo, encheram museus e, numa viagem, desceram uma corda até mais de 8 mil metros de fundo.</p>',
    '<div class="dw-grid2"><div>',
    P('Esta reportagem acompanha dez dessas viagens, do ' + E('james-cook', 'James Cook') + ' do Endeavour ao Challenger que fundou a oceanografia. Mostra quem comandava, quem ia a bordo para estudar, por onde passaram, o que trouxeram e o que deu errado: motins, naufrágios, doenças, mortes e a parte sombria da história, a das terras tomadas em nome da Coroa.'),
    P('Os nomes de muitos desses navios continuam no mapa, em rios, estreitos, montanhas e vulcões, e voltaram ao espaço: três ônibus espaciais da NASA se chamaram Endeavour, Discovery e Challenger.'),
    '</div><div class="dw-facts">',
    '<div class="dw-fact-l">Período</div><div class="dw-fact-v">1768 a 1876</div>',
    '<div class="dw-fact-l">Viagens nesta reportagem</div><div class="dw-fact-v">10, com 9 navios principais</div>',
    '<div class="dw-fact-l">Passageiro mais famoso</div><div class="dw-fact-v">Charles Darwin, no Beagle (1831–1836)</div>',
    '<div class="dw-fact-l">Sondagem mais funda</div><div class="dw-fact-v">8.184 m, Challenger, fossa das Marianas, 1875</div>',
    '<div class="dw-fact-l">Maior tragédia</div><div class="dw-fact-v">Erebus e Terror: 129 homens perdidos no Ártico</div>',
    '</div></div>',
    '<div class="dw-stats">',
    '<div class="dw-stat"><div class="dw-stat-n">22</div><div class="dw-stat-t">cronômetros a bordo do Beagle</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">1773</div><div class="dw-stat-t">primeira travessia conhecida do Círculo Polar Antártico</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">~4.700</div><div class="dw-stat-t">espécies novas descritas a partir do Challenger</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">50</div><div class="dw-stat-t">volumes no relatório científico do Challenger</div></div>',
    '</div>',
    '<div class="dw-nav">' + ''.join(f'<a class="dw-nav-a" href="#{a}">{b}</a>' for a, b in nav) + '</div>')

sec('por-que', H2('Por que a Marinha levava cientistas'),
    P('No século 18, conhecimento era poder no mar. Saber a longitude exata, ter cartas náuticas confiáveis e conhecer ventos, correntes e portos decidia guerras e comércio. A Marinha Real britânica tinha os navios, os oficiais treinados em navegação e o dinheiro do Almirantado. A Royal Society, a academia de ciências de Londres, tinha as perguntas.'),
    P('O acordo funcionava assim: o navio fazia o levantamento hidrográfico, a missão principal, e abria espaço para um ou mais naturalistas, muitas vezes como passageiros sem posto, que pagavam parte das próprias despesas. Os nomes dos navios ganhavam o prefixo HMS, de <em>His</em> ou <em>Her Majesty\'s Ship</em>, navio de Sua Majestade.'),
    P('Nem toda viagem era pacífica nem desinteressada. Junto com plantas, rochas e medições, vinham reivindicações territoriais, rotas para o império e o primeiro contato, nem sempre bem-vindo, com povos que já viviam nas terras "descobertas".'),
    SLOT('linha'))

sec('endeavour', H2('Endeavour (1768–1771): Vênus, Taiti e a costa da Austrália'),
    P('O Endeavour nasceu carvoeiro, o Earl of Pembroke, lançado em Whitby em 1764. A Marinha o comprou em 1768 por ser largo, de fundo chato e capaz de levar muita carga. No comando, um tenente pouco conhecido, ' + E('james-cook', 'James Cook') + '. A bordo, o rico naturalista ' + E('joseph-banks', 'Joseph Banks') + ', de 25 anos, o botânico sueco Daniel Solander, aluno de Lineu, o astrônomo Charles Green e o desenhista Sydney Parkinson.'),
    P('O navio ' + LT('n480', 'partiu de Plymouth em agosto de 1768') + ', contornou o ' + D('cape-horn', 'cabo Horn') + ' e chegou ao ' + D('tahiti', 'Taiti') + ' a tempo de ' + LT('n752', 'observar o trânsito de Vênus em 3 de junho de 1769') + ', a passagem do planeta diante do Sol, usada para calcular a distância da Terra ao Sol. Ali embarcou o navegador taitiano ' + LT('lt-a14', 'Tupaia') + ', que ajudou a guiar o navio e a conversar com os maori.'),
    FOTO('endeavour'),
    P('Depois veio a missão secreta: procurar a suposta Terra Australis. Cook mapeou as duas ilhas da Nova Zelândia e, em ' + LT('n238', 'abril de 1770') + ', o Endeavour foi o primeiro navio europeu a chegar à costa leste da Austrália, na baía que Banks encheu de plantas e Cook chamou de Botany Bay. Em junho, ' + LT('n325', 'encalhou na Grande Barreira de Corais') + ' (' + D('great-barrier-reef-marine-park', 'veja o destino') + '): jogaram canhões ao mar e passaram semanas consertando o casco. Ali os europeus descreveram o canguru (' + L('/mishaps/cook-first-kangaroo', 'um perrengue à parte') + ').'),
    P('<strong>Resultado:</strong> cerca de 30 mil exemplares de plantas, quase mil desenhos de Parkinson e o mapa da Nova Zelândia e da costa leste australiana. <strong>O preço:</strong> depois da escala em Batávia (hoje Jacarta), a malária e a disenteria mataram boa parte da tripulação, incluindo Tupaia, Green e Parkinson. E a posse da costa australiana, declarada por Cook em agosto de 1770, abriu caminho à colonização que expulsou os povos aborígines.'),
    FOTO('endeavour-carta'))

sec('resolution', H2('Resolution e Adventure (1772–1775): o fim de um continente imaginário'),
    P('Na segunda viagem, Cook levou dois navios, o Resolution e o Adventure, este sob Tobias Furneaux. Banks desistiu por causa do espaço a bordo e foi trocado pelo naturalista alemão Johann Reinhold Forster e por seu filho Georg, de 17 anos. O astrônomo William Wales e o pintor William Hodges completavam a equipe.'),
    P('O Resolution levou o K1, um relógio de Larcum Kendall que copiava o H4 de ' + E('john-harrison', 'John Harrison') + '. Ele provou que um cronômetro marinho resolvia o problema da longitude. Em ' + LT('n32', '17 de janeiro de 1773') + ', o Resolution foi o primeiro navio conhecido a cruzar o Círculo Polar Antártico, e cruzou mais duas vezes, chegando a 71°10′ S sem ver terra. Conclusão de Cook: se havia um continente no sul, estava coberto de gelo e não valia a viagem.'),
    FOTO('resolution'),
    P('A viagem passou pelo ' + D('fiordland-national-park', 'estreito de Dusky, hoje no Fiordland') + ', pela ilha de Páscoa e pelas ' + D('marquesas-islands', 'Marquesas') + ', e ficou famosa também pela saúde: a dieta com chucrute e verduras frescas manteve o escorbuto longe da tripulação do Resolution.'),
    P('Na terceira viagem (1776–1780), o Resolution voltou com o Discovery, de Charles Clerke, em busca da Passagem Noroeste. Cook chegou ao Havaí em 1778, subiu até o estreito de Bering e o ' + D('alaska', 'Alasca') + ' e ' + LT('n88', 'foi morto no Havaí em 14 de fevereiro de 1779') + '. Clerke morreu meses depois, de tuberculose. Os navios voltaram sem achar a passagem.'))

sec('bounty', H2('Bounty (1787–1789): a missão da fruta-pão e o motim'),
    P('O Bounty tinha uma missão científica e econômica ao mesmo tempo: levar mudas de fruta-pão do Taiti para as Índias Ocidentais britânicas, como alimento barato para pessoas escravizadas nas plantações. O comandante, ' + E('william-bligh', 'William Bligh') + ', tinha sido mestre de navegação de Cook. O jardineiro David Nelson, veterano da terceira viagem de Cook, cuidava das plantas.'),
    P('Depois de cinco meses no Taiti, com mais de mil mudas a bordo, ' + LT('n236', 'parte da tripulação se amotinou em 28 de abril de 1789') + ', liderada por Fletcher Christian. Bligh e 18 homens foram postos num bote de 7 metros. Ele os levou por cerca de 6.700 quilômetros até o ' + LT('n332', 'Timor') + ', em 47 dias, uma das maiores façanhas de navegação da história (' + L('/mishaps/bligh-open-boat-timor', 'leia o perrengue') + '). Os amotinados acabaram em ' + L('/accidental-discoveries/pitcairn-mutiny', 'Pitcairn') + ', onde queimaram o navio em 1790.'),
    FOTO('bounty'),
    P('<strong>Resultado:</strong> a primeira missão fracassou. Bligh voltou ao Taiti com o HMS Providence (1791–1793) e entregou as mudas na Jamaica e em São Vicente. A fruta-pão pegou, mas por muito tempo foi pouco comida pelas pessoas a quem se destinava.'))

sec('discovery', H2('Discovery (1791–1795): a costa noroeste da América, palmo a palmo'),
    P(E('george-vancouver', 'George Vancouver') + ' tinha navegado com Cook nas viagens do Resolution e do Discovery. Em 1791 recebeu o comando de um novo Discovery, acompanhado do Chatham, para mapear a costa do Pacífico da América do Norte e negociar com a Espanha a crise de Nootka. A bordo ia o cirurgião e botânico escocês Archibald Menzies.'),
    P('Foram quatro anos de levantamento em barcos a remo, enseada por enseada, do atual Oregon ao ' + D('alaska', 'Alasca') + '. Vancouver ' + LT('n311', 'reivindicou para a Grã-Bretanha') + ' a região do estreito de Puget em 1792 e mostrou que a Passagem Noroeste não começava por ali. Menzies levou para a Europa sementes e descrições de árvores como o abeto-de-douglas e a araucária-do-chile, que ele trouxe da escala no Chile.'),
    FOTO('discovery'),
    P('<strong>O lado difícil:</strong> o Discovery encalhou em 1792 no estreito da Rainha Carlota e só saiu com a maré. Vancouver brigou com Menzies e com oficiais, voltou doente e morreu em 1798, antes de terminar o relato da viagem, que o irmão completou.'))

sec('investigator', H2('Investigator (1801–1803): a primeira volta à Austrália'),
    P('Matthew Flinders, que tinha sido aspirante de Bligh no Providence, recebeu em 1801 um navio velho rebatizado de Investigator e a missão de mapear todo o litoral da Nova Holanda. Banks escolheu a equipe científica: o botânico escocês Robert Brown, o pintor de plantas austríaco Ferdinand Bauer e o paisagista William Westall.'),
    P('Entre 1801 e 1803 o Investigator fez a primeira volta completa da Austrália, provando que era uma só terra. Brown coletou milhares de plantas, boa parte desconhecida da ciência, e Bauer fez desenhos de precisão rara. Anos depois, em 1827, Brown descreveu ao microscópio o movimento aleatório de partículas na água, hoje chamado movimento browniano.'),
    P('<strong>Os fracassos:</strong> o casco estava tão podre que a viagem teve de ser encurtada. Flinders voltava para casa quando parou na ilha Maurício, então francesa, em 1803, e ficou detido por seis anos e meio. Morreu em ' + LT('n402', 'julho de 1814') + ', um dia depois de publicado o livro em que defendia o nome "Austrália".'))

sec('beagle', H2('Beagle (1826–1843): o navio de Darwin, de FitzRoy e da Austrália'),
    P('O Beagle foi ' + LT('n262', 'lançado em 1820') + ' como um pequeno brigue de guerra de 10 canhões e acabou transformado em navio de levantamento. Na ' + LT('n285', 'primeira viagem (1826–1830)') + ', fez a costa sul da América do Sul junto com o Adventure, de Phillip Parker King. O comandante do Beagle, Pringle Stokes, morreu durante a viagem, em 1828, e o comando passou a um aristocrata de 23 anos, ' + E('robert-fitzroy', 'Robert FitzRoy') + '. Na Terra do Fogo, FitzRoy levou quatro fueguinos para a Inglaterra; um morreu de varíola.'),
    FOTO('fitzroy'),
    P('Para a ' + LT('n727', 'segunda viagem, que partiu de Plymouth em 27 de dezembro de 1831') + ', FitzRoy quis um cavalheiro naturalista como companhia. O escolhido foi ' + E('charles-darwin', 'Charles Darwin') + ', de 22 anos, recém-formado em Cambridge e destinado a ser pastor. A viagem, prevista para dois anos, durou quase cinco. O Beagle levava 22 cronômetros para medir a longitude em volta do mundo.'),
    FOTO('darwin'),
    P('O Brasil entrou cedo na rota: ' + D('fernando-de-noronha-marine-national-park', 'Fernando de Noronha') + ', ' + D('salvador', 'Salvador') + ', onde Darwin viu a floresta tropical pela primeira vez e se revoltou com a escravidão, os ' + D('abrolhos-marine-national-park', 'Abrolhos') + ', cujos recifes o Beagle sondou, e o Rio de Janeiro. Depois vieram fósseis de mamíferos gigantes na Argentina, a Terra do Fogo (' + D('ushuaia', 'Ushuaia') + ' fica no canal que leva o nome do navio), o terremoto de 1835 no Chile e, a partir de ' + LT('n521', '15 de setembro de 1835') + ', as ' + D('galapagos-national-park', 'ilhas Galápagos') + ' (' + L('/accidental-discoveries/galapagos-detour', 'o desvio que mudou a biologia') + ').'),
    SLOT('rota-beagle'),
    FOTO('beagle-praia'),
    P('O Beagle ' + LT('n554', 'chegou a Falmouth em 2 de outubro de 1836') + '. Das notas, fósseis, aves e tartarugas, Darwin tirou primeiro uma teoria sobre a formação dos atóis de coral e, ' + LT('n661', '23 anos depois, A origem das espécies') + '. FitzRoy virou governador da Nova Zelândia e pioneiro da previsão do tempo (' + L('/mundo-was/previsao-do-tempo', 'veja a reportagem') + '); morreu em 1865. Na terceira viagem (1837–1843), o Beagle mapeou a costa da Austrália sob John Clements Wickham e John Lort Stokes, que batizou o porto de Darwin em homenagem ao antigo companheiro de bordo.'))

sec('erebus', H2('Erebus e Terror (1839–1848): do gelo da Antártica ao silêncio do Ártico'),
    P('Dois navios-bomba, de casco reforçado para aguentar o recuo de morteiros, eram ideais para o gelo. Em 1839, ' + E('james-clark-ross', 'James Clark Ross') + ' partiu com o Erebus e o Terror (este sob Francis Crozier) para medir o magnetismo da Terra no hemisfério sul. A bordo, como cirurgião assistente e botânico, ia Joseph Dalton Hooker, de 22 anos.'),
    P('Em janeiro de 1841 ' + LT('x-jcross', 'a expedição entrou no mar que hoje leva o nome de Ross') + ', avistou a Terra de Vitória, os vulcões que batizou de Erebus e Terror e uma parede de gelo de dezenas de metros, a atual plataforma de gelo de Ross. Em fevereiro de 1842 chegou a 78°10′ S, recorde que durou quase 60 anos. Hooker publicou a <em>Flora Antarctica</em> e virou um dos maiores botânicos do século e amigo próximo de Darwin (' + L('/mundo-was/antarctica', 'leia a reportagem sobre a Antártica') + ').'),
    FOTO('erebus-antartica'),
    FOTO('flora'),
    P('Em ' + LT('n279', 'maio de 1845') + ', os mesmos navios partiram com ' + E('john-franklin', 'John Franklin') + ' para atravessar a Passagem Noroeste. Ficaram presos no gelo perto da ilha do Rei Guilherme, Franklin morreu em 1847 e nenhum dos 129 homens voltou. As buscas, financiadas em boa parte por ' + E('jane-franklin', 'Jane Franklin') + ', mapearam o Ártico canadense. O Erebus foi ' + LT('n495', 'encontrado em 2014') + ' e o Terror em 2016 (' + L('/accidental-discoveries/hms-terror-mast', 'a descoberta') + ').'),
    FOTO('erebus-gelo'))

sec('rattlesnake', H2('Rattlesnake (1846–1850): Huxley, as águas-vivas e a Grande Barreira'),
    P('O capitão Owen Stanley, filho de bispo e interessado em ciência, levou o Rattlesnake para mapear a passagem interna da Grande Barreira de Corais, o ' + D('torres-strait', 'estreito de Torres') + ' e a costa sudeste da Nova Guiné. O cirurgião assistente era Thomas Henry Huxley, de 21 anos.'),
    P('Sem posto de naturalista, Huxley estudou por conta própria as águas-vivas e outros animais do plâncton com um microscópio num canto do navio. Os artigos que mandou para Londres lhe deram, aos 26 anos, a entrada na Royal Society. Anos depois ele ficaria conhecido como "o buldogue de Darwin", o maior defensor público da evolução. Na viagem, Huxley conheceu em Sydney Henrietta Heathorn, com quem se casou.'),
    FOTO('rattlesnake'),
    P('<strong>O fim triste:</strong> Owen Stanley, exausto e doente, morreu a bordo em Sydney em março de 1850, aos 38 anos. A cordilheira principal da Nova Guiné leva o nome dele.'))

sec('challenger', H2('Challenger (1872–1876): a viagem que fundou a oceanografia'),
    P('Até meados do século 19, muitos cientistas achavam que abaixo de algumas centenas de metros o oceano era morto. Para tirar a dúvida, a Royal Society e o governo britânico transformaram uma corveta a vapor, o HMS Challenger: tiraram quase todos os canhões e montaram laboratórios de química e de história natural, guinchos e mais de 200 quilômetros de corda de cânhamo.'),
    P('O Challenger ' + LT('n714', 'partiu de Portsmouth em 21 de dezembro de 1872') + ', comandado por George Nares (depois por Frank Tourle Thomson), com o escocês Charles Wyville Thomson como chefe científico e John Murray entre os naturalistas. Em três anos e meio percorreu cerca de 127.600 quilômetros, cruzou o Círculo Polar Antártico e voltou em maio de 1876.'),
    FOTO('challenger'),
    SLOT('challenger-numeros'),
    P('Em 23 de março de 1875, perto de Guam, a corda de sondagem desceu 4.475 braças, 8.184 metros: era a fossa das Marianas, e o ponto mais fundo hoje se chama Challenger Deep. A expedição achou vida em todas as profundidades, mapeou a dorsal do meio do Atlântico, recolheu nódulos de manganês do fundo e desmontou o "Bathybius", uma suposta gosma primordial que era, na verdade, um precipitado químico do álcool usado para conservar as amostras.'),
    FOTO('challenger-rede'),
    P('O relatório final saiu entre 1880 e 1895, em 50 volumes e cerca de 29.500 páginas, editado por Murray depois da morte de Wyville Thomson, em 1882. Houve mortes na viagem, entre elas a do jovem naturalista alemão Rudolf von Willemoes-Suhm, sepultado no mar em 1875.'),
    FOTO('challenger-rota'))

sec('balanco', H2('Acertos e fracassos, lado a lado'),
    P('Cada viagem teve ganhos para a ciência e custos humanos. O quadro abaixo junta os dois lados, com os capitães e os cientistas de cada navio e a idade de cada um na partida. Chama a atenção como os naturalistas eram jovens: Darwin, Hooker e Huxley tinham entre 21 e 22 anos.'),
    SLOT('navios'),
    SLOT('idades'),
    SLOT('balanco'),
    P('<strong>Números que dependem do critério:</strong> o total de espécies novas do Challenger aparece como "cerca de 4.700" na maior parte das fontes, mas há quem diga "mais de 4.500" ou "quase 5 mil", conforme o que se conta como espécie nova e até que ano. O número de sondagens também varia: 492 sondagens de profundidade na contagem mais citada, 374 na contagem do Museu Marítimo de Greenwich, que considera só as sondagens oficiais em águas profundas.'))

sec('legado', H2('O legado: nomes no mapa e no espaço'),
    P('Essas viagens criaram um jeito de fazer ciência: o naturalista embarcado, as coleções levadas para museus como o Museu de História Natural de Londres e o Jardim Botânico de Kew, e redes de cientistas que se conheceram a bordo. Darwin, Hooker e Huxley, todos veteranos de navios da Marinha, formaram o núcleo que defendeu a teoria da evolução.'),
    P('Os nomes ficaram no mapa: o rio Endeavour, o canal de Beagle, o porto de Darwin, o mar de Ross, os montes Erebus e Terror, a cordilheira de Flinders e a fossa Challenger. E foram para o espaço: os ônibus espaciais Endeavour, Discovery e Challenger, este último ' + LT('n55', 'destruído em 1986') + ', homenagearam os navios. Há réplicas navegáveis do Endeavour, em Sydney, e de um Bounty, que afundou em 2012.'),
    P('Também ficou a outra conta. As expedições abriram caminho para a ocupação de terras de povos indígenas, levaram doenças e, às vezes, levaram as próprias pessoas, como os fueguinos de FitzRoy. Hoje museus da Austrália, da Nova Zelândia e do Reino Unido discutem a devolução de objetos e restos humanos recolhidos naquelas viagens. Conhecer essa história inteira, com o que deu certo e o que deu errado, é parte do legado. Veja datas como essas no ' + L('/on-this-day', 'Neste dia') + ' e na ' + L('/sobre-a-was/linha-do-tempo', 'Linha do tempo') + '.'))

src = [
    ('https://www.rmg.co.uk/stories/maritime-history/hms-challenger-expedition-oceanography-trailblazer', 'Royal Museums Greenwich: a expedição do Challenger'),
    ('https://www.noc.ac.uk/who-we-are/our-history/the-challenger-expedition', 'National Oceanography Centre: a expedição do Challenger em números'),
    ('https://en.wikipedia.org/wiki/Challenger_expedition', 'Wikipédia: Challenger expedition'),
    ('https://en.wikipedia.org/wiki/HMS_Endeavour', 'Wikipédia: HMS Endeavour'),
    ('https://en.wikipedia.org/wiki/HMS_Resolution_(1771)', 'Wikipédia: HMS Resolution (1771)'),
    ('https://en.wikipedia.org/wiki/HMS_Bounty', 'Wikipédia: HMS Bounty'),
    ('https://en.wikipedia.org/wiki/HMS_Discovery_(1789)', 'Wikipédia: HMS Discovery (1789)'),
    ('https://en.wikipedia.org/wiki/HMS_Investigator_(1798)', 'Wikipédia: HMS Investigator (1798)'),
    ('https://en.wikipedia.org/wiki/Second_voyage_of_HMS_Beagle', 'Wikipédia: Second voyage of HMS Beagle'),
    ('https://en.wikipedia.org/wiki/Ross_expedition', 'Wikipédia: Ross expedition'),
    ('https://en.wikipedia.org/wiki/HMS_Rattlesnake_(1822)', 'Wikipédia: HMS Rattlesnake (1822)'),
    ('https://www.darwinproject.ac.uk/', 'Darwin Correspondence Project, Universidade de Cambridge'),
]
sec('creditos', H2('Fontes e créditos'),
    P('Texto e infográficos: World Adventure Society, dezembro de 2026, a partir de apuração do Conselho Editorial, conferida em 19/12/2026 nas fontes abaixo. Idades calculadas pelas datas de nascimento e de partida. Fotos de domínio público, com o crédito de cada autor, via Wikimedia Commons.'),
    ''.join(f'<p class="dw-small">{L(h, t)}</p>' for h, t in src))

d = os.path.dirname(os.path.abspath(__file__))
json.dump(secs, open('/tmp/hn-parts.json', 'w'), ensure_ascii=False)
open(os.path.join(d, 'pt.html'), 'w').write('<div class="hn-corpo">' + ''.join(secs) + '</div>')
print(len(secs), sum(len(s) for s in secs))
