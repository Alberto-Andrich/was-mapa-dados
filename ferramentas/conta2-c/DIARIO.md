# Diário da WAS Conta 2 C
Hora de Brasília. Nada se apaga: o que muda ganha outra linha.

## Situação
| Item | Lote | Situação |
|---|---|---|
| scott | 1 | entregue; a Conta 1 já pegou |
| nilo | 1 | entregue; a Conta 1 já pegou |
| machupicchu | 1 | entregue; a Conta 1 já pegou |
| evolucao | 1 | entregue; a Conta 1 já pegou |
| voltaaomundo | 2 | entregue; a Conta 1 já pegou |
| pirireis | 2 | entregue; a Conta 1 já pegou |
| gusmao | 2 | entregue; a Conta 1 já pegou |
| cerrotorre | 2 | entregue; a Conta 1 já pegou |
| mapavinland | 3 | entregue; a Conta 1 já pegou |
| primeirosamericanos | 3 | entregue; a Conta 1 já pegou |
| Sobreviventes: lista de 6 | B | aprovada pelo Alberto |
| grafton | B | enviado (RETORNO-4) |
| polaris | B | enviado (RETORNO-4) |
| kodayu | B | enviado (RETORNO-4) |
| wager | B | enviado (RETORNO-4) |
| karluk | B | enviado (RETORNO-4) |
| jessop | B | enviado (RETORNO-4) |
| fim-do-mundo: fontes A, B, C, D | P2 | conferidas |
| fim-do-mundo: texto v2 em português | P2 | pronto |
| fim-do-mundo: en, es, fr | P2 | pronto (RETORNO-5) |
| segurança: A, B, C, D | P3 | enviado (RETORNO-6) |
| encontros: 4 rascunhos | P3 | prontos (RETORNO-7) |
| encontros: leitura dos 5 da Conta 1 | P4 | enviado (RETORNO-8) |
| encontros: lote A | P4 | enviado (RETORNO-9) |
| encontros: lote B | P4 | enviado (RETORNO-10) |
| encontros: lote C | P4 | enviado (RETORNO-11); 27 fora |
| encontros: lote D | P4 | enviado (RETORNO-12). PROMPT-4 terminado |
| perfil de Silvio Martins | P5 | enviado (RETORNO-13). PROMPT-5 terminado |
| perfil de Chicco Mattos | P6 | enviado (RETORNO-14), falta o retrato. PROMPT-6 terminado |

## Pedidos para a Conta 1
1. O `CASOS` e a data "Fontes consultadas em 24 dez. 2026" (`CON`) de ferramentas/tribunal/monta.py são fixos. Para os casos novos, a data certa é a do dia da pesquisa. A cópia em ferramentas/conta2-c/tribunal/monta.py já usa 27 dez.
2. Cada caso novo traz `NOMES` (nomes de fontes nas 4 línguas) dentro do próprio arquivo. Juntar em nomes_fontes.py na hora de publicar.

3. O perfil de Speke (v1/mapa-aventura/exploradores/exploradores-1-pt.json, -2-pt.json e busca) diz que ele "descobriu" o lago Vitória. Sugestão: "o primeiro europeu a ver".

4. O perfil de Wallace e o "Neste dia" dizem que a ideia veio em Ternate. As fontes deixam a dúvida entre Ternate e Gilolo (Halmahera): vale acrescentar. O perfil de Ali data o retrato dele de fev. 1862; o Commons diz 1872.

5. v1/neste-dia e a linha do tempo dizem que Oates saiu em 17 de março de 1912. O diário de Scott não garante o dia ("16 ou 17"). Sugestão: "por volta de". A linha do tempo e as rotas dão 18 km até o depósito; são 11 milhas geográficas, uns 20 km.

6. O perfil de Hiram Bingham (cópia de 16/12) diz duas vezes que Yale começou a devolver as peças em 2012. Foi em março de 2011; o último lote chegou em nov. de 2012.

7. Perfil de Gusmão, 4 línguas: junta os quatro metros ao dia 8 de agosto e à Casa da Índia. Nos depoimentos, os quatro metros são do dia 5; o dia 8 é outra notícia.
8. Mapas: Elcano voltou "com 18 homens"; são 18 contando com ele. A partida de Magalhães aparece com 240 e com 270 homens: acertar um número só, com fonte.
9. Ficha do Enrique (ferramentas/destinos/conta2/exploradores/enrique.py), antes de ir ao ar: o testamento diz "Malega", lido com dúvida como Malaca.

