# Segunda leitura, terceira rodada, segunda metade: 36 guias prontos para gravar (24/12/2026)

**Nada foi gravado no Webflow nem publicado.** São os 36 guias que faltavam dos 72 de `ferramentas/destinos/conta2/segunda-leitura.md`.

| Fila (`ferramentas/cms/fila/`) | Guias |
|---|---|
| `seg-leitura2c-4.json` (48 itens) | caparao-national-park, serra-dos-orgaos-national-park, chapada-diamantina-national-park, chapada-dos-veadeiros-national-park, aparados-da-serra-national-park, salvador, jalapao-state-park, pantanal-matogrossense-national-park, marajo-island, serra-da-canastra-national-park, chapada-dos-guimaraes-national-park, aleutian-islands |
| `seg-leitura2c-5.json` (48 itens) | montagne-pelee, moremi-game-reserve, mount-kosciuszko, new-caledonia, pico-do-fogo, san-salvador-island, santa-ana-volcano, santorini-volcano, sint-maarten, abrolhos-marine-national-park, emas-national-park, etosha-national-park |
| `seg-leitura2c-6.json` (48 itens) | jericoacoara-national-park, piton-de-la-fournaise, sakurajima, serra-da-capivara-national-park, serra-do-cipo-national-park, stingray-city, tijuca-national-park, timanfaya-national-park, torres-strait, valdes-peninsula, vinson-massif, yellowstone-national-park |

## Antes de gravar
- **A base está em dia.** Li os 144 itens no CMS em 24/12, por volta de 11h30, só leitura: todos iguais à cópia das 10h57. As filas dos convites que mexiam em 10 destes guias já estavam gravadas e estão na base.
- A fila troca o campo `corpo` inteiro. Se alguém gravar um destes guias antes, ler de novo e rodar `monta.py`.
- Mudam só `corpo` e, onde ainda não era de hoje, `atualizado-em`. O JSON-LD não muda.
- Refazer: em `ferramentas/destinos/segunda-leitura-c2/`, `python3 monta.py filas` e depois `python3 testa.py`.

## Como foi feito
- 168 trocas nas 4 línguas, 14 delas corrigidas por mim antes de entrar (`rev.py`), e 9 ajustes para tirar contradição da mesma página (`ajustes.py`).
- Abri as fontes listadas em cada guia. A ferramenta muitas vezes entrega cópia guardada, de dias ou semanas atrás; a data de leitura não garante que a página não mudou hoje.
- Vistas só no trecho da busca, sem abrir a página: nota técnica 86/2026 da febre amarela, CDC sobre o ebola, registro federal da taxa ESTA, visto eletrônico do Brasil, Naftemporiki, gcaptain, Cowboy State Daily, Gazeta de S. Paulo, morte no Dedo de Deus, irmãos do Caparaó e taxa extra do visto americano.
- Vários fatos do Brasil só têm fonte na imprensa ou em guia de viagem. Está dito em cada guia.
- Um programa comparou números e negações das 4 línguas; olhei as diferenças. Não reli por inteiro inglês, espanhol e francês. Em português, reli atividades, roteiros e segurança, mas não a História.
- Espanhol: 24 páginas passaram de “usted” para “tú”. Reli os trechos convertidos.
- Teste automático: 144 itens, 36 guias, 0 erros. Ele não julga se o fato está certo.

## Vence logo: reler
- **santa-ana-volcano:** a prorrogação do estado de exceção acaba em 26/12/2026.
- **salvador:** boletim das praias, que sai toda semana.
- **sakurajima, piton-de-la-fournaise, montagne-pelee, aleutian-islands:** nível do vulcão.
- **yellowstone:** a regra do passe muda em 1º de janeiro.
- **santorini-volcano:** o teleférico deve reabrir depois de 15/04/2027, e as regras valem até 31/03/2027.
- **serra-da-canastra, chapada-diamantina:** trilhas fechadas e fogo.

## Achado que vale para outros guias
- **Febre amarela no Brasil:** desde 2019 o país inteiro é área com recomendação de vacina (nota técnica 86/2026 do Ministério da Saúde). A leitura dizia “em partes da Bahia” em dois guias; corrigi. Procurar a frase nos guias que não são desta metade.

## Prazos ambíguos (“até X horas antes”)
Só a lista, sem mudança. Varri 485 guias nas cópias locais: o corpo geral de 22/12 mais as filas e bases de depois. **Não é leitura do CMS de hoje.** Guia fora dessas cópias não foi visto, e outras formas de dizer o prazo podem ter escapado. As mesmas frases existem quase sempre em inglês, espanhol e francês.

**Formulário, venda, vaga ou documento: não se entende se é prazo final ou abertura**

