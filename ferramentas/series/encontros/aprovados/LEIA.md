# Encontros: 15 histórias no molde (27/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. As 4 primeiras têm o sim do Alberto. **As outras 11 esperam o sim dele.** Nenhuma está sem foto.

**Escolher quantas entram.** Em `molde/gera.py`, a lista `PRONTAS` tem uma história por linha, na ordem da entrada. Pôr `#` na frente tira a história de tudo: entrada, "Mais Encontros", `webflow.json` e rascunho. Para abrir só com as 9 primeiras, sem mexer na lista: `gera.py --teste --quantas=9`. Testado com 9 e com 15.

| Caso | Endereço (/encounters/...) | Foto de abertura |
|---|---|---|
| Sacagawea e Cameahwait | sacagawea-cameahwait | Russell, 1918 |
| Goss e Dinelli | goss-dinelli-southern-ocean | avião Orion, 2010 |
| Cambridge Bay | cambridge-bay-igloo-fraternidade | Beto e Igor, do Alberto. **Trocar** pela do encontro, se aparecer |
| Guillaumet e Juan García | guillaumet-juan-garcia | Laguna del Diamante |
| Tupaia | tupaia-turanganui-uawa | desenho dele, 1769 |
| Crowther e Afala | crowther-afala-abeokuta | Crowther, 1873 |
| Gagarin | gagarin-smelovka-potato-field | cápsula da Vostok 1. Só 800 x 600 |
| Flinders e Baudin | flinders-baudin-encounter-bay | a baía hoje |
| Ibn Battuta | ibn-battuta-al-bushri-brothers | Atlas Catalão, c. 1375 |
| Fram e Terra Nova | fram-terra-nova-bay-of-whales | o Fram, 1911 |
| Lincoln Hall | lincoln-hall-everest-2006 | face norte do Everest |
| Rondon e os Nambikwara | rondon-nambikwara-juruena | cachoeira em Mato Grosso, 1914. **Melhorar:** rio Juruena ou linha do telégrafo |
| Apollo e Soyuz | apollo-soyuz-handshake | retrato de Leonov, 1974. **Melhorar:** aperto de mão ou brinde, da NASA |
| Mackenzie e Vancouver | mackenzie-vancouver-dean-channel | o Discovery nas rochas, 1792. Só 900 de largura |
| Speke e Baker | speke-baker-gondokoro | Cataratas Ripon, 1913. **Melhorar:** os homens e mulheres da caravana |

## O mapa (27/12, noite)
Cada história tem um mapa interativo da WAS, um só, entre o fim do texto e o quadro das dúvidas. Nenhum mapa desenhado.
- **Onde mudar:** `mapas.py` (pontos, rotas, legenda e textos nas 4 línguas). `molde/rotas.json` guarda as rotas tiradas do mini-mapa v150. Os pontos vão dentro da própria página, no `data-mm` da figura.
- **O que desenha:** `v1/mini/mini-mapa-reportagens-v8.js`, que já existe e tem 0,4 MB. Não foi preciso criar a v151 (3,2 MB). Para trocar por um mais novo: `MINI` em `molde/gera.py`.
- **No Webflow não entra linha nova.** `encontros-1.0.0.js` baixa o mini-mapa quando a pessoa chega perto dele, no oficial e no espelho. **Não pôr** no modelo outro `mini-mapa` nem o `espera-1.0.1.js`: a altura já está guardada em `encontros-1.0.0.css`.
- **Se não abrir:** aviso e botão para o Mapa da aventura.
- **Rotas (7 histórias):** Cambridge Bay, Guillaumet, Sacagawea, Gagarin, Ibn Battuta, Fram e Terra Nova, Speke e Baker. As outras só têm pontos, porque as fontes não dão o caminho.
- **Lugar aproximado diz que é:** resgate de Dinelli, posto Cerro Negro, Osogun, Fuzhou, crista do Everest, rio Elba. **Rondon:** só a nascente do Juruena, como referência, e a cidade de Diamantino; nenhuma aldeia. **Cambridge Bay:** o segundo encontro não tem ponto.
- **A decidir:** no perfil de Henri Guillaumet, o mapa põe o lugar onde ele foi achado em -33,95, -69,30; aqui, o Cerro Negro está em -34,2158, -69,35. Falta medir o ponto certo e igualar os dois.

