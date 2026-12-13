# Linha do tempo no tema claro: redesenho (tema 1.1.12), 13/12/2026, 15h10

**Pedido do Alberto (14h57):** "brancão", texto que não aparecia embaixo, vários problemas.

## Antes (1.1.11), medido no espelho a 1440 px
- O palco era #fff puro e destoava do fundo da página (#efece5).
- O intervalo "1380 — 2026" (.wlt-barra b) era #e6e6e6 sobre fundo claro, ou seja, invisível.
- A régua das eras tinha segmentos #161c24, uma tira azul-escura.
- Os anéis dos pontos eram #0b0f14, escuros.
- As cores dos temas eram as do escuro. A de Polos e gelo (#dff2ff) sumia no branco.
- As barras das rotas eram pálidas.

## Depois (1.1.12), verificado no espelho
- **Palco:** #e6e2d8. O texto secundário (#4a5361) fica a 6:1 sobre ele.
- **Cores dos temas:** todas com 4,5:1 ou mais sobre o branco dos rótulos.
- **Contagens:** 186 pontos e 12 rótulos em PT a 1440 px; 89 pontos e 3 rótulos em ES a 390 px.
- **Escuro:** continua igual (palco #0b0f14, cores originais).
- **Capturas:** as de antes e depois foram feitas no navegador e vistas na sessão, mas não foram salvas em arquivo. A ferramenta não grava no repositório.

## Como desfazer
- No HEAD do site, volte as 2 primeiras linhas de `backup-webflow/tema-claro-2026-12-13/site-head-antes-1.1.12.html`.
- Publique só o espelho.
