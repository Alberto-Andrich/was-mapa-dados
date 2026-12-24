# Segunda leitura: 34 guias prontos para gravar (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** São 34 dos 35 guias da primeira parte de `ferramentas/destinos/conta2/segunda-leitura.md`; `tassili-n-ajjer-national-park` ficou com outro assistente. Os 29 guias que entraram no arquivo às 9h40 ficam para a segunda rodada (`seg-leitura2b-*.json`).

| Fila (`ferramentas/cms/fila/`) | Guias |
|---|---|
| `seg-leitura2-1.json` (48 itens) | mount-bromo, mount-yasur, mount-rinjani, krakatoa, carstensz-pyramid, iztaccihuatl-popocatepetl, mount-elbrus, cho-oyu, sagarmatha-national-park, mount-everest, makalu, dhaulagiri |
| `seg-leitura2-2.json` (48 itens) | kangchenjunga, lhotse, manaslu, annapurna-i, pico-de-orizaba, salar-de-uyuni, lake-assal, k2, nanga-parbat, broad-peak, gasherbrum-i, ol-doinyo-lengai |
| `seg-leitura2-3.json` (40 itens) | old-havana, volcanoes-national-park, asmara, tai-national-park, banc-d-arguin-national-park, bazaruto-archipelago-national-park, mount-karthala, kawah-ijen, ganvie, kakum-national-park |

## Antes de gravar
- A fila troca o campo `corpo` inteiro. A base foi lida do CMS na manhã de 24/12, só para leitura (`base-cms.json.gz`). Se alguém gravou um destes guias depois, a fila apaga a mudança. Últimas gravações vistas na leitura: 22/12 e 23/12.
- Mudam `corpo` e `atualizado-em`; em mount-bromo, também `resumo` e `descricao-seo`; em iztaccihuatl-popocatepetl, mount-elbrus, old-havana, asmara e tai-national-park, também `resumo`.
- A data do JSON-LD (`dateModified`) não mudou, como nos lotes anteriores.
- Refazer: na pasta `ferramentas/destinos/segunda-leitura/`, `python3 monta.py filas` e depois `python3 testa.py`.
- **Vence logo:** Semeru, trilha aberta só até 31/12; Rinjani fecha em 01/01; aviso de combustível em Cuba vai até 01/01. Níveis da Indonésia (MAGMA) e do Popocatépetl (CENAPRED): uma pessoa precisa olhar no dia, porque ninguém conseguiu abrir essas páginas aqui.

## Como foi feito
- 166 trocas, 191 trechos, nas 4 línguas. Todos os textos antigos foram achados uma única vez na versão atual, depois de ignorar negrito, link e espaço fixo.
- A conferência independente (`VULCOES-E-AVISOS-2026-12-24.md`) corrigiu ou completou 16 dessas trocas; vale o texto dela, menos nas frases explicadas em asmara e bazaruto.
- Ao todo, 73 ajustes em `ajustes.py`: as correções dessa conferência, os alertas no topo e as frases que contradiziam a correção.
- Cada página foi lida em português depois das trocas. **Não reli:** “Lugares parecidos”, legendas de foto e as rotas históricas de broad-peak e do fim de nanga-parbat.
- Inglês, espanhol e francês: um programa comparou números e negações dos trechos mudados com o português, e olhei as diferenças uma a uma. Só parte dos trechos em inglês, espanhol e francês foi lida por inteiro.
- **Espanhol: “tú” na página inteira.** 20 páginas estavam em “usted”; revi uma a uma as frases convertidas. Uma busca final não achou “usted” restante.
- Inglês: as datas novas foram escritas por extenso, porque 09/11/2026 confunde leitor americano.
- Fim de cada página: “Avisos e regras de segurança conferidos em 24 de dezembro de 2026.”
- Teste automático (`testa.py`): 136 itens, 34 guias, 0 erros. Confere 4 línguas, tags fechadas, JSON-LD igual, texto antigo ausente e palavras novas sempre com origem numa troca ou num ajuste.

## Não casou de primeira
- Rótulo em negrito ou link dentro da frase: mount-bromo 5 e 7, mount-yasur 3, krakatoa 1, mount-elbrus 1, cho-oyu 1, mount-everest 7, kawah-ijen 3. Resolvido, com negrito e link mantidos.
- Espaço fixo em francês: krakatoa 1 e annapurna-i 1.
- old-havana 3 usava uma frase que a troca 2 já tinha mudado: a 3 foi aplicada antes.
- carstensz-pyramid 5 trazia “(sem mudança)” em pt, en e es. Só o francês mudou.
- A troca 4 dos guias mount-everest, makalu, dhaulagiri, kangchenjunga, lhotse, annapurna-i e manaslu traz dois cartões (helicóptero e água): entraram os dois.

## Decidir ou conferir
- asmara: com a medida de 77 km, passa para o modelo de guerra?
- mount-elbrus: modelo comum ou de guerra?
- old-havana e tai-national-park: basta o alerta no topo?
- As fontes novas estão em `segunda-leitura.md`, mas não entraram como links no fim das páginas, fora a do Rinjani.
- Cartões para lugares perigosos sem aviso no próprio cartão (Erta Ale, em mount-yasur): não mexi, o assistente dos convites cuida disso.
- Concordia: broad-peak e gasherbrum-i dizem que o nome veio de Aleister Crowley (1902); k2 diz Martin Conway (1892). Não é segurança; não mexi.
- Não vi a página montada nos temas claro e escuro nem no celular. As classes usadas já existem nos guias.

## Por guia

