# Fila de trabalho do coordenador

O que ainda precisa de um assistente quando houver vaga. O limite é de 20 trabalhando ao mesmo tempo.

- **1ª PRIORIDADE (Alberto 20/12 21h00): grande reportagem Heinz Stücke**, começar quando o Alberto avisar que vai dormir. Prompt: `ferramentas/reportagens/heinz-stucke-PROMPT.md`; pendência 16 em `dossies/PENDENTES-ALBERTO.md`. Até lá, seguir a fila normal de chat em chat e lembrá-lo no fim de cada resposta.
- [x] FEITO 21/12 00h27 (wascatgaleria 1.0.0, só espelho): ~~Beto Pandiani e Igor Bely na galeria de Grandes exploradores~~ — os perfis já existiam; faltavam no bloco "Explore por categoria". Texto antigo: (perfis nas 4 línguas, fatos conferidos em fonte fidedigna, foto livre ou pedir ao Alberto).
- **Plantão, categoria História (Alberto 20/12 21h33):** acompanhar a Linha do tempo e o Neste dia ("O que aconteceu hoje na aventura") do portal e publicar no Plantão as entradas do dia, com "Há X anos" e link para a página do fato dentro do portal da WAS (não para fonte externa). Fazer a cada rodada de notas.
- **Mapa da aventura (capa nova da home), Alberto 20/12 21h36:** adorou ("ficou maravilhoso"); sentiu falta dos ícones das outras camadas (vulcões, naufrágios, cavernas etc.). Não mexer agora; olhar depois (é o item A1(b) do relatório: versão 2 com os símbolos das camadas).
- **Widget no celular para aprovar as rodadas do Plantão** (Alberto 20/12 22h48): mostra a rodada pendente e abre a conversa de aprovação; fazer depois que a rotina rodar a 1ª vez.
- **Home (Alberto 20/12 21h14): painel do Plantão WAS logo abaixo do mapa (2º item da home)**: 2 destaques grandes (qualquer categoria) + fileira de 5 cards pequenos, um de cada: Terra, Oceanos, Espaço, Aventura, História, sem repetir os de cima.

- Perfil de Pei Xiu, dos Heróis Invisíveis. O texto está em `ferramentas/herois/saida/`, se o fork a1889 não terminar.
- Heróis Invisíveis: depois do Pei Xiu, Al-Idrisi, Piri Reis, Waldseemüller, Mercator, Ortelius, Inō e Zacuto, e assim por diante.
- Bonpland ligado a Havana.
- Linha do tempo, Neste dia, Recordes e Descobertas: aguardam o OK do Alberto (perguntas 39, 40 e 41).
- Perfis candidatos: Paul Pelliot (Grandes exploradores; Stein feito em 13/12); Raymond Dart, Klaus Schmidt, Tom Dillehay, George Bass, Alceu Ranzi, Sammy Kogvik (Heróis Invisíveis).
- Neste dia: buscar fotos e completar textos dos 129 fatos fora do ar (backup-webflow/neste-dia-113-2026-12-13/PENDENTES-SEM-FOTO.md) e nova busca de fatos para os dias com menos de 3, sempre com imagem e texto contextualizado (Alberto 13/12 18h16).

## REGRAS do Alberto (13/12, valem sempre)
- Toda informação do site é conferida em fonte fidedigna antes de entrar. Nada "de memória".
- Neste dia (e similares): todo fato precisa de foto de licença livre e texto com contexto, nas 4 línguas.
- Sem retrato livre: usar foto do lugar e anotar para encomendar ilustração de retrato (lista: Wally Herbert, Paul-Émile Victor, Caroline Mikkelsen, Luis Marden, Nathaniel Palmer).
- Foto de ~1.000 px aceitável; abaixo disso, procurar substituta (Explorer 3, 528 px).

- (13/12 19h57, Alberto) Quando uma data ou fato depende do critério (fuso, calendário, fonte, interpretação), o texto apresenta as opções, quantas forem, explicando cada uma. Não escolher uma só em silêncio. Isso é regra.


