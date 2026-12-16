# Dossiê de saída — WAS, 16/12/2026 (revisto às 20h30, Brasília)

Cobre tudo desde o dossiê de entrada, recebido nesta conta na **sexta-feira, 11/12/2026**, até a parada pedida pelo Alberto às 14h30 de 16/12.

Como usar:
- a seção 0 traz todas as regras combinadas desde 11/12;
- as seções 1 a 4 detalham 16/12;
- o Anexo A copia, sem cortes, o registro de tudo o que entrou no site de 11/12 a 16/12;
- o Anexo B copia as perguntas pendentes.
Repositório: `Alberto-Andrich/was-mapa-dados` (clone em `/home/claude/was-mapa-dados`). Último commit visto: `28bbb659`.

---

## 0. Regras e decisões combinadas desde 11/12/2026 (todas valem)

**Geral**
- Tudo no portal em PT, EN, ES e FR.
- Nada pode ficar pendente no portal. Pergunta sem resposta vai para `PERGUNTAS-PENDENTES.md`, e, quando ele pedir, são feitas uma a uma (13/12).
- Registro permanente de tudo o que entra no site em `ENTRADAS-NO-SITE.md`, porque cada item novo pode alimentar outras coleções: exploradores, destinos, territórios, rotas, linha do tempo, Neste dia (13/12).
- A busca do site deve estar sempre atualizada (13/12).
- Antes do lançamento, pode mudar URLs e quebrar links antigos: o site antigo tinha pouco tráfego. "Mude o que tiver de mudar. Agora é a hora." (15/12)
- Coleções passando do limite de 100 itens por lista do Webflow:
  - verificação semanal (segundas) dos tamanhos via API;
  - listas que estouram vão para o Cloudflare (14/12);
  - sorteios devem funcionar acima de 100 itens.

**Regras editoriais**
- Fato que depende de critério (fuso, calendário, fonte, interpretação): apresentar todas as opções, explicadas, sem escolher uma em silêncio ("isso é regra", 13/12). Exemplo: Amundsen em Framheim, 25/01 pelo diário em hora da Noruega, já 26/01 na hora local.
- Manter informações sensíveis (nunca tirar fatos verdadeiros), mas suavizar o tom.
- Mortes por suicídio: omitir a causa (FitzRoy, Santos-Dumont: só "morreu"). Manter debates históricos reais (Meriwether Lewis).
- Perfis de Heróis Invisíveis e de exploradores separam confirmado, não confirmado e especulação; a especulação importante entra, com rótulo.
- Grafia: **Igor Bely** (B-E-L-Y).
- Certificados da WAS (Conselho Editorial, WAS-ED-…) nunca usam o número 13. Isso vale só para a numeração dos certificados.

**Fotos**
- Padrão profissional: muito alta resolução, nitidez, bom enquadramento, luz e composição. Nada de imagem de satélite como abertura quando há foto melhor (13/12).
- **Galerias:**
  - o mosaico fica sempre completo, sem vazios (fotos verticais ou horizontais podem ocupar 2 casas);
  - créditos e licenças vão na caixa sob cada galeria, com o aviso de direitos certo para o tipo de galeria;
  - nenhum erro de nenhum tipo (15/12).

**Design**
- Texto de botão nunca selecionável; botões com efeito de hover visível. No tema claro, todo botão fica vermelho com texto branco no hover (13/12).
- **Tema claro** (13/12):
  - o site abre no tema claro;
  - o escuro fica no seletor, que é o primeiro item à esquerda e bem visível;
  - no claro tudo fica claro, inclusive Linha do tempo e Mapa da aventura, exceto cabeçalho e rodapé, que continuam escuros.
- Linhas do tempo: o centro dos pontos é branco no tema claro e preto no escuro (14/12).
- **Mapas nas páginas** (13/12):
  - ocupam a largura da coluna;
  - a ficha fica sempre aberta, fixa à direita, na altura toda, sem botão de fechar;
  - o botão de maximizar fica onde ficava o "×".
- **Um mapa só por página** (14/12 e 15/12):
  - perfis, expedições, destinos e reportagens têm só um mapa interativo da WAS, com tudo (seletor por expedição), salvo ordem dele;
  - nunca mapas desenhados por nós;
  - mapas históricos (documentos de época) são bem-vindos.
- **Livros nos perfis:**
  - os livros do próprio perfilado ficam numa seção separada de "Para ler";
  - até 4 sorteados entre todos os livros ligados.

**Mapa da Aventura** (12/12)
- É a entrada da home.
- Tem dois modos com seletor:
  - "Geográfico", o mapa original;
  - "Cronológico", o antigo Globo do Tempo: só globo, ligado à Linha do tempo e aberto a partir dela.
- Próximo passo do Cronológico:
  - os fatos da Linha do tempo piscam nos lugares conforme o controle desliza, desde a saída da África (~1,8 milhão de anos);
  - só os fatos do hemisfério visível;
  - o globo não pode girar loucamente;
  - camadas usadas uma de cada vez;
  - nascimentos e mortes virão como camada própria;
  - destaque vermelho, não amarelo.

**Destinos de Aventura** (13/12)
- Não há número fixo por continente.
- "América Central e Caribe" é uma região só, com um destino por país do Caribe.
- O México fica em América do Norte.

**Home**
- **Regra de ouro:** um painel nunca tem o mesmo fundo do anterior nem do seguinte.
  - Depois do Mapa, as seções alternam as 3 cores, em ciclo: cor 1, cor 2, cor 3.
  - Trio aprovado no escuro: #11161d / #000000 / #080b0f.
  - Trio aprovado no claro: #e9e4d8 / #f7f5f0 / #efece5.
- Seções fixas nunca coladas.
- "Matéria de capa" não existe mais; tudo é "Grande reportagem" (15/12).
- O rótulo de Bwindi passou de "Destino" a "Guia de destino".
- Ordem atual, com 23 itens: ver 2.4.
- Ele quer depois reclassificar o conteúdo para distribuir melhor.

**Perfis de aventureiros** (14/12)
- Ele manda os dossiês editoriais um de cada vez.
- Manter uma lista dos perfis atualizados e, de cada um, as perguntas para o aventureiro; no fim ele manda as perguntas a cada um.

**Heróis Invisíveis** (13/12)
- Seção para os "não exploradores" essenciais às explorações: cartógrafos, botânicos, religiosos, guias, apoiadores esquecidos do mundo todo.

**Ideias e planos registrados, sem prazo**
- Modelos 3D interativos (como o do HMS Erebus de 12/12) em muitas páginas.
- Vídeos tutoriais de navegação do portal.
- Pauta "quantos continentes existem?".
- Perguntas pendentes da Linha do tempo (11/12):
  - Aleixo Belov 2025: o Fraternidade partiu de Murmansk ou chegou a Murmansk em 22/6?
  - Aleixo Belov 2014: a tripulação era mesmo de jovens?
  - Kotic ou Kotik: o barco de apoio de Beto Pandiani e o de Igor Bely são o mesmo?
  - Conferir na web cerca de 20 fatos (lista em `linha/verifica.txt`).

**Achadas na varredura das notas de 11/12 a 16/12 (16/12, 20h35)**

Navegação e tráfego
- **Tráfego** (13/12 21h14): nunca abrir muitas páginas do site para conferir, porque os 50 GB do Webflow já estouraram uma vez.
  - Conferir por amostragem, poucas páginas.
  - Levantamentos, pela API.
  - Avisar o Alberto antes de qualquer coisa que exija abrir muitas páginas.

Conteúdo
- **Fatos:** cada data e fato conferido em fonte confiável, com fonte por fato (13/12 18h45).
- **Fatos da Linha do tempo, Neste dia, Recordes e Descobertas:** todo fato precisa de imagem e de descrição com contexto (o quê, quem, onde, por que importa).
  - Fato sem imagem ou sem contexto não entra.
  - Os que saíram voltam quando tiverem as duas coisas. Lista: `backup-webflow/neste-dia-113-2026-12-13/PENDENTES-SEM-FOTO.md`.
- **Tragédias:** toda tragédia vai para Tragédias, seja qual for a origem (natural, química, climática, biológica ou humana).
- **Rios:** subir ou descer um rio não faz a viagem ser da categoria "Oceanos". Só conta como oceanos quando a subida do rio faz parte de uma expedição que cruzou o oceano (Cartier, Hudson, Broughton).
- **"Laços de aventura"** (14/12 18h23): só entra quem tem laço real e conferível com o perfilado, até 6. Sem laço, fica de fora.
- **Foto do card:** nunca a capa; usar retrato livre do autor ou foto do lugar.

