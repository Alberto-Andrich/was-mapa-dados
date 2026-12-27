# Segunda leitura (26/12/2026), por quem não escreveu
## Veredito: PODE APLICAR
Vale para os scripts, os dados, as imagens, as 5 filas e os textos fixos da Rota Polar e da home. Duas ressalvas:
- **World by Land (48 legendas fixas):** falta ler os nós no Webflow; não há cópia da página aqui.
- **Filas:** foram testadas contra um CMS de mentira. Só gravar se a trava disser PODE GRAVAR com o CMS de verdade.

## O que mudei
1. **Igor Bely sempre com WAS** (`regra.py`, `monta_v1.py`). A opção `--somar-rota-polar`, que somava também o Socci, saiu; a regra do Igor agora é fixa. Mudaram 4 arquivos: `wasmos6-2.json`, `wasreportagenshome-1.1.11.js`, `linha-do-tempo-1.10.2.js` e `waslegendas-1.0.27.js`. O sha384 deles é outro: usar só a tabela abaixo.
2. **Legendas traduzidas da Rota Polar:** arquivo novo `i18n-novos/legendas/world_polar-route-2.json`, com 46 créditos do Igor. Vai para `i18n/legendas/`, não para `v1/`.
3. `monta_v1.py` apagava as imagens de `v1-novos/` e não tinha de onde refazer; agora guarda as que já estão lá.
4. `testes_v1.py` passou a conferir as 17 legendas verdadeiras da Rota Polar, os endereços chamados e o Igor na linha do tempo.
5. `LEIA.md`: i18n na ordem, rodapé dos Aventureiros, teaser e a pergunta do Socci.
As 5 filas e `paginas-estaticas.json` foram refeitas com a regra nova e saíram idênticas.

## O que conferi
- **16 arquivos contra a versão que sai**, com programa próprio. JSON campo a campo: só muda o crédito. Em `wasmos6-2.json` também entram o francês (138 mosaicos, mesmas fotos e mesmo crédito da Biblioteca) e "Belly" vira "Bely". `node --check` certo em todos os `.js`.
- **Endereços:** cada `.js` novo chama o `.json` novo certo; nada aponta para arquivo que não exista.
- **Cadeia:** `perfil-livros` 1.0.7, `perfil-livros-explorador` 1.0.5, `reportagem-livros` 1.0.4 e `bib-complemento` 1.0.4 chamam `wasmosaicolivros-1.2.51.js`. Carregam sem `integrity`: não há hash interno para acertar.
- **Línguas:** e, and, y, et certos nos mosaicos, nas filas e nos textos fixos. Nenhum "Belly" e nenhum "/ WAS /" no meio nos arquivos novos.
- **Navegador local, 4 línguas:** legendas, cartões, livros, home, linha do tempo (só a função do crédito) e infográficos, sem erro. As legendas da Rota Polar funcionam com o texto de hoje, com o novo e com o antigo.
- **Filas:** 88 itens-língua, 172 trocas. Cada "antes" existe uma vez, só o crédito muda, repetir é recusado e texto mexido é recusado. "acervo de Roy Rudnick e Michelle Weiss / Mundo por Terra / WAS" mantido.
- **Infográficos:** as 80 imagens têm o tamanho das publicadas; nas 40 grandes, a diferença fica só na área do crédito. Li 6 inteiras e mais 17 recortes: legível, nada cortado. No "Igloo por dentro" em português e espanhol, "WAS." cai sozinho numa terceira linha; é só estética.
- **`paginas-estaticas.json`:** 17 legendas × 4 línguas com o mesmo autor, as mesmas datas e o crédito certo; mais 1 da home.