- (13/12 21h14, Alberto) Tráfego: nunca abrir muitas páginas do site para conferir (estouramos os 50 GB do Webflow). Conferir por AMOSTRAGEM, poucas páginas. Para levantamentos, usar a API do Webflow (scripts, CMS, páginas), que não gasta tráfego do site. Se um pedido exigir abrir muitas páginas, alertar o Alberto antes. Isso é regra.

## Coleções pelo Cloudflare (pedido do Alberto, 13/12 20h47)
1. (14/12: Perrengues, Descobertas e Biblioteca FEITOS, rotas serie-home e livros-home) Home: todas as seções de coleção sorteiam a partir da coleção inteira vinda do Worker (como Destinos): Grandes exploradores (hoje 136 fixos no HTML, CMS tem 194), Biblioteca (lista Webflow, limite 100), Perrengues, Descobertas por acaso. Uma coleção de cada vez.
2. Depois: avaliar o mesmo para as páginas de coleção (listas do Webflow limitadas a 100 itens por lista).
3. (14/12 09h00: levantamento feito, dev/levantamento-limite-100-2026-12-14.md; Biblioteca com complemento pela Cloudflare 14/12 09h55; Grandes exploradores com complemento 14/12 10h10; verificação semanal agendada às segundas 10h17) (Alberto, 20h50) Levar a solução do Cloudflare para o SITE TODO: mapear todas as listas de coleções CMS (home, páginas de coleção e outras páginas) que dependem do limite de 100 itens do Webflow (sorteios, listagens, contagens) e passar cada uma a ler a coleção inteira pelo Worker. Primeiro a análise (lista de onde acontece), depois uma de cada vez.
4. (Alberto, 20h49) Selos de idioma dos livros: borda de baixo e contraste também no tema escuro (feito em ajustes-1.0.1; conferir em vários livros e idiomas).
5. (Alberto, 21h30) Depois da fila: caprichar no perfil de aventureiro da WAS de Vicente Albanez (mergulhador, instrutor, pioneiro do mergulho adaptado no Brasil; reportagens no Fantástico e talvez Jornal Nacional). Pesquisar em fontes fidedignas antes de escrever.

## Fila de CONTEÚDO (Alberto, 13/12 21h49), nesta ordem, depois das tarefas técnicas em andamento
1. Perfil de aventureiro da WAS: Vicente Albanez (mergulho adaptado).
2. Heróis Invisíveis (Alberto 22h14): chegar a cerca de 10 perfis em cada um dos 6 grupos (hoje: cartógrafos 9, cientistas 5, patronos 3, religiosos 2, botânicos 3, guias 8 = 30; faltam ~30). Mesmo padrão (confirmado / não confirmado / especulação, 4 línguas, foto livre, fontes fidedignas). Lote por grupo, um de cada vez. Candidatos já anotados: Raymond Dart, Klaus Schmidt, Tom Dillehay, George Bass, Alceu Ranzi, Sammy Kogvik. Perfis que já existem em Grandes exploradores (ex.: Matthew Henson) podem entrar no grupo sem criar perfil novo.
3. Bonpland: ligar o perfil a Havana.
4. Neste dia: devolver ao ar os 129 fatos retirados (foto + contexto + data conferida), lista em backup-webflow/neste-dia-113-2026-12-13/PENDENTES-SEM-FOTO.md.
5. Neste dia: lotes de março a dezembro (todos os dias com 3 fatos ou mais; hoje 105 de 366 dias).
6. Neste dia: trocar as fotos pequenas restantes (Tham Luang, Weddell) quando houver melhor.
7. Retratos ilustrados: quando o Alberto mandar as ilustrações (9 nomes em RETRATOS-PARA-ILUSTRAR.md), trocar nos fatos e perfis; Cherry-Garrard já aprovado.
8. (Alberto, 14/12 00h55) Grandes exploradores NOVOS, grupo Polos: Olav Bjaaland, Helmer Hanssen, Sverre Hassel e Oscar Wisting, os quatro companheiros de Roald Amundsen na chegada ao Polo Sul (14/12/1911). Conferido pela API em 14/12: nenhum dos quatro tem perfil. Mesmo padrão dos perfis (4 línguas, foto livre ~1000 px, fontes fidedignas), ligar a Amundsen e ao Neste dia 14/12.
9. (Alberto, 14/12 00h58) Grandes exploradores NOVOS, grupo Polos: companheiros de Robert Falcon Scott (expedição Terra Nova, 1910-1913). Grupo do polo: Henry Bowers, Lawrence Oates e Edgar Evans (Edward Wilson JÁ TEM perfil: edward-wilson). Outros da expedição a avaliar com o Alberto: Apsley Cherry-Garrard (retrato ilustrado já aprovado), Tom Crean, William Lashly, Herbert Ponting. Conferido pela API em 14/12: nenhum deles tem perfil. Mesmo padrão; ligar a Scott, Wilson, ao livro Scott's Last Expedition e ao Neste dia (17/01/1912, chegada ao polo). Suicídio: Oates saiu da barraca; omitir a causa, suavizar o tom e manter a verdade (regra editorial).

