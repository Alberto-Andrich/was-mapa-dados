"""Reportagem Astrofotografia — corpo em PT (seções para o data_whtml_builder).
Uso: python3 partes.py  -> /tmp/af-parts.json e pt.html (cópia de referência).
Seções alternam dw-section / ds-sec-alt, como a reportagem Auroras.
Infográficos: <div class="af-slot" data-af="..."></div> preenchidos por v1/astrofoto/astrofoto-1.0.0.js
Fotos: <div class="af-foto" data-f="..."></div> preenchidas pelo mesmo arquivo (licença livre, legendas nas 4 línguas)."""
import json, os

L = lambda href, txt: f'<a class="dw-link" href="{href}" rel="noopener">{txt}</a>'
P = lambda t: f'<p class="dw-p">{t}</p>'
H2 = lambda t: f'<h2 class="dw-h2">{t}</h2>'
SLOT = lambda k: f'<div class="af-slot" data-af="{k}"></div>'
FOTO = lambda k: f'<div class="af-foto" data-f="{k}"></div>'

secs = []
def sec(id_, *corpo):
    cls = 'dw-section' if len(secs) % 2 == 0 else 'ds-sec-alt'
    secs.append(f'<div id="{id_}" class="{cls}"><div class="dw-wrap">' + ''.join(corpo) + '</div></div>')

nav = [('o-que-e', 'O que é'), ('historia', 'A história'), ('luz', 'Por que a câmera vê mais'), ('ceu', 'O céu escuro'),
       ('quando', 'Quando fotografar'), ('exposicao', 'Quanto tempo expor'), ('ajustes', 'Os ajustes'),
       ('empilhar', 'Empilhar fotos'), ('rastros', 'Rastros de estrelas'), ('equipamento', 'Do celular ao telescópio'),
       ('onde', 'Onde fotografar'), ('mitos', 'Mitos e dúvidas')]

sec('inicio',
    '<p class="dw-cap mc-abertura-cap">Na abertura, a Via Láctea num panorama de 360 graus do céu inteiro, do polo sul ao polo norte celeste. Foto: ESO/S. Brunier, CC BY 4.0, via ' + L('https://commons.wikimedia.org/wiki/File:ESO_-_Milky_Way.jpg', 'Wikimedia Commons') + '.</p>',
    '<div class="dw-kicker">Grande reportagem · Mundo WAS · Céu e ciência</div>',
    '<p class="dw-lead">Numa noite sem lua, longe da cidade, o céu parece cheio. Mas o olho humano vê só uma parte do que está lá em cima. Uma câmera comum, presa num tripé e com o obturador aberto por vinte segundos, mostra a Via Láctea com nuvens escuras, cores e milhares de estrelas que ninguém ali enxergou. A astrofotografia é isso: juntar luz por mais tempo do que o olho consegue, para revelar o céu que sempre esteve ali.</p>',
    '<div class="dw-grid2"><div>',
    P('Ela começou quase junto com a própria fotografia, em 1839, e hoje cabe no bolso: muitos celulares já têm um modo noturno capaz de registrar estrelas. No meio do caminho há regras simples, como a dos 500, números que ajudam a escolher a noite, como a escala de Bortle, e truques que parecem mágica, como empilhar dezenas de fotos para apagar o ruído.'),
    P('Esta reportagem conta essa história, explica por que a câmera vê mais do que o olho e mostra, passo a passo, como escolher o lugar, a noite e os ajustes. Tem uma calculadora para saber quanto tempo expor sem que as estrelas virem riscos e um mapa do que se vê em cada tipo de céu.'),
    P('No fim, há um guia de equipamento, do celular ao telescópio, e uma lista de lugares de céu escuro, incluindo o primeiro parque de céu escuro certificado da América Latina, no estado do Rio de Janeiro.'),
    '</div><div class="dw-facts">',
    '<div class="dw-fact-l">Primeira foto da Lua</div><div class="dw-fact-v">1840, por John William Draper</div>',
    '<div class="dw-fact-l">Primeira foto de uma nebulosa</div><div class="dw-fact-v">1880, Órion, por Henry Draper</div>',
    '<div class="dw-fact-l">Regra dos 500</div><div class="dw-fact-v">500 ÷ distância focal = segundos máximos</div>',
    '<div class="dw-fact-l">Escala de Bortle</div><div class="dw-fact-v">de 1 (céu excelente) a 9 (centro de cidade)</div>',
    '<div class="dw-fact-l">Brilho do céu noturno</div><div class="dw-fact-v">cresceu cerca de 9,6% ao ano de 2011 a 2022</div>',
    '</div></div>',
    '<div class="dw-stats">',
    '<div class="dw-stat"><div class="dw-stat-n">20 s</div><div class="dw-stat-t">bastam, a 24 mm, para registrar a Via Láctea</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">15°</div><div class="dw-stat-t">por hora: quanto o céu gira sobre nós</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">×2</div><div class="dw-stat-t">menos ruído ao empilhar 4 fotos</div></div>',
    '<div class="dw-stat"><div class="dw-stat-n">±5</div><div class="dw-stat-t">dias em volta da lua nova: as melhores noites</div></div>',
    '</div>',
    '<div class="dw-nav">' + ''.join(f'<a class="dw-nav-a" href="#{a}">{b}</a>' for a, b in nav) + '</div>')