### mount-bromo (Indonésia)
- Troca 1 (GRAVE): borda da cratera dentro da zona de 1 km
- Troca 2 (GRAVE): caminhada até a borda
- Troca 3 (GRAVE): programa clássico leva à borda
- Troca 4 (GRAVE): roteiro manda ir à borda
- Troca 5 (GRAVE): dica manda ir a pé, sem jipe, de madrugada até a cratera
- Troca 6 (GRAVE): nível e distância
- Troca 7 (GRAVE): fechado em 6 e 7 de janeiro de 2027
- Troca 8 (leve): avisos oficiais (bloco comum da Indonésia)
- Troca 9 (GRAVE): Semeru em erupção e com a subida fechada
- **Ajustado depois das trocas (pt):**
  - Antes: Depois da erupção de 5 de novembro de 2026, o parque manda ficar a pelo menos 1 km da borda: não suba a escada enquanto o limite valer. → O serviço de vulcões manda ficar a pelo menos 1 km da cratera, e desde a erupção de 5 de novembro de 2026 o parque vigia esse limite: não suba a escada.
  - Antes: Cerca de 1 hora · moderada → Suspensa · limite de 1 km
  - Antes: Suspensa enquanto valer o limite de 1 km, definido depois da erupção de 5 de novembro de 2026. → Suspensa enquanto valer o limite de 1 km da cratera, que acompanha o nível II de alerta.
  - Antes: Para montanhistas · com permissão → Em erupção · topo proibido
  - Antes: O vulcão mais alto de Java está em erupção, no nível III (Siaga) de quatro, e a subida está fechada. Em 21 de dezembro de 2026, soltou uma nuvem quente de cinza e gás. É proibido ficar a menos de 5 km do topo e, no vale do Besuk Kobokan, a sudeste, a menos de 13 km. Veja só de longe, dos mirantes do Bromo. → O vulcão mais alto de Java está em erupção, no nível III (Siaga) de quatro, e ninguém pode subir ao topo. É proibido ficar a menos de 5 km do cume e, no vale do Besuk Kobokan, a sudeste, a menos de 13 km. Fora dali, fique a mais de 500 m da margem do rio. Em 21 de dezembro de 2026, ele soltou uma nuvem quente de cinza e gás. O parque só deixa caminhar até o lago Ranu Kumbolo, e a trilha fecha em 31 de dezembro de 2026. Prefira ver de longe, dos mirantes do Bromo.
  - Antes: Dia 2: nascer do sol, cratera e savana do lado sul. → Dia 2: nascer do sol, Mar de Areia e savana do lado sul.
  - Antes: Entrou em erupção em 5 de novembro de 2026, e o parque mandou ficar a pelo menos 1 km da borda da cratera. → Entrou em erupção em 5 de novembro de 2026. No nível II, é proibido chegar a menos de 1 km da cratera.
  - resumo: O vulcão que fumega num mar de areia em Java: nascer do sol nos mirantes, limite de 1 km da cratera, cultura tengger e o ingresso online de 2026.
  - descricao-seo: Como visitar o Bromo em 2026: mirantes do nascer do sol, Mar de Areia, limite de 1 km da cratera, ingresso só online, quando ir, segurança e o povo tengger.
- **Decisão:** O limite de 1 km não nasceu da erupção de 5/11: acompanha o nível II. Semeru: a trilha até Ranu Kumbolo está aberta até 31/12, e só o topo é proibido. Mudaram também as etiquetas dos cartões, o dia 2, o resumo e a descrição de busca, que ainda prometiam a cratera.
- **Sem confirmar, segundo a segunda leitura (a conferência dos vulcões pode ter respondido):** se o limite de 1 km foi retirado depois de novembro. Não achei notícia da retirada, por isso o texto diz "enquanto valer". As fontes divergem no nível do Bromo: II (Deep Arrival, Metro TV) ou "normal" (outro texto da Metro TV). Um texto da Metro TV escreve "um metro" no corpo e 1 km no resumo: tomei como erro de digitação. Preço não reconferido.

### mount-yasur (Vanuatu)
- Troca 1 (GRAVE): a borda está dentro da zona de perigo de 600 m
- Troca 2 (GRAVE): programa à borda sem dizer o risco nem quem decide
- Troca 3 (GRAVE): distância da zona de perigo
- Troca 4 (leve): avisos oficiais e socorro limitado
- Troca 5 (GRAVE): Ambrym está no nível 3
- **Ajustado depois das trocas (pt):**
  - Antes: O programa clássico é o passeio do fim da tarde, que chega à borda antes do pôr do sol e fica até escurecer, quando a lava brilha mais. → O programa clássico é o passeio do fim da tarde, que chega à borda antes do pôr do sol e fica até escurecer, quando a lava brilha mais. Só sai quando a visita está liberada, e a borda fica dentro da zona de perigo.
  - Antes: Dia 1: voo de Port Vila e estrada até o vulcão; passeio do pôr do sol. → Dia 1: voo de Port Vila e estrada até o vulcão; passeio do pôr do sol, se a visita estiver liberada.
  - Antes: Para aventureiros: faça duas visitas, uma de dia e outra à noite. A atividade muda muito de um dia para outro. → Para aventureiros: a atividade muda muito de um dia para outro. Se quiser voltar, pergunte de novo aos guias naquele dia: cada ida à borda é mais tempo dentro da zona de perigo.
  - Antes: De novembro a abril é a estação quente e chuvosa, com risco de ciclones no Pacífico Sul. → De novembro a abril é a estação quente e chuvosa, com risco de ciclones no Pacífico Sul, que pode ir até maio.
  - Antes: O boletim mais recente que a WAS encontrou, de 27 de março de 2025, pede respeito a uma zona de perigo de 600 m em volta das bocas do vulcão e avisa que explosões podem vir com pouco ou nenhum aviso. → O relatório mais recente que a WAS encontrou, de 2 de dezembro de 2026, repete o aviso do VMGD: não entre na área de 600 m em volta da zona de exclusão. As explosões podem vir com pouco ou nenhum aviso.
- **Decisão:** O texto “faça duas visitas” virou aviso de que cada ida é mais tempo na zona de perigo. O relatório de 02/12/2026 entrou no lugar do boletim de março de 2025.
- **Sem confirmar, segundo a segunda leitura (a conferência dos vulcões pode ter respondido):** boletim do Yasur mais novo que março de 2025; a página de avisos do VMGD hoje só lista Ambrym (nível 3, 08/10/2026) e Ambae (nível 3, 23/02/2026). O mesmo guia de viagem fala em mortes por bombas de lava na borda nos anos 1990: não li a fonte original, não pus no texto. "A borda fica dentro dos 600 m" vem do boletim (a zona é medida das bocas, e a cratera tem 400 m) e desse guia.

