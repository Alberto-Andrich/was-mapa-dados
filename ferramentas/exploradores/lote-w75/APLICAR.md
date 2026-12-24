# Lote W75 de Grandes exploradores: como pôr no ar (24/12/2026)
8 perfis, 32 textos. Nada foi enviado, gravado nem publicado. Rodar tudo na raiz, com `python3 -B`. Coleção `6b0837c0a87db1ef502abe95`; ids em `ids.json`.

## Antes
- **Data:** `lote.json` está com `2026-12-26` (o lote 2 saiu com 25/12). Para outra data: mudar `data`, apagar `ferramentas/exploradores/categorias/base-2026-12-26-w75.json` e rodar `montar.py` e depois `montar.py ids ferramentas/exploradores/lote-w75/ids.json`.
- Mudou texto ou foto: rodar os mesmos dois comandos, nesta ordem. O primeiro põe marcadores `ID:` na fila; só o segundo a deixa pronta.
- `mini-mapa-v138.js` parte da v137, feita por outra tarefa hoje. Só ligar a v138 depois que os arquivos da v137 estiverem no Worker (`v1/mapa-aventura/mapa-*-v2/v3/v4.json`, `v1/i18n/dados-v2-*.json`).

## Ordem
1. **Enviar** (git) os arquivos da lista no fim. Nenhum arquivo já publicado em `v1/` muda. Esperar o Worker servir as fotos e os mapas.
2. **Perfis:** `bash ferramentas/cms/dispara.sh exploradores-w75-1.json fim`. 32 itens. **`gravar.py` tira do rascunho:** a próxima publicação do site leva os 8 junto.
3. **Destinos, leitura:** workflow "CMS gravar", `modo=teste`, `ferramentas/cms/fila/exploradores-w75-1-lugares-ler.json` (24 leituras, não grava). Depois `git pull`.
4. **Destinos, soma:** `montar.py lugares` cria `exploradores-w75-1-lugares.json` com a lista de hoje mais os novos. Push e `dispara.sh exploradores-w75-1-lugares.json fim`. Fazer 3 e 4 seguidos. NUNCA gravar o arquivo `-ler`.
   Alasca (Arnarulunnguaq), Istambul (Bar Sauma), Ladakh (Galwan), Manaus (Isabel), Varanasi e Xi'an (Hyecho). Dersu, Baptista e Chawla não têm guia no site.
5. **Webflow:** as trocas abaixo.
6. **Publicar só o espelho.** Conferir por amostra: Isabel em francês, Galwan, a página de Selvas, o índice e /destinations/ladakh, nos 2 temas e no celular.
7. **Links na data e nomes:** só depois dos perfis no ar, `git pull` e `python3 -B ferramentas/exploradores/lote-w75/dados_vivos.py` (mostra); com `aplicar`, grava. **Decisão de quem envia:** muda no lugar 3 JSON já publicados. O motivo está no topo do programa. Sem ele, só faltam o link de Kalpana Chawla em 1/2/2003 (Neste dia e Linha do tempo) e 10 grafias alternativas no ligador; o nome principal de cada um o ligador já lê do CMS.
8. **Mapa da aventura:** `nascimentos.json`, `fichas.json` e `vida.json` já têm os 8. Rodar o workflow "Mapa: exploradores" depois da publicação, ou esperar as 6h20. Hyecho e Baptista ficam sem ponto (só se sabe o reino ou o país).
9. **ENTRADAS-NO-SITE.md**, uma linha por perfil:
   `- 26/12/2026 · Grandes exploradores · NOME · /explorers/SLUG · perfil novo, 4 línguas, lido por segunda pessoa antes de publicar`

