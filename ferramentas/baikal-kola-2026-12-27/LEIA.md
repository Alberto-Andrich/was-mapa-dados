# Lago Baikal e Poço de Kola sem viagem, e fichas dos parques russos (27/12/2026)
Decisão do Alberto (27/12, 20h17): os dois guias no modelo dos quatro do Ártico russo (sem quando ir, como chegar, custos e convite), e as fichas dos parques russos sem sugerir esqui, trilha ou visita. **Nada foi gravado nem publicado. Eu não vi as páginas na tela.**

## 1. Passos
1. Copiar as filas (elas estão só nesta pasta): `cp ferramentas/baikal-kola-2026-12-27/fila/*.json ferramentas/cms/fila/` e enviar ao GitHub.
2. Opcional: rodar `baikal-kola-ler.json` **só em modo teste** (só lê). Depois: `python3 -B monta.py cms <cópia>` diz se o CMS mudou e, se mudou, refaz as filas sobre o texto lido.
3. `bash ferramentas/cms/trava-e-grava.sh baikal-sem-viagem.json kola-sem-viagem.json`. Uma não depende da outra. Se o CMS tiver mudado, a trava recusa.
4. Publicar só o espelho e olhar nos dois temas e no celular: `/destinations/lake-baikal`, `/en/destinations/lake-baikal`, `/es/destinations/kola-superdeep-borehole`, `/fr/destinations/kola-superdeep-borehole`. Ver os cartões sem foto, a foto do gelo em Natureza e os nomes no mapa.
5. Fichas: copiar `saida/v1/fichas/RU.json` para `v1/fichas/RU.json` e publicar o Worker. O endereço é o mesmo: quem já abriu pode ver a versão antiga até o cache vencer.
6. Rodar "Mapa: guias" e a Busca (descrições novas).

Ponto de partida: a cópia de 27/12 (Baikal: depois da `seguranca-A-1`; Kola: depois da `avisos-lugar-certo-03`). O texto do CMS **está** no repositório.
Testes, todos certos: `monta.py confere`, `confere.py`, `teste_gravar.py` (o `gravar.py` de verdade contra um CMS de mentira: grava, recusa repetição, desfaz). Desfazer: `python3 -B desfaz.py baikal-sem-viagem`.
Mudar uma frase: `textos.py`, depois `monta.py`. Para as fichas: `fichas.py` (`fichas.py sem-aviso` tira a frase do aviso).

## 2. Guias da Rússia no ar
| Guia | Situação |
|---|---|
| murmansk, northeast-passage, wrangel-island, cape-chelyuskin | no modelo |
| mount-elbrus, oymyakon, batagaika-crater, kamchatka-volcanoes, altai-mountains-belukha, kizhi-island-karelia, putorana-plateau | no modelo: aviso no alto, sem partes de viagem |
| franz-josef-land, yamal-peninsula, lena-delta, manpupuner, lena-pillars | já sem partes de viagem; as filas da parte 7 acertam o que faltava |
| **lake-baikal, kola-superdeep-borehole** | **ainda não: são as filas daqui** |
| bering-strait | metade Alasca: fica com a viagem do Alasca; a fila da parte 7 põe o aviso do lado russo |
| curonian-spit-national-park | guia do lado da Lituânia; fora desta tarefa |

Não existe guia de Taimyr, Solovetsky, Commander ou Curilas. Nos mapas, as três fichas russas (Avachinsky, Estrada dos Ossos, Elbrus) já estão com aviso e sem "como fazer".

## 3. O que muda nas duas páginas
| Parte | Como fica |
|---|---|
| Aviso no alto | curto, igual ao de Murmansk |
| Situação atual (nova) | o texto comum, os perigos do lugar e as datas dos três governos |
| O que fazer | vira "O que torna este lugar único": Baikal 4 → 9 cartões, Kola 3 → 6 |
| Quando ir, Como chegar, Custos, Segurança | saem; o clima vai para "O ano no Baikal" e "O ano na tundra" |
| História e linha do tempo | mais longas: buriates e evenki no Baikal; sámi skolts em Kola |
| Baikal | ganha uma foto que já é do site (gelo, Sergey Pesterev) e ligações para Aleksander Doba e Mike O'Shea |
| Mapa | mesmos pontos; os nomes ficam na língua da página (o de Kola estava em português nas quatro) |
| SEO | descrição entre 145 e 153; título do Kola encurtado (passava de 60 em pt, es e fr); "atração turística" vira lago ou lugar |

**Erros antigos corrigidos:** a Ferrovia Circumbaikal foi feita de 1899 a 1905, com cerca de 40 túneis (a página dizia 1896 a 1902 e 33 túneis, que era o plano). O endereço nos dados do Google apontava sempre para o português.

## 4. Fichas dos parques (`v1/fichas/RU.json`, 60 fichas)
- 17 fichas com troca própria: saem esqui, trilhas, rafting, escalada, caiaque, teleférico, passeio de barco, visita guiada, "destino mais procurado". No lugar entram nomes que já estavam no texto da própria ficha.
- 39 fichas diziam "e recebe visitantes" (explicação da categoria da IUCN): a frase termina antes.
- **Acrescentei** nas 60 uma frase de aviso no começo, com data, porque elas não tinham nenhum.