## Arquivos
- `historias/*.py`: texto, SEO, cartão, fontes, pontos e imagens, nas 4 línguas. `mapas.py`: o mapa de cada uma. `ler/*.md`: para ler (gerado).
- `confere.py`: regras. `CONFERENCIA.md`: o que fechou e o que não.
- `fotos/`: as listas 1 e 2 já rodaram. **`consultas-3.txt` (15 buscas) falta rodar**: é para melhorar fotos, não impede nada. Não há `lista-leves-3.txt`: nenhum nome novo certo.
- `molde/gera.py`, `textos.py`, `entra.js`, `teste.py`: geram `v1-novos/series/encontros/` e `molde/webflow.json`.
- `molde/porteiro/corpos.js` e `teste.mjs`: proposta para o Worker, testada (15 de 15, de novo em 27/12 com as 15 histórias).
- `molde/icone-encontros-PROPOSTA.svg` (e `-ALTERNATIVA`): **esperam o sim do Alberto**.

## Reportagem ou coleção: comparação
1. **Peso no Webflow.** Sobreviventes guarda o texto inteiro no CMS, 4 vezes por história. No modelo da reportagem ele fica no Worker.
2. **Endereço.** Na reportagem, cada texto pede uma página fixa; 36 histórias seriam 36 páginas. A coleção dá o endereço, as 4 línguas e o mapa do site sozinha.
3. **Corrigir um texto.** No CMS é gravar 4 itens e publicar o site. No Worker é subir 4 arquivos.
4. **Busca.** Os dois entregam o texto no código da página no domínio oficial. No espelho, o do Worker depende de script.
5. **Risco.** Sobreviventes já está no ar e testado. O caminho do Worker para séries é novo.

**Recomendo o texto no Worker, com uma coleção leve:** só endereço, título, SEO, cartão e foto, sem o campo `corpo`. A entrada também vem do Worker, sem lista do CMS.

## Passos
1. **Fotos melhores (se quiser).** Se `ferramentas/buscar-commons/consultas.txt` estiver livre, copiar `fotos/consultas-3.txt` para lá e subir.
2. Trocar uma foto: no campo `foto` da história, `arquivo` e `chave` do Commons, legenda com autor e licença, alt e `pendente` como `False`. O `confere.py` diz a chave e a largura (`w`) erradas. Foto que já está no site: usar `casa` com o caminho dentro de `v1/`, sem o tamanho; a legenda leva o crédito inteiro. Foto em pé: `alta` como `True`.
3. `DATA` em `molde/gera.py` = dia da publicação. Depois:
```
python3 -B ferramentas/series/encontros/aprovados/confere.py
python3 -B ferramentas/series/encontros/aprovados/molde/gera.py --teste   # tem de dizer OK
```
`--teste` faz páginas locais em `molde/teste/` (claro e escuro). Não subir essa pasta.
4. Copiar `v1-novos/series/encontros/` para `v1/series/encontros/`, o ícone aprovado para `v1/series/icone-encontros-1.svg`, e subir.
5. Comparar `molde/porteiro/corpos.js` com `worker/corpos.js` (pode ter mudado), rodar `MF=<pasta com miniflare> node ferramentas/series/encontros/aprovados/molde/porteiro/teste.mjs` e copiar.
6. Webflow, por `molde/webflow.json`: criar a coleção Encontros (`encounters`) com 7 campos de texto; no modelo, só cabeçalho (com ícone) e rodapé, e o `head` e o `footer` (uma linha cada; o mapa vem junto); página de entrada `encounters` do mesmo jeito; os itens, 4 línguas. **Conferir** que o cabeçalho do modelo é `header.pg-avex-section`: é onde o texto entra. NÃO TESTADO: se a página de entrada e a coleção podem ter o mesmo endereço, como em /survivors.
7. Publicar só o espelho e olhar: entrada e 2 histórias, claro e escuro, celular e computador. **Olhar os 15 mapas**, com atenção a Fram (globo do Polo Sul), Goss e Ibn Battuta (abrem no plano) e Cambridge Bay (duas rotas). Depois o oficial.
8. Registrar em `ENTRADAS-NO-SITE.md`, menu e índice da busca. A faixa da home espera 9 histórias no ar.

**Mudou no molde (27/12, segunda leitura):** aceita foto da casa; usa a foto de 960 ou só a de 1.600 quando não há a de 800; "Mais Encontros" mostra as três histórias seguintes, para todas receberem ligação.

## Conferido no molde
`gera.py` diz OK: ligações existem e levam a língua certa, etiquetas fechadas, dados estruturados válidos, sem travessão. Página local com o tema de verdade (1.1.45), em 390 e 1200, claro e escuro, pt e fr: menor contraste 5,2; nada sai da tela. As cores do Webflow foram imitadas: falta olhar no espelho. A entrada e quatro histórias já foram vistas na tela; as outras, não. **Nenhum dos 15 mapas foi visto na tela**: conferi os dados, o código das rotas e um desenho simples das vistas. `gera.py --teste` faz as páginas, já com o mapa (precisa de rede).

## Desfazer
Tirar `SERIES` de `worker/corpos.js`; coleção e página em rascunho. Os arquivos podem ficar.