- `baa-atoll-hanifaru-bay`: “É preciso ter passagem de volta, hospedagem reservada, dinheiro para a estadia e a declaração IMUGA, gratuita, enviada até 96 horas antes.”
- `bryce-canyon-national-park`: “O camping custava 30 dólares por noite em 2026, com reserva até 6 meses antes no North Campground.”
- `fish-river-canyon`: “Para a trilha, a agência que vende as vagas aconselha reservar até 12 meses antes.”
- `fish-river-canyon`: “A trilha tem regras: grupo de 3 a 30 pessoas, mais de 12 anos e atestado médico de até 40 dias antes.”
- `grand-teton-national-park`: “O camping é reservado no Recreation.gov até 6 meses antes; o de Jenny Lake só aceita barraca.”
- `great-wall-of-china-beijing`: “Em Mutianyu a venda abre até 15 dias antes.”
- `jaco-island`: “Preencha a declaração eletrônica até cinco dias antes.”
- `kathmandu-valley`: “Preencha o formulário no site da imigração até 15 dias antes, e leve dólares, mesmo que haja cartão.”
- `kawah-ijen`: “obrigatório, emitido até 3 dias antes da visita”
- `klondike-chilkoot-trail`: “A orientação de segurança é obrigatória: no Trail Center de Skagway para o lado dos EUA, em Whitehorse para o lado canadense, até dois dias antes de sair.”
- `ladakh`: “Preencha também o cartão de chegada pela internet, até 72 horas antes.”
- `machu-picchu`: “A partir de 1º de janeiro, dá para comprar até 365 dias antes.”
- `mount-teide`: “As vagas abrem até 56 dias antes, às segundas-feiras, às 7h de Tenerife, e as datas mais procuradas acabam rápido.”
- `phnom-kulen`: “Há também um formulário de chegada, o e-Arrival, enviado até sete dias antes.”
- `taj-mahal-agra`: “O cartão de chegada é pela internet, até 72 horas antes.”
- `taroko-gorge`: “Desde outubro de 2025, o visitante também preenche um cartão de chegada pela internet, até três dias antes.”
- `varanasi`: “Preencha o cartão de chegada pela internet até 72 horas antes.”

**Troca ou cancelamento: entende-se melhor, mas “pelo menos X antes” seria mais claro**

- `acropolis-of-athens`: “Não há reembolso, e a troca de horário vai até 2 horas antes.”
- `colosseum-ancient-rome`: “O nome só pode ser trocado uma vez, até sete dias antes.”
- `hegra-alula`: “Dá para cancelar com reembolso até três dias antes.”
- `klondike-chilkoot-trail`: “Desistiu? Devolvem a permissão inteira até 21 dias antes, e metade depois; a taxa de reserva não volta.”

## Por guia

### caparao-national-park (Brasil)
- **O que mudou:**
  - chuva, raio e cabeça d’água (GRAVE)
  - vagas de camping e reserva (GRAVE); texto corrigido por mim
  - subida de madrugada (GRAVE)
  - hipotermia
  - estrada em dia de chuva
  - cobra, aviso oficial, visto e vacina
- **Fonte aberta em 24/12/2026:** Diário do Comércio 03/12/2026 (orientação do parque); Prensa Mercosur 01/11/2026 (100 pessoas por dia no total); Estado de Minas 25/02/2026; hospitais com soro no Ministério da Saúde; EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Antecedência mínima da reserva: a leitura dizia 20 dias, mas a fonte usa os 20 dias para mudar ou cancelar. Tirei. Gratuidade: sem tabela oficial de 2026.
- **Sem confirmar, segundo a segunda leitura:** gratuidade da entrada e do camping: não achamos tabela oficial de 2026, o texto pode ficar com "confirme". Funcionamento em 25/12 e 1º/1: não informado.

### serra-dos-orgaos-national-park (Brasil)
- **O que mudou:**
  - leve barraca: abrigos fechados para dormir (GRAVE)
  - raio e cabeça d’água (GRAVE)
  - hipotermia
  - escalada: agendamento e acidente de dezembro
  - resgate, cobra, aviso oficial, visto e vacina
- **Fonte aberta em 24/12/2026:** Norma de visitação do ICMBio 01/2025 (abrigos fechados para dormir, 70 vagas por acampamento, horários, resgate com os Bombeiros); Correio 20/12/2026 (morte no Dedo de Deus); Ministério da Saúde (soro); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** A norma não mostra a data em que entrou em vigor.
- **Sem confirmar, segundo a segunda leitura:** data em que a norma 01/2025 entrou em vigor; se o ingresso volta a ser cobrado com a parceria que o ICMBio estuda para o parque em 2026.

### chapada-diamantina-national-park (Brasil)
- **O que mudou:**
  - Fumacinha não é passeio de dia de chuva (GRAVE)
  - Buracão: cânion a nado
  - sinais de tromba d’água
  - raio nos morros
  - socorro demora
  - fogo em dezembro de 2026
  - feixe de luz não aparece no verão
  - cobra, aviso oficial, visto e vacina; texto corrigido por mim
- **Fonte aberta em 24/12/2026:** Correio 21/11/2026 (Fumacinha) e 20/12/2026 (incêndio); Agência Pública 06/2025 (Pati); Olhar Digital 22/12/2026 (feixe de luz de abril a setembro); Ministério da Saúde (soro e nota técnica 86/2026 da febre amarela); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Trilhas fechadas pelo fogo de 18/12: nada achado.
- **Sem confirmar, segundo a segunda leitura:** regra oficial de guia no Pati e na Fumaça em 2026 (o texto diz "quase todos vão com guia", pode ficar); trilhas fechadas pelo fogo de 18/12: nenhuma citada na imprensa; preços de 2027 dos poços. Palmeiras (Vale do Capão) não aparece na lista de hospitais com soro.

### chapada-dos-veadeiros-national-park (Brasil)
- **O que mudou:**
  - Vale da Lua: cabeça d’água (GRAVE)
  - roteiro de 1 dia (GRAVE)
  - roteiro de 3 dias (GRAVE)
  - sinais de cabeça d’água
  - raio em campo aberto
  - trilha noturna: rio proibido
  - cobra, aviso oficial, visto e vacina
  - Ajuste: “Dias 1 e 2: as duas trilhas do parque e o Vale da Lua.” virou “Dias 1 e 2: as duas trilhas do parque e o Vale da Lua. Com chuva na região, deixe o Vale da Lua de fora.”
- **Fonte aberta em 24/12/2026:** Correio Braziliense 25/04/2026 (morte de 2019 no Vale da Lua); Catraca Livre 08/05/2026 (trilha noturna); Ministério da Saúde (soro); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Nenhuma além das do arquivo.
- **Sem confirmar, segundo a segunda leitura:** ingresso de 2027; se há trilha fechada por chuva hoje: não achamos aviso, o texto já diz que podem fechar.

