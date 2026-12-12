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
