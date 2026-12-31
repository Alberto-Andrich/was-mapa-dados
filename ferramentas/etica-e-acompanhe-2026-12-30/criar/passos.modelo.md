# Criar "Acompanhe a WAS" (/about/follow-the-was) no espelho (30/12/2026)
**Nada foi gravado no Webflow.** Arquivo gerado por `monta.py {V}`: não editar à mão.

## O caminho escolhido
Duplicar **/trip-plan** (`{MODELO}`), que tem só menu, cabeçalho com um H1, uma seção curta, um bloco vazio e rodapé. O que fazemos (`64deae254b5dc28b318042a2`) teria muito mais coisa para apagar. A cópia guarda os mesmos ids e os textos das 4 línguas, e não traz o código da página (dossiê 20/12, item 154).
**Texto e Google:** o texto do RSS entra como texto de verdade do Webflow, traduzido por língua: sai no HTML e o Google lê sem script. Quatro embeds poriam as 4 línguas juntas em cada página, porque a API não grava embed por língua.
Só o esquema dos 4 caminhos e a caixa de copiar vêm de script. Se ele falhar, ficam o título e o texto, com o endereço do RSS por escrito.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/acompanhe/acompanhe-{V}.js` ({kbjs} bytes) | esquema e botão de copiar, 4 línguas |
| `v1/acompanhe/acompanhe-{V}.css` ({kbcss} bytes) | estilo e ícone do cabeçalho |
| `v1/icones-cabecalho/acompanhe-1.svg` | ondas de sinal, em branco |
| `linguas.py`, `textos.json` | montam o JSON das traduções (passo 6) |
| `monta.py`, `acompanhe.src.js`, `passos.modelo.md`, `teste.py` | fontes e teste |

## Passos
Em toda chamada: `session_id`, `agent_id` e `context`. Nas de `data_element_tool` e `data_element_builder`, também `siteId` = `{SITE}` e `pageId` = o id novo. O JSON abaixo é o valor de `actions`. **Trocar `ID_DA_PAGINA_NOVA` pelo id que o passo 1 devolver**, em todos os blocos.

### 0. Subir os 3 arquivos de `v1/`
Conferir que os três abrem no Worker (200) antes do passo 7. O `integrity` só vale para estes arquivos exatos.

### 1. Criar em rascunho: `data_pages_write_tool`
Pasta ABOUT = `{PASTA}`. O endereço estava livre na leitura de hoje (211 páginas).
{criar}
Conferir com `data_pages_read_tool`: `draft` = true, `publishedPath` = `/about/follow-the-was`.
{conf}

### 2. Título e SEO em en, es e fr: `data_pages_write_tool`
{seo}

### 3. Conferir a cópia: `data_element_tool`
{arv}
Têm de aparecer, com `component` = id novo: H1 `029b97b6…`, `dw-wrap` `f69bc8ee…5c8b`, abertura `…5c7b`, nota `…5c8a`, bloco `8b36b7fb…f820`. **Se algum faltar, parar.** Guardar esta resposta.

### 4. H1 em português e apagar o que sobra da cópia: `data_element_tool`
**Olhar o `pageId` antes:** com o id de /trip-plan, apagaria a página de verdade.
{troca}

### 5. Pôr o texto: `data_element_builder`
Usa classes que já existem (`dw-h2`, `dw-p`). Uma chamada só; se um elemento falhar, nada é gravado.
{corpo}

### 6. Traduzir: `data_localization_tool`
Ler o português:
{le}
Guardar a resposta inteira num arquivo e rodar `python3 -B linguas.py ID_DA_PAGINA_NOVA resposta.json > actions.json`. Sai o `actions` pronto, com 12 textos por língua (H1 e 11 do corpo), para `data_localization_tool`. O programa para se o texto em português não for exatamente o esperado. Os ids dos parágrafos só existem depois do passo 5; por isso este JSON não pode vir pronto.

### 7. Código da página: `data_scripts_tool`
{cod}

### 8. Conferir antes de publicar
`data_localization_tool`: 12 textos em cada língua, nenhum de "Se eu não voltar".
{conf4}
`data_scripts_tool`: igual ao passo 7.
{confcod}

### 9. Tirar do rascunho: `data_pages_write_tool`
A partir daqui, **qualquer publicação no oficial leva a página junto**.
{sai}

### 10. Publicar só o espelho: `data_publish_tool`
{pub}

### 11. Olhar no espelho
`/about/follow-the-was`, `/en/…`, `/es/…`, `/fr/…`, em 1440 e 390, claro e escuro: um H1; ícone das ondas; esquema antes do texto; botão "Ver como" desce até o RSS; copiar funciona; menu e rodapé iguais aos das outras.

## Depois
- **Busca:** nenhum arquivo para mudar à mão. O índice é refeito a partir do espelho e pega página nova sozinho. Uma linha em `ENTRADAS-NO-SITE.md` dispara a rodada; fazer isso só **depois** do passo 10. Na busca entram título e descrição nas 4 línguas.
- **Menu e rodapé:** nenhum link aponta para a página ainda. O botão de RSS não foi tocado.
- **Endereço do RSS:** a página mostra o do site oficial. No espelho o texto é o mesmo.

## Desfazer
- Página inteira: voltar ao rascunho e publicar o espelho (e o oficial, se já tiver ido).
{volta}
- Só o esquema: apagar as 2 linhas do rodapé da página. Só o ícone e o estilo: as 2 linhas do head (volta o ícone herdado).
- Trocar o ícone: arquivo novo `acompanhe-2.svg`, `monta.py` com versão nova e o head da página.

## Testado
`python3 -B teste.py {V} PASTA`: Chrome, 4 línguas, claro e escuro, 1440, 820, 390 e 320, mais sem script em 390. Mede contraste, rolagem lateral, cortes, H1, ids repetidos, ícone, copiar, âncora, `integrity` e o `linguas.py`.
**Atenção para quem mexer:** enquanto a página carrega, o tema troca `/about/` por `/sobre-a-was/` no endereço. O script aceita os dois.
**Não testado:** as chamadas da API, a página real, o rodapé de verdade, Safari e Firefox. O HTML foi imitado com as medidas das classes lidas do Webflow, e a letra Lato foi trocada pela Carlito.