## Correções pedidas (Alberto, 13/12 21h57), fazer assim que possível
- Igor Bely (slug igor-bely): o perfil de explorador está sem a foto dele no card/perfil (a foto principal hoje é paisagem). Usar uma foto dele: há fotos dele na reportagem Rota Polar e no próprio corpo do perfil. Conferir licença/crédito.
- Mungo Park, no card da seção "Rios e grandes descidas": a foto está deslocada para baixo; subir o enquadramento (object-position) para mostrar o rosto.
- (Alberto, 21h59) Home, seção Grandes exploradores: abaixo dos 5 sorteados, uma faixa "Destaque do dia: <grupo>" que muda a cada dia (Heróis Invisíveis, Exploradores dos polos, Descobridores, etc., a partir das categorias do CMS), sem repetir quem já está nos 5 de cima. Criar uma página "Destaque do dia" com a lista completa do grupo do dia, nas 4 línguas. Dados pelo Worker (coleção inteira). Fazer logo depois das duas correções acima.
- (Alberto, 22h21) Depois do Vicente Albanez: enquadramento das fotos nos cards dos Heróis Invisíveis (e onde mais aparecerem): Gerardus Mercator (descer um pouco para aparecer o que ele tem na cabeça; pode cortar parte da mão, mas manter o globo), Bartolomeu de Gusmão (aparecer o rosto), Matteo Ricci (cabeça cortada), Jeanne Baret (hoje aparece da cintura aos joelhos; mostrar o rosto), Aimé Bonpland, Maria Sibylla Merian e Bungaree (cabeça cortada). Conferir cada um vendo a imagem.
- [levantamento feito 14/12 10h30, ver dev/livros-perfis-2026-12-14.md; 4 perfis ligados; resto aguarda Alberto] (Alberto, 22h31) Cruzamento de dados entre livros e exploradores/heróis: quando um perfil cita um livro (ex.: Maria Sibylla Merian, Metamorphosis insectorum Surinamensium, "um dos livros mais bonitos de história natural"), conferir se está na Biblioteca; se não estiver, incluir o livro e ligar perfil <-> livro (campo livros-para-ler). Fazer um levantamento pela API (sem abrir páginas).
- [x] (14/12: FEITO em Perrengues, Descobertas e Recordes; a Biblioteca já sorteia a cada visita) HOME, botão "Aleatório" (sorteia um item qualquer, não passa de 1 em 1), além das setas, em: Perrengues da Aventura, Descobertas por Acaso, Biblioteca e Recordes. Mesmo visual nos quatro; 4 idiomas. Pedido do Alberto 13/12 22h54 e 22h56. Fazer assim que possível.
- [x] (14/12 08h50: FEITO, ajustes 1.0.6) HOME, Destinos de aventura: trocar o ícone do botão "Sortear outros cinco" (Alberto: "está muito feio"). Neste dia ("outro dia ao acaso") já está ok.
- [x] (14/12 09h20 FEITO, ajustes 1.0.7) (Alberto, 14/12 08h40) Roald Amundsen: a foto do perfil tem uma tarja branca em cima. Ampliar um pouco a foto (zoom leve, ex. scale ~1.05-1.08) para eliminar a tarja; conferir nos cards e no perfil.
- [x] (14/12 09h55 FEITO, ajustes 1.0.9) (Alberto, 14/12 08h41) Linhas do tempo das reportagens (exemplo: Rota Polar), PADRÃO para todas: no tema claro, o miolo das bolinhas deve ser BRANCO (hoje é preto); no tema escuro continua preto. Aplicar em todas as linhas do tempo do site.
- [x] (14/12 09h45 FEITO: Joshua Slocum, campo paises "ca, us" -> "ca us" nos 4 idiomas) (visto em 14/12) Página Grandes exploradores, "Explore por país": aparece um selo "CA," (com vírgula). Algum perfil tem o campo paises com vírgula ("ca,"). Achar pela API e corrigir.
- [x] (14/12 10h00) Mini mapa 68 conferido por amostragem em Mundo por Terra e Rota Polar: carrega, card e tour funcionam.
- [x] (14/12 10h15, ajustes 1.0.10 + loader 1.0.15; painel de cards mais largo no computador) (visto em 14/12, mini mapa 68) Dois detalhes: (a) o selo de título do mapa (ex. "As duas voltas ao mundo") fica cortado por baixo do card lateral; (b) o contador do card ("2 / N") aparece cortado ("2 ...") entre as setas. Conferir nas outras páginas por amostragem e corrigir no mini mapa (nova versão).
- [x] (14/12 14h35, reportagemlivros 1.0.0) Rota Polar (/mundo-was/rota-polar): seção "Para ler" com os livros de Beto Pandiani e Igor Bely, no mesmo padrão dos perfis (4 sorteados).
- [ ] (Alberto, 14/12 10h40) Incluir na Biblioteca os 17 livros citados nos perfis e ausentes (lista em dev/livros-perfis-2026-12-14.md, sem a Flora Brasiliensis), cada um ligado ao perfil, nas 4 línguas, capa de licença livre.
- [x] (14/12 13h00, perfil-livros 1.0.1, todos os aventureiros) Perfil de aventureiro de Beto Pandiani: seção de livros (os dele + livros de temas correlatos), sorteando 4.
- [ ] (14/12) Mapa das travessias de Beto Pandiani: escalas das expedições antigas (Entre Trópicos, Rota Austral, Rota Boreal, Pacífico) com fonte.
- REGRA (Alberto, 14/12 12h21): cada aventureiro e cada expedição tem só UM mapa interativo da WAS, com tudo daquele perfil (todas as rotas e percursos).
- [x] (14/12 13h25, v71) Roy Rudnick e Michelle Weiss: um mapa só (2 voltas ao mundo + Latitude 70 + Expedição Patagônia), texto adaptado.
- [ ] (14/12) Conferir outros perfis de aventureiros e expedições com mais de um mapa interativo.
- [x] (14/12; feito 15/12 perfil-livros-explorador 1.0.0) Perfis de exploradores (/explorers/) de quem tem livros publicados: seção 'Livros de <nome>' separada do 'Para ler' (como nos aventureiros).
- [ ] (14/12) Gustavo Ziller: incluir na Biblioteca os 4 livros dele (Escalando Sonhos 2015, Aconcágua 2016, Kilimanjaro 2017, Escalando sonhos 2026) quando houver ficha e capa com direito de uso; perguntas ao Gustavo no LEIA de backup-webflow/gustavo-ziller-2026-12-14.
- [ ] (14/12, pedido do Alberto 13h16) Aventureiros com Publicar desligado (Vicente Albanez, Sabrina Paschoal, Tiago Santa Ritta, Thiago Salles, Marlon Macarini, Bruno Vargas): páginas ainda abrem pelo endereço direto; aguardando decisão.
- [ ] (Alberto, 14/12 14h07) Perguntas aos aventureiros: a cada perfil atualizado, acrescentar em dev/perguntas-aventureiros.md; no fim, entregar a lista ao Alberto para envio.
- [ ] (Alberto, 14/12 14h30) Vídeos: pesquisar vídeos na internet para os perfis de Grandes exploradores e outros conteúdos da WAS. Preferir canais oficiais (museus, arquivos, TV pública, instituições) e vídeos com licença livre (Creative Commons, domínio público, Wikimedia Commons); inserir pelo player oficial do YouTube/Vimeo (embed) só quando o dono permitir incorporação; nunca baixar nem hospedar cópia; se o vídeo for de origem duvidosa (reupload sem direitos), só dar link ou descartar. Registrar canal, título, licença e data em cada inserção.
- PRIORIDADES: dev/prioridades-2026-12-14.md (ordem para o Alberto liberar um por um).

