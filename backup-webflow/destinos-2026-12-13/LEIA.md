# Destinos: rascunho do Great Blue Hole, Belize (13/12/2026)

## O que tem aqui
- `great-blue-hole-rascunho.json`: o destino novo pronto para criar na coleção Destinos (`6b0837c81c01a8c7356ac72e`, site `5c8fb586e1e6032286bcf1ef`).
  - Tem o `fieldData` completo nas 4 línguas (PT, EN, ES, FR), com os slugs de campo do schema e o `cmsLocaleId` de cada língua.
  - O `corpo` segue a mesma estrutura de Abrolhos e do Thistlegorm: abertura com ficha e números, O que fazer, Mapa, Quando ir, Como chegar, Custos, Segurança, Natureza, História e Fontes. Também traz o JSON-LD.
  - Tamanho do `corpo`: cerca de 15 a 17 mil caracteres por língua, perto de Abrolhos.
  - O arquivo também traz notas sobre os campos de referência, as fotos candidatas e as fontes de cada número.

## Situação
- **Nada foi criado nem alterado no Webflow.** Só foram feitas leituras.
- Slug: `great-blue-hole` (os outros destinos também usam slug em inglês).
- Nome em cada língua:
  - PT: Grande Buraco Azul
  - EN: Great Blue Hole
  - ES: Gran Agujero Azul
  - FR: Grand Trou Bleu
- Categorias: Mergulho, Patrimônio Mundial. Estão traduzidas como na Grande Barreira de Corais.
- Ícone: o mesmo `perereca-mergulho.svg` de Raja Ampat.

## Como o continente é guardado
- `continente` é um campo **Option**, não texto. As opções são:
  - América do Sul
  - **América Central** (`b1781d39465414bac2f2d14da0d8927e`)
  - América do Norte (`238e0940e5cb58e657aef7cd81ef2c80`)
  - Europa
  - África
  - Ásia
  - Oceania
  - Antártida
- O valor é o **mesmo id de opção nas 4 línguas**. O CMS não guarda o nome traduzido. A tradução ("Central America", "América Central", "Amérique centrale") é feita no código do site.
- **A opção "América Central" já existe** e já é usada pelo Parque Nacional Corcovado (Costa Rica), que está publicado. Então o Great Blue Hole não é o primeiro da região: é o segundo. Não é preciso mudar o schema.

## Decisões para o Alberto
1. **Mover o Canal do Panamá para a América Central?** Hoje ele está em "América do Norte" nas 4 línguas (item `6b097e9384c76d636ba9f2bc`, slug `panama-canal`).
   - Para mover, troque só o campo `continente`, de `238e0940e5cb58e657aef7cd81ef2c80` para `b1781d39465414bac2f2d14da0d8927e`, nas 4 variantes:
     - PT `64deae2f4b5dc28b318084c2`
     - EN `6b084c5316d65d07bf2c66dc`
     - ES `6b084c5316d65d07bf2c66dd`
     - FR `6b0db0cbbd280a2da6c9d11f`
   - Os chapéus do corpo ("Mapa da aventura · Expedições · Panamá", "Adventure Map · Expeditions · Panama" etc.) não citam o continente. O texto pode ficar como está.
   - Os outros 15 destinos em "América do Norte" são dos EUA, do Canadá, do Alasca e da Groenlândia, e ficam onde estão.
2. **O menu do rodapé.** A cópia do rodapé no repositório (`revisao/vozes_da_aventura/footer-v3.24.html`) tem um dicionário de tradução com as entradas abaixo, mas nenhuma "América Central":
   - "América do Sul"
   - "América do Norte"
   - "América do Norte e Central" ("North and Central America", "América del Norte y Central", "Amérique du Nord et centrale")

   Se a página de destinos ou o menu passarem a listar "América Central" separada, será preciso:
   - acrescentar "América Central" → "Central America" / "América Central" / "Amérique centrale" nesse dicionário;
   - acrescentar o item no menu "Destinos e mapas", que hoje lista América do Norte, Europa, África e Ásia.

   Não achei em `was-mapa-dados` nenhuma lista fixa de continentes (`CONT_FR` não existe aqui). A home (`v1/home`) não filtra por continente. Se a página de Destinos tiver código próprio no Webflow, vale conferir lá. Ela já deve mostrar o Corcovado em "América Central".
3. **País (Territórios).** Deixei o campo vazio. A coleção Territórios tem 43 itens antigos, por região ("Caribe", "Antártida", "Global"). Não há Belize nem Panamá, e nenhum destino usa esse campo hoje. Não criei nada.
4. **Exploradores.** O rascunho liga o destino a Jacques Cousteau (`6b0855d83bc97bf13e5cef36`). Para manter a simetria, depois de criar o item, acrescente o id novo em "Lugares por onde passou" do perfil de Cousteau.
5. **Foto principal.** A recomendada é a imagem de satélite da NASA, `File:Lighthouse_Reef_Belize.jpg` (Jesse Allen, NASA Earth Observatory, domínio público). Ela é vertical e terá de ser recortada para o card.
   - A legenda e o texto alternativo do rascunho foram escritos para ela.
   - Se preferir uma foto aérea de avião, há a de Sean McAuliffe (CC BY 2.0, no Flickr). Nesse caso, a legenda e o alt mudam.
   - `File:Great_Blue_Hole.jpg` é pequena (662 × 515 px) e tem a autoria duvidosa: a página diz USGS, mas também "Photo by Chris Allnatt".
   - O Wikimedia Commons não abriu desta sessão. Confira autor e licença na página do arquivo antes de enviar.