Layout das páginas
- **Ordem do fim de toda página** (14/12): "Continue a aventura" antes de "Outros exploradores e aventureiros"; "Ajude a melhorar este conteúdo" sempre por último, logo antes do rodapé.
- **"Ajude a melhorar" no tema claro:** contorno fino igual nos 4 lados (#d9d4ca, 1 px), sem a faixa vermelha à esquerda (13/12 13h20).
- **Crédito de foto sobre a faixa escura dos cartões:** sempre branco, nos dois temas.
- **Troca de idioma:** a página nova abre no mesmo ponto (13/12 20h11).

Mapas
- Ao mudar os mapas, mudar o tutorial do mapa junto (sempre em versão nova).
- Mini mapa em tela cheia ocupa a altura toda. Na página, a ficha ocupa 2/3; em tela cheia, volta à largura original (13/12).

Técnica
- Pequenas correções de CSS do site inteiro vão em `ajustes-1.0.x`, carregado pelo script `wasrolagemmelhorar`. Nunca editar a versão publicada.
- Nunca mudar arquivo com o mesmo nome: o navegador guarda cópias antigas, como aconteceu no iPad dele com o `globo-tempo-1.3.0.js`. Toda mudança ganha número novo.
- Regravar o corpo inteiro de um item em 4 línguas é caro e arriscado. Correções pequenas podem ser feitas por script no rodapé do template, anotando que depois devem ir para o CMS.

Lista de exploradores
- Beto Pandiani e Igor Bely entram na lista de exploradores brasileiros, área Oceanos e navegação.
- Pedido de 14/12 00h58: perfis novos dos companheiros de Scott na expedição Terra Nova (Bowers, Oates, Edgar Evans; Wilson já tem perfil). Conferir em `FILA-TRABALHO.md` se já foram feitos.

Testes
- Testar todo conteúdo novo ou alterado nos temas claro e escuro, seguindo o padrão fixo de cores, antes de relatar.

## 1. Regras de trabalho do dia a dia (todas continuam valendo)

**Publicação e site**
- Mudanças só no espelho: https://was-mirror.webflow.io (site id `5c8fb586e1e6032286bcf1ef`).
- "Site oficial é só no dia do lançamento e só mediante minha ordem."
- Publicar só com `publish_site`, `customDomains: []`, `publishToWebflowSubdomain: true`. Nunca `publish_collection_items`. Limite: uma publicação por minuto (se der erro, esperar 70 s).
- Depois de publicar, a página nova pode dar 404 por 1 a 2 minutos. Abrir com `?v=<número>` para fugir do cache.

**Segurança dos dados**
- Nunca pedir nem guardar senhas ou tokens.
- Nunca apagar itens do CMS nem assets. Para desfazer: `isDraft: true` ou arquivar. Fazer backup antes de mudar.
- Nunca editar um `.js` já publicado e referenciado pelo site; criar versão nova.

**Registro**
- Toda mudança ganha:
  - uma entrada no LEIA da pasta, com como desfazer;
  - uma linha em `ENTRADAS-NO-SITE.md`, com hora de Brasília (UTC−3).

**Conteúdo**
- Tudo em PT/EN/ES/FR.
- Fatos só de fontes confiáveis; nada inventado. Quando o fato depende de critério, apresentar as opções. Seção "certezas" com confirmado / não confirmado / especulação.
- Fotos só com licença livre (CC ou domínio público), com crédito. **Ler a licença pela API do Commons** (ver 4.1) e **ver a imagem antes de escrever o alt**.
- Pessoa viva: usar retrato só se houver licença livre; senão, lugares e equipamento.
- **Sempre confirmar por fonte atual se a pessoa está viva.** Hoje: Nirmal Purja morreu em 30/07/2026 (avalanche no Broad Peak), e a fila o tratava como vivo.

**Testes**
- Testar sempre em tema claro e escuro.
- Galerias completas, sem erro.
- Por amostragem, sempre: nunca abrir muitas páginas do site; usar a API.

**Home**
- Regra de ouro: um painel nunca tem o mesmo fundo do anterior nem do seguinte.
- Seções fixas nunca podem ficar coladas uma na outra.

**Comunicação com o Alberto**
- Relatórios curtos, numerados, em português, com hora de Brasília.
- Ele pediu economia de tokens: fazer uma coisa de cada vez.
- Ele aceita e pede assistentes em paralelo quando diz. Na prática de hoje: **um assistente por perfil ou destino**, porque cada um só aguenta cerca de um item antes de esgotar a memória.

**Fila de perfis (pedido das 13h07)**
- Fazer um após o outro, sem parar.
- Perfil com problema vai para o fim da fila; só no fim perguntar a ele.

---

## 1A. Regras e decisões combinadas antes de 16/12 06h42 (desde o dossiê de entrada) que continuam valendo

Registradas aqui em forma resumida. O detalhe está nos LEIA das pastas `backup-webflow/*-2026-12-15/` e em `ENTRADAS-NO-SITE.md` (15/12).

- **Perfis de Grandes exploradores**
  - Todo perfil tem o **mapa interativo da WAS** (mini mapa), não um mapa qualquer desenhado na hora (Alberto, 16/12 07h02).
  - Terminando um, passar ao próximo sem perguntar. Em caso de dúvida, o perfil vai para o fim da fila como pendência e o trabalho continua (16/12 07h01).
- **Florence:** usar o único retrato livre que existe dele (16/12 07h24).
- **Pares** (16/12 07h25 e 07h31):
  - cada pessoa ganha perfil separado, com menção ao parceiro, link entre os dois e, se possível, foto da dupla;
  - os perfis em dupla que já existem serão separados no fim da fila;
  - casais exploradores da WAS ficam juntos.
- **Sorteios** (rodízios, listas aleatórias) não podem ficar limitados a 100 itens: devem considerar o acervo inteiro (16/12 manhã).
- **Dossiês do Marco Brotto e da Karina Oliani:** ignorar, por decisão do Alberto (15/12).
- **Home:**
  - "Matéria de capa" foi fundida em "Grande reportagem" (15/12);
  - regra de ouro das cores (um painel nunca com o mesmo fundo do vizinho);
  - seções fixas nunca coladas;
  - a seção Grandes exploradores fica na home;
  - rotação dos painéis de capa (rodízio).
- **Colagem do Carstensz:** o Alberto pediu para remover (15/12).
- **Feito em 15/12:**
  - lightbox, galerias e correções de tema;
  - certificados de Celso Cavallini e Arthur Simões Cardoso Neto;
  - foto 33 do Thistlegorm;
  - fotos de Kibale e dos abelharucos.
  - Detalhes e como desfazer estão no ENTRADAS de 15/12.
- **Galerias:** sempre completas, sem erro de nenhum tipo.

## 2. O que foi feito em 16/12 (tudo publicado só no espelho)

- **Primeira tarefa do dia (06h42–07h00):**
  - conferir quais dos 28 nomes da lista do Alberto já estavam no portal;
  - montar as sugestões; as 43 aprovadas estão no fim da fila;
  - começar os perfis novos.

### 2.1 Perfis novos de Grandes exploradores (coleção `6b0837c0a87db1ef502abe95`)

| # | Perfil | slug | item | mini mapa |
|---|---|---|---|---|
| 1 | Hercule Florence | (ver LEIA) | 6b22633398c300e6ac7330b7 | v81 |
| 2 | Euclides da Cunha | | 6b2265c258f7983692d3a01d | v82 |
| 3 | Emilie Snethlage | | 6b2268a5f8f1cf08e326f839 | v83 |
| 4 | Alexandre Rodrigues Ferreira | alexandre-rodrigues-ferreira | 6b226d1b4b132b938ed6bb72 | v84 |
| 5 | Hiram Bingham | hiram-bingham | 6b2270a3ee5134d8c8837742 | v85 |
| 6 | Álvar Núñez Cabeza de Vaca | alvar-nunez-cabeza-de-vaca | 6b2274102a601c22cedd3e90 | v86 |
| 7 | Victor Vescovo | victor-vescovo | 6b2279fbf058631b837b2ed5 | v87 |
| 8 | Bill Stone | bill-stone | 6b227fc2028de15c3ba3961b | v88 |
| 9 | Nellie Bly | nellie-bly | 6b2299fb98b8a080f4066eae | v89 |
| 10 | Annie Smith Peck | annie-smith-peck | 6b22a02950091ad6eba6bc67 | v90 |
| 11 | Gertrude Ederle | gertrude-ederle | 6b22a4800cdfccb6b2743894 | v91 |
| 12 | Beryl Markham | beryl-markham | 6b22ad5291b1a885a70cdf78 | v92 |
| 13 | Lynne Cox (viva) | lynne-cox | 6b22b22a2458349da2c13aaf | v93 |
| 14 | Felicity Aston (viva) | felicity-aston | 6b22b7561ad67f6d48b1353c | v94 |
| 15 | Hermann Buhl | hermann-buhl | 6b22bc191a750cd2c2127725 | v97 |
| 16 | Jerzy Kukuczka | jerzy-kukuczka | 6b22c0f3cb31e247ef524af8 | v98 |
| 17 | Nirmal Purja († 30/07/2026) | nirmal-purja | 6b22c499ba7e1d2755e749cb | v99 |

- Detalhe de cada perfil, fotos e pendências: `backup-webflow/exploradores-novos-2026-12-16/LEIA.md` (entradas 1–17).
- Lindbergh: a foto do card foi trocada pelo recorte do rosto nas 4 línguas.
  - fileId novo `6b22958098b8a080f40538bd`; o antigo era `6b085620d64a4b241e28aef2`.
  - Num update, o campo de imagem aceita **string com a URL**. O objeto `{url, alt}` foi ignorado.

### 2.2 INTERROMPIDO: Aleksander Doba (perfil 18)
- O assistente foi parado às 14h30, a pedido.
- Já existem no repositório `ferramentas/exploradores/perfis/doba.py` e os SVGs (commit `0472c137`).
- **Não se sabe se o item foi criado no CMS.** Antes de qualquer coisa:
  1. `list_collection_items {slug:"aleksander-doba", cmsLocaleId:"64deae2f4b5dc28b318084c2"}`.
  2. Se existir, completar as línguas que faltam. Se não, criar.
- Mini mapa dele **não** feito: o próximo é a v100 (`gerar_perfis.py 99 100 doba`).
- Conferir a morte em 2021 no Kilimanjaro por fonte.

### 2.3 Destinos novos (coleção `6b0837c81c01a8c7356ac72e`)

**Caribe, os 12 territórios completos**

| Território | slug | item |
|---|---|---|
| Porto Rico | el-yunque | 6b2280f84231a8ce5061c5c2 |
| Cayman | stingray-city | 6b2284f89e77e10b9805b49d |
| Turks e Caicos | grace-bay | 6b22871cbb94c9e143b215c3 |
| Ilhas Virgens Americanas | trunk-bay | 6b22961c1b27bb11969e5a2b |
| Ilhas Virgens Britânicas | the-baths | 6b22980c504b622a6877f6e7 |
| Guadalupe | la-soufriere-guadeloupe | 6b229d434fe688a87512992b |
| Martinica | montagne-pelee | 6b229f903c313292a8bb7a85 |
| Aruba | arikok | 6b22a34610ce885c7f6e4cd7 |
| Curaçao | christoffelpark | 6b22a81a1952c5078fce6695 |
| Bonaire | bonaire-marine-park | 6b22ab4991b1a885a70bfa48 |
| São Martinho | tintamarre | 6b22ae0d47c2f74dfa569e01 |
| Anguilla | shoal-bay-anguilla | 6b22b083e6209e7d3d4dd53f |
| Montserrat | soufriere-hills-montserrat | 6b22b2c4854014c8df85198d |

- Pasta: `backup-webflow/destinos-territorios-caribe-2026-12-16/`, com o LEIA e o gerador `gerador/` (`build.py`, `mk.py`, `e01`…`e13`).
- Atenção: o `e09.py` foi sobrescrito por um conflito entre agentes.
- Continente "América Central e Caribe": `b1781d39465414bac2f2d14da0d8927e`.
- Simetria com Colombo (`6b0856235f93b80c34cee04c`): 7 destinos acrescentados ao campo `lugares-por-onde-passou` dele. A lista anterior está no LEIA do Caribe.

**México (pedido das 13h08, "pelo menos 2")**
- `sac-actun`: item 6b22b8fe951d51699665c1e8. É o 2º maior sistema inundado, atrás do Ox Bel Ha.
- `barranca-del-cobre`: item 6b22bd1aebceb70c26892986.
- Continente América do Norte: `238e0940e5cb58e657aef7cd81ef2c80`.
- Pasta `backup-webflow/destinos-mexico-2026-12-16/`, com `build.py` adaptado.
- Lição: **esperar o deploy do Worker antes de criar o item**, senão a foto vem vazia.

### 2.4 Home
- Ordem final de 23 itens, pedida pelo Alberto às 11h19. Rodízio `v1/home/rodizio-capas-2.2.1.js`, no rodapé da Home, página `64deae254b5dc28b31804160`.

  1. Mapa da Aventura
  2. Grande reportagem (última publicada)
  3. Guia de destino (último publicado)
  4. Radar
  5. Grande reportagem (penúltima publicada)
  6. Guia de destino (penúltimo publicado)
  7. Neste dia
  8. Guia de destino (sorteio)
  9. Destinos
  10. Grande reportagem (sorteio)
  11. Recordes
  12. Guia de destino (sorteio)
  13. Grandes exploradores
  14. Grande reportagem (sorteio)
  15. Biblioteca
  16. Guia de destino (sorteio)
  17. Perrengues da aventura
  18. Grande reportagem (sorteio)
  19. Descobertas por acaso
  20. Guia de destino (sorteio)
  21. Galeria
  22. Grande reportagem (sorteio)
  23. Linha do tempo

- Os sorteios excluem o que já apareceu acima.
- 2, 3, 5 e 6 são escolhidos pela data: atributo `data-data` do painel ou tabela `DATA` do script.
- **Reportagem ou guia novo precisa de data para subir sozinho.** Hoje existem 11 reportagens e 6 guias; com 6 guias, todos aparecem sempre.
- Para desfazer: voltar para 2.1.1 (ordem anterior) ou para 2.0.3.

### 2.5 Grandes exploradores (página `6b06eba4a94eb08bc36d10e3`)
- Cartela "Heróis Invisíveis" depois de "Sertão e povos indígenas":
  - script registrado `wascartelaherois` 1.0.0 (`v1/herois/cartela-herois-1.0.0.js`, SRI sha384);
  - 4 línguas; a contagem vem do `v1/herois/herois.json`.
- "Últimos publicados" voltou a incluir os heróis: script `wasultimospublicados` 1.1.0, no lugar de `…semherois` 1.1.1.
- Desfazer: está no LEIA `backup-webflow/herois-invisiveis-2026-12-13/`.

### 2.6 Mapas (mini mapa v95 a v98, correções gerais no gerador `ferramentas/mini/gerar_perfis.py`)
- Legenda: um nome por trecho (`spec['rot']` nas 4 línguas; senão "A → B").
- Rotas que cobrem mais de meio mundo abrem no modo Plano.
- O tipo do lugar aparece como "Lugar" ou "Fossa oceânica", não mais "Cidade".
- Os polares (Aston, Ellsworth, Weddell, Johansen) abrem centrados nos próprios pontos.
- Margens para os rótulos.
- Rota da Expedição Langsdorff (1825–1829) no Mapa da aventura.
- Frase do mapa de Nellie Bly corrigida.
- `ferramentas/exploradores/mapa.py` tem uma opção nova de rótulos afastados com linha-guia (usada em Kukuczka e Purja).
- **Rodapé do template de exploradores** (página `6b0837c0a87db1ef502abea0`, footer) está em `mini-mapa-v99.js`.

### 2.7 Outras correções
- **Página 404** (`64deae254b5dc28b3180416a`): CSS no head para o texto ficar claro, porque o fundo é preto nos dois temas. Antes, no tema claro, o contraste era 1,24.
- **Verificador de contraste 1.0.1** (`v1/verificador/verificar-contraste-1.0.1.js`):
  - ignora texto escondido só para leitores de tela (o `.wmm-sr` do mini mapa, que dava falso positivo);
  - espera 1,5 s depois da troca de tema.
  - **Usar sempre a 1.0.1.**
- Correção no `ferramentas/exploradores/build.py`: a elisão francesa transformava "Gertrude Ederle" em "Gertrud’Ederle"; agora usa `\b`.

---

## 3. Pendências

### 3.1 Fila de perfis (continuar sem parar; problema vai para o fim)
1. **Aleksander Doba**: terminar (ver 2.2).
2. Salomon August Andrée
3. Michael Collins
4. Alexei Leonov
5. Nikolai Przhevalsky
6. Sven Hedin
7. Freya Stark
8. Pares, que viram perfis separados, cada um com seção conjunta e ligação ao outro:
   - Marie Tharp + Bruce Heezen
   - Bertrand Piccard + Brian Jones
   - George Mallory + Andrew Irvine
   - Maurice Herzog + Louis Lachenal
9. Separar os perfis de dupla que já existem no portal (Hillary/Tenzing, `lewis-and-clark`, `harper-and-stuck` e outros). Cada um ganha perfil próprio com seção conjunta (mesmo texto e foto nos dois, ligados entre si).
   - **Exceção:** casais exploradores da WAS ficam juntos (Roy Rudnick/Michelle Weiss, Alcides Falanghe/Tatiana Zanardi, Danilo Espanha/Luá Galvão).
10. As 43 sugestões aprovadas.

A lista de 28 nomes está em `backup-webflow/exploradores-novos-2026-12-16/lista-28-do-alberto.txt`.

### 3.2 Para o Alberto decidir (anotado em `PERGUNTAS-PENDENTES.md`)
- **Nomes novos para talvez virarem perfis:**
  - Alonso de Ojeda
  - Matthew Webb
  - Diana Nyad
  - Fanny Bullock Workman
  - Tom Campbell Black, Bror Blixen e Denys Finch Hatton
  - Alberto Nava, Alejandro Álvarez, Franco Attolini, Robert Schmittner e Guillermo de Anda (citados no Sac Actun; talvez Heróis Invisíveis)
- **Curaçao:** ele mesmo vai apagar o item duplicado `6b22a83fc7efee5d42a1f266` (slug `christoffelpark-ccf89`, em rascunho, nunca publicado).
- **Ajuste visual das fotos dos cards:**
  - Proposta: 2 campos no CMS ("Posição da foto" e "Zoom da foto") e uma página privada onde ele arrasta e dá zoom, e cola o valor no campo.
  - A coleção usa 18 campos; o limite é 30 (plano CMS) ou 60 (Business).
  - Ele perguntou se é visual. Respondi que sim, com a página de ajuste. **Ainda sem decisão.**
- **Beto Pandiani:** não há retrato com licença livre. Só com foto e autorização escrita dele.

### 3.3 Pendências técnicas pequenas
**Mapas**
- Annie Peck: Orizaba e Popocatépetl ficam muito próximos.
- Perfis antigos de um trecho só (ex. Ellsworth) ainda repetem o título na legenda e mostram "Cidade".
- No modo Plano, o círculo de destaque aparece por 5 s no meio do mapa.
- Rota Langsdorff sem paradas e sem item na linha do tempo.
- Ficha do mini mapa de Purja mostra "3 de 11" para 15 pontos.
- Sac Actun: o rótulo "Tulum (sítio maia)" está só em português.

**Perfis**
- Itens PT de Annie Peck, Beryl Markham e Hermann Buhl usam no corpo a foto do Worker em vez do CDN (funciona).
- Kukuczka: há uma `img` com src vazio no template (ícone do cabeçalho vazio?); conferir em outros perfis.

**Home**
- A seção Grandes exploradores às vezes não aparece quando o carregamento falha (problema antigo do `gehomerodizio5`).

**Antigas, de dias anteriores**
- Contraste antigo da home e Cor 3 do tema escuro.
- Colagem do Carstensz; alt da capa do Thistlegorm.
- Miniaturas 960 (13 de 591).
- Planilha de certificados (026/027).
- Lista exploradores-home no Worker; reclassificação de conteúdo.
- Imagens OG.
- Huni Kuin em EN/ES.
- Fotos do Marco Brotto e do Alberto para astro e auroras.
- Enquadramento dos cards dos Heróis: Mercator, Gusmão, Ricci, Baret, Bonpland, Merian, Bungaree.

---

## 4. Como fazer (receitas testadas hoje)

### 4.1 Ferramentas e acesso
- **Webflow MCP:** chamar `webflow_guide_tool` antes. Sessão `ses_3NMK2JgR3YaZtenAEWMm4fqb4KX`; cada agente usa o próprio agent_id.
- **Locales:** pt `64deae2f4b5dc28b318084c2`, en `6b084c5316d65d07bf2c66dc`, es `6b084c5316d65d07bf2c66dd`, fr `6b0db0cbbd280a2da6c9d11f`.
- **Categorias de explorador:** `ferramentas/exploradores/CATEGORIAS.md`. Montanhas `a634eb56…`, Polos `0ea20562…`, Oceanos `5f2c7f26…`, Aviação `bd76bb97…`, Cavernas `62587ff6…`.
- **Rede da sessão na nuvem:** não alcança o Worker, o espelho nem o Commons (403 do proxy). Para ver páginas, ler licenças e fazer testes, usar o **navegador embutido** (`mcp__remote-devices__Claude_Browser__browser_repl`).
  - Licença: abrir `https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=extmetadata&format=json&titles=File:<nome>` e ler `LicenseShortName` e `Artist`.
  - O navegador tem **limite de abas**: fechar as suas e reaproveitar abas. Scripts têm limite de 45 s por chamada.
  - `page.addScriptTag` não existe: injetar com `page.evaluate`, criando um `<script>`.
- **Git:**
  - `git pull -q --rebase --autostash origin main` antes de cada push;
  - `git add` só dos próprios arquivos (nunca `-A`; nunca `__pycache__`).
- **Esperar o deploy do Worker:**
  `gh api repos/Alberto-Andrich/was-mapa-dados/commits/$(git rev-parse HEAD)/check-runs --jq '[.check_runs[]|select(.name|test("Workers"))][0].conclusion'` dar `success`, e depois ~50 s.

### 4.2 Perfil de explorador
1. Pesquisa e fotos. Uma linha `Arquivo | x0,y0,x1,y1 | chave` em `ferramentas/fotos-leves/commons-recortes.txt`; o workflow "Recortes avulsos" (~75 s) gera `v1/leves-h/<chave>-1600/960.webp`. Ver a imagem.
2. `ferramentas/exploradores/perfis/<nome>.py`. Modelos: `purja.py` e `kukuczka.py` (falecidos), `lynne_cox.py` (viva). Preencher `spec['rot']`.
3. Em `ferramentas/exploradores`: `python3 build.py <nome>`. Depois pôr `atualizado-em` nos JSONs em `backup-webflow/exploradores-2026-12-13/`. Push e esperar o deploy.
4. Criar o item PT. Gravar `<slug>-foto.json`, rodar o build de novo e atualizar o corpo do PT para usar o CDN. Criar EN/ES/FR com `{id, cmsLocaleIds:[loc], isDraft:false, fieldData}`. Revisar FR/ES antes.
5. `python3 ferramentas/mini/gerar_perfis.py <base> <nova> <nome>` e entrada em `v1/mini/LEIA.md`. Push e deploy.
6. Rodapé do template: `get_page_freeform_code`, trocar só o src e pôr a nota de versão no começo do comentário, e `set_page_freeform_code`.
7. Publicar o espelho e conferir a página (contraste 1.0.1, `#mapa` com canvas e src certo).
8. Registrar no LEIA e no ENTRADAS.
- **Update de item:** a API exige `name` e `slug` no `fieldData`.

### 4.3 Destino
- Gerador da pasta do Caribe ou do México: copiar o último `eNN.py`, escrever o conteúdo e rodar `mk.py` / `build.py`.
- Capa: linha em `ferramentas/fotos-leves/commons-capas.txt`. Esperar o workflow **e** o deploy do Worker antes de criar o item.
- Conferir se o slug não existe. Criar PT, depois EN/ES/FR. Publicar, conferir claro e escuro, registrar.
- Vulcões ativos: nunca dar nível de alerta de memória; mandar consultar o observatório e as autoridades.

### 4.4 Assistentes em paralelo (lições de hoje)
- **Um item por assistente.** Dois assistentes no mesmo item geraram um duplicado (Curaçao).
- **Depois de reinício do servidor**, o assistente "perdido" pode voltar sozinho quando o Alberto aprova uma permissão. Não relançar sem checar no CMS e no repositório.
- Assistentes param esperando permissão de WebFetch; avisar o Alberto para aprovar.
- **Só um agente por vez mexe no mini mapa e no rodapé do template.**

---

## Anexo A — Registro completo do que entrou no site de 11/12 a 16/12 (cópia de ENTRADAS-NO-SITE.md)

### (cabeçalho do arquivo)

Registro permanente de tudo o que entra no portal: páginas novas e itens novos do CMS, do mais novo para o mais antigo.

**Regra para todo assistente:** ao criar uma página ou um item novo, acrescente aqui uma linha, no alto da seção do dia, com data, coleção, nome, endereço e o campo "alimenta:". Esse campo diz o que a entrada pode alimentar: linha do tempo, globo (rotas e camadas), Grandes exploradores (perfis que faltam), Heróis Invisíveis, destinos, territórios, rotas, Neste dia, Radar e assuntos.

**Fontes deste primeiro levantamento (13/12/2026):**
- 13/12/2026 · Grandes exploradores (Heróis Invisíveis) · Matteo Ricci · /explorers/matteo-ricci (item 6b1eecb5c386f50ff5411609) · alimenta: linha do tempo (mapa de 1602, Euclides 1607), Neste dia (6/10 e 11/5), reportagem continentes
- 13/12/2026 · Heróis Invisíveis · Lady Jane Franklin · /explorers/jane-franklin · alimenta: linha do tempo (1859 bilhete de Victory Point; 1860 medalha RGS), Neste dia (4/12 nascimento, 18/7 morte), ligação com John Franklin e a Descoberta hms-terror-mast; John Rae e McClintock sem perfil
- 13/12 · Grandes exploradores (Heróis Invisíveis) · Colin Archer · /explorers/colin-archer · alimenta: linha do tempo (Fram lançado 26/10/1892; RS 1 1893), neste dia (22/7 nasc., 8/2 morte, 26/10 Fram), links Nansen/Amundsen/Johansen
- 13/12/2026 · Grandes exploradores (Heróis Invisíveis) · John Harrison · /explorers/john-harrison · alimenta: linha do tempo (H4 1759, teste da Jamaica 1761–62, K1 com Cook 1772), neste dia (24/3/1776), herói invisível, link com James Cook
- 13/12 · Grandes exploradores · Aurel Stein · /explorers/aurel-stein · alimenta: linha do tempo (1900 Taklamakan, 1907 Dunhuang), globo (Rota da Seda), descoberta Dunhuang ligada
- 13/12/2026 · Destinos · foto trocada: Floresta da Tijuca (/destinations/tijuca-national-park): o Corcovado e as montanhas da floresta, foto de Donatas Dabravolskas · alimenta: —
- 13/12/2026 · Destinos · foto trocada: Ometepe (/destinations/ometepe): o vulcão Concepción visto do lago, de dia, foto de Ridiculopathy (CC0) · alimenta: —
- 13/12/2026 · Destinos · foto trocada: Estreito de Bering (/destinations/bering-strait): a Pequena Diomedes vista de drone, foto de Walter Holt Rose · alimenta: —
- 13/12/2026 · Destinos · foto trocada: Tortuguero (/destinations/tortuguero-national-park): a praia de desova, foto de Rômulo Gama Ferreira · alimenta: —
- 13/12 · Heróis Invisíveis · Abraham Ortelius · /explorers/abraham-ortelius (item 6b1eeb7dfd1d30f753d25746, 4 línguas) · alimenta: linha do tempo (20/5/1570 Theatrum; 1596 ruptura das Américas), Neste dia 20/5 e 28/6, reportagem dos continentes (link a Ortelius)
- 13/12/2026 · Grandes exploradores · Nathaniel Palmer · /explorers/nathaniel-palmer · alimenta: linha do tempo (17/11/1820, avistamento da Península Antártica), Neste dia, destino Península Antártica (ligado), reportagem dos continentes (link)
- 2026-12-13 · Grandes exploradores · Jacques Piccard · /explorers/jacques-piccard (4 línguas) · alimenta: linha do tempo (Challenger Deep 1960), recordes (fundo do oceano), Neste dia (23/1, 28/7, 1/11)
- 13/12 · Descobertas por Acaso · Exército de terracota: cavavam um poço · /accidental-discoveries/terracotta-army-well (item 6b1ee7955f2bcf0d2d09758a, 4 línguas) · alimenta: linha do tempo 1974; Neste dia (março 1974); destino Xi'an/China; Heróis Invisíveis (Zhao Kangmin)
- 13/12 · Descobertas por Acaso · Pedra de Roseta · /accidental-discoveries/rosetta-stone-fort (item 6b1ee7955f2bcf0d2d09758c, 4 línguas) · alimenta: linha do tempo 1799 e 1822; Neste dia 15/7; destino Egito; explorador faltando (Champollion)
- 13/12 · Descobertas por Acaso · Mecanismo de Anticítera · /accidental-discoveries/antikythera-sponge-divers (item 6b1ee7955f2bcf0d2d09758e, 4 línguas) · alimenta: linha do tempo 1900/1902; destino Grécia; Heróis Invisíveis (Valerios Stais)
- 13/12 · Descobertas por Acaso · Tutancâmon e o menino da água (L/P) · /accidental-discoveries/tutankhamun-water-boy (item 6b1ee7955f2bcf0d2d097590, 4 línguas) · alimenta: linha do tempo 1922; Neste dia 4/11 e 26/11; destino Egito/Luxor; explorador faltando (Howard Carter)
- 13/12 · Descobertas por Acaso · Herculano: o poço que caiu num teatro · /accidental-discoveries/herculaneum-well (item 6b1ee7955f2bcf0d2d097592, 4 línguas) · alimenta: linha do tempo 1709; destino Nápoles/Itália
- 13/12 · Descobertas por Acaso · Burgess Shale e o cavalo de Walcott (L/P) · /accidental-discoveries/burgess-shale-walcott (item 6b1ee7955f2bcf0d2d097594, 4 línguas) · alimenta: linha do tempo 1909; destino Rochosas canadenses; Heróis Invisíveis (Charles Walcott)
- 13/12 · Descobertas por Acaso · Meteorito de Bendegó · /accidental-discoveries/bendego-meteorite (item 6b1ee7955f2bcf0d2d097596, 4 línguas) · alimenta: linha do tempo 1784 e 1888; destino Bahia/Rio de Janeiro; Heróis Invisíveis (José Carlos de Carvalho)
- 13/12 · Descobertas por Acaso · Pedra do Sol asteca · /accidental-discoveries/aztec-sun-stone-zocalo (item 6b1ee7955f2bcf0d2d097598, 4 línguas) · alimenta: linha do tempo 1790; Neste dia 17/12; destino Cidade do México
- 13/12 · Descobertas por Acaso · Pedra de Coyolxauhqui · /accidental-discoveries/coyolxauhqui-stone-electricians (item 6b1ee7955f2bcf0d2d09759a, 4 línguas) · alimenta: linha do tempo 1978; Neste dia 21/2; destino Cidade do México; Heróis Invisíveis (Eduardo Matos Moctezuma)
- 13/12 · Descobertas por Acaso · Pinheiro-de-wollemi · /accidental-discoveries/wollemi-pine (item 6b1ee7955f2bcf0d2d09759c, 4 línguas) · alimenta: linha do tempo 1994; destino Austrália/NSW; Heróis Invisíveis (David Noble)
- 13/12 · Grandes exploradores · Buzz Aldrin · /explorers/buzz-aldrin (item 6b1ee8704d8162bf8033ec7f, 4 línguas) · alimenta: linha do tempo (Apollo 11 1969, Gemini 12 1966); Neste dia 20/01 e 20/07; ligar ao perfil de Neil Armstrong
- 2026-12-13 · Heróis Invisíveis (Grandes exploradores) · Martin Waldseemüller · /explorers/martin-waldseemuller · alimenta: linha do tempo (1507, 1516), reportagem continentes (link), Neste dia (abril de 1507, sem dia exato)
- 2026-12-13 · Grandes exploradores (Heróis Invisíveis) · Al-Idrisi · /explorers/al-idrisi · alimenta: linha do tempo (1154 Tabula Rogeriana), reportagem continentes
- 2026-12-13 · Grandes exploradores (Heróis Invisíveis) · Piri Reis · /explorers/piri-reis · alimenta: linha do tempo (1513 mapa; 1521 Kitab-ı Bahriye), reportagem continentes
- 2026-12-13 · Grandes exploradores · Hjalmar Johansen · /explorers/hjalmar-johansen (+ /en /es /fr) · alimenta: linha do tempo (86°14′ N, 8/4/1895), neste dia (15/5, 8/4, 17/6), globo (rota Nansen-Johansen), Nansen/Amundsen
- 2026-12-13 · Grandes exploradores · Mikhail Lazarev · /explorers/mikhail-lazarev · alimenta: linha do tempo (1820, Antártica), Neste dia (28/1)
- 13/12/2026 · Perrengues · xuanzang-gobi-water · /mishaps/xuanzang-gobi-water · alimenta: linha do tempo 629; neste dia; perfil Xuanzang
- 13/12/2026 · Perrengues · selkirk-asked-to-stay · /mishaps/selkirk-asked-to-stay · alimenta: neste dia 1709; explorador faltando (Selkirk)
- 13/12/2026 · Perrengues · isabel-godin-amazon · /mishaps/isabel-godin-amazon · alimenta: linha do tempo 1769; explorador faltando (Isabel Godin)
- 13/12/2026 · Perrengues · bligh-open-boat-timor · /mishaps/bligh-open-boat-timor · alimenta: perfil Bligh ligado; neste dia 28/4 e 14/6/1789
- 13/12/2026 · Perrengues · mungo-park-hat · /mishaps/mungo-park-hat · alimenta: explorador faltando (Mungo Park)
- 13/12/2026 · Perrengues · humboldt-eels-horses · /mishaps/humboldt-eels-horses · alimenta: perfis Humboldt e Bonpland ligados
- 13/12/2026 · Perrengues · hester-stanhope-shipwreck · /mishaps/hester-stanhope-shipwreck · alimenta: explorador faltando (Hester Stanhope)
- 13/12/2026 · Perrengues · burckhardt-petra-goat · /mishaps/burckhardt-petra-goat · alimenta: linha do tempo 1812 Petra; explorador faltando (Burckhardt)
- 13/12/2026 · Perrengues · manjiro-castaway · /mishaps/manjiro-castaway · alimenta: neste dia; explorador faltando (Manjirō)
- 13/12/2026 · Perrengues · livingstone-lion · /mishaps/livingstone-lion · alimenta: perfil Livingstone ligado; explorador faltando (Mebalwe)
- 2026-12-13 · Grandes exploradores · Gago Coutinho · /explorers/gago-coutinho · alimenta: linha do tempo (1922 Lisboa–Rio), neste dia (30/3, 18/4, 17/6), perrengue Gago Coutinho e Sacadura Cabral
- 2026-12-13 · Grandes exploradores · Xuanzang · /explorers/xuanzang · alimenta: linha do tempo (629 Gobi, 645 volta), perrengue xuanzang-gobi-water (link pendente), rota da Seda
- 13/12/2026 · Destinos (atualização) · Havana Velha, foto da Plaza Vieja nas 4 línguas · /destinations/old-havana · alimenta: —
- 13/12/2026 · Heróis Invisíveis (atualização) · Eratóstenes e Ptolomeu com foto principal · /explorers/eratosthenes, /explorers/ptolemy · alimenta: —
- De 05/12 às 00h37 de 13/12: diferença entre a primeira versão do índice da busca (`v1/busca/indice.json`, commit f3d46d0, 05/12 12h28 UTC) e a atual. A data é a da primeira versão do índice em que a página apareceu.
- Itens criados em 05/12 antes de 12h28 UTC: tirados dos ids do CMS nos backups.
- Dia 13/12: relatórios dos assistentes e backups em `backup-webflow/`.
- Lacuna conhecida: o índice não cobre o que foi criado em 12/12 e não aparecia nele. As coleções Perrengues, Descobertas e Radar não tiveram itens novos entre 05/12 e 13/12, segundo o índice.

Formato: `data · coleção · nome · endereço · alimenta: …`

## 13/12/2026 (em andamento: 30 Perrengues, 20 Descobertas por Acaso, perfis de protagonistas, lote A de exploradores)
- 13/12 · Perrengues · 133 dias numa jangada (Poon Lim) · /mishaps/poon-lim-raft · alimenta: Perrengues, linha do tempo (1942–43), Neste dia (5/4), Heróis Invisíveis? não; Brasil (Pará)
- 13/12 · Perrengues · Chegada pelo recife (Kon-Tiki) · /mishaps/kon-tiki-reef · alimenta: Perrengues, Grandes exploradores (Heyerdahl, ligado), globo (rota Kon-Tiki), Neste dia (7/8)
- 13/12 · Perrengues · O astronauta que não cabia na nave (Leonov) · /mishaps/leonov-spacewalk-suit · alimenta: Perrengues, Grandes exploradores (Leonov, falta), linha do tempo (1965), Neste dia (18/3)
- 13/12 · Perrengues · Filtro quadrado, buraco redondo (Apollo 13) · /mishaps/apollo-13-square-filter · alimenta: Perrengues, linha do tempo (1970), Neste dia (13/4), Grandes exploradores (Lovell, falta)
- 13/12 · Perrengues · Onze dias seguindo a água (Juliane Koepcke) · /mishaps/koepcke-amazon-walk · alimenta: Perrengues, reportagem morcegos (ligada), Neste dia (24/12), Heróis Invisíveis/ciência (Koepcke)
- 13/12 · Perrengues · 76 dias num bote de borracha (Callahan) · /mishaps/callahan-adrift · alimenta: Perrengues, destinos Caribe (Marie-Galante sem destino), Neste dia (20/4)
- 13/12 · Perrengues · A corda cortada (Joe Simpson) · /mishaps/simpson-siula-grande · alimenta: Perrengues, Grandes exploradores (Simpson e Yates, faltam), linha do tempo (1985)
- 13/12 · Perrengues · Nove dias perdido no Saara (Prosperi) · /mishaps/prosperi-sahara · alimenta: Perrengues, assuntos (desertos)
- 13/12 · Perrengues · A queda de nove quilômetros (Fossett) · /mishaps/fossett-coral-sea-fall · alimenta: Perrengues, Grandes exploradores (Fossett, ligado), Neste dia (16/8)
- 13/12 · Perrengues · Dezoito dias dentro da caverna (Tham Luang) · /mishaps/tham-luang-rescue · alimenta: Perrengues, assuntos (cavernas), linha do tempo (2018), Neste dia (10/7)
- 13/12 · Grandes exploradores · Joshua Slocum · /explorers/joshua-slocum · alimenta: Perrengues (tachinhas no convés, 1896); linha do tempo 1895–1898; globo (rota do Spray); destinos (Paranaguá, Estreito de Magalhães)
- 13/12 · Perrengues · O besouro que entrou no ouvido · /mishaps/speke-beetle-ear · alimenta: Grandes exploradores (Speke, Burton); linha do tempo 1858; Neste dia
- 13/12 · Perrengues · Nove horas de atraso · /mishaps/burke-wills-dig-tree · alimenta: linha do tempo 1861; globo (rota Burke e Wills); Grandes exploradores (Burke, Wills: sem perfil); Heróis Invisíveis (Yandruwandha/King)
- 13/12 · Perrengues · Refém a caminho do Kilimanjaro · /mishaps/hans-meyer-kilimanjaro-hostage · alimenta: destinos (Kilimanjaro); Grandes exploradores (Hans Meyer); Heróis Invisíveis (Yohani Lauwo); linha do tempo 1889
- 13/12 · Perrengues · As tachinhas no convés · /mishaps/slocum-carpet-tacks · alimenta: Grandes exploradores (Slocum: sem perfil); globo (volta ao mundo do Spray); linha do tempo 1895-98
- 13/12 · Perrengues · Os ovos que ninguém queria · /mishaps/cherry-garrard-penguin-eggs · alimenta: Grandes exploradores (Edward Wilson, Scott; Cherry-Garrard e Bowers sem perfil); linha do tempo 1911; Neste dia
- 13/12 · Perrengues · A última na Ilha Wrangel · /mishaps/ada-blackjack-wrangel · alimenta: Grandes exploradores (Stefansson: sem perfil); Heróis Invisíveis (Ada Blackjack); linha do tempo 1923
- 13/12 · Perrengues · Três aviões para cruzar um oceano · /mishaps/gago-coutinho-three-planes · alimenta: Grandes exploradores (Gago Coutinho e Sacadura Cabral: sem perfil); globo (rota Lisboa-Rio 1922); linha do tempo; Neste dia 17/06
- 13/12 · Perrengues · Disfarçada de mendiga até Lhasa · /mishaps/david-neel-lhasa · alimenta: Grandes exploradores (David-Néel: sem perfil); linha do tempo 1924
- 13/12 · Perrengues · De Buenos Aires a Nova York a cavalo · /mishaps/tschiffely-gato-mancha · alimenta: Grandes exploradores (Tschiffely: sem perfil); globo (rota 1925-28); Neste dia 20/09
- 13/12 · Perrengues · Ia para a Califórnia, chegou à Irlanda · /mishaps/wrong-way-corrigan · alimenta: Grandes exploradores (Lindbergh; Corrigan sem perfil); linha do tempo 1938; Neste dia 17/07
- 13/12 · Descobertas por Acaso · Criança de Taung (A caixa que veio da pedreira) · /accidental-discoveries/taung-child-quarry · alimenta: linha do tempo (1924/1925), Heróis Invisíveis (Raymond Dart, Josephine Salmons), destinos (Berço da Humanidade)
- 13/12 · Descobertas por Acaso · Homo naledi (Um passo para o lado) · /accidental-discoveries/homo-naledi-rising-star · alimenta: linha do tempo (2013/2015), Radar, destinos (Berço da Humanidade)
- 13/12 · Descobertas por Acaso · Naufrágio de Uluburun (Biscoitos de metal com orelhas) · /accidental-discoveries/uluburun-metal-biscuits · alimenta: linha do tempo (c. 1300 a.C. e 1982), Heróis Invisíveis (Mehmet Çakır), Grandes exploradores (George Bass)
- 13/12 · Descobertas por Acaso · HMS Terror (O mastro na baía do Terror) · /accidental-discoveries/hms-terror-mast · alimenta: linha do tempo (2016), globo (rota Franklin), Grandes exploradores (John Franklin, ligado), Heróis Invisíveis (Sammy Kogvik)
- 13/12 · Descobertas por Acaso · Sanxingdui (Jade na vala) · /accidental-discoveries/sanxingdui-jade-ditch · alimenta: linha do tempo (1929 e 1986), assuntos (China antiga)
- 13/12 · Descobertas por Acaso · Ban Chiang (Tropeçou na raiz) · /accidental-discoveries/ban-chiang-root · alimenta: linha do tempo (1966), destinos (Tailândia)
- 13/12 · Descobertas por Acaso · Biblioteca de Dunhuang (A rachadura na parede) · /accidental-discoveries/dunhuang-library-cave · alimenta: linha do tempo (1900, Sutra do Diamante 868), globo (Rota da Seda), Grandes exploradores (Aurel Stein, Paul Pelliot: faltam)
- 13/12 · Descobertas por Acaso · Göbekli Tepe (As lápides que eram templo) · /accidental-discoveries/gobekli-tepe-gravestones · alimenta: linha do tempo (c. 9600 a.C. e 1994), destinos (Turquia)
- 13/12 · Descobertas por Acaso · Monte Verde (O osso de vaca que não era de vaca) · /accidental-discoveries/monte-verde-mastodon · alimenta: linha do tempo (14.500 anos; 1976; 1997), Radar (debate da idade)
- 13/12 · Descobertas por Acaso · Geoglifos do Acre (Vista da janela do avião) · /accidental-discoveries/acre-geoglyphs-plane · alimenta: linha do tempo (1977 e 1999), destinos (Acre/Amazônia), Heróis Invisíveis (Alceu Ranzi)
- 13/12 · Grandes exploradores (categoria Heróis Invisíveis) · Ptolomeu · /explorers/ptolemy · alimenta: Heróis Invisíveis, linha do tempo (Geografia c. 150; tradução latina c. 1406; edição com mapas 1477), reportagem continentes
- 13/12 · Menu (HEAD do site) · link "Heróis Invisíveis" em Gente > Grandes exploradores, 4 línguas · alimenta: navegação
- 13/12 · Página · Heróis Invisíveis (seção) · /mundo-was/herois-invisiveis · alimenta: Heróis Invisíveis, menu Gente
- 13/12 · Grandes exploradores (categoria Heróis Invisíveis) · Eratóstenes · /explorers/eratosthenes · alimenta: Heróis Invisíveis, linha do tempo (medida da Terra c. 240 a.C.), reportagem continentes
- 13/12 · Página/Reportagem · A guerra silenciosa que desenhou o mapa do mundo · /mundo-was/continentes · alimenta: reportagens, linha do tempo (Waldseemüller, Mercator, Dejnev, Tordesilhas), Heróis Invisíveis
- 13/12 · Página · Heróis Invisíveis · /mundo-was/herois-invisiveis · alimenta: nova seção; perfis de não exploradores
- 13/12 · Heróis Invisíveis · Eratóstenes (+ demais perfis em criação, lista em v1/herois/herois.json) · /explorers/eratosthenes · alimenta: linha do tempo, Heróis Invisíveis
- 13/12 · Destinos (América Central e Caribe) · Grande Buraco Azul · /destinations/great-blue-hole · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Ilha de Ometepe · /destinations/ometepe · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Parque Nacional Tortuguero · /destinations/tortuguero-national-park · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Tikal · /destinations/tikal · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Copán · /destinations/copan · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Vulcão de Santa Ana · /destinations/santa-ana-volcano · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Port Royal e Blue Mountains · /destinations/port-royal · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Citadelle Laferrière · /destinations/citadelle-laferriere · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Boiling Lake · /destinations/boiling-lake · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Pitch Lake e Caroni · /destinations/pitch-lake-caroni · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Pitons e Soufrière · /destinations/pitons-saint-lucia · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · La Soufrière e Tobago Cays · /destinations/la-soufriere-and-tobago-cays · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Esculturas de Molinere e Grand Etang · /destinations/molinere-and-grand-etang · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Harrison's Cave · /destinations/harrisons-cave · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Nelson's Dockyard · /destinations/nelsons-dockyard · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Fortaleza de Brimstone Hill · /destinations/brimstone-hill-fortress · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Zona Colonial de Santo Domingo · /destinations/zona-colonial-santo-domingo · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · Havana Velha · /destinations/old-havana · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Destinos (América Central e Caribe) · San Salvador · /destinations/san-salvador-island · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 13/12 · Grandes exploradores · Edward Wilson · /explorers/edward-wilson · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Frederick Cook · /explorers/frederick-cook · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Steve Fossett · /explorers/steve-fossett · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Semyon Dejnev · /explorers/semyon-dezhnev · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Francisco Pizarro (rascunho) · /explorers/francisco-pizarro · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · James Weddell (lote A1, confirmar publicação) · /explorers/james-weddell · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Theodore Roosevelt (lote A1, confirmar publicação) · /explorers/theodore-roosevelt · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Aimé Bonpland (lote A1, confirmar publicação) · /explorers/aime-bonpland · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Hjalmar Johansen (lote A1, confirmar publicação) · /explorers/hjalmar-johansen · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)
- 13/12 · Grandes exploradores · Buzz Aldrin (lote A1, confirmar publicação) · /explorers/buzz-aldrin · alimenta: Grandes exploradores, linha do tempo (nascimento/morte/feitos), globo (rotas)