### mount-rinjani (Indonésia)
- Troca 1 (GRAVE): vulcão no nível II, com 1,5 km proibidos em volta do Barujari
- Troca 2 (GRAVE): lago dentro da caldeira, perto da zona proibida
- Troca 3 (GRAVE): rota de Senaru fechada por incêndio
- Troca 4 (GRAVE): roteiro clássico sai pela rota fechada
- Troca 5 (GRAVE): mal de altitude não aparece no guia
- Troca 6 (leve): operadora, guia, seguro e telefone do parque
- Troca 7 (leve): avisos oficiais (bloco comum da Indonésia)
- **Ajustado depois das trocas (pt):**
  - Antes: O governo da Indonésia informa o fechamento até 30 de março; a imprensa local, até 31. → O chefe do parque informa o fechamento até 31 de março, com última entrada em 31 de dezembro de 2026.
  - Antes: As rotas de Senaru e Torean fecharam em 30 de setembro de 2026, depois de incêndios, sem data para reabrir. Confira com o parque se elas voltam em abril de 2027. → Ela fechou por incêndio em setembro de 2026 e reabriu em 3 de outubro. A rota vizinha, Torean, seguia fechada no fim de outubro, e não achamos aviso de reabertura. Todas as rotas do Rinjani fecham de 1º de janeiro a 31 de março de 2027.
  - Antes: Perto da vila, cachoeiras na floresta, sem subir a montanha. → Perto da vila, cachoeiras na floresta, sem subir a montanha. As cachoeiras do parque estão fechadas desde 15 de dezembro de 2026: confira a reabertura.
  - Antes: Dia 3: subida à borda de Senaru e descida pela floresta, só se a rota de Senaru tiver reaberto. Senão, volta por Sembalun. → Dia 3: subida à borda de Senaru e descida pela floresta. Confirme com o parque se a rota está aberta no dia.
  - Antes: Dia 4: cachoeiras de Senaru. → Dia 4: cachoeiras de Senaru, se já tiverem reaberto.
  - Antes: Sembalun, Senaru e Torean → Sembalun, Senaru e Torean (Torean seguia fechada no fim de outubro de 2026)
  - Antes: Jawa Pos, fechamento de janeiro a março de 2027 (23/12/2026) → Antara, fechamento de janeiro a março de 2027 (24/12/2026)
- **Decisão:** A segunda leitura dizia que Senaru estava fechada. Reabriu em 03/10/2026; Torean é que seguia fechada. Tudo fecha de 01/01 a 31/03/2027. O link da fonte do Jawa Pos foi trocado pelo da Antara.
- **Sem confirmar, segundo a segunda leitura (a conferência dos vulcões pode ter respondido):** "experiência exigida" para estrangeiros. A revisão 6 do regulamento, na leitura de hoje, só pede prova de experiência na parte dos indonésios; a Antara fala em exigência geral. Deixei como está e a operadora deve confirmar. O preço não foi reconferido.

### krakatoa (Indonésia)
- Troca 1 (GRAVE): data do nível II e segunda zona proibida, de 1 km
- Troca 2 (leve): data no quadro
- Troca 3 (GRAVE): roteiro só cita os 2 km
- Troca 4 (leve): descida do alerta
- Troca 5 (leve): avisos oficiais (bloco comum da Indonésia)
- **Ajustado depois das trocas (pt):**
  - Antes: 2 km ao redor da cratera → 2 km ao redor da cratera e 1 km em volta das novas ilhas
  - Antes: Desembarque e caminhada curta só nos períodos de calma, com autorização. → Hoje não se desembarca no Anak Krakatau: isso só volta se as autoridades liberarem.
  - Antes: Barcos saem de Carita ou Anyer, em Java, e contornam as ilhas da antiga caldeira, quando o alerta permite. → Barcos saem de Carita ou Anyer, em Java, e contornam as ilhas da antiga caldeira, quando o alerta permite. O barco tem de ficar fora das zonas proibidas.
  - Antes: As águas ao redor das ilhas têm recifes, visitados em alguns passeios. → As águas ao redor das ilhas têm recifes, visitados em alguns passeios. Hoje, só fora das zonas proibidas.
  - Antes: Hoje: com a zona proibida de 2 km, o passeio é só de barco, sem desembarque. → Hoje: com a zona proibida de 2 km, e de 1 km nas novas ilhas, o passeio é só de barco, sem desembarque.
  - Antes: nível II, 2 km proibidos → nível II, 2 km proibidos na cratera e 1 km nas novas ilhas
  - Antes: 2 km ao redor da cratera (RRI, 23/09/2026) → 2 km ao redor da cratera e 1 km em volta das novas ilhas (RCTI+, 28/11/2026)
  - Antes: Depois sobe outra vez ao nível III e volta ao II em 26 de novembro. → Sobe outra vez ao nível III em 9 de outubro e volta ao II em 26 de novembro.
- **Decisão:** A zona de 1 km das novas ilhas só aparecia no aviso do topo; entrou no quadro, no roteiro, nos custos e em “Como chegar”. O texto oferecia desembarque “nos períodos de calma”: agora diz que hoje não há.
- **Sem confirmar, segundo a segunda leitura:** o dia exato em que o alerta voltou ao nível III (entre 21/9 e 31/10): por isso o texto novo não dá a data. O nível de hoje não foi lido direto no MAGMA; a última notícia é de 09/12/2026.

### carstensz-pyramid (Indonésia)
- Troca 1 (GRAVE): falta de ar tratada como normal; sem ordem de descer (PODE MATAR)
- Troca 2 (GRAVE): temporada cancelada
- Troca 3 (GRAVE): motivo do nível 4 e visão do Reino Unido
- Troca 4 (leve): história: falta 2026
- Troca 5 (leve): francês manda consultar o Itamaraty
- **Ajustado depois das trocas (pt):**
  - Antes: A temporada do fim de 2026 foi cancelada por causa da fumaça de incêndios, e ninguém chegou ao cume; as agências marcaram novas datas para março e outubro de 2027 (15 de outubro de 2026). → A temporada do fim de 2026 foi cancelada por causa da fumaça de incêndios, e ninguém chegou ao cume nessa temporada; as agências marcaram novas datas para março e outubro de 2027 (15 de outubro de 2026).
  - Antes: O tempo nas montanhas muda o tempo todo e os voos podem atrasar dias, por isso os roteiros têm dias de reserva. → O tempo nas montanhas muda o tempo todo e os voos podem atrasar dias, por isso os roteiros têm dias de reserva. Todos os roteiros daqui, inclusive Wamena e o Vale do Baliem, passam por províncias que os Estados Unidos põem no nível 4, não viaje.
