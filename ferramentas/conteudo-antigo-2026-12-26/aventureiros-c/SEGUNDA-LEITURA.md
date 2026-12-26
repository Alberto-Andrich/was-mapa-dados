# Lote 12, aventureiros C: segunda leitura (26/12/2026)
Feita por quem não escreveu o lote. Nada foi gravado.

**Resultado: PODE GRAVAR.** 28 itens, 136 trocas no corpo, 4 `descricao-seo` e 4 `resumo` (Celso). Backup conferido: `backup-webflow/cms-gravar/aventureiros-c-2026-12-26-1838.json.gz`.
Todas as trocas encaixaram no texto de hoje. Do texto visível, só os créditos do Valter mudaram desde a cópia antiga (" / WAS"); nenhuma troca encosta neles. Simulei a gravação: cada trecho existe uma vez só, mapas e dados estruturados continuam válidos.

## O que mudei
1. **Carolina, Mundial de 2006:** "estava inscrita" virou "foi convocada", que é o que o jornal diz. A linha do tempo ainda dava a participação como certa; corrigida nas 4 línguas (4 trocas novas). O mapa também diz "convocada".
2. **Carolina, "nove recordes, segundo ela":** não há prova de que a conta seja dela, e outra fonte fala em 13 só sul-americanos. Ficou "vários recordes". A página lista seis.
3. **Celso, "Parques SP":** faltavam a legenda da Ilha do Cardoso, a abertura do mapa, os dez pontos do mapa, os dados estruturados, a `descricao-seo` e o `resumo` do cartão. Corrigidos nas 4 línguas. No menu da página "Parques" é o nome da seção e ficou.
4. **Celso, "segundo ele":** virou "segundo o site dele". Abri a página: diz 5 programas e mais de 30 quadros.
5. **`monta.py`:** aceita a mesma palavra repetida no mapa (uma troca só, do primeiro ao último ponto) e não escreve mais os nomes dos filhos no `MUDANCAS.md`.

## O que descartei
- **Celso, Isadora para Izadora (4 trocas):** o site dele diz Isadora; a imprensa, Izadora; uma das matérias também escreve Izabela; o IMDb, Izabella. Sem certeza, fica como estava.

## Fontes que abri
| Fato | Fonte | Resultado |
|---|---|---|
| Porto Jofre: uma das maiores densidades de onças | [Panthera](https://panthera.org/jofre-velho-conservation-ranch) | confirma, cerca de 8 por 100 km². A maior medida no Pantanal é a de Taiamã, 12,4 ([Mongabay](https://news.mongabay.com/2021/12/meet-the-fishing-jaguars-that-have-made-this-patch-of-the-pantanal-their-own/), resumo da busca). Uma nota de 2025 do mesmo Mongabay dá o título a Porto Jofre: as fontes divergem, "uma das maiores" serve para todas |
| Carolina convocada para o Mundial de 1 a 12/12/2006, seleção mista | [Tribuna do Paraná](https://www.tribunapr.com.br/noticias/curitibana-disputa-campeonato-mundial-de-mergulho-livre-2006/amp/) | confirma. Não cita a cidade |
| O Mundial foi em Hurghada; Brasil em 20º entre os times masculinos e mistos | [freediving.biz](https://www.freediving.biz/features/hurghada.html) | confirma. Não traz o nome dela |
| Voo 1907: operação de 54 dias | [Folhapress](https://www.tnh1.com.br/noticia/nid/tragedia-com-aviao-da-gol-ha-20-anos-mudou-a-investigacao-de-acidentes-aereos/) | confirma: até o resgate do último corpo |
| "Parques SP", dez episódios de meia hora | [Grandes Nomes da Propaganda](https://grandesnomesdapropaganda.com.br/veiculos/nat-geo-estreia-producao-nacional-que-explora-os-parques-estaduais-de-sao-paulo/), [Tribuna do Paraná](https://www.tribunapr.com.br/mais-pop/nat-geo-estreia-reality-documentario-parques-sp/amp/) | confirma. O [site do Celso](https://www.celsocavallini.com.br/sobre-nos) escreve só "Parques" |
| Paso de Jama: passo a 4.200 m, estrada até 4.830 m no Chile | [Wikipedia](https://en.wikipedia.org/wiki/Paso_de_Jama), [Dangerous Roads](https://www.dangerousroads.org/south-america/chile/3280-paso-de-jama-argentina.html) | confirma |
| Planeta Incrível já era quadro da Band em março de 2025 | [Band](https://www.band.com.br/entretenimento/confira-10-novidades-do-melhor-da-noite-com-otaviano-costa) | confirma. Série de 38 episódios, estreia prevista para 2/4/2025: [plano comercial](https://img.band.com.br/static/2024/11/13/planoplanetaincrivel-103546.pdf), só no resumo da busca. Não achei prova da estreia |
| GT Base Zero: restabelecido na assembleia de 25/4/2026, formalizado em 1/5/2026, coordenação de Dupont | [SBE Notícias 479](https://www.cavernas.org.br/wp-content/uploads/2026/06/ED-479-Maio-2026.pdf) | confirma no resumo da busca; o PDF não abriu no leitor |

## Cartões (`resumo`)
Li os 28. Só o do Celso repetia erro. O do Coronel não fala em 54 dias e o do Valter não fala em "maior concentração".

## Não consegui conferir
- Coronel: "mais de 25 anos". O corpo agora diz de onde vem; a abertura e o cartão repetem o número sem dizer.
- As 478 cidades das enchentes de 2024 e a lama em Brumadinho: não reabri fonte; as trocas só suavizam o texto.

## Dúvidas para o dono
1. Carolina: quantos recordes ela tem, e competiu mesmo no Egito em 2006?
2. Celso: a parceira é Isadora, Izadora ou Izabella Bicalho?
3. Nascimento completo de Arthur e Celso: deixar só o ano, como em Beto e Flávio?
4. Valter com "Exploradores WAS" e os outros com "Aventureiros WAS": é de propósito?

## Atenção
- **Repositório público:** os nomes dos filhos da Carolina seguem em `trocas.py`, na fila e nos backups, porque a troca precisa do texto antigo. O `MUDANCAS.md` já não os traz, mas a versão anterior dele está no histórico do GitHub.
- **Depois de gravar:** `v1/linha-do-tempo/linha-do-tempo-detalhes.json` ainda diz "maior concentração de onças"; `v1/mini/mini-mapa-aventureiros-v1.js` ainda dá 4.700 m ao passo. Pedem versão nova.
