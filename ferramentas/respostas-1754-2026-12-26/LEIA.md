# Respostas do Alberto, 26/12/2026, 17h54: filas prontas (nada gravado)
Texto de partida: último backup de 26/12 de cada lote + trocas do lote já gravado (`comum.py`). Tudo nas 4 línguas.

| Fila | Itens | O que muda |
|---|---|---|
| `/tmp/fila-privada-2026-12-26.json` (**fora do repositório**, coleção Aventureiros) | 16 (40 trocas) | Arthur Simões e Celso Cavallini: só o ano de nascimento, na caixa, no texto, na linha do tempo e no `birthDate`. Marco Brotto: sai o nome da noiva; o pedido de casamento fica. Waldemar: saem onde mora, a casa e o hábito semanal; ficam formação e primeiras escaladas |
| `../cms/fila/respostas-1754-aventureiros.json` | 12 (24 trocas) | Al Andrich (3 por língua) e Alexandre Socci (1): "viagem pela Passagem Noroeste". Waldemar (2): a frase do Everest e a fonte nos créditos |
| `../cms/fila/respostas-1754-livros.json` | 8 | Mundo por Terra e O Mundo ao Lado: `telefone-para-informacoes` vai como `null`. O e-mail não é tocado |
| `../cms/fila/respostas-1754-aventureiros-campos-antigos.json` | 4 | OPCIONAL. Al Andrich, `texto-de-apresentacao` e `-rtf`, com a mesma troca. São campos antigos, que o site não deve mostrar |

## Ordem (revista na segunda leitura: ver `SEGUNDA-LEITURA.md`)
Cada fila: `gravar.py` em teste, `confere_trava.py`, gravar só com PODE GRAVAR.
1. `respostas-1754-reservada.json`: é a fila privada no modo reservado, que não mostra o que sai (`../cms/RESERVADA.md`). A privada nunca vai pelo `gravar.py`.
2. Só depois `respostas-1754-aventureiros.json`, **inclusive o teste**: o teste já guarda cópia do texto do CMS. Fora de ordem, `confere_trava.py` responde NÃO GRAVE.
3. `respostas-1754-livros.json`. O `gravar.py` não confere campo `null`: ler um item depois e olhar se a página esconde o rótulo do telefone vazio.
4. Remontar: `python3 -B monta.py <privada>` e `python3 -B monta_reservada.py <privada>`. A privada não sai de nenhum dos dois: se ela se perder, vale a reservada.

Teste feito em simulação, com os backups: privada, depois as públicas, todas PODE GRAVAR; etiquetas HTML iguais e JSON válido.

## Frase do Everest
Fonte aberta em 26/12/2026: [Himalayan Database, EVER92308](https://himalayan-database.climbing-history.org/expedition/EVER92308/1992). Michel Vincent: cume em 7/10/1992, cidadania "France". A segunda leitura leu a página inteira. A frase não fala de local de nascimento. A versão de `aventureiros-e/PERGUNTAS.md` falava, com base numa carta de leitor, e por isso não foi usada.

## Falta: reportagem Rota Polar (`/world/polar-route`)
É página fixa, fora do CMS, e não há cópia do texto no repositório. O endereço oficial mostra a contagem e o espelho recusa leitura automática. Quem tiver o Webflow lê a página e aplica a mesma troca em "travessia da Passagem Noroeste". As frases sobre Amundsen, Franklin e Rasmussen não mudam.
Do que se conhece (índice da busca), a descrição da página diz "cruzaram". Proposta:
- pt: Em 2022, Beto Pandiani e Igor Bely viajaram pela Passagem Noroeste no Igloo, um catamarã aberto, sem motor, de Tuktoyaktuk a Arctic Bay. Rota, mapas e o filme.
- en: In 2022, Beto Pandiani and Igor Bely journeyed through the Northwest Passage in Igloo, an open, engineless catamaran, from Tuktoyaktuk to Arctic Bay.
- es: En 2022, Beto Pandiani e Igor Bely viajaron por el Paso del Noroeste en el Igloo, un catamarán abierto sin motor, de Tuktoyaktuk a Arctic Bay. Ruta y película.
- fr: En 2022, Beto Pandiani et Igor Bely ont voyagé par le passage du Nord-Ouest sur l’Igloo, catamaran ouvert sans moteur, de Tuktoyaktuk à Arctic Bay.

## Visto fora do pedido (não mexi)
- **Mapa do perfil do Waldemar** (`v1/mini/mini-mapa-aventureiros-v1.js`, `v2` e `v3`, ponto Marumbi): ainda conta o hábito dele, nas 4 línguas. Sem uma versão nova, a decisão fica pela metade. Texto proposto: pt "A serra perto de Curitiba onde ele começou a escalar."; en "The range near Curitiba where he began climbing."; es "La sierra cercana a Curitiba donde empezó a escalar."; fr "La chaîne de montagnes proche de Curitiba où il a commencé à grimper."
- "Cruzaram" ou "atravessaram a Passagem Noroeste", sobre a Rota Polar: `v1/mapa-expedicoes-was.json`, `rotas-indice.json`, `mapa-rotas.json`, `globo-tempo-dados.json`, `linha-do-tempo-detalhes.json`; no CMS, a descrição do livro Rota Polar e a `descricao-seo` do Beto Pandiani.
- Cartão da Rota Polar no perfil do Socci: "A travessia do Ártico canadense". Não é a expressão combinada; ficou.
