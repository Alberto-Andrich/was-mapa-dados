# Francês que faltava e H1 da home e do mapa (25/12/2026)
Nada aqui foi gravado no Webflow. Antes de cada gravação, reler o destino e guardar em `backup-webflow/`; parar se o texto atual for diferente do que está em `/home/claude/w76/frances/`.

Ids de língua para PÁGINAS (`localeId`): en `6b084c5316d65d07bf2c66d0`, es `6b084c5316d65d07bf2c66d1`, fr `6b0db0cbbd280a2da6c9d11a`.
Id de língua para CMS (`cmsLocaleId`): fr `6b0db0cbbd280a2da6c9d11f`. São diferentes: não trocar um pelo outro.

## 1. Histórico (4 itens)
Arquivo `historico-fr.json`, coleção `64deae254b5dc28b31804211`. Atualizar os 4 itens só em fr. Slug não muda.
Campos: name, nome-curto-bem-curto, autor, tags, texto-principal, texto-html. Autor e tags entraram porque os itens já traduzidos também os têm em francês. O subtítulo do III já estava em francês; nos outros três é vazio.

## 2. Páginas fixas: `data_localization_tool` > `update_static_content`, `localeId` fr
| Arquivo | page_id | Nós |
|---|---|---|
| `wwd-fr.json` (/about/what-we-do) | `64deae254b5dc28b318042a2` | 29 |
| `logo-fr.json` (/downloads/was-logo) | `64deae254b5dc28b3180426e` | 1 |
| `expl-fr.json` (/world/explorers-and-adventurers) | `64deae254b5dc28b3180425f` | 4 |

O conteúdo do arquivo é o valor de `nodes`. /world/itineraries não tem nó de texto: só componentes; nada a gravar.
Nomes próprios de programa (Adventure Crossroads, Ambassadors Program, WAScamp etc.) ficam herdados, como no inglês.
Com isto, o H1 francês do item 5 de `ferramentas/consertos-2026-12-25/APLICAR.md` fica resolvido. A frase dos 4 idiomas é um parágrafo novo e continua à parte.

## 3. H1 da home e do mapa
Origem: o `<h1>` está dentro de um Code Embed, igual nas 4 línguas.
| Página | page_id | Code Embed |
|---|---|---|
| Home | `64deae254b5dc28b31804160` | `0030eb9b-e6f3-38aa-f345-7cb8d1c3558f` |
| Mapa | `6b072e4ec1da4130bfc80325` | `0338ff0d-b9bf-cef1-7b5f-3aad7935d092` |

Nas duas, um script troca o H1 pela língua no navegador (home: script do próprio embed; mapa: `mapa-aventura-v99.js`). O HTML que o servidor entrega continua em português, e é isso que o índice da busca lê.
Os embeds não aparecem na leitura em inglês destas páginas, e a ferramenta de línguas só grava textos e propriedades. Por isso a proposta é tirar o H1 do embed e criar um título nativo, que tem tradução por língua.

Passos, uma página por vez, sem publicar no meio (no meio há dois H1 ou nenhum):
1. Criar o título: `data_whtml_builder`, `creation_position` = `before`, alvo = o Code Embed da tabela (pegar o par component/element com a leitura de elementos). `html` = `<h1 class="was-h1-leitor">` + texto pt de `h1-home-mapa.json` + `</h1>`; `css` = `.was-h1-leitor{position:absolute}`. O resto do estilo, que esconde o título só da vista, já vai no embed novo.
2. Reler a página, achar o id do título novo e gravar en, es e fr com `update_static_content`: texto = `<h1 class="was-h1-leitor">...</h1>`, com a etiqueta exata que a leitura devolver.
3. Trocar o código do embed por `home-embed-depois.html` / `mapa-embed-depois.html`. Mudam só duas coisas: sai a linha do H1 e entra a regra `.was-h1-leitor`. Tentar `data_element_settings_tool`: `get_settings` para ver a chave do código, depois `set_settings`. Não testei se a API aceita gravar embed. Se recusar, o Alberto cola à mão:
   - Designer, língua Português, abrir a página; Navigator (camadas, à esquerda).
   - Home: 1º HTML Embed logo abaixo de WAS-MENU-MasterDIV. Mapa: o HTML Embed que começa com `<style>.wasmapa`.
   - Clicar duas vezes, Ctrl+A, colar o arquivo "depois" inteiro, Save & Close. Não clicar em Publish.
4. Publicar no espelho e conferir no CÓDIGO-FONTE de /, /en, /es, /fr e das 4 do mapa: um H1 só, na língua certa. Ver também se nada se deslocou no alto da página, nos dois temas e no celular.

Os scripts atuais aguentam a mudança pela leitura do código: o da home só troca o que tem `data-t`; o do mapa testa se o H1 existe antes de mexer. Nenhum arquivo de v1/ muda.
Desfazer: apagar o título novo e colar de volta `*-embed-antes.html`.

## 4. Depois de publicar
Refazer o índice da busca (`forcar`) para: /, /world/adventure-map, /about/what-we-do e os 4 itens do Histórico.

## texto-html do Histórico
Não achei uso público no repositório. O gerador da busca usa a descrição da página ou, sem ela, o 1º parágrafo do corpo. Itens sem subtítulo já têm descrição em francês no índice, embora o texto-html deles esteja em português: a descrição não vem desse campo. O modelo do Histórico não está no repositório, então falta olhar no Webflow se algum elemento usa o campo.
Os outros 27 itens no ar seguem com texto-html em português dentro do fr.