### aparados-da-serra-national-park (Brasil)
- **O que mudou:**
  - queda na borda (GRAVE)
  - rio do Boi: chuva e El Niño (GRAVE)
  - raio na borda
  - segunda-feira, validade e preço
  - cobra, aviso oficial, visto e vacina
- **Fonte aberta em 24/12/2026:** Folha de Pernambuco 14/07/2025 (morte no Fortaleza); gov.uk (El Niño no sul); Ministério da Saúde (soro); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Dias, preço e validade do ingresso só em guia de viagem (Viagens e Caminhos, 21/10/2026), não no site oficial.
- **Sem confirmar, segundo a segunda leitura:** preço de 2027; funcionamento em 25/12 e 1º/1; site oficial de venda não lido; se toda a borda tem cerca (por isso o texto novo diz "com ou sem cerca"); se a estrada de Cambará ao parque ainda é de terra: o governo do RS anunciou a pavimentação da ERS-427, situação de hoje não conferida.

### salvador (Brasil)
- **O que mudou:**
  - igreja fechada (GRAVE)
  - tirar a igreja do roteiro (GRAVE)
  - Porto da Barra e correntes (GRAVE)
  - assalto e celular
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** Correio 03/06/2026 e 21/07/2026 (igreja fechada, reabertura prevista em 2029); Correio com os Bombeiros 10/09/2025 (praias); BNews com o boletim 42/2026 do Inema, de 11/12/2026; gov.uk (não reagir, praia à noite); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** O boletim das praias muda toda semana.
- **Sem confirmar, segundo a segunda leitura:** preços do museu e das baleias não reconferidos hoje: o guia já dá data e manda confirmar.

### jalapao-state-park (Brasil)
- **O que mudou:**
  - banho proibido na queda (GRAVE)
  - dunas só com condutor e agendamento (GRAVE)
  - horário e limite da serra
  - o que fazer com picada de cobra
  - avisos oficiais, visto, vacina e telefones
  - Ajuste: “Viaje com pelo menos dois carros, leve pá, compressor e combustível extra, e informe-se com os moradores sobre as condições da areia antes de cada trecho.” virou “Viaje com pelo menos dois carros, leve pá, compressor e combustível extra, e informe-se com os moradores sobre as condições da areia antes de cada trecho. Mesmo no seu carro, as dunas e a Serra do Espírito Santo pedem condutor credenciado e agendamento.”
- **Fonte aberta em 24/12/2026:** Sou de Palmas 23/04/2026, que cita a norma 02/2024 do Naturatins (dunas e serra); Gazeta de S. Paulo e outros, no trecho da busca (banho proibido na Cachoeira da Velha); Saúde do Paraná (cobra); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** A página do Naturatins não foi achada: a proibição do banho está só na imprensa. Condutor obrigatório na Cachoeira da Velha: sem confirmar.
- **Sem confirmar, segundo a segunda leitura:** condutor obrigatório também na Cachoeira da Velha: a regra de 2021 dizia que sim, a notícia de 2026 só cita dunas e serra. Estado das estradas em dezembro de 2026: não achei boletim. Preço dos fervedouros: só guia de viagem.

### pantanal-matogrossense-national-park (Brasil)
- **O que mudou:**
  - não dormir em barraca (GRAVE)
  - quantos ataques e por que não alimentar
  - estrada de dezembro em diante
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** ICMBio, página de visitação sem data (sem hotel no parque, estrada quase intransitável a partir de dezembro); Correio do Estado (morte de 2008 numa barraca); Midiamax 07/12/2026 (estudo dos dez ataques); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** “Não acampe na margem” é conselho da WAS: o ICMBio só diz onde se hospedar. O aviso americano fala do parque nacional; Porto Jofre não é citado.
- **Sem confirmar, segundo a segunda leitura:** a exceção americana fala em parques nacionais do Pantanal; Porto Jofre e o Encontro das Águas (parque estadual) não são citados: quem tem seguro ou regra de empresa deve perguntar antes. Distância mínima até a onça: a página do governo de Mato Grosso não abriu; o texto manda respeitar o condutor. O ICMBio põe a melhor época de maio a setembro; o guia diz julho a outubro para onças, o que bate com os operadores. E-mail do parque na página do ICMBio: parnapantanal@gmail.com.

### marajo-island (Brasil)
- **O que mudou:**
  - arraia: evitar e tratar (GRAVE); texto corrigido por mim
  - como se chega de verdade
  - malária no oeste da ilha
  - avisos oficiais, visto, vacina e telefones
  - Ajuste: “Soure, ligada a Belém por balsa, é uma das portas de entrada.” virou “Soure, ligada a Belém por lancha, é uma das portas de entrada.”
- **Fonte aberta em 24/12/2026:** Diário do Pará 09/06/2023 com os Bombeiros (mais de 120 acidentes); Saúde de Goiás (água quente, sem soro); Ministério da Saúde (malária, dados de 2024); pousada Solar Encanto, 13/08/2026 (barcos); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** A leitura dizia que a arraia é comum “em Soure e Salvaterra”; a fonte fala do Marajó. Corrigi. Barcos: nenhum quadro oficial de horários.
- **Sem confirmar, segundo a segunda leitura:** pororoca de até 4 m no Marajó: só Wikipedia, sem data nem local; diga "segundo a Wikipedia" ou tire a altura. Roubo a barcos no rio: a imprensa do Pará fala em queda de 55%, mas não abri os números; não pus no texto.

