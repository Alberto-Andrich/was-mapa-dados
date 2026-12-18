# Dossiê de retorno: WAS, 18/12/2026 (gerado às 05h46, Brasília)

Para a outra conta do Claude continuar o trabalho no portal da World Adventure Society (WAS).

Este dossiê cobre tudo desde a leitura do dossiê de entrada (16/12, 20h37) até 18/12, às 05h36. A essa hora, o Alberto pediu para parar e gerar este dossiê.

**Como ler**
- Seção 0: regras de ouro, todas valem.
- Seção 1: regras e decisões novas desta conta.
- Seções 2 a 7: o que foi feito, o que está em andamento, a fila, as perguntas, as receitas e os IDs.
- Anexo A: cópia integral das seções 0, 1 e 1A do dossiê de entrada. São as regras herdadas, que continuam valendo.
- Anexo B: registro do que entrou no site desde 16/12, 20h59 (cópia do `ENTRADAS-NO-SITE.md`).
- Anexo C: `PERGUNTAS-PENDENTES.md` atualizado.

Os arquivos de trabalho estão no repositório `Alberto-Andrich/was-mapa-dados`:
- este dossiê: `DOSSIE-RETORNO-2026-12-18.md`;
- os LEIA de cada mudança, em `backup-webflow/<pasta>/LEIA.md`;
- `ENTRADAS-NO-SITE.md`, `PERGUNTAS-PENDENTES.md` e `FILA-TRABALHO.md`.

Último commit desta conta: `bfd59e9` (18/12, 05h36).

---

## 0. Regras de ouro

Valem todas. O detalhe de cada uma está no Anexo A.

### Site
1. Mudar só no espelho: https://was-mirror.webflow.io (site `5c8fb586e1e6032286bcf1ef`).
   - "Site oficial é só no dia do lançamento e só mediante minha ordem."
2. Publicar só com `publish_site`, `customDomains: []` e `publishToWebflowSubdomain: true`.
   - Nunca usar `publish_collection_items`.
   - No máximo 1 publicação por minuto.

### Segurança dos dados
3. Nunca pedir nem guardar senhas ou tokens.
4. Nunca apagar itens do CMS nem assets.
   - Para desfazer: `isDraft: true` ou arquivar.
   - Fazer backup antes de mudar.
5. Nunca editar um `.js` já publicado e referenciado pelo site: criar versão nova, com número novo. O navegador guarda cópias antigas.
6. Toda mudança ganha:
   - uma entrada no LEIA da pasta, com como desfazer;
   - uma linha em `ENTRADAS-NO-SITE.md`, com hora de Brasília (UTC−3).
   - Atenção ao fuso: 02:00Z é 23h00 do dia anterior em Brasília. Esta conta errou isso duas vezes.

### Conteúdo
7. Tudo em PT, EN, ES e FR.
8. Fatos só de fontes confiáveis, com a fonte indicada.
   - Fato que depende de critério: apresentar todas as opções, explicadas, sem escolher uma em silêncio.
   - Perfis têm o bloco de certezas: Confirmado, Não confirmado e Especulação (ou "depende do critério").
9. Fotos só com licença livre (CC ou domínio público), com crédito.
   - Ler a licença pela API do Commons.
   - Olhar a foto antes de escrever o alt.
   - Pessoa viva sem retrato livre: usar lugar ou equipamento e dizer na legenda que não é a pessoa.
10. Sensibilidade:
   - morte por suicídio: omitir a causa;
   - fatos sensíveis: manter, com tom suave;
   - perguntar por fonte atual se a pessoa está viva.
11. Certificados da WAS (WAS-ED-…) nunca usam o número 13. Isso vale só para a numeração dos certificados, não para o texto.

### Visual
12. Um painel nunca tem a cor do anterior nem do próximo, na Home e em toda página em seções.
13. Seções fixas nunca coladas.
14. Testar sempre nos temas claro e escuro.
15. Mapas:
   - um mapa só por página, sempre o mini mapa interativo da WAS, nunca mapas desenhados por nós;
   - mapas históricos (documentos de época) são bem-vindos.
16. Só um agente de cada vez mexe no mini mapa ou no rodapé do modelo de Grandes exploradores.
   - Antes de gravar o rodapé, reler pela API e comparar com o backup.

### Tráfego
17. Nunca abrir muitas páginas do site para conferir: os 50 GB do Webflow já estouraram uma vez.
   - Conferir por amostragem.
   - Levantamentos, pela API.
   - Avisar o Alberto antes de qualquer coisa que exija abrir muitas páginas.

### Comunicação
18. Relatórios curtos, numerados, em português, com hora de Brasília.
   - Economia de tokens: fazer uma coisa de cada vez.

### Git
19. Adicionar só os próprios arquivos:
   - nunca `git add -A`;
   - nunca `__pycache__` nem `tmp-corpos/`.
   - Antes do push: `git fetch -q --depth=50 origin main && git rebase -q --autostash origin/main && git -c push.negotiate=true push -q origin HEAD:main`.
   - Publicar o espelho ANTES de commitar a linha do ENTRADAS.
20. Depois de push de arquivo do Worker, esperar o deploy, uns 3 minutos, antes de usar o arquivo no site.

### Formulários
21. Envio real de formulário só com permissão.

### Perfis
22. Casais ficam num perfil só. Duplas viram 2 perfis separados, ligados entre si, com uma seção conjunta.

### Fila
23. Fila de perfis e páginas: um após o outro, sem parar.
   - Item com problema vai para o fim da fila e só no fim se pergunta ao Alberto.

### Modo de trabalho
24. Modo atual (Alberto, 17/12, 22h32): "fazer tudo o que você tem para fazer em sequência, sem me perguntar nada".
   - Se algo impedir de prosseguir: parar aquele item, criar um log, jogar para o fim da fila e marcar para perguntar quando ele puder.
   - As perguntas ficam em tela no fim da tarefa inteira, ou quando ele disser que pode responder.

### Dossiê
25. O dossiê de retorno só é gerado com autorização do Alberto. Hoje, 18/12, às 05h34, ele autorizou.

---

## 1. Regras e decisões novas desta conta (16/12, 20h37 a 18/12, 05h36)

Mais recente primeiro.

### 18/12, 05h40: respostas do Alberto
- A grafia é **Vicente Albanez** (com Z). O que pode ser publicado sobre ele continua pendente.
- O Radar fica só no menu Serviços. Isso já está feito: o menu 3.27 tirou o Radar de Conteúdo > Séries.
- Continuam pendentes:
  - quais das 10 ideias de serviço entram na fila;
  - onde fica a página do recorde do megaflash.

### 18/12, 05h34
- Parar e gerar este dossiê.
- As 3 expedições dos Recordes passam como "em andamento" (ver 3).

### 17/12, 22h32: modo sem perguntas
- Ver a regra de ouro 24.

### 17/12, 22h01: menu Serviços
- Novo menu "Serviços", depois de "Gente".
- Por enquanto tem Radar WAS e Alerta WAS.
- Feito no menu 3.27, em 4 línguas. Depois, outra sessão fez o menu 3.28 (ver 2.9).

### 17/12, 22h03 e 22h05: ideias de serviço
- O Alberto pediu ideias de serviços para a comunidade da aventura. Foram enviadas 10:
  1. janela de clima e condições;
  2. permissões e burocracia por destino;
  3. saúde do viajante (vacinas, altitude, seguro);
  4. plano de viagem "se eu não voltar" (contato de emergência);
  5. diretório de resgate e emergência por país;
  6. checklists de equipamento;
  7. calculadoras (aclimatação, água, calorias);
  8. parceiros verificados (guias, operadoras);
  9. mural de expedições e companheiros;
  10. diário e rastreamento ao vivo.
- A recomendação foi começar por 2 e 3, depois 4 e 10.
- **Ele ainda não escolheu**: pergunta aberta.

### 17/12, 21h45: Home, seção "Alerta WAS"
- 6 cards, cada um com o minimapa do país, a bandeira e 3 barrinhas de gravidade (nível mínimo, médio e máximo, como no Radar).
- Fica antes da Linha do tempo, no lugar da faixa curta do Radar.
- Feito.

### 17/12, 21h02 a 21h23: Alerta WAS
- Atualização automática a cada 3 horas, pelo cron do GitHub Actions `41 */3 * * *` (UTC), ou seja, por volta de 0h41, 3h41 … 21h41 de Brasília.
- Fontes:
  - GDACS;
  - USGS;
  - NOAA;
  - Smithsonian (vulcões);
  - OMS (surtos);
  - avisos de viagem dos EUA e do Reino Unido.
- Os textos de conflito são automáticos ("Texto automático, a partir da fonte oficial"). A revisão da WAS nos conflitos (`conflitos.json`) ainda falta.

### 17/12, 18h24
- No tema claro, as abas não selecionadas ficam todas da mesma cor. Feito no tema 1.1.29.

### 17/12, 17h45: decisões do Alerta WAS
- Faixa na Home (depois virou a seção de 6 cards) e página própria `/alerta-was`.
- Fontes oficiais, com revisão da WAS nos conflitos.
- ⚠ também nos cards (mapa, listas, busca), além da caixa dentro da página do destino.

### 17/12, 17h39: ordem da fila
1. Páginas próprias dos recordes.
2. Alerta WAS.
3. Duplas.
4. As 43 sugestões.
5. Técnicos.
- As filas grandes de destinos por país e território vão para este dossiê (ver 4).

### 17/12, 14h27
- Cancelada a tarefa agendada diária de conferência da busca. A atualização a cada 3 horas e a cada registro já basta.

### 17/12, 14h27
- Buscar na web a cada 3 horas, mais ou menos, sem tarefa agendada.

### 17/12, 13h44
- O Alerta WAS inclui epidemias, doenças e tudo o que peça conferir duas vezes antes de embarcar.

### 17/12, 13h44 a 13h57: destinos (filas aprovadas, ver 4)
- Oceania: pelo menos 1 destino por país e por território.
- África, Europa e Ásia: pelo menos 1 por país.
- Territórios que não são países: TODOS aprovados.
- Territórios disputados:
  - nota neutra com todas as posições;
  - caixa de alerta.