- [x] 14/12 15h45 feito (ajustes 1.0.18) — **(prioritário, pedido 14/12 14h47) "Continue a aventura" (Exploradores com trabalho parecido).** Exemplo: perfil Alcides Falanghe e Tatiana Zanardi. (1) A foto de Thor Heyerdahl ocupa o card inteiro e corta o rosto; deve seguir o padrão dos outros: retrato inteiro, centralizado entre faixas escuras. (2) No computador e no tablet, os 4 cards ficam numa linha só, ocupando toda a largura da coluna de conteúdo da seção (hoje são 2 em cima e 2 embaixo). No celular segue o empilhado. Fazer junto com os itens das seções e dos painéis.
- [x] 14/12 15h45 feito (ajustes 1.0.18) — **(prioritário, pedido 14/12 14h46) Seções das páginas: espaço, cor alternada, sem sombra, marcador vermelho.** Exemplo: perfil Alcides Falanghe e Tatiana Zanardi (/aventureiros-e-exploradores/alcides-falanghe-e-tatiana-zanardi). (1) Todo título de seção tem espaço até a borda superior do seu painel, como em "Continue a aventura"; "Outros exploradores e aventureiros" está colado no topo. (2) Sem sombra (drop shadow) entre seções da mesma página (há uma entre "Outros exploradores e aventureiros" e "Continue a aventura"). (3) Seções vizinhas sempre com cores alternadas, para separar. (4) O marcador vertical dos títulos de seção é sempre vermelho; em "Outros exploradores e aventureiros" está cinza. Fazer junto com o item dos painéis emoldurados: amostragem dos modelos, regra única, aplicar via ajustes.
- [x] 14/12 15h45 feito (ajustes 1.0.18) — **(prioritário, pedido 14/12 14h42) Painéis com cor de fundo sobre outro fundo.** Exemplo: perfil Coronel Leite (/aventureiros-e-exploradores/coronel-leite) — o painel branco do conteúdo encosta no topo e embaixo do fundo bege, sem moldura. Preferência de Alberto: o painel inteiro com uma cor só. Se houver razão para manter o painel interno, ele fica emoldurado: margens laterais e também uma faixa em cima e outra embaixo, iguais entre si e bem mais finas que as laterais. Fazer: levantar por amostragem os modelos de página com esse caso, propor a regra (cor única ou moldura) e aplicar via ajustes.