### serra-da-canastra-national-park (Brasil)
- **O que mudou:**
  - trilha e poço fechados (GRAVE)
  - última entrada e documento
  - cabeça d’água e ponte coberta
  - obra e combustível
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** O Tempo 25/11/2026 e Diário do Comércio 03/12/2026, que citam o protocolo do parque (fechados, última entrada às 16h, documento, obra na MG-341); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Página do ICMBio não aberta. Voos em Passos sem conferir.
- **Sem confirmar, segundo a segunda leitura:** voos comerciais em Passos: não conferi; o guia afirma que há. Diga "confira se há voo". A página de visitação do ICMBio não foi aberta: usei jornais que citam o protocolo do parque.

### chapada-dos-guimaraes-national-park (Brasil)
- **O que mudou:**
  - dias fechados e horários (GRAVE)
  - sem resgate no parque (GRAVE)
  - distância das cachoeiras
  - distância do São Jerônimo
  - estrada que fecha com chuva
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** ICMBio, página de visitação (dias fechados, horários, 150 pessoas, 4,6 km, 15 km, sem resgate); O Matogrossense 23/12/2025 (MT-251); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Situação da MT-251 hoje. Mirante da Geodésia não aparece na lista do ICMBio.
- **Sem confirmar, segundo a segunda leitura:** situação da MT-251 em 24/12/2026: não achei boletim de dezembro. Mirante da Geodésia: não aparece na lista de atrativos do ICMBio; diga "confirme se está aberto". Limite de seis por guia: não aparece na página do ICMBio.

### aleutian-islands (Alasca, Estados Unidos)
- **O que mudou:**
  - visto para brasileiros (GRAVE)
  - Great Sitkin em erupção perto de Adak
  - balsa só uma vez por mês
  - avisos oficiais e entrada
- **Fonte aberta em 24/12/2026:** Observatório de Vulcões do Alasca (laranja; nota de 27/11/2026) e Smithsonian, semana de 17 a 23/12/2026; Alaska News 30/11/2026 (balsa); KMXT 29/05/2026 (navio de 1964); gov.uk; CDC (formulário do ebola); registro federal (ESTA).
- **Dúvidas:** Taxa extra de 250 dólares no visto: as fontes divergem, e o texto diz isso. “Não vá à ilha dele” é conselho da WAS.
- **Sem confirmar, segundo a segunda leitura:** lista completa de vulcões em alerta: o boletim semanal do Observatório do Alasca de 18/12/2026 não abriu, e usei o relatório do Smithsonian, onde o Great Sitkin é o único do Alasca; "Não vá à ilha dele" é recomendação da WAS, não achei área de exclusão oficial; licença para caminhar em terras nativas de Unalaska (o guia já avisa; a corporação Ounalashka tem página de licença); frequência semanal dos voos a Adak.

### montagne-pelee (Martinica, França)
- **O que mudou:**
  - certificado de febre amarela para quem vem do Brasil (GRAVE)
  - nível de alerta, tremores e gás; texto corrigido por mim
  - avisos oficiais com data
- **Fonte aberta em 24/12/2026:** TravelHealthPro e INSPQ 26/03/2026 (febre amarela); RCI 14/11/2026 (479 tremores, amarelo); IPGP 31/08/2026 (gás e vegetação); EUA 20/08/2026; gov.uk 23/10/2026.
- **Dúvidas:** Nível em dezembro: nada achado depois de 14/11.
- **Sem confirmar, segundo a segunda leitura:** nível em dezembro de 2026 (último achado: 14/11/2026; o texto dá a data); reforma da trilha do Aileron, anunciada em 20/12/2025 para 2026, sem saber se já foi feita (pergunte ao ONF); nenhuma ordem de fechamento de trilha achada, mas também nenhuma fonte oficial dizendo que todas estão abertas; visto de brasileiro: um site de vistos (Sherpa) diz que não precisa por até 90 dias.

### moremi-game-reserve (Botsuana)
- **O que mudou:**
  - pistas que só servem sem chuva (GRAVE)
  - aviso com nível, motivo e data
  - febre amarela e entrada (GRAVE)
  - Ajuste: “Dia 2: pista até Xakanaxa (cerca de 42 km, 2,5 h), parando nas lagoas; barco no fim da tarde.” virou “Dia 2: pista até Xakanaxa (cerca de 42 km, 2,5 h), parando nas lagoas; barco no fim da tarde. Só com a pista seca e liberada: confirme com o DWNP no dia.”
- **Fonte aberta em 24/12/2026:** Daily News, do governo de Botsuana, 28/05/2026; EUA 17/06/2026; gov.uk 06/11/2026, entrada e telefones; governo da África do Sul (febre amarela).
- **Dúvidas:** Pistas depois de 28/05. Isenção de visto para brasileiros só em agência; o texto manda confirmar. Ambulância: gov.uk diz 997, os EUA dizem 992; ficou o 997, igual ao resto do portal.
- **Sem confirmar, segundo a segunda leitura:** situação das pistas e de Third Bridge depois de 28/05/2026: nada encontrado; o texto diz a data. Isenção de visto para brasileiros: só fonte comercial; o texto manda confirmar. Taxas: não reconferi.

### mount-kosciuszko (Austrália)
- **O que mudou:**
  - visto e aviso (GRAVE)
  - sinalizador é alugado e há pouco sinal de celular
  - hipotermia: sinais e o que fazer
  - descida a pé com obras; texto corrigido por mim
  - Skitube fora do inverno
