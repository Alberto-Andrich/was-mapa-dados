# Neste dia: completar os 3 dias, conserto de datas e auditoria (26/12/2026)
Pronto e testado numa cópia. **Nada foi aplicado em v1/.** Segunda leitura feita: `SEGUNDA-LEITURA.md` (o que mudou; onde este texto e ela divergirem, vale ela).

## Por que faltavam 3 dias
- **08/10** chegou a 3 fatos em 15/12 e caiu para 2 em 24/12 (commit a56815f83): a morte de Isabella Bird estava no dia errado e foi para 07/10. A mudança estava certa; faltou repor o fato.
- **13/11 e 20/12 nunca tiveram 3 no ar para valer.** O lote de 15/12 não achou fato com data e foto seguras. Em 20/12 houve um terceiro ("Do Chuí ao Oiapoque a pé") por 7 minutos em 13/12, tirado por não ter foto.

## Como um fato entra
1. Um programa por lote (`ferramentas/neste-dia/<mês>.py`; desde 24/12, `linha-do-tempo-w75c/aplicar.py` e `lote-w78/aplicar-eventos.py`) soma o fato ao `v1/neste-dia/neste-dia-dados.json`: dia, ano, tipo, texto em PT/EN/ES, links, foto (arquivo do Commons, proporção, autor, licença).
2. O francês fica em `neste-dia-fr.json`; a chave é o FNV-1a do texto em português (unidades UTF-16). **Mudou uma letra do português, a chave muda**: sem a nova, o francês cai para o inglês. A Linha do tempo usa outra conta (bytes UTF-8).
3. Foto leve: nome em `ferramentas/fotos-leves/commons-lista.txt`; o workflow "Fotos leves" cria `v1/leves-c`. Sem ela, a página usa o Commons.
4. Rosto cortado nas miniaturas: `foco-1.0.0.json`, feito por `ferramentas/cortes/neste-dia.py`. Este tem número de versão.
5. Linha do tempo, detalhes e lugares do Globo são arquivos separados: só recebem o fato se o lote mandar. A busca só conhece a página `/on-this-day`, não cada fato. O Plantão ("história do dia") lê os dois arquivos.

**Nome fixo?** Sim. Páginas, Plantão e workflow pedem `neste-dia-dados.json` por esse nome, no Worker. Por isso o arquivo é reescrito no lugar e **nenhum script precisa de versão nova** para este lote. Só precisaria para trocar o `foco` (neste-dia 1.1.8, calendario 1.2.4 e o carregador `home-registrados`).

## Passo a passo para juntar
1. `git pull`; `python3 -B ferramentas/neste-dia/completar-2026-12-26/aplicar.py` (só mostra).
2. Mesmo comando com `aplicar`. Grava `desfazer.json` nesta pasta: incluir no commit. Se um texto tiver mudado nesse meio-tempo, o programa para sem gravar nada.
3. `cat ferramentas/neste-dia/completar-2026-12-26/fotos-commons.txt >> ferramentas/fotos-leves/commons-lista.txt`.
4. `python3 -B ferramentas/neste-dia/completar-2026-12-26/auditoria.py`: deve dizer 1150 fatos e "nenhum" dia com menos de 3.
5. Commit, push, registro em ENTRADAS-NO-SITE.md. Olhar nos dois temas, no celular e no computador: `/on-this-day#10-08`, `#11-13`, `#12-20`, `#12-26`, `#02-18`, `#02-22`, `#06-17`, `#07-26`, e um deles em `/fr`. As fotos não foram vistas (o Commons não abre daqui), só a ficha de cada uma. A de Tupaia e a de Macau já estão no site.
6. O retrato de Mary Somerville (26/12) é de pé: conferir se o rosto não sai cortado na miniatura.

Desfazer: `aplicar.py desfazer` (devolve só o que este lote mudou; ficam 6 nomes de links em francês, sem efeito).

