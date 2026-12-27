# Outros lugares com a data antiga ou com "o primeiro a ver a Antártica" (27/12/2026)
**Situação em 27/12, segunda parte:** item 1 (Lazarev) na fila `perfis-antartica-2.json`; item 2 aplicado em `v1/`; mini-mapas do item 4 feitos (v148, destinos v92, aventureiros v8); item 3 e o resto do 4 em `PROXIMA-VERSAO-MAPA.md`. Os itens 5, 7 e 8 continuam abertos. A frase de 27/01 aplicada é mais curta que a sugerida aqui (ver `LEIA.md`).
A lista abaixo é a original, de antes das mudanças. Busca feita nos arquivos do repositório; nenhuma página do site foi aberta. Cópias antigas (backup, `cat` a `cat-5`, `dados-v2` a `v7`, mini-mapas velhos) têm o mesmo texto e não precisam de troca. Não conferi no ar qual versão de cada arquivo está em uso.

Datas: 27 de janeiro (28, na data comemorada na Rússia); Bransfield em 30 de janeiro, três dias depois.

## 1. Perfil de Mikhail Lazarev (CMS, `6b1ee824308ef738e3e937c3`): o mais urgente
O caso liga para ele, e ele contradiz o caso. Texto lido em `backup-webflow/exploradores-lote-a3-2026-12-13/mikhail-lazarev-{pt,en,es,fr}.json`; a abertura, o parágrafo, "Confirmado" e "Debate" estavam iguais na cópia de 22/12. Reler no CMS antes de montar a fila.

| Onde | Hoje (pt) | Sugestão (pt) |
|---|---|---|
| Abertura | "expedição russa que, em 28 de janeiro de 1820, viu pela primeira vez a borda do continente antártico" | "expedição russa apontada por muitos historiadores como a primeira a ver a borda do continente antártico, em 27 de janeiro de 1820 (28, na data comemorada na Rússia)" |
| O Mirny e a Antártica | "Em 28 de janeiro de 1820, a cerca de 69 graus sul, os dois navios viram uma imensa parede de gelo: a borda de uma plataforma presa ao continente" | "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), a cerca de 69 graus sul, os dois navios encontraram muito gelo. Para muitos historiadores, era a borda de uma plataforma presa ao continente" |
| Fato e debate | "A data de 28 de janeiro de 1820 é uma das mais discutidas" | "O fim de janeiro de 1820 é um dos momentos mais discutidos" + ligação para o caso |
| **Confirmado (erro de fato)** | "Os diários de bordo registram que, em 28 de janeiro de 1820, os navios chegaram a uma barreira de gelo contínua" | Os diários de bordo russos **não chegaram até nós** (Bulkeley). "Os relatos da expedição contam que, no fim de janeiro de 1820, os navios encontraram muito gelo perto de 69 graus sul." |
| Debate | "Dois dias depois, em 30 de janeiro" | "Três dias depois, em 30 de janeiro" |
| Número em destaque | "latitude aproximada da primeira vista do gelo continental" | "latitude aproximada do gelo visto em janeiro de 1820" |
| Linha do tempo | "Avista a borda do continente antártico em 28 de janeiro." | "Avista a borda do continente antártico em 27 de janeiro, segundo muitos historiadores (a Rússia comemora no dia 28)." |
| Legado e motivo da WAS | "um dos homens que primeiro viram", "entre os primeiros seres humanos a ver" | Certo, fica |

Nas outras línguas, as mesmas frases têm "28 January" / "Two days later", "28 de enero" / "Dos días después", "28 janvier" / "Deux jours plus tard". As fórmulas prontas estão em `monta.py`. O gerador antigo (`ferramentas/exploradores/lote-a3/lazarev.py`) tem o mesmo texto.

## 2. Neste dia, linha do tempo e globo do tempo (a mesma frase nos três)
**27 de janeiro.** A data já está certa; o verbo é que decide a disputa.
Arquivos: `v1/neste-dia/neste-dia-dados.json` (01-27, 1820), `v1/neste-dia/neste-dia-fr.json` (`781cefda`), `v1/linha-do-tempo/linha-do-tempo-detalhes.json` (`n53`, campo `x`), `v1/linha-do-tempo/linha-do-tempo-fr.json` (`3a0f6983`), `v1/globo-tempo/globo-tempo-dados.json` (`n53`). As chaves de 8 letras do francês podem depender da frase em português: conferir o gerador antes.

| | Hoje | Sugestão |
|---|---|---|
| pt | A expedição russa de Bellingshausen e Lazarev se aproxima da costa e descobre o continente antártico. | A expedição russa de Bellingshausen e Lazarev encontra o gelo que muitos historiadores consideram a primeira vista do continente antártico. |
| en | …approaches the coast and discovers the Antarctic continent. | The Russian expedition of Bellingshausen and Lazarev meets the ice that many historians regard as the first sighting of the Antarctic continent. |
| es | …se acerca a la costa y descubre el continente antártico. | La expedición rusa de Bellingshausen y Lázarev encuentra el hielo que muchos historiadores consideran la primera vista del continente antártico. |
| fr | …s’approche de la côte et découvre le continent antarctique. | L’expédition russe de Bellingshausen et Lazarev rencontre la glace que beaucoup d’historiens considèrent comme la première vue du continent antarctique. |

