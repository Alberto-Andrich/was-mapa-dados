# Encontros: os 4 aprovados, prontos para subir (27/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub.

| Caso | Endereço | Foto de abertura |
|---|---|---|
| Sacagawea e Cameahwait | /encounters/sacagawea-cameahwait | pedir (Russell, 1918) |
| Goss e Dinelli | /encounters/goss-dinelli-southern-ocean | pedir (avião Orion) |
| Guillaumet e Juan García | /encounters/guillaumet-juan-garcia | pedir (Laguna del Diamante) |
| Crowther e Afala | /encounters/crowther-afala-abeokuta | **já temos** |

## Arquivos
- `historias/*.py`: texto, SEO, cartão, fontes, mapa e imagens, nas 4 línguas. `ler/*.md`: para ler (gerado).
- `confere.py`: regras. `CONFERENCIA.md`: o que fechou e o que não.
- `fotos/consultas-1.txt` (10 buscas) e `fotos/lista-leves-1.txt` (4 arquivos com o nome visto no Commons).
- `molde/gera.py`, `textos.py`, `entra.js`, `teste.py`: geram `v1-novos/series/encontros/` e `molde/webflow.json`.
- `molde/porteiro/corpos.js` e `teste.mjs`: proposta para o Worker, testada (15 de 15).
- `molde/icone-encontros-PROPOSTA.svg` (e `-ALTERNATIVA`): **esperam o sim do Alberto**.

## Reportagem ou coleção: comparação
1. **Peso no Webflow.** Sobreviventes guarda o texto inteiro no CMS, 4 vezes por história. No modelo da reportagem ele fica no Worker.
2. **Endereço.** Na reportagem, cada texto pede uma página fixa; 36 histórias seriam 36 páginas. A coleção dá o endereço, as 4 línguas e o mapa do site sozinha.
3. **Corrigir um texto.** No CMS é gravar 4 itens e publicar o site. No Worker é subir 4 arquivos.
4. **Busca.** Os dois entregam o texto no código da página no domínio oficial. No espelho, o do Worker depende de script.
5. **Risco.** Sobreviventes já está no ar e testado. O caminho do Worker para séries é novo.

**Recomendo o texto no Worker, com uma coleção leve:** só endereço, título, SEO, cartão e foto, sem o campo `corpo`. A entrada também vem do Worker, sem lista do CMS.

## Passos
1. **Fotos.** Se `ferramentas/buscar-commons/consultas.txt` estiver livre, copiar `fotos/consultas-1.txt` para lá; juntar `fotos/lista-leves-1.txt` a `ferramentas/fotos-leves/commons-capas-2.txt`. Subir.
2. Ver as imagens. Em cada história: trocar `@LIC` ou `@AUTOR` da legenda pelo que o Commons diz (com o marcador, a foto não entra) e pôr `pendente` como `False`.
3. `DATA` em `molde/gera.py` = dia da publicação. Depois:
```
python3 -B ferramentas/series/encontros/aprovados/confere.py
python3 -B ferramentas/series/encontros/aprovados/molde/gera.py --teste   # tem de dizer OK
```
`--teste` faz páginas locais em `molde/teste/` (claro e escuro). Não subir essa pasta.
4. Copiar `v1-novos/series/encontros/` para `v1/series/encontros/`, o ícone aprovado para `v1/series/icone-encontros-1.svg`, e subir.
5. Comparar `molde/porteiro/corpos.js` com `worker/corpos.js` (pode ter mudado), rodar `MF=<pasta com miniflare> node ferramentas/series/encontros/aprovados/molde/porteiro/teste.mjs` e copiar.
6. Webflow, por `molde/webflow.json`: criar a coleção Encontros (`encounters`) com 7 campos de texto; no modelo, só cabeçalho (com ícone) e rodapé, e o `head` e o `footer`; página de entrada `encounters` do mesmo jeito; os itens, 4 línguas. **Conferir** que o cabeçalho do modelo é `header.pg-avex-section`: é onde o texto entra. NÃO TESTADO: se a página de entrada e a coleção podem ter o mesmo endereço, como em /survivors.
7. Publicar só o espelho e olhar: entrada e 2 histórias, claro e escuro, celular e computador. Depois o oficial.
8. Registrar em `ENTRADAS-NO-SITE.md`, menu e índice da busca. A faixa da home espera 9 histórias.

As 5 do outro assistente entram pondo o nome em `PRONTAS`, no `gera.py`, depois do sim do Alberto. Elas precisam do campo `foto`, no formato das daqui.

## Conferido no molde
`gera.py` diz OK: ligações existem e levam a língua certa, etiquetas fechadas, dados estruturados válidos, sem travessão. Página local com o tema de verdade (1.1.45), em 390 e 1200, claro e escuro, pt e fr: menor contraste 5,2; nada sai da tela. As cores do Webflow foram imitadas: falta olhar no espelho.

## Desfazer
Tirar `SERIES` de `worker/corpos.js`; coleção e página em rascunho. Os arquivos podem ficar.