6. **Distância da costa.** As fontes dão 70 km (Wikipédia) ou 80 km (NASA, Universidade de Frankfurt). O texto diz "cerca de 70 a 80 km".
7. **Os dois mergulhadores mortos.** O texto cita, em uma frase sóbria, que a expedição de 2018 encontrou os restos de dois mergulhadores desaparecidos. Se preferir, essa frase pode sair sem prejuízo do resto.

## Marcadores que faltam preencher
- `{{IMG_HERO}}`: endereço hospedado da foto principal. Aparece no `foto-principal.url`, na abertura do corpo, na figura do mapa e no JSON-LD, nas 4 línguas.
- `{{ASSET_ID_HERO}}`: id do asset, no `foto-principal.fileId`.

## Como criar (quando o Alberto aprovar)
1. Enviar a foto escolhida como asset e substituir os dois marcadores.
2. `create_collection_items` com o item PT: `cmsLocaleIds` `["64deae2f4b5dc28b318084c2"]`, `isDraft: true`.
3. `create_collection_items` de novo, com o `id` do item criado e uma entrada por língua (EN, ES, FR), cada uma com o seu `fieldData` do rascunho.
4. Acrescentar o id novo no perfil de Cousteau (simetria).
5. Publicar primeiro só no subdomínio `was-mirror.webflow.io` e conferir `/destinations/great-blue-hole` nas 4 línguas.

## Números conferidos (com fonte no JSON)
| Dado | Valor | Fontes |
|---|---|---|
| Diâmetro | cerca de 300 m (318 m na Wikipédia) | Wikipédia, NASA |
| Profundidade | 124–125 m | Wikipédia, NASA |
| Idade das estalactites | 153 mil, 66 mil, 60 mil e 15 mil anos | Wikipédia |
| Cousteau e a Calypso | 1971 | Wikipédia, Smithsonian |
| Expedição dos submarinos | 27/11 a 13/12/2018; sulfeto de hidrogênio a ~90 m; garrafas plásticas; restos de 2 mergulhadores | IFLScience, Weather.com, Wikipédia |
| UNESCO | inscrito em 1996; na lista em perigo de 2009 a 2018 (saiu em 26/6/2018) | UNESCO |
| Monumento Natural Blue Hole | 1996, 414 ha, co-gestão da Belize Audubon Society; Half Moon Caye em 1982 | Wikipédia (áreas protegidas de Belize) |
| Testemunho de sedimentos | 30 m, tirado em 2022, 5.700 anos de tempestades; publicado em 2025 | Univ. Frankfurt, ScienceDaily |
| Mergulho | até ~40 m, ~8 min de fundo; travessia de 2 a 3 h; melhor época de abril a junho | Dive Planner Pro, Dive the World, AAA |
| Taxas | US$ 30 (Blue Hole) + US$ 10 (Half Moon Caye) = US$ 40 em dinheiro; passeio ~US$ 300 | belizing.com, Matador |

## Atualização de 13/12/2026, 14:50 UTC: tentativa de criar no Webflow
- O Alberto aprovou criar o item e publicá-lo no espelho.
- **A criação foi bloqueada pela checagem de permissões desta sessão.** Por isso, nada foi criado nem alterado no Webflow:
  - nenhum item novo;
  - o Canal do Panamá não mudou;
  - o perfil de Cousteau não mudou.
- O arquivo `great-blue-hole-para-criar.json` é o rascunho final pronto para enviar, sem marcadores:
  - a foto principal vai por URL da NASA: `https://assets.science.nasa.gov/dynamicimage/assets/science/esd/eo/images/imagerecords/37000/37741/greatbluehole_ali_2009083_lrg.jpg?w=1600`, que o Webflow baixa sozinho;
  - a legenda diz "Imagem: NASA Earth Observatory (Jesse Allen, EO-1/ALI), domínio público", nas 4 línguas;
  - a frase sobre os restos dos dois mergulhadores em 2018 foi mantida.
- Depois de criar o item, troque no `corpo` das 4 línguas a URL da NASA pela URL hospedada no Webflow, lida de `foto-principal.url`.

### Valores atuais, guardados antes de qualquer mudança
- **Canal do Panamá** (`6b097e9384c76d636ba9f2bc`): `continente` = `238e0940e5cb58e657aef7cd81ef2c80` (América do Norte) nas 4 línguas (PT, EN, ES, FR). O item está publicado (`isDraft` false).
- **Jacques Cousteau** (`6b0855d83bc97bf13e5cef36`, coleção `6b0837c0a87db1ef502abe95`): `lugares-por-onde-passou` = `["6b08561cb5c58cdaf4ca77e9", "6b0864fb1b89e1888a781837"]`, igual nas 4 línguas.