## 11/12/2026
- 11/12 · Destinos · Parque Histórico Nacional de Cumberland Gap · /destinations/cumberland-gap-national-historical-park · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 11/12 · Guias de destino (categorias) · Cachoeiras e rios · /guias-de-destino/cachoeiras-e-rios · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Cavernas e mundo subterrâneo · /guias-de-destino/cavernas-e-mundo-subterraneo · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Desertos, dunas e cânions · /guias-de-destino/desertos-dunas-e-canions · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Guias de destino · /guias-de-destino · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Mares, ilhas e mergulho · /guias-de-destino/mares-ilhas-e-mergulho · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Montanhas e grandes cumes · /guias-de-destino/montanhas-e-grandes-cumes · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Parques nacionais e reservas · /guias-de-destino/parques-nacionais-e-reservas · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Patrimônio Mundial · /guias-de-destino/patrimonio-mundial · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Polos e geleiras · /guias-de-destino/polos-e-geleiras · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Rotas, passagens e portos históricos · /guias-de-destino/rotas-passagens-e-portos-historicos · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Safáris e vida selvagem · /guias-de-destino/safaris-e-vida-selvagem · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Trilhas e trekking · /guias-de-destino/trilhas-e-trekking · alimenta: categorias de destinos, contagens
- 11/12 · Guias de destino (categorias) · Vulcões · /guias-de-destino/vulcoes · alimenta: categorias de destinos, contagens
- 11/12 · Página de conteúdo · Áudios · /conteudo/audios · alimenta: acervo