## Tabela final (sha384 recalculado nesta leitura)
| Novo | Sai | Onde | sha384 |
|---|---|---|---|
| `v1/legendas/wascredcards-14.json` | wascredcards-13.json | waslegendas | `sha384-7obSfWZZgVkGlHiJ/o7lV7irqp8TrrCswyYLVj2PGbwmpYXEFgmKdnHSY9qkYQqt` |
| `v1/legendas/waslegendas-1.0.27.js` | waslegendas-1.0.26.js | script registrado waslegendas (site) | `sha384-V+DyIY2Dj9RRx/EDqOERtWIdwE55POeJXLmS1iDcgWAK0IVv/KX15roYwJPsMLT7` |
| `v1/livros/wasmos50.json` | wasmos49.json | wasmosaicolivros-1.2.51.js | `sha384-q+AQqTnBDW/8TegQVV7+OICQjkdrrSZU6eP9zdGm8EIIEBWkGTa+pLaLJzy3Nmjo` |
| `v1/livros/wasmosaicolivros-1.2.51.js` | wasmosaicolivros-1.2.50.js | script registrado wasmosaicolivros (Biblioteca, Grandes exploradores, Destinos, Rota Polar) | `sha384-hKhB796UmiJTtOqj4zew6nAQcWV2UTxBoYCnQxxm43eLDS4FjavDl81Dzm3TRmEU` |
| `v1/livros/wasmos6-2.json` | wasmos6.json | wasmosaicolivros-1.2.5.js | `sha384-ITXW44PKY+/Q+8zZBdiYJivhwm6cMBoOe2fCBL3DmFt9wpNxgmMjM/UVIpIrj4qD` |
| `v1/livros/wasmosaicolivros-1.2.5.js` | wasmosaicolivros-1.2.4.js | livros-home (home) | `sha384-okASSsFpOww9AI+/U7Wr39ciVyBan5jfnsGBklau4tb6SyZzWZQT3DGLZ5HwXdTn` |
| `v1/home/livros-home-1.0.4.js` | livros-home-1.0.3.js | home, rodapé, <script id="was-livros-home-js"> | `sha384-7zDq+WpYLr8tT0bos9PNn+2wpWhnNWMJ+5KQq1nzXd/w/7TfJ4k3ZFRRu/C8vrva` |
| `v1/livros/perfil-livros-1.0.7.js` | perfil-livros-1.0.6.js | modelo Aventureiros, rodapé | `sha384-8DVU9H+e/+CjdBA3hyw2KBQOT+2MU6hfwl6Mg+PSogLcL1wd24GRIgEBihhSHCR7` |
| `v1/livros/perfil-livros-explorador-1.0.5.js` | perfil-livros-explorador-1.0.4.js | modelo Grandes exploradores, rodapé | `sha384-yVmnEZzI+0QkQMnYMSOpKTwX/fbIqdFH3PQd/tvAFc2gilLURSJJNHEIjcZY74Mt` |
| `v1/livros/reportagem-livros-1.0.4.js` | reportagem-livros-1.0.3.js | script registrado reportagemlivros (Rota Polar) | `sha384-3HdkB/Y0J4wIwWDP2qaOw0BO3R683gfT1ctvvXHTdn22OtrW/9ErxYka4qJyT5H5` |
| `v1/biblioteca/bib-complemento-1.0.4.js` | bib-complemento-1.0.3.js | script registrado bibcomplemento (Biblioteca) | `sha384-zPlsNcN0yz0ewNa+Bf4od3lQg1utpsSlwq5Lte9xCOzs6zEMCk9bSb2tcY++spdT` |
| `v1/site/wasmosaico-1.0.9.js` | wasmosaico-1.0.8.js | home, elemento 33052793-ae7c-236c-2a26-1f9da0f724f6 | `sha384-ODmKwM/dWZ9R9wsY/4U8FSQkn5kcuDfjaR1Nvfyr0XgpHwSU0w/lwGXQkaL80Ar4` |
| `v1/home/wasreportagenshome-1.1.11.js` | wasreportagenshome-1.1.10.js | home, script registrado wasreportagenshome (faixa hoje oculta atrás do rodízio) | `sha384-YKolXJSBwIr3rAAKLcLD5gQc92ygutBQW367KyKQbKMX7WRXVGuKiZ0/jBRmZ8zB` |
| `v1/linha-do-tempo/linha-do-tempo-1.10.2.js` | linha-do-tempo-1.10.1.js | home, embed 5dc554ad-87d5-9c37-ce6e-cb8e1a700152 (F='linha-do-tempo-...js') | `sha384-jEkcbSUcYNS3MHEy8Sr+kxC9rYjxP/OobyNRL1o9JaHJEtvOVCAPjEfxFH1q9cH+` |
| `v1/infograficos/infograficos-1.0.1.js` | infograficos-1.0.0.js | script registrado wasinfograficos (Rota Polar e World by Land) | `sha384-t6oKujgo7S7ieJ1XTdVzD5ZniYSyyTjxskUF0mz6bikbYmKdS+6Fle5ySkSMHfkZ` |
| `v1/teaser/teaser-3.1.20.js` | teaser-3.1.19.js | OPCIONAL: teaser, sai do ar em 31/12 | `sha384-wdKcnhP/UDq5AmZVkut2Yuq1Bh74+PcVzPvTxDvIlmHF5guHat0W9eR5hXwMhFoJ` |
| `i18n/legendas/world_polar-route-2.json` | world_polar-route.json (fica no ar) | chamado pela waslegendas 1.0.27 | `sha384-dJjO5QIZzL2B9CQzKIuaX0IQWmKP0QNxkoPztWiyIzb3AyOdxASKpfVaMd/h3NJX` |

## Ordem de aplicação
1. Copiar `v1-novos/` para `v1/` e `i18n-novos/legendas/` para `i18n/legendas/`. Subir e esperar 200.
2. Trocar `waslegendas` primeiro; depois as outras linhas de script. Antes, conferir se a versão no ar é a da coluna "Sai".
   **Rodapé do modelo Aventureiros:** trocar só o endereço e o `integrity` do `perfil-livros`. A linha `<style>.av2-sub{...padding-inline:20px}` e o mini-mapa ficam.
3. Gravar as 5 filas: `gravar.py` em teste, `confere_trava.py`, gravar só com PODE GRAVAR.
4. Trocar os textos fixos: 17 da Rota Polar, 1 da home e, depois de ler os nós, 48 de World by Land. Só depois da `waslegendas` 1.0.27: com a 1.0.26, a legenda que vem em português ficaria sem tradução.
5. Publicar o espelho; olhar claro, escuro e celular. Depois o oficial e o índice da busca.
6. Teaser, opcional: exige também gerar de novo `worker/teaser-html.js`, que chama a 3.1.19. Sai do ar em 31/12; eu deixaria como está.

## Perguntar ao Alberto
Alexandre Socci segue sem WAS em 3 lugares: livros da home ("/ Rota Polar", 5), legendas traduzidas da Rota Polar (12, que na tela seguem o português, já com WAS) e um cartão ("/ Green Pixel"). Pôr a WAS também neles?

## Não conferido
O site e o CMS de hoje, a tela nos temas claro e escuro, o teaser na tela e as imagens em aparelho de verdade.