### Como desfazer (quando as mudanças forem feitas)
- **Item novo:** passe-o para rascunho com `isDraft: true` ou `unpublish_collection_items`. Nunca apague.
- **Canal do Panamá:** volte o `continente` para `238e0940e5cb58e657aef7cd81ef2c80` nas 4 línguas.
- **Cousteau:** volte `lugares-por-onde-passou` para a lista acima nas 4 línguas.

## 13/12 ~11:58 — Great Blue Hole criado (Destinos)
- Item 6b1eb0e36af55e2e70bdd0ad, slug great-blue-hole, PT/EN/ES/FR, continente América Central, foto NASA hospedada (fileId 6b1eb0e36af55e2e70bdd0a7), explorador Cousteau.
- Cousteau (6b0855d83bc97bf13e5cef36) lugares-por-onde-passou: + 6b1eb0e36af55e2e70bdd0ad nos 4 idiomas.
- Canal do Panamá (6b097e9384c76d636ba9f2bc): continente 238e… → b1781d… (América Central) nos 4 idiomas.
- Como desfazer: arquivar (não apagar) o item 6b1eb0e3…; voltar Cousteau para ["6b08561cb5c58cdaf4ca77e9","6b0864fb1b89e1888a781837"]; voltar Panamá para 238e0940e5cb58e657aef7cd81ef2c80; publicar só no espelho.

---

# Destinos: rascunho da Ilha de Ometepe, Nicarágua (13/12/2026)

- Arquivo: `ometepe-rascunho.json`, mesma estrutura do Great Blue Hole (fieldData nas 4 línguas, `corpo` com as mesmas seções, JSON-LD, fotos candidatas e fontes de cada número).
- **Nada foi criado nem alterado no Webflow.** Só leituras.
- Slug: `ometepe` (os destinos usam slug em inglês e ilhas com nome próprio ficam sem sufixo, como `bali`, `tahiti`, `azores`).
- Nomes: PT Ilha de Ometepe · EN Ometepe Island · ES Isla de Ometepe · FR Île d’Ometepe.
- Categoria: Vulcões / Volcanoes / Volcanes / Volcans. Ícone: `perereca-vulcao.svg` (o mesmo do Stromboli).
- Continente: América Central (`b1781d39465414bac2f2d14da0d8927e`).
- Explorador ligado: **Gil González Dávila** (`6b09a9d8aa59617e9223697a`), que em 1523 chegou às terras de Nicarao, na margem do lago diante da ilha. Depois de criar o item, acrescente o id novo em "Lugares por onde passou" do perfil dele (hoje vazio).
- Tamanho do `corpo`: cerca de 17 a 18 mil caracteres (um pouco acima do Great Blue Hole por causa do mapa e da história).

## Foto principal
- Recomendada: Commons `Ometepe Island with Concepcion Volcano - From Lake Nicaragua - Nicaragua - 01 (31377352020).jpg`, de Adam Jones, CC BY-SA 2.0, 3.648 × 2.736 px. Vai para o pipeline de fotos do repositório (campo `commons_arquivo`).
- Autor e data conferidos no Flickr (Adam Jones, Ph.D., foto de 18/12/2016). Hoje o Flickr mostra CC BY 2.0; o Commons registrou a série como CC BY-SA 2.0 na importação de 2017. As duas permitem o uso; o crédito usa CC BY-SA 2.0. **Confira a página do arquivo no Commons** (não abriu desta sessão) e se a imagem bate com o alt ("a ilha e o cone do Concepción vistos de um barco no lago").
- Alternativas (todas horizontais, acima de 3.000 px): a foto 02 da mesma série (3.648 × 2.736); o Maderas visto do lago, também de Adam Jones (3.648 × 2.736); `Concepción volcano - Ometepe island.jpg`, com nuvem lenticular (3.419 × 2.266, autor e licença não vistos). A foto da ISS da NASA foi descartada (satélite e pequena).

## Pontos para o Alberto conferir
1. **Altura do Concepción.** O Smithsonian dá 1.700 m; mapas antigos, a UNESCO e a Wikipédia dão 1.610 m. O texto diz "cerca de 1.700 m" e explica a diferença na seção Natureza.
2. **Avisos de viagem.** O texto diz, numa frase, que os EUA recomendam reconsiderar a viagem (nível 3, maio de 2026) e que o Canadá pede alto grau de cautela, e manda ler o aviso do próprio país. Pode sair, se preferir.
3. **Preços** (balsa ~US$ 3, guia ~US$ 20–25, entradas US$ 3–10) vêm de guias de viagem de 2025–2026, não de fonte oficial.
4. **Mark Twain** só viu a ilha do vapor, em dezembro de 1866; o texto diz isso.

