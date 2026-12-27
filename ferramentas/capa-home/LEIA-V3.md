# Capa v3 da home (27/12/2026)

Imagem parada do Mapa da aventura, refeita com os dados atuais. Nada foi publicado nem trocado no Webflow.

- Gerador: `python3 ferramentas/capa-home/capa_v3.py` (precisa de `cairocffi`, `opencv`, `Pillow`). Com `--previa`, grava só em `/home/claude/w80/capa-v3/`.
- Arquivos: `v1/home/mapa-capa-v3-{480,960,1600,2400}.webp`, `v1/home/mapa-capa-v3-og-1200.jpg`, `v1/home/capa-mapa-1.1.2.js`.
- sha384 do js: `sha384-dt3KZQdqNXJOxde5qf2soOsP76DjAEeksDPMtjfr1vZQxSno+6R173Wngh9AxhDP`
- Comparação v2/v3: `/home/claude/w80/capa-v3/comparacao-2400.jpg` e `comparacao-480.png`.

## O que mudou da v2
- Dados que o `mapa-aventura-v111.js` lê (rotas-v3, camadas2-v4, mergulho-trekking-v4, fauna-ativ-v6, baleias-v2, cavernas-v6, naufragios-v3, vulcoes-v4, cumes-v5, destaques-v5).
- Camadas que a v2 não tinha: guias de destino (pino branco de miolo vermelho), castelos-v5 e expedições da WAS-v3. Exploradores e áreas protegidas continuam fora.
- Mesma largura, altura, escala e proporção. A janela subiu 38 px (em 2400): topo de 78,1° N para cerca de 84° N, para caber a Terra de Francisco José. Em troca, a borda de baixo passou de 77,5° S para 72,6° S: a Antártida aparece mais estreita.
- Raleio: os símbolos das camadas antigas também foram raleados onde se cobriam. 402 símbolos na versão grande, 95 deles guias (dos 509). Na de 480, símbolos maiores e em menor número (334, 71 guias).
- Ajustes no script: `SOB` (camadas), `GMIN`/`GMAX`/`GVAZ` (guias), `VAZIOS` (regiões onde entram todos os que cabem), `BASE_S` (altura da janela).

## Como aplicar (home)
A capa é o 1º Code Embed depois de WAS-MENU-MasterDIV. O script `capa-mapa` (registro wascapamapaw) foi tirado da home em 21/12, e o `capa-mapa-1.1.2.js` só serve se alguém quiser voltar a esse caminho.
1. Publicar os arquivos no Worker e conferir se respondem 200.
2. Code Embed da capa: na linha do `<img>`, trocar `mapa-capa-v2-` por `mapa-capa-v3-` (5 vezes: src e 4 no srcset). O texto e o alt não mudam.
3. Código do head da home: a mesma troca no `<link rel="preload" as="image">` (5 vezes). Fazer junto com o passo 2, senão o navegador baixa as duas imagens.
Desfazer: trocar `v3` por `v2` nos mesmos dois lugares. Os arquivos da v2 continuam no ar.

## Texto e alt
Ficam no Code Embed (pt no HTML, en/es/fr no script do embed), não no js nem na imagem.
- Alt: continua certo.
- "Mais de 500 lugares de aventura": continua certo.
- "Quase 300 rotas": o arquivo atual tem 301. O certo seria "Mais de 300 rotas" (e o equivalente em en/es/fr). Não foi mudado.

## Outras peças que usam a v2 (só lista, pela cópia do repositório)
- og:image da home, de /contact/report-an-error e da página em-breve-k7x27 (Webflow; cópia de 22/12).
- `worker/porteiro.js`: `FOTO_PADRAO`, a foto das páginas sem imagem de compartilhamento.
- `worker/teaser-html.js`: og:image, primaryImageOfPage e preloads (1600 e 2400) do teaser.
- `v1/teaser/teaser-3.1.19.js`: `CAPA`, a primeira foto do teaser (1600 e 2400). `ferramentas/teaser/head-3.1.2.html`: preloads.
- `v1/busca/indice.json`: 2 páginas com a og v2.
- `ferramentas/brevo-2026-12-26/modelo/gerar.py` e `abertura-{pt,en,es,fr}.html`: newsletter de abertura.
