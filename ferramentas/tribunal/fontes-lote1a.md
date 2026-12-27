# Tribunal da História, lote 1a: Vinland e Cabral (27/12/2026)
Casos: `casos/vinland.py` e `casos/cabral.py`. Corpo pronto: `saida/vinland.json` e `saida/cabral.json`. Nada foi publicado.

**Como foi lido:** só por busca na web (WebSearch), que devolve trechos das páginas. **Nenhuma fonte foi aberta inteira.** A leitura final, por outra pessoa, precisa abrir pelo menos as marcadas com (A).

## O que entra nos arquivos que não mexi
- `monta.py`, lista CASOS: `'vinland','cabral'`.
- `monta.py`, CON: a data das fontes é fixa (24 dez.). Estes dois são de **27 dez. 2026**. Os `saida/*.json` já saíram com a data certa, mas `monta.py todos` vai regravar com 24. Sugestão: um campo `consulta` em cada caso e o texto de hoje como reserva.
- `nomes_fontes.py`: os nomes das fontes nas 4 línguas estão no começo de cada caso (`T.update`). Funciona sem mudar nada. Se quiser tudo num lugar só, é copiar para lá.
- `ids.json`: `norse-in-america-where-was-vinland` e `did-cabral-reach-brazil-by-chance`, com o id de cada item quando for criado.
- `fotos_casos.py`: faltam foto, legenda e alt dos dois (abaixo).
- Ícone: o mesmo da série, `v1/icones-cabecalho/tribunal-1.svg`.
- `/destinations/lanse-aux-meadows` está ligado no meio do texto e ficou fora de “Para ir mais longe”, porque o título dessa página tem travessão.
- O caso do Brasil (`casos/brasil.py`) termina perguntando se Cabral veio por acaso. Vale ligar ali o caso novo.

## Vinland: de onde vem cada fato
| Fato | Fonte |
|---|---|
| Povos indígenas há cerca de 6 mil anos; Dorset mais de 200 anos antes | Parks Canada, Indigenous Sites. Outro texto da Parks Canada (plano de 2019) fala em “pelo menos 4.000 anos antes” dos nórdicos: combina |
| Antepassados dos Beothuk depois dos nórdicos | Parks Canada, plano de 2019 e podcast: https://parks.canada.ca/lhn-nhs/nl/meadows/culture/retrouver-recollections |
| 1021, três árvores, anel de 993, corte de metal; único sítio confirmado | Kuitems e outros, Nature, 2021 (A) |
| Primeira presença europeia; lista de 1978 | Unesco |
| Nozes, base do norte, Hóp em New Brunswick | Wallace 2003 (A) e 2009 |
| Ilha do Príncipe Eduardo; Adão de Bremen, cerca de 1075; tese de Ingstad | Gísli Sigurðsson, 2001 e Harvard (A) |
| “Vin” como pasto | Canadian Mysteries |
| Nova York (Páll Bergþórsson, 1997); “vinho” mais provável | Canadian Mysteries, texto sobre o clima |
| Vinland como região | World History Encyclopedia; Wallace |
| Bjarni primeiro, numa saga; Leif, na outra | Dictionary of Canadian Biography: https://www.biographi.ca/en/bio/bjarni_herjolfsson_1E.html ; Universidade de Victoria: https://myndir.uvic.ca/VnSgs.html |
| Oito mortos junto aos barcos; morte de Thorvald | Saga dos Groenlandeses (Fordham) (A) |
| Dois meninos levados de Markland | The Canadian Encyclopedia, Karlsefni |
| Severin em 1977; falta de prova irlandesa | Gresham College; Wiley |
| Mapa de Vinland falso | Yale, 01/09/2021 |
| Point Rosee sem nada nórdico | Kat Rice, 2023, que cita o relatório (é revista de alunos de graduação: trocar se achar o relatório de Parcak e Mumford, de 08/11/2017) |
| Um século? E a resposta | PNAS 2019, os dois lados |
| Madeira americana na Groenlândia; nórdicos lá desde 985 | Guðmundsdóttir, Antiquity, 2023 |
| Ilha de Baffin e os fios | National Geographic 2012; Brown University 2018 |
| Metepenagiag, 3 mil anos | Parks Canada, Oxbow |

**Balança:** “Quase todos de um lado”, que vale para a primeira pergunta. O texto diz que o lugar de Vinland está em aberto.
**Combina com `teses.json`** (Leif em Cambridge): sem contradição. Não repeti essa tese.