## Números conferidos (com fonte no JSON)
| Dado | Valor | Fontes |
|---|---|---|
| Área / comprimento | 276 km² / 31 km | Wikipédia, UNESCO (53.860 ha da reserva inclui o lago em volta) |
| Concepción | ~1.700 m (1.610 m em fontes antigas); cratera de 250 m; explosão em 16/5/2024 | Smithsonian GVP |
| Maderas | 1.394 m, lagoa na cratera, sem erupções históricas | UNESCO, Wikipédia |
| Reserva da Biosfera | 2010 (lei nacional em 2013) | UNESCO, ViaNica, UCR |
| População | ~30 a 35 mil (29.684 no censo de 2005; 34.090 em 2023) | UNESCO, Wikipédia |
| Petróglifos | 73 sítios, ~1.700 painéis em 1.400 rochas (1995–1999) | Wikipédia |
| Lago da Nicarágua | 8.264 km², tubarões-touro | Wikipédia |
| Balsa / subidas | ~1 h; Concepción 8–11 h, Maderas 6–8 h, guia obrigatório | Vagrants of the World (dez. 2026) |
| Aeroporto de Moyogalpa | aberto em 2014 | Wikivoyage |

---

# Tikal, Guatemala (rascunho de 13/12/2026)

- Arquivo: `tikal-rascunho.json`, mesmo formato do Great Blue Hole (4 línguas, corpo de 16,5 a 17,4 mil caracteres).
- **Nada foi criado no Webflow.** Só leituras.
- Slug: `tikal`. Nome: "Tikal" nas 4 línguas.
- Categorias: Parques nacionais, Patrimônio Mundial, Patrimônio histórico (com as traduções já usadas em Fiordland e na Base Vernadsky).
- Ícone: `perereca-parque-nacional.svg`, o mesmo do Corcovado e da Serra da Capivara. Não existe ícone de ruínas na coleção.
- Continente: América Central (`b1781d39465414bac2f2d14da0d8927e`).
- Exploradores: vazio. A coleção Grandes exploradores não tem Stephens, Catherwood, Maudslay, Maler nem Modesto Méndez.
- Foto (revista para o padrão de alta resolução): `Tikal_-_view_from_Temple_IV.jpg` (Commons), de Uvtarex, CC BY-SA 4.0, 4.000 × 1.800 px. É a vista clássica do alto do Templo IV sobre a floresta, panorâmica.
  - Alternativas:
    - `Gran_Plaza_with_Temple_I_-_Tikal_Archaeological_Site_-_Peten_-_Guatemala_(15684347430).jpg`, de Adam Jones, CC BY-SA 2.0, 3.648 × 2.736 px;
    - `Tikal_Temple_IV_panorama.jpg`, CC BY-SA 3.0, 15.815 × 2.021 px.
  - O Commons não abriu desta sessão. Confira autor e licença pela API antes de enviar.
- Pontos a conferir:
  - A altura do Templo IV varia conforme a fonte (64,6 m, 65 m ou 70 m). O texto diz "cerca de 65 a 70 m"; os números grandes do topo dizem 70 m.
  - Tarifas para estrangeiros (AGN e portal do Ministério da Cultura): Q150 a entrada, Q100 o amanhecer ou o entardecer, Q30 o museu, Q50 Uaxactún, Q50 o camping. O preço do guia não está publicado.
  - Os meses da estação seca e da chuvosa vêm de fontes gerais de viagem, sem um dado oficial de clima.

---

# Copán, Honduras (rascunho de 13/12/2026)

- Arquivo: `copan-rascunho.json`, mesmo formato (4 línguas, corpo de 16,1 a 16,9 mil caracteres).
- **Nada foi criado no Webflow.**
- Slug: `copan`. Nome: "Copán" nas 4 línguas.
- Categorias: Patrimônio Mundial, Patrimônio histórico. Não pus "Parques nacionais", porque Copán é parque arqueológico.
- Ícone: `perereca-parque-nacional.svg`, o mesmo de Tikal.
- Continente: América Central.
- Exploradores: vazio. Stephens, Catherwood e Maudslay não estão na coleção. Se um dia entrarem, ligue Stephens e Catherwood a Copán; Maudslay serve para Copán e Tikal.
- Foto (revista para o padrão de alta resolução): `Hieroglyphic_Stairway_of_Copán_(40008951705).jpg` (Commons), de Hans Birger Nilsen, CC BY-SA 2.0, 3.227 × 2.030 px, horizontal.
  - Alternativas:
    - `Copan,_Hieroglyphic_Stairway_(15958739725).jpg`, de Arian Zwegers, 3.456 × 5.184 px, vertical;
    - `Copán_Ballcourt.jpg`, 1.280 px, pequena demais.
  - Há também uma vista geral da Grande Praça, de Gerd Eichmann (CC BY-SA 4.0). Não achei o nome do arquivo.
- Pontos a conferir:
  - Número de glifos da escadaria: a UNESCO diz "mais de 1.800"; outras fontes dizem "mais de 2.000" ou cerca de 2.200. O texto usa 1.800+.
  - García de Palacio: a UNESCO diz 1570, outras fontes dizem 1576. O texto diz "década de 1570".
  - O ponto de El Florido no mapa tem coordenadas aproximadas.
  - Tarifas para estrangeiros, conforme a página oficial lida em outubro de 2026:
    - parque com Las Sepulturas: US$ 20;
    - túneis: US$ 15;
    - Museu de Escultura: US$ 10;
    - Museu Regional: US$ 5.
  - O horário de abertura não foi confirmado numa fonte oficial. O texto diz só "na abertura, pela manhã".

---

# Destinos: rascunho do Parque Nacional Tortuguero, Costa Rica (13/12/2026)

