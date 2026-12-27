# Lote 1b (27/12/2026): Antártica em 1820 e Bonatti no K2
Arquivos: `casos/antartica1820.py`, `casos/bonatti.py`, `saida/antartica1820.json`, `saida/bonatti.json`. Conferência do `monta.py`: OK nos dois. Nada publicado.
**Como li:** só por trechos que a busca devolve (WebSearch). Nenhuma página foi aberta inteira. A leitura final, por outra pessoa, precisa abrir as fontes marcadas com (ABRIR).

## O que precisa entrar nos arquivos dos outros (não mexi)
- `monta.py`: pôr `'antartica1820','bonatti'` em `CASOS`. A linha `CON` diz “Fontes consultadas em 24 dez. 2026”; estes dois casos foram pesquisados em **27 dez. 2026**. Sugestão: data por caso.
- `nomes_fontes.py`: nada. Os nomes foram escritos de forma que não precisam de tradução.
- `fotos_casos.py`: uma entrada por caso, depois de ver as fotos. Proposta de legenda e alt no fim deste arquivo.
- `ids.json`: os ids nascem quando o item for criado no CMS.
- Ícone: o mesmo da série, `icone/tribunal-1.svg`.

## A) `who-saw-antarctica-first-1820` · balança: `criterio` (Depende do critério)
| Fonte | O que sustenta |
|---|---|
| Armstrong, Polar Record, 1971 | 27/01 e não 28 (dia de bordo de meio-dia a meio-dia); 69°21'S; vista russa quase certa; Bellingshausen não reivindicou o continente |
| Bulkeley, Polar Record, 2019 (ABRIR) | A costa de gelo só foi vista em meados de fevereiro |
| Bulkeley, Palgrave, 2021 | A tese russa é de 1949 e segue como posição oficial da Rússia; para ele nunca foi provada. Carta de Lazarev de 1821, publicada em 1918 |
| Bulkeley, resenha na Polar Record, 2014, https://cambridge.org/core/services/aop-cambridge-core/content/view/S0032247414000606 | Os diários de bordo não sobreviveram |
| Tammiksaar, Polar Record, 2016 (ABRIR) | Política da Guerra Fria; a pergunta sobre escolher um descobridor |
| Sociedade Geográfica Russa | Defende 28/01 e o texto de Lazarev |
| Jones, Turnbull Library Record, 1997 | Diário de Poynter, comprado pela biblioteca em 1995; 30/01; esperança do continente do sul |
| Campbell, Polar Record, 1998 | O diário de Poynter; as cartas náuticas no Escritório Hidrográfico |
| Nature, 1939 | A carta de Bransfield é autêntica, contra Hobbs |
| Bulkeley, Polar Record, 2015 | Diário do Hero na Biblioteca do Congresso; encontro com Palmer |
| Connecticut History | Palmer apresentado como descobridor |
| British Library | Cook, 17/01/1773 |
| Governo britânico, 31/01/2020 | Ninguém tem certeza de quem viu primeiro |
| RNZ e Anderson et al., 2021 | Tradições polinésias, e a resposta de estudiosos Ngāi Tahu |

**Aceito pela maioria:** as três viagens, as datas de Bransfield (30/01) e de Palmer (novembro), Palmer em terceiro. A primazia russa em 27/01 é a mais repetida.
**Em aberto:** se o gelo visto em 27/01 era a borda do continente; se ver gelo vale como ver o continente.
**Dúvidas de fato**
1. Só Bulkeley, entre as fontes que vi, põe a primeira vista russa em fevereiro. No texto está atribuído a ele.
2. Palmer: 16, 17 ou 18 de novembro, conforme a fonte. No texto, só “novembro”.
3. **Contradição com páginas nossas no ar.** O perfil de Bellingshausen tem no título “o primeiro a ver a Antártica”, sem ressalva. O perfil de Bransfield diz 28/01 e “2 dias depois”; o caso usa 27/01 e três dias, e explica o 28. Acertar no mesmo dia da publicação.
4. A resenha da Polar Record sobre o livro de Bulkeley dá o encontro com Palmer em 1820; foi em fevereiro de 1821. Não usei a data.