sec('o-que-e', H2('O que é astrofotografia'),
    P('Astrofotografia é qualquer fotografia do céu: da Lua cheia nascendo atrás de uma montanha a uma galáxia a milhões de anos-luz, registrada com horas de exposição. Na prática, ela se divide em algumas famílias, cada uma com seu equipamento e sua técnica.'),
    P('A mais popular é a <strong>paisagem noturna</strong>: a Via Láctea sobre uma árvore, uma serra ou o mar, feita com câmera, lente grande-angular e tripé. Depois vêm os <strong>rastros de estrelas</strong>, em que o giro da Terra transforma cada estrela num arco de luz. A <strong>Lua e os planetas</strong> são alvos brilhantes, que pedem pouca exposição e muito aumento. E o <strong>céu profundo</strong>, com nebulosas e galáxias, exige montagens que acompanham o movimento do céu e muitas horas de luz somada.'),
    SLOT('tipos'),
    P('Há ainda o Sol, um caso à parte: fotografá-lo exige filtro solar próprio, colocado na frente da lente ou do telescópio. Nunca se deve apontar câmera, binóculo ou telescópio para o Sol sem esse filtro, nem olhar por eles: a luz concentrada queima o sensor e pode cegar.'))

sec('historia', H2('Uma história quase tão longa quanto a da fotografia'),
    P('A fotografia foi apresentada ao mundo em 1839, e no mesmo ano o francês Louis Daguerre, inventor do daguerreótipo, tentou fotografar a Lua. É a primeira tentativa conhecida. O resultado não sobreviveu.'),
    P('Quem conseguiu foi o químico e médico John William Draper, professor da Universidade de Nova York. Do telhado do seu observatório, com um telescópio refletor de 5 polegadas e cerca de 20 minutos de exposição, ele registrou a Lua num daguerreótipo e anunciou o feito em 23 de março de 1840, numa reunião do Liceu de História Natural de Nova York. A data da foto em si depende da fonte: a maior parte dá o mesmo 23 de março; um levantamento da Universidade de Nova York sobre as cópias da imagem sugere que a placa foi feita, provavelmente, em 26 de março.'),
    FOTO('draper-lua'),
    P('Em 1845, os franceses Léon Foucault e Hippolyte Fizeau fotografaram o Sol. E em 30 de setembro de 1880, Henry Draper, filho de John, fez com uma placa seca e 51 minutos de exposição a primeira fotografia de uma nebulosa, a de Órion. Dois anos depois, voltou a ela com 137 minutos e registrou estrelas que nenhum olho via. Em 1883, o inglês Andrew Ainslie Common ganhou a medalha de ouro da Real Sociedade Astronômica por outra foto de Órion.'),
    FOTO('draper-orion'),
    P('Daí em diante, a fotografia virou o principal instrumento da astronomia: placas de vidro guardaram o céu por mais de um século. Os sensores digitais mudaram tudo de novo no fim do século 20. Hoje, o Telescópio Espacial Hubble, lançado em 1990, e o James Webb, lançado em 25 de dezembro de 2021, fazem as imagens mais famosas do universo. E um fotógrafo amador, com equipamento de alguns milhares de reais, consegue registrar a Nebulosa de Órion com mais detalhe do que Henry Draper jamais viu.'),
    FOTO('orion-hubble'),
    SLOT('linha'))