- Arquivo: `tortuguero-national-park-rascunho.json`, mesma estrutura do Great Blue Hole.
- **Nada foi criado nem alterado no Webflow.** Só leituras.
- Slug: `tortuguero-national-park`, no mesmo padrão de `corcovado-national-park` e `manu-national-park` (e não `tortuguero`).
- Nomes: PT/ES Parque Nacional Tortuguero · EN Tortuguero National Park · FR Parc national de Tortuguero.
- Categoria: Parques nacionais (como o Corcovado). Ícone: `perereca-parque-nacional.svg` (o mesmo do Corcovado). Continente: América Central.
- Corcovado: o texto não repete o conteúdo dele (macacos, antas, Sirena). Cita o Corcovado uma vez, com link, como o contraponto do Pacífico (floresta funda e trilhas longas; Tortuguero é água, canais e praia à noite).
- Explorador: **campo vazio.** Archie Carr não está em Grandes exploradores. A História cita e linka **Cristóvão Colombo**, cuja frota desceu essa costa em setembro de 1502 a caminho de Cariay (Limón). Se quiser a ligação formal, acrescente o id de Colombo no campo (ele passou ao largo, não desembarcou).
- Sugestão: *The Windward Road* (Archie Carr, 1956) seria o livro natural deste destino, se entrar na Literatura recomendada. Archie Carr também daria um bom perfil novo em Grandes exploradores.
- Tamanho do `corpo`: cerca de 17 a 18 mil caracteres.

## Foto principal
- Recomendada: Commons `Caño Harold 3 (5617552858).jpg`, de caspar s, **CC BY 2.0** (conferida no Flickr), 3.504 × 2.336 px, horizontal. Um dos canais do parque. Vai para o pipeline (`commons_arquivo`).
- Não vi a imagem: o alt ("um canal de água escura entre paredes de floresta tropical") foi escrito a partir do título. Confira.
- Alternativas: `Caño Harold 2 (5616964189).jpg` (mesmo autor, CC BY 2.0 conferida, 3.504 × 2.336); `Tortuguero Palm Forests.JPG` (KTWL, 3.888 × 2.592, licença não vista). Não achei no Commons uma foto grande e de licença clara de tartaruga desovando em Tortuguero.

## Pontos para o Alberto conferir
1. **Área.** As fontes oficiais variam: 76.937 ha (Visit Costa Rica e folheto do SINAC: 26.653 em terra e 50.284 no mar) e 77.032 ha (Delfino, 2025). O texto diz "cerca de 77 mil ha, 2/3 marinhos".
2. **Criação.** Decreto de 24/9/1970 e Lei 5680 de 1975. O texto dá as duas datas; o número de destaque é 1970.
3. **Taxas**: entrada de US$ 15 + impostos (crianças US$ 5), bilhete da desova de poucos dólares, guia de US$ 20 a 25. Vêm de guias de viagem, não de tabela oficial do SINAC.
4. **Onças e tartarugas.** O texto cita o aumento de 1 para 198 tartarugas mortas por onças (1981–2013) e a conclusão do estudo de que isso não ameaça a população. Pode sair, se preferir.

## Números conferidos (com fonte no JSON)
| Dado | Valor | Fontes |
|---|---|---|
| Criação | decreto de 24/9/1970; Lei 5680 em 1975 | Visit Costa Rica, Delfino |
| Área | ~77 mil ha (26.653 terra + 50.284 mar) | Visit Costa Rica, SINAC, Delfino |
| Ramsar | 1996 | SINAC, Wikipédia |
| Desova | tartaruga-verde jul.–out. (pico em agosto); couro mar.–mai.; turnos 20h e 22h | Rough Guides, SINAC |
| Ninhos | +600% dos anos 1960 a 2012 | Sea Turtle Conservancy |
| Archie Carr | início em 1955; livro em 1956; grupo em 1959 | Sea Turtle Conservancy |
| Praia | ~29–30 km | Revista de Biología Tropical |
| Onças | 1 tartaruga em 1981, 198 em 2013 | Revista de Biología Tropical |
| Visitantes em 2025 | 183.438 + 29.749 (~213 mil) | SINAC/ACTo, boletim de 2025 |
| Chuva | mais de 3.500 mm por ano | Rough Guides |
| Acesso | La Pavona ~1h15–1h30 de barco; Moín 3–4 h; voos ~30 min | Visit Costa Rica, Rough Guides |
| Colombo | ancorou diante de Limón em 25/9/1502 | Wikipédia |

---

# Vulcão de Santa Ana (Ilamatepec), El Salvador (rascunho de 13/12/2026)

- Arquivo: `santa-ana-volcano-rascunho.json`, mesmo formato (4 línguas, corpo de 15,4 a 16,2 mil caracteres).
- **Nada foi criado no Webflow.**
- Slug: `santa-ana-volcano`. Segue o padrão em inglês da coleção (`villarrica-volcano`, `santorini-volcano`). Se preferir `volcan-de-santa-ana`, troque nas 4 línguas e na URL do JSON-LD.
- Nome em cada língua:
  - PT: Vulcão de Santa Ana
  - EN: Santa Ana Volcano
  - ES: Volcán de Santa Ana
  - FR: Volcan de Santa Ana