## B) `bonatti-k2-1954-oxygen` · balança: `pende` (Pende para um lado)
| Fonte | O que sustenta |
|---|---|
| Lo Scarpone, Club Alpino Italiano, 27/04/2023 (ABRIR) | Posição oficial = relatório dos Três Sábios, 2004: oxigênio até o cume; Bonatti certo sobre lugares e horários |
| K2 una storia finita, Priuli & Verlucca, 2007 | O relatório publicado em livro |
| Montani, presidente do clube, Montagna.tv, fev. 2024 | Não achou condenação a Compagnoni e Lacedelli no relatório |
| American Alpine Journal, 2002 e 2010 | Marshall, 1993, a foto com a máscara; o acampamento |
| Conefrey, Alpine Journal, 2017 (ABRIR) | O lado contrário: o filme, as garrafas, o oxigênio acabou antes; o motivo não se prova |
| Saladini, Montagna.tv, 2024, e Itinera Alpina | Defesa de Compagnoni; reconhece que as máscaras estavam no acampamento de cima |
| Avvenire, 2009 | Compagnoni nunca mudou a versão; explicação dele para o lugar; Mahdi perdeu os dedos dos pés |
| MountLive | Lacedelli, 2004: a decisão foi de Compagnoni; o oxigênio acabou minutos antes do cume |
| BBC, 2014, lida em cópia no reference.org | Sultan Ali; botas; hospital; Nanga Parbat |
| Adventure Journal, 2019 | Vida de Mahdi |
| Climbing | Máscaras; a explicação do ar aquecido |
| Il Post, 2024 | Resumo da expedição |

**Aceito pela maioria:** o cume de 31/07; a noite de Bonatti e Mahdi ao relento; Bonatti não usou o oxigênio; os lugares e horários dele.
**Em aberto:** o motivo de mudar o acampamento; a hora em que o oxigênio acabou (clube e Marshall: no cume; Lacedelli: minutos antes; Conefrey e Saladini: antes).
**Dúvidas de fato**
1. Escolhi `pende`, não `quase`: no oxigênio ainda há autores sérios do outro lado.
2. O ano da vitória na Justiça varia (1964, 1966 ou 1967). O texto não dá o ano.
3. Uma decisão do clube de 25/03/2023 foi lida como recuo; a de 26/04/2023 desfez a dúvida. O texto cita só a de abril.
4. Mahdi: algumas fontes falam também em dedos das mãos. O texto diz só os dos pés, que todas dão. Grafia Mahdi ou Mehdi: a família e a BBC usam Mehdi.
5. **Trocar o link da BBC** pelo original (“Amir Mehdi: Left out to freeze on K2 and forgotten”, BBC News Magazine, 7/08/2014). Não consegui confirmar o endereço.
6. Pedido: ninguém acrescentar “mentiu”, “traiu” ou “tentou matar”. Fontes usam essas palavras; nós não.

## Fotos (nenhuma foi aberta no Commons: conferir nome, autor, licença e tamanho)
**Antártica, abertura:** (1) selo soviético de 1970 com o Vostok e o Mirny, domínio público, já usado no perfil de Lazarev; (2) `Hope Bay-2016-Trinity Peninsula–Depot Glacier.jpg`, Godot13, CC BY-SA 4.0, já usada no perfil de Bransfield.
**Antártica, corpo:** (1) `Hope Bay-2016-Trinity Peninsula–Arena Glacier 01.jpg`, Godot13, CC BY-SA 4.0, 6320 x 4214; (2) `Faddey Faddeevich Bellingshausen.jpg`, 1600 x 2160, já usada no site; (3) `Nathaniel Palmer.jpg`, domínio público, já usada. Não existe retrato conhecido de Bransfield.
**Bonatti, abertura:** (1) `K2 campXI bivouacBonatti.jpg`, Svy123 e EMajor, CC BY 3.0, já no site; (2) `K2 from Concordia - 3.jpg`, já usada no guia do K2: copiar o crédito de lá.
**Bonatti, corpo:** (1) `1954 Italian K2 team.jpg`, 3232 x 1940, domínio público na Itália; (2) `Compagnoni summit K2.jpg`, foto de Lino Lacedelli, só 339 x 462. `Walter Bonatti 1964.jpg` já está no perfil dele. Existe na Wikipedia uma foto de Mahdi: **não achei autor nem licença livre; não usar sem conferir**.
Linhas para `fotos/consultas.txt`:
```
intitle:"The Soviet Union 1970 CPA 3852 stamp (Sloops-of-war Mirny and Vostok and Antarctic Map with Expedition Route)"
intitle:"Hope Bay-2016-Trinity Peninsula–Depot Glacier"
intitle:"Hope Bay-2016-Trinity Peninsula–Arena Glacier 01"
intitle:"Faddey Faddeevich Bellingshausen"
intitle:"Nathaniel Palmer"
intitle:"K2 campXI bivouacBonatti"
intitle:"K2 from Concordia - 3"
intitle:"1954 Italian K2 team"
intitle:"Compagnoni summit K2"
intitle:"Walter Bonatti 1964"
intitle:"Amir Mehdi"
```
**Rascunho de legenda e alt (só em português; escrever as outras línguas depois de ver a foto):**
- Antártica. Legenda: “Selo soviético de 1970 com os navios Vostok e Mirny e a rota da expedição de 1819 a 1821.” Alt: conferir olhando a imagem.
- Bonatti. Legenda: “O K2 com as marcas do último acampamento de 1954 e do lugar onde Bonatti e Mahdi passaram a noite.” Alt: “Foto do K2 com marcações no alto da montanha”.
- Equipe de 1954. Dizer na legenda que os carregadores hunzas, Mahdi entre eles, não aparecem.
