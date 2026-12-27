# Thistlegorm: abertura nova (foto A, cor corrigida), 26/12/2026

**Nada foi gravado no CMS, publicado ou enviado ao git.** Prova: `prova/` (8 telas do guia, Home, `recortes.jpg`). Refazer tudo: `fotos.py /home/claude/w80/v1.png`, `monta.py`, `prova.py`, nessa ordem.

**Foto:** `v1.png` confere com a metade "DEPOIS" da comparação (diferença média de cerca de 3 níveis em 255, só compressão). Autor e licença conferidos em `buscar-commons/resultados.json`: Gustavo Gerdel (BAB Buceo), CC BY-SA 4.0, 1500 × 1046.
**Foco: `61% 43%`, o mesmo em todas as telas.** Os 4 mergulhadores ficam inteiros em qualquer recorte de 0,63:1 a 2,68:1. O mais apertado é o computador (1380 × 560): sobram 23 px da foto acima do cabelo e 28 px abaixo da nadadeira mais baixa. Celular e tablet mostram a foto inteira. Nenhum texto fica sobre a foto.

## Aplicar, nesta ordem
1. **Copiar e subir** (na raiz):
```
T=ferramentas/fotos-guias/thistlegorm-2026-12-26
cp -n $T/v1/leves-h/*.webp v1/leves-h/
cp -n $T/v1/home/destinos-atlas-1.0.41.js v1/home/
cp $T/v1/quando/f/ss-thistlegorm.webp v1/quando/f/
cp -n $T/escolhidas/mapa-thistlegorm.json ferramentas/fotos-guias/escolhidas/
```
   A miniatura de "Quando ir" troca de conteúdo com o mesmo nome: a rotina nunca refaz uma que já existe.
2. `bash ferramentas/cms/espera-worker.sh`. Conferir 200 nos dois `.../v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-{800,1600}.webp`. **Antes disso, não gravar:** a página ficaria sem foto.
3. **CMS:** rodar "CMS gravar" com `ferramentas/cms/fila/thistlegorm-abertura-2026-12-26.json`, primeiro `teste`, depois `gravar`. São 4 línguas, 3 trocas em cada: a abertura (foto, alt, legenda, crédito, foco) e as 2 fotos dos dados para o Google. Também põe a foto do Worker em `foto-de-compartilhamento-worker` e **esvazia `foto-principal`**. Isso é necessário: o modelo junta os dois campos na imagem de compartilhamento, e com os dois cheios o endereço sai quebrado. Se o corpo mudou desde 24/12, o script recusa e nada é gravado.
   O log não confere campo vazio: ler o item e ver `foto-principal` vazio nas 4 línguas.
4. **Home** (`64deae254b5dc28b31804160`), rodapé: `destinos-atlas-1.0.40.js` → `1.0.41.js`. Ler o rodapé antes; se já houver versão mais nova, refazer sobre ela com `monta.py`. Se a linha tiver integrity:
   `sha384-ICC8hS+bQ+06MdU0BOcbL73ZU5bCqbMWq4C2KPig3rtyQgRMd2rKStgG/FSCv3+I`
5. **Publicar o espelho.** Olhar o guia em pt e en, claro e escuro, no celular e no computador, e a Home. No código-fonte: uma só `og:image`, terminando em `cor-was-1600.webp`.
6. **Rotinas** (Actions, uma depois da outra): "Índice da busca" com `forcar` = `/destinations/ss-thistlegorm` → "Guias: totais" → "Mapa: guias". Até a segunda acabar, o cartão do guia na lista de guias fica sem foto.
7. Oficial: quando a conversa principal decidir. Registrar em `ENTRADAS-NO-SITE.md`.

**Desfazer:** gravar de volta o backup do passo 3 (`backup-webflow/cms-gravar/thistlegorm-abertura-*`), Home para 1.0.40, tirar `mapa-thistlegorm.json` de `escolhidas/`, voltar a miniatura e repetir o passo 6.

## Onde a wrack4 aparecia
| Lugar | De onde vem a foto | Quem troca |
|---|---|---|
| Abertura do guia e dados do Google | corpo no CMS | fila (passo 3) |
| Compartilhamento, busca | `og:image` | passos 3 e 6 |
| Lista e categorias de guias | `foto-principal`; vazio, `v1/guias/fotos-1.json` | passos 3 e 6 |
| Home, Destinos de Aventura | lista do CMS ou `FOTOW` do atlas | passo 4 |
| Mapa da aventura (ponto e carrossel) | corpo do guia + `escolhidas/` | passos 1 e 6 |
| Quando ir e faixa da Home | `v1/quando/f/` | passo 1 |

**Não usam a wrack4, não mudam:** mapa de mergulho (Aft view, de Woodym555) e o painel do guia na Home (foto B).
**Não mexi:** a página `/galerias/thistlegorm`, que ainda usa a wrack4 como capa.
`capa-foco` não precisa de versão nova: o foco vai no próprio `<img>` do corpo.

## Foto B
Já está no guia, no cartão "Volta pelo casco". A lista de fotos das galerias também a traz, e tudo indica que é uma das 25 de `/galerias/thistlegorm` (deduzido dos nomes dos arquivos; conferir na página). Não repeti: a galeria do guia tem 9 fotos, e uma décima deixaria buraco no mosaico.

## Parecer: wrack1 a wrack6 (Mike Fox, CC0)
1. **Muito provável que tenham passado por IA; não dá para provar só olhando.** Vi as cópias de 1600 px, não os originais.
2. wrack4: letras que não formam palavra na roupa do mergulhador e a mesma "concha" repetida por todo o casco.
3. wrack1, 2, 3 e 6: crosta com o mesmo grão em metal, pneu e madeira; na wrack1, raios da roda que se fundem e se ramificam.
4. wrack5: peixes quase iguais, alguns fundidos uns nos outros.
5. Tamanho de 1672 × 941 em PNG (dado do levantamento anterior), incomum em câmera e comum em gerador de imagem.
6. A favor: as cenas existem. O caminhão de outra foto do mesmo estilo (gal-23) aparece igual numa foto comum do Wikicomman (gal-21). O mais provável é foto real refeita por IA, não cena inventada.
7. Mesmo assim, o detalhe não é confiável para um guia que se apresenta como documental. Recomendo trocar todas.
8. Trocas, Diego Delso, CC BY-SA 4.0, 8688 × 5792, vistas só em miniatura: wrack1 → DD 35 (motos, com partículas na água); wrack3 → DD 05 (rodas e peças); wrack5 → DD 26 (mergulhador ao lado do casco).
9. wrack2 → gal-21 (caminhão, Wikicomman). wrack6 (locomotiva) → sem foto do Delso conhecida; ver "Thistlegorm train parts", já em `v1/leves-c`.
10. Não tirei nenhuma, só a wrack4 da abertura. Decisão do Alberto.

## Falta saber
- O CSS da abertura está no Webflow, não no repositório: usei a medida de 13/12 (até 1380 × 560). A folga acima cobre alturas diferentes, mas vale olhar um celular real.
- Nas fotos servidas pelo Worker, a Home não mostra crédito embaixo da foto (já é assim com as outras, como K'gari). O crédito completo está no guia e no mapa.
- A foto tem 1500 px: em tela de alta densidade no computador fica um pouco mole. Não há maior no Commons.
