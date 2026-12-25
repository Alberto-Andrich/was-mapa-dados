# Decisões do Alberto, 25/12/2026, 19h37: pronto para aplicar
Nada foi gravado, publicado nem mudado em `worker/` ou `v1/`. Tudo o que vai ao ar está nesta pasta e na fila `ferramentas/cms/fila/historias-liberadas-2026-12-25.json`.

| Decisão | O que muda | Onde |
|---|---|---|
| 1. Três histórias saem | Um Amigo na Fronteira, Caiaque vs Lava e As Aparências Enganam (`escoltado-no-iemen`) levam à página da série, na mesma língua | porteiro, CMS, busca |
| 2. Três histórias entram | De Volta às Origens da Terra, Onça-pintada e Nos Trilhos da Vida, com os textos novos (`historias/TEXTOS.md`) | fila do CMS, entrada 1.0.2, histórias 1.0.3 |
| 3. Ícone do Facebook sai | rodapé e dados estruturados no domínio oficial; no espelho, o menu novo esconde o ícone | porteiro, menu 3.59 |
| 4. /world/itineraries escondida | leva a Rotas e caminhos | porteiro, menu 3.59, busca |
| 5. Guias no Google | mecanismo pronto, **desligado** | porteiro |

## Passo a passo
**A. Arquivos (git).** Copiar:
- `historias/entrada-1.0.2.js`, `entrada-1.0.2.json` e `historia-1.0.3.js` para `v1/uma-foto/`; `menu/menu-3.59.js` para `v1/menu/`
- `busca/gerar_indice.py` por cima de `ferramentas/busca/gerar_indice.py` (muda só a linha `EXCL`)
- `porteiro/porteiro.js` por cima de `worker/porteiro.js`. Antes: `cmp worker/porteiro.js ferramentas/decisoes-2026-12-25/porteiro/porteiro-antes.js`. Se for diferente, alguém mexeu: rodar `python3 -B ferramentas/decisoes-2026-12-25/porteiro/monta.py` (parte do `worker/` atual) e os testes de novo.
- `testes/h1_teste.mjs` por cima de `ferramentas/robos/h1_teste.mjs` (o antigo passa a dar 9 falhas esperadas)

Depois de subir: conferir o teaser nas 4 línguas (`ferramentas/cms/ver-oficial.sh`) e abrir os arquivos novos no Worker.

**B. CMS, 3 histórias que entram** (uma fila por vez).
1. `gravar.py` com a fila em modo **teste** (só lê e guarda o backup).
2. `python3 ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/historias-liberadas-2026-12-25.json <backup .json.gz>`
3. Só com **PODE GRAVAR**, rodar em modo gravar. O script sai do rascunho nas 4 línguas.

O `gravar.py` não lê `antes_esperado`; a trava é o passo 2. O texto antigo foi refeito do site de maio e bate, pelo SHA-256, com o que o CMS tinha na exportação de 25/12 em 19 de 20 campos. No campo `historia` de De Volta às Origens não consegui refazer a marcação exata: lá só há o SHA-256, que trava do mesmo jeito.

**C. CMS, 3 histórias que saem.** Passar para rascunho, nas 4 línguas, os itens de `historias/fora-itens.json`, guardando o estado de cada um, como nos 29 textos antigos. Nada se apaga. O id de Um Amigo na Fronteira saiu por eliminação: conferir o slug. Isso tira as três também do espelho e das páginas de autor de lá.

**D. Webflow, só trocar números de versão.**
| Onde | De | Para |
|---|---|---|
| rodapé do site | `menu-3.58.js` | `menu-3.59.js` |
| rodapé da página 64deae254b5dc28b31804315 | `entrada-1.0.1.js` | `entrada-1.0.2.js` |
| rodapé do modelo 64deae254b5dc28b3180422a | `historia-1.0.2.js` | `historia-1.0.3.js` |

