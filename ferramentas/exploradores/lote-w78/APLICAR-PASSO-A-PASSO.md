# Lote W78: aplicar, passo a passo (25/12/2026)
Niède Guidon (`niede-guidon`) e Keish (`keish-skookum-jim`). Para a conversa principal. Nada daqui foi enviado, gravado no Webflow nem publicado.
Tudo na raiz do repositório, com `python3 -B`. Seguir a ordem: cada passo usa o anterior.

| O quê | Id |
|---|---|
| Site | `5c8fb586e1e6032286bcf1ef` |
| Coleção Exploradores | `6b0837c0a87db1ef502abe95` |
| Coleção Destinos | `6b0837c81c01a8c7356ac72e` |
| Coleção Livros | `64deae254b5dc28b318043cb` |
| Línguas | pt `64deae2f4b5dc28b318084c2`, en `6b084c5316d65d07bf2c66dc`, es `6b084c5316d65d07bf2c66dd`, fr `6b0db0cbbd280a2da6c9d11f` |
| Modelo Grandes exploradores | `6b0837c0a87db1ef502abea0` |
| Índice Grandes exploradores | `6b06eba4a94eb08bc36d10e3` |

## Antes: a licença das fotos
O Commons não abriu para o assistente (as 4 páginas deram erro). Autor e licença são os que o site já usa em outras páginas, não uma leitura nova. Abrir as 4 e comparar:
| Página no Commons | Tem de dizer |
|---|---|
| https://commons.wikimedia.org/wiki/File:Parque_Nacional_da_Serra_da_Capivara_(31729564913).jpg | Ministério da Cultura, CC BY 2.0. Ver se cita o fotógrafo: a foto vizinha da mesma série (31729373313) diz "Foto: Janine Moraes/MinC" |
| https://commons.wikimedia.org/wiki/File:Parque_nacional_serra_da_capivara-THIAGO_CAMPI-03.jpg | Thiago Campi, CC BY-SA 4.0 |
| https://commons.wikimedia.org/wiki/File:Chilkoot_Trail_Summit.jpg | Alec Knowles, CC BY-SA 3.0 |
| https://commons.wikimedia.org/wiki/File:ChilkootPass_steps.jpg | George G. Cantwell, domínio público |

Se algo mudar: corrigir `FOT` em `comum.py`, rodar `montar.py` e depois `eventos.py`. Nada de retrato de Guidon: não há um com identificação segura (não usar as 2 fotos do Senado).

## 1. Data
`publicado_em` está em 25/12/2026, 18h00 e 18h01 (`guidon.py`, `keish.py`), e `data` em `lote.json` está em 2026-12-25. Se for ao ar em outro dia, trocar os três e rodar:
```
python3 -B ferramentas/exploradores/lote-w78/montar.py
```
A data também entra no nome da base (`base-<data>-w78.json`). Abaixo, ela aparece como 2026-12-25.

## 2. Primeiro envio ao GitHub
```
git pull
bash ferramentas/envia.sh "Exploradores W78: mapas, scripts 1.0.3 e lote" ferramentas/exploradores/lote-w78 ferramentas/cms/fila/exploradores-w78-1.json v1/exploradores/categorias-exploradores-1.0.3.js v1/exploradores/catgaleria-1.0.3.js v1/exploradores/mapas/niede-guidon-mapa-{pt,en,es,fr}.svg v1/exploradores/mapas/keish-skookum-jim-mapa-{pt,en,es,fr}.svg
bash ferramentas/cms/espera-worker.sh
```
As 4 fotos já estão em `v1/leves-h` (1600 e 800). A fila ainda tem marcadores `ID:`: não disparar.

## 3. Criar os 2 itens no CMS, em rascunho
Ler antes se os endereços ainda estão livres na coleção. Depois `data_cms_tool` > `create_collection_items`, coleção `6b0837c0a87db1ef502abe95`, `isDraft: true`, `cmsLocaleIds` com as 4 línguas, `fieldData` só com nome e slug (`criar-lote-w78.json`):
- `{"name":"Niède Guidon","slug":"niede-guidon"}`
- `{"name":"Keish (Skookum Jim)","slug":"keish-skookum-jim"}`

Com os ids devolvidos, criar `ferramentas/exploradores/lote-w78/ids.json`:
```
{"niede-guidon":{"id":"ID_DE_24_LETRAS"},"keish-skookum-jim":{"id":"ID_DE_24_LETRAS"}}
```

