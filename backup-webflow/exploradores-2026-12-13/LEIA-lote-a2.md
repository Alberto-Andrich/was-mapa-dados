# Grandes exploradores, lote A2 (13/12/2026): Pizarro, Torres, Ellsworth, Jacques Piccard, Don Walsh

## Estado
| Perfil | Item Webflow | Situação |
|---|---|---|
| Francisco Pizarro | 6b1edcf1b58a957e8590a119 | Criado nas 4 línguas como RASCUNHO, com ícone perereca-travessia. Falta: foto-principal (quando a capa existir no Worker), isDraft false, publicar o espelho. |
| Luís Vaz de Torres | — | Texto, mapa e payloads prontos; não enviados ao Webflow. |
| Lincoln Ellsworth | — | Idem. |
| Jacques Piccard | — | Idem. |
| Don Walsh | — | Idem. |

Decisões ainda do Alberto: conquistadores em Grandes exploradores (pergunta 32) e páginas duplas (31). Fiz páginas separadas, com links cruzados Piccard ↔ Walsh.

## Arquivos
- Gerador `ferramentas/exploradores/`: `gerar.py` (HTML padrão Daniel Boone + seção "O que se sabe e o que se discute"), `mapa.py` (SVG Natural Earth), `build.py <perfil>`, textos em `perfis/*.py`.
- Payloads (fieldData por língua): `backup-webflow/exploradores-2026-12-13/<slug>-<pt|en|es|fr>.json`.
- Mapas: `v1/exploradores/mapas/<slug>-mapa-<lang>.svg` (Worker).
- Fotos: Commons → `commons-capas.txt` (commit fbaa73e) → Action → `v1/leves-h/<chave>-1600.webp` → Worker. Chaves no campo `imgs` de cada perfil. Em 13/12 às 18h05 as capas ainda não tinham sido geradas (a execução do Action foi cancelada por outra e reenfileirada).

## Como terminar
1. Esperar as capas em `v1/leves-h/` e o deploy do Worker; conferir 200.
2. Perfis restantes: criar o item PT (isDraft true) com `<slug>-pt.json` sem `foto-principal`; depois EN/ES/FR com o mesmo id.
3. `icone-do-cabecalho` em todas as línguas: Polos → perereca-polo (fileId 6b0c6be3a39f7805db18bf2a); Oceanos e navegação → perereca-expedicao (6b0c6b727cea50ef88efe0e1); Desertos e grandes travessias → perereca-travessia (6b0c6be4a39f7805db18bf67).
4. `foto-principal` = {url do Worker leves-h/<imgs.main>-1600.webp, alt do JSON} em cada língua; depois isDraft false.
5. Ligações, depois de criar:
   - Torres ↔ destino `torres-strait` (6b09930dd8c15c33f03e728e): MultiRef dos dois lados; no corpo do destino (seção História), transformar em link "o navegador Luís Vaz de Torres" nas 4 línguas, com backup.
   - Ellsworth ↔ `vinson-massif` (6b098958960f06842a9dbb28).
   - Links nos perfis existentes: auguste-piccard (Jacques), francisco-de-orellana e vasco-nunez-de-balboa (Pizarro), com backup.
6. Publicar só o espelho.

## Como desfazer
Marcar o item 6b1edcf1b58a957e8590a119 como rascunho nas 4 línguas e publicar o espelho. Nada foi apagado, e nenhum item existente foi alterado por este lote.

## Atualização das 15h20 (13/12)
- **Torres criado:** item `6b1ee11a6ee1c43ca53ad59b`, em PT e EN, ainda como RASCUNHO e com o ícone. Faltam ES e FR (adicionar com o mesmo `id`) e a foto-principal.
- **Formato do ícone:** o campo de imagem exige `url` junto com o `fileId`. Use `{"fileId":"6b0c6b727cea50ef88efe0e1","url":"https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6b727cea50ef88efe0e1_6b0c68c004b46d653163a7a0_perereca-expedicao.svg"}`. Para os outros ícones:
  - polo: `.../6b0c6be3a39f7805db18bf2a_6b0c68cd15bd64a9b38aa962_perereca-polo.svg`
  - travessia: `.../6b0c6be4a39f7805db18bf67_6b0c68ce5e8ff86f0c37e348_perereca-travessia.svg`