Se a linha tiver `integrity`:
- entrada: `sha384-QiwnRbcVqxq/1Sk1Qe74kBJ5VbvUR+lPs5tYGDmhzYe8yHHBglFmasoe0NjZY23c`
- histórias: `sha384-WlUwhgPfgHzT9bdRPnwXuMWPXVC8lWFppeWWhKqYLGGZ8VflcZb7iVtHm7wN47YX`
- menu: `sha384-htytZe9yhlcKy+EhX1qERQ9fdzEFdTmvEfPBqzmu4awVMC4hgLaB2yeeZxkN/t4S`

Fazer B, C e D antes de publicar, para publicar uma vez só. **Não trocar a entrada antes de B:** o cartão novo abriria o texto velho.

**E. Busca.** Rodar "Índice da busca". Com o `EXCL` novo, as 4 páginas saem na primeira rodada, sem `forcar`. Para o resumo novo das três que entram: `forcar` = `/historias/`.

**F. Ver na tela, pelo link secreto:** /world/one-photo-one-story, as 3 histórias, /autores/arthur-simoes, /autores/alexandre-socci e o rodapé, em claro e escuro, celular e computador.

## 1. Histórias fora
O desvio 302 vale nas 4 línguas, com barra ou parâmetro. No domínio oficial, o cartão inteiro delas, com o texto antigo, também sai da página da série, das páginas de autor e do "Outras histórias" de cada história. Em qualquer outra página, sai o link. **Voltar uma:** tirar o nome de `RETIDAS` no porteiro e do `EXCL` da busca, gravar o texto certo, pôr na entrada (versão nova).