sec('luz', H2('Por que a câmera vê mais do que o olho'),
    P('O olho humano não guarda luz: ele forma uma imagem nova a cada instante. Por isso, mesmo depois de vinte ou trinta minutos no escuro, com a pupila bem aberta, ele tem um limite. Num céu excelente, uma pessoa de boa visão chega a ver estrelas de magnitude 7,6 a 8,0, com esforço. Abaixo disso, o céu é só escuridão.'),
    P('O sensor da câmera funciona de outro jeito. Enquanto o obturador fica aberto, cada pixel vai somando os fótons que chegam. Vinte segundos de exposição são vinte segundos de luz acumulada; uma hora de fotos somadas é uma hora de luz. É por isso que a câmera revela cores que o olho não registra no escuro: no escuro, o olho usa células que quase não distinguem cor, e a câmera não tem esse limite.'),
    SLOT('olho-camera'),
    P('Há um preço: junto com a luz das estrelas, o sensor também registra ruído, uma granulação aleatória que cresce com o calor e com a sensibilidade usada. Boa parte da técnica da astrofotografia serve para separar o sinal, que é a luz do céu, desse ruído.'))

sec('ceu', H2('O céu escuro, cada vez mais raro'),
    P('O maior inimigo da astrofotografia não é a falta de equipamento, é a luz das cidades. A luz que escapa para cima se espalha no ar e acende o céu inteiro, num brilho difuso que apaga as estrelas fracas. Os astrônomos chamam isso de poluição luminosa.'),
    P('Para comparar lugares, o astrônomo amador John E. Bortle publicou em fevereiro de 2001, na revista Sky & Telescope, uma escala de nove classes. A classe 1 é o céu mais escuro da Terra, em que a própria Via Láctea projeta sombra fraca. A classe 9 é o centro de uma grande cidade, onde só as estrelas mais brilhantes aparecem. Bortle descreveu cada classe pelo que se vê nela, e não só pela estrela mais fraca visível, porque esse número varia muito de uma pessoa para outra.'),
    SLOT('bortle'),
    P('E o céu escuro está encolhendo. Um estudo publicado na revista Science em janeiro de 2023, com mais de 51 mil observações de voluntários do projeto Globe at Night, mostrou que o brilho do céu noturno cresceu em média 9,6% ao ano entre 2011 e 2022. Nesse ritmo, o brilho dobra em menos de oito anos. Segundo os autores, uma criança que nasce num lugar onde se veem 250 estrelas veria só 100 ao completar 18 anos.'))

sec('quando', H2('Quando fotografar'),
    P('Três relógios decidem a noite: o da Lua, o do ano e o do tempo.'),
    P('<strong>A Lua.</strong> A Lua cheia ilumina o céu como um poste gigante e apaga a Via Láctea. As melhores noites ficam em volta da lua nova, mais ou menos cinco dias antes e cinco dias depois. Fora desse período, ainda dá para fotografar nas horas em que a Lua está abaixo do horizonte.'),
    P('<strong>O ano.</strong> O trecho mais brilhante da Via Láctea, o centro da galáxia, na direção das constelações de Sagitário e Escorpião, não aparece o ano todo. No hemisfério sul, onde fica o Brasil, ele sobe alto no céu e fica visível por mais tempo, porque o auge da temporada cai no inverno, de noites longas. Os guias não concordam nas datas exatas: alguns dão a temporada de fevereiro a outubro, outros de março a outubro; o auge vai de abril a julho, segundo uns, ou de junho a agosto, segundo outros. A diferença vem do critério, que pode ser o centro visível a qualquer hora da noite ou alto no céu logo depois do anoitecer.'),
    SLOT('calendario'),
    P('<strong>O tempo.</strong> Nuvens, umidade e fumaça de queimadas apagam o céu. No Centro-Oeste e no Sudeste do Brasil, o inverno seco, de maio a agosto, costuma ter as noites mais limpas, e coincide com o auge da Via Láctea.'))