### Entradas de 14/12 a 16/12 (parte final do arquivo)
- 05/12 · Destinos · Utqiagvik · /destinations/utqiagvik · alimenta: destinos, mapa, linha do tempo (fatos do lugar), exploradores citados
- 05/12 · (CMS, id 6b13f1a9…) · Flávio Leão · /aventureiros-e-exploradores/flavio-leao (conferir coleção) · alimenta: autores/WAS
- 2026-12-13 · Grandes exploradores · Mungo Park · /explorers/mungo-park · alimenta: Perrengues (mungo-park-hat), Neste dia (11/9/1771, 20/7/1796), Linha do tempo (1796 Níger), rota Níger
- 2026-12-13 · Grandes exploradores · Alexandra David-Néel · /explorers/alexandra-david-neel · alimenta: linha do tempo (Lhasa, fev. 1924), neste dia (24/10 nasc., 8/9 morte), perrengue David-Néel em Lhasa

- 2026-12-13 | Grandes exploradores | Sacadura Cabral | /explorers/sacadura-cabral | alimenta: linha do tempo (travessia 1922, desaparecimento 1924), neste dia (30/3, 17/6, 15/11), rotas (Lisboa–Rio 1922)
- 13/12/2026 · Heróis Invisíveis (coleção Grandes exploradores) · Pei Xiu · /explorers/pei-xiu (4 línguas) · alimenta: linha do tempo (271, regras da cartografia), Neste dia (não, só ano)
- 13/12/2026 · Grandes exploradores · Sacadura Cabral · foto corrigida: legenda e alt passam a dizer "busto de bronze no Museu de Marinha" (PT; EN/ES/FR só no alt da foto principal)
- 13/12/2026 · Grandes exploradores · Edward Bransfield · /explorers/edward-bransfield · alimenta: linha do tempo (30/1/1820), Neste dia (30/1 e 31/10), Península Antártica (ligado)
- 13/12/2026 · Heróis Invisíveis · Gerardus Mercator · /explorers/gerardus-mercator (item 6b1ee9da515f1539ce875fc0) · alimenta: linha do tempo (1538 nome América; 1569 projeção; 1595 Atlas), neste dia (5/3 nascimento; 2/12 morte), reportagem continentes
- 13/12/2026 · correção · Gago Coutinho e Sacadura Cabral (perfis): o segundo avião de 1922 passa a se chamar "Pátria" (algumas fontes dizem "Portugal"), nas 4 línguas · alimenta: linha do tempo
- 2026-12-13 · Grandes exploradores (Heróis Invisíveis) · Bartolomeu de Gusmão · /explorers/bartolomeu-de-gusmao · alimenta: linha do tempo (1709, balão em Lisboa), neste dia (8/8/1709; 18/11/1724), aviação
- 2026-12-13 · Grandes exploradores (Heróis Invisíveis) · Abraão Zacuto · /explorers/abraham-zacuto (item 6b1eeb2ff5ae49fdc4e2e96c) · alimenta: linha do tempo (Almanach Perpetuum, Leiria 1496); neste dia (25/2/1496); ligação com Vasco da Gama
- 2026-12-13 · Grandes exploradores (Heróis Invisíveis) · Pedro Nunes · /explorers/pedro-nunes · alimenta: linha do tempo (1537 Tratado da Sphera; 1547 cosmógrafo-mor), neste dia (11/08/1578)
- 13/12/2026 · Grandes exploradores · Paul Pelliot · /explorers/paul-pelliot · alimenta: linha do tempo (Dunhuang 25/2/1908, Pequim 1900), Neste dia (28/5, 26/10, 25/2), globo
- 2026-12-13 · Grandes exploradores / Heróis Invisíveis · Inō Tadataka · /explorers/ino-tadataka · alimenta: linha do tempo (1800 primeira medição; 1821 mapa completo), neste dia (11/2 nascimento; 17/5 morte), lugares (Japão)
- 13/12/2026 · Perrengues · foto trocada: wrong-way-corrigan, tham-luang-rescue, slocum-carpet-tacks (4 línguas) · alimenta: —