- **Fonte aberta em 24/12/2026:** Parques de Nova Gales do Sul (sinalizador, celular fraco, formulário); embaixada da Austrália (visto 600 e 771, página de 2018); Saúde da Austrália 04/2026 (febre amarela); EUA 18/08/2026; gov.uk 21/12/2026.
- **Dúvidas:** A obra em Dead Horse Gap até 07/01/2027 não apareceu na cópia que abri (outubro). Tirei a data; o texto manda ver os alertas. Skitube no verão: sem confirmar.
- **Sem confirmar, segundo a segunda leitura:** o que acontece sem o certificado de febre amarela: a ficha do governo diz que a entrada não é recusada, mas o viajante passa pelo agente de biossegurança; por isso o texto diz "declarar" e "levar", não "exigido". Hora e preço do teleférico e dias do Skitube no verão: não achei; o texto manda perguntar. Km das trilhas: a página oficial aberta não traz.

### new-caledonia (Nova Caledônia, França)
- **O que mudou:**
  - febre amarela exigida de quem chega do Brasil (GRAVE)
  - mergulho e voo
  - tubarões: proibições de 2026 e onde nadar; texto corrigido por mim
  - aviso com nível, motivo e data, depois de 2024
- **Fonte aberta em 24/12/2026:** Instituto Pasteur (febre amarela); DAN (mergulho e voo); Les Nouvelles Calédoniennes 27/04 e 08/10/2026; EUA 21/05/2026; Canadá 15/10/2026; gov.uk 10/12/2025.
- **Dúvidas:** O fechamento de outubro foi por um tubarão-lixa, que o jornal diz não ser perigoso: escrevi “por precaução”. Fim da proibição em Magenta e visto de brasileiro: sem confirmar.
- **Sem confirmar, segundo a segunda leitura:** isenção de visto para brasileiros: só um site comercial (Sherpa) a afirma; o texto manda confirmar no France-Visas. Fim da proibição em Magenta: não achei; o texto não diz se ainda vale. Exigência canadense de passaporte válido por 6 meses vale para canadenses; não pus.

### pico-do-fogo (Cabo Verde)
- **O que mudou:**
  - certificado de febre amarela (GRAVE)
  - vulcão ativo e tremores
  - descida
  - aviso oficial, saúde e barco
- **Fonte aberta em 24/12/2026:** OMS e TravelHealthPro (febre amarela, malária, dengue); gov.uk 28/07/2026 (tremores, barcos, telefones); EUA 18/12/2025 (Proteção Civil, hospital).
- **Dúvidas:** Nível atual do vulcão: nenhum boletim achado, e o texto diz isso.
- **Sem confirmar, segundo a segunda leitura:** nível atual do vulcão no INMG: não achei boletim de 2026; o texto diz isso. Norma oficial do guia obrigatório: só guias de viagem; manter a recomendação. Pré-registro EASE e taxa de segurança do aeroporto para brasileiros: só um site de vistos (mundialvistos.com.br); conferir no site oficial antes de pôr no texto. Proibição de subir de 2015: é da época da erupção; não achei proibição atual.

### san-salvador-island (Bahamas)
- **O que mudou:**
  - febre amarela e visto (GRAVE)
  - espera para voar e câmara hiperbárica (GRAVE)
  - tubarões e barcos (GRAVE)
  - avisos oficiais; texto corrigido por mim
  - Ajuste: “No sul da ilha, recifes rasos de coral-chifre-de-alce e águas calmas, bons para snorkel e para quem não mergulha.” virou “No sul da ilha, recifes rasos de coral-chifre-de-alce e águas calmas, bons para snorkel e para quem não mergulha. Antes de entrar na água, leia sobre tubarões na parte de Segurança.”
- **Fonte aberta em 24/12/2026:** Turismo oficial das Bahamas (febre amarela, visto, passaporte); DAN; EUA 28/07/2026; gov.uk 28/05/2026 e segurança (tubarões e barcos).
- **Dúvidas:** “Água da torneira pode não ser segura” não apareceu nas páginas que abri: tirei. Câmara hiperbárica no Club Med só em página comercial, e o texto diz isso.
- **Sem confirmar, segundo a segunda leitura:** se todos os hotéis voltaram depois do furacão Melissa (outubro de 2025): o Club Med chamou os funcionários de volta em dezembro de 2025 (Tribune), sem notícia posterior. Confirmar com o hotel. A câmara do Club Med só aparece em páginas comerciais; em Nassau os relatos são contraditórios.

### santa-ana-volcano (El Salvador)
- **O que mudou:**
  - certificado de febre amarela para quem vem do Brasil (GRAVE)
  - vento forte fecha ou encurta a subida
  - nascer do sol: horário em dúvida
  - estado de exceção e avisos oficiais
- **Fonte aberta em 24/12/2026:** OMS, lista de 2021, e gov.uk (febre amarela); El Diario de Hoy 05/08, 20/11 e 26/11/2026 (horários e vento); El Mundo (estado de exceção de 27/11 a 26/12/2026); EUA 25/06/2026; gov.uk 05/11/2026.
- **Dúvidas:** O TravelHealthPro diz que não há exigência de febre amarela, contra a OMS e o gov.uk. Fiquei com a regra mais prudente. Horário do nascer do sol: as notícias divergem.
- **Sem confirmar, segundo a segunda leitura:** nível de atividade do vulcão em dezembro de 2026: não achei boletim do MARN, e o Santa Ana não está no relatório semanal do Smithsonian de 17 a 23/12/2026 (o texto já manda consultar); preço atual; horário do nascer do sol (texto diz a dúvida); visto de brasileiro em fonte oficial (texto manda confirmar).