- **Campo `ordem`:** tire-o do payload (vazio dá erro de Number).
- **Custo:** cada língua gravada custa cerca de 9 mil tokens, porque a API devolve o corpo inteiro. Por isso vale um assistente por perfil.
- **Capas:** às 15h15 as 10 capas ainda não existiam em `v1/leves-h`. As execuções do Action "Fotos capas" estavam sendo canceladas por concorrência (outro assistente subiu o timeout para 90 min).
- **Falta:**
  - Torres em ES e FR;
  - Ellsworth, J. Piccard e Walsh nas 4 línguas;
  - fotos-principais dos 5;
  - isDraft false;
  - as ligações (Torres ↔ torres-strait, Ellsworth ↔ vinson-massif, os perfis auguste-piccard, orellana e balboa);
  - publicar o espelho.
- **Como desfazer:** marcar `6b1ee11a6ee1c43ca53ad59b` como rascunho (já está). Nada foi apagado.

## Atualização das 15h37 (13/12): Don Walsh publicado
- **Item:** Don Walsh `6b1ee4ef82e7fe3f352939e9`, criado nas 4 línguas e publicado.
  - isDraft false; espelho publicado na tarefa c29c0337.
  - Ícone: bússola, `fileId` 6b1edd8d60a1d8f8ab319069.
  - Foto-principal hospedada no Webflow, `fileId` 6b1ee4ef82e7fe3f352939d9.
- **Conferido:** PT e EN abrem com o título certo.
- **Ainda falta: Jacques Piccard, nas 4 línguas.**
  - A capa `Jacques_Piccard__1979_-a5c6f725-1600.webp` ainda não existia às 15h37; está na fila do Action "Fotos capas".
  - A segunda foto do Trieste (`Bathyscaphe_Trieste-ef2f14b`) já existe no repositório.
  - Os payloads estão prontos (`jacques-piccard-<lang>.json`): tirar `ordem`, pôr o ícone da bússola e reaproveitar o fileId da foto depois do primeiro envio.
  - Depois disso: link no perfil auguste-piccard e publicar o espelho.
- **Os links de Walsh para /explorers/jacques-piccard dão 404** até o perfil de Jacques Piccard existir.
- **Como desfazer:** marcar `6b1ee4ef82e7fe3f352939e9` como rascunho nas 4 línguas e publicar só o espelho. Nada foi apagado.

## Atualização das 15h50 (13/12)
- **Torres** (`6b1ee11a6ee1c43ca53ad59b`):
  - ES e FR criados, foto-principal nas 4 línguas, ícone de expedição e isDraft false.
  - O campo `lugares-por-onde-passou` aponta para torres-strait.
- **Estreito de Torres** (`6b09930dd8c15c33f03e728e`): Torres entrou em `exploradores-que-passaram-por-aqui`. Lista anterior: `6b08e3287c7c69736d07409e`, `6b0855e19168ea87208b4f5e`, `6b099c3a995ecd8c7059c596`.
- **Pizarro** (`6b1edcf1b58a957e8590a119`): foto-principal nas 4 línguas e isDraft false.
- **Fotos:** a de Torres é o asset `6b1ee731b774a7d702551eac`; a de Pizarro, o `6b1ee7835bdbd83489e0f7ef`. O Webflow buscou as duas pelo raw.githubusercontent, porque o Worker ainda dava 404.
- **Conferido:** os dois perfis estão no ar no espelho, em PT e ES. Quem publicou o espelho foi outro assistente; os meus pedidos deram 429.
- **Ainda falta:**
  - links no corpo dos perfis de Balboa e Orellana para Pizarro;
  - o link de texto para Torres no corpo do destino torres-strait.

  Cada um exige regravar o corpo inteiro em 4 línguas, e ficou para uma passada própria.
- **Como desfazer:**
  - isDraft true nos dois itens, nas 4 línguas;
  - no torres-strait, voltar a lista anterior acima;
  - publicar só o espelho.

## Jacques Piccard (13/12, 15h50–15h55)
- Item `6b1ee8fa6653390a4318c939`, nas 4 línguas e publicado. Foto `6b1ee8f96653390a4318c8e6`; ícone de bússola `6b1edd8d60a1d8f8ab319069`.
- Auguste Piccard (`6b0855f29168ea87208b8885`), só em PT: no corpo, "Jacques Piccard" e "Don Walsh" viraram links, e entrou o botão "Conheça Jacques Piccard, o filho". Os mesmos links em EN, ES e FR ficam pendentes.
- Espelho publicado (3aa72cb8). Os links de Don Walsh para Jacques Piccard agora funcionam.
- Como desfazer:
  - Jacques: marcar o item como rascunho (isDraft true) nas 4 línguas.
  - Auguste PT: tirar os dois `<a>` do parágrafo "Uma família de exploradores" e o botão "Conheça Jacques Piccard, o filho".
  - Depois, publicar só o espelho.