- **Decisão:** Um roteiro oferecia Wamena e o Vale do Baliem, que ficam em província de nível 4: entrou o aviso.
- **Sem confirmar, segundo a segunda leitura (a conferência dos vulcões pode ter respondido):** quem ordenou o fechamento (a notícia cita só a agência local) e se as datas de 2027 já têm licença; preços de 2026 e 2027 não reconferidos.

### iztaccihuatl-popocatepetl (México)
- Troca 1 (GRAVE): Paso de Cortés dentro do raio de 12 km
- Troca 2 (GRAVE): aclimatação curta demais
- Troca 3 (leve): aviso com nível, motivo e data
- **Ajustado depois das trocas (pt):**
  - Antes: O ponto de chegada é o Paso de Cortés, a uns 3.600 m de altitude, na sela entre os dois vulcões; a cidade mais próxima, do lado do Estado do México, é Amecameca. → O ponto de chegada é o Paso de Cortés, a uns 3.600 m de altitude, na sela entre os dois vulcões; a cidade mais próxima, do lado do Estado do México, é Amecameca. Atenção: o Paso de Cortés fica dentro do raio de 12 km da cratera do Popocatépetl, onde o CENAPRED pede para ninguém entrar. Leia a parte de segurança antes de ir.
  - Antes: Dali se vê o Popocatépetl fumegando ao sul e o Iztaccíhuatl ao norte. → Dali se vê o Popocatépetl fumegando ao sul e o Iztaccíhuatl ao norte. O lugar fica dentro do raio de 12 km: confira no dia o relatório do CENAPRED e o acesso com a CONANP.
  - Antes: É o início da rota normal do Iztaccíhuatl. → É o início da rota normal do Iztaccíhuatl. Em dezembro de 2026, de carro só se chegava até La Joyita, antes dali.
  - Antes: O parque abre só com reserva, mas isso não tira o risco. → De carro, só se entra com reserva, e em dezembro de 2026 só até La Joyita. Isso não tira o risco.
  - resumo: Dois gigantes de mais de 5.200 m a uma hora da Cidade do México. O Iztaccíhuatl, a "mulher adormecida", pode ser escalado; o Popocatépetl, ativo, só se vê de longe: não chegue a menos de 12 km da cratera.
- **Decisão:** O resumo mandava ver o vulcão “do Paso de Cortés”, que fica dentro do raio de 12 km. Corrigido, com aviso na abertura e no cartão do mirante.
- **Sem confirmar, segundo a segunda leitura:** se o Paso de Cortés e La Joya estão abertos hoje, apesar do raio: só a CONANP diz (reservaciones.conanp.gob.mx). Espanhol da página usa "usted".

### mount-elbrus (Rússia)
- Troca 1 (GRAVE): aviso de viagem fraco
- Troca 2 (GRAVE): sem sinais de mal de altitude nem ordem de descer
- Troca 3 (GRAVE): subir sem guia: seis mortos em julho de 2026
- Troca 4 (leve): regra do guia pode mudar
- **Ajustado depois das trocas (pt):**
  - Antes: Nalchik, a capital da república, fica a 2 horas e meia. → Nalchik, a capital da república, fica a 2 horas e meia. Estes roteiros ficam só como registro: os Estados Unidos e o Reino Unido pedem para não viajar à Rússia.
  - Antes: Dias 4 e 5: subida aos abrigos de Garabashi e caminhada até as Rochas de Pastukhov. → Dias 4 e 5: subida aos abrigos de Garabashi e caminhada até as Rochas de Pastukhov. O salto do vale até os abrigos passa muito de 500 metros: fique mais noites ali se alguém tiver sintomas.
  - resumo: A montanha mais alta da Europa, um vulcão de dois cumes no Cáucaso russo: rotas sul e norte, teleféricos, roteiros, segurança e o aviso: EUA e Reino Unido pedem para não ir à Rússia.
- **Decisão:** Fica no modelo comum, com “não recomendamos”. Os roteiros agora dizem que são só registro.
- **Sem confirmar, segundo a segunda leitura:** se a regra de "só grupos" já entrou em vigor; taxa de 200 rublos; estado dos teleféricos hoje. Não achei guias russos novos em ferramentas/destinos/conta2 (só menções à Rússia em outros guias): não há texto de aviso anterior a copiar; este pode servir de modelo.

### cho-oyu (Nepal e China)
- Troca 1 (GRAVE): a rota normal, pelo Tibete, esteve fechada a estrangeiros em 2026; o texto só fala em "alguns anos recentes"
- Troca 2 (GRAVE): roteiro de Gokyo sobe de Namche (3.440 m) a Gokyo (4.750 m) em três noites seguidas, sem descanso, e contradiz a própria dica de segurança
- Troca 3 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 4 (GRAVE): "três ou quatro dias" de Namche a Gokyo é rápido demais
- Troca 5 (leve): avisos dos dois governos, vacina e telefones
- Troca 6 (leve): golpe do resgate de helicóptero
- Troca 7 (leve): aviso da China para quem vai ao Tibete
- **Ajustado depois das trocas (pt):**
  - Antes: As expedições de escalada, por sua vez, sobem quase sempre pelo lado tibetano. → As expedições de escalada, por sua vez, sobem quase sempre pelo lado tibetano. Em 2026, esse lado ficou fechado a estrangeiros.

