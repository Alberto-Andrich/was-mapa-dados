# Fotos dos livros fora do Webflow (preparado em 24/12/2026)

Nada foi aplicado: sem commit, sem gravação no Webflow, sem publicação. Tudo o que segue foi lido do site pela API, em 24/12.

## O que se descobriu
| Lugar | De onde vem a foto hoje | O que muda |
|---|---|---|
| **Página do livro** (modelo `64deae254b5dc28b3180422c`) | Capa (`img-thumb-1x1-600x600`) e `foto-1` a `foto-4`. **Nunca leu `foto-do-card-livre`**: os 24 livros sem capa já estão no ar sem foto nenhuma, e os 20 novos também ficariam, mesmo com a foto no Webflow | Quadro novo, só para quem tem o campo novo |
| **Imagem de compartilhamento** | A mesma capa; vazia nos livros sem capa | Capa ou campo novo |
| **Biblioteca** (`64deae254b5dc28b3180426b`), 8 estantes | `foto-do-card-livre`; depois o mosaico troca pela capa | Atributo `data-foto` e script |
| **Perfis**, "Para ler" (`6b0837c0a87db1ef502abea0`) | O card não tem imagem; ela só vem do mosaico (`wasmos47.json`), que não tem os 20 | Atributos e o mesmo script |
| Worker, `livros-bib-1.json` e `livros-perfil-1.json` (complemento da Biblioteca, livros nos perfis de aventureiros e reportagens) | `foto-do-card-livre`, depois a capa | `worker-index.patch` |
| Worker, `livros-home-1.json` (home) | Só livro com capa | Nada |
| Busca do site | Lê a imagem de compartilhamento | Nada: entra sozinha |
| "Para ler" dos Destinos (`6b0837c91c01a8c7356ac753`) | Igual aos perfis | Nada: nenhum dos 20 está ligado a destino. Se ligar, repetir o passo 6 no link `f0f19c7a-6cd7-cea4-207e-aa578e3baae7` |

## Arquivos
- `v1/livros/livro-foto-1.0.0.css`: quadro da foto na página do livro.
- `v1/livros/livros-foto-1.0.0.js`: foto nos cards.
- `ferramentas/livros/fotos-lancamento.txt`: as 20 fotos.
- `ferramentas/livros/troca-foto-worker.py`: troca o campo no JSON gerado.
- `ferramentas/livros/worker-index.patch` e `teste-worker-foto.mjs`.
- `ferramentas/livros/teste-pagina/`: teste local da página e dos cards.

A proporção da foto vai no fim do endereço (`...-1600.webp?f=3x2`). O estilo lê isso e reserva o espaço certo antes de a foto chegar.

## Aplicar, nesta ordem
Site `5c8fb586e1e6032286bcf1ef`. Coleção dos livros: `64deae254b5dc28b318043cb`. (NÃO TESTADO) = a API deve aceitar, mas ninguém gravou assim neste site.

### 1. Repositório
```
cd /home/claude/was-mapa-dados
git apply ferramentas/livros/worker-index.patch
grep -v '^#' ferramentas/livros/fotos-lancamento.txt | grep . >> ferramentas/fotos-leves/commons-capas-2.txt
```
Antes do segundo comando, ver se `commons-capas-2.txt` termina com quebra de linha. Commit e push. O workflow "Fotos leves" baixa as fotos (19; EbonAtoll já existe) e faz o commit dele.

### 2. Olhar as fotos
`git pull` e `python3 -B ferramentas/livros/troca-foto-worker.py --lista`. Mostra medida, quadro e quanto fica de fora. Nenhuma pode dizer FALTA BAIXAR. **Abrir as 20**: ninguém as viu ainda.
Trocar uma foto é trocar em dois lugares: `livros_lancamento_2026_12_24.py` e `fotos-lancamento.txt`. Se os dois não baterem, o script para.

### 3. Campo novo
`data_cms_tool` > `create_collection_static_field`:
`{"type":"PlainText","displayName":"Foto de compartilhamento Worker","isRequired":false,"helpText":"Só livro SEM capa. Endereço v1/leves-h do Worker, com ?f=proporção. Se o livro ganhar capa, esvaziar."}`
Conferir o slug `foto-de-compartilhamento-worker` (o mesmo de Destinos e das séries). Anotar o id: `CAMPO`.