## ONDE PARAMOS (14/12 17h10) — retomar depois do perfil de Langsdorff
- Continue a aventura → "linhagem" de 6 grandes exploradores por aventureiro: dissertação entregue às 16h; AGUARDANDO decisões do Alberto: (1) título (sugestão "Na mesma linhagem"), (2) critério (jeito de fazer/missão vs. ambiente/território), (3) frase do card (identidade agora e ligação depois, ou só ligação), (4) perfil piloto.
- Outros exploradores e aventureiros: pôr a frase (resumo) sob o nome; levantar quem não tem resumo (ex.: Fernando Barros).
- Feito hoje: ajustes 1.0.17→1.0.21 (seções alternadas, ordem do fim, sem repetição, fotos quadradas). Loader atual 1.0.26.
- Próximo da lista de prioridades depois disso: unificar perfis/expedições com mais de um mapa.

- 14/12 17h50: Langsdorff publicado no espelho (Grandes exploradores, 4 línguas). Pendente: Alberto escolher livros para a Biblioteca (lista em dev/livros-langsdorff.md); depois ligar em livros-para-ler do perfil.
- 14/12 18h20: Linhagem — Alberto definiu: critério = algo em comum (mesma área, mesmos lugares, mesmos objetivos ou mesmo país); a frase do card diz por que o explorador foi escolhido. Pediu 5 títulos (entregues 18h25); aguardando escolha do título e do perfil piloto.