### sagarmatha-national-park (Nepal)
- Troca 1 (GRAVE): sugere Langtang "a um dia de jipe" sem dizer que o acesso, Syafrubesi, está em "não viaje" dos EUA desde a enchente de 26/08/2026
- Troca 2 (GRAVE): roteiro de Gokyo sobe rápido demais (Namche 3.440 m a Dole, perto de 4.100 m, numa noite, e mais duas subidas seguidas)
- Troca 3 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 4 (leve): avisos dos dois governos, vacina e telefones
- Troca 5 (leve): golpe do resgate de helicóptero
- **Ajustado depois das trocas (pt):**
  - Antes: Ande com guia ou em grupo, principalmente nos passos altos, e avise a pousada para onde vai. → Ande com guia licenciado, que os governos dos EUA e do Reino Unido dizem ser obrigatório, e avise a pousada para onde vai.
  - Acrescentado: Em Syafrubesi, havia só uma passagem provisória em novembro; a ponte para carros era esperada para dezembro, e não achamos confirmação.
- **Decisão:** A dica “ande com guia ou em grupo” contradizia o guia obrigatório: corrigida.

### mount-everest (Nepal e China)
- Troca 1 (GRAVE): roteiro de três semanas sobe o vale de Gokyo sem dizer onde dormir nem marcar descanso
- Troca 2 (GRAVE): o guia não diz que o trekking também exige guia
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- Troca 5 (leve): a regra dos 7.000 m não está em vigor
- Troca 6 (leve): Tibete: aviso dos EUA e fechamento
- Troca 7 (leve): recomenda o Cho Oyu como degrau, mas a rota normal esteve fechada em 2026

### makalu (Nepal)
- Troca 1 (GRAVE): de Yangle Kharka (cerca de 3.600 m) a Langmale (cerca de 4.400 m) e ao campo-base (cerca de 4.870 m) em noites seguidas, sem descanso, contra a própria dica de segurança
- Troca 2 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- **Ajustado depois das trocas (pt):**
  - Antes: Para chegar ao campo-base é preciso caminhar cerca de duas semanas pelo vale do Arun e pelo vale do Barun, dentro do Parque Nacional Makalu-Barun, entre arrozais, florestas de rododendros e pastagens de altitude, com poucas pousadas e muito silêncio. → A ida e a volta ao campo-base levam mais de duas semanas de caminhada pelo vale do Arun e pelo vale do Barun, dentro do Parque Nacional Makalu-Barun, entre arrozais, florestas de rododendros e pastagens de altitude, com poucas pousadas e muito silêncio.
  - Antes: A partir daí, são de seis a oito dias de caminhada até o campo-base, cruzando o Shipton La e subindo o vale do Barun. → A partir daí, são cerca de dez dias até o campo-base, contando os dias de descanso, cruzando o Shipton La e subindo o vale do Barun.
  - Antes: O caminho sobe de cerca de 500 metros a quase 5 mil em pouco mais de uma semana. Faça um dia de aclimatação em Khongma Danda e outro antes do campo-base, e desça ao primeiro sinal grave de mal da altitude. → O caminho sobe de cerca de 500 metros a quase 5 mil em cerca de dez dias. Faça um dia de descanso em Khongma Danda, outro em Yangle Kharka e outro em Langmale, e desça ao primeiro sinal grave de mal da altitude.
- **Decisão:** A página ainda dizia “seis a oito dias” até o campo-base; o roteiro novo leva cerca de dez. Corrigido em três lugares.

### dhaulagiri (Nepal)
- Troca 1 (GRAVE): do Italian Base Camp (cerca de 3.600 m) ao campo-base (cerca de 4.700 m) sobe cerca de 1.000 m, e o roteiro não diz que é preciso dormir no meio
- Troca 2 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- **Ajustado depois das trocas (pt):**
  - Antes: Faça dias de aclimatação no campo-base e desça ao primeiro sinal grave de mal da altitude, como dor de cabeça forte, confusão ou falta de ar em repouso. → Faça dias de aclimatação no Italian Base Camp e no campo-base e desça ao primeiro sinal grave de mal da altitude, como dor de cabeça forte, confusão ou falta de ar em repouso.

### kangchenjunga (Nepal e Índia)
- Troca 1 (GRAVE): de Kambachen (cerca de 4.100 m) a Lhonak (cerca de 4.780 m) numa noite, sem descanso marcado, e Pangpema no dia seguinte
- Troca 2 (leve): Tshoka (cerca de 3.000 m) a Dzongri (cerca de 4.000 m) sobe quase 1.000 m; o descanso só vem depois
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- Troca 5 (leve): "pelo menos duas pessoas" ficou velho: regra mudou em 22/03/2026 (o jornal cita 13 distritos, mas não o nome Kangchenjunga)
- Troca 6 (leve): Goecha La: operadora leva só até o Mirante 1 (4.600 m), não ao passo
- Troca 7 (leve): falta o aviso da Índia; os EUA pedem para não cruzar a fronteira por terra
- **Ajustado depois das trocas (pt):**
  - Antes: São cerca de dez dias de caminhada. → São cerca de dez dias de caminhada. Muitas agências param antes, no Mirante 1, a cerca de 4.600 metros.

### lhotse (Nepal)
- Troca 1 (GRAVE): roteiro dos três passos vai de Thame (cerca de 3.800 m) ao Renjo La sem nenhum dia de descanso nem noite em Lungden
- Troca 2 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água

### manaslu (Nepal)
- Troca 1 (GRAVE): enchente de 11/10/2026 no Budhi Gandaki: vale de Tsum bloqueado e trilha do circuito danificada; o guia não diz nada
- Troca 2 (leve): o texto de cima pede descanso em Samdo, mas o roteiro não marca (Samdo cerca de 3.875 m, Dharamsala cerca de 4.460 m)
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- Troca 5 (leve): regra de guia e grupo em área restrita: agora dá para dizer qual é
- Troca 6 (leve): avalanches: acrescentar 2026
- **Ajustado depois das trocas (pt):**
  - Antes: Em 2024, uma avalanche fez o lago transbordar. → Em 2024, uma avalanche fez o lago transbordar. Não vá depois de nevar nem pare na margem.
  - Antes: É área restrita, com licença especial. → É área restrita, com licença especial. A enchente de outubro de 2026 cortou o caminho, que voltou com pontes provisórias: confirme antes.
  - Antes: O Manaslu e o vale de Tsum são áreas restritas e exigem licença especial; as regras sobre guia e número mínimo de trekkers mudam, então confirme com uma agência registrada. → O Manaslu e o vale de Tsum são áreas restritas e exigem licença especial; guia licenciado e agência registrada são obrigatórios. Depois da enchente de 11/10/2026, o caminho de Tsum passa por pontes provisórias: pergunte à agência como ele está.
  - Antes: Em 25/10/2026 o circuito já recebia caminhantes, com trechos refeitos, mas o vale de Tsum seguia bloqueado, sem a ponte perto de Lokpa. Não achamos confirmação de que Tsum reabriu: pergunte a uma agência registrada antes de pagar. → O circuito já recebia caminhantes em 25/10/2026, com trechos refeitos. O vale de Tsum reabriu no mesmo dia, com quatro pontes de madeira provisórias perto de Lokpa. São obras frágeis: pergunte a uma agência registrada como está o caminho antes de pagar.
