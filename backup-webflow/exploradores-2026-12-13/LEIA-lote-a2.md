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