### santorini-volcano (Grécia)
- **O que mudou:**
  - teleférico fechado neste inverno (GRAVE); texto corrigido por mim
  - como descer ao porto (GRAVE)
  - preço do teleférico
  - preço do teleférico
  - cruzeiros
  - onde ver o ponto de encontro
  - regras de entrada
  - avisos oficiais
  - Ajuste: “Para subir de volta, teleférico ou uma escadaria de centenas de degraus.” virou “Para subir de volta, teleférico (fechado até 15 de abril de 2027) ou uma escadaria de quase 600 degraus.”
  - Ajuste: “Tarde: teleférico ou escadaria de volta a Fira.” virou “Tarde: teleférico ou escadaria de volta a Fira. O teleférico está fechado até 15 de abril de 2027: até lá, só a escadaria.”
  - Ajuste: “Os burros que sobem e descem com turistas são alvo de críticas por maus-tratos; prefira caminhar ou o teleférico.” virou “Os burros que sobem e descem com turistas são alvo de críticas por maus-tratos; prefira caminhar, ou o teleférico quando ele reabrir (fechado até 15 de abril de 2027).”
- **Fonte aberta em 24/12/2026:** Empresa do teleférico (fechado de 01/12/2026 a 15/04/2027); CNN Grécia 27/04/2026 (regras até 31/03/2027); Naftemporiki, no trecho da busca (subida de 6 para 10 euros); gcaptain e jornais gregos (taxa de cruzeiro); gov.uk 18/12/2026; EUA 23/10/2025; VisasNews 21/12/2026 (ETIAS).
- **Dúvidas:** “A decisão pode mudar na hora se houver sismo ou temporal” não está na regra que abri: troquei por “um trecho do porto está interditado”. Tabela oficial de preço é um PDF que não abri.
- **Sem confirmar, segundo a segunda leitura:** 1) Nível de alerta do vulcão hoje: não achei número oficial; o guia não promete nenhum. 2) Nea Kameni: uma notícia de 28/04/2026 (inewsgr) fala em limite de visita às ilhotas; os jornais gregos que detalham a decisão não citam isso, e no dia seguinte saiu que a maioria das restrições caiu. O texto pode ficar, com "confirme com o barco". 3) Se há barco ao vulcão no inverno: o guia já diz que muitos param. 4) Perissa.net dá horário de inverno do teleférico, mas a página da própria empresa diz fechado; vale a empresa.

### sint-maarten (Sint Maarten, Reino dos Países Baixos)
- **O que mudou:**
  - febre amarela, visto e formulário de entrada (GRAVE); texto corrigido por mim
  - não há câmara hiperbárica; espera para voar (GRAVE)
  - avisos oficiais
- **Fonte aberta em 24/12/2026:** TravelHealthPro (febre amarela, 9 meses); governo dos Países Baixos (visto); Caribbean Journal 25/11/2026 e turismo oficial (formulário); EUA 24/08/2026 (sem câmara hiperbárica); gov.uk 10/12/2025.
- **Dúvidas:** O formulário abre 7 dias antes; a leitura dizia “até 7 dias antes”. Corrigi.
- **Sem confirmar, segundo a segunda leitura:** se o teleférico Soualiga Sky Explorer abre todos os dias (só achei páginas de venda): vale dizer "confirme com a operadora". Preço da etiqueta da Nature Foundation. Telefone dos bombeiros: as fontes divergem (919 ou 120), por isso não entrou.

### abrolhos-marine-national-park (Brasil)
- **O que mudou:**
  - credencial, batismo e espera antes de voar
  - socorro longe da costa
  - preço pode ter mudado
  - aviso oficial, visto e vacina; texto corrigido por mim
- **Fonte aberta em 24/12/2026:** Portaria ICMBio 138/2012 (credencial, menos de 12 m, oxigênio a bordo); DAN; Ministério da Saúde (febre amarela); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Ingresso depois de novembro de 2026.
- **Sem confirmar, segundo a segunda leitura:** tempo exato de travessia ("algumas horas" pode ficar); ingresso de novembro de 2026 em diante; hospital com soro em Caravelas e Prado: não aparecem na lista do Ministério da Saúde (o mais perto é Alcobaça, Hospital São Bernardo).

### emas-national-park (Brasil)
- **O que mudou:**
  - horário do amanhecer e do entardecer; texto corrigido por mim
  - portões oficiais
  - entrada gratuita
  - o que fazer com picada de cobra
  - avisos oficiais, visto, vacina e telefones
  - Ajuste: “Os acessos partem de Mineiros, Chapadão do Céu e Serranópolis.” virou “As entradas oficiais ficam do lado de Mineiros e do lado de Chapadão do Céu.”
- **Fonte aberta em 24/12/2026:** ICMBio, página de visitação (duas entradas, 8h às 17h, gratuita, condutor); Saúde do Paraná (cobra); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** A página do ICMBio não tem data e tem “2013” no endereço. Ela pede condutor para “safári”, sem dizer se vale para carro próprio: o texto manda confirmar.
- **Sem confirmar, segundo a segunda leitura:** distância do portão Bandeira a Chapadão do Céu: a própria página do ICMBio dá 30 km e 47 km; não pus número. Contato do parque: (64) 99972-8176.

### etosha-national-park (Namíbia)
- **O que mudou:**
  - visto para brasileiros
  - febre amarela: prazo e conexão
  - incêndios de 2025 e 2026
  - aviso com nível, motivo e data
- **Fonte aberta em 24/12/2026:** Ministério do Interior da Namíbia (Brasil sem visto, febre amarela, Port Health); The Namibian (16,3%, 3.746 km²); AllAfrica 17/09/2026 (Halali); Reuters 30/09/2025 (34%); EUA 15/05/2026; gov.uk 10/12/2025.
- **Dúvidas:** Prazo da estada sem visto: a ficha oficial não diz.
- **Sem confirmar, segundo a segunda leitura:** prazo da estada sem visto para brasileiros: a ficha oficial não diz (um site comercial fala em 90 dias); deixei fora. Estradas fechadas hoje por fogo ou chuva: não achei aviso. Taxas: não reconferi.