sec('exposicao', H2('Quanto tempo expor: a regra dos 500'),
    P('A Terra gira, e o céu parece girar junto, 15 graus por hora. Numa foto longa, feita com a câmera parada num tripé, as estrelas começam a se arrastar e viram pequenos riscos. A pergunta prática é: quanto tempo dá para deixar o obturador aberto antes disso acontecer?'),
    P('A resposta mais conhecida é a <strong>regra dos 500</strong>: divida 500 pela distância focal da lente, e o resultado é o tempo máximo em segundos. Com uma lente de 14 mm numa câmera de sensor grande (full frame), são cerca de 35 segundos; com 24 mm, uns 20. Em câmeras de sensor menor (APS-C), multiplica-se antes a focal por 1,5, ou 1,6 em algumas marcas.'),
    P('Com os sensores atuais, de muitos megapixels, a regra dos 500 já deixa as estrelas levemente esticadas quando a foto é ampliada. Muitos fotógrafos usam 400 ou 300 no lugar de 500. Outros preferem a <strong>regra NPF</strong>, mais exigente, que leva em conta também a abertura da lente e o tamanho do pixel. Na forma simplificada: tempo ≈ (35 × abertura + 30 × tamanho do pixel em micrômetros) ÷ distância focal.'),
    SLOT('calculadora'),
    P('As duas regras são pontos de partida. A melhor conferência é a própria foto: amplie uma estrela na tela da câmera e veja se ela está redonda.'))

sec('ajustes', H2('Os ajustes da câmera'),
    P('Para a Via Láctea com câmera e tripé, o ponto de partida é quase sempre o mesmo. A lente vai na <strong>maior abertura</strong> possível, f/2.8 ou mais clara, para deixar entrar o máximo de luz. O <strong>tempo</strong> sai da regra dos 500 ou da NPF. A <strong>sensibilidade (ISO)</strong> fica entre 1.600 e 6.400, conforme a câmera e o céu: ISO mais alto clareia a foto, mas aumenta o ruído.'),
    P('O <strong>foco</strong> é o ponto em que mais gente erra. O autofoco não funciona no escuro, e o fim do anel de foco de muitas lentes passa do infinito. O jeito é focar no manual, ampliando uma estrela brilhante na tela até ela ficar o menor ponto possível. E é melhor gravar em <strong>RAW</strong>, o arquivo bruto da câmera, que guarda muito mais informação para o tratamento.'),
    SLOT('ajustes-cartoes'),
    P('Um disparador remoto ou o temporizador de 2 segundos evitam que o toque no botão balance a câmera. E uma lanterna de luz vermelha ajuda a mexer nos botões sem perder a adaptação dos olhos ao escuro.'))

sec('empilhar', H2('O truque de empilhar fotos'),
    P('Uma única foto do céu noturno sempre tem ruído. Mas o ruído é aleatório: muda de uma foto para a outra. Já a luz das estrelas está sempre no mesmo lugar. Se você tira várias fotos iguais e calcula a média delas, o sinal se mantém e o ruído se dilui. É o empilhamento, ou <em>stacking</em>.'),
    P('A conta é simples: o ganho na relação entre sinal e ruído é a raiz quadrada do número de fotos. Com 4 fotos, o ruído relativo cai pela metade; com 9, para um terço; com 16, para um quarto. O ganho vai ficando menor: para cair a um décimo, são precisas 100 fotos.'),
    SLOT('raiz'),
    P('Além das fotos do céu, os <strong>quadros de luz</strong> (<em>lights</em>), os astrofotógrafos fazem quadros de calibração. Os <strong>escuros</strong> (<em>darks</em>), com a lente tampada e o mesmo tempo de exposição, registram o ruído térmico do sensor. Os <strong>planos</strong> (<em>flats</em>), de uma superfície iluminada por igual, mostram o escurecimento dos cantos e a poeira no sensor. E os <strong>de base</strong> (<em>bias</em>), com o menor tempo possível, mostram o ruído de leitura da câmera. Programas gratuitos, como o Siril e o DeepSkyStacker, fazem o resto.'),
    SLOT('quadros'))