## 5. Fontes (busca de 27/12/2026, lidas só no resumo da busca; as páginas dizem isso)
| Fato | Fontes |
|---|---|
| Avisos | travel.state.gov (nível 4, 29/12/2025) e travel.gc.ca (19/11/2026), vistos hoje na busca; gov.uk (1/12/2026): data do trabalho do Ártico, de hoje |
| Socorro limitado no Ártico | gov.uk, já conferido em 26/12 na página |
| Baikal: 1.642 m, 636 km, idade | Guinness; Unesco; UICN |
| Transparência de 30 a 40 m | UICN; Wikipedia |
| 2.500 espécies, mais da metade só dali | BioScience 2009; Moscow Times |
| Nerpa | Seal Conservation Society; Univ. Nova Southeastern; Univ. de São Petersburgo |
| Gelo e água mudando | Limnology and Freshwater Biology; BioScience 2009 |
| Rocha do Xamã, Olkhon | Wikipedia; RBTH; revista Traditional Culture |
| Buriates e o lago sagrado | JASO (Oxford); encyclopedia.com; Minority Rights Group |
| Evenki e a ferrovia Baikal–Amur | revista Arctic, 1991; Cultural Survival |
| Quebra-gelo Baikal | Biblioteca do Congresso; museus de Newcastle |
| Circumbaikal | World of Transport and Transportation, 2021; 1baikal.ru; Wikipedia |
| Reserva de Barguzin, 1916 | Sociedade Geográfica Russa; National Geographic |
| Represa de 1956, mais de 1 m | NASA; Wikipedia |
| Fábrica, 1966 a 2013 | Moscow Times; phys.org |
| Mir, 2008 | Nature; Moscow Times |
| Lei de 12/2025 e Unesco em 7/2026 | decisão 48 COM 7B.80; Moscow Times; Meduza |
| Doba 2009, O'Shea 2013 | páginas da WAS |
| Kola: datas, acidente de 1984, cinco furos | Wikipedia; Futura; Oil & Gas Journal |
| 2,7 bilhões de anos, 180 °C, "plástico" | Scientific American; Wikipedia (mais de 2,5 bilhões) |
| Um terço da crosta | Wikipedia; Nautilus |
| 24 espécies de plâncton | Daily Galaxy; Damn Interesting |
| +4 mil m de amostras | Skufin, revista Nexo (**uma fonte só**: 4.024 m) |
| Poço chinês de 10.910 m | governo da China; Engineering, 2026 |
| Skolts e Petsamo | Journal of Northern Studies; Siida; Store norske leksikon |
| Fundição de Nikel | Nornickel; Bellona |
| Zona de fronteira em Pechenga | Barents Observer; RCI (**não é fonte de governo**) |
| Lenda do inferno | Skeptoid; Snopes; Wikipedia |
| Sol e frio em Kirkenes | Climates to Travel; climate-data.org |

## 6. Dúvidas e decisões
1. **Acidente de 1984:** quase todas as fontes dizem 5 km de tubos perdidos; a Wikipedia de hoje diz 5 metros. Usei 5 km.
2. **Lei do Baikal:** contei o fato e a data, sem opinião. Se o Alberto preferir, sai o parágrafo.
3. **Itamaraty:** não achei a página oficial na busca, só jornal de maio ("grau moderado de cautela"). Não usei. France Diplomatie: a página existe, mas o resumo corta a frase; também não usei.
4. Os seis guias que faltavam: feitos, ver parte 7.
5. O nome dos dois guias no CMS tem travessão ("Lago Baikal — Sibéria, Rússia"). Não mexi: vale para muitos guias.

## 7. Mais seis guias (pasta `mais-guias/`)
Uma fila por guia, 4 línguas, com trava, em `mais-guias/fila/`. Não dependem uma da outra nem das de Baikal e Kola. Copiar com `cp ferramentas/baikal-kola-2026-12-27/mais-guias/fila/*.json ferramentas/cms/fila/` e gravar com `trava-e-grava.sh`.

| Fila | O que muda |
|---|---|
| `russia-aviso-franz-josef-land`, `russia-aviso-manpupuner` | caixa "Não viaje" no alto, igual à de Murmansk; sai do texto a frase repetida "não é um convite" |
| `russia-aviso-yamal-peninsula`, `russia-aviso-lena-delta` | a mesma caixa; o parágrafo "Primeiro, o aviso" encurta e leva à Situação atual; entra o Canadá, que faltava na caixa de fatos, no aviso e nas fontes |
| `russia-aviso-lena-pillars` | já tinha a caixa. Em "O que ver" saem cruzeiro, lancha, trilha e guias, e entram o rio e a rocha. **Mudei também**, pelo mesmo motivo: a abertura (contava o cruzeiro), a frase "os cruzeiros continuam", "Porta de entrada" e o título e a descrição do Google (passavam do tamanho e citavam cruzeiros) |
| `russia-aviso-bering-strait` | caixa no alto só para o lado russo, com as três datas; em Como chegar, "O lado russo" diz só para não ir; sai a linha da Rússia em Custos; "não cruze a linha". Alasca igual. Não havia roteiro russo |

- Partida: a cópia mais nova de cada guia (`base.py`). Lena-delta em en, es e fr vem da gravação das 7h56 UTC de 27/12; o português foi lido de novo às 14h47 e bate. Se algo mudou direto no Webflow, a trava recusa.
- Testes, todos certos: `monta.py confere`, `confere.py`, `teste_gravar.py`. Desfazer: `python3 -B desfaz.py russia-aviso-lena-pillars`.
- Fonte nova: rio Lena, 4.400 km e nascente (Museu Americano de História Natural; Springer).
- Depois de publicar o espelho, olhar `/destinations/yamal-peninsula`, `/en/destinations/lena-pillars` e `/es/destinations/bering-strait`, e rodar "Mapa: guias" e a Busca.
- Não mexi: títulos do Google com 61 a 63 letras em manpupuner (pt, en, fr) e yamal (fr), e descrição com 157 em manpupuner (es).