- **Decisão:** A segunda leitura dava o vale de Tsum como bloqueado; reabriu em 25/10/2026, com pontes provisórias. A frase “as regras sobre guia mudam” contradizia a dica nova e saiu.

### annapurna-i (Nepal)
- Troca 1 (GRAVE): o texto trata o guia como opcional ou incerto; os dois governos dizem que é obrigatório, com multa
- Troca 2 (leve): os roteiros não dizem onde dormir acima de 3.000 m (Manang 3.540 m a Thorong Phedi 4.450 m são 900 m; Deurali 3.230 m ao campo-base 4.130 m também)
- Troca 3 (leve): avisos dos dois governos, vacina e telefones
- Troca 4 (leve): golpe do resgate de helicóptero e água
- Troca 5 (leve): avalanches: faltam os trechos e o inverno

### pico-de-orizaba (México)
- Troca 1 (GRAVE): ritmo de subida e quando descer
- Troca 2 (GRAVE): caminho fechado
- Troca 3 (leve): aviso com nível, motivo e data
- **Ajustado depois das trocas (pt):**
  - Antes: O trecho final exige veículo 4x4. → O trecho final exige veículo 4x4. É alto demais para a primeira noite: veja a parte de segurança.
- **Sem confirmar, segundo a segunda leitura:** se existe permissão formal (o guia já diz a dúvida); estado do acesso por Tlachichuca e do refúgio hoje: a CONANP não foi encontrada na busca. Espanhol da página usa "usted" e milhar com vírgula; uniformizar.

### salar-de-uyuni (Bolívia)
- Troca 1 (GRAVE): altitude e socorro
- Troca 2 (GRAVE): circuito até San Pedro sobe muito mais
- Troca 3 (GRAVE): frio subestimado
- Troca 4 (GRAVE): motoristas
- Troca 5 (leve): aviso com nível e bloqueios de 2026
- **Ajustado depois das trocas (pt):**
  - Antes: As noites são frias o ano todo e, de maio a agosto, podem chegar a −15 °C em Uyuni, e o refúgio pode não ter aquecimento; leve saco de dormir quente, e em novembro os flamingos se reproduzem na região. → As noites são frias o ano todo e, de maio a agosto, podem chegar a −15 °C em Uyuni. O refúgio pode não ter aquecimento: leve saco de dormir quente. Em novembro, os flamingos se reproduzem na região.
- **Decisão:** A troca do frio juntava refúgio, saco de dormir e flamingos numa frase só: separada em três.
- **Sem confirmar, segundo a segunda leitura:** exigência de febre amarela (e289 já diz que não abriu); aquecimento nos refúgios (texto diz "pode"); álcool ao volante: sem fonte nova, por isso só como cuidado. Espanhol da página usa "usted".

### lake-assal (Djibuti)
- Troca 1 (GRAVE): ida no verão "ao nascer do sol"
- Troca 2 (GRAVE): insolação: faltam quantidade de água, sinais e o que fazer
- Troca 3 (GRAVE): ir com um só carro; volta no escuro; socorro
- Troca 4 (leve): aviso oficial com nível e data
- Troca 5 (leve): visto e vacina não citados

### k2 (Paquistão)
- Troca 1 (GRAVE): "é tranquilo para turistas", sem fonte
- Troca 2 (GRAVE): acesso por terra
- Troca 3 (GRAVE): roteiro manda ir por estrada
- Troca 4 (GRAVE): altitude: só manda descer no sinal grave; falta ritmo e o que fazer nos sinais leves
- **Ajustado depois das trocas (pt):**
  - Antes: Dias 5 a 11: Jhola, Paiju, Urdukas, Goro II, Concordia e campo-base do K2. → Dias 5 a 11: Jhola, Paiju, Urdukas, Goro II, Concordia e campo-base do K2. Inclua um dia de descanso em Paiju. Se alguém tiver sintomas de altitude, pare antes de subir.
- **Decisão:** O roteiro não tinha descanso e contradizia a regra nova de altitude: entrou um dia em Paiju. É sugestão nossa, sem fonte aberta: confirmar com uma agência.
- **Sem confirmar, segundo a segunda leitura:** taxas exatas de 2026 (só operadores; o texto já manda confirmar); Babusar: data de reabertura em 2027. O espanhol desta página usa "usted"; os textos novos usam "tú", como pede o brief: uniformizar.

### nanga-parbat (Paquistão)
- Troca 1 (GRAVE): de onde vir pela estrada
- Troca 2 (GRAVE): roteiro Fairy Meadows
- Troca 3 (GRAVE): roteiro vale Rupal
- Troca 4 (GRAVE): aviso sem nível nem data
- Troca 5 (GRAVE): altitude: falta ritmo e sinais leves
- Troca 6 (leve): acidente de 2026 na área
- **Sem confirmar, segundo a segunda leitura:** desfecho do acidente de 1/6/2026; OMS como origem do ranking "segunda estrada mais mortal" (não achei a fonte da OMS): sugiro "foi citada em 2013 como uma das mais mortais do mundo"; escolta policial para estrangeiros.

### broad-peak (Paquistão)
- Troca 1 (GRAVE): acesso por terra
- Troca 2 (GRAVE): linha "Estrada" da tabela
- Troca 3 (GRAVE): roteiro oferece a estrada
- Troca 4 (GRAVE): altitude: falta ritmo e sinais leves
- Troca 5 (GRAVE): aviso oficial ausente
- **Decisão:** Quase igual ao gasherbrum-i: 157 dos 238 trechos de texto do gasherbrum-i (66%) são idênticos aos daqui. Só apontado, não reescrito.
- **Sem confirmar, segundo a segunda leitura:** valor atual das taxas (o texto já diz a dúvida, certo).