### 17/12, 12h20: pauta de grande reportagem
- Tema: pessoas com deficiência física e intelectual e neurodivergentes (autismo, síndrome de Down e outras) e o que a aventura pode mudar na qualidade de vida delas.
- Terá uma seção sobre Vicente Albanez e outras pessoas que dedicam a vida a elas.
- Dados públicos, com fonte, e infográficos, em 4 línguas.
- Antes de escrever sobre ele, confirmar o que pode ser publicado.
- Existe `ferramentas/vicente/pesquisa.md` (pesquisa feita por outra sessão; ler antes).

### 17/12, 12h13
- O dossiê só sai com autorização. O prazo era sexta ou sábado.

### 17/12, 12h10
- Prazo flexível (sexta ou sábado) e atenção a SEO: título e descrição SEO em toda página nova.

### 17/12, 12h03: Recordes B
- Cada recorde tem página própria (destino, perfil ou expedição), com links nos cards.

### 17/12, 11h28: duplas
- Os 4 pares viram 2 perfis cada, separados e ligados entre si:
  - Tharp e Heezen (feito);
  - Piccard e Jones;
  - Mallory e Irvine;
  - Herzog e Lachenal.
- Também separar as duplas que já existem:
  - Hillary e Tenzing;
  - Lewis e Clark;
  - Harper e Stuck;
  - e outras.
- Os casais da WAS ficam juntos: Rudnick e Weiss, Falanghe e Zanardi, Espanha e Galvão.

### 16/12, 23h17
- Ferramenta para reenquadrar fotos numa página escondida. Feita: `/reenquadrar` (ver 2.8).

### 16/12, 20h37
- Registrar tudo e, no fim, gerar o dossiê de retorno.
- O log em Claude Docs foi usado até 17/12, 11h. Depois, o registro ficou nos LEIA e no ENTRADAS do repositório.

---

## 2. O que foi feito (tudo publicado só no espelho)

### 2.1 Perfis novos de Grandes exploradores
- Coleção `6b0837c0a87db1ef502abe95`.
- Todos em 4 línguas, com mapa da WAS (mini mapa), fotos livres, bloco de certezas e botões.

| Perfil | Slug | Item | Mini mapa |
|---|---|---|---|
| Aleksander Doba (completado) | aleksander-doba | 6b22ca84f08bcd1e63… (ver ENTRADAS) | v100 |
| Salomon August Andrée | salomon-august-andree | ver ENTRADAS | v101 |
| Michael Collins | michael-collins | ver ENTRADAS | v102 |
| Alexei Leonov | alexei-leonov | ver ENTRADAS | v103 |
| Nikolai Przhevalsky | nikolai-przhevalsky | 6b2374cbbb769bb8c5e573b6 | v104 |
| Sven Hedin | sven-hedin | 6b237e1283c74ce79e669251 | v105 |
| Freya Stark | freya-stark | 6b23e9aff93e22a6fab95257 | v106 |
| Marie Tharp e Bruce Heezen (1º par de dupla) | marie-tharp, bruce-heezen | ver ENTRADAS | v107 |
| Maya Gabeira | maya-gabeira | 6b245648f63ffb2a8064cbdb | v108 |
| Kristin Harila e Tenjen Lama Sherpa (dupla) | kristin-harila, tenjen-lama-sherpa | 6b245b9a6c3ce233b91d64c1, 6b245b9d6c3ce233b91d665f | v109 |
| Alan Eustace | alan-eustace | 6b24783ab5f136a55a74d72e | v110 |
| Ahmed Gabr | ahmed-gabr | 6b248efc93540ecaa9bfff4a | v111 |
| Alexey Molchanov | alexey-molchanov | 6b24995b0967e809903f904e | v111 |
| François Gabart | francois-gabart | 6b24e7c2f8fa41e95c5ea862 | v112 |
| Oleg Kononenko | oleg-kononenko | 6b24ea7bbe966d7d680985c5 | v112 |

- **Mini mapa em uso no rodapé do modelo de Grandes exploradores** (página `6b0837c0a87db1ef502abea0`): **v112**.
  - Backup do rodapé: `backup-webflow/gabart-kononenko-v112-2026-12-18/`.
  - Próxima versão: v113.
- **Doba, Andrée, Collins e Leonov**: falta conferir o mapa interativo num aparelho com WebGL. O navegador na nuvem não tem WebGL.

### 2.2 Destinos novos (Recordes B)
- Coleção `6b0837c81c01a8c7356ac72e`.
- 12 destinos, todos em 4 línguas, com SEO e links.
- Detalhes e fontes: `backup-webflow/recordes-paginas-2026-12-17/LEIA.md`.

| Destino | Slug | Item |
|---|---|---|
| Lut | lut-desert | 6b23fe03357557fe5610ad1b |
| Vale da Morte | death-valley | 6b24002b4a5634251a69374d |
| Sohra (Cherrapunji) | cherrapunji | 6b240244a2aa634b9f5fa3db |
| Lago Baikal (com alerta) | lake-baikal | 6b2411322bb1210623432b9b |
| Geleira Denman | denman-glacier | 6b2413a800ba87469988434c |
| Chimborazo | chimborazo | 6b2415df01d2a8f29e33651a |
| Salar de Uyuni | salar-de-uyuni | 6b2449bf36886cce854c82de |
| Atacama | atacama-desert | 6b244c959cd647597ce1ab2a |
| La Rinconada (com alerta) | la-rinconada | 6b244e9375a6aa1ed74956da |
| Mar Morto (com alerta) | dead-sea | 6b24504e75a6aa1ed74a1627 |
| Ilha de Marajó | marajo-island | 6b245236c639fe16007245c6 |
| Poço Superprofundo de Kola (com alerta) | kola-superdeep-borehole | 6b24541c9f88219af365e28a |

- Modelo de Expedições históricas (página `6b1914422cd4eee437582df8`): o título e a descrição SEO foram ligados aos campos.

### 2.3 Página de Recordes: links dos cards (18/12, 05h32)
- Arquivo: `v1/recordes/recordes-dados.json`, campo `l` (lista de `{u, n[4 línguas]}`).
- 20 cards ganharam link: 12 destinos e 8 perfis.
  - Gabeira;
  - Harila e Tenjen;
  - Eustace;
  - Vescovo;
  - Gabr;
  - Molchanov;
  - Gabart;
  - Kononenko.
- Os dados ficam no Worker, sem publicar o Webflow.
- Conferido o card do Gabart.
- Desfazer: `backup-webflow/recordes-links-2026-12-18/recordes-dados-antes.json`.
- **Sem página ainda**: megaflash, apollo-10, artemis-ii e sodebo.
- Âncoras dos cards: `/records#rec-<id>`.

### 2.4 Alerta WAS (prioridade do Alberto)
- Página `/alerta-was`:
  - página `6b247dc9699b26eac907a3bb`;
  - duplicada da página de Recordes;
  - 4 línguas.
- **Rodapé da página: `alerta-was-1.0.9.js`**.
  - A 1.0.9 troca o título, a abertura e a nota herdados dos Recordes e tenta de novo por até 10 s, porque o botão Compartilhar é criado depois pelo `livros-1.3.0.js`.
- **Script registrado `alertawas7` (AlertaWAS7, 1.0.7) em 7 páginas**: Destinos Template, Home, Guias, Temas, Territórios, Busca e Recordes. Ele faz:
  - o ⚠ nos links de destinos de países com aviso;
  - a caixa de alerta no topo das páginas desses destinos;
  - a seção da Home com 6 cards.
  - `alertawas5` e `alertawas6` estão registrados, mas sem uso. A 1.0.6 quebrava o layout: não usar a classe `was-tema-solto`, que é do botão do tema.
- **Minimapas claros no tema claro.** O passe automático do tema 1.1.29 pintava os SVG claros de escuro (`data-tcf`, regra com 2 IDs). A correção usa regras com 3 IDs: `html[data-tema="claro"]:not(#aw_a):not(#aw_b):not(#aw_c)`.
- **Dados**:
  - ficam em `v1/alerta/`: `alertas.json`, `mapas/<iso>.svg`, `bandeiras/<iso>.png`, `paises-geo.json` e `destinos-paises.json`;
  - geradores em `ferramentas/alerta/`;
  - workflow `.github/workflows/alerta-was.yml`, a cada 3 horas.
- **LEIA**: `backup-webflow/alerta-was-2026-12-17/LEIA.md`, itens 1 a 7.
- **Falta**:
  - os textos de conflito revisados pela WAS (`conflitos.json`);
  - atualizar `destinos-paises.json` quando entrarem destinos novos;
  - opcional: tirar do rodapé da Home a linha antiga da 1.0.1.

### 2.5 Menu do topo: Serviços (17/12, 22h15)
- Novo painel "Serviços" depois de "Gente", com Radar WAS e Alerta WAS, em 4 línguas, com 2 cards de foto.
- O Radar saiu de Conteúdo > Séries.
- O CSS e o script do menu saíram do rodapé do site para um arquivo do Worker (`v1/menu/menu-3.27.js`). O rodapé do site caiu de 49,3 mil para 2,4 mil caracteres (o limite é 50 mil).
- Backups: `backup-webflow/menu-servicos-2026-12-17/`.
- **Depois, outra sessão fez o `menu-3.28.js`** ("Acervo › Jornais e revistas"; ver 2.9). Conferir qual versão está no rodapé do site antes de mexer no menu e partir da mais nova.

### 2.6 Tema
- Tema 1.1.29: no claro, as abas não selecionadas do Radar da Home e dos Destinos da capa ficam todas com a mesma cor, sem sublinhado.
- O tema 1.1.29 tem um passe automático que escurece preenchimentos claros de SVG no tema claro (`data-tcf`). Quem fizer SVG claro precisa de regra mais forte, como no Alerta.

### 2.7 Home e páginas
- Radar com a cor do ciclo no tema claro: rodízio das capas 2.2.2.
- Auroras: foto da abertura enquadrada por baixo (rodízio 2.2.3 e head da página das Auroras).
- Destinos de Aventura: as abas de região rolam só na horizontal no celular (destinos-atlas 1.0.1).
- Quadro "Ajude a melhorar este conteúdo": "correção" virou "colaboração" (melhorar 1.0.4).
- Marie Tharp: a seção da dupla ganhou foto própria (CC0).

### 2.8 Ferramenta /reenquadrar (16/12, 23h57; 1.0.1 em 17/12, 02h06)
- Página escondida, com noindex e fora do menu:
  - página `6b234f508fadc3c8b11db4d3`;
  - formulário `6b234f7f3e9fef888c324d7f`.