- 14/12 18h21: tema claro — morcegos (infográfico países), Altos e baixos (hover), apuração geral por modelo (prioridades 3a).
- 14/12 18h23: título escolhido "Laços de aventura". Regra: só entra quem tem laço real e conferível; sem laço, fica de fora (até 6).

## 14/12 21h55 — Onde paramos
- Laços de aventura: PUBLICADO no subdomínio 14/12 22h20 (ajustes 1.0.26 + carregador 1.0.31). Conferido PT e EN, desktop e celular. Próximo: aprovação do Alberto e outros perfis no CFG.
- Pauta nova anotada: grande reportagem sobre a aurora boreal (dev/prioridades-2026-12-14.md).
- 15/12 12h32: pauta nova anotada: grande reportagem sobre astrofotografia (dev/prioridades-2026-12-14.md), depois da aurora.
- 14/12 23h15: Laços de aventura publicados no subdomínio em 31 perfis de aventureiros (lacos-1.0.1, 123 laços). Celso Cavallini ficou sem (sem ligação real). Dados editáveis em ferramentas/lacos/dados.py; gerar nova versão com gerar.py e trocar no ajustes. Amostra OK: Guilherme Kodja, Carolina Schrappe, Alberto Andrich.


## REGRA (Alberto, 15/12 07h05)
- Nenhuma página tem mais de um mapa, salvo instrução dele. Todo conteúdo (perfis, destinos, expedições, reportagens) usa só o mapa interativo oficial da WAS; não há mais mapas desenhados por nós. Mapas históricos (documentos de época) continuam como imagem.
- Feito 15/12: v77 (10 exploradores + Darwin + Groenlândia). Feito também: Groenlândia com contorno do parque e texto no singular (trocas-1.0.0); Antártica com um mapa (v78). Nas configs do mini mapa não resta página com 2+ mapas. Mapas históricos (documentos de época) podem compor qualquer página (Alberto, 15/12 08h02). Falta: varrer por amostragem reportagens/páginas estáticas em v68 com figuras sem config (imagem de mapa desenhado).

- 15/12 08h40 varredura (API + HTML de 12 reportagens, amostra): 154 destinos pela API = só Iguaçu, Chapada e Groenlândia tinham 2+ mapas (já resolvidos); 31 destinos novos têm mapa interativo pelo data-mm. Reportagens da amostra (castles, costa-rica, rotas-e-caminhos, cambridge-bay, huni-kuin, joias-vivas, northwest-passage, aeropostale, mundo-por-terra, rota-polar, navegação portuguesa, inuit): todas com no máximo 1 mapa da WAS ativo (os outros 'oculta'). Aeropostale e Navegação portuguesa ainda em v65. Faltam ~55 páginas estáticas de /mundo-was/ não amostradas (pedir a Alberto antes de abrir muitas).
- 15/12 09h40 varredura completa de /mundo-was/ (60 páginas restantes, HTML em lotes de 5): reportagens com 2-3 figuras (Pantanal, O Salto, Nordeste da Groenlândia, Brejões, Yellowstone, Socotra) já mostram 1 mapa da WAS (os outros 'oculta'); Incêndios do Pantanal 1 mapa. PROBLEMA: 29 páginas antigas /mundo-was/parque-nacional-* (+ reserva-de-caca-de-moremi) ainda publicadas, sem mini mapa, com mapa SVG desenhado; todas têm destino equivalente no CMS (/destinations/<slug>). FEITO 15/12 09h45: rascunho + links reescritos para o destino (ajustes 1.0.30). No lançamento, os links do CMS podem ser corrigidos na fonte quando os corpos forem regravados.