## 4. Pôr os ids (cria a pasta cat-5)
```
python3 -B ferramentas/exploradores/lote-w78/montar.py ids ferramentas/exploradores/lote-w78/ids.json
```
Tem de aparecer: Ciência 59, Desertos 53, Sertão 24, e as outras 9 iguais à cat-4 (Aviação 23, Cavernas 12, Espaço 15, Heróis 25, Montanhas 42, Oceanos 79, Polos 56, Rios 24, Selvas 24). Cria:
- `v1/exploradores/cat-5/` (12 arquivos) e `ferramentas/exploradores/categorias/base-2026-12-25-w78.json` (308 registros)
- `ferramentas/cms/fila/exploradores-w78-1.json` com ids (8 itens) e `exploradores-w78-1-lugares-ler.json` (8 leituras)

**Não rodar mais `montar.py` sem `ids` depois disto:** ele devolve os marcadores à fila. Se rodar, repetir este passo.
**Se outro lote de exploradores entrar antes deste:** `BASE0` em `montar.py` tem de apontar para a base nova. Hoje a mais nova é `base-2026-12-24-w75c.json` (306).

## 5. Segundo envio
```
bash ferramentas/envia.sh "Exploradores W78: ids, cat-5 e filas" ferramentas/exploradores/lote-w78 ferramentas/exploradores/categorias/base-2026-12-25-w78.json ferramentas/cms/fila/exploradores-w78-1.json ferramentas/cms/fila/exploradores-w78-1-lugares-ler.json v1/exploradores/cat-5
git cat-file -e origin/main:ferramentas/cms/fila/exploradores-w78-1.json && echo CHEGOU
bash ferramentas/cms/espera-worker.sh
```

## 6. Gravar os perfis
```
bash ferramentas/cms/dispara.sh exploradores-w78-1.json fim
```
8 itens, "conferido igual". Todos os campos vão pela fila: nome, slug, resumo, título e descrição de busca, categorias, categoria principal, corpo, países, ordem, kicker, foto de compartilhamento, ícone e lugares. **A gravação tira do rascunho:** a próxima publicação do site leva os dois.

Ícone: Keish usa `perereca-travessia`. Guidon usa `perereca-expedicao`, porque Ciência não tem ícone guardado no CMS. O desenho certo existe em `v1/icones-cabecalho/explorar-ciencia-1.svg`; trocar é decisão da conversa principal.