- Categorias: Vulcões, Parques nacionais, Trekking.
- Ícone: `perereca-vulcao.svg`, o mesmo do Etna e do Villarrica.
- Exploradores: vazio.
- Foto: `Cratère_du_Volcan_de_Santa_Ana,_Salvador.jpg` (Commons), de Emberlifi, CC BY-SA 4.0. Mostra a lagoa da cratera.
  - Tem 2.592 × 1.944 px, abaixo dos 3.000 px desejados.
  - Antes de enviar, confira pela API `Ilamatepec_Lake.jpg` (5.712 × 3.213 px) e `Ilamatepec_Lake_wide.jpg` (4.032 × 2.268 px). Não consegui ler o autor nem a licença delas. Se forem livres, são melhores; só muda o crédito da legenda.
  - Outra alternativa: `Cerro_Verde_from_Santa_Ana_Volcano.jpg`, de Dead.rabbit, 4.032 × 2.268 px. Não mostra a cratera.
- Pontos a conferir:
  - **Tarifas.** O El Diario de Hoy, em março de 2026, deu para a entrada:
    - estrangeiros: US$ 6;
    - centro-americanos: US$ 3;
    - salvadorenhos: US$ 1.

    Uma reportagem de 2025 dava US$ 3 para estrangeiros. O texto cita os dois valores. O guia custa cerca de US$ 3 a 5 por pessoa, e o pagamento é só em dinheiro.
  - **Horários** (El Diario de Hoy, agosto de 2026): nos dias úteis, das 7h30 às 11h30. O nascer do sol é só nos fins de semana, com saída às 3h30.
  - **Mortos em 2005.** O texto diz "duas pessoas morreram", segundo a Wikipédia e a imprensa da época. O Smithsonian (GVP) não dá esse número na parte que li.
  - **Nome Ilamatepec.** A tradução "cerro da anciã" é a corrente, mas há historiadores que questionam o termo (artigo da UES). O texto menciona a dúvida com suavidade.
  - **Ônibus.** O ônibus de Santa Ana ao Cerro Verde está descrito de forma genérica, sem número de linha nem horários.

## 13/12 ~12:12 — Great Blue Hole: foto de capa trocada (Alberto não gostou da imagem de satélite)
- Item 6b1eb0e36af55e2e70bdd0ad, 4 idiomas: foto-principal agora é Belize_Blue_Hole.jpg (The TerraMar Project, CC BY 2.0, Wikimedia Commons), hospedada no Webflow: fileId 6b1eb4c156443cdea6b14e8c (…_Belize_Blue_Hole-9ef49f3b-1600.webp), vinda de v1/leves-h via jsDelivr.
- Corpo (4 idiomas): img do topo e do mapa, alt do topo, legenda (com links para CC BY 2.0 e a página do Commons), crédito "Foto: The TerraMar Project…" e "image" do JSON-LD trocados. O link da NASA continua nas fontes.
- Antes: great-blue-hole-corpo-antes-troca-foto.json (corpos dos 4 idiomas); foto antiga fileId 6b1eb0e36af55e2e70bdd0a7 (NASA, satélite).
- Como desfazer: voltar foto-principal para fileId 6b1eb0e36af55e2e70bdd0a7 e o corpo para o do arquivo "antes" em cada idioma; publicar só no espelho.

## 13/12 ~12:23 (Brasília) — Ometepe e Tortuguero criados nos 4 idiomas (CMS, sem publicar)
- Ometepe: item 6b1eb5854346e4c7a4cd58e1, slug `ometepe`, PT/EN/ES/FR. Foto trocada para o pôr do sol (Claude Humbert, CC BY 3.0) — a primeira tinha o cume nas nuvens.
- Tortuguero: item 6b1eb59149653eeccf2fa56d, slug `tortuguero-national-park`, PT/EN/ES/FR. Sem explorador.
- Gil González Dávila (6b09a9d8aa59617e9223697a): `lugares-por-onde-passou` era [] nos 4 idiomas (backup em gil-gonzalez-lugares-antes.json); agora ["6b1eb5854346e4c7a4cd58e1"].
- Payloads enviados: ometepe-*.json e tortuguero-national-park-*.json nesta pasta.
- Como desfazer: voltar `lugares-por-onde-passou` de Gil para [] nos 4 idiomas; marcar os dois itens como rascunho (isDraft true) — não apagar.

## 13/12 12:08–12:30 BRT — Tikal, Copán e Vulcão de Santa Ana criados no CMS (PT/EN/ES/FR)

| slug | item id | foto (fileId) |
|---|---|---|
| tikal | 6b1eb5f53abe361cc1c1a9fc | 6b1eb5f53abe361cc1c1a9f7 (Temple_of_the_Great_Jaguar, Dennis G. Jarvis, CC BY-SA 2.0) |
| copan | 6b1eb78fd9c0e59655f6a563 | 6b1eb78fd9c0e59655f6a55e (Escadaria Hieroglífica, Hans Birger Nilsen, CC BY-SA 2.0) |
| santa-ana-volcano | 6b1eb8c26af55e2e70beaf4b | 6b1eb8c26af55e2e70beaf3b (Ilamatepec_Lake, Dead.rabbit, CC BY-SA 4.0) |