## Auroras — galeria (pedido do Alberto, 15/12 13h30)
- Montar galeria na reportagem /mundo-was/auroras com fotos do Alberto e de Marco Brotto. Alberto vai mandar as fotos.

## Grande reportagem Astrofotografia — EM ANDAMENTO (15/12 13h30)
- Mesmos moldes da reportagem Auroras: muitos infográficos, muita informação técnica, texto leve e gostoso de ler. 4 línguas.
- (Alberto, 16/12 09h19) Grandes exploradores: cartela "Heróis invisíveis" depois de "Sertão e povos indígenas", abrindo a página dos Heróis Invisíveis; e os heróis publicados também entram em "Últimos publicados". Fazer logo depois do Bill Stone.
- (Alberto, 16/12 13h07) Perfis da lista: seguir um após o outro sem parar; perfil com problema vai para o fim da fila e só no fim pergunto a ele. Ordem: Felicity Aston (em curso), Hermann Buhl, Jerzy Kukuczka, Nirmal Purja, Aleksander Doba, Salomon August Andrée, Michael Collins, Alexei Leonov, Nikolai Przhevalsky, Sven Hedin, Freya Stark; depois pares separados (Tharp/Heezen, Piccard/Jones, Mallory/Irvine, Herzog/Lachenal).
- (Alberto, 16/12 13h08) México: pelo menos 2 destinos. 1º em curso: Sistema Sac Actun / cenotes da Riviera Maya. 2º: Barranca del Cobre (Chihuahua), depois do 1º.

## Pedido do Alberto (18/12/2026, 07h41) — para depois, junto com as outras pendências
- **Mapas do espaço:** todas as viagens espaciais (sondas, foguetes, naves, tudo do espaço) devem ganhar um mapa próprio da WAS: o globo, mais a viagem do artefato.
- **Voyager:** a viagem das Voyager merece o sistema solar, com animação.
- Lembrar o Alberto junto com as outras pendências.

## Pedido do Alberto (18/12/2026, 09h35): para depois
- **Doações e campanhas no site**, além dos planos de membro apoiador: a pessoa poder doar (doação avulsa) e apoiar campanhas específicas.
- Estudar como operacionalizar isso dentro do próprio site (meio de pagamento, recibo, página de campanha com meta e andamento, 4 línguas). Trazer opções para o Alberto decidir.

- (20/12 23h19, pedido do Alberto, sem prioridade) Guia completo sobre o Carnê ATA (para quem sai do Brasil: como tirar na CNI/Receita, custos, garantia, lista de bens, carimbos, devolução, países e usos aceitos, eATA digital até 2028, drones). Ligar nos dois sentidos com a Burocracia de viagem (bloco #equipamento da burocracia-1.0.10 e resumo nas fichas).
- (20/12 23h19) Burocracia: depois, status por país do Carnê ATA nas fichas (aceita? para quais usos?), a partir da lista oficial da ICC/WCO.
- (20/12 23h18) Card da Burocracia em Outros serviços está sem foto (img vazio no outros-servicos): escolher uma imagem (Worker).
- (20/12 23h11) Burocracia: países pintados também na vista Globo (hoje só no Plano).