### jericoacoara-national-park (Brasil)
- **O que mudou:**
  - lados trocados nos passeios
  - Guriú fica a oeste
  - taxa atualizada e ingresso na Justiça
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** O Povo 15/10/2026 (ingresso e taxa); vários jornais de 2026 (R$ 41,50 e R$ 4,15); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Leste e oeste trocados: conferido só pela geografia e pelo plano de manejo citado no arquivo, que não reabri. Taxa de 2027.
- **Sem confirmar, segundo a segunda leitura:** isentos da taxa: guias dizem até 12 anos, acima de 60 e pessoas com deficiência, mas avisam que as listas divergem; não pus no texto. Valor de 2027: nada publicado que eu tenha achado. O INMET prevê pouca chuva no Ceará de janeiro a março de 2027: as lagoas podem encher menos.

### piton-de-la-fournaise (França, Ilha da Reunião)
- **O que mudou:**
  - data da situação
  - crise com gente dentro, gases e resgate
  - aviso com nível, motivo e data; ciclones; entrada
- **Fonte aberta em 24/12/2026:** fournaise.info, que reproduz os avisos da prefeitura de 24 e 26/10/2026; Agência de Saúde da Reunião 14/02/2026 (gases); Departamento da Reunião (112 e PGHM); Canadá, INSPQ e TravelHealthPro (sem exigência de febre amarela); gov.uk 22/10/2026; EUA 21/10/2026.
- **Dúvidas:** Situação em dezembro: nada achado, e o texto diz isso.
- **Sem confirmar, segundo a segunda leitura:** situação em dezembro: não achei aviso da prefeitura nem boletim do observatório (OVPF) depois de outubro; o texto novo diz isso às claras. Isenção de visto para brasileiros na Reunião: a página francesa só remete aos decretos; o texto manda confirmar. Obras da RN2: não reconferi.

### sakurajima (Japão)
- **O que mudou:**
  - data do alerta; texto corrigido por mim
  - data na tabela
  - em 2022 o alerta baixou, não subiu
  - pedras levadas pelo vento, vidros e lama
  - preço da balsa
  - aviso com nível, motivo e data; entrada
- **Fonte aberta em 24/12/2026:** Agência Meteorológica do Japão, boletim 112 de 21/12/2026 e nota de 27/07/2022; Prefeitura de Kagoshima 14/10/2026 (balsa); Chancelaria do Japão (visto); EUA 30/11/2026; gov.uk 19/12/2026.
- **Dúvidas:** Tirei “avisa que as erupções devem continuar”: não está no boletim, que não registrou erupção de 18 a 21/12.
- **Sem confirmar, segundo a segunda leitura:** exigência de febre amarela no Japão: não achei página oficial que a cite; não pus nada no texto. As 29 erupções de outubro: não reabri o boletim citado pelo guia.

### serra-da-capivara-national-park (Brasil)
- **O que mudou:**
  - a taxa é do município
  - sinais de insolação
  - o que fazer com picada de cobra
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** Assembleia do Piauí 18/01/2026 (taxa); Saúde do Paraná (cobra); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** Horário e guia obrigatório só em guia de viagem. Sinais de insolação: não reabri a fonte.
- **Sem confirmar, segundo a segunda leitura:** a página do ICMBio sobre visitação não abriu; horário e obrigação de guia vêm de guia de viagem. O site serradacapivara.org ainda diz que a entrada é gratuita: está desatualizado ou fala só do ingresso federal. Valor de 2027: nada achado. A distância de 30 km até o parque não foi reconferida.

### serra-do-cipo-national-park (Brasil)
- **O que mudou:**
  - fechamentos de 2026
  - Bandeirinhas em dia de chuva
  - 7 km é só a ida
  - sinais de cabeça d’água
  - raio em campo aberto
  - travessias pedem autorização
  - cobra, aviso oficial, visto e vacina
- **Fonte aberta em 24/12/2026:** Por Dentro de Minas 21/01/2026 (11 atrativos); Estado de Minas 20/03/2026 (nove portarias) e 07/2025 (travessias); Ministério da Saúde (soro); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** 7 km só de ida até a Farofa: sem medida oficial.
- **Sem confirmar, segundo a segunda leitura:** se os 11 km do Tombador são só a ida ou ida e volta: escrever "confirme na portaria" se a página for mexida; horário oficial de dezembro de 2026 (em 2025, todos os dias das 8h às 18h, com hora-limite por atrativo).

### stingray-city (Ilhas Cayman)
- **O que mudou:**
  - o que fazer se a raia ferir
  - mergulho: espera para voar e câmara
  - visto, vacina e avisos oficiais
- **Fonte aberta em 24/12/2026:** MedlinePlus (água de 40 a 45 °C, 30 a 90 minutos); Radio Cayman 06/03/2024; Cayman Compass 01/06/2026 (câmara); governo das Cayman (visto); TravelHealthPro; EUA 21/05/2026; gov.uk 29/10/2025.
- **Dúvidas:** “Não puxe o ferrão” é regra comum de primeiros socorros, sem frase na página aberta.
- **Sem confirmar, segundo a segunda leitura:** "recorde" de 113 raias (2019): a Guy Harvey Foundation cita hoje recorde de 115, sem ano, e 92 raias no último censo. O texto diz "até então", mas o quadro do topo diz só "um recorde": trocar por "raias contadas no censo de 2019". A página atual das regras do Departamento de Meio Ambiente não abriu; a regra sobre calçado só apareceu num projeto de 2006 e não entrou.

