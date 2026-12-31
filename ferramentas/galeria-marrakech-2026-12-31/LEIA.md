# Galeria "Um dia em Marrakech" (31/12/2026)
**ATENÇÃO, CONTA 2 J:** as partes "Aplicar no espelho" e "Desfazer" são só da Conta 1. São 10 fotos: a 3 saiu.
**PREPARADA. Nada gravado, publicado nem enviado ao git.** Só aplicar com o texto aprovado pelo Alberto. Legendas e abertura já SEM horário (pedido dele, 31/12, 13h21). A `previa.jpg` é anterior e ainda mostra horários: não usar.

Item: coleção `64deae254b5dc28b318043cd`, item `64fa1b314b92ceca3b85d581`, rascunho nunca publicado. Endereço: `/galerias/alberto-andrich-marrakech` (en, es e fr com `/en`, `/es`, `/fr`).
Modelo: galeria do Léo Papini (`galeria-corpo-1.1.0.js`). Fotos no Worker, em `v1/galerias/marrakech/`, 1600 e 960 px, JPEG (22 arquivos: 10 fotos e a capa, 2 tamanhos).

**Foto 9:** o telefone da loja já está desfocado.

## Mudar uma legenda
Editar `textos.py` (ordem pt, en, es, fr) e rodar `python3 -B monta.py <leitura do CMS>` (a leitura de 31/12, 12h49, vai no pacote: `leitura.json`). Sem horário e sem travessão.

## Aplicar no espelho
1. Copiar `galeria-marrakech-1.json` para `ferramentas/cms/fila/`. Subir junto `v1/galerias/marrakech/` e os 2 scripts novos de `v1/site/`. Esperar `bash ferramentas/cms/espera-worker.sh` dizer PRONTO e abrir uma foto `-1600.jpg` e uma `-960.jpg`: 200.
2. "CMS gravar" em **teste**; depois `python3 ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/galeria-marrakech-1.json <cópia do teste>`.
3. **Gravar** só com PODE GRAVAR. Gravar tira o item do rascunho: a próxima publicação de qualquer domínio leva a galeria. Não gravar antes do ok do Alberto.
4. Capa servida pelo Cloudflare (mesma publicação):

| Página | Sai | Entra | integrity |
|---|---|---|---|
| Galerias de fotos, head da página | `galerias-indice-cedo-1.2.0.js` | `1.3.0` | `sha384-W14pZmX1FkGBsgFQeh5INx/EX8DJH5XmcZznCyc7KQj0/VlTH8XVE9vf8BBISMYM` |
| Home, rodapé | `home-galerias-1.0.4.js` | `1.0.5` | `sha384-PmTwWDP1BjjQtVIOP8RyBUERobG6foJtizwXfsnUk+T5/H3YSBnaXwrMfmSQcqyu` |

   ATENÇÃO: o head da página Galerias mudou em 31/12 (bloco `was-galerias-1` 1.0.1). Ler o código atual e trocar só esta linha. Conferir se a Home usa mesmo o 1.0.4.
5. Publicar **só o espelho**. Olhar em pt e en, claro e escuro, celular e computador: 10 fotos, visor, legenda, crédito, "Por", cartão do guia, cartão no índice e na Home.

## Muda no CMS
`nome-da-galeria`, `descricao-rte`, `descricao-html`, `tags`, `guia-do-lugar` (guia `marrakech-high-atlas`, `6b2ce5128252e34827017d30`). Em en e es, também o `slug` (era `al-andrich-marrakech`, nunca esteve no ar). Autor, temas, copyright e capas não mudam.

## Desfazer, nesta ordem
1. `desfaz-1-galeria-marrakech-textos.json`: teste, trava, gravar.
2. `desfaz-2-galeria-marrakech-rascunho.json`: tira do ar e devolve ao rascunho. Tem de ser o último.
3. Voltar os 2 scripts ao número anterior e publicar o espelho.

## Conferido
Trava simulada nas 4 línguas; Chrome local com o script verdadeiro; JPEG sem EXIF nem GPS. **Não testado:** o modelo real (mosaico, visor, cartão do guia). O crédito vai sem "Foto:"; se o visor não puser a palavra, mudar `CRED` em `monta.py`.