- 13/12/2026 19:12 (espelho): Semion Dejnev com retrato artístico (envelope soviético de 1973, "não há retrato autêntico") nos 4 idiomas; home: "Quase 300 rotas" virou "300 rotas" (script was300rotas). Tema 1.1.16 (cards-1.0.1) pronto no Worker, ainda NÃO no HEAD. Ver backup-webflow/dejnev-foto-2026-12-13/LEIA.md

- 13/12/2026 · Heróis Invisíveis · novo perfil: maria-sibylla-merian (4 línguas, foto 1679, prancha 18) · alimenta: herois.json pub true
- 13/12/2026 · Heróis Invisíveis · novo perfil: sacagawea (4 línguas, paisagem da trilha Lewis & Clark + estátua de 1910 como representação posterior) · alimenta: herois.json pub true

- 13/12/2026 · Heróis Invisíveis · novo perfil: bungaree (4 línguas, retrato de Augustus Earle c. 1826, carta de Flinders 1814) · alimenta: herois.json pub true

- 13/12/2026 · Heróis Invisíveis · novo perfil: susi-and-chuma (4 línguas, foto de 1874 em Newstead Abbey, gravura da árvore de Chitambo; links para David Livingstone e o Perrengue livingstone-lion) · alimenta: herois.json pub true
- 2026-12-13 · Heróis Invisíveis · Jeanne Baret · /explorers/jeanne-baret (PT/EN/ES/FR) · item 6b1eee486653390a431b35a5 · espelho publicado

- 13/12/2026 · Heróis Invisíveis · novo perfil: tupaia (4 línguas, mapa de Tupaia c. 1769 da British Library, desenhos das canoas e da troca com Banks; links para James Cook e Joseph Banks) · alimenta: herois.json pub true

- 13/12/2026 · Heróis Invisíveis · novo perfil: nain-singh-and-kintup (4 línguas, mapa de Trotter 1877 da viagem de Nain Singh, retrato de Nain Singh e foto de Kintup em 1914; os pundits do Tibet) · item 6b1eeed777f1448270b173c3 · alimenta: herois.json pub true