- Fotos vistas antes de usar. Tikal: o panorama do Templo IV do rascunho foi trocado pelo Templo do Grande Jaguar (o panorama tinha um corrimão com placa "NO SUBIR A LA BARANDA" em primeiro plano e templos minúsculos). Legenda, alt e crédito reescritos nos 4 idiomas.
- Santa Ana: crédito corrigido de "Emberlifi" para "Dead.rabbit, CC BY-SA 4.0" (autor real do arquivo Ilamatepec_Lake.jpg); alt reescrito.
- Copán: a foto é um detalhe dos glifos da escadaria, não uma vista ampla. Candidata a troca.
- Sem exploradores ligados. Itens não publicados pelo fork (publicação do espelho fica com o agente principal).
- fieldData final de cada idioma em publicado/<slug>-<idioma>-final.json.

**Como desfazer:** marcar isDraft=true nos 3 itens (todos os idiomas) e republicar o espelho. Não apagar itens nem assets.

---

# Caribe, lote 2 (13/12/2026, fork do lote 2)

Gerador: `ferramentas/destinos/gerar.py` (mesmo HTML de Tikal/Copán) e textos em `ferramentas/destinos/caribe/<slug>.py`.
O fieldData final de cada língua fica em `backup-webflow/destinos-2026-12-13/caribe-lote2/<slug>-<lang>.json`.
Capas: `commons-capas.txt` → Action → `v1/leves-h/<chave>-1600.webp` → URL do Worker no `foto-principal` (o Webflow hospeda a foto).

## Port Royal e Blue Mountains (Jamaica)
- Item `6b1ed286c0211de1b05917d9`, slug `port-royal`, PT/EN/ES/FR, continente América Central e Caribe (`b1781d…`), criado às 14h14–14h20.
- Foto: Blue and John Crow Mountains - 55368486359.jpg (xiquinhosilva, CC BY 4.0), fileId `6b1ed286c0211de1b059178d`.
- Explorador: Cristóvão Colombo (`6b0856235f93b80c34cee04c`).
- Como desfazer: `unpublish_collection_items` ou `isDraft: true` no item. Nunca apagar.

## Citadelle Laferrière (Haiti)
- Item `6b1ed4726ee1c43ca5373384`, slug `citadelle-laferriere`, PT/EN/ES/FR, criado às 14h22–14h28.
- Foto: Citadelle Laferrière Aerial View.jpg (SPC Gibran Torres, Exército dos EUA, domínio público), fileId `6b1ed4716ee1c43ca537334d`.
- Explorador: Cristóvão Colombo. Aviso de segurança (EUA nível 4, Canadá "évitez tout voyage", 2026) nas 4 línguas.
- Como desfazer: `unpublish_collection_items` ou `isDraft: true`. Nunca apagar.

## Colombo — lugares por onde passou
- Antes (4 línguas): `["6b08657cb212b4f6a934c20e","6b0960e21f4c3e84bbe71798"]` (salvo em `caribe-lote2/colombo-lugares-antes.json`).
- Depois: + `6b1ed286c0211de1b05917d9` (Port Royal) e `6b1ed4726ee1c43ca5373384` (Citadelle).
- Como desfazer: voltar a lista "antes" nas 4 línguas.

## Pendentes do lote 2 (não criados): Trinidad e Tobago, Dominica, Santa Lúcia
- Capas já geradas em `v1/leves-h/` e servidas pelo Worker:
  - `Caroni_Swamp_Trinidad-47d508ff-1600.webp` (Bas Leenders, CC BY-SA 2.0) — sugestão: destino "Pitch Lake e Caroni", capa do pântano de Caroni.
  - `Dominica_Boiling_Lake-41352237-1600.webp` (Bayukjdr, CC BY-SA 4.0).
  - `Gros_and_Petit_Pitons-d4c7ccc8-1600.webp` (xiquinhosilva, CC BY 4.0).
- Fatos já conferidos (13/12): Pitch Lake ~40 ha, ~76 m, Raleigh 1595, Colombo em Trinidad 1498; Boiling Lake 2º maior lago quente do mundo, trilha ~13 km ida e volta com guia obrigatório, Morne Trois Pitons UNESCO 1997; Pitons Management Area UNESCO 2004, 2.909 ha, Gros Piton 770 m, Petit Piton 743 m, Sulphur Springs.

## Boiling Lake (Dominica) — 13/12, 14h31–14h38
- Item `6b1ed6c2fb5c3b301289ec7b`, slug `boiling-lake`, PT/EN/ES/FR, região América Central e Caribe, isDraft false.
- Foto: `Dominica Boiling Lake.jpg` (Bayukjdr, CC BY-SA 4.0), hospedada no Webflow (fileId `6b1ed6c1fb5c3b301289ec22`), vinda do Worker `v1/leves-h/Dominica_Boiling_Lake-41352237-1600.webp`.
- Texto: `ferramentas/destinos/caribe/boiling_lake.py`; payloads em `caribe-lote2/boiling-lake-*.json`.
- Explorador: Colombo (batizou a ilha em 3/11/1493). Colombo `lugares-por-onde-passou` + `6b1ed6c2fb5c3b301289ec7b` nas 4 línguas; lista anterior em `caribe-lote2/colombo-lugares-antes-boiling-lake.json`.
- Taxas: tabela oficial do Serviço Florestal (US$ 8 visita / 20 dia / 50 semana, "sujeita a revisão"); outras fontes citam US$ 5/12. O texto dá as duas informações.
- Como desfazer: marcar o item como rascunho (isDraft true) nas 4 línguas e voltar a lista de Colombo para a do arquivo "antes"; publicar só o espelho. Nada foi apagado.