### 4. Quadro na página do livro
Página `64deae254b5dc28b3180422c`. É essencial entrar **antes** da frase (`lv-lead`): o estilo depende dessa ordem.
1. `data_element_builder`, `creation_position: "before"`, parent = `87c2cfa8-ae06-1cba-84a2-817da5b04886`, com `return_element_info`:
`{"type":"DivBlock","set_attributes":{"attributes":[{"name":"data-lv","value":"foto-worker"}]},"children":[{"type":"DOM","set_dom_config":{"dom_tag":"img"}},{"type":"Paragraph","set_style":{"style_names":["dw-cap"]},"set_text":{"text":"legenda"}}]}`
2. `set_settings`. `{C}` = `"source_type":"cms","collection_id":"64deae254b5dc28b318043cb"`:
   - DivBlock, `attributes`: `[{"name_static":"data-lv","value_static":"foto-worker"},{"name_static":"data-foto","value_binding":{{C},"field_id":"CAMPO"}}]`
   - img, `attributes` (NÃO TESTADO em `src`): `[{"name_static":"src","value_binding":{{C},"field_id":"CAMPO"}},{"name_static":"alt","value_binding":{{C},"field_id":"324d732a417136c9e73ae6ea3696516f"}}]`
   - Paragraph, chave `text`, `binding`: `{{C},"field_id":"324d732a417136c9e73ae6ea3696516f"}` (Créditos do mosaico)
3. Ler de volta com `get_settings`.

Plano B, se o `src` não aceitar: deixar a img só com `alt` e pôr no fim do footer da página
`<script>(function(){var f=document.querySelector('[data-lv="foto-worker"]'),u=f&&f.getAttribute('data-foto');if(/^https:/.test(u||''))f.querySelector('img').src=u})()</script>`

### 5. Head do modelo do livro
`data_scripts_tool` > `set_page_freeform_code`, página `64deae254b5dc28b3180422c`, location `head`. Troca a única linha de hoje por estas três:
```html
<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;img-thumb-1x1-600x600&quot;,&quot;type&quot;:&quot;ImageRef&quot;\} }}{{wf {&quot;path&quot;:&quot;foto-de-compartilhamento-worker&quot;,&quot;type&quot;:&quot;PlainText&quot;\} }}">
<style id="was-livro-foto">[data-lv="foto-worker"]:not([data-foto^="https://"]){display:none!important}</style>
<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/livro-foto-1.0.0.css" integrity="sha384-YLKjO7mORxfGAnoAvvJVE4MVSqvqT3fwOD9Zl+so6OiTHWi8vFUxnbNcBBkPkaB2" crossorigin="anonymous">
```
Os dois campos juntos na mesma etiqueta (NÃO TESTADO): como só um deles está preenchido, sai um endereço só, e os livros com capa ficam com o mesmo texto de hoje. A linha `<style>` fica na página de propósito: esconde o quadro nos livros antigos mesmo se o Worker falhar.
Plano B: deixar a linha antiga e acrescentar outra `og:image` só com o campo novo.

### 6. Cards
`set_settings`, chave `attributes`, em cada link. **A chave troca a lista inteira**, por isso os dois atributos de hoje vão junto:
`[{"name_static":"data-href","value_binding":{{C},"field_id":"40e9207c4bda7420bd53eda40337a4bf"}},{"name_static":"data-livro","value_binding":{{C},"field_id":"de5c8355fcda02c1dfca725c2aaac1e6"}},{"name_static":"data-foto","value_binding":{{C},"field_id":"CAMPO"}}]`

Biblioteca, página `64deae254b5dc28b3180426b`:

| Estante | Link do card |
|---|---|
| Oceanos (tem livro novo) | `9161053d-8e63-3338-df02-6753d2ee4544` |
| Polos (tem livro novo) | `17044bf2-9610-c572-9534-09fe785b6647` |
| Montanhas (tem livro novo) | `ac44102c-a5b3-eab5-f44d-22b73359bd1d` |
| Sertão (tem livro novo) | `9f1d65f8-4103-e01b-12e6-9b34b634d07e` |
| Autores da casa | `37c19f17-9c0d-abaa-7093-41a6d875b4b7` |
| Aviação | `fc3986fc-7d84-4111-2cfe-1c2d2f629a63` |
| Ciência e natureza | `9acc46c3-9a66-0590-fdf9-bd041edbf703` |
| Desertos | `3d37d0f5-3dff-c107-a650-fb481cda4bdf` |

As quatro últimas não têm livro novo; podem ficar para depois.

Perfis, página `6b0837c0a87db1ef502abea0`, link `3c038cfc-d2c5-1cef-c823-764512ace328`: a mesma lista e mais o crédito, `{"name_static":"data-foto-cred","value_binding":{{C},"field_id":"cb5db964ae165fd91fe7aa844fc56821"}}`.