sec('rastros', H2('Rastros de estrelas: quando o movimento é a foto'),
    P('Às vezes, o que se quer é justamente o risco. Nas fotos de rastros, a câmera fica fixa por meia hora, uma hora ou mais, e cada estrela desenha um arco em volta do polo celeste, o ponto do céu que fica parado porque está na direção do eixo da Terra. Como o céu gira 15 graus por hora, uma hora de fotos dá arcos de 15 graus; seis horas, um quarto de volta.'),
    P('No hemisfério norte, o polo celeste fica junto da Estrela Polar, que é fácil de achar. No sul, não há uma estrela brilhante marcando o polo: a mais próxima, Sigma Octantis, quase não se vê a olho nu. Os fotógrafos acham o polo sul celeste pela constelação do Cruzeiro do Sul, prolongando seu braço maior cerca de quatro vezes e meia.'),
    SLOT('rastros-giro'),
    FOTO('rastros'),
    P('Em vez de uma única exposição de uma hora, que acumularia ruído e calor, o comum é fazer centenas de fotos de 20 ou 30 segundos, uma atrás da outra, e somá-las no computador. As mesmas fotos ainda podem virar um vídeo acelerado, o <em>timelapse</em>.'))

sec('equipamento', H2('Do celular ao telescópio'),
    P('Não é preciso começar com muito. Um celular recente, com modo noturno e apoiado num tripé, já registra estrelas e, num céu escuro, o brilho da Via Láctea. Uma câmera com lente grande-angular clara e um tripé firme fazem fotos de paisagem noturna de nível profissional.'),
    P('O passo seguinte é o <strong>rastreador de estrelas</strong> (<em>star tracker</em>), uma pequena montagem motorizada que gira a câmera na mesma velocidade do céu. Com ele, a exposição pode passar de alguns segundos para alguns minutos, sem riscos. Por último vêm as <strong>montagens equatoriais</strong> e os telescópios, com câmeras astronômicas resfriadas e filtros, para nebulosas e galáxias.'),
    SLOT('niveis'),
    P('Em cada nível, vale mais aprender bem do que comprar mais. A maior melhoria de uma foto de céu, muitas vezes, não vem de um equipamento novo, e sim de dirigir uma hora a mais para longe das luzes.'))

sec('onde', H2('Onde fotografar'),
    P('O melhor lugar é longe das cidades, alto e seco. Mapas de poluição luminosa, gratuitos na internet, mostram as manchas de luz e ajudam a achar os cantos escuros a poucas horas de casa. Vale conferir também a direção: a luz de uma cidade a 50 quilômetros já forma uma cúpula no horizonte.'),
    P('Desde 1988, a DarkSky International, antes chamada International Dark-Sky Association, certifica lugares de céu escuro no mundo. O Chile recebeu em 2015 o primeiro Santuário Internacional de Céu Escuro, no Vale do Elqui, no norte do país, perto do deserto do Atacama, uma região que concentra alguns dos maiores observatórios do planeta.'),
    P('No Brasil, o Parque Estadual do Desengano, em Santa Maria Madalena, no estado do Rio de Janeiro, foi certificado em dezembro de 2021 como Parque Internacional de Céu Escuro, o primeiro da América Latina. O parque, administrado pelo Inea, trocou a iluminação das suas instalações por luzes que não jogam luz para o céu, e a cidade vizinha passou a receber festivais de observação. Segundo a ficha do parque na DarkSky, de maio a agosto o céu costuma ficar livre de nuvens.'),
    FOTO('via-lactea'))

