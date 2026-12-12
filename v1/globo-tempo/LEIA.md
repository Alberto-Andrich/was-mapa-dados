# Globo do Tempo

Modo "Tempo" do Mapa da aventura (pedido do Alberto, 12/12/2026).

- O mapa vira globo e mostra as rotas e os fatos da Linha do tempo até o ano escolhido na régua.
- Só existe em globo: não há modo plano.
- O botão "Mapa" volta ao Mapa da aventura normal, na projeção em que a pessoa estava.

## Arquivos

| Arquivo | O que é |
|---|---|
| `globo-tempo-1.0.0.js` | Script do modo. Entra na página do mapa depois do `mapa-aventura-vNN.js` e usa `window.__wasmapa`. |
| `globo-tempo-dados.json` | Os 376 itens da Linha do tempo que têm lugar (292 rotas e 84 pontos), nas 4 línguas. |

O arquivo de dados é gerado por `ferramentas/globo_tempo.py`. Rode o gerador de novo sempre que a Linha do tempo ou as rotas mudarem.

## Entradas

- O botão "Tempo", acima do botão "Globo" do mapa.
- A URL `/mundo-was/mapa-da-aventura?modo=tempo`.
  - Com `&fato=<id>`, abre já no fato.
  - Com `&ano=<ano>`, abre já no ano.
- A Linha do tempo leva até ele a partir das fichas que têm rota ou lugar.

## Como desfazer

- Tire a tag `<script>` do Globo do Tempo da página do mapa no Webflow.
- O código do mapa não foi alterado.
- O backup anterior está no ramo `backup/pre-globo-tempo-2026-12-12` e no zip em `_BACKUPS CLAUDE AI` no Mac.

## 2026-12-12 — Linha do tempo 1.8.5
- Novo arquivo `v1/linha-do-tempo/linha-do-tempo-1.8.5.js` (o 1.8.4 não foi alterado).
- Única mudança: nas fichas dos 376 fatos que têm rota ou ponto no mapa, um link "Ver no Globo do Tempo" (PT/EN/ES/FR) que abre `/mundo-was/mapa-da-aventura?modo=tempo&fato=<id>`.
- Como desfazer: no Webflow, voltar a tag `<script>` da Linha do tempo para `linha-do-tempo-1.8.4.js`.

## 2026-12-12 — Globo do Tempo 1.0.1
- Esconde o tutorial do Mapa da aventura enquanto o modo Tempo está aberto (antes ele cobria o globo quando se chegava pela Linha do tempo). Ao sair do modo, o tutorial volta a valer normalmente.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.0.0.js`.

## 2026-12-12 — Globo do Tempo 1.1.0 (pedidos do Alberto às 02h09)
- Legenda no alto do globo com o fato mais importante do momento ("Agora no globo"); muda ao assistir e ao arrastar a régua; tocar nela abre a história.
- Rota desenhada do início ao fim, com um ponto branco na ponta, quando se escolhe um fato (e, ao assistir, a rota da legenda).
- Nomes dos fatos no globo (os da época escolhida; no celular, só os mais importantes para não poluir). Tocar no nome abre a história.
- Toque mais fácil: área de toque invisível larga em volta de cada rota e ponto; se o toque pega várias rotas, aparece uma lista "Qual destas histórias?".
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.0.1.js`.
- Ajustes da 1.1.0 feitos nos testes: no celular a ficha ocupa no máximo 34% da altura e o globo enquadra a rota acima dela; ao chegar pela Linha do tempo, o aviso "Carregando" aparece na hora e o tutorial do mapa fica fechado; as rotas do mapa normal continuam escondidas mesmo se o mapa as religar; o modo não abre duas vezes.
- No espelho desde 12/12/2026 ~03h (Brasília). Site oficial não foi tocado.

## 2026-12-12 — Globo do Tempo 1.1.1
- Régua: o rótulo "1500 a.C." (e o "2000", na outra ponta) ficava metade fora do quadro; agora as pontas se alinham para dentro.
- Desfazer: no rodapé da página do mapa, voltar para `globo-tempo-1.1.0.js`.