- Abre qualquer página do site num quadro e permite ajustar o zoom e a posição de uma foto no quadro real. O pedido vai para o formulário.
- O primeiro pedido de verdade fica com o Alberto. Depois, ler pela API.
- Falta o aplicador automático dos pedidos.
- LEIA: `backup-webflow/reenquadrar-2026-12-16/` e `v1/reenquadrar/LEIA.md`.

### 2.9 Feito por OUTRA sessão em paralelo (não por esta conta; aparece no ENTRADAS e no git)
- 17/12, 23h10 a 23h16:
  - página "Jornais e revistas", `/conteudo/jornais-e-revistas`, página `6b24966343e5a0682f03e1c2`;
  - script registrado `wasacervojornais` 1.0.1;
  - dados `v1/acervo/jornais.json`;
  - menu 3.28.
- Commits "Hemeroteca: lote 01 EUA (Chronicling America)", pasta `hemeroteca/`.
- Commits automáticos "Fotos capas", "Recortes avulsos", "Fotos leves" e "Busca: índice".
- `ferramentas/vicente/pesquisa.md`.
- Conferir com o Alberto se a outra sessão ainda está ativa antes de mexer no menu ou no rodapé do site.

---

## 3. EM ANDAMENTO (parado às 05h36): páginas das 3 expedições dos Recordes

Vão na coleção **Expedições históricas** (`6b1914422cd4eee437582df2`, slug da coleção `historic-expeditions`).
- Modelo (template) da página: `6b1914422cd4eee437582df8`.
- Lista: `/mundo-was/expedicoes-historicas`.

**Campos**
- `name`, `slug`, `resumo`, `titulo-seo`, `descricao-seo` e `foto-principal`;
- `kicker-do-card` (ex.: "Lua · 1969");
- `corpo` (embed HTML no padrão dw-*);
- `publicado-em`, `atualizado-em`;
- `exploradores` (multirreferência à coleção de Grandes exploradores).

**Modelo a seguir: o item `apollo-11`** (`6b197df5e750cba52502c8bd`). A estrutura dele:
- kicker "Expedições históricas · <tema> · <ano>";
- lead;
- foto e ficha (rótulos livres: Lançada por, Datas, Tripulação, Naves…);
- navegação;
- seções;
- mapa;
- "Em números", "Quem estava lá", "Linha do tempo";
- Legado, com "Por que ela é uma grande expedição para a WAS" e os botões, sendo o último "Veja todas as expedições históricas";
- créditos;
- JSON-LD `Event`.

**Já pronto no repositório**
- `ferramentas/expedicoes/gerar_exped.py` (gerador no padrão acima, mais o bloco de certezas) e `build_exped.py`.
  - Os dados vão em `ferramentas/expedicoes/dados/<nome>.py`, com a variável `P`. Os campos estão descritos no próprio gerador: slug, nome_l, nome_curto, tag, kicker, lead, foto, foto2, fatos [(rótulo, valor)], secoes [{id, nav, h2, ps, foto?}], certezas, mapa {h2, txt, alt, cap, spec}, stats, quem {intro, cards [(nome, url|None, texto)]}, tl, legado, porque, botoes, fontes, creditos [{txt, arquivo}], headline, seo_t, seo_d, resumo, ini, fim, lugar, sameAs, imgs {main, sec}, publicado_em.
  - Rodar: `python3 ferramentas/expedicoes/build_exped.py <nome>`. Ele grava os mapas em `v1/expedicoes/mapas/` e os fieldData em `backup-webflow/expedicoes-2026-12-18/`.
  - **O gerador ainda não foi testado**: criar `ferramentas/expedicoes/dados/__init__.py` vazio e conferir a saída.
- **Fotos já recortadas** (`v1/leves-h/<chave>-1600.webp`). Todas foram olhadas, menos as 4 da Apollo 10 e da Artemis II, que precisam ser vistas antes do alt.

| Chave | Arquivo no Commons | Autor e licença |
|---|---|---|
| apollo10-csm | The Apollo 10 Command and Service Modules are photographed from the Lunar Module after CSMLM separation in lunar orbit.jpg | NASA, 22/05/1969, domínio público |
| apollo10-tripulacao | Apollo 10 crew.jpg | San Diego Air & Space Museum (NASA), 13/05/1969, domínio público |
| artemis2-tripulacao | Artemis 2 Crew Portrait.jpg | Josh Valcarcel/NASA, 29/03/2023, domínio público |
| artemis2-earthset | Earthset (art002e009288).jpg | NASA, 06/04/2026, domínio público |
| sodebo-lado | Sodebo Ultim 3 vu de côté.jpg | SuperMoiMoiMoi, 22/08/2019, CC BY-SA 4.0 |
| sodebo-lorient | Voilier Ultime Sodebo 3 à Lorient en juin 2021 DSC 0225.jpg | Pline, 24/06/2021, CC BY-SA 4.0 |

### Fatos já conferidos

**Apollo 10** (slug `apollo-10`)
- Fonte do recorde: Guinness, "fastest speed by a human".
- 39.897 km/h, em 26/05/1969, na reentrada na volta da Lua. É o recorde de velocidade humana.
- Tripulação: Thomas Stafford (comandante), John Young (piloto do módulo de comando "Charlie Brown") e Eugene Cernan (piloto do módulo lunar "Snoopy").
- Lançada em 18/05/1969; pousou no Pacífico em 26/05/1969.
- Ensaio geral do pouso: o Snoopy desceu a cerca de 15,6 km da superfície da Lua.
- Do recorde e do ensaio, conferir em fonte: a altitude mínima, as datas e o destino do Snoopy. Este último é uma questão de critério: o asteroide 2018 AP4 pode ser o estágio de subida do Snoopy, mas isso não está confirmado.
- Young voltou à Lua na Apollo 16 e Cernan na Apollo 17. Stafford morreu em março de 2024 (conferir).
- Perfis ligados possíveis: nenhum dos três tem perfil. Botões: Michael Collins e Alexei Leonov.

**Artemis II** (slug `artemis-ii`)
- Fontes: NASA, nos comunicados de 06/04 e 10/04/2026, e "Artemis II mission milestones".
- Lançamento em 01/04/2026, às 18h35 EDT, da plataforma 39B do Kennedy Space Center, no foguete SLS, com a cápsula Orion.
- Tripulação:
  - Reid Wiseman (comandante);
  - Victor Glover (piloto);
  - Christina Koch;
  - Jeremy Hansen (CSA, Canadá).
- Em 06/04/2026, superou às 13h56 EDT o recorde da Apollo 13 (400.171 km, 1970) e chegou a **406.771 km** da Terra.
  - Passou a uns 6.550 km da superfície da Lua.
  - Mais de 7.000 fotos e um eclipse solar visto da Orion.
- Pouso no Pacífico, perto de San Diego, em 10/04/2026, às 17h07 PDT.
- Total: 694.481 milhas (cerca de 1,12 milhão de km).
- A reentrada, a uns 38.367 km/h, não bateu o recorde da Apollo 10.
- Conferir em fonte: Koch como primeira mulher e Glover como primeira pessoa negra numa viagem à Lua, e Hansen como o primeiro não americano.