- 13/12/2026 · Heróis Invisíveis · novo perfil: ahmad-ibn-majid (4 línguas, item 6b1eeedf0711d256a74ef7fb; dhow atual em domínio público + trecho do Kitab al-Fawa'id; disputa sobre o piloto de Vasco da Gama separada em fato/dúvida/especulação; links para Vasco da Gama e Abraham Zacuto) · alimenta: herois.json pub true · espelho publicado

- 13/12/2026 · Heróis Invisíveis · novo perfil: francis-beaufort (4 línguas, retrato de Stephen Pearce; links para Robert FitzRoy e Charles Darwin) · item 6b1eeea947bd4f764c17d645 · espelho publicado · alimenta: herois.json pub true
- 13/12/2026 · correção · Heróis Invisíveis · Sacagawea PT: "um herói invisível" → "uma heroína invisível" (item 6b1eee6af4971897ea729fa6, só PT); render.py com H['fem'] para heroínas (Baret, Jane Franklin, Malinche, Merian, Sacagawea) · espelho publicado · backup: backup-webflow/heroinas-feminino-2026-12-13/
- 13/12/2026 · Heróis Invisíveis · novo perfil: samuel-fritz (4 línguas, capa: mapa de 1707 da LoC/WDL; 2ª imagem: versão francesa CC0; links para Francisco de Orellana e Pedro Teixeira) · item 6b1ef05a394fe5d4c1665ff7 · espelho publicado · alimenta: herois.json pub true
- 13/12/2026 · foto pendente resolvida · Susi e Chuma (item 6b1eee7777f1448270b15515): foto-principal nas 4 línguas (fotografia de 1874) + imagens do corpo geradas (Susi_and_Chuma, Tree_in_central_Africa) · backup: backup-webflow/fotos-pendentes-2026-12-13/
- 13/12/2026 · foto pendente resolvida · Francis Beaufort (item 6b1eeea947bd4f764c17d645): foto-principal nas 4 línguas (retrato de Stephen Pearce) + imagem do corpo gerada · backup: backup-webflow/fotos-pendentes-2026-12-13/
- 13/12/2026 · Heróis Invisíveis · novo perfil: malinche — Malinche (Doña Marina) (4 línguas, capa: Lienzo de Tlaxcala c. 1550, domínio público; sem 2ª imagem livre em boa resolução; sem link para Cortés, perfil inexistente) · item 6b1ef082f4971897ea73546b · /explorers/malinche · espelho publicado · alimenta: herois.json pub true, linha do tempo (1519)
- 13/12/2026 · Grandes exploradores · novos perfis: beto-pandiani (item 6b1ef1d1308ef738e3eb5076) e igor-bely (item 6b1ef28b324727c95a9bd9ca) · Oceanos e navegação, 4 línguas, país br (Igor: br fr), ícone perereca-bussola, bloco Fato e debate (Kotic/Kotik e barco de apoio "a confirmar"; distância da Rota Polar 2.500–3.100 km) · capas livres do Commons (Bransfield Strait e Antarctic Sound, Godot13) · links para os perfis WAS /aventureiros-e-exploradores/beto-pandiani e /igor-belly · /explorers/beto-pandiani, /explorers/igor-bely · espelho publicado · backup: backup-webflow/exploradores-lote-b1-2026-12-13/
- 13/12 18h20 · Neste dia na aventura: +108 fatos (780 → 888), 4 línguas. 18h25: retirados (sem foto), junto com 21 antigos sem foto; ficam 759. Registro backup-webflow/neste-dia-113-2026-12-13/LEIA.md
- 13/12 18h15 · Home, Destinos de Aventura: rodízio com todos os 154 destinos (Worker /v1/cms/destinos-home-1.json). Registro backup-webflow/rodizio-destinos-2026-12-13/LEIA.md
- 13/12 ~19h · Neste dia na aventura, lote 1: +34 fatos com foto e texto completo (760 → 794); 14 dias fracos com 3 fatos. Registro backup-webflow/neste-dia-113-2026-12-13/LEIA.md
- 13/12 18h55 · Neste dia na aventura, lote janeiro: +24 fatos com foto, texto completo e fonte conferida (794 → 818); todos os dias de janeiro com 3 ou mais; foto do Explorer 3 trocada (528 → 5472 px). Registro backup-webflow/neste-dia-113-2026-12-13/LEIA.md

- 13/12 19h26: Linha do tempo 1.9.3 no espelho (arrastar janela, faixas de era, escuro mais claro). LEIA em backup-webflow/linha-do-tempo-1.9.3-2026-12-13/

- 13/12 20h00: Neste dia 25/01 (Amundsen em Framheim) com a explicação 25/26 de janeiro nas 4 línguas.
- 13/12 20h08: Inuit com mini mapa v68 (ficha fixa); tema 1.1.27 no HEAD (legenda dos mapas, ícone Sortear 2x, selos de idioma).
- 13/12 20h12: "Ajude a melhorar" 1.0.3 (texto em 3 linhas, sem orelhas no tema claro), em todo o espelho.
- 13/12 20h18: trocar de idioma mantém a posição da página (wasrolagemmelhorar 1.0.4), em todo o espelho.
- 13/12 20h30: mini mapas em tela cheia na altura toda e com a ficha mais larga (ajustes-1.0.0, wasrolagemmelhorar 1.0.5), em todo o espelho.
- 13/12 20h45: Neste dia, lote de fevereiro: +26 fatos (818 → 844), todos os dias de fevereiro com 3 ou mais; dados pelo Worker, sem mexer no Webflow.
- 13/12 20h48: 11 reportagens passaram para o mini mapa v68 (ficha fixa), espelho.
- 13/12 21h30: Grandes exploradores da home sorteados entre os 194 do CMS (Worker exploradores-home-1, gehomerodizio5 2.0.0), espelho.
- 13/12 21h53: home sem os 136 cards fixos de exploradores (gehomerodizio5 2.0.1), espelho.
- 13/12 22h12: página Heróis Invisíveis volta a mostrar os 30 perfis (herois-1.0.1), espelho.
- 13/12 22h25: Igor Bely com foto dele no perfil de explorador (4 línguas); Mungo Park com o rosto nos cards (ajustes-1.0.2). Espelho.
- 13/12 23h55: Destaque do dia na home (gehomerodizio5 2.1.0) e página /mundo-was/destaque-do-dia. LEIA: backup-webflow/destaque-do-dia-2026-12-13-LEIA.md
- 13/12 23h15: Galerias de Fotos, foto ampliada quebrada (Salar de Uyuni e outras 29 galerias): ajustes 1.0.4 (loader wasrolagemmelhorar 1.0.9) + workflow fotos-galerias.yml gerando 585 copias leves. LEIA: v1/ajustes/LEIA.md
- 14/12 00h30: Home, Perrengues e Descobertas pela Cloudflare (rota serie-home) + botão Aleatório; embeds antigos removidos. LEIA: backup-webflow/home-perrengues-descobertas-2026-12-14/LEIA.md
- 14/12 00h50: Home, Biblioteca pela Cloudflare (rota livros-home, 461 livros com capa; antes 100). LEIA: backup-webflow/home-biblioteca-2026-12-14/LEIA.md
- 14/12 01h05: Recordes 1.0.2 (ícone de sorteio no botão Outros recordes, rodapé da home); ajustes 1.0.5 (Fernão Mendes Pinto 55% 25%), loader 1.0.10.
- 14/12 08h50: ajustes 1.0.6 (ícone de sorteio no botão dos Destinos da home), loader 1.0.11.
- 14/12 09h55: Biblioteca, script de página bibcomplemento 1.0.0 (estantes acima de 100 completadas pela Cloudflare). Agendada verificação semanal (segundas 10h17) do limite de 100. LEIA: backup-webflow/biblioteca-complemento-2026-12-14/LEIA.md
- 14/12 10h10: Grandes exploradores, script de página gpcomplemento 1.0.1 (listas #gp-src completadas pela Cloudflare acima de 200); rota exploradores-home com país, ordem e data (cache c=3). LEIA: backup-webflow/grandes-exploradores-complemento-2026-12-14/LEIA.md
- 14/12 09h20: ajustes 1.0.7 (retrato de Amundsen sem a tarja), loader 1.0.12.
- 14/12 09h40: ajustes 1.0.8 (Amundsen corrigido: sem ampliar, foto no campo inteiro alinhada por baixo, só sem o filete; a 1.0.7 foi descartada), loader 1.0.13.
- 14/12 09h45: CMS Grandes exploradores, Joshua Slocum (6b1ee6060c40ff8c33c537a9): campo paises "ca, us" -> "ca us" nos 4 idiomas (o selo "CA," no Explore por país). Desfazer: voltar o texto do campo.
- 14/12 09h55: ajustes 1.0.9 (linhas do tempo: miolo branco no tema claro), loader 1.0.14.
- 14/12 10h15: mini mapas (12 páginas): título do mapa não fica mais sob o painel, contador acima das setas e painel de cards mais largo no computador, 340 px (ajustes-1.0.10, loader wasrolagemmelhorar 1.0.15), só no espelho. Desfazer: loader 1.0.14. LEIA: v1/ajustes/LEIA.md
- 14/12 10h30: livros ligados a 4 perfis (Igor Bely, Joshua Slocum, Lincoln Ellsworth, Theodore Roosevelt), campo livros-para-ler, só espelho. Backup/desfazer: backup-webflow/livros-perfis-2026-12-14/LEIA.md
- 14/12 11h00: perfis de exploradores sorteiam 4 livros entre todos os ligados a cada carregamento (ajustes-1.0.11, loader wasrolagemmelhorar 1.0.16). Livros ligados: Beto Pandiani (9), Lund, Messner e Amundsen (+1 cada). Só espelho. Desfazer: loader 1.0.15; livros: backup-webflow/livros-perfis-2026-12-14/LEIA.md
- 14/12 12h05: perfil de aventureiro de Beto Pandiani com um mapa só (As travessias no mapa): 7 expedições com seletor, ficha com início/fim/paradas, Rota Polar completa (estrada Port Townsend/Seattle–Tuktoyaktuk + paradas). Mini mapa v70 no template Aventureiros; ajustes 1.0.13 (loader 1.0.18). Só espelho. LEIA: backup-webflow/pandiani-mapa-unico-2026-12-14/LEIA.md
- 14/12 13h00: perfis de aventureiros ganharam as seções 'Livros de <nome>' e 'Para ler' (perfil-livros 1.0.1, rota /v1/cms/livros-perfil-1.json; rodapé do template Aventureiros); foto do Alberto quadrada na lista de aventureiros (ajustes 1.0.14, loader 1.0.19). Só espelho.
- 14/12 13h25: perfil de Roy Rudnick e Michelle Weiss com um mapa só (voltas + Latitude 70 + Expedição Patagônia), mini mapa v71 no template Aventureiros. Só espelho. LEIA: backup-webflow/roy-michelle-mapa-unico-2026-12-14/LEIA.md
- 14/12 13h10: foto do Alberto na lista de aventureiros com o rosto no centro (ajustes 1.0.15, loader 1.0.20). Só espelho. Desfazer: loader 1.0.19.
- 14/12 13h25: página Exploradores e Aventureiros: rosto do Alberto centrado na foto de fundo do card (ajustes 1.0.16, loader 1.0.21). Só espelho. Desfazer: loader 1.0.20.
- 14/12 13h40: perfil de aventureiro de Gustavo Ziller atualizado pelo dossiê editorial, nas 4 línguas (novas seções Livros e Serra do Curral, Denali como tentativa, Annapurna 2013), mapa com status (mini mapa v72 no template Aventureiros). Só espelho. LEIA: backup-webflow/gustavo-ziller-2026-12-14/LEIA.md
- 14/12 14h35: reportagem Rota Polar ganhou a seção 'Livros de Beto Pandiani e Igor Bely' (4 sorteados entre os 9), antes de Créditos: script de página reportagemlivros 1.0.0 (v1/livros/reportagem-livros-1.0.0.js, atributos data-autores e data-antes). Só espelho. Desfazer: remove_page_script reportagemlivros na página 6b08111f9e65b4d1cf73b288.
- 14/12 14h45: Igor Bely (Grandes exploradores): países = França (fr), principal fr, nas 4 línguas (antes br fr). Só espelho.
- 14/12 15h45: ajustes 1.0.18 (loader 1.0.23): seções alternadas em todas as páginas de corpo, Continue a aventura fora do rodapé e 4 em linha, título Outros exploradores com espaço e marcador vermelho, sem sombra entre seções. Desfazer: loader 1.0.21. Só espelho.
- 14/12 16h20: ajustes 1.0.20 (loader 1.0.25): Continue a aventura antes de Outros exploradores; Ajude a melhorar sempre por último antes do rodapé, em todas as páginas. Desfazer: loader 1.0.23. Só espelho.
- 14/12 16h55: ajustes 1.0.21 (loader 1.0.26) + rota do Worker aventureiros-cards-1.json: Outros exploradores sem repetir Continue a aventura; fotos dos cards quadradas. Desfazer: loader 1.0.25. Só espelho.
- 14/12 17h30: Grandes exploradores — perfil novo "Barão de Langsdorff" (item 6b204fcd4e42b160c252e5f1, slug barao-de-langsdorff), 4 línguas, retrato de Hercule Florence (1827, recorte do busto) e aguada de Adrien Taunay (Porto Feliz, 1826), mapa SVG próprio. Gerador: ferramentas/exploradores/perfis/langsdorff.py; payloads em backup-webflow/exploradores-2026-12-13/barao-de-langsdorff-*.json. Desfazer: arquivar o item (não apagar). Só espelho. Sem ícone de cabeçalho (campo vazio).
- 14/12 17h55: ajustes 1.0.22 (loader 1.0.27): mapa em tela cheia volta a ocupar a tela toda (Grandes exploradores e demais páginas com seções alternadas). Desfazer: loader 1.0.26. Só espelho.
- 14/12 18h45: Igor Bely (aventureiro): slug igor-belly -> igor-bely (4 línguas); mini mapa v73 no modelo Aventureiros; ajustes 1.0.23 (loader 1.0.28) corrige links antigos. Pendentes em backup-webflow/igor-slug-2026-12-14/LEIA.md (JSON-LD, 301). Só espelho. Dossiê PDF de perfis: cancelado pelo Alberto (18h32), nada publicado.
- 14/12 19h10: ajustes 1.0.24 (loader 1.0.29): tema claro — infográficos SVG com painel escuro (morcegos e demais), hover do Radar 'Altos e baixos' na home legível. Desfazer: loader 1.0.28. Só espelho.
- 14/12 19h15: 6 livros do Langsdorff na Biblioteca + ligação ao perfil /explorers/barao-de-langsdorff (com o livro do Florence). Ver backup-webflow/livros-perfis-2026-12-14/LEIA.md.
- 14/12 19h25: 6 aventureiros despublicados por ordem do Alberto (Vicente, Sabrina, Tiago Santa Ritta, Thiago Salles, Marlon, Bruno). Ver backup-webflow/aventureiros-rascunho-2026-12-14/LEIA.md.
- 14/12 21h10: ajustes 1.0.25 + carregador 1.0.30 (tema claro: rodapé 'Cadastre seu e-mail' no hover, botão 'Ver todas as galerias', '?' da Linha do tempo). Desfazer: voltar o carregador para 1.0.29.
- 14/12 22h15: Laços de aventura (piloto Alcides e Tatiana): lacos-1.0.0.js via ajustes 1.0.26 + carregador 1.0.31. Desfazer: carregador 1.0.30.
- 14/12 22h40: ajustes 1.0.27 + carregador 1.0.32 (Outros exploradores: crédito sobre a foto, nome grudado). Desfazer: carregador 1.0.31.
- 14/12 23h30: Laços de aventura em 31 perfis (lacos-1.0.1 via ajustes 1.0.28 + carregador 1.0.33). Desfazer: carregador 1.0.32.
- 15/12 00h40: tema 1.1.28 no HEAD do site (botão com 3 modos: claro, escuro, auto; primeira visita no auto). Resto do HEAD conferido idêntico. Desfazer: trocar 1.1.28 por 1.1.27 no HEAD e publicar só o espelho.
- 15/12 01h00: Havana Velha (/destinations/old-havana): Bonpland incluído em 'exploradores que passaram por aqui' (4 idiomas). Antes: Colombo, De Soto, Humboldt (ids 6b0856235f93b80c34cee04c, 6b0855f60fa0cfdec16a8432, 6b0855ed189f4eeea850797b). Desfazer: tirar 6b1ee539c854890e51b824f3 do campo.
- 15/12 01h15: ajustes 1.0.29 + carregador 1.0.34 (frase sob o nome em Outros exploradores e aventureiros). Desfazer: carregador 1.0.33.
- 15/12 01h50: mini mapa v74 no modelo Aventureiros (um mapa só em Guilherme Kodja, Valter Patrial e Alexandre Socci; o 2º fica oculto; seletor de vistas). Desfazer: voltar o footer do modelo Aventureiros para mini-mapa-v73.js.
- 15/12 07h10: um mapa só também em Amundsen e Ousland (modelo Grandes exploradores → mini-mapa-v76) e no Iguaçu e Chapada dos Veadeiros (modelo Destinos → mini-mapa-v75). Os dois modelos estavam na v68; v75/v76 trazem também as melhorias v69–v74. Nordeste da Groenlândia ficou com 2 mapas (coordenadas de desenho diferentes). Desfazer: voltar a linha do mini mapa desses dois modelos para v68.
- 15/12/2026 — rodapés dos modelos Grandes exploradores (v76→v77) e Destinos (v75→v77): mapa da WAS no lugar dos mapas desenhados (10 exploradores + Darwin) e um mapa só no Nordeste da Groenlândia. Desfazer: voltar a linha do mini mapa. Ver v1/mini/LEIA.md.
- 15/12/2026 — rodapé do modelo Destinos: + v1/textos/trocas-1.0.0.js (Groenlândia: texto do mapa no singular, 4 línguas). Desfazer: tirar a linha. Ver backup-webflow/groenlandia-mapa-2026-12-15/LEIA.md
- 15/12/2026 08h16 — reportagem Antártica: rodapé v68→v78, um mapa da WAS com 3 vistas. Desfazer: voltar para v68. Ver v1/mini/LEIA.md
- 15/12/2026 09h45 — 29 páginas antigas /mundo-was/parque-nacional-* + reserva-de-caca-de-moremi viraram rascunho; links levam ao destino novo (ajustes 1.0.30, carregador 1.0.35); busca sem elas. Ver backup-webflow/paginas-parques-antigas-2026-12-15/LEIA.md
- 15/12/2026 09h50 — reportagens Aéropostale e Navegação portuguesa: script de página wasminimapa 65.1.0 -> 78.0.0 (hospedado v78 com SRI). Desfazer: add_page_script versão 65.1.0.
- 15/12/2026 10h00 — modelo Grandes exploradores: + perfil-livros-explorador 1.0.0 ("Livros de <nome>" separado do "Para ler"; 79 exploradores, 115 livros; de-para conferido à mão, 6 falsos removidos). Desfazer: apagar o bloco do rodapé.
- 15/12/2026 10h40 — Neste dia: lote de março (+26 fatos, 844 → 870), todos os dias de março com 3+. Dados pelo Worker. Ver backup-webflow/neste-dia-marco-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de abril (+28, 870 → 898). Ver backup-webflow/neste-dia-abril-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de maio (+26, 898 → 924). Ver backup-webflow/neste-dia-maio-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de junho (+23, 924 → 947). Ver backup-webflow/neste-dia-junho-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de julho (+24, 947 → 971). Ver backup-webflow/neste-dia-julho-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de agosto (+26, 971 → 997). Ver backup-webflow/neste-dia-agosto-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de setembro (+25, 997 → 1022). Ver backup-webflow/neste-dia-setembro-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de outubro (+30, 1022 → 1052). Ver backup-webflow/neste-dia-outubro-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de novembro (+25, 1052 → 1077; 13/11 ficou com 2). Ver backup-webflow/neste-dia-novembro-2026-12-15/LEIA.md
- 15/12/2026 — Neste dia: lote de dezembro (+26, 1077 → 1103; 20/12 ficou com 2). Ano completo: só 13/11 e 20/12 com 2 fatos. Ver backup-webflow/neste-dia-dezembro-2026-12-15/LEIA.md
- 15/12/2026 — Linha do tempo: grupo A (+16 fatos, 1156 → 1172; ids lt-a). Ver backup-webflow/linha-do-tempo-grupos-2026-12-15/LEIA.md
- 15/12/2026 — Linha do tempo: grupo B (+5 fatos, 1172 → 1177; ids lt-b). Ver backup-webflow/linha-do-tempo-grupos-2026-12-15/LEIA.md
- 15/12/2026 — Linha do tempo: grupo C (+20 fatos de destinos, 1177 → 1197; ids lt-c). Ver backup-webflow/linha-do-tempo-grupos-2026-12-15/LEIA.md
- 15/12/2026 — Linha do tempo: grupo D (+10 fatos, 1197 → 1207; ids lt-d) e Globo do Tempo 1.7.5 (DV novo). Ver backup-webflow/linha-do-tempo-grupos-2026-12-15/LEIA.md
- 15/12/2026 — Recordes: +30 e categoria Mergulho e profundezas (61 → 91); recordes-1.0.3.js. Ver backup-webflow/recordes-novos-2026-12-15/LEIA.md
- 15/12/2026 — Biblioteca: 15 livros citados nos perfis (4 línguas) e ligados ao "Para ler" de 12 exploradores. Desfazer: backup-webflow/livros-perfis-2026-12-15/LEIA.md
- 15/12/2026 11h58 — Laços: retratos maiores para 6 exploradores (lacos-1.0.2, ajustes 1.0.31, carregador wasrolagemmelhorar 1.0.36). Desfazer: carregador 1.0.35. Ver backup-webflow/lacos-retratos-2026-12-15/LEIA.md
- 15/12/2026 12h05 — Laços: Celso Cavallini ligado a Américo Vespúcio (lacos-1.0.3, ajustes 1.0.32, carregador 1.0.37). Desfazer: carregador 1.0.36.
- 15/12/2026 12h25 — Laços: 5 correções de fato após checagem das fontes (lacos-1.0.4, ajustes 1.0.33, carregador wasrolagemmelhorar 1.0.38). Desfazer: carregador 1.0.37. Relatório: revisao/lacos-fontes-2026-12-15.md
- 2026-12-15 · Reportagem Auroras (/mundo-was/auroras) com traduções EN/ES/FR e SEO; aurora-1.0.1.js · LEIA: backup-webflow/reportagem-auroras-2026-12-15/LEIA.md
- 2026-12-15 · Neste dia: Chkalov, Vancouver (Washington, EUA) explicitado nas 4 línguas · LEIA: backup-webflow/LEIA-neste-dia-correcoes.md
- 15/12 13h31: carregador wasrolagemmelhorar 1.0.39 (fundo do html preto: some a tarja bege abaixo do rodapé no iPhone, tema claro). Desfazer: voltar o carregador para 1.0.38 e publicar só o espelho.
- 15/12 13h36: carregador 1.0.40 = 1.0.39 + sem o 'elástico' vertical do Safari (overscroll-behavior-y:none em html e body): a página para no fim do rodapé. Efeito colateral: no Safari, puxar para baixo no topo não recarrega a página. Desfazer: voltar para 1.0.39 (ou 1.0.38) e publicar só o espelho.
- 15/12 13h45: carregador 1.0.41 = elástico de volta + fundo-1.0.1.js (Safari 26 pinta a faixa sob a barra com o fundo do body; agora html preto, body transparente e a cor do tema numa camada até o início do rodapé). Desfazer: carregador 1.0.38 e publicar só o espelho.
- 15/12 14h35: Auroras — aurora-1.0.2.js (tema claro: cores, ciclo e mapa do Kp sobre painel escuro #0b1420). Desfazer: rodapé da página volta para aurora-1.0.1.js. Padrão de temas em dev/PADRAO-TEMAS.md e verificador v1/verificador/verificar-contraste-1.0.0.js (não referenciado pelo site).
- 15/12 15h20: Grande reportagem Astrofotografia (/mundo-was/astrofotografia), 4 línguas, astrofoto-1.0.1.js; fora do menu, aguarda revisão. LEIA: backup-webflow/reportagem-astrofotografia-2026-12-15/LEIA.md
- 15/12 18h15: ajustes 1.0.34 + carregador 1.0.42: busca do Mapa da aventura legível no tema claro (lista branca, texto escuro). Desfazer: carregador 1.0.41.
- 15/12 18h20: ajustes 1.0.35 + carregador 1.0.43: botão vermelho do Mapa (quadrado com mapinha) na barra do topo, ao lado do botão de tema, em todas as páginas menos no próprio mapa; abre o mapa na língua da página. Desfazer: carregador 1.0.42.
- 15/12 18h30: Galeria "Astrofotografia" (/galerias/astrofotografia), 24 fotos livres do Commons, 4 línguas; seção da galeria na reportagem de astrofotografia e botões cruzados Auroras ↔ Astrofotografia. LEIA: backup-webflow/galeria-astrofotografia-2026-12-15/LEIA.md
- 15/12 19h05: ajustes 1.0.36 + carregador 1.0.44: legenda da tela cheia das galerias centralizada sob a foto; hover do Radar "Altos e baixos" visível no tema escuro; botão de tema com sol amarelado, lua azulada e, no Auto, barra diagonal entre os dois. Desfazer: carregador 1.0.43.
- 15/12 19h10: Mundo por Terra com mini-mapa v80 (era v68): "Ler na página" fecha a tela cheia e leva ao trecho certo (São Bento do Sul → "Os dois nasceram em São Bento do Sul"). LEIA: v1/mini/LEIA.md. Desfazer: wasminimapa 68.0.0 na página.
- 15/12 20h25: ajustes 1.0.37 + carregador 1.0.45: galerias com "Créditos e licenças" na caixa de baixo e aviso certo para cada tipo de galeria (substitui o aviso fixo de 2016-2023). Desfazer: carregador 1.0.44.
- 15/12 20h25: galeria Astrofotografia com miniaturas de 960 px (v1/leves-m; de ~6 MB para ~2 MB na grade); imagem de compartilhamento (Open Graph) nas reportagens Astrofotografia e Auroras, que agora aparece no card "Mais sobre este lugar". Faltam imagem de compartilhamento: /mundo-was/destaque-do-dia e /mundo-was/expedicoes-historicas.
- 15/12 20h55: revisão das galerias — "Mais sobre este tema", linha vertical removida da caixa, ajustes 1.0.38 + carregador 1.0.46 (painel de texto sem o vão de 450 px), tags limpas em 17 galerias (4 línguas) e títulos em PT corrigidos em 13. LEIA: backup-webflow/galerias-revisao-2026-12-15/LEIA.md
- 15/12 21h20 · Home · capa do Thistlegorm trocada (foto 33, Wikicomman, CC BY-SA 4.0) · backup-webflow/capa-thistlegorm-home-2026-12-15/LEIA.md
- 15/12 21h35 · Home · Biblioteca: legenda das capas e enquadramento corrigidos (ajustes 1.0.40, carregador 1.0.48) · v1/ajustes/LEIA.md
- 15/12 20h58 · Home · Galeria: crédito e quadro corrigidos (ajustes 1.0.39, carregador 1.0.47) · v1/ajustes/LEIA.md
- 15/12 21h45 · Home · "Matéria de capa" extinta: painel da Aéropostale passa a "Grande reportagem · Grandes exploradores" (EN Feature story · Great explorers; ES Gran reportaje · Grandes exploradores; FR Grand reportage · Grands explorateurs). Desfazer: voltar o texto do bloco bb23dfac-4bc4-21d3-9018-7f5f4d78dd73 nas 4 línguas (antes: Matéria de capa / Cover story / Reportaje de portada / À la une).
- 15/12 21h52 · Home · painel de Bwindi: "Destino" -> "Guia de destino" nas 4 línguas (bloco dc235e94-a010-901b-993e-ae0464d19ade; antes Destino / Destination / Destino / Destination).
- 15/12 22h35 · Mapas · fotos reenquadradas: Chimpanzés de Kibale (mapas) e abelharucos (guia de Bwindi) (ajustes 1.0.41, carregador 1.0.49) · v1/ajustes/LEIA.md
- 15/12 22h50 · Bwindi · abelharucos reenquadrados de novo, 50% 46% (ajustes 1.0.42, carregador 1.0.50) · v1/ajustes/LEIA.md
- 15/12 22h55 · Site todo · crédito sobre as fotos dos cartões legível no tema claro (ajustes 1.0.43, carregador 1.0.51) · v1/ajustes/LEIA.md
- 15/12 23h05 · Home · rodízio das capas 2.0.0 (ordem nova, Auroras e Astrofotografia na home, 4 línguas) · backup-webflow/rodizio-capas-2026-12-15/LEIA.md
- 15/12 23h30 · Home · cores de fundo em ciclo de 3 (rodízio 2.0.1) · backup-webflow/rodizio-capas-2026-12-15/LEIA.md
- 15/12 23h45 · Home · Galeria: montagem do cume do Carstensz fora do mosaico (rodízio 2.0.3) · backup-webflow/rodizio-capas-2026-12-15/LEIA.md
- 16/12 07h20: Grandes exploradores — perfil novo "Hercule Florence" (item 6b22633398c300e6ac7330b7, slug hercule-florence), 4 línguas, retrato c. 1875 e Salto Augusto (1828), domínio público. Mapa da WAS: mini-mapa v81 no rodapé do modelo Grandes exploradores (era v77). Ver backup-webflow/exploradores-novos-2026-12-16/LEIA.md. Desfazer: arquivar o item; voltar o rodapé para v77. Só espelho.
- 16/12 07h35: Grandes exploradores — perfil novo "Euclides da Cunha" (item 6b2265c258f7983692d3a01d), 4 línguas, mapa da WAS (mini-mapa v82 no rodapé do modelo, era v81). Ver backup-webflow/exploradores-novos-2026-12-16/LEIA.md. Desfazer: arquivar o item; voltar o rodapé para v81. Só espelho.
- 16/12 07h45: Grandes exploradores — perfil novo "Emilie Snethlage" (item 6b2268a5f8f1cf08e326f839), 4 línguas, mapa da WAS (mini-mapa v83 no rodapé do modelo, era v82). Desfazer: arquivar o item; voltar o rodapé para v82. Só espelho.
- 16/12 07h52: modelo Grandes exploradores — bloco <style> no rodapé: anos da linha do tempo (tema escuro, #ef5a48) e legendas (tema claro, #4a5361) legíveis quando a seção tem fundo dw-alt. Achado no perfil de Snethlage pelo verificador (2,65 e 4,46); depois do ajuste, zero itens nos dois temas. Desfazer: apagar o bloco do rodapé.

- 16/12 07h56 — Novo grande explorador: Alexandre Rodrigues Ferreira (PT/EN/ES/FR), item 6b226d1b4b132b938ed6bb72, com mapa da WAS (mini-mapa v84). Só no espelho. Desfazer: arquivar o item; rodapé do modelo de volta para v83.
- 16/12 08h15 — Novo grande explorador: Hiram Bingham (PT/EN/ES/FR), item 6b2270a3ee5134d8c8837742, com mapa da WAS (mini-mapa v85). Só no espelho. Desfazer: arquivar o item; rodapé do modelo de volta para v84.
- 16/12 08h30 — Novo grande explorador: Álvar Núñez Cabeza de Vaca (PT/EN/ES/FR), item 6b2274102a601c22cedd3e90, com mapa da WAS (mini-mapa v86). Só no espelho. Desfazer: arquivar o item; rodapé do modelo de volta para v85.
- 16/12 08h55 — Novo grande explorador: Victor Vescovo (PT/EN/ES/FR), item 6b2279fbf058631b837b2ed5, com mapa da WAS (mini-mapa v87). Só no espelho. Desfazer: arquivar o item; rodapé do modelo de volta para v86.
- 16/12 09h20 — Novo destino: El Yunque, Porto Rico (PT/EN/ES/FR), item 6b2280f84231a8ce5061c5c2, slug el-yunque, foto La Coca Falls (Jami430, CC BY-SA 4.0). Entra no espelho na próxima publicação. Desfazer: isDraft true nas 4 línguas (não apagar). Notas: backup-webflow/destinos-territorios-caribe-2026-12-16/LEIA.md.
- 16/12/2026 09h25 · Grandes exploradores · novo perfil: bill-stone (4 línguas, fotos Huautla CC BY-SA; mini mapa v88) · item 6b227fc2028de15c3ba3961b · espelho publicado
- 16/12 09h55 · Home · nenhuma seção fixa colada em outra: grande reportagem entre Perrengues e Descobertas, guia entre Descobertas e Galeria (rodízio 2.1.0, publicado no espelho às 09h45; 2.1.1 com ajuste de contraste da nota da Galeria no rodapé, entra na próxima publicação). Desfazer: src do rodapé da Home para rodizio-capas-2.0.3.js. backup-webflow/home-ordem-fixas-2026-12-16/LEIA.md
- 16/12 09h40 — Novo destino: Stingray City, Ilhas Cayman (PT/EN/ES/FR), item 6b2284f89e77e10b9805b49d, /destinations/stingray-city, foto Kfulgham84 (CC BY-SA 3.0). Espelho publicado; claro/escuro OK. Desfazer: isDraft true nas 4 línguas (não apagar). Notas: backup-webflow/destinos-territorios-caribe-2026-12-16/LEIA.md.
- 16/12 09h48 — Novo destino: Grace Bay, Turks e Caicos (PT/EN/ES/FR), item 6b22871cbb94c9e143b215c3, /destinations/grace-bay, foto Jason Boldero (CC BY 2.0). Espelho publicado; claro/escuro OK. Desfazer: isDraft true nas 4 línguas (não apagar). Notas: backup-webflow/destinos-territorios-caribe-2026-12-16/LEIA.md.
- 16/12/2026 10h45 · Grandes exploradores · Charles Lindbergh: foto do card recortada no rosto (lindbergh-retrato-rosto, Harris & Ewing, domínio público), 4 línguas · novo fileId 6b22958098b8a080f40538bd (antigo 6b085620d64a4b241e28aef2: para desfazer, voltar a esse fileId) · entra na próxima publicação do espelho
- 16/12 10h50 · Home · ordem nova em 23 posições (pedido 09h50): Mapa · última reportagem · último guia · Radar · penúltima reportagem · penúltimo guia · Neste dia · guia · Destinos · reportagem · Recordes · guia · Exploradores · reportagem · Biblioteca · guia · Perrengues · reportagem · Descobertas · guia · Galeria · reportagem · Linha do tempo (rodízio 2.2.0, espelho publicado 10h58; 2.2.1 = contraste da dica de Perrengues no claro, no rodapé, entra na próxima publicação). Desfazer: src do rodapé da Home para rodizio-capas-2.1.1.js. backup-webflow/home-ordem-23-2026-12-16/LEIA.md
- 16/12/2026 10h55 · Grandes exploradores · cartela Heróis Invisíveis (wascartelaherois 1.0.0) e heróis de volta em Últimos publicados (wasultimospublicados 1.1.0) · espelho publicado · desfazer no LEIA herois-invisiveis-2026-12-13
- 16/12/2026 10h53 · Destinos · Trunk Bay (St. John, Ilhas Virgens Americanas, Parque Nacional das Ilhas Virgens): novo destino, slug trunk-bay, item 6b22961c1b27bb11969e5a2b, PT/EN/ES/FR, foto Fred Hsu CC BY-SA 3.0 (asset 6b22961b1b27bb11969e59df), explorador Colombo no campo do destino · espelho publicado ~10h51, claro e escuro OK · desfazer: isDraft true nas 4 línguas e republicar só o espelho (LEIA destinos-territorios-caribe-2026-12-16)
- 16/12/2026 11h01 · Destinos · The Baths (Virgin Gorda, Ilhas Virgens Britânicas, Greater Baths National Park): novo destino, slug the-baths, item 6b22980c504b622a6877f6e7, PT/EN/ES/FR, foto P. Hughes CC BY-SA 4.0 (asset 6b22980b504b622a6877f686), explorador Colombo no campo do destino · espelho publicado ~10h59, claro e escuro OK · desfazer: isDraft true nas 4 línguas e republicar só o espelho (LEIA destinos-territorios-caribe-2026-12-16)
- 16/12/2026 11h10 · Grandes exploradores · Nellie Bly (volta ao mundo em 72 dias, 1889–1890): novo perfil, slug nellie-bly, item 6b2299fb98b8a080f4066eae, PT/EN/ES/FR, fotos domínio público (retrato H. J. Myers c. 1890; jogo do The World, 1890), mini mapa v89 · espelho publicado ~11h08, claro e escuro OK · desfazer: isDraft true nas 4 línguas e rodapé do template de volta a v88 (LEIA exploradores-novos-2026-12-16)
- 16/12/2026 11h22 · Destinos · La Soufrière (Guadalupe, Parc national de la Guadeloupe, Basse-Terre): novo destino, slug la-soufriere-guadeloupe, item 6b229d434fe688a87512992b, PT/EN/ES/FR, foto Anthony Simonet CC BY-SA 3.0 (asset 6b229d424fe688a8751298fc), explorador Colombo no campo do destino · espelho publicado ~11h21, claro e escuro OK (só falso positivo do retrato de Colombo) · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 11h32 · Destinos · Montagne Pelée (Martinica): novo destino, slug montagne-pelee, item 6b229f903c313292a8bb7a85, PT/EN/ES/FR, foto Eugénie Peigné CC BY-SA 3.0 (asset 6b229f903c313292a8bb7a7e), explorador Colombo no campo do destino · espelho publicado ~11h31, claro e escuro OK (só falsos positivos de transição e do retrato de Colombo) · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 11h40 · Grandes exploradores · Annie Smith Peck (Huascarán Norte 1908, Coropuna 1911): novo perfil, slug annie-smith-peck, item 6b22a02950091ad6eba6bc67, PT/EN/ES/FR, fotos domínio público (retrato Chickering 1911, LoC; Peck e guias no navio, 1908), mini mapa v90 · espelho publicado ~11h35, claro e escuro OK · desfazer: isDraft true nas 4 línguas e rodapé do template de volta a v89 (LEIA exploradores-novos-2026-12-16)
- 16/12/2026 11h47 · Destinos · Parque Nacional Arikok (Aruba): novo destino, slug arikok, item 6b22a34610ce885c7f6e4cd7, PT/EN/ES/FR, foto Vlad Podvorny CC BY-SA 3.0 (asset 6b22a34610ce885c7f6e4cd1), sem explorador ligado (Ojeda sem perfil) · espelho publicado ~11h46, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 11h56 · Grandes exploradores · Gertrude Ederle (Canal da Mancha a nado, 6/8/1926): novo perfil, slug gertrude-ederle, item 6b22a4800cdfccb6b2743894, PT/EN/ES/FR, fotos domínio público (retrato nadando, Bain News Service/LoC; desfile na Broadway 27/08/1926, NY World-Telegram & Sun), mini mapa v91 · espelho publicado ~11h54, claro e escuro OK · desfazer: isDraft true nas 4 línguas e rodapé do template de volta a v90 (LEIA exploradores-novos-2026-12-16)
- 16/12/2026 12h10 · Destinos · Parque Nacional Christoffel (Curaçao): novo destino, slug christoffelpark, item 6b22a81a1952c5078fce6695, PT/EN/ES/FR, foto Jerrye and Roy Klotz MD CC BY-SA 3.0 (asset 6b22a8191952c5078fce666c), sem explorador ligado (Ojeda sem perfil) · espelho publicado ~12h07, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 12h22 · Destinos · Parque Nacional Marinho de Bonaire (Bonaire): novo destino, slug bonaire-marine-park, item 6b22ab4991b1a885a70bfa48, PT/EN/ES/FR, foto Kris Mikael Krister CC BY 3.0 (asset 6b22ab4791b1a885a70bf9f6), sem explorador ligado (Ojeda sem perfil) · espelho publicado ~12h21, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 12h33 · Grandes exploradores · Beryl Markham (voo solo leste-oeste sobre o Atlântico, 4–5/9/1936): novo perfil, slug beryl-markham, item 6b22ad5291b1a885a70cdf78, PT/EN/ES/FR, fotos: retrato c. 1930 Tekniska museet CC BY 2.0; Edgar Percival e Markham num jantar, out. 1936, Agence Meurisse/BnF, domínio público; mini mapa v92 · espelho publicado ~12h32, claro e escuro OK · desfazer: isDraft true nas 4 línguas e rodapé do template de volta a v91 (LEIA exploradores-novos-2026-12-16)
- 16/12/2026 12h37 · Destinos · Ilha de Tintamarre (São Martinho): novo destino, slug tintamarre, item 6b22ae0d47c2f74dfa569e01, PT/EN/ES/FR, foto maggieandcharles CC BY-SA 2.0 (asset 6b22ae0d47c2f74dfa569df9), sem explorador ligado (Colombo deu o nome a Nevis, segundo a Wikipedia) · espelho publicado ~12h35, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 12h50 · Destinos · Shoal Bay (Anguilla): novo destino, slug shoal-bay-anguilla, item 6b22b083e6209e7d3d4dd53f, PT/EN/ES/FR, foto onj CC BY 3.0 (asset 6b22b082e6209e7d3d4dd539), sem explorador ligado (primeiro europeu incerto) · espelho publicado ~12h43, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 12h56 · Grandes exploradores · Lynne Cox (nado pelo Estreito de Bering, 7/8/1987; Canal da Mancha 1972/1973; Estreito de Cook 1975; Antártida 2002): novo perfil, slug lynne-cox, item 6b22b22a2458349da2c13aaf, PT/EN/ES/FR, fotos: retrato TEDxMonterey 2012 CC BY-SA 2.0; navio Lyubov Orlova em Neko Harbour, Jerzy Strzelecki, CC BY 3.0; mini mapa v93 · espelho publicado ~12h51, claro e escuro OK (só falso positivo do .wmm-sr) · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 13)
- 16/12/2026 12h58 · Destinos · Soufrière Hills e Plymouth (Montserrat): novo destino, slug soufriere-hills-montserrat, item 6b22b2c4854014c8df85198d, PT/EN/ES/FR, foto Andrew Shiva / Wikipedia CC BY-SA 4.0 (asset 6b22b2c3854014c8df85196b), Colombo ligado (1493), sem nível de alerta no texto (manda consultar o MVO) · espelho publicado ~12h53, claro e escuro OK · desfazer no LEIA destinos-territorios-caribe-2026-12-16
- 16/12/2026 13h00 · Grandes exploradores · Colombo: 7 destinos novos do Caribe em lugares-por-onde-passou (simetria) · lista anterior no LEIA destinos-territorios-caribe-2026-12-16 · entra na próxima publicação do espelho
- 16/12/2026 13h10 · página 404 (utility, 64deae254b5dc28b3180416a): CSS no head para texto claro no tema claro (fundo continua preto) · espelho publicado · desfazer: apagar o bloco do head
- 16/12/2026 13h20 · Grandes exploradores · Felicity Aston: novo perfil, slug felicity-aston, item 6b22b7561ad67f6d48b1353c, PT/EN/ES/FR, categoria Polos, fotos do acervo dela CC BY-SA 4.0, mini mapa v94 · espelho publicado ~13h17, claro e escuro OK; mini mapa abre na África (mesmo erro de Ellsworth, ver LEIA exploradores-novos-2026-12-16 entrada 14) · desfazer: isDraft true; rodapé v93
- 16/12/2026 13h24 · Destinos · Cenotes da Riviera Maya — Sistema Sac Actun (Quintana Roo, México): novo destino, slug sac-actun, item 6b22b8fe951d51699665c1e8, PT/EN/ES/FR, continente América do Norte (238e0940…), foto Gran Cenote, dronepicr CC BY 2.0 (asset 6b22ba07ee49c8e2d302656e), sem explorador ligado · espelho publicado ~13h24, claro e escuro OK, aparece em América do Norte no destinos-home · desfazer no LEIA destinos-mexico-2026-12-16
- 16/12/2026 13h36 · Grandes exploradores · Hermann Buhl (Nanga Parbat 3/7/1953, sozinho e sem oxigênio; Broad Peak 1957; morte no Chogolisa): novo perfil, slug hermann-buhl, item 6b22bc191a750cd2c2127725, PT/EN/ES/FR, categoria Montanhas, fotos: retrato USIS 1953 domínio público; face Rakhiot, Guilhem Vellut, CC BY-SA 2.0 · espelho publicado ~13h31, claro e escuro OK · Buhl pendente de entrar no mini mapa · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 15)
- 16/12/2026 13h38 · Destinos · Barrancas del Cobre — Sierra Tarahumara (Chihuahua, México): novo destino, slug barranca-del-cobre, item 6b22bd1aebceb70c26892986, PT/EN/ES/FR, continente América do Norte, foto Cañón del Cobre, Balaenicactus CC BY-SA 4.0 (asset 6b22bd1aebceb70c26892980), sem explorador ligado · espelho publicado ~13h38, claro e escuro OK · desfazer no LEIA destinos-mexico-2026-12-16
- 16/12/2026 13h51 · Grandes exploradores · Correções dos mapas dos perfis novos: rodapé do modelo de exploradores (página 6b0837c0a87db1ef502abea0) passou de mini-mapa-v94 para v98 (v95: legenda com nome por trecho, ficha "Lugar"/"Fossa oceânica", margem inicial, rotas de mais de meio mundo abrem no Plano — Vescovo, Nellie Bly, Lynne Cox —, centro [lon, lat] nos polares Aston/Ellsworth/Weddell/Johansen; v96: rótulos que mudam de lado e trecho único "A → B"; v97: + Hermann Buhl; v98: + Jerzy Kukuczka e rótulos de oeste para leste). Nellie Bly (item 6b2299fb98b8a080f4066eae, 4 línguas): frase do mapa vale nos dois modos ("No mapa plano, ...; no globo, ela é contínua."). Mapa da aventura: rota nova "Expedição Langsdorff" (id langsdorff, 1825–1829, traçado aproximado, link /explorers/barao-de-langsdorff) em v1/mapa-rotas.json, v1/rotas-indice.json e v1/i18n/dados-en|es|fr.json. Espelho publicado. Desfazer: rodapé de volta para v94 (ou a versão anterior desejada); Nellie Bly: trocar a frase de volta ("A linha sai pela borda direita, no Kansas, e volta pela esquerda." e equivalentes); rota: copiar os arquivos de backup-webflow/exploradores-novos-2026-12-16/rota-langsdorff-antes/ de volta (ou git revert do commit 97f6684d nesses arquivos).
- 16/12/2026 13h56 · Grandes exploradores · Jerzy Kukuczka (14 oito mil de 1979 a 1987, 10 vias novas, 4 no inverno; morte no Lhotse em 24/10/1989): novo perfil, slug jerzy-kukuczka, item 6b22c0f3cb31e247ef524af8, PT/EN/ES/FR, categoria Montanhas, fotos: Everest 1980, Andrzej Heinrich, domínio público (Polônia); memorial de Chukhung, Surendra Pai, CC BY-SA 3.0 · espelho publicado ~13h53, claro e escuro OK · Kukuczka pendente de entrar no mini mapa · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 16)
- 16/12/2026 14h15 · Grandes exploradores · Nirmal Purja (14 oito mil em 6 meses e 6 dias em 2019; K2 no inverno em 2021; morte no Broad Peak em 30/07/2026): novo perfil, slug nirmal-purja, item 6b22c499ba7e1d2755e749cb, PT/EN/ES/FR, categoria Montanhas, fotos: retrato em Katmandu 2019, Thaneswar (Gwrthanesh), CC BY-SA 4.0; K2 2006, Svy123, CC BY 3.0 · mini mapa v99 no rodapé do modelo de exploradores · espelho publicado ~14h11, claro e escuro OK · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 17)