### tijuca-national-park (Brasil)
- **O que mudou:**
  - horário de entrada das trilhas; texto corrigido por mim
  - assalto e resgate
  - avisos oficiais, visto, vacina e telefones
- **Fonte aberta em 24/12/2026:** Protocolo de visitação do parque 23/02/2026 (horários); Diário do Rio 17/12/2026 (266 resgates); EUA (travel.state.gov) e Reino Unido (gov.uk) sobre o Brasil: 31/08/2026 e 17/11/2026, vale em 24/12.
- **Dúvidas:** A leitura dizia “vento forte ou temporal”; o protocolo fala em clima extremo. Corrigi.
- **Sem confirmar, segundo a segunda leitura:** assaltos em trilha em 2026: só achei notícias antigas (fechamento da trilha do Corcovado anos atrás). Não pus número nem data. A ordem de ir em grupo e perguntar antes já está no guia.

### timanfaya-national-park (Espanha)
- **O que mudou:**
  - preço oficial
  - nota sobre o preço
  - ondas na costa
  - calima
  - regras de entrada
  - avisos oficiais
- **Fonte aberta em 24/12/2026:** CACT, site e bilheteria (30 e 15 euros, 9h às 15h45, sem troca); governo das Canárias (calima); EUA 01/08/2026 (ondas, Ceuta); gov.uk 18/12/2026; VisasNews 21/12/2026.
- **Dúvidas:** Nenhuma além das do arquivo.
- **Sem confirmar, segundo a segunda leitura:** duração: o CACT diz 90 minutos de visita e cerca de 35 de ônibus; o parque diz 45 de ônibus e o guia 75 de visita. Diferença pequena, fica. Verão com horário maior: só um blog. Atividade sísmica hoje em Lanzarote: não achei página oficial aberta; o guia não promete nada.

### torres-strait (Austrália)
- **O que mudou:**
  - águas-vivas: o ano todo e socorro
  - registro antes de visitar as ilhas
  - barco de Seisia só com data confirmada
  - aviso e entrada
- **Fonte aberta em 24/12/2026:** Governo de Queensland (águas-vivas); conselho das ilhas, TSIRC; Peddells (barco); embaixada da Austrália; Saúde da Austrália 04/2026; EUA 18/08/2026; gov.uk 21/12/2026.
- **Dúvidas:** Nenhuma além das do arquivo.
- **Sem confirmar, segundo a segunda leitura:** o que acontece sem o certificado de febre amarela: a ficha do governo diz que a entrada não é recusada, mas o viajante passa pelo agente de biossegurança; por isso o texto diz "declarar" e "levar", não "exigido". Estado das estradas e da balsa do rio Jardine hoje: as páginas dos conselhos não dizem. O serviço de meteorologia (BOM, 22/12/2026) acompanha possível formação de ciclone no Golfo de Carpentária; não pus no texto porque muda em dias.

### valdes-peninsula (Argentina)
- **O que mudou:**
  - seguro de saúde
  - mergulho e voo
  - animal morto ou doente
  - aviso com nível, motivo e data; hantavírus
- **Fonte aberta em 24/12/2026:** Chancelaria argentina (seguro); DAN; WCS 2026 (gripe aviária); Cholila Online 11/2026 (hantavírus); EUA 10/07/2026; gov.uk 07/05/2026.
- **Dúvidas:** Telefone 106 no mar: a página da Armada não abriu; vem dos dados de emergência do portal.
- **Sem confirmar, segundo a segunda leitura:** febre amarela: não achei exigência argentina para quem chega do Brasil, mas também nenhuma página oficial que diga que não há; não pus nada. Preços da entrada e dos barcos e estado das estradas: não reconferi. O texto em espanhol da página usa "usted".

### vinson-massif (Antártida)
- **O que mudou:**
  - sinais de mal de altitude
  - aviso oficial e hospital
  - licença de quem vai por conta própria
  - operador único só no Vinson
  - visto chileno de várias entradas
- **Fonte aberta em 24/12/2026:** CDC (altitude); EUA 23/09/2025; gov.uk 10/04/2025; Adventure Consultants 2026-27 (ALE e visto chileno).
- **Dúvidas:** Altitude dos acampamentos: a página diz 2.780 e 3.770 m; a agência, cerca de 2.700 e 3.850 m. Não mexi.
- **Sem confirmar, segundo a segunda leitura:** licença exigida de brasileiros em expedição própria: a página do gov.br está restrita; por isso o texto manda consultar o governo. Notícia de acidente nesta temporada: não achei. O guia manda confirmar com a agência, mas não cita canal oficial: a troca 2 resolve.

### yellowstone-national-park (Estados Unidos)
- **O que mudou:**
  - Uncle Tom’s Trail está fechada
  - frio, gelo e avalanche no inverno
  - passe de não residente em 2027; texto corrigido por mim
  - avisos oficiais e entrada
- **Fonte aberta em 24/12/2026:** Serviço de Parques (inverno e taxas); Departamento do Interior (passe em 2027); Cowboy State Daily 31/12/2023 (escadaria fechada); gov.uk; CDC.
- **Dúvidas:** “Dias grátis só para residentes”: o site do parque lista os dias sem essa limitação, e um site de turismo diz o contrário. O texto manda confirmar. Carro alugado: não citado na fonte oficial, tirei.
- **Sem confirmar, segundo a segunda leitura:** fechamento de Uncle Tom’s Trail em página oficial (só achei a Wikipédia, que cita o parque); se o passeio de snowcoach conta como tour comercial para a taxa de 2027 (pergunte à empresa); datas exatas de reabertura das estradas em 2027 (o NPS fala em meados de abril). Página não aberta: https://www.nps.gov/yell/planyourvisit/operating-dates.htm, porque a permissão foi negada; usei a página de horários no lugar.