## Santa Lúcia — Pitons e Soufrière (13/12, 14h32–14h40)
- Item `6b1ed6db84b7275cc79bdec7`, slug `pitons-saint-lucia`, 4 línguas, isDraft false, continente América Central e Caribe.
- Capa: Gros_and_Petit_Pitons-d4c7ccc8-1600.webp (xiquinhosilva, CC BY 4.0), hospedada no Webflow (fileId 6b1ed6da84b7275cc79bdec2).
- Gerador: `ferramentas/destinos/caribe/pitons.py`; payloads em `caribe-lote2/pitons-saint-lucia-{pt,en,es,fr}.json`.
- Exploradores: nenhum ligado. A "descoberta" por Colombo em 13/12/1502 é lenda, e o texto diz isso; não há base para ligar o perfil dele.
- Preços (Gros Piton ~US$ 50 com guia, Tet Paul ~US$ 10, Sulphur Springs US$ 10–15, pulseira da reserva ~US$ 5) vêm de guias e imprensa, não de tabela oficial.
- Como desfazer: marcar o item como rascunho (isDraft true) ou despublicar nas 4 línguas; não apagar.

## 13/12 14h33–14h40 — Trinidad e Tobago: Pitch Lake e Caroni (fork próprio)
- Item `6b1ed6cf89128d65b5f2645c`, slug `pitch-lake-caroni`, continente América Central e Caribe, 4 línguas, isDraft false.
- Capa: Caroni_Swamp_Trinidad.jpg (Bas Leenders, CC BY-SA 2.0), Webflow fileId `6b1ed6ce89128d65b5f2642a`.
- Texto: ferramentas/destinos/caribe/pitch_caroni.py; payloads em caribe-lote2/pitch-lake-caroni-{pt,en,es,fr}.json.
- Explorador ligado: Colombo (`6b0856235f93b80c34cee04c`). Raleigh não tem perfil (só citado no texto).
- Colombo `lugares-por-onde-passou`: lista anterior em caribe-lote2/colombo-lugares-antes-pitch.json; acrescentado `6b1ed6cf89128d65b5f2645c` nas 4 línguas.
- Como desfazer: marcar o item como rascunho (isDraft true) ou despublicar, sem apagar; em Colombo, voltar a lista do backup nas 4 línguas.

## 13/12 14h07–14h52 — Caribe, lote 3 (fork próprio): 5 destinos
Todos com continente América Central e Caribe, 4 línguas, isDraft false, publicados só no espelho. Payloads em `caribe-lote3/<slug>-{pt,en,es,fr}.json`; geradores em `/home/claude/b3` (build.py, d9–d13.py, mk.py), não versionados.
- **São Vicente e Granadinas**: item `6b1ed4fc394fe5d4c1630cdd`, slug `la-soufriere-and-tobago-cays`, ícone vulcão. Capa Tobagocays2018.jpg (Stefan Schäfer, Lich, CC BY-SA 4.0), fileId `6b1ed4fb394fe5d4c1630cd8`. Sem explorador.
- **Granada**: item `6b1ed65088f9382ca34a7059`, slug `molinere-and-grand-etang`, ícone mergulho. Capa Great Anse beach, Grenada.jpg (Ian Gratton, CC BY 2.0), fileId `6b1ed65088f9382ca34a7055`. Sem explorador.
- **Barbados**: item `6b1ed65131b70066b7351771`, slug `harrisons-cave`, ícone caverna. Capa Harrisons Cave (6835262484).jpg (Berit from Redhill/Surrey, UK, CC BY 2.0), fileId `6b1ed65131b70066b735174e`. Sem explorador.
- **Antígua e Barbuda**: item `6b1ed651f5ae49fdc4df899a`, slug `nelsons-dockyard`, ícone parque nacional. Capa Antigua Shirley's Heights English Harbour.jpg (Dr. Thomas Liptak, CC BY 4.0), fileId `6b1ed651f5ae49fdc4df8996`. Explorador: Colombo.
- **São Cristóvão e Névis**: item `6b1ed6529558554e0a505892`, slug `brimstone-hill-fortress`, ícone parque nacional. Capa Brimstone Hill Fortress National Park - 51014292952.jpg (Flickr "Thank You (23 Millions+) views", CC BY 2.0), fileId `6b1ed6529558554e0a50588e`. Explorador: Colombo.
- Colombo `lugares-por-onde-passou` NÃO foi alterado por este lote (evitar conflito com os outros forks).
- Como desfazer: marcar os 5 itens como rascunho (isDraft true) nas 4 línguas e republicar o espelho; não apagar.