sec('mitos', H2('Mitos e dúvidas'),
    P('<strong>Precisa de câmera cara?</strong> Não. Uma câmera de entrada com lente clara faz fotos muito boas de Via Láctea, e celulares recentes registram estrelas no modo noturno. O céu escuro conta mais do que o equipamento.'),
    P('<strong>As cores das fotos são inventadas?</strong> Em geral, não. As cores estão na luz, mas o olho não as percebe no escuro. A câmera as registra porque acumula luz. Algumas imagens científicas usam cores trocadas de propósito, para mostrar elementos químicos ou luz invisível, e isso costuma vir indicado na legenda.'),
    P('<strong>Quanto mais ISO, melhor?</strong> Não. Acima de certo ponto, o ISO alto só aumenta o ruído. O que traz mais luz é a abertura da lente e o tempo somado de exposição.'),
    P('<strong>Dá para fotografar estrelas na cidade?</strong> A Lua, os planetas e as estrelas mais brilhantes, sim. A Via Láctea, não. Algumas nebulosas podem ser fotografadas com filtros especiais, que deixam passar só a cor da luz do gás e cortam boa parte da luz artificial.'),
    P('<strong>Posso olhar o Sol pela câmera?</strong> Nunca sem filtro solar próprio, colocado na frente da lente. Óculos escuros, filmes velhos e vidros esfumaçados não protegem.'))

src = [
    ('https://en.wikipedia.org/wiki/Astrophotography', 'Wikipédia: Astrophotography (história)'),
    ('https://www.astronomy.com/today-in-the-history-of-astronomy/march-23-1840-the-first-photo-of-the-moon/', 'Astronomy: 23 de março de 1840, a primeira foto da Lua'),
    ('https://wp.nyu.edu/orphanfilm/?p=4183', 'NYU Orphan Film: o daguerreótipo da Lua de 1840 e suas cópias'),
    ('https://lco.global/spacebook/telescopes/photography-revolutionizes-observations/', 'Las Cumbres Observatory: a fotografia revoluciona as observações'),
    ('https://skyandtelescope.org/astronomy-resources/light-pollution-and-astronomy-the-bortle-dark-sky-scale/', 'Sky & Telescope: a escala de Bortle'),
    ('https://www.science.org/doi/10.1126/science.abq7781', 'Kyba et al., Science (2023): o céu noturno visível encolhe'),
    ('https://www.planetary.org/articles/night-sky-photography-for-beginners', 'The Planetary Society: fotografia noturna para iniciantes (regra dos 500)'),
    ('https://www.lightstalking.com/npf-rule/', 'Light Stalking: a regra NPF'),
    ('https://www.astronomy.com/observing/cosmic-imaging-understanding-signal-to-noise-ratio/', 'Astronomy: sinal e ruído no empilhamento'),
    ('https://darksky.org/places/desengano-dark-sky-park/', 'DarkSky International: Parque de Céu Escuro do Desengano'),
    ('https://astrobackyard.com/milky-way-photography-calendar/', 'AstroBackyard: calendário da Via Láctea'),
]
sec('creditos', H2('Fontes e créditos'),
    P('Texto e infográficos: World Adventure Society, dezembro de 2026, a partir de apuração do Conselho Editorial, conferida nas fontes abaixo. Os diagramas são esquemáticos. Fotos de domínio público ou de licença livre, com o crédito de cada autor, via Wikimedia Commons.'),
    ''.join(f'<p class="dw-small">{L(h, t)}</p>' for h, t in src))

d = os.path.dirname(os.path.abspath(__file__))
json.dump(secs, open('/tmp/af-parts.json', 'w'), ensure_ascii=False)
open(os.path.join(d, 'pt.html'), 'w').write('<div class="af-corpo">' + ''.join(secs) + '</div>')
print(len(secs), sum(len(s) for s in secs))