## Trocas no Webflow
Ler antes o que está em cada página e não usar `set_page_scripts`, que troca a lista inteira.
| Onde | Hoje | Passa a ser |
|---|---|---|
| Footer do modelo Grandes exploradores (página `6b0837c0a87db1ef502abea0`) | `/v1/mini/mini-mapa-v136.js` (ou v137) | `/v1/mini/mini-mapa-v138.js`; se houver `integrity`: `sha384-8/VE/pbMZqZMazU/dYZitrGjmhjcNjsai7FDxwdEDJH2ZdcsGQssv+STwXw8ANAx` |
| 11 páginas de categoria (ids não estão no repo: pegar na lista de páginas) | `wascatexploradores` 1.0.0 | 1.0.1: `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/categorias-exploradores-1.0.1.js`, `sha384-EzQ9lb3RZf2aupHB1fZk+14I9qJgM3oMGuTRNG0qa1w1zKw3qWQj8oYZrtW5Vf6z` |
| Índice, página `6b06eba4a94eb08bc36d10e3` | `wascatgaleria` 1.0.0 | 1.0.1: `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/catgaleria-1.0.1.js`, `sha384-EMhM2ywAkiE8jCHpcOjWGdzN+/58/AkCQ24gZWTy+bDScMJifAo4G2sbAoCTj9uo` |

`register_hosted_script` com a versão nova, depois `remove_page_script` da antiga e `add_page_script` da nova, em `footer`.
As duas versões 1.0.1 leem `v1/exploradores/cat-2/`. O próximo lote parte de `base-2026-12-26-w75.json` e precisa de `cat-3` com scripts novos, ou da decisão de regravar a pasta no lugar, como nos lotes 1 e 2.

## Desfazer
- **Perfis:** os 8 itens de volta a `isDraft: true` e publicar o espelho. Não apagar.
- **Destinos:** gravar de volta `backup-webflow/cms-gravar/exploradores-w75-1-lugares-<hora>.json.gz` (não o `-ler`).
- **Webflow:** voltar o footer e os dois scripts para a versão anterior. Os arquivos novos podem ficar.
- **Links e nomes:** `dados_vivos.py desfazer`. **Mapa:** `mapa_exploradores.py desfazer` e rodar o workflow (testado: os 3 JSON voltam iguais).

## Conferido e não conferido
- Conferido: as 16 fotos vistas; 32 textos com 4 línguas, links e tamanho de título e descrição; todos os arquivos de `v1/` citados na fila existem; soma nos destinos e `dados_vivos.py` testados em cópia; mapa gerado com os 8 em pasta de teste; páginas montadas em 1280 e 390, tamanho das fotos sem ampliar.
- Não conferido: tema claro (o teste local não o reproduziu; não há cor nova); mini mapa v138 na tela; os scripts 1.0.1 numa página real; as traduções novas de `alt`, legendas, fichas e lugares não tiveram segunda leitura.
- O recorte `hyecho-manuscrito-gandhara` foi feito da cópia de 1600 px de `Wang_wu...-7dc51fb7` (caixa 0,6 a 974,1132).

## Arquivos a enviar
```
ferramentas/exploradores/lote-w75
ferramentas/exploradores/categorias/base-2026-12-26-w75.json
ferramentas/cms/fila/exploradores-w75-1.json
ferramentas/cms/fila/exploradores-w75-1-lugares-ler.json
ferramentas/mapa-exploradores/nascimentos.json
ferramentas/mapa-exploradores/fichas/fichas.json
ferramentas/mapa-exploradores/fichas/vida.json
v1/exploradores/cat-2
v1/exploradores/categorias-exploradores-1.0.1.js
v1/exploradores/catgaleria-1.0.1.js
v1/exploradores/mapas/{arnarulunnguaq,dersu-uzala,rabban-bar-sauma,hyecho,pedro-joao-baptista,isabel-godin-des-odonais,ghulam-rassul-galwan,kalpana-chawla}-mapa-{pt,en,es,fr}.svg
v1/leves-h/hyecho-manuscrito-gandhara-1600.webp
v1/leves-h/hyecho-manuscrito-gandhara-800.webp
v1/mini/mini-mapa-v138.js
```