Script, com `data_scripts_tool`:
- `register_hosted_script`: `display_name` `livrosfoto`, `version` `1.0.0`, `hosted_location` `https://was-mapa-dados.albertoandrich.workers.dev/v1/livros/livros-foto-1.0.0.js`, `integrity_hash` `sha384-RavbweKXQFdgr+2G4Uqyu3D+jipVCswQQ1SPSFKAd+M++ysNZvw4RZ5Jv9GmdCdf`
- `add_page_script`, `footer`, nas duas páginas acima. Não usar `set_page_scripts`: apaga os outros.

### 7. Livros
1. `python3 -B ferramentas/livros/livros_lancamento_2026_12_24.py criar-pt`
2. `python3 -B ferramentas/livros/troca-foto-worker.py /tmp/livros-criar-pt.json /tmp/livros-criar-pt-worker.json` e criar os 20 com o arquivo **-worker**.
3. `ids.json` só com o id: `{"slug":{"id":"..."}}`, **sem** `foto`.
4. `criar-linguas ids.json`, depois a troca: `... /tmp/livros-criar-linguas.json /tmp/livros-criar-linguas-worker.json`. Enviar o **-worker**. Para a fila é igual.
5. Seguir com os exploradores (passo 4 de `LEIA-lancamento-2026-12-24.md`). Os passos 1 a 3 daquela receita ficam trocados por estes.

O script tira `foto-do-card-livre`, põe o endereço do Worker e escreve em `creditos-do-mosaico` a legenda da página (descrição e crédito, nas 4 línguas).

### 8. Publicar só o espelho e conferir
- `/indicacoes-de-literatura/438-days`, `/the-wager` (em pé e pequena) e `/longitude`, nos dois temas, computador e celular.
- No código-fonte: um `og:image` só, com um endereço só. Conferir também num livro com capa (`20-hrs-40-min`), que tem de estar como antes.
- Biblioteca, estante Montanhas, e o perfil de George Mallory: foto e crédito nos cards.
- `/v1/cms/livros-bib-1.json?l=pt`: `f` dos novos termina em `-800.webp?f=...`. A cópia guardada demora uns 10 minutos e a primeira visita ainda recebe a velha.

Card quadrado que cortar mal: corrigir com a ferramenta Reenquadrar (pelo nome do arquivo).

## Desfazer
- **Head do livro:** voltar à única linha de antes: `<meta property="og:image" content="{{wf {&quot;path&quot;:&quot;img-thumb-1x1-600x600&quot;,&quot;type&quot;:&quot;ImageRef&quot;\} }}">`
- **Quadro:** apagar o DivBlock criado no passo 4. Fazer junto com o head: sem o estilo, o quadro vazio aparece nos livros antigos.
- **Cards:** `remove_page_script` nas duas páginas. Os atributos podem ficar; para tirar, regravar só `data-href` e `data-livro`.
- **Worker:** `git apply -R ferramentas/livros/worker-index.patch` e push.
- **Campo:** pode ficar. Não apagar enquanto o head o usar.

## Regra para depois
Livro com o campo novo mostra a foto **no lugar** da capa. Se um deles ganhar capa, esvaziar o campo; senão a capa não aparece e o endereço de compartilhamento sai colado em dois.
Os 24 livros antigos sem capa podem ganhar foto na página do mesmo jeito: basta preencher o campo e `creditos-do-mosaico`.

## Quadrado vermelho do cabeçalho
A página do livro **não tem** o quadrado: abre com o título direto (conferido na árvore do modelo; o dossiê dos ícones diz o mesmo, na seção 4). Por isso os 20 não precisam de ícone. A página Biblioteca tem quadrado e ícone próprio. Há um ícone de reserva, `v1/icones-cabecalho/literatura-1.svg`, mas pôr o quadrado na página do livro muda o desenho de todos os livros: só com pedido do Alberto.

## Testes feitos (locais)
- `node ferramentas/livros/teste-worker-foto.mjs`: livros antigos com resposta igual nas 12 combinações de rota e língua; o novo recebe a foto.
- `python3 -B ferramentas/livros/teste-pagina/teste.py`: página do livro em 1366, 820 e 390 px, claro e escuro, foto larga, em pé, pequena e normal; livros antigos comparados ponto a ponto; cards; foto que falta.
- Limite: a página local usa as classes, o embed e os scripts reais, mas não o menu, o rodapé, os scripts gerais do site nem o Webflow de verdade. Só a foto do atol é a verdadeira; as outras são substitutas na medida.