### gasherbrum-i (Paquistão)
- Troca 1 (GRAVE): acesso por terra
- Troca 2 (GRAVE): linha "Estrada" da tabela
- Troca 3 (GRAVE): roteiro oferece a estrada
- Troca 4 (GRAVE): altitude: falta ritmo e sinais leves
- Troca 5 (GRAVE): aviso sem nível, motivo nem data
- **Decisão:** Ver broad-peak.
- **Sem confirmar, segundo a segunda leitura:** valor atual das taxas (o texto já diz a dúvida, certo).

### ol-doinyo-lengai (Tanzânia)
- Troca 1 (GRAVE): seguro obrigatório para entrar no país
- Troca 2 (GRAVE): vulcão em erupção no topo e sem nível de alerta publicado
- Troca 3 (leve): avisos oficiais com data
- **Ajustado depois das trocas (pt):**
  - Antes: Há trechos de escalada fácil em pedra e uma descida dura para os joelhos. → Há trechos de escalada fácil em pedra e uma descida dura para os joelhos. O vulcão está em erupção, com lava dentro da cratera do topo: leia as dicas de segurança antes de decidir.
- **Sem confirmar, segundo a segunda leitura:** atividade nos últimos meses (o Smithsonian não traz relatório de 2026 na parte lida); guia maasai obrigatório, 3 litros de água, horários e preço de US$ 880 (só agência; não reconferidos). Marburg: a página dos EUA não cita.

### old-havana (Cuba)
- Troca 1 (GRAVE): o guia diz que Havana é tranquila; falta o aviso oficial
- Troca 2 (GRAVE): apagões: o texto minimiza
- Troca 3 (GRAVE): sem remédio, ambulância fraca, pagamento adiantado, mosquitos
- Troca 4 (GRAVE): voos: aeroportos sem combustível de avião
- Troca 5 (GRAVE): quem vai a Cuba perde o ESTA dos EUA
- Troca 6 (GRAVE): cartões: o viajante pode ficar sem dinheiro
- Troca 7 (GRAVE): ida a Viñales sem combustível
- Troca 8 (leve): dezembro "mais cheio" não descreve 2026
- Troca 9 (leve): conferir antes de ir e emergência
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: o Reino Unido aconselha só viagens essenciais a Cuba (25/09/2026). Faltam luz, combustível, água e remédios, os aeroportos estão sem combustível de avião e várias companhias pararam de voar. Se puder, adie. Se for, leia a parte de segurança antes de comprar.
  - Antes: Toda noite, soldados com uniformes do século XVIII disparam um canhão, como na época em que o tiro avisava o fechamento das portas da cidade. → Toda noite, soldados com uniformes do século XVIII disparam um canhão, como na época em que o tiro avisava o fechamento das portas da cidade. Por causa dos apagões, confirme antes se há disparo e volte de táxi: não ande por ruas escuras.
  - Antes: É Patrimônio Mundial desde 1999. → É Patrimônio Mundial desde 1999. Hoje falta combustível: só vá com a volta garantida.
  - Acrescentado: Cuba exige seguro de saúde do visitante, segundo os Estados Unidos (15/10/2026). Confirme com a embaixada se o seu serve.
  - resumo: O Reino Unido aconselha só viagens essenciais a Cuba (dez. 2026). O porto onde as frotas do tesouro se reuniam antes de cruzar o Atlântico: praças coloniais, quatro grandes fortalezas, o canhonaço das nove da noite e a cidade que Humboldt estudou em 1800.
- **Decisão:** Alerta no começo da página e no resumo, sem trocar o modelo. O canhonaço das 21h e Viñales ganharam aviso. Entrou o seguro exigido, segundo os EUA.

### volcanoes-national-park (Ruanda)
- Troca 1 (GRAVE): quem passou pela RD do Congo não entra em Ruanda (ebola)
- Troca 2 (GRAVE): aviso de viagem nível 3 e faixa de fronteira nível 4
- Troca 3 (GRAVE): mal de altitude
- **Sem confirmar, segundo a segunda leitura:** situação do ebola em dezembro. Em 16/06/2026 o RBC dizia não haver caso em Ruanda. O https://deeparrival.com/news/rwanda-drc-entry-ban-ebola-september-2026/ (04/09/2026) repete a regra de 30 dias, mas a página mostra sinal de invasão, então não a usei como fonte. Marburg: nenhuma das páginas lidas cita surto atual. A permissão de US$ 1.500 não foi reconferida no órgão oficial (RDB).

### asmara (Eritreia)
- Troca 1 (GRAVE): falta o aviso oficial e o risco de guerra
- Troca 2 (GRAVE): permissão sem distância; minas não citadas
- Troca 3 (GRAVE): detenção e dupla nacionalidade
- Troca 4 (leve): altitude: sinais
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: o Reino Unido aconselha só viagens essenciais à Eritreia, inclusive a Asmara, porque a tensão com a Etiópia é alta e pode virar crise de repente (09/11/2026). Pela conta da WAS no mapa, a cidade também fica, por pouco, dentro da faixa de 80 km das fronteiras em que os Estados Unidos dizem para não ir. Se puder, espere. Se for, leia a parte de segurança antes de comprar.
  - Acrescentado: Pela conta da WAS no mapa, o centro de Asmara fica a uns 77 km da fronteira com a Etiópia: por pouco, dentro dessa faixa.
  - resumo: O Reino Unido aconselha só viagens essenciais à Eritreia (dez. 2026). No planalto da Eritreia, a 2.325 m de altitude, Asmara guarda um dos conjuntos mais completos de arquitetura modernista do mundo, erguido entre 1893 e 1941. Cinemas art déco, cafés, um posto de gasolina em forma de avião e uma catedral ortodoxa fizeram da cidade Patrimônio Mundial em 2017.
- **Decisão:** Alerta no começo da página e no resumo, sem trocar o modelo. A cidade fica a uns 77 km da fronteira com a Etiópia (medida nossa no mapa, erro de 1 ou 2 km), dentro dos 80 km que os EUA põem em “não viaje”. O texto da conferência dizia “no limite”; escrevi “por pouco, dentro”.