---

## Anexo B — Perguntas pendentes (cópia de PERGUNTAS-PENDENTES.md)

### Perguntas pendentes para o Alberto

Este é o log de tudo o que ainda espera uma resposta do Alberto. Foi criado em 13/12/2026, às 13h40, a pedido dele: "nada vai poder ficar pendente nesse portal".

Como usar:
- Toda pergunta que ficar sem resposta entra aqui.
- Quando o Alberto pedir, as perguntas são feitas uma a uma.
- Respondida, a pergunta vai para "Respondidas", com a data e a decisão.

## Abertas

### Destinos
1. ~~Caribe~~: respondida, ver "Respondidas".
2. **Ártico:** criar uma aba "Ártico", ou deixar a Groenlândia e o resto onde estão? (13/12)
3. **México:** quais destinos do México e quando? (13/12)
4. **Próximo passo:** a série da América Central (7 países) acabou. Qual região ou país vem depois? (13/12)
5. **Antártida ou Antártica:** uniformizar a grafia no site todo? Qual das duas? (13/12)
6. ~~Foto da Ometepe~~: resolvida em 13/12, com foto diurna do Concepción inteiro (Ridiculopathy, CC0).
7. **Foto do Copán:** é um close da Escadaria Hieroglífica. Procurar uma vista ampla do sítio? (13/12)

