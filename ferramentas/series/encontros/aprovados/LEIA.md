# Encontros: 9 histórias no molde (27/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. As 4 primeiras têm o sim do Alberto. **As 5 últimas esperam o sim dele**; para deixar uma de fora, tirar o nome de `PRONTAS`, em `molde/gera.py`.

| Caso | Endereço | Foto de abertura |
|---|---|---|
| Sacagawea e Cameahwait | /encounters/sacagawea-cameahwait | pronta (Russell, 1918) |
| Goss e Dinelli | /encounters/goss-dinelli-southern-ocean | pronta (avião Orion, 2010) |
| Guillaumet e Juan García | /encounters/guillaumet-juan-garcia | pronta (Laguna del Diamante) |
| Crowther e Afala | /encounters/crowther-afala-abeokuta | pronta |
| Cambridge Bay | /encounters/cambridge-bay-igloo-fraternidade | provisória, da casa: Beto e Igor. Trocar pela do encontro, se aparecer |
| Tupaia | /encounters/tupaia-turanganui-uawa | pronta (desenho dele, 1769) |
| Gagarin | /encounters/gagarin-smelovka-potato-field | **pedir** (Gagarin Capsule.jpg) |
| Flinders e Baudin | /encounters/flinders-baudin-encounter-bay | pronta (carta de Flinders, 1814) |
| Ibn Battuta | /encounters/ibn-battuta-al-bushri-brothers | **pedir** (Atlas Catalão, 1375) |

Sem a foto, a página sai sem imagem e nada quebra.

## Arquivos
- `historias/*.py`: texto, SEO, cartão, fontes, mapa e imagens, nas 4 línguas. `ler/*.md`: para ler (gerado).
- `confere.py`: regras. `CONFERENCIA.md`: o que fechou e o que não.
- `fotos/consultas-1.txt` e `lista-leves-1.txt`: já rodaram. `fotos/consultas-2.txt` (15 buscas) e `lista-leves-2.txt` (5 arquivos: 3 novos e 2 que só tinham a versão de 1.600).
- `molde/gera.py`, `textos.py`, `entra.js`, `teste.py`: geram `v1-novos/series/encontros/` e `molde/webflow.json`.
- `molde/porteiro/corpos.js` e `teste.mjs`: proposta para o Worker, testada (15 de 15, de novo em 27/12 com as 9).
- `molde/icone-encontros-PROPOSTA.svg` (e `-ALTERNATIVA`): **esperam o sim do Alberto**.

## Reportagem ou coleção: comparação
1. **Peso no Webflow.** Sobreviventes guarda o texto inteiro no CMS, 4 vezes por história. No modelo da reportagem ele fica no Worker.
2. **Endereço.** Na reportagem, cada texto pede uma página fixa; 36 histórias seriam 36 páginas. A coleção dá o endereço, as 4 línguas e o mapa do site sozinha.
3. **Corrigir um texto.** No CMS é gravar 4 itens e publicar o site. No Worker é subir 4 arquivos.
4. **Busca.** Os dois entregam o texto no código da página no domínio oficial. No espelho, o do Worker depende de script.
5. **Risco.** Sobreviventes já está no ar e testado. O caminho do Worker para séries é novo.

**Recomendo o texto no Worker, com uma coleção leve:** só endereço, título, SEO, cartão e foto, sem o campo `corpo`. A entrada também vem do Worker, sem lista do CMS.

## Passos
1. **Fotos.** Se `ferramentas/buscar-commons/consultas.txt` estiver livre, copiar `fotos/consultas-2.txt` para lá; juntar `fotos/lista-leves-2.txt` a `ferramentas/fotos-leves/commons-capas-2.txt`. Subir.
2. Abrir as duas imagens novas (Gagarin e Ibn Battuta), conferir texto alternativo, autor e licença e pôr `pendente` como `False`. Se a foto tiver menos de 1.600 de largura, o `confere.py` diz o número certo para `w`.
   Foto da casa: em `foto`, usar `casa` com o caminho dentro de `v1/`, sem o tamanho; a legenda leva o crédito inteiro e não sai a ligação para o Commons.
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
8. Registrar em `ENTRADAS-NO-SITE.md`, menu e índice da busca. A faixa da home espera 9 histórias no ar.

**Mudou no molde (27/12, segunda leitura):** aceita foto da casa; usa a foto de 960 ou só a de 1.600 quando não há a de 800; "Mais Encontros" mostra as três histórias seguintes, para todas receberem ligação.

## Conferido no molde
`gera.py` diz OK: ligações existem e levam a língua certa, etiquetas fechadas, dados estruturados válidos, sem travessão. Página local com o tema de verdade (1.1.45), em 390 e 1200, claro e escuro, pt e fr: menor contraste 5,2; nada sai da tela. As cores do Webflow foram imitadas: falta olhar no espelho. **As 5 histórias novas passaram nos programas, mas ninguém as olhou ainda na tela**; `gera.py --teste` faz as páginas.

## Desfazer
Tirar `SERIES` de `worker/corpos.js`; coleção e página em rascunho. Os arquivos podem ficar.