### tai-national-park (Costa do Marfim)
- Troca 1 (GRAVE): o aviso da fronteira não é dito, e a base fica nela
- Troca 2 (GRAVE): febre amarela e visto
- Troca 3 (GRAVE): viagem de um dia inteiro: noite e barreiras
- Troca 4 (leve): socorro e ebola/animais
- **Ajustado depois das trocas (pt):**
  - Alerta novo no topo: Antes de tudo: a cidade de Taï, base da visita, fica a poucos quilômetros da fronteira com a Libéria. O Reino Unido aconselha só viagens essenciais nessa faixa, por causa de milícias violentas (09/11/2026). Leia a parte de segurança antes de decidir.
  - resumo: O Reino Unido aconselha só viagens essenciais à faixa da fronteira, onde fica a base (dez. 2026). No sudoeste da Costa do Marfim, perto da fronteira com a Libéria, o Parque Nacional de Taï protege 3.300 km² de floresta tropical primária, o maior resto da floresta da Alta Guiné. É famoso pelos chimpanzés que usam pedras para quebrar nozes e pelo raro hipopótamo-pigmeu.
- **Decisão:** Alerta no começo da página e no resumo, sem trocar o modelo.

### banc-d-arguin-national-park (Mauritânia)
- Troca 1 (GRAVE): aviso oficial sem nível nem data
- Troca 2 (GRAVE): visto: não há mais visto na chegada; febre amarela
- Troca 3 (GRAVE): deserto: um só carro, noite, maré, sem socorro
- Troca 4 (leve): álcool proibido

### bazaruto-archipelago-national-park (Moçambique)
- Troca 1 (GRAVE): mergulho e voo; o que fazer se passar mal
- Troca 2 (GRAVE): ciclone e mar: o texto só manda "acompanhar"
- Troca 3 (GRAVE): autorização de entrada (ETA ou visto)
- Troca 4 (GRAVE): incêndio de dezembro de 2026
- Troca 5 (leve): aviso oficial com nível e data
- **Ajustado depois das trocas (pt):**
  - Antes: De dezembro a março faz calor, chove mais e é a temporada de ciclones no canal de Moçambique. → De dezembro a março faz calor e chove mais. A temporada de ciclones no canal de Moçambique vai de novembro a abril.
  - Antes: O Filipo destruiu hotéis em Vilankulo em março de 2024. Se houver alerta do INAM, o serviço de meteorologia de Moçambique, saia das ilhas cedo: com mar ruim os barcos param e você fica preso. → O Filipo destruiu hotéis em Vilankulo em março de 2024, e o Gezani passou junto à costa de Inhambane em fevereiro de 2026 e parou os voos. Confira o INAM, o serviço de meteorologia de Moçambique, antes de sair. Se houver alerta, saia das ilhas cedo: com mar ruim os barcos param e você fica preso.
- **Decisão:** A página dizia ciclones de dezembro a março; agora diz novembro a abril. Entrou o Gezani (fev. 2026). O alerta vermelho de 23 e 24/12 ficou de fora, porque envelhece em um dia: a página manda conferir o INAM antes de sair.

### mount-karthala (Comores)
- Troca 1 (GRAVE): alerta amarelo de 2022 e falta de socorro
- Troca 2 (leve): avisos oficiais com data
- Troca 3 (leve): visto pago em dinheiro na chegada
- **Ajustado depois das trocas (pt):**
  - Antes: De dezembro a março é a estação das chuvas e dos ciclones: a trilha fica escorregadia e o cume quase sempre está nas nuvens. → De dezembro a março é a estação das chuvas, e pode haver ciclones de novembro a maio: a trilha fica escorregadia e o cume quase sempre está nas nuvens.
  - Acrescentado: Em abril de 2026, a ilha sentiu pequenos tremores, e o observatório disse que não havia sinal anormal.
- **Decisão:** Ciclones de novembro a maio, como no aviso britânico. A página dizia dezembro a março.
- **Sem confirmar, segundo a segunda leitura:** nível de alerta atual (nenhuma página oficial achada); malária, cólera e febre amarela (as páginas lidas não detalham: consultar OMS ou o médico do viajante, fora do texto); preço de US$ 275 (não conferido).

### kawah-ijen (Indonésia)
- Troca 1 (GRAVE): máscara é equipamento exigido, não só recomendado
- Troca 2 (GRAVE): quem não deve subir e o que fazer com o gás
- Troca 3 (leve): datas de 2026 já passaram; incêndio de setembro
- Troca 4 (leve): avisos oficiais (bloco comum da Indonésia)
- **Sem confirmar, segundo a segunda leitura:** nível de alerta hoje. O último dado achado é "normal" em 21/05/2026 (VolcanoDiscovery, só o título da busca); o guia não cita nível, e o bloco comum manda conferir no MAGMA. Também não achei regra atual sobre descer ao fogo azul: o texto do guia ("pode ser proibida", só com liberação e guia) é prudente e fica. Preço de Rp 150 mil: a página oficial não mostrou valor; o guia já diz para conferir. O vizinho Raung teve mais tremores no começo de dezembro (CNN Indonesia, 04/12/2026, só título da busca).

### ganvie (Benim)
- Troca 1 (GRAVE): visto e febre amarela não são citados
- Troca 2 (GRAVE): colete "se houver"
- Troca 3 (leve): aviso oficial com nível e data
- Troca 4 (leve): água e mosquito

### kakum-national-park (Gana)
- Troca 1 (GRAVE): visto não citado; vacina obrigatória
- Troca 2 (leve): aviso oficial com nível e data; estrada; lei
- Troca 3 (leve): passarela: chuva; floresta só com guia
- **Ajustado depois das trocas (pt):**
  - Antes: Há um acampamento simples na floresta para quem quer ouvir os sons da noite; os grandes animais, como elefantes-da-floresta, são raramente vistos. → Há um acampamento simples na floresta para quem quer ouvir os sons da noite; os grandes animais, como elefantes-da-floresta, são raramente vistos. Fique sempre com o guia do parque.