8b. **Contagem dos destinos parada em 100:** é o limite do Webflow, de 100 itens por lista. A correção precisa de um passo no Designer: duplicar a lista `dst-list` dentro de `destinos-home`, na home, com a opção "Start at item 101". O Alberto faz esse passo, ou abre o Designer com o MCP Bridge para eu tentar? (13/12)
8c. **Link do menu:** "Territórios de Aventura" passa a se chamar "Destinos de Aventura"? (13/12)
8d. **Opção "América Central" no painel do CMS:** renomear para "América Central e Caribe"? É manual, no Designer; no site o nome já aparece certo. (13/12)

### Reportagens
8. **Reportagem dos continentes (/mundo-was/continentes):** pôr um destaque na página inicial? (13/12)
9. **Grandes reportagens:** criar uma página com a lista de todas elas? Hoje essa página não existe. (13/12)

### Monte sua jornada e IA
10. **Botão "Monte com a sua IA":** começar por ele? Ele abre o ChatGPT, o Claude, o Gemini ou o Grok com um pedido pronto, usando as páginas da WAS. (13/12)
11. **Servidor MCP da WAS:** fazer depois, como recurso avançado? (13/12)

### Tema claro
12. **Busca:** a faixa preta do título ficou estreita, com margens claras dos lados. Está bom assim? (13/12)
13. **Piscada escura:** no tema claro, a página pode aparecer escura por uma fração de segundo antes de clarear. Aceitável, ou vale investir para eliminar? (13/12)
14. **Abas e filtros selecionados:** agora ficam vermelhos cheios, como as abas do Radar. Está bom? (13/12)
15. **Mapa da aventura e Linha do tempo:** hoje ficam sempre escuros. Fazer uma versão clara deles depois? (13/12)

### Globo e Linha do tempo
16. **Rotas com dúvidas:** revisar a lista em `backup-webflow/rotas-mar-2026-12-12/DUVIDAS-PARA-REVISAR.md`. Os pontos são:
    - Rota Polar 2022: Arctic Bay e a quilometragem
    - Rasmussen: quilometragem
    - Frobisher em 1576
    - a regra das paradas biográficas
    - as viagens 2 e 3 de Cook
    - Scott, Humboldt e Beebe
    - Costa Rica 0-7
    - Cabrillo
    - os textos de Lewis & Clark
    - as categorias RM e RT

    (12/12)
17. **Aleixo Belov, 2025:** em 22/6/2025, o Fraternidade partiu de Murmansk ou chegou a Murmansk? (11/12)
18. **Aleixo Belov, 2014:** a tripulação do Fraternidade era mesmo de jovens? (11/12)
19. **Kotic ou Kotik:** o barco de apoio do Beto Pandiani e o do Igor Bely são o mesmo? As fontes escrevem Kotic. (11/12)
20. **Os ~20 fatos não pesquisados da Linha do tempo** (lista em `linha/verifica.txt`): conferir na web? (11/12)
21. **Tutorial da Linha do tempo:** acrescentar um passo sobre o botão que abre o mapa? (12/12)

### Radar e Ciência
22. **Radar:** os 4 itens novos ainda não foram criados. Agora eu consigo trazer as fotos do Wikimedia pelo processo automático. Posso criar os 4 itens com fotos? (12/12)
23. **Camada Ciência:** os 12 fatos novos estão sem foto. Posso procurar as fotos? (12/12)

### Configurações do site
24. **Brevo:** a chave já está no Cloudflare? Quem cola a chave é o Alberto. (pendente)
25. **Google Analytics:** qual é o ID do GA4? (pendente)
26. **Formulários do Webflow:** para qual e-mail vão as mensagens? (pendente)

28. **Tamanho do repositório:** o repositório tem 88 MB. Desses, cerca de 64 MB são 10 cópias de backup de `linha-do-tempo-detalhes.json`. Levar essas cópias para um repositório só de backups, sem apagar nada? Com isso o repositório fica abaixo de 50 MB, e o jsDelivr volta a aceitar arquivos novos. (13/12)

29. ~~Grupo de não exploradores~~: respondida.

30. ~~Lote A~~: respondida.
31. **Páginas duplas ou separadas?** Os casos são Piccard e Walsh, Catherwood e Stephens, Bougainville e Baret. (13/12)
32. **Conquistadores:** Pizarro e Cortés entram em Grandes exploradores? (13/12)
33. **Astronautas:** vão para "Aviação" ou para uma categoria nova, "Espaço"? (13/12)

34. **Contagens direto do CMS:** a proposta é que o Worker da Cloudflare consulte o CMS do Webflow com uma chave só de leitura. O próprio Alberto cola a chave no Cloudflare, como fez com a Brevo. Assim todos os totais saem do CMS e se atualizam sozinhos. A alternativa é duplicar a lista no Designer com "Start at item 101". Qual das duas? (13/12)

36. **Destinos novos fora das categorias de Guias de destino:** os 8 da América Central e os do Caribe. Fazer uma passada no CMS para ligá-los às categorias e corrigir os números, quando o Caribe terminar? (13/12)

37. ~~Descobertas novas~~: respondida.

38. ~~Perrengues novos~~: respondida.

39. **Neste dia:** [13/12 18h25: regra do Alberto = todo fato com imagem e texto contextualizado. Os 108 novos e 21 antigos sem foto saíram do ar (lista em backup-webflow/neste-dia-113-2026-12-13/PENDENTES-SEM-FOTO.md); hoje 759 fatos, 2 dias com 0 e 12 com 1. A FAZER: (a) achar fotos e completar textos desses 129; (b) nova busca de fatos para os ~315 dias com 2, já com foto e texto completo]  hoje são 780 fatos. Para ter pelo menos 3 por dia faltam 325. Há 113 candidatos prontos, que cobrem 88 dias (lista em `backup-webflow/neste-dia-cobertura-2026-12-13.md`). Incluir os 113 e pesquisar os ~237 dias restantes, mês a mês? (13/12) **RESPOSTA (14/12 14h40): sim.**

40. **30 Recordes e extremos novos** (lista em `backup-webflow/recordes-novos-2026-12-13.md`, com 7 reservas): criar todos? E criar a categoria nova "Mergulho e profundezas"? (13/12) **RESPOSTA (14/12 14h40): sim nas duas (30 recordes e categoria Mergulho e profundezas).**

41. **Linha do tempo, cerca de 56 fatos novos** (lista em `backup-webflow/linha-tempo-candidatos-2026-12-13.md`): incluir os grupos A a D já agora? O grupo E entra conforme os Perrengues e as Descobertas forem publicados. Isso exige uma nova versão dos dados e do globo. (13/12) **RESPOSTA (14/12 14h40): sim para A a D agora; E quando for possível (pendência).**

42. **Igor Bely:** nasceu num veleiro na Ilha da Reunião e é francês. No perfil novo, os países estão como Brasil (principal) e França. Está certo assim? (13/12) **RESPOSTA (14/12 14h40): Igor Bely é cidadão francês. Feito: países = França (fr) no perfil de explorador, 4 línguas.**
43. **Beto Pandiani, Rota Polar:** o perfil antigo dele na WAS diz que ele "cruzou" a Passagem Noroeste. As fontes indicam que a expedição parou em Arctic Bay, a menos de 400 km do fim da passagem. Ajustar o perfil antigo? (13/12) **RESPOSTA (14/12 14h40): sim, "navegou pela Passagem Noroeste até Arctic Bay". A fazer no perfil de aventureiro do Beto, junto com as escalas.**
44. **Afirmações que vêm só dos próprios exploradores:** "primeiro a cruzar o Pacífico Sul sem cabine", do site do Beto, e as milhagens do Igor, de entrevistas. Confirmar com eles? (13/12) **RESPOSTA (14/12 14h40): sim, entram na lista de perguntas aos aventureiros (feito).**

### Projetos futuros
27. **Modelos 3D interativos,** como o do HMS Erebus: quando começar, e em quais páginas? (12/12)

35. **Vídeos tutoriais do portal:** um vídeo geral de 2 a 3 minutos mais um vídeo de 60 a 90 segundos por seção, nas 4 línguas e com legendas. Claude faz o roteiro e grava as telas; Alberto monta no DaVinci. Entram numa página "Comece aqui". Quando começar? A ideia é depois que o visual se estabilizar. (13/12)

## Respondidas

- 13/12, 15h14 — Criar os 30 Perrengues e as 20 Descobertas por Acaso novas. Criar os perfis dos protagonistas que faltam, aos poucos, em lotes.
- 13/12, 14h28 — O site passa a abrir no tema claro. O escuro continua disponível no botão.
- 13/12, 14h28 — A nova seção se chama "Heróis Invisíveis". Cada perfil tem pesquisa em fontes fidedignas e separa o que é confirmado, o que não é confirmado e o que é especulação; a especulação importante entra, marcada como tal.
- 13/12, 14h28 — Começar os Grandes exploradores do lote A pela ordem de citações (Weddell, Roosevelt, Bonpland, Johansen…). Auditar todas as contagens do site por causa do limite de 100 itens do CMS.
- 13/12, 14h02 — Caribe: uma região só, "América Central e Caribe", que junta os destinos das duas no site.
- 13/12, 12h01 — Tema claro: aprovado, com backup antes.
- 13/12, 13h21 — Título da reportagem: "A guerra silenciosa que desenhou o mapa do mundo". Entra no menu com o selo "novo".
- 13/12, 11h51 — Canal do Panamá: passou para a América Central. Os restos dos 2 mergulhadores ficam no texto do Great Blue Hole.

## 16/12, 13h07 — nomes que surgiram hoje (Alberto decide depois se entram na fila de perfis)
- Alonso de Ojeda: chegou a Aruba e Curaçao em 1499; ligaria aos destinos Arikok e Christoffelpark.
- Matthew Webb: primeiro a atravessar o Canal da Mancha a nado (1875); ligaria a Gertrude Ederle e Lynne Cox.
- Diana Nyad: nado Cuba–Flórida (2013); ligaria a Lynne Cox.
- Fanny Bullock Workman: alpinista, rival de Annie Smith Peck na disputa de altitude de 1908–1909.
- Tom Campbell Black, Bror Blixen, Denys Finch Hatton: ligados a Beryl Markham.

## 16/12, 13h09 — para o Alberto fazer depois
- Curaçao: apagar no CMS do Webflow (coleção de destinos) o item duplicado "DUPLICADO - Christoffelpark (nao usar)", id 6b22a83fc7efee5d42a1f266, slug christoffelpark-ccf89. Está em rascunho e nunca foi publicado. O destino certo é /destinations/christoffelpark (item 6b22a81a1952c5078fce6695).
- (16/12 13h30) Nomes citados no destino Sac Actun, sem perfil: Alberto Nava, Alejandro Álvarez, Franco Attolini (acharam Naia no Hoyo Negro, 2007), Robert Schmittner e Guillermo de Anda (Gran Acuífero Maya). Alberto decide se viram perfis (Heróis Invisíveis?).

---

## Anexo C — Fila de trabalho (cópia de FILA-TRABALHO.md)

### Fila de trabalho do coordenador

O que ainda precisa de um assistente quando houver vaga. O limite é de 20 trabalhando ao mesmo tempo.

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
