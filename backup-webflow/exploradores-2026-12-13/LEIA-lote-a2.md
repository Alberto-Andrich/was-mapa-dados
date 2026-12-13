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