## 7. Destinos, mão dupla (Serra da Capivara e Klondike)
Ler e gravar em seguida, sem outra mudança nesses dois guias no meio.
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f 'inputs[arquivo]=ferramentas/cms/fila/exploradores-w78-1-lugares-ler.json' -f 'inputs[modo]=teste'
```
Quando terminar:
```
git pull
python3 -B ferramentas/exploradores/lote-w78/montar.py lugares
bash ferramentas/envia.sh "Exploradores W78: destinos" ferramentas/cms/fila/exploradores-w78-1-lugares.json
bash ferramentas/cms/dispara.sh exploradores-w78-1-lugares.json fim
```
NUNCA gravar o arquivo `-ler`. O campo é `exploradores-que-passaram-por-aqui`; a lista atual fica e o novo é somado.

## 8. Livros, mão dupla (pela API; os ids não estão no repositório)
Ler por slug na coleção Livros: `niede-guidon-uma-arqueologa-no-sertao`, `niede-guidon-a-arqueologa-da-humanidade`, `first-peoples-in-a-new-world`. Nas 4 línguas:
- nos 3 livros, `exploradores-ligados` = lista atual + id de Guidon;
- em Guidon, `livros-para-ler` = os 3 ids (hoje vazio).

## 9. Scripts de categoria no Webflow
Só com `cat-5` já no Worker. Ler antes os scripts de cada página. Não usar `set_page_scripts`, que troca a lista inteira.
`register_hosted_script` (versão 1.0.3), depois `remove_page_script` da antiga e `add_page_script` da nova, em `footer`.

| Script | Endereço | integrity |
|---|---|---|
| `wascatexploradores` 1.0.3 | `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/categorias-exploradores-1.0.3.js` | `sha384-YKfx/ik4yMkfh59dFe8YNqKfUlXBTQ9Ino/jipeuQIB19yf/6u3YKiQaAX5Ekwnw` |
| `wascatgaleria` 1.0.3 | `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/catgaleria-1.0.3.js` | `sha384-BLUrVdWBdaJzQGiEsr/f7yy3ciaGxOQToJ/1V5tkIBf7xwwymEhM3RW7CnGJEvjw` |

`wascatgaleria`: só no índice, `6b06eba4a94eb08bc36d10e3`. `wascatexploradores`: nas 11 páginas de categoria (ids de uma lista de 20/12; conferir o nome ao abrir):

| Página | Id |
|---|---|
| Polos | `6b06f69beba49f251069b7e9` |
| Oceanos e navegação | `6b06f69c0419854805cc699c` |
| Aviação | `6b06f69d37effe81a4904646` |
| Montanhas | `6b06f69fdfd29715e058f7eb` |
| Sertão e povos indígenas | `6b06f69f19afdea11e46b37d` |
| Ciência | `6b06f69f90b17d0290b56ca3` |
| Desertos e grandes travessias | `6b0787455aa453847bd44a5d` |
| Selvas e florestas tropicais | `6b081ca5bab11ca76b8dbcc4` |
| Rios e grandes descidas | `6b0823c962cf93e2a3744302` |
| Cavernas e mundo subterrâneo | `6b082dde062c95cfb2c69ff7` |
| Espaço e estratosfera | `6b0834a0bab11ca76b92a2d9` |

Este lote só muda Ciência, Desertos e Sertão. As outras 8 podem ficar na 1.0.2 sem erro, mas trocar todas evita versões misturadas.

## 10. Mini mapa interativo
Sem este passo, a página mostra o mapa SVG. No ar está a v139; conferir se ainda é a mais nova em `v1/mini`.
```
PYTHONPATH=ferramentas/exploradores/lote-w78 python3 -B ferramentas/mini/gerar_perfis.py 139 140 guidon keish
```
Enviar `v1/mini/mini-mapa-v140.js`, esperar o Worker e, no footer do modelo `6b0837c0a87db1ef502abea0`, ler e trocar só `mini-mapa-v139.js` por `mini-mapa-v140.js`. Se a linha tiver `integrity`, refazer com `openssl dgst -sha384 -binary v1/mini/mini-mapa-v140.js | base64 -w0`.

## 11. Publicar e olhar
Publicar como no dossiê de 25/12. Olhar 1 página de cada perfil (uma em francês), Ciência, o índice e `/destinations/serra-da-capivara-national-park`, nos temas claro e escuro, no computador e no celular. A foto principal de Keish é larga (2 por 1): ver o corte no cartão. Nenhuma foto principal tem rosto.

## 12. Linha do tempo e Neste dia (só com os perfis no ar)
```
git pull
python3 -B ferramentas/exploradores/lote-w78/aplicar-eventos.py mostrar
python3 -B ferramentas/exploradores/lote-w78/aplicar-eventos.py aplicar
python3 -B ferramentas/exploradores/lote-w78/variantes.py aplicar
cat ferramentas/exploradores/lote-w78/fotos-commons-eventos.txt >> ferramentas/fotos-leves/commons-lista.txt
bash ferramentas/envia.sh "W78: 5 fatos, link de Keish e nomes" v1/linha-do-tempo v1/neste-dia v1/globo-tempo/lugares-fatos.json v1/links/grupos.json ferramentas/fotos-leves/commons-lista.txt
```
"mostrar" tem de dizer 5 novos, mais o link de Keish em `n460` e em 16/8/1896. São arquivos de endereço fixo, que os lotes anteriores também mudaram no lugar. O aplicador não usa os campos `lugar`, `seo_t`, `seo_d` e `alt` de `eventos.json`.
Olhar por amostra: `/on-this-day#06-05-1979` e `/#lt-lt-w38`.

## 13. Mapa da aventura
Falta a linha de cada um em `ferramentas/mapa-exploradores/nascimentos.json` e a ficha em `fichas/`, com fonte e segunda leitura. Guidon: Jaú, São Paulo. Keish: perto do lago Bennett, por volta de 1855, ponto aproximado. Depois, rodar o workflow "Mapa: exploradores". Sem isso, os dois ficam fora do mapa e o log avisa.

## 14. Registro
Em `ENTRADAS-NO-SITE.md`, com a data do dia:
```
- 25/12/2026 · Grandes exploradores · Niède Guidon · /explorers/niede-guidon · perfil novo, 4 línguas, lido por segunda pessoa antes de publicar
- 25/12/2026 · Grandes exploradores · Keish (Skookum Jim) · /explorers/keish-skookum-jim · perfil novo, 4 línguas, lido por segunda pessoa antes de publicar
```

## Desfazer
- Perfis: os 2 itens de volta a `isDraft: true` e publicar. Não apagar.
- Destinos: gravar de volta `backup-webflow/cms-gravar/exploradores-w78-1-lugares-<hora>.json.gz`, não o `-ler`.
- Scripts: voltar para 1.0.2 (lê `cat-4`, que não muda). Mini mapa: v139.
- Fatos: `aplicar-eventos.py desfazer`. Nomes: tirar as 2 entradas de `v1/links/grupos.json`.