## Cabral: de onde vem cada fato
| Fato | Fonte |
|---|---|
| Dois Tupiniquim levados a bordo e devolvidos | Universidade Nova de Lisboa, verbete de Caminha |
| Terra Pataxó, cobrança de abril de 2026 | Ministério Público Federal, nota de 06/04/2026 (A): ver se a portaria saiu depois |
| 9 de março, treze navios, 22 de abril, notícia guardada até meados de 1501 | Universidade Nova de Lisboa, 2009 (A) |
| Sem temporal em março; plantas em 21 de abril; “agora nesta navegação” | Carta de Caminha, Torre do Tombo (A) |
| Curva pelo mar aberto | Instruções de Vasco da Gama, Biblioteca Nacional de Portugal (A) |
| Rota dos veleiros passa a 230 milhas de Pernambuco; centenas de milhas de desvio | Marcondes de Souza, 1964 (A) |
| Sem instrução e sem padrões | Paulo Roberto Pereira, 1999, citado por López Díaz, 2026 |
| Mapa de Bisagudo | Carta de Mestre João |
| Aves de 1497 e rumos que não combinam | Revista de História, 1959; outra transcrição: https://www.researchgate.net/publication/322605200_A_primeira_viagem_de_Vasco_da_Gama_a_India |
| Joaquim Norberto, 1850 | Marcondes de Souza, 1964 |
| Baldaque da Silva | O livro de 1892, no Gutenberg |
| Damião Peres | Instituto Camões |
| Nowell contra o acaso | Artigo de 1936; o resumo veio do guia da revista: https://www.scribd.com/document/639446305/Guide-to-Hispanic-American-Historical-Review-1918-1945 |
| Cortesão e Guedes: o objetivo na cabeça do rei; maioria pela intenção; o acaso tem defensores | Goes Filho, Funag, 2015 (A) |
| Jorge Couto: mais ao norte; plano | Teresa Lacerda, 2006 (A) |
| Desvio intencional sem ordem do rei | Luís Filipe Thomaz, 2009 (A) |
| Linha de Tordesilhas | José Manuel Garcia, EBC, 2013 |
| Carta de Cabral perdida e “política de mistério” | Citação dentro de Marcondes de Souza, 1960 |
| Documentos não permitem decidir | André Figueiredo Rodrigues, BBC, 2023 |
| 1627, frei Vicente do Salvador | Uniesp (fonte fraca: trocar por uma edição da História do Brasil) |

**Balança:** “Pende para um lado” (o desvio de propósito, sem prova). **É a decisão mais discutível dos dois casos.** A favor: Goes Filho diz que a maioria dos historiadores modernos pensa assim. Contra: outras obras ainda dizem acaso (https://www.encyclopedia.com/people/history/explorers-travelers-and-conquerors-biographies/pedro-alvares-cabral), e o caso do Brasil diz que “nenhum papel decide”. Se a leitura final preferir, “Empate” também se defende: trocar `balanca` e a frase do quadro nas 4 línguas.

## Dúvidas de fato
1. **As aves de 1497:** umas transcrições dizem susoeste, outras sussueste. Conferir no manuscrito ou numa edição crítica.
2. **Mestre João e Joaquim Norberto:** a fonte diz que ele se baseou “em um dos tópicos” da carta. É provável que seja o do mapa. O texto só diz que ele se apoiou na carta.
3. **Max Justo Guedes e os outros** foram lidos por citação, não nos livros.
4. **Revista da Armada, Portugal** (Semedo de Matos): o trecho parece dizer que os navios viraram para oeste de propósito, já à procura de terra. A página veio embaralhada e não usei: https://www.marinha.pt/Conteudos_Externos/Revista_Armada/2001/files/basic-html/page234.html
5. **Tamanho:** cada caso tem perto de 1.200 palavras contando os nomes das fontes (o do Brasil tem 1.045).

## Fotos: candidatas no Wikimedia Commons
Não abri o Commons. Nome, autor e licença vieram da busca. “A conferir” quer dizer que não vi a licença.

| Caso e lugar | Opção | Arquivo | Autor | Licença | Tamanho |
|---|---|---|---|---|---|
| Vinland, abertura | 1 | L'Anse aux Meadows, recreated long house.jpg | D. Gordon E. Robertson | CC BY-SA 3.0 | 3840 x 2160 |
| Vinland, abertura | 2 | Authentic Viking recreation.jpg | Dylan Kereluk | CC BY 2.0 | 2272 x 1704 |
| Vinland, corpo: as marcas de verdade | 1 | LanseAuxMeadows LargeBuilding.JPG | Clinton Pierce | CC BY-SA 3.0, a conferir | 3648 x 2736 |
| Vinland, corpo: as marcas de verdade | 2 | L'Anse aux Meadows, mounds from original Viking Longhouse.JPG | a conferir | a conferir | 3456 x 2304 |
| Cabral, abertura | 1 | Pedro Alvares Cabral fleet.jpg | desconhecido, Livro das Armadas, cerca de 1568 | domínio público | 1296 x 2040, em pé |
| Cabral, abertura | 2 | Armada de Pedro Alvares Cabral 1500 (livro de Lisuarte de Abreu).jpg | desconhecido, século 16 | a conferir | 1600 x 1200 |
| Cabral, corpo: a carta | 1 | Carta-caminha-folio01r.png | Pero Vaz de Caminha, 1500 | domínio público | 648 x 900 |
| Cabral, corpo: a carta | 2 | Carta-caminha-folio01v.jpg | Pero Vaz de Caminha, 1500 | a conferir | 644 x 900 |
| Cabral, corpo: Monte Pascoal | 1 | Monte Pascoal, visto da Rodovia BR-498.JPG | a conferir | a conferir | 5184 x 3888 |
| Cabral, corpo: Monte Pascoal | 2 | Monte Pascoal.jpg | a conferir | a conferir | 3872 x 2592 |

Cuidados: a casa nórdica é **reconstrução** e a legenda tem de dizer. A foto de Kereluk, em outro corte (L Anse aux Meadows.jpg), já é a do guia de L’Anse aux Meadows: prefira a opção 1. A frota de Cabral foi pintada quase 70 anos depois da viagem.

Linhas para `fotos/consultas.txt`:
```
intitle:"L'Anse aux Meadows, recreated long house"
intitle:"Authentic Viking recreation"
intitle:"LanseAuxMeadows LargeBuilding"
intitle:"L'Anse aux Meadows, mounds from original Viking Longhouse"
intitle:"Pedro Alvares Cabral fleet"
intitle:"Armada de Pedro Alvares Cabral 1500 (livro de Lisuarte de Abreu)"
intitle:"Carta-caminha-folio01r"
intitle:"Carta-caminha-folio01v"
intitle:"Monte Pascoal, visto da Rodovia BR-498"
intitle:"Monte Pascoal"
```