**30 de janeiro, Bransfield** (`n58`; francês `f0462219` e `2f12e18a`), nos mesmos arquivos: "e reivindica a descoberta da Antártica". O nosso perfil só diz que ele reivindicou a ilha Rei George. Sugestão: "…avista a península Trinity, ponta da Península Antártica, e a põe no mapa." / "and puts it on the chart" / "y la pone en el mapa" / "et la porte sur la carte".

**Textos longos** em `linha-do-tempo-detalhes.json`, campo `lx`, 4 línguas:
- `x-bellingshausen`: "Em 28 de janeiro de 1820, os russos viram uma enorme barreira de gelo" → "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), os russos viram muito gelo".
- `n48`: "Em 28 de janeiro de 1820, avistaram uma imensa barreira de gelo, hoje identificada como parte do continente antártico" → "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), avistaram um gelo que muitos historiadores identificam como a borda do continente antártico".
- `n53`, e também `v1/neste-dia/contexto/01-{pt,en,es,fr}.json` (`781cefda`): já diz que "a questão é debatida". Só "Em 27 e 28 de janeiro" → "Em 27 de janeiro (28, na data comemorada na Rússia)".
- `n227` (Lazarev) e o nascimento de Bellingshausen em 20/09: "um dos primeiros". Certos, ficam.

## 3. Mapa da aventura, ficha do explorador
Fonte: `ferramentas/mapa-exploradores/fichas/fichas.json` e `vida.json`. Saída: `v1/mapa-aventura/exploradores/exploradores-2-{4 línguas}.json` (campo `ft`; o campo `t` é o resumo do CMS) e `exploradores-vida-2-{4 línguas}.json`.
- `ft`: "Avistou a Antártida em 28 de janeiro de 1820, com Mikhail Lazarev" → "Avistou a Antártida em janeiro de 1820, com Mikhail Lazarev".
- Parada: "Costa da Antártida: primeira vista", "28 jan. 1820", "Em 28 de janeiro de 1820 os russos avistaram uma barreira de gelo sólido" → "Costa da Antártida", "27 jan. 1820", "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia) os russos avistaram muito gelo".

## 4. Mapas das páginas e mapa das rotas
- `v1/mini/mini-mapa-v147.js`, `mini-mapa-aventureiros-v7.js` e `mini-mapa-destinos-v91.js`: ponto "primeira vista do continente", "28 jan. 1820", "Em 28 de janeiro de 1820 os russos avistaram uma barreira de gelo sólido…". **Aparece no próprio perfil de Bellingshausen.** Sugestão: "à vista do continente", "27 jan. 1820" e a frase do item 3; "É considerada uma das primeiras vistas" fica. Pede versão nova do arquivo.
- `v1/mapa-paradas-v2.json` e `v1/rotas-paradas.json`: "Primeira vista do continente", "28 jan. 1820" → "À vista do continente", "27 jan. 1820".
- `v1/i18n/dados-v8-{en,es,fr}.json`: descrição da rota, "ao ponto onde avistaram a Antártica em 28 de janeiro de 1820" → "em 27 de janeiro de 1820". A frase em português é a **chave** da tradução: mudar o português na origem e a chave nas três línguas ao mesmo tempo, senão a tradução some. **Corrigido depois:** a frase é sobra dos dicionários; o texto da rota hoje é outro. Não precisa mudar.
- Desenho do mapa no perfil (`bellingshausen-mapa-pt.svg`, `-en`, `-es`; o francês usa o português): o arquivo não está no repositório. **Olhar se há "28 jan" ou "primeira vista" escrito no desenho.**

## 5. Saem do resumo ou do título do CMS: refazer depois de gravar a fila
- `v1/busca/indice.json`: título "o primeiro a ver a Antártica", 4 línguas.
- `v1/exploradores/cat-6/polos.json` e `oceanos-e-navegacao.json`: resumo "avistou pela primeira vez o continente antártico", 4 línguas (base em `ferramentas/exploradores/categorias/`).
- `v1/sugestoes/wassugestoes08.json`: o mesmo resumo, 4 línguas.
- `v1/mapa-aventura/exploradores/exploradores-2-*.json`: campo `t`.
- `ferramentas/teaser/dados/ex-{4 línguas}.json` e `ferramentas/rss/datas.json`.

## 6. Olhei e estão certos
Perfil de Nathaniel Palmer ("uma das primeiras vistas"; diz só "janeiro de 1820" para os russos); Neste dia de Palmer (21/06 e 08/08); `v1/continentes/continentes-1.0.2.js` ("Bellingshausen, Bransfield e Palmer avistam a Antártida"); guia da Península Antártica ("Primeiras vistas da península", 1820); galeria Antártica ("o continente foi avistado em 1820"); livros de Bulkeley e de Debenham.

## 7. Não deu para conferir
Reportagem Antártica (`/mundo-was/antarctica`, `/world/antarctica`): o texto não está no repositório. Procurar "28", "primeiro" e "Bellingshausen" no Webflow. Se ela disser que ele foi o primeiro, usar a frase da abertura nova do perfil.

## 8. Vi nos dois perfis e não mexi (fora do pedido)
- Títulos SEO de Bransfield têm 69 a 73 letras (o limite é 65).
- Bransfield chama William Smith de "comerciante" e, mais abaixo, de "caçador de focas"; o caso diz "capitão mercante".
- Bellingshausen, no Legado: "provou que havia terra ao redor do Polo Sul". O caso lembra que ele nunca disse ter achado o continente. "Mostrou" seria mais seguro.