10. Monte Verde: em 2026 a data de 14.500 anos foi contestada na Science (março) e defendida por Dillehay (agosto). A página /accidental-discoveries/monte-verde-mastodon ainda a dá como certa na busca. A correção está em dossies/conferencia-seguranca/DADOS-VELHOS-2026-12-24.md: aplicar antes de publicar este caso.

## Passos
- 27/12 11h58: chat renomeado, repositório anexado com push e clonado (commit 32e3157f).
- 27/12 11h58 a 12h: lidos REGRA-QUALIDADE, MISSAO-TRAFEGO-SEO, LEIA, LISTA, COLECAO, LEITURA-FINAL, _base.py, brasil.py, polo.py, everest.py, monta.py, nomes_fontes.py, fotos_casos.py e a nota dos Sobreviventes.
- 27/12 12h00: criada a pasta tribunal/ com cópia de _base.py e de monta.py (mais conferências: citação longa, foto completa, fonte sem link), fotos.py, COMO-ESCREVER.md e COMO-CONFERIR.md.
- 27/12 12h00: decisão: o prompt permite descrição de busca até 185 letras, mas o monta.py da Conta 1 recusa acima de 160. Fico em 160, que serve para os dois.
- 27/12 12h00: o terminal não alcança o Wikimedia Commons (rede bloqueada). As fotos são conferidas pela leitura de páginas e pelo navegador em nuvem.
- 27/12 12h03: Lote 1 em pesquisa e escrita. Escrevem: A = scott, B = nilo, C = machupicchu, D = evolucao. Quem confere cada caso será outro assistente.
- 27/12 12h13: enquanto o Lote 1 é escrito, montada a lista de 6 Sobreviventes (sobreviventes/LISTA.md), com a pesquisa que a Conta 2 já tinha feito em 24/12. Espera o sim do Alberto.
- 27/12 12h13: o assistente C (machupicchu) parou à espera de permissão do Alberto para abrir páginas. Avisado.
- 27/12 12h17: evolucao escrito por D (casos/evolucao.py), monta.py OK. Passou do limite de páginas (cerca de 30). Recusaram: Wikisource e Wikipédia. Dúvidas passadas ao leitor: dia da publicação da Origem, três citações literais, foto da estátua de Ali e Wallace. Confere: assistente E.
- 27/12 12h20: scott escrito por A, nilo por B, machupicchu por C; os três com monta.py OK. Todos passaram do limite de cerca de 20 páginas abertas (30 a 45): fica anotado para o próximo lote.
- 27/12 12h20: leitores: F = scott, G = nilo, H = machupicchu. Nenhum escreveu o caso que confere.
- 27/12 12h20: recusaram ou falharam: Gutenberg (diário de Scott e livro de Speke, permissão sem resposta a tempo), OpenEdition (verificação contra robôs, não contornada), Commons (excesso de pedidos por alguns minutos).
- 27/12 12h20: achado: os perfis de Speke em v1/mapa-aventura/exploradores (1-pt e 2-pt) e na busca dizem que ele "descobriu" o lago. Destoa do caso. Virou pedido 3 à Conta 1.
- 27/12 12h26: evolucao: segunda leitura feita por E, veredito PODE. Dois erros de fato corrigidos: Hooker leu o texto de 1844 só em 1847; a citação de Wallace é "strictly just to both parties". Foto da estátua de Singapura trocada pela página impressa de 1858 (direito da escultura em dúvida). Detalhes em leituras/evolucao.md.
- 27/12 12h26: o leitor G (nilo) parou à espera de permissão do Alberto para abrir uma página. Avisado.
- 27/12 12h26: Lote 2 começou: voltaaomundo, escreve I.
- 27/12 12h26: decisão: foto só com licença clara. Ficam fora "sem restrições conhecidas", foto de obra recente e foto de foto alheia.
- 27/12 12h27: scott: segunda leitura feita por F, veredito PODE. Caiu a frase sem segunda fonte sobre os cães; a conta do One Ton agora aparece como conta da WAS; o condutor é Dmitriy Girev (Canterbury Museum). Corpo com cerca de 800 palavras, um pouco acima do guia. Acusações a Meares lidas só em resumo e atribuídas a May.
- 27/12 12h27: pirireis: escreve J.
- 27/12 12h34: nilo: segunda leitura feita por G, veredito PODE. A nascente de 2006 passou a "em disputa", com os dois lados; entraram Nalubaale, baganda, basoga e Bunyoro; Stanley ganhou as datas de 1875; reserva da foto trocada por domínio público. Corpo com 769 palavras.
- 27/12 12h34: gusmao: escreve K. O assistente J (pirireis) parou à espera de permissão do Alberto. Avisado.
- 27/12 12h36: machupicchu: segunda leitura feita por H, veredito PODE. Entraram Toribio Richarte, Anacleto Álvarez, Béjar Ugarte e a chegada do último lote de Yale; foto de Arteaga trocada (direito da original não declarado). Corpo com 837 palavras, o maior; o modelo brasil.py tem 773.
- 27/12 12h36: a conversa principal leu os 4 casos em português e trechos em en, es e fr. Trocou uma citação de Burton não vista no original por paráfrase (nilo, en) e uma frase torta em inglês (evolucao).
- 27/12 12h36: criados junta.py, SEGUNDA-LEITURA.md e FOTOS.md. Lote 1 pronto. cerrotorre: escreve L.
- 27/12 12h37: RETORNO-1 gravado, enviado ao GitHub e mostrado ao Alberto. Commit do lote: 57262efde.
- 27/12 12h40: pirireis escrito por J, monta.py OK. Recusou: archive.org (livro de McIntosh, não contornado); Wikisource e um artigo da Nature não abriram. Confere: M.
- 27/12 12h42: cerrotorre escrito por L, monta.py OK. Recusou: PlanetMountain (não contornado). Falta melhor voz de Maestri: pedido ao leitor. Confere: N.
- 27/12 12h46: voltaaomundo escrito por I e gusmao por K, os dois com monta.py OK. Recusaram: Berita Harian, OpenEdition, Unesco, Smithsonian (não contornados). Conferem: O = voltaaomundo, P = gusmao.
- 27/12 12h46: já existe a ficha do Enrique em ferramentas/destinos/conta2/exploradores/enrique.py, ainda fora do ar. Quando entrar, ligar os dois.
- 27/12 12h46: o leitor M (pirireis) parou à espera de permissão do Alberto. Avisado.
- 27/12 12h48: cerrotorre: segunda leitura feita por N, veredito PODE. Mais voz de Maestri (2009, 2015, carta do filho em 2022); restos de Egger com as duas datas; foto do corpo trocada. Decisão: ficou fora a acusação de Garibotti e Cordes sobre o destino da câmera, por tratar de mortos com família viva. Lacuna: nenhuma fonte argentina sobre a disputa. A conversa principal leu o texto em português.
- 27/12 12h48: Lote 3 começou: mapavinland, escreve Q.
- 27/12 12h53: voltaaomundo: segunda leitura feita por O, veredito PODE. Um erro de conta corrigido (Sumatra não fica mais longe de Cebu que Malaca). Entrou fonte malaia de 2009. O texto diz que ninguém anotou a versão de Enrique. A conversa principal leu o texto em português.
- 27/12 12h53: primeirosamericanos: escreve R.
- 27/12 13h03: pirireis: segunda leitura feita por M, veredito PODE. Três fontes fracas trocadas; corrigido: na nota do mapa, quem afastava os portugueses eram as cobras, não o calor; a Unesco inscreveu o próprio mapa, em 2017. A conversa principal leu o texto em português.
- 27/12 13h03: mapavinland escrito por Q, monta.py OK. Confere: S.
- 27/12 13h04: gusmao: segunda leitura feita por P, veredito PODE. Achados dois defensores antigos do voo do padre (São Leopoldo e uma biografia de 1817); o motivo da fuga aparece como incerto, e a religião só como palavra do irmão à Inquisição. A conversa principal leu os 4 casos do lote em português e trechos nas outras línguas.
- 27/12 13h04: Lote 2 pronto, dois dias antes do prazo. FOTOS.md e SEGUNDA-LEITURA.md refeitos.
- 27/12 13h04: falha: um push não subiu porque um assistente gravava um arquivo na hora. Repetido e certo.
- 27/12 13h04: RETORNO-2 gravado, enviado ao GitHub e mostrado ao Alberto. Commit do lote: 4cc96085d.
- 27/12 13h05: primeirosamericanos escrito por R, monta.py OK. Achado: a idade de Monte Verde está em disputa desde março de 2026 (pedido 10 à Conta 1). Confere: T.
- 27/12 13h07: mapavinland: segunda leitura feita por S, veredito PODE. Um erro corrigido (o "mil vezes" é sobre ferro e cobre nos livros que acompanham o mapa). Entrou a objeção à acusação contra Josef Fischer. Corpo com 821 palavras. A conversa principal leu o texto em português.
- 27/12 13h13: primeirosamericanos: segunda leitura feita por T, veredito PODE. Entrou a escavação de setembro de 2026 em Monte Verde, que o caso não tinha. Corrigidos: a posição de Eduardo Góes Neves, a data da separação genética e a crítica dos macacos-prego. A conversa principal leu o texto em português.
- 27/12 13h13: complemento ao pedido 10: DADOS-VELHOS-2026-12-24.md para em agosto (falta a escavação de setembro) e a carta de 5/5/2026 é encabeçada por Michael Waters, não por Davis e Holliday.
- 27/12 13h13: conferência final: os 10 casos com monta.py OK, nenhum título ou descrição repetido, nenhum endereço já em uso, nenhum contato pessoal na pasta. Lote 3 pronto. Tarefa A terminada.
- 27/12 13h13: RETORNO-3 gravado, enviado ao GitHub e mostrado ao Alberto. Commit do lote: 9d6a8ca27. Fila parada só à espera do sim do Alberto para os Sobreviventes.
- 27/12 13h17: Alberto respondeu: pode escrever as 6 histórias dos Sobreviventes; a acusação do Cerro Torre fica fora. Sobre o tamanho dos casos, pediu explicação; sugeri manter cerca de 800 palavras.
- 27/12 13h17: novo jeito de fechar, pedido por ele: primeiro tudo pronto, depois as perguntas, depois UM prompt de retorno só. Os RETORNO-1, 2 e 3 não foram colados na Conta 1 e serão substituídos por um único.
- 27/12 13h18: criados confere.py, COMO-ESCREVER.md e COMO-CONFERIR.md dos Sobreviventes. Escrevem: U = grafton, V = polaris, X = kodayu, Z = wager. karluk e jessop entram quando abrir vaga (até 4 ao mesmo tempo).
- 27/12 13h21: Alberto decidiu: os casos do Tribunal ficam com o tamanho que têm, sem corte e sem nova conferência.
- 27/12 13h26: grafton, polaris e wager escritas, confere.py OK. Recusaram: NZETC, Papers Past e uma cópia no archive.org (não contornados). Escrevem agora: AA = karluk, BB = jessop. Confere grafton: CC.
- 27/12 13h26: pergunta guardada para o Alberto: a foto real do grupo do Polaris (1873) mostra crianças; a regra da série é criança sem rosto.
- 27/12 13h27: kodayu escrita por X, confere.py OK; a conta das 17 pessoas fecha, com nomes. Site do governo brasileiro pediu CAPTCHA: usada a Câmara dos Deputados. Confere polaris: DD. AA (karluk) parou à espera de permissão do Alberto. Avisado.
- 27/12 13h36: grafton: segunda leitura por CC, PODE. Conselho de segurança errado corrigido (distâncias dos animais no DOC, nov. 2026). Lista de mortos reduzida aos nomes confirmados. A conversa principal conferiu a foto de abertura no Commons. Decisão: o relato de canibalismo, de fonte secundária, fica fora, pela mesma razão do Cerro Torre.
- 27/12 13h36: polaris: segunda leitura por DD, PODE. Quem costurava para os homens era Mequ, não Taqulittuq. Nomes postos na forma que a WAS já usa nos perfis (Ipiirvik, Mequ), com a outra forma ao lado.
- 27/12 13h36: jessop escrita por BB, OK. Conferem: EE = kodayu, FF = wager, GG = jessop.
- 27/12 13h40: karluk escrita por AA, OK. Confere: HH. O leitor FF (wager) parou à espera de permissão do Alberto. Avisado. A conversa principal leu karluk e jessop em português.
- 27/12 14h02: jessop: segunda leitura por GG, PODE. A conversa principal tirou o nome de um pescador que só aparecia numa página sem fonte.
- 27/12 14h02: karluk: segunda leitura por HH, PODE. O texto agora traz o erro de Bartlett e o de Stefansson, segundo Cavell; entrou o yupik de Naukan no cabo Leste. Itamaraty pediu teste contra robôs: não contornado, ficou o aviso do Canadá.
- 27/12 14h02: kodayu: segunda leitura por EE, PODE. Mastro foi cortado, não levado; a filha do chefe morta em Amchitka ganhou o nome, Oniinshi. Onze nomes japoneses sem leitura confirmada, e o texto avisa.
- 27/12 14h05: wager: segunda leitura por FF, PODE. Quem mandou Olleta buscar Hamilton foi o governador de Chiloé; entrou uma linha sobre os kawésqar de hoje; o 137 foi confirmado em página chilena de 30/06/2026. Ficou fora a acusação de Byron contra Olleta, palavra de um só.
- 27/12 14h05: as 6 histórias dos Sobreviventes prontas, todas com confere.py OK e PODE. FOTOS.md e SEGUNDA-LEITURA.md gerados. Falta só a resposta do Alberto sobre a foto do Polaris; depois sai o prompt de retorno único.
- 27/12 14h08: Alberto autorizou a foto do grupo do Polaris com as crianças. Virou a abertura; imagem e licença conferidas pela conversa principal.
- 27/12 14h09: visto no GitHub: a Conta 1 já pegou os 10 casos do Tribunal; 8 estão no ar e 2 no lote 3 dela, com Monte Verde em correção. O prompt de retorno não pede nada disso de novo.
- 27/12 14h09: RETORNO-4 gravado: é o prompt único, no lugar do 1, 2 e 3.
- 27/12 14h25: PROMPT-2 lido (reportagem "Onde é o fim do mundo?"). Parar hoje até as 22h, com o último push feito. Tribunal e Sobreviventes: não mexer mais.
- 27/12 14h25: criada a pasta fim-do-mundo/ com cópia do texto e dos dados e as instruções. Conferem: A = capítulos 1 e 2 e fecho; B = 3 e 4; C = 5 e 7; D = 6, 8, 9 e linha do tempo.
- 27/12 14h49: fim-do-mundo: partes A, B e D entregues (fontes abertas, correções e números). Falta a C. A conversa principal refez as contas de distância: batem com as da Conta 1.
- 27/12 14h50: fim-do-mundo: parte C entregue. Erros graves achados nas quatro partes: duas Rachel misturadas em St. Kilda; hantavírus confirmado, não só suspeito; a tábua dos Turner não foi achada; cenas de Supai e Medog sem apoio na fonte. A conversa principal monta o texto v2.
- 27/12 14h54: fim-do-mundo: TEXTO-PT-v2.md pronto, 2.992 palavras no corpo, sem marca [REPARO], com 143 fontes conferidas no fim. CONFERENCIA.md pronta. dados.json, textos.json (pt) e mapa.json corrigidos. gera.py testado numa cópia fora do repositório: as nove peças saem. Escrito pela conversa principal; correções das partes A a D.
- 27/12 14h54: decisões: páginas que podem descrever o lugar de povos isolados ficam fora da lista de fontes do texto; "doenças" saiu do motivo do isolamento porque a fonte só fala em massacres; polo da Antártica fica em 903 km, com nota sobre a estação do busto.
- 27/12 14h54: começam as traduções para inglês, espanhol e francês, um assistente por língua.
- 27/12 14h58: fim-do-mundo: segunda leitura do português feita por outro assistente (LEITURA-PT.md, 20 pontos). Aceitos 19 deles e mais um acerto ("tonel"); o ano da onda de 2006 foi confirmado na UFES. Texto v2 final: 2.995 palavras. Mudanças para as traduções em MUDANCAS-PT.md.
- 27/12 14h58: links das páginas que podem descrever o lugar de povos isolados tirados de CONFERENCIA.md e das partes.
- 27/12 14h58: traduções em inglês e espanhol entregues; francês no fim. Agora cada língua é lida por outro assistente.
- 27/12 15h02: fim-do-mundo: inglês, espanhol e francês prontos. Traduziu um assistente por língua; leu outro (LEITURA-EN, -ES, -FR). Conferido por script: mesmos 164 links, mesmas marcas e títulos, nenhum travessão, JSON com as mesmas chaves. textos-en/es/fr juntados em info/textos.json. mapa.json acertado conforme as leituras.
- 27/12 15h02: decisão: nas traduções, o aviso da Rússia e o "Aventure-se" mandam o leitor ao governo do país dele, e não ao Itamaraty.
- 27/12 15h02: gera.py rodado fora do repositório nas quatro línguas: 36 peças, nada passa da tela.
- **Pedidos para a Conta 1** (27/12 15h02): gera.py, linha 82, o "a" fixo entre dois números. Ver RETORNO-5.md.
- 27/12 15h02: RETORNO-5.md escrito. PROMPT-2 terminado. Parado até o Alberto mandar.
- 27/12 15h30: por ordem do Alberto, o parágrafo sobre Bruno Pereira e Dom Phillips saiu do capítulo 6, nas quatro línguas, com as quatro fontes dele. Respostas dele no item 5 do RETORNO-5.md. Parado de novo.
- 27/12 15h47: PROMPT-3 lido. Tarefa 1: textos de hoje montados a partir do backup mais novo mais as filas aplicadas (fora do repositório). Quatro assistentes relendo: A = El Salvador, "tempos de tensão", Jordânia, Emirados, Cuba; B = Rússia, Malvinas, Uganda, Ruanda, Hunza, Himalaia; C = vulcões e fichas do mapa; D = Egito, K'gari, Bolívia, Tailândia, Rota da Seda, Socotra, Galápagos.
- 27/12 16h03: segurança: partes A (14 trocas), B (74) e D (14) entregues. C (vulcões) em andamento. Começa a segunda leitura, por outros assistentes, e o primeiro rascunho de Encontros.
- 27/12 16h24: segurança: segunda leitura de A, B e D pronta (PODE em todas). LISTA.md e TROCAS.json montados; falta a segunda leitura de C. Rascunhos: Goss e Dinelli pronto; Guillaumet, Sacagawea e Crowther em escrita.
- 27/12 16h43: segurança terminada: segunda leitura de C feita pela conversa principal. LISTA.md, TROCAS.json (115) e RETORNO-6.md prontos.
- 27/12 16h48: segurança: o assistente da letra C entregou a segunda leitura completa (10 trocas PODE, com palavras acertadas). TROCAS.json e LISTA.md refeitos. Encontros: Goss e Dinelli escrito e conferido; Guillaumet e Crowther escritos, em conferência.
- 27/12 16h53: Encontros: os 4 rascunhos escritos e conferidos por outro assistente, todos PODE. RETORNO-7.md escrito. PROMPT-3 terminado. Parado até o Alberto mandar.
- 27/12 17h26: PROMPT-4, QUADRO e DECISOES lidos. Tarefa 1: leitura cruzada de 5 Encontros. Tarefa 2: 22 Encontros em 4 línguas, lotes A a D. Horas marcadas no quadro.
- 27/12 17h37: o Alberto autorizou, por escrito, abrir qualquer link necessário para esta tarefa.
- 27/12 17h42: leitura cruzada terminada (5 textos, 22 trocas). RETORNO-8.md. Lote A: 8, 12 escritos e em segunda leitura; 13, 14, 15, 25 em escrita. Lote B começou (11, 16).
- 27/12 17h54: Encontros, lote A pronto (8, 12, 13, 14, 15, 25), com segunda leitura. RETORNO-9. Lote B em escrita.
- 27/12 18h05: rascunhos de 11, 16, 19 e 20 escritos, em segunda leitura; 17, 18, 21 e 22 em escrita.
- 27/12 18h15: lote B pronto (11, 16, 17, 18, 19, 20), com segunda leitura. RETORNO-10. Lotes C e D em escrita.
- 27/12 18h27: lote C pronto (21, 22, 23, 24), com segunda leitura. O 27 (Klink) ficou fora: só uma fonte para o encontro. RETORNO-11. Lote D em segunda leitura.
- 27/12 18h35: lote D pronto (30 a 34), com segunda leitura. RETORNO-12, retorno único do PROMPT-4. Parei. Nada pendente de push.
- 27/12 18h38: Alberto respondeu às 2 perguntas. DECISOES e RETORNO-12 atualizados. Nenhuma pergunta aberta.
- 28/12 12h12: PROMPT-5 começado: perfil de Silvio Martins. Pesquisa.
- 28/12 12h51: Silvio: corpo em 4 línguas, campos, fontes e fotos prontos. Vai para a segunda leitura.
- 28/12 12h57: Silvio: segunda leitura PODE, trocas aplicadas. RETORNO-13. Terminei. Nada pendente de push.
- 28/12 15h21: PROMPT-6 começado: perfil de Chicco Mattos. Pesquisa.
- 28/12 16h03: Chicco: segunda leitura PODE, todas as trocas aplicadas. RETORNO-14. Terminei. Nada pendente de push.
