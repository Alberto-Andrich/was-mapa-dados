# Dossiê de saída — WAS, 16/12/2026, 14h35 (Brasília)

Cobre tudo desde o último dossiê de retorno (manhã de 16/12) até a parada pedida pelo Alberto às 14h30.
Repositório: `Alberto-Andrich/was-mapa-dados` (clone em `/home/claude/was-mapa-dados`). Último commit visto: `28bbb659`.

---

## 1. Regras de trabalho (todas continuam valendo)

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