## 2. Histórias que entram
- **Onça-pintada:** a frase "Já esteve na lista dos ameaçados e hoje está na dos vulneráveis" virou "No Brasil, é classificada como vulnerável, uma das categorias de ameaça de extinção". Fonte: [ficha do ICMBio](https://www.gov.br/icmbio/pt-br/assuntos/biodiversidade/programa-de-manejo-populacional/onca-pintada/ficha-panthera-onca.pdf), categoria Vulnerável, vista no resultado da busca em 25/12/2026; não abri o PDF.
- **Nos Trilhos da Vida:** o aviso é o último parágrafo e está assinado pela WAS, para não parecer fala do autor.
- **Resumos dos 3 cartões:** são novos, escritos agora a partir dos textos. Servem também de descrição para o Google.
- **Ficou como estava (não estava na decisão):** "13 animais distintos" (13 onças ou 13 espécies?); "10 anos após o término"; "Parque Provincial La Payunia", que as fontes oficiais chamam de Reserva Provincial.

## 3. Facebook
**Achado em:** rodapé do Webflow (`a.footer-iconlink-link`). Na cópia de maio são 315 links; a de hoje não foi lida. **Não há** no teaser, no menu, nos scripts de `v1/` nem nos dados estruturados que temos guardados. O código dos dados estruturados da home não está no repositório; por isso o porteiro limpa o `sameAs` de qualquer página, se houver. Links do Facebook de outras pessoas ficam.
**Página nova:** escrever o endereço em `FACEBOOK` no porteiro. O ícone volta com ele, sem Designer. No menu, apagar a última linha (versão nova).

## 4. /world/itineraries
Vai para **/world/routes-and-trails**, e não para a página inicial: quem queria montar um roteiro encontra ali rotas no mapa, o assunto mais próximo, e a página está pronta nas 4 línguas. Vale para `/world/itineraries`, `/mundo-was/roteiros` e `/world/roteiros`. O único link achado era "Monte seu roteiro", em Destinos > Explore. Link que eu não tenha visto: no menu e no rodapé, some; no meio de um texto, passa a apontar para Rotas e caminhos.
**Voltar:** `ROTEIROS = null` no porteiro, tirar do `EXCL` e voltar o item no menu. No espelho, a página segue abrindo pelo endereço direto.

## 5. Guias no Google (desligado)
### Para o Alberto, em linguagem simples
- O site tem **503 guias**, em 4 línguas: **2.012 páginas**, cerca de **1 em cada 4** do portal (7.818 no índice da busca).
- **Guias que constam no repositório como relidos por uma pessoa: nenhum.** As marcas que você faz ficam na página "Revisão do portal", que não consegui abrir daqui. As leituras registradas nos nossos arquivos foram feitas por assistentes, e não contam.
- Se ligarmos hoje do jeito firme, **nenhum guia aparece no Google** na abertura. Quem entra no site continua vendo todos.
- **Tempo para ler os 503**, com 5 por semana por pessoa: 1 leitor, cerca de 2 anos; 5 leitores, 21 semanas; 10 leitores, 11 semanas.

| Jeito | O que o Google vê | Ganho | Risco |
|---|---|---|---|
| **Desligado** (como hoje) | tudo | mais visitas desde o início | guia com erro pode ser achado antes de alguém ler |
| **Brando** | no mapa do site, só os guias lidos; os outros ainda podem ser achados pelos links | mostra primeiro os melhores e não fecha a porta | não garante que um guia não lido fique fora |
| **Firme** | os não lidos recebem "não mostrar" | só guia lido aparece | perde as buscas por destinos, que devem ser a maior porta de entrada; depois de liberado, o guia só volta quando o Google passar de novo, o que pode levar dias ou semanas |

No jeito firme, se a espera durar meses, o Google pode deixar de seguir também os links dessas páginas ([Ahrefs, citando John Mueller, do Google](https://ahrefs.com/seo/glossary/noindex-tag)). Os guias não existiam no mapa do site antigo: não há posição a perder, só a demora para ganhar.

**Recomendação:** abrir no brando assim que houver uma primeira lista, começando pelos guias com aviso de segurança e pelos mais procurados. O firme cumpre a decisão ao pé da letra, mas só compensa com um número bom de guias lidos.

### Como ligar
1. Fazer `lista.txt`, um guia por linha. Fonte: banco da página "Revisão do portal", coleção `revisoes`, itens com `pagina` começando por `/destinations/` e `revisado_por` preenchido. Mostrar a lista ao Alberto e ter o aceite.
2. `python3 -B ferramentas/decisoes-2026-12-25/porteiro/liberar.py lista.txt worker/porteiro.js` (recusa nome que não é guia).
3. No porteiro, `GUIAS = 'brando'` ou `'firme'`. Subir. Não publica o Webflow. Para liberar mais guias, repetir o passo 2.

Travas: com a lista vazia nada liga; só vale em `/destinations/<guia>`, depois da abertura; cada nome libera as 4 línguas; a busca do próprio site não muda. **Desligar:** `GUIAS = 'desligado'`.

## Desfazer tudo
Porteiro: voltar `porteiro/porteiro-antes.js` (se nada mais mudou nele). Webflow: voltar os 3 números. CMS: gravar de volta o backup do passo B1; tirar do rascunho os 3 itens. Busca: tirar os 4 endereços do `EXCL`.

## Testes (25/12/2026, sem rede)
`MF=/tmp/mf bash ferramentas/decisoes-2026-12-25/testes/roda.sh`
| Teste | Resultado |
|---|---|
| antes e depois, 25.488 pedidos | 32 mudaram, todos das 4 páginas da decisão; 0 erros |
| cópia na borda | 14 de 14 |
| teaser, contagem, link secreto (`porteiro_teste`) | 44 de 44 |
| H1, teste de hoje com a cópia | 95 de 104: as 9 falhas são esperadas (2 de itineraries; 7 porque a página de maio tem o ícone do Facebook) |
| H1, teste ajustado | 102 de 102 |
| decisões (`decisoes_teste.mjs`, no motor real do Worker, com a página da série de maio) | 173 de 173 |
| telas (`tela_teste.py`): entrada com 10 cartões, 12 histórias, menu nas 4 línguas | tudo certo |

`ABERTURA`, a chave (`HASH`) e o teaser são os mesmos. A trava do CMS foi simulada com 8 itens: aceita o texto certo e recusa um alterado.

**Não conferido:** o site, o espelho e o CMS de hoje; a página de autor real (usei uma imitada); as fotos que só existem no Webflow; a origem de "um dos locais de maior densidade" da onça, que é a redação aprovada.