**Sodebo Ultim 3 e o Troféu Jules Verne** (slug `sodebo`)
- Fontes: Yachting World, Sail-World/Yachts & Yachting e Le Figaro Nautisme (26/01/2026).
- Largada de Ouessant em 15/12/2025, às 21h01 (hora francesa). Chegada em 25/01/2026, às 07h46, na linha Ouessant–cabo Lizard (farol de Créac'h).
- **40 d 10 h 45 min 50 s**, sujeito à homologação do WSSRC.
- 12 h 44 min mais rápido que o IDEC Sport, de Francis Joyon (2017).
- 28.315 milhas a 27,17 nós de média.
- Tripulação:
  - Thomas Coville (skipper);
  - Benjamin Schwartz;
  - Frédéric Denis;
  - Pierre Leboucher;
  - Léonard Legrand;
  - Guillaume Pirouelle;
  - Nicolas Troussel.
- Tempos de passagem:
  - Equador: 4 d 4 h;
  - Boa Esperança: menos de 11 d (10 d 23 h 55 min 52 s);
  - Leeuwin: 17 d 1 h, a 32,1 nós de média;
  - Pacífico: 7 d 12 h 12 min, 3 h melhor que Gabart (sujeito à homologação);
  - Equador na volta: 20 h 49 min à frente do IDEC.
- A tempestade Ingrid e um dano na caixa do leme de boreste.
- O barco foi lançado em 2019. Houve 3 tentativas anteriores da equipe em 6 anos, interrompidas por avarias (as duas últimas em dez./2024 e jan./2025).
- Ligar ao perfil `francois-gabart`.

**Depois das 3 expedições**
- Pôr os links nos cards de `recordes-dados.json` (`/historic-expeditions/<slug>`).
- Registrar no LEIA e no ENTRADAS.

---

## 4. Fila (ordem combinada em 17/12, 17h39, com o andamento)

**1. Páginas próprias dos recordes**
- Destinos: feito.
- Perfis: feito.
- Passada de links: feita (20 cards).
- Falta:
  - as 3 expedições (seção 3);
  - o megaflash (pergunta aberta: onde fica a página).

**2. Alerta WAS**
- Feito, menos os itens de 2.4: `conflitos.json` e `destinos-paises.json`.

**3. Duplas**
- Piccard e Jones;
- Mallory e Irvine;
- Herzog e Lachenal;
- depois, separar Hillary e Tenzing, Lewis e Clark, Harper e Stuck e outras.
- Os casais ficam juntos.

**4. As 43 sugestões aprovadas**
- A lista de 28 do Alberto está em `backup-webflow/exploradores-novos-2026-12-16/lista-28-do-alberto.txt`.
- O resto está nas notas de 16/12 (ver o Anexo A e `PERGUNTAS-PENDENTES.md`).

**5. Itens técnicos**
- Annie Peck: os rótulos de Orizaba e Popocatépetl estão muito próximos.
- Perfis antigos de um trecho só (ex.: Ellsworth): título repetido na legenda e tipo "Cidade".
- Modo Plano: o círculo de destaque fica 5 s no meio do mapa.
- Rota de Langsdorff sem paradas e sem item na Linha do tempo.
- Ficha do mini mapa de Purja: mostra "3 de 11" para 15 pontos.
- Sac Actun: o rótulo "Tulum (sítio maia)" só existe em PT.
- O corpo PT de Annie Peck, Beryl Markham e Hermann Buhl usa a foto do Worker em vez do CDN (funciona).
- Kukuczka: `img` com `src` vazio no modelo (ícone do cabeçalho?); conferir outros perfis.
- Home: a seção Grandes exploradores às vezes não aparece quando o carregamento falha (gehomerodizio5).
- Gerador do Caribe: o `e09.py` foi sobrescrito num conflito entre agentes (é o Curaçao, onde houve o duplicado).
- Conferir no CMS se os itens de Gabr têm a foto do CDN no corpo PT. Os JSONs foram regerados e trazem o CDN.

**6. Filas grandes de destinos (todas aprovadas pelo Alberto em 17/12)**
- México: mais destinos (já há Sac Actun e Barrancas del Cobre).
- Caribe: ilhas pequenas sem página (São Bartolomeu, Saba, Santo Eustáquio, Sint Maarten e outras).
- América do Sul: Colômbia, Paraguai, Uruguai, Guiana, Suriname, Guiana Francesa, Malvinas e Geórgia do Sul.
- África: pelo menos 1 por país. Há 14 destinos em 8 países, mais Reunião; faltam 46 países (lista em `PERGUNTAS-PENDENTES.md`).
- Europa: 1 por país (35 países e territórios).
  - Os transcontinentais (Turquia, Chipre, Geórgia, Armênia e Azerbaijão) entram nos dois continentes, com nota.
- Ásia: 1 por país. Faltam 31 países, mais Hong Kong, Macau e Taiwan.
- Oceania: há 15 destinos.
  - Faltam 11 países: Papua-Nova Guiné, Fiji, Salomão, Samoa, Tonga, Kiribati, Tuvalu, Nauru, Micronésia, Marshall e Palau.
  - Faltam os territórios: Guam, Marianas do Norte, Samoa Americana, Cook, Niue, Tokelau, Pitcairn, Wallis e Futuna, Norfolk e Rapa Nui.
  - 1 por país e por território, menos onde não houver destino bom.
- Territórios que não são países (todos aprovados):
  - Bermudas;
  - Saint-Pierre e Miquelon;
  - Ascensão e Tristão da Cunha;
  - Sandwich do Sul;
  - Bouvet;
  - Zanzibar;
  - Socotra (com alerta);
  - Rodrigues;
  - Chagos;
  - Christmas e Cocos;
  - Kerguelen e Crozet;
  - Heard e McDonald;
  - Clipperton;
  - Juan Fernández;
  - Midway e ilhas remotas dos EUA;
  - Monte Athos;
  - Tibete;
  - Akrotiri e Dhekelia.
- Territórios disputados (nota neutra e alerta):
  - Kosovo;
  - Palestina;
  - Somalilândia;
  - Abecásia;
  - Ossétia do Sul;
  - Transnístria;
  - Norte de Chipre;
  - Caxemira.
- A cada destino novo de país com aviso, atualizar `v1/alerta/destinos-paises.json`.

**7. Pauta**
- A grande reportagem sobre aventura e deficiência (ver 1, 17/12 12h20).

**8. Destinos e perfis pedidos antes (seguem na fila)**
- Ver `FILA-TRABALHO.md` e o Anexo A:
  - companheiros de Scott (Bowers, Oates e Edgar Evans);
  - os quatro companheiros de Amundsen;
  - Lindbergh e Colombo: conferir se a publicação saiu.

---

## 5. Perguntas para o Alberto (abertas)

1. Quais das 10 ideias de serviço entram na fila (lista em 1, 17/12 22h03).
2. Vicente Albanez: o que pode ser publicado. A grafia já está confirmada.
3. Megaflash, o raio mais longo (829 km, EUA, 2017): onde fica a página própria? Opções:
   - (a) um destino, como "Grandes Planícies dos EUA";
   - (b) uma página fixa nova em Mundo WAS sobre raios e tempestades;
   - ou outra que ele preferir.
4. Para ele fazer no Designer (a API não deixa):
   - apagar o Curaçao duplicado (`6b22a83fc7efee5d42a1f266`, slug christoffelpark-ccf89, rascunho nunca publicado);
   - acertar a contagem de destinos, parada em 100;
   - ligar a imagem Open Graph ao campo Foto principal nos modelos de Expedições históricas, Descobertas por Acaso, Perrengues da Aventura, Radar WAS e Filmes;
   - na página `/alerta-was`, o H1 e os 2 parágrafos estáticos ainda são os dos Recordes, nas 4 línguas. Hoje a 1.0.9 troca tudo no navegador, mas o certo é trocar no Designer, por causa do SEO e de quem abre sem JavaScript.
5. Nomes novos para perfis:
   - Alonso de Ojeda;
   - Matthew Webb;
   - Diana Nyad;
   - Fanny Bullock Workman;
   - Tom Campbell Black;
   - Bror Blixen;
   - Denys Finch Hatton;
   - Alberto Nava, Alejandro Álvarez, Franco Attolini, Robert Schmittner e Guillermo de Anda (talvez em Heróis Invisíveis).
6. Ajuste visual das fotos dos cards: campos "Posição da foto" e "Zoom da foto" (a coleção usa 18 de 30 campos). A ferramenta /reenquadrar já existe.
7. Beto Pandiani: retrato só com foto e autorização escrita dele.
8. Todas as perguntas antigas do Anexo C.

---

## 6. Receitas e IDs técnicos

### 6.1 Acesso
- Webflow MCP:
  - session `ses_3NZqIDUTfdaZr95ack8xcT3GdJf`;
  - agent_id `opus-5.5|claude-app|wasb1` (a outra conta deve usar o próprio agent_id e `start`).
- Locales do CMS:
  - PT `64deae2f4b5dc28b318084c2`;
  - EN `6b084c5316d65d07bf2c66dc`;
  - ES `6b084c5316d65d07bf2c66dd`;
  - FR `6b0db0cbbd280a2da6c9d11f`.
- Coleções:
  - Grandes exploradores `6b0837c0a87db1ef502abe95`;
  - Destinos `6b0837c81c01a8c7356ac72e`;
  - Expedições históricas `6b1914422cd4eee437582df2`.
- Categorias de explorador:
  - "Oceanos e navegação" `5f2c7f2625795075578ccbd4266cf7f0`;
  - "Espaço e estratosfera" `87ab386067afcfb9cac2962fb857429e`.
- Páginas:
  - modelo de Grandes exploradores `6b0837c0a87db1ef502abea0`;
  - Home `64deae254b5dc28b31804160`;
  - Recordes `6b0a440eada01b2355e7d117`;
  - modelo de Destinos `6b0837c91c01a8c7356ac753`;
  - Guias `6b1a6137ad18f187d149ac16`;
  - modelo de Temas `64deae254b5dc28b31804248`;
  - modelo de Territórios `64deae254b5dc28b3180422e`;
  - Buscar `64deae254b5dc28b318042c8`;
  - Alerta WAS `6b247dc9699b26eac907a3bb`;
  - modelo de Expedições históricas `6b1914422cd4eee437582df8`.
- A rede do shell só alcança o GitHub. Commons e páginas: pelo navegador na nuvem (API do Commons, compacta) ou pelo WebFetch.
  - O Commons dá erro 429 se abrir muitas imagens seguidas.
  - Para ver a foto: depois do recorte, converter o webp de `v1/leves-h` para jpg e abrir com Read.
- Não navegar o navegador até arquivos .js grandes: o snapshot fica enorme.

### 6.2 Perfil novo (receita testada nos 4 de hoje)
1. Criar o gerador `ferramentas/exploradores/perfis/<x>.py`, copiando `gabr.py` ou `kononenko.py`.
   - `foto=1` na seção mostra a foto2; `stats=1` mostra o bloco de números.
   - Nos créditos, `arquivo='File.jpg'` gera o link "Ver no Commons".
2. Pôr as linhas em `ferramentas/fotos-leves/commons-recortes.txt` (`Arquivo.jpg | 0,0,1,1 | chave`) e dar push. O workflow gera `v1/leves-h/<chave>-1600.webp` (e o -960).
3. Olhar as fotos e só então escrever o alt.
4. `python3 ferramentas/exploradores/build.py <x>` grava os mapas e `backup-webflow/exploradores-2026-12-13/<slug>-<lang>.json`.
   - Conferir o mapa: `rsvg-convert -w 900 <svg> -o x.png` e abrir. Ajustar o lado do rótulo (`'l'`/`'r'`) e a bbox se algum rótulo for cortado.
5. Commit e push dos mapas e do fieldData.
6. Criar o rascunho PT só com name, slug e foto-principal, com a URL do Worker.
   - Se a foto voltar `null`, o Worker ainda não subiu: esperar uns 2 minutos e atualizar.
7. Salvar `<slug>-foto.json` (`{"fileId","url"}`) e rodar o build de novo. O corpo passa a usar a foto do CDN.
8. Atualizar o PT com todos os campos e o corpo, inline. A referência a arquivo (`sha256:`) é RECUSADA no corpo e no código livre.
   - Criar EN, ES e FR com `id` + `cmsLocaleIds` + `isDraft:false` + foto-principal (fileId, url e alt traduzido).
   - Pôr o PT com `isDraft:false`.
9. Mini mapa: `python3 ferramentas/mini/gerar_perfis.py <base> <nova> mod1 mod2`. Os números vão sem "v" (ex.: `112 113 x y`).
   - Commit, push e esperar o deploy.
10. Rodapé do modelo de Grandes exploradores:
    - reler pela API e comparar com o backup;
    - gravar a versão nova com o comentário do dia;
    - reler e comparar com `diff`;
    - backup em `backup-webflow/<pasta>/rodape-template-antes|depois.html`.
11. Publicar o espelho e conferir uma página por amostragem.
12. Escrever o LEIA e a linha do ENTRADAS, depois commit e push.

### 6.3 Versões em uso no espelho (18/12, 05h36)
- Mini mapa do modelo de Grandes exploradores: **v112**.
- Alerta: página na 1.0.9; scripts registrados no alertawas7 (1.0.7).
- Menu: o 3.27 foi feito aqui; a outra sessão fez o 3.28 (conferir o rodapé do site).
- Tema: 1.1.29.
- Rodízio das capas da Home: 2.2.3.
- destinos-atlas: 1.0.1.
- melhorar: 1.0.4.
- reenquadrar: 1.0.1.
- Recordes: `recordes-1.0.3.js` + `recordes-dados.json` (Worker).
- Os demais estão no Anexo A, na tabela de versões do dossiê de entrada.

### 6.4 Erros aprendidos (não repetir)
- Nunca mandar código livre com conteúdo de mentira ("sha256:PLACEHOLDER"): o modo automático bloqueou, porque teria apagado o rodapé.
- Hora: sempre `TZ=America/Sao_Paulo date`. A 1.0.8 e a 1.0.9 saíram com "18/12 00h20" no cabeçalho, quando eram 17/12, 23h05 (registrado no LEIA).
- O `cabeca()` do Alerta 1.0.7 dependia do botão Compartilhar, que nasce depois. Em página duplicada, trocar o texto herdado com novas tentativas, ou melhor, no Designer.
- No tema claro, SVG claro é pintado de escuro pelo tema. Usar a regra de 3 IDs, sem classes do tema.

---

## Anexo A — Regras herdadas: seções 0, 1 e 1A do dossiê de entrada (16/12), cópia integral

Todas continuam valendo. Os títulos foram mantidos como no original.

### 0. Regras e decisões combinadas desde 11/12/2026 (todas valem)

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

### 1. Regras de trabalho do dia a dia (todas continuam valendo)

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

### 1A. Regras e decisões combinadas antes de 16/12 06h42 (desde o dossiê de entrada) que continuam valendo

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


---

## Anexo B — Registro do que entrou no site desde 16/12, 20h59 (cópia de ENTRADAS-NO-SITE.md)

O que veio antes está no Anexo A do dossiê de entrada e no próprio arquivo.

- 16/12/2026 20h59 · Grandes exploradores · Aleksander Doba (3 travessias do Atlântico de caiaque, 2010–2017; morte no cume do Kilimanjaro em 22/2/2021): perfil completado no CMS, slug aleksander-doba, item 6b22ca84f08bcd1e634fb5f4, corpo PT gravado (20h55) e EN/ES/FR criados, categoria Oceanos e navegação, fotos: retrato 2020, Jarosław Roland Kruk, CC BY-SA 4.0; caiaque Olo, Kapitel, CC0 · mini mapa v100 no rodapé do modelo (21h46) · espelho publicado às 21h46, claro e escuro OK · alimenta: linha do tempo (travessias 2010–2011, 2013–2014 e 2017; morte 22/2/2021), Neste dia (26/10, 19/4, 3/9, 22/2), recordes (caiaque oceânico) · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 18)
- 16/12/2026 22h19 · Grandes exploradores · Salomon August Andrée (tentativa de chegar ao Polo Norte de balão, 1897; morte em Kvitøya em outubro de 1897; acampamento achado em 1930): perfil novo no CMS, slug salomon-august-andree, item 6b2336967f9a01a704887e3c, PT/EN/ES/FR, categoria Polos (Polos, Aviação), país se, fotos: retrato de 1896, Gösta Florman (Nordiska museet), domínio público; o Örnen no gelo, 1897, Nils Strindberg, domínio público · mini mapa v101 no rodapé do modelo (22h19) · espelho publicado às 22h19, claro e escuro OK · alimenta: linha do tempo (decolagem 11/7/1897, pouso 14/7/1897, achado 6/8/1930), Neste dia (18/10, 11/7, 14/7, 6/8), recordes (primeira tentativa de chegar ao Polo Norte de balão) · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 19)
- 16/12/2026 22h48 · Grandes exploradores · Michael Collins (piloto da Columbia na Apollo 11, 1969; duas saídas ao espaço na Gemini 10, 1966; diretor do Museu Nacional do Ar e do Espaço; morte em 28/4/2021): perfil novo no CMS, slug michael-collins, item 6b233d9188b49a46743e721e, PT/EN/ES/FR, categoria Espaço e estratosfera, país us, fotos: retrato de 1969, NASA, domínio público; o Eagle visto da Columbia, 1969, NASA, domínio público · mini mapa v102 no rodapé do modelo (22h47) · espelho publicado às 22h48, claro e escuro OK · alimenta: linha do tempo (Gemini 10 18–21/7/1966; Apollo 11 16–24/7/1969; museu 1/7/1976; morte 28/4/2021), Neste dia (31/10, 18/7, 16/7, 20/7, 24/7, 1/7, 28/4), recordes (primeira pessoa a fazer duas saídas ao espaço na mesma missão) · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 20)
- 16/12/2026 23h26 · Grandes exploradores · Alexei Leonov (primeira saída ao espaço, na Voskhod 2, em 18/3/1965; comandante da Soyuz 19 na Apollo-Soyuz, 1975; pintor; morte em 11/10/2019): perfil novo no CMS, slug alexei-leonov, item 6b234375865cf81cb30f2e25, PT/EN/ES/FR, categoria Espaço e estratosfera, país ru, fotos: retrato de 1974, NASA, domínio público; a Soyuz 19 vista da Apollo, 1975, NASA, domínio público · mini mapa v103 no rodapé do modelo (23h25) · espelho publicado às 23h26, claro e escuro OK · alimenta: linha do tempo (Voskhod 2 18–19/3/1965; Apollo-Soyuz 15–21/7/1975, acoplamento em 17/7; morte 11/10/2019), Neste dia (30/5, 18/3, 19/3, 15/7, 17/7, 21/7, 11/10), recordes (primeira pessoa a sair de uma nave no espaço) · desfazer no LEIA exploradores-novos-2026-12-16 (entrada 21)
- 16/12 23h26 · Home · Radar com a cor do ciclo no tema claro (pedido 23h13: repetia a cor do guia do Thistlegorm, logo acima); rodízio 2.2.2 no rodapé da Home às 23h25, espelho publicado 23h26, claro e escuro conferidos. Desfazer: src do rodapé da Home para rodizio-capas-2.2.1.js. backup-webflow/home-radar-claro-2026-12-16/LEIA.md
- 16/12 23h33 · Mundo WAS · Auroras: foto da abertura da reportagem e do painel da Home enquadrada por baixo, com o chão de neve, as árvores e as luzes da base (pedido 23h15); head da página 50% 55% -> 50% 100%, rodízio 2.2.3 no rodapé da Home, espelho publicado 23h33. Desfazer: head de volta para 50% 55% e src do rodapé da Home para rodizio-capas-2.2.2.js. backup-webflow/auroras-abertura-2026-12-16/LEIA.md
- 17/12 02h06 · Ferramenta interna · página escondida /reenquadrar no espelho (pedido do Alberto, 16/12 23h17): abre qualquer página do site num quadro, deixa tocar numa foto e ajustar zoom e posição dentro do quadro real, e salva o pedido no formulário da página para o Claude ler pela API e aplicar; noindex, fora do sitemap e do menu, só funciona em *.webflow.io; página 6b234f508fadc3c8b11db4d3, formulário 6b234f7f3e9fef888c324d7f, script reenquadrar-1.0.1.js · espelho publicado às 02h06 · desfazer: draft true na página (backup-webflow/reenquadrar-2026-12-16/LEIA.md)
- 17/12 02h43 · Grandes exploradores · Nikolai Przhevalsky (quatro expedições à Ásia Central, 1870–1885; a 260 km de Lhasa em 1879; o cavalo de Przewalski; morte em Karakol, 1888): perfil novo no CMS, slug nikolai-przhevalsky, item 6b2374cbbb769bb8c5e573b6, PT/EN/ES/FR, categoria Desertos e grandes travessias, país ru, fotos: retrato publicado em 1888 (domínio público) e takhi em Hustai, 2011 (Chinneeb, CC BY 4.0); mini mapa v104 no rodapé do modelo às 02h42; espelho publicado 02h43; PT conferido nos dois temas às 02h56. Desfazer: isDraft true no item e rodapé do modelo de volta para v103. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 22)
- 17/12 03h22 · Grandes exploradores · Sven Hedin (Pérsia e Ásia Central, 1885–1935; travessia do Taklamakan, 1895; ruínas de Loulan, 1900; Transhimalaia, 1905–1908; expedição sino-sueca, 1927–1935; apoio à Alemanha nas duas guerras; morte em Estocolmo, 1952): perfil novo no CMS, slug sven-hedin, item 6b237e1283c74ce79e669251, PT/EN/ES/FR, categoria Desertos e grandes travessias, país se, fotos: retrato de 1898, estúdio de Selma Jacobsson (domínio público) e Hedin no Tibete, c. 1901 (domínio público); mini mapa v105 no rodapé do modelo às 03h21; espelho publicado 03h22; PT conferido nos dois temas às 10h24. Desfazer: isDraft true no item e rodapé do modelo de volta para v104. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 23)
- 17/12 10h54 · Home · Destinos de Aventura: abas de região rolam só na horizontal no celular e no tablet (pedido 10h47); destinos-atlas 1.0.1 no rodapé da Home às 10h53, espelho publicado 10h54. Desfazer: src do rodapé da Home de volta para destinos-atlas-1.0.0.js. backup-webflow/destinos-abas-horizontal-2026-12-17/LEIA.md
- 17/12 11h01 · Grandes exploradores · Freya Stark (vales dos Assassinos no Irã, 1930–1931; Hadramaut, 1935 e 1937; primeira mulher com a Medalha Burton, 1934; Medalha do Fundador da RGS, 1942; Afeganistão aos 75, 1968; morte em Asolo aos 100, 1993): perfil novo no CMS, slug freya-stark, item 6b23e9aff93e22a6fab95257, PT/EN/ES/FR, categoria Desertos e grandes travessias, países gb it, fotos: retrato de 1923 por Herbert Arnould Olivier (domínio público) e vale de Alamut, 2008 (Julia Maudlin, CC BY 2.0); mini mapa v106 no rodapé do modelo às 11h00; espelho publicado 11h01; PT conferido nos dois temas às 11h02. Desfazer: isDraft true no item e rodapé do modelo de volta para v105. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 24)
- 17/12 11h13 · Site todo · Quadro "Ajude a melhorar este conteúdo": "correção" vira "colaboração" (botão "Enviar uma colaboração" e convite que chama também quem tem algo a acrescentar), 4 línguas; melhorar 1.0.4 pelo loader wasrolagemmelhorar 1.0.52 às 11h12; espelho publicado 11h13. Desfazer: wasrolagemmelhorar de volta para 1.0.51. revisao/melhorar/LEIA.md
- 17/12 11h54 · Grandes exploradores · Marie Tharp e Bruce Heezen (primeiro par da regra das duplas: dois perfis ligados, com a seção conjunta "A dupla: o vale no meio do Atlântico" igual nos dois; rifte da Dorsal Mesoatlântica, 1952; correntes de turbidez dos Grand Banks, 1952; World Ocean Floor, 1977): perfis novos no CMS, slugs marie-tharp (item 6b23f4cb2672e99f69fcf263) e bruce-heezen (item 6b23f4cb2672e99f69fcf265), 4 línguas; mini mapa v107; espelho publicado 11h54. Desfazer: isDraft true nos itens e rodapé de volta para v106. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 25)
- 17/12 12h12 · Grandes exploradores · Marie Tharp: seção da dupla com foto própria (Tharp e Don Blomquist na mesa de desenho do USNS Kane, 1968, CC0), 4 línguas; o perfil de Heezen mantém a foto dos dois. Espelho publicado 12h12. Desfazer: corpo anterior pelo git. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 25)
- 17/12 12h12 · Site · Modelo de Expedições históricas: título e descrição SEO ligados aos campos titulo-seo e descricao-seo (antes vazios; EN/ES/FR herdam). Desfazer: seo vazio no modelo. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 1)
- 17/12 12h40 · Destinos · Deserto de Lut (Irã), recorde da superfície mais quente: novo destino lut-desert, item 6b23fe03357557fe5610ad1b, PT/EN/ES/FR, Ásia. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 2)
- 17/12 12h46 · Destinos · Vale da Morte (EUA), recorde do ar mais quente: novo destino death-valley, item 6b24002b4a5634251a69374d, PT/EN/ES/FR. Espelho publicado com Lut e Vale da Morte. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 3)
- 17/12 12h45 · Destinos · Sohra (Cherrapunji, Índia), recorde de chuva: novo destino cherrapunji, item 6b240244a2aa634b9f5fa3db, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 4)
- 17/12 13h50 · Destinos · Lago Baikal (Rússia), recorde de profundidade, com caixa de alerta de viagem: novo destino lake-baikal, item 6b2411322bb1210623432b9b, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 5)
- 17/12 14h00 · Destinos · Cânion da Geleira Denman (Antártida), recorde do chão mais baixo: novo destino denman-glacier, item 6b2413a800ba87469988434c, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 6)
- 17/12 14h10 · Destinos · Chimborazo (Equador), recorde do ponto mais longe do centro da Terra: novo destino chimborazo, item 6b2415df01d2a8f29e33651a, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 7)
- 17/12 17h50 · Destinos · Salar de Uyuni (Bolívia), recorde do maior salar do mundo: novo destino salar-de-uyuni, item 6b2449bf36886cce854c82de, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 8)
- 17/12 18h05 · Destinos · Deserto do Atacama (Chile), recorde do deserto não polar mais seco: novo destino atacama-desert, item 6b244c959cd647597ce1ab2a, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 9)
- 17/12 18h10 · Destinos · La Rinconada (Peru), recorde da cidade mais alta do mundo, com caixa de alerta de viagem: novo destino la-rinconada, item 6b244e9375a6aa1ed74956da, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 10)
- 17/12 18h20 · Destinos · Mar Morto (Jordânia, Cisjordânia e Israel), recorde da terra seca mais baixa, com caixa de alerta de viagem: novo destino dead-sea, item 6b24504e75a6aa1ed74a1627, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 11)
- 17/12 18h25 · Destinos · Ilha de Marajó (Pará, Brasil), recorde da maior ilha flúvio-marinha do mundo: novo destino marajo-island, item 6b245236c639fe16007245c6, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 12)
- 17/12 18h35 · Destinos · Poço Superprofundo de Kola (Rússia), recorde do buraco mais fundo já perfurado, com caixa de alerta de viagem: novo destino kola-superdeep-borehole, item 6b24541c9f88219af365e28a, PT/EN/ES/FR. Desfazer: isDraft true. backup-webflow/recordes-paginas-2026-12-17/LEIA.md (## 13)
- 17/12 18h49 · Grandes exploradores · Maya Gabeira (recorde da maior onda surfada por uma mulher): perfil novo, item 6b245648f63ffb2a8064cbdb, PT/EN/ES/FR, mapa da WAS (mini mapa v108 no rodapé do modelo, era v107). Desfazer: isDraft true; rodapé de volta para v107. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 26)
- 17/12 19h10 · Tema (todo o espelho) · tema 1.1.29: no claro, as abas não selecionadas do Radar da home e dos Destinos da capa ficam todas com a mesma cor, sem sublinhado (pedido do Alberto 18h24, aba Último mês com cor diferente). Linha do tema no HEAD do site trocada de 1.1.28 para 1.1.29. Desfazer: voltar a linha para tema-1.1.28.js e publicar só o espelho. v1/tema/LEIA.md (## 1.1.29); backup backup-webflow/tema-1.1.29-2026-12-17/
- 17/12 19h15 · Grandes exploradores · Kristin Harila e Tenjen Lama Sherpa (recorde das 14 montanhas de 8 000 m em 92 dias): dois perfis novos ligados entre si, itens 6b245b9a6c3ce233b91d64c1 e 6b245b9d6c3ce233b91d665f, PT/EN/ES/FR, mapas da WAS (mini mapa v109 no rodapé do modelo, era v108). Desfazer: isDraft true; rodapé de volta para v108. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 27)
- 17/12 21h25 · Grandes exploradores · Alan Eustace (recorde do salto mais alto, 41 km em 2014): perfil novo, item 6b24783ab5f136a55a74d72e, PT/EN/ES/FR, mapa da WAS (mini mapa v110 no rodapé do modelo, era v109). Desfazer: isDraft true; rodapé de volta para v109. backup-webflow/exploradores-novos-2026-12-16/LEIA.md (## 28)
- 17/12 22h00 · Alerta WAS · página nova /alerta-was (página 6b247dc9699b26eac907a3bb, PT/EN/ES/FR) com os alertas de fontes oficiais (GDACS, USGS, NOAA, Smithsonian, OMS, avisos de viagem dos EUA e do Reino Unido), atualizados a cada 3 horas pelo GitHub Actions; faixa curta na Home, no alto do Radar (1 linha nova no rodapé da Home). Desfazer: página em rascunho; apagar o bloco do rodapé da Home. backup-webflow/alerta-was-2026-12-17/LEIA.md
- 17/12 22h35 · Alerta WAS · ⚠ nos links de destinos de países com aviso de viagem e caixa de alerta no topo das páginas desses destinos (script registrado AlertaWAS 1.0.2 em 7 páginas: Destinos Template, Home, Guias de destino, Temas, Territórios, Busca, Recordes). Desfazer: remover o script "alertawas" dessas páginas. backup-webflow/alerta-was-2026-12-17/LEIA.md (item 4)
- 17/12 22h00 · Alerta WAS · Home: seção "Alerta WAS" com 6 cards (minimapa do país, bandeira, 3 barrinhas de gravidade), antes da Linha do tempo, no lugar da faixa curta do Radar; página /alerta-was com os mesmos cards (script registrado AlertaWAS5 1.0.5 nas 7 páginas; rodapé da página em 1.0.5). Desfazer: voltar os scripts para alertawas 1.0.2 e o rodapé da página para 1.0.1. backup-webflow/alerta-was-2026-12-17/LEIA.md (item 5)
- 17/12 22h15 · Menu do topo · novo menu Serviços depois de Gente (Radar WAS e Alerta WAS, 4 línguas); Radar sai de Conteúdo > Séries; CSS e script do menu passam do rodapé do site para v1/menu/menu-3.27.js · espelho publicado · desfazer: rodapé do site = backup-webflow/menu-servicos-2026-12-17/site-footer-antes.html (LEIA na mesma pasta)
- 17/12 22h28 · Alerta WAS 1.0.7 · minimapa claro no tema claro (o passe automático do tema pintava de escuro) e cor do nível; scripts das 7 páginas e rodapé de /alerta-was em 1.0.7 · espelho publicado · desfazer: voltar para 1.0.5 (LEIA alerta-was-2026-12-17, item 6)
- 17/12 23h20 · Página de conteúdo · Jornais e revistas · /conteudo/jornais-e-revistas (página 6b24966343e5a0682f03e1c2, duplicada de Mapas, pasta Conteúdo; script registrado wasacervojornais 1.0.1; dados v1/acervo/jornais.json) + menu 3.28 (Acervo › Jornais e revistas com link; rodapé do site trocado de menu-3.27.js para menu-3.28.js) · NÃO PUBLICADO: quem publica é a outra conta · alimenta: acervo, linha do tempo (1912 Polo Sul, 1913 Scott, 1916 Endurance), Neste dia (8/3, 10/2, 1/6, 4/9), exploradores (Amundsen, Scott, Shackleton) · ver hemeroteca/LEIA.md · desfazer: pôr a página em rascunho e voltar o rodapé para backup-webflow/jornais-revistas-2026-12-17/site-footer-antes-3.27.html
- 17/12 23h22 · Alerta WAS 1.0.9 · /alerta-was: abertura e nota de rodapé herdadas dos Recordes trocadas pelas do Alerta (a 1.0.7 desistia antes de o botão Compartilhar existir); rodapé da página em 1.0.9 · espelho publicado · desfazer: rodapé da página para alerta-was-1.0.7.js (LEIA alerta-was-2026-12-17, item 7)
- 17/12 23h32 · Perfis Ahmed Gabr e Alexey Molchanov (4 línguas) + mini mapa v111 no template Explorers · espelho publicado · desfazer: rodapé do template = backup-webflow/gabr-molchanov-v111-2026-12-17/rodape-template-antes.html; perfis em rascunho
- 18/12 05h28 · Perfis François Gabart e Oleg Kononenko (4 línguas) + mini mapa v112 no template Explorers · espelho publicado · desfazer: rodapé do template = backup-webflow/gabart-kononenko-v112-2026-12-18/rodape-template-antes.html; perfis em rascunho
- 18/12 05h32 · Recordes · 20 cards ganharam link para o destino ou o perfil (recordes-dados.json, campo l); conferido o card do Gabart levando a /explorers/francois-gabart · dados no Worker, sem publicar o Webflow · desfazer: backup-webflow/recordes-links-2026-12-18/recordes-dados-antes.json

---

## Anexo C — Perguntas pendentes (cópia de PERGUNTAS-PENDENTES.md em 18/12, 05h46)

#### Perguntas pendentes para o Alberto

Este é o log de tudo o que ainda espera uma resposta do Alberto. Foi criado em 13/12/2026, às 13h40, a pedido dele: "nada vai poder ficar pendente nesse portal".

Como usar:
- Toda pergunta que ficar sem resposta entra aqui.
- Quando o Alberto pedir, as perguntas são feitas uma a uma.
- Respondida, a pergunta vai para "Respondidas", com a data e a decisão.

##### Abertas

###### Destinos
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

###### Reportagens
8. **Reportagem dos continentes (/mundo-was/continentes):** pôr um destaque na página inicial? (13/12)
9. **Grandes reportagens:** criar uma página com a lista de todas elas? Hoje essa página não existe. (13/12)

###### Monte sua jornada e IA
10. **Botão "Monte com a sua IA":** começar por ele? Ele abre o ChatGPT, o Claude, o Gemini ou o Grok com um pedido pronto, usando as páginas da WAS. (13/12)
11. **Servidor MCP da WAS:** fazer depois, como recurso avançado? (13/12)

###### Tema claro
12. **Busca:** a faixa preta do título ficou estreita, com margens claras dos lados. Está bom assim? (13/12)
13. **Piscada escura:** no tema claro, a página pode aparecer escura por uma fração de segundo antes de clarear. Aceitável, ou vale investir para eliminar? (13/12)
14. **Abas e filtros selecionados:** agora ficam vermelhos cheios, como as abas do Radar. Está bom? (13/12)
15. **Mapa da aventura e Linha do tempo:** hoje ficam sempre escuros. Fazer uma versão clara deles depois? (13/12)

###### Globo e Linha do tempo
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

###### Radar e Ciência
22. **Radar:** os 4 itens novos ainda não foram criados. Agora eu consigo trazer as fotos do Wikimedia pelo processo automático. Posso criar os 4 itens com fotos? (12/12)
23. **Camada Ciência:** os 12 fatos novos estão sem foto. Posso procurar as fotos? (12/12)

###### Configurações do site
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

###### Projetos futuros
27. **Modelos 3D interativos,** como o do HMS Erebus: quando começar, e em quais páginas? (12/12)

35. **Vídeos tutoriais do portal:** um vídeo geral de 2 a 3 minutos mais um vídeo de 60 a 90 segundos por seção, nas 4 línguas e com legendas. Claude faz o roteiro e grava as telas; Alberto monta no DaVinci. Entram numa página "Comece aqui". Quando começar? A ideia é depois que o visual se estabilizar. (13/12)

##### Respondidas

- 13/12, 15h14 — Criar os 30 Perrengues e as 20 Descobertas por Acaso novas. Criar os perfis dos protagonistas que faltam, aos poucos, em lotes.
- 13/12, 14h28 — O site passa a abrir no tema claro. O escuro continua disponível no botão.
- 13/12, 14h28 — A nova seção se chama "Heróis Invisíveis". Cada perfil tem pesquisa em fontes fidedignas e separa o que é confirmado, o que não é confirmado e o que é especulação; a especulação importante entra, marcada como tal.
- 13/12, 14h28 — Começar os Grandes exploradores do lote A pela ordem de citações (Weddell, Roosevelt, Bonpland, Johansen…). Auditar todas as contagens do site por causa do limite de 100 itens do CMS.
- 13/12, 14h02 — Caribe: uma região só, "América Central e Caribe", que junta os destinos das duas no site.
- 13/12, 12h01 — Tema claro: aprovado, com backup antes.
- 13/12, 13h21 — Título da reportagem: "A guerra silenciosa que desenhou o mapa do mundo". Entra no menu com o selo "novo".
- 13/12, 11h51 — Canal do Panamá: passou para a América Central. Os restos dos 2 mergulhadores ficam no texto do Great Blue Hole.

##### 16/12, 13h07 — nomes que surgiram hoje (Alberto decide depois se entram na fila de perfis)
- Alonso de Ojeda: chegou a Aruba e Curaçao em 1499; ligaria aos destinos Arikok e Christoffelpark.
- Matthew Webb: primeiro a atravessar o Canal da Mancha a nado (1875); ligaria a Gertrude Ederle e Lynne Cox.
- Diana Nyad: nado Cuba–Flórida (2013); ligaria a Lynne Cox.
- Fanny Bullock Workman: alpinista, rival de Annie Smith Peck na disputa de altitude de 1908–1909.
- Tom Campbell Black, Bror Blixen, Denys Finch Hatton: ligados a Beryl Markham.

##### 16/12, 13h09 — para o Alberto fazer depois
- Curaçao: apagar no CMS do Webflow (coleção de destinos) o item duplicado "DUPLICADO - Christoffelpark (nao usar)", id 6b22a83fc7efee5d42a1f266, slug christoffelpark-ccf89. Está em rascunho e nunca foi publicado. O destino certo é /destinations/christoffelpark (item 6b22a81a1952c5078fce6695).
- (16/12 13h30) Nomes citados no destino Sac Actun, sem perfil: Alberto Nava, Alejandro Álvarez, Franco Attolini (acharam Naia no Hoyo Negro, 2007), Robert Schmittner e Guillermo de Anda (Gran Acuífero Maya). Alberto decide se viram perfis (Heróis Invisíveis?).

##### 17/12, 12h15 — para o Alberto fazer no Designer (a API não deixa)
- Imagem de compartilhamento (Open Graph) nos modelos de coleção: em Page settings de cada modelo, ligar "Open Graph image" ao campo "Foto principal". Faltam: Expedições históricas, Descobertas por Acaso, Perrengues da Aventura, Radar WAS e Filmes. (Grandes exploradores e Destinos já têm.) Fotos e Coleções da Filmoteca não têm título/descrição SEO ligados.

##### 17/12, 12h15 — pergunta (fim da fila dos recordes)
- Recorde "O raio mais longo já medido" (829 km, EUA, 2017): não é lugar, pessoa nem expedição. Onde fica a página própria dele? Opções: (a) Destinos, como "Grandes Planícies dos EUA"; (b) uma página fixa nova em Mundo WAS sobre raios e tempestades; (c) Descobertas por Acaso não serve (não foi achado por acaso).

##### 17/12, 12h20 — pauta pedida pelo Alberto (entra na fila, sem data)
- Grande reportagem: pessoas com deficiência física e intelectual e neurodivergentes (autismo, síndrome de Down e outras) e o que a aventura pode mudar na qualidade de vida delas.
  - Uma seção sobre Vicente Albanês e outras pessoas que dedicam a vida a dar mais qualidade de vida, no dia a dia, a pessoas com deficiência.
  - Pesquisa com dados públicos e fidedignos de instituições respeitáveis (pesquisas publicadas, com fonte), infográficos.
  - 4 línguas, como as outras grandes reportagens. Confirmar com o Alberto quem é Vicente Albanês (grafia, contato, o que pode ser publicado) antes de escrever sobre ele.

##### 17/12, 12h22 — pedidos do Alberto para a fila (depois dos recordes e dos pares)
- Mais destinos no México (além de Sac Actun e Barrancas del Cobre).
- Destinos para as ilhas pequenas do Caribe sem página própria: São Bartolomeu, Saba, Santo Eustáquio, lado holandês de São Martinho (Sint Maarten) e outras que faltarem.
- América do Sul (levantamento de 17/12 12h30 pelo índice da busca): faltam Colômbia, Paraguai, Uruguai, Guiana, Suriname; territórios Guiana Francesa, Malvinas/Falklands e Geórgia do Sul. Bolívia ganha o Salar de Uyuni nesta leva dos recordes (antes não tinha nenhum).
- Para o Alberto fazer (lembrete): apagar o Curaçao duplicado (item 6b22a83fc7efee5d42a1f266) e o passo no Designer da contagem de destinos parada em 100.

##### 17/12, 12h26 — pedido do Alberto: pelo menos 1 destino por país da África (fila)
- Levantamento (índice da busca de 17/12 15h20 UTC): 14 destinos em 8 países + Reunião (França).
  - Tanzânia 3 (kilimanjaro-national-park, serengeti-national-park, ol-doinyo-lengai); RD Congo 2 (mount-nyiragongo, virunga-national-park); África do Sul 2 (kruger-national-park, cape-town); Egito 2 (suez-canal, ss-thistlegorm); Uganda (bwindi-mountain-gorillas); Etiópia (erta-ale); Namíbia (etosha-national-park); Botsuana (moremi-game-reserve); Reunião/França (piton-de-la-fournaise).
- Faltam 46 países: Angola, Argélia, Benim, Burkina Faso, Burundi, Cabo Verde, Camarões, Chade, Comores, Congo, Costa do Marfim, Djibuti, Eritreia, Essuatíni, Gabão, Gâmbia, Gana, Guiné, Guiné-Bissau, Guiné Equatorial, Lesoto, Libéria, Líbia, Madagascar, Malawi, Mali, Marrocos, Mauritânia, Maurício, Moçambique, Níger, Nigéria, Quênia, República Centro-Africana, Ruanda, São Tomé e Príncipe, Senegal, Seicheles, Serra Leoa, Somália, Sudão, Sudão do Sul, Togo, Tunísia, Zâmbia, Zimbábue.
- Países em guerra ou com alerta máximo (Sudão, Sudão do Sul, Somália, Líbia, Mali, Níger, Burkina Faso, RCA, Chade e outros): seguir o modelo do destino Iêmen (situação atual, sem incentivar a viagem, alternativas seguras).
- Obs.: Canárias, Madeira e Açores estão como Europa no site; Santa Helena, Mayotte e Saara Ocidental ficam como opcionais (perguntar ao Alberto).
- (12h29) Alberto decidiu: Santa Helena, Mayotte e Saara Ocidental também entram na fila da África ("somos exploradores e aventureiros").

##### 17/12, 12h29 — levantamento da Europa (pedido de relatório; fila: 1 destino por país, como na África)
- Hoje: 21 destinos em 10 países. Itália 5 (mount-etna, mount-vesuvius, stromboli, blue-grotto-capri, frasassi-caves); Islândia 3 (fimmvorduhals-eyjafjallajokull, hekla, vatnajokull-national-park); Espanha 3 (mount-teide, timanfaya-national-park, caves-of-drach); Portugal 2 (azores, mount-pico); Eslovênia 2 (postojna-cave, skocjan-caves); Rússia 2 (mount-elbrus, murmansk); Áustria (eisriesenwelt); Croácia (plitvice-lakes-national-park); Grécia (santorini-volcano); Suécia (sarek-national-park).
- Faltam 35 países: Albânia, Alemanha, Andorra, Bélgica, Bielorrússia, Bósnia e Herzegovina, Bulgária, Dinamarca, Eslováquia, Estônia, Finlândia, França, Hungria, Irlanda, Kosovo, Letônia, Liechtenstein, Lituânia, Luxemburgo, Macedônia do Norte, Malta, Moldávia, Mônaco, Montenegro, Noruega, Países Baixos, Polônia, Reino Unido, República Tcheca, Romênia, San Marino, Sérvia, Suíça, Ucrânia, Vaticano.
- Territórios sem destino: Svalbard, Ilhas Faroé, Gibraltar, Ilha de Man, Ilhas do Canal, Åland, Madeira, Jan Mayen.
- Fronteira Europa/Ásia (a decidir com o Alberto): Turquia (Capadócia está como Ásia), Chipre, Geórgia, Armênia, Azerbaijão.

##### 17/12, 12h34 — decisões e pedidos do Alberto
- Europa: incluir todos os destinos levantados (35 países + territórios) na fila.
- Países transcontinentais (Turquia, Chipre, Geórgia, Armênia, Azerbaijão): aparecem nos dois continentes, com uma nota explicando que o país pode ser encontrado na Europa e na Ásia.
- Destinos com conflito armado, guerra, revoltas ou revoluções (Ucrânia, Bielorrússia, Rússia e outros): sempre com alerta e um símbolo de alerta no destino.
- **PRIORIDADE (em breve):** seção "Alerta WAS", que pode ir para a Home: áreas em alerta por guerras, revoluções e conflitos e também por desastres naturais (terremotos, vulcões em erupção, tempestades, furacões, tornados etc.). Precisa de fontes oficiais e atualizadas (avisos de governos, USGS, Smithsonian GVP, NOAA/NHC, GDACS e similares) e de um jeito de manter atualizado (a decidir com o Alberto).

##### 17/12, 12h40 — levantamento da Ásia (fila: 1 destino por país)
- Hoje (índice da busca): 31 destinos com continente Ásia em 13 países. Nepal 9 (annapurna-i, dhaulagiri, manaslu, sagarmatha-national-park, e divididos com a China/Índia: mount-everest, cho-oyu, lhotse, makalu, kangchenjunga); Paquistão 4 (k2, broad-peak, gasherbrum-i, nanga-parbat; os 3 primeiros divididos com a China); China 1 só dela (zhangjiajie-national-forest-park) + 7 divididos; Indonésia 6 (bali, kawah-ijen, komodo-national-park, krakatoa, mount-bromo, mount-rinjani; carstensz-pyramid e raja-ampat estão como Oceania); Rússia asiática 3 (wrangel-island, cape-chelyuskin, northeast-passage); Índia 1 (kaziranga-national-park) + Kangchenjunga; Vietnã (hang-son-doong); Malásia (gunung-mulu-national-park); Japão (sakurajima); Sri Lanka (sri-lanka); Iêmen (yemen); Jordânia (wadi-rum-protected-area); Turquia (cappadocia-hot-air-balloons). Irã entra agora com o Deserto de Lut; Baikal (Rússia) e Mar Morto (Israel, Jordânia, Cisjordânia) vêm nesta leva dos recordes.
- Faltam 31: Afeganistão, Arábia Saudita, Bahrein, Bangladesh, Brunei, Butão, Camboja, Catar, Cazaquistão, Coreia do Norte, Coreia do Sul, Emirados Árabes Unidos, Filipinas, Iraque, Israel, Kuwait, Laos, Líbano, Maldivas, Mongólia, Myanmar, Omã, Palestina, Quirguistão, Singapura, Síria, Tailândia, Tajiquistão, Timor-Leste, Turcomenistão, Uzbequistão. Mais os transcontinentais (Armênia, Azerbaijão, Geórgia, Chipre). Territórios: Hong Kong, Macau, Taiwan.

##### 17/12, 13h44 — Alerta WAS (acréscimo) e levantamento da Oceania
- Alerta WAS também cobre epidemias e doenças, e tudo o que peça ao viajante conferir duas vezes antes de embarcar (além de guerras, revoltas, terremotos, vulcões, tempestades, furacões, tornados).
- Primeiro uso do símbolo de alerta: Lago Baikal (Rússia), caixa "⚠ Alerta de viagem" no topo da página (classe ds-alerta, estilo inline âmbar, funciona nos dois temas). Quando a seção Alerta WAS existir, padronizar a caixa (classe no CSS do site) e ligar à seção.
- Oceania hoje (índice da busca, 169 destinos): 15 destinos.
  - Austrália 5: great-barrier-reef-marine-park, kakadu-national-park, uluru-kata-tjuta-national-park, mount-kosciuszko, torres-strait.
  - Nova Zelândia 3: fiordland-national-park, milford-track, waitomo-caves.
  - Vanuatu 1: mount-yasur.
  - Indonésia (Nova Guiné ocidental) 2: carstensz-pyramid, raja-ampat. País transcontinental: entra na Ásia e na Oceania com nota.
  - Territórios: Polinésia Francesa 2 (tahiti, marquesas-islands), Nova Caledônia 1 (new-caledonia), Havaí/EUA 1 (kilauea).
  - Sem destino, países (11): Papua-Nova Guiné, Fiji, Ilhas Salomão, Samoa, Tonga, Kiribati, Tuvalu, Nauru, Micronésia, Ilhas Marshall, Palau.
  - Sem destino, territórios: Guam, Ilhas Marianas do Norte, Samoa Americana (EUA); Ilhas Cook, Niue, Tokelau (Nova Zelândia); Pitcairn (Reino Unido); Wallis e Futuna (França); Ilha Norfolk (Austrália); Ilha de Páscoa/Rapa Nui (Chile, na Polinésia).
  - A decidir com o Alberto: fila de 1 destino por país e por território, como na África e na Europa.

##### 17/12, 13h50 — decisões do Alberto
- Oceania: entra na fila pelo menos 1 destino por país (os 11 que faltam) e por território, exceto onde não houver destino bom de verdade.
- Pedido: lista de outros territórios do mundo que não são países. Proposta enviada às 14h05 (abaixo), aguardando escolha.
  - Atlântico: Bermudas; Saint-Pierre e Miquelon (França); Ascensão e Tristão da Cunha (junto com Santa Helena); Sandwich do Sul (junto com Geórgia do Sul); Ilha Bouvet (Noruega, desabitada).
  - Índico e Antártico: Zanzibar (Tanzânia); Socotra (Iêmen, com alerta); Rodrigues (Maurício); Chagos (Reino Unido/Maurício, acordo de 2025); Ilha Christmas e Ilhas Cocos (Austrália); Kerguelen, Crozet e Amsterdã (França); Heard e McDonald (Austrália, desabitadas).
  - Pacífico e Américas: Clipperton (França); Juan Fernández (Chile); Midway e outras ilhas remotas dos EUA (quase todas fechadas).
  - Europa e Ásia: Monte Athos (Grécia); Tibete como região (Lhasa, Kailash); Akrotiri e Dhekelia (bases britânicas em Chipre).
  - Status disputado (nota neutra com todas as posições + alerta): Kosovo, Palestina (Cisjordânia e Gaza), Somalilândia, Abecásia, Ossétia do Sul, Transnístria, Norte de Chipre, Caxemira.

##### 17/12, 14h25 — CANCELADO às 14h27: agendamento da busca (não entra no dossiê)
- 14h27: o Alberto desistiu. A atualização a cada 3 horas e a cada registro de conteúdo já basta; não criar conferência diária.
- O Alberto quer uma conferência diária da busca interna, feita pela outra conta (a conta principal) como tarefa agendada. Esta conta não cria o agendamento.
- O que a tarefa deve fazer (proposta das 14h30):
  - Ver as últimas rodadas do workflow "Índice da busca" e ler o log se alguma falhar.
  - Conferir se as páginas registradas em ENTRADAS-NO-SITE.md nas últimas 48 h estão no v1/busca/indice.json, com foto.
  - Se faltar algo, ou se a última rodada boa tiver mais de 6 h, disparar uma rodada (gh workflow run busca-indice.yml).
  - Relatar o total do índice e quantas páginas estão sem foto por seção.
- Horário sugerido: 19h43 de Brasília. Não editar o Webflow nem publicar.
- Já feito hoje nesta conta (LEIA de recordes-paginas-2026-12-17, seção "Busca interna"): o workflow espera 4 min nas rodadas disparadas por registro, a publicação não falha mais por conflito e o gerador aceita mais formatos de foto.

##### 17/12, 17h39 — ordem da fila (Alberto)
- Ordem combinada:
  1. Terminar as páginas próprias dos recordes (6 destinos, 8 perfis, 3 expedições e a passada de links).
  2. Alerta WAS (prioridade).
  3. Duplas.
  4. As 43 sugestões.
  5. Itens técnicos.
- As filas grandes de destinos por país e território entram no dossiê de retorno como fila organizada. As que derem tempo, faço antes.
- Decisões do Alerta WAS (17h45):
  - Lugar: faixa curta na Home com os alertas mais graves, mais a página própria /alerta-was com todos.
  - Atualização: automática a partir de fontes oficiais (avisos de viagem, USGS, vulcões, furacões, OMS), várias vezes ao dia. Os textos de conflito são revisados pela WAS.
  - Símbolo: ⚠ também nos cards (mapa, listas, busca), além da caixa dentro da página.

##### 18/12, 05h40 — respostas do Alberto (antes do dossiê de retorno)
- RESPONDIDA: a grafia é **Vicente Albanez** (com Z). O que pode ser publicado sobre ele continua aberto.
- RESPONDIDA: o Radar fica só no menu Serviços (já é assim desde o menu 3.27).
- ABERTA: quais das 10 ideias de serviço entram na fila (janela de clima; permissões e burocracia; saúde do viajante; plano "se eu não voltar"; diretório de resgate; checklists; calculadoras; parceiros verificados; mural de expedições e companheiros; diário e rastreamento ao vivo). Sugestão enviada: 2 e 3 primeiro, depois 4 e 10.
- ABERTA: onde fica a página própria do recorde do megaflash (destino nas Grandes Planícies dos EUA ou página fixa nova sobre raios e tempestades em Mundo WAS).