## Fatos novos (9) e fontes
| Dia | Fato | Data: opções | Fontes | Foto |
|---|---|---|---|---|
| 08/10/1769 | Cook desembarca em Tūranganui-a-Kiwa; Tupaia intérprete (3 páginas da WAS) | 8/10 pela data civil a bordo; 9/10 no diário de Cook, contado de meio-dia a meio-dia; 9/10 também pelo calendário neozelandês de hoje (linha de data). Uma página da Wikipédia diz 7/10 | [NZHistory](https://nzhistory.govt.nz/culture/encounters/early-meetings), [Te Ara](https://teara.govt.nz/en/european-discovery-of-new-zealand/page-5), [Mackay, sobre as datas](https://nzetc.victoria.ac.nz/tm/scholarly/tei-MacHist-t1-body-d3-d8.html) | desenho de Tupaia, DP |
| 08/10/1978 | Ken Warby, 511,11 km/h na água | sem dúvida. Recorde de pé nas fontes lidas em 26/12/2026 | [Museu Marítimo da Austrália](https://collections.sea.museum/objects/63059/spirit-of-australia-driven-by-ken-warby-on-blowering-dam), [Guinness](https://www.guinnessworldrecords.com/news/2024/2/the-deadly-history-of-the-water-speed-world-record-764494) | CC BY-SA 4.0 |
| 13/11/1833 | Tempestade de meteoros das Leônidas; calendários lakota | noite de 12 para 13, auge antes do amanhecer do 13 | [Biblioteca do Congresso](https://blogs.loc.gov/headlinesandheroes/2020/09/how-newspapers-helped-crowdsource-a-scientific-discovery-the-1833-leonid-meteor-storm/), [Smithsonian](https://www.smithsonianmag.com/smart-news/americans-fell-in-love-with-science-when-the-breathtaking-leonid-meteor-shower-lit-up-the-skies-across-nation-180985435/), [calendários](https://magazine.outdoornebraska.gov/?p=78649) | gravura de 1888, DP |
| 13/11/1850 | Nasce Robert Louis Stevenson | sem dúvida (registro de batismo) | [Arquivos da Escócia](https://www.nrscotland.gov.uk/research/learning/hall-of-fame/hall-of-fame-a-z/stevenson-robert-louis), [Biblioteca Nacional da Escócia](https://www.nls.uk/collections/stories/literature-and-poetry/the-seven-faces-of-robert-louis-stevenson/), [Oxford](https://writersinspire-prod-customerweb-01.it.ox.ac.uk/node/2893) | casa dele em Samoa, DP |
| 20/12/1987 | Naufrágio do Doña Paz, Filipinas | 20/12, 22h30; uma ficha do Guinness diz 21/12. Mortos: 4.363 a 4.386 conforme a conta | [Guinness](https://www.guinnessworldrecords.com/world-records/772666-deadliest-maritime-disaster-peacetime), [Wikipédia](https://en.wikipedia.org/wiki/MV_Do%C3%B1a_Paz) | CC BY-SA 2.0 |
| 20/12/1999 | Portugal devolve Macau | meia-noite em Macau; ainda 19/12 no Brasil e em Portugal | [SCMP](https://www.scmp.com/news/china/article/3291215/macau-returns-china-1999-after-442-years-portuguese-rule-scmp-archive), [Wikipédia](https://en.wikipedia.org/wiki/Handover_of_Macau) | a do nosso guia de Macau |
| 26/12/1780 | Nasce Mary Somerville (tapa a saída de 1982) | sem dúvida | [St Andrews](https://mathshistory.st-andrews.ac.uk/DNB/Somerville.html), [Physics Today](https://physicstoday.aip.org/news/mary-somerville), [Glasgow](https://gla.ac.uk/events/sciencefestival/community/monumental/marysomerville) | retrato de 1834, DP |
| 18/02/1911 | Primeiro correio aéreo oficial, Índia (tapa a saída de Worsley) | sem dúvida | [Guinness](https://www.guinnessworldrecords.com/world-records/106718-first-airmail-flight), [governo da Índia](https://pib.gov.in/PressReleasePage.aspx?PRID=2104087) | forte de Allahabad, CC BY-SA 4.0 |
| 26/07/1971 | Decola a Apollo 15 (tapa a saída de Drake; somado na segunda leitura) | sem dúvida | [NASA](https://www.nasa.gov/mission/apollo-15/), [Wikipédia](https://en.wikipedia.org/wiki/Apollo_15) | a que o fato de 30/07 já usa |

## Erros achados e já corrigidos no lote
**Dia errado (2):** a primeira expedição do Brasil à Antártida partiu em **20/12/1982**, não 26/12, com um navio saindo do Rio e outro de Santos ([Revista do Clube Naval 1](https://portaldeperiodicos.marinha.mil.br/index.php/clubenaval/article/download/4001/4050/15464), [2](https://portaldeperiodicos.marinha.mil.br/index.php/clubenaval/article/download/4002/4049/15462)). Frank Worsley nasceu em **22/02**, não 18/02 ([Te Ara](https://teara.govt.nz/en/biographies/3w28/worsley-frank-arthur)). O nosso próprio texto longo já dizia as datas certas.

**Frase errada (6):** Wilkins 20/12/1928 não foi o primeiro voo na Antártida, que é de 16/11 ([Programa Antártico Australiano](https://www.antarctica.gov.au/magazine/issue-35-december-2018/history/opening-up-the-antarctic-skies/)); duque dos Abruzos: quem bateu o recorde do Ártico foi Cagni; Göran Kropp pedalou só parte da volta ([ExplorersWeb](https://explorersweb.com/?p=103771); vários sites dizem a volta toda); Diemberger não é o "único" (Buhl e Gyalzen Norbu também); Patrick Morrow foi o primeiro só na lista com a Carstensz ([AAJ](https://publications.americanalpineclub.org/articles/12198721703/Antarctica-The-Highest-Summits-of-the-Continents)); Sacagawea ganha o link do perfil dela e a tradição shoshone de 1884.

**Data com opções no texto (4):** Caldas (28 ou 29/10), Drake (27 ou 28/01), Elcano (4 ou 6/08), Kozlov (3/10 no calendário russo, 15/10 no atual).

**Texto velho (26):** a Linha do tempo foi revisada e o Neste dia não recebeu a revisão. O programa copia de lá, nas 4 línguas. Entre eles havia erros: Cook "visitou" Maui (só avistou), Cartier e o rio São Lourenço (era o golfo), Beryl Markham "primeiro voo solo" (primeira mulher), Hassan Sadpara no Everest, pouso de 1952 no Polo Norte (soviéticos em 1948), Ibn Battuta, Fossett.

O lote corrige também os itens iguais da Linha do tempo e três trechos dos textos longos (Morrow, Kropp, expedição do Brasil).

## Auditoria
Foto: **nenhum fato sem foto**; 142 fotos estão sem nome de autor no crédito. Francês: completo. Contexto: **642 de 1.141 (56%)** têm uma frase de menos de 120 letras, sem dizer por que importa. O critério de 120 letras é meu.

| Mês | Fatos | Sem contexto | Sem autor da foto |
|---|---|---|---|
| jan | 95 | 50 | 15 |
| fev | 90 | 50 | 12 |
| mar | 96 | 55 | 4 |
| abr | 96 | 50 | 12 |
| mai | 100 | 52 | 7 |
| jun | 99 | 60 | 14 |
| jul | 96 | 59 | 14 |
| ago | 95 | 53 | 10 |
| set | 92 | 57 | 15 |
| out | 99 | 51 | 12 |
| nov | 89 | 49 | 14 |
| dez | 94 | 56 | 13 |

Lista inteira, do mais curto ao mais longo: `sem-contexto.tsv`. Os piores: Galápagos (12/02/1832), Colombo (20/05/1506), Hillary (20/07/1919), Santos-Dumont (23/07/1932), Hudson (28/08/1609), Vasco da Gama (24/12/1524), Muir (24/12/1914), Lawrence (16/08/1888), Hurley (15/10/1885), Mermoz (09/12/1901).

**Quase tudo já está escrito:** 634 dos 642 têm texto longo pronto, nas 4 línguas, na Linha do tempo. Proposta: gerar um arquivo leve por língua com o primeiro parágrafo (o de português dá uns 220 KB) e fazer a neste-dia 1.1.8 mostrá-lo abaixo da frase. Só 8 precisam de texto novo (marcados FALTA na lista): Salvador 29/03/1549, Gago Coutinho 17/06/1922, Lei Spooner 28/06/1902, Faisal 08/09/1933, Lesseps 19/11/1805 e 07/12/1894, transplante 03/12/1967, Canal do Panamá 31/12/1999.

**Amostra de 60 fatos** (sorteio fixo: `auditoria.py amostra`), cada um conferido na Wikipédia em inglês; Herbert, Mariette, Pilâtre de Rozier e Caldas também em outras fontes. Nomes: nenhum errado. Datas: nenhuma errada; três têm mais de uma opção nas fontes (Caldas; Colombo na Hispaniola, 5 ou 6/12; Oates, 16 ou 17/03). Frases erradas: três (duque dos Abruzos, Kropp, Cook em Maui). Os erros restantes desta página vieram de duas buscas dirigidas: os 320 textos curtos com "primeiro", "único" ou "maior", lidos de olho e só conferidos na fonte quando havia suspeita, e o cruzamento com as datas dos textos longos.

## Fica para decidir ou conferir
- Fuso: Apollo 16 está em 20/04 (hora dos EUA e do Brasil; 21/04 em UTC) e Mariner 9 em 14/11 (UTC; 13/11 no Brasil). Escolher um critério só.
- Textos longos da Linha do tempo: Tom Crean aparece com 20/07/1877, data que a pesquisa recente descarta (16/02); Göran Kropp aparece nascido em Eskilstuna, e a Wikipédia em inglês diz Jönköping.
- 61 links usam os endereços `/mundo-was/antarctica` (54) e `/mundo-was/a-saga-da-aeropostale` (7), que não estão no índice da busca: ver se abrem ou redirecionam.
