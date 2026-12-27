# Tribunal da História, lote 2: ligar de volta e correções (27/12/2026)
**Nada daqui foi aplicado.** As ligações só entram com os casos no ar. As correções da parte 2 podem entrar antes.
Os textos dos perfis e guias foram lidos na cópia de 22/12 (`backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/`, um `.json.gz` por coleção). **Reler no CMS antes de montar a fila.** Nenhuma página foi aberta.

## 1. Quem ganha ligação
Texto da ligação = nome do caso na língua (`saida/<caso>.json`, campo `name`). Endereço = `/court-of-history/<slug>`, com `/en`, `/es`, `/fr`.

| Caso (slug) | Primeiro | Também |
|---|---|---|
| Scott (`scott-south-pole-error-or-bad-luck`) | /explorers/robert-falcon-scott (`6b0855db16d65d07bf30ddad`), /historic-expeditions/terra-nova-expedition (`6b196da1f34e427ee4dbba66`) | /explorers/edward-wilson (`6b1ed9fadca1a7fee4c20e18`), /explorers/roald-amundsen, /historic-expeditions/amundsen-south-pole, /mishaps/cherry-garrard-penguin-eggs, /destinations/scott-shackleton-huts-ross-island, /indicacoes-de-literatura/scotts-last-expedition |
| Nilo (`who-found-the-source-of-the-nile`) | /explorers/john-hanning-speke (`6b0855f0c3e3a9e5baa52dc3`), /explorers/richard-burton (`6b0855df9a0d28e18dcbc66c`), /explorers/sidi-mubarak-bombay | /explorers/james-bruce, /explorers/henry-morton-stanley, /explorers/david-livingstone, /mishaps/speke-beetle-ear, livros discovery-of-the-source-of-the-nile, explorers-of-the-nile, the-white-nile, the-blue-nile-moorehead |
| Machu Picchu (`who-discovered-machu-picchu`) | /accidental-discoveries/machu-picchu-lost-found, /explorers/hiram-bingham (`6b2270a3ee5134d8c8837742`) | /destinations/machu-picchu, /destinations/cusco-sacred-valley, /destinations/choquequirao |
| Darwin ou Wallace (`darwin-or-wallace-evolution`) | /explorers/alfred-russel-wallace (`6b0855f4b685dcb63cdf7651`), /explorers/charles-darwin (`6b08393a94b1cb38e19c613f`), /explorers/ali-wallace | /historic-expeditions/beagle-voyage, livros the-malay-archipelago, on-the-origin-of-species, the-heretic-in-darwins-court |
| Elcano ou Enrique (`first-around-the-world-elcano-or-enrique`) | /explorers/juan-sebastian-elcano (`6b0855e35f93b80c34cea58b`), /explorers/ferdinand-magellan (`6b0855f33bc97bf13e5d216a`), /historic-expeditions/magellan-elcano-circumnavigation (`6b193f61e6fe2797e9e734fe`) | ficha /explorers/enrique-of-malacca quando entrar no ar: ligar nos dois sentidos (pôr em `ligacoes` do caso) |
| Piri Reis (`piri-reis-map-antarctica`) | /explorers/piri-reis (`6b1ee8c03abe361cc1c8bea4`), na frase que já rejeita a tese de Hapgood | /world/antarctica, /content/maps, /destinations/istanbul |
| Gusmão (`did-bartolomeu-de-gusmao-fly-1709`) | /explorers/bartolomeu-de-gusmao (`6b1eeb7082e7fe3f352b72eb`), /court-of-history/first-flight-santos-dumont-wright-brothers | /explorers/alberto-santos-dumont |
| Cerro Torre (`did-maestri-climb-cerro-torre-1959`) | /destinations/los-glaciares-national-park (`6b08543927c6d7df4020e1ef`), linha do tempo, 1959; /explorers/reinhold-messner | /galerias/valter-patrial-patagonia, /court-of-history/bonatti-k2-1954-oxygen (Mauri e Bonatti foram à mesma montanha em 1958) |

## 2. Correções pedidas nos retornos
Arquivos `v1/*.json` têm nome fixo e são trocados no lugar (ver `perfis-antartica/LEIA.md`). O francês do Neste dia e da Linha do tempo depende da frase em português: a chave nova entra e a antiga fica.

### 2.1 Speke "descobriu" o lago
O fato em destaque tem ainda um erro de data: põe o lago em 1862. Foi em 1858; 1862 é a saída do Nilo.

**Perfil (CMS), 4 lugares**
| Onde | Hoje | Troca |
|---|---|---|
| Fato, pt | Descobriu o Lago Vitória e a saída do Nilo, nas Cataratas Ripon, em 1862 | Foi o primeiro europeu a ver o Lago Vitória, em 1858, e a saída do Nilo, nas Cataratas Ripon, em 1862 |
| Fato, en | Discovered Lake Victoria and the outflow of the Nile, at Ripon Falls, in 1862 | Was the first European to see Lake Victoria, in 1858, and the outflow of the Nile, at Ripon Falls, in 1862 |
| Fato, es | Descubrió el lago Victoria y la salida del Nilo, en las cataratas Ripon, en 1862 | Fue el primer europeo en ver el lago Victoria, en 1858, y la salida del Nilo, en las cataratas Ripon, en 1862 |
| Fato, fr | Il découvrit le lac Victoria et la sortie du Nil, aux chutes Ripon, en 1862 | Il fut le premier Européen à voir le lac Victoria, en 1858, et la sortie du Nil, aux chutes Ripon, en 1862 |
| Linha do tempo | Descobre o Lago Vitória. / Discovers Lake Victoria. / Descubre el lago Victoria. / Découvre le lac Victoria. | É o primeiro europeu a ver o Lago Vitória. / Is the first European to see Lake Victoria. / Es el primer europeo en ver el lago Victoria. / Est le premier Européen à voir le lac Victoria. |
| Número em destaque | descoberta do Lago Vitória / discovery of Lake Victoria / descubrimiento del lago Victoria / découverte du lac Victoria | chegada ao Lago Vitória / arrival at Lake Victoria / llegada al lago Victoria / arrivée au lac Victoria |
| Abertura e linha do tempo de 1875 | A sua descoberta / His discovery / Su descubrimiento / Sa découverte | A sua conclusão / His conclusion / Su conclusión / Sa conclusion (acertar o gênero em es e fr) |

**Descrição de busca do perfil** (lida em `v1/busca/indice.json`; o texto mora no CMS)
- pt: "o explorador inglês que descobriu o Lago Vitória e a saída do Nilo" → "o primeiro europeu a ver o Lago Vitória e a saída do Nilo"
- en: "the English explorer who discovered Lake Victoria and the Nile's outflow" → "the first European to see Lake Victoria and the Nile's outflow"
- es: "el explorador inglés que descubrió el lago Victoria y la salida del Nilo" → "el primer europeo en ver el lago Victoria y la salida del Nilo"
- fr: "l’explorateur anglais qui découvrit le lac Victoria et la sortie du Nil" → "le premier Européen à voir le lac Victoria et la sortie du Nil"

**Mapa da aventura:** `v1/mapa-aventura/exploradores/exploradores-2-{pt,en,es,fr}.json`, `e[153].t` (origem: `ferramentas/mapa-exploradores/fichas/`)
- pt: Foi o primeiro europeu a ver o Lago Vitória, em 1858, e o lugar onde o Nilo sai do lago, nas Cataratas Ripon, em 1862.
- en: He was the first European to see Lake Victoria, in 1858, and the place where the Nile leaves the lake, at Ripon Falls, in 1862.
- es: Fue el primer europeo en ver el lago Victoria, en 1858, y el lugar donde el Nilo sale del lago, en las cataratas Ripon, en 1862.
- fr: Il fut le premier Européen à voir le lac Victoria, en 1858, et l’endroit où le Nil sort du lac, aux chutes Ripon, en 1862.

**Perfil de Burton, só em francês:** "Speke partit seul vers le nord et découvrit le lac Victoria" → "…et atteignit le lac Victoria". Na ficha de Burton em `exploradores-2-fr.json`, `e[228].t`: "découvrit le lac Tanganyika avec Speke" → "atteignit le lac Tanganyika avec Speke".

**Neste dia, 15/09/1864** (`v1/neste-dia/neste-dia-dados.json`; francês em `neste-dia-fr.json`, `2b4a3fc9` → `4ff7ca0f`). Achado novo: diz que Speke chegou ao lago **com** Burton. Burton ficou doente em Tabora, como diz o nosso perfil dele.
- pt: "Com Burton, foi o primeiro europeu a chegar ao lago Vitória, em 1858, e em 1862 encontrou as quedas de Ripon" → "Foi o primeiro europeu a ver o lago Vitória, em 1858, e em 1862 chegou às quedas de Ripon"; fim: "Mais tarde se confirmou que ele estava certo sobre a saída do lago."
- en: "With Burton he was the first European to reach Lake Victoria, in 1858, and in 1862 he found the Ripon Falls" → "He was the first European to see Lake Victoria, in 1858, and in 1862 he reached Ripon Falls"; fim: "He was later proved right about the lake’s outflow."
- es: "Con Burton fue el primer europeo en llegar al lago Victoria, en 1858, y en 1862 encontró las cataratas Ripon" → "Fue el primer europeo en ver el lago Victoria, en 1858, y en 1862 llegó a las cataratas Ripon"; fim: "Más tarde se confirmó que tenía razón sobre la salida del lago."
- fr: "Avec Burton, il fut le premier Européen à atteindre le lac Victoria, en 1858, et en 1862 il découvrit les chutes Ripon" → "Il fut le premier Européen à voir le lac Victoria, en 1858, et en 1862 il atteignit les chutes Ripon"; fim: "On confirma plus tard qu’il avait raison sur la sortie du lac."
- A chave nova vale só para a frase inteira em português escrita acima, com o começo atual ("Morre na Inglaterra, num acidente de caça…"). Refazer a conta se mudar uma letra.

### 2.2 Oates, 17 de março
O perfil de Scott e a expedição Terra Nova já dizem "em meados de março". Falta o Neste dia e a Linha do tempo.

**Frase curta:** `neste-dia-dados.json` (03-17, 1912), `v1/linha-do-tempo/linha-do-tempo-detalhes.json` (`n152`, `x`) e o título cortado em `linha-do-tempo-dados.json` (`itens[697].t`). Francês: `neste-dia-fr.json` `ed652678` → `959c0e29`; `linha-do-tempo-fr.json` `5e6de65b` → `d2d7b9ec`. Ficou com 112 letras de propósito: com 120 ou mais, o contexto some.
- pt: Por volta do dia em que faz 32 anos, Lawrence Oates, doente, sai da barraca de Scott para não atrasar os outros.
- en: Around his 32nd birthday, the ailing Lawrence Oates walks out of Scott's tent into a blizzard so as not to hold back his companions.
- es: Hacia el día en que cumple 32 años, Lawrence Oates, enfermo, sale de la tienda de Scott hacia la ventisca para no retrasar a sus compañeros.
- fr: Vers le jour de ses 32 ans, Lawrence Oates, malade, sort de la tente de Scott dans le blizzard pour ne pas retarder ses compagnons.

**Texto longo:** `linha-do-tempo-detalhes.json` (`n152`, `lx`). O contexto do Neste dia (`v1/neste-dia/contexto/03-{pt,en,es,fr}.json`, `ed652678`) não cita o dia da saída, mas precisa da chave nova: refazer pelo gerador.
- pt: "Em 17 de março de 1912, dia em que fazia 32 anos, Oates saiu" → "Por volta de 17 de março de 1912, dia em que fazia 32 anos, Oates saiu"
- en: "On 17 March 1912, his 32nd birthday, Oates walked out" → "Around 17 March 1912, his 32nd birthday, Oates walked out"
- es: "El 17 de marzo de 1912, el día en que cumplía 32 años, Oates salió" → "Hacia el 17 de marzo de 1912, el día en que cumplía 32 años, Oates salió"
- fr: "Le 17 mars 1912, jour de ses 32 ans, Oates sortit" → "Vers le 17 mars 1912, jour de ses 32 ans, Oates sortit"

**18 km até o depósito.** São 11 milhas geográficas, uns 20 km; 18 é a conta com milhas terrestres. Trocar "18" por "20" (sempre com "cerca de", "about", "unos", "environ"):
- CMS: perfis de Scott e Wilson; expedição Terra Nova (texto e o número em destaque "18 km").
- `linha-do-tempo-detalhes.json` (`x-scott`, `x`), `v1/globo-tempo/globo-tempo-dados.json` (`itens[461].x`), `v1/mapa-rotas-v4.json` (`rotas[27].txt`), `v1/rotas-indice-v2.json` (`rotas[27].txt`), `v1/mapa-paradas-v3.json` e `v1/rotas-paradas.json` (`scott`, parada 1), `v1/i18n/dados-v8-{en,es,fr}.json`. Neste último a chave é a frase em português, e o francês da Linha do tempo também depende dela: mudar tudo junto. Nos mapas, fazer na próxima versão.

### 2.3 Wallace: Ternate ou Gilolo
O ensaio está assinado em Ternate; isso fica. O que não é certo é onde veio a ideia.

**Perfil (CMS), começo da seção "A carta de Ternate"**
- pt: "Em fevereiro de 1858, na ilha de Ternate, Wallace estava de cama" → "Em fevereiro de 1858, nas Molucas, Wallace estava de cama". Depois de "o mandou para Charles Darwin, com quem já trocava cartas.": "O ensaio está assinado em Ternate, mas o diário de campo o põe naquele mês na ilha vizinha, Gilolo, hoje Halmahera."
- en: "In February 1858, on the island of Ternate, Wallace was in bed" → "In February 1858, in the Moluccas, Wallace was in bed". + "The essay is signed at Ternate, but his field journal puts him that month on the neighbouring island of Gilolo, now Halmahera."
- es: "En febrero de 1858, en la isla de Ternate, Wallace estaba en cama" → "En febrero de 1858, en las Molucas, Wallace estaba en cama". + "El ensayo está firmado en Ternate, pero su diario de campo lo sitúa ese mes en la isla vecina, Gilolo, hoy Halmahera."
- fr: "En février 1858, sur l’île de Ternate, Wallace était alité" → "En février 1858, aux Moluques, Wallace était alité". + "L’essai est signé de Ternate, mais son journal de terrain le place ce mois-là sur l’île voisine de Gilolo, aujourd’hui Halmahera."

**Linha do tempo**, `linha-do-tempo-detalhes.json`, campo `lx`
| Onde | Hoje | Troca |
|---|---|---|
| `n14` | Em 1858, em Ternate, chegou / In 1858, on Ternate, he arrived / En 1858, en Ternate, llegó / En 1858, à Ternate, il parvint | Em 1858, nas Molucas, chegou / In 1858, in the Moluccas, he arrived / En 1858, en las Molucas, llegó / En 1858, aux Moluques, il parvint |
| `x-pa-alfred-russel-wallace-0-0` | doente de febre em Ternate / sick with fever on Ternate / enfermo de fiebre en Ternate / fiévreux à Ternate | doente de febre nas Molucas / sick with fever in the Moluccas / enfermo de fiebre en las Molucas / fiévreux aux Moluques |

**Mapas:** `exploradores-vida-2-{pt,en,es,fr}.json` (`vi.alfred-russel-wallace[4]`), `mapa-paradas-v3.json` e `rotas-paradas.json` (`pa-alfred-russel-wallace-0-0`, parada 5); origem `ferramentas/mapa-exploradores/fichas/vida.json`
- pt: Com febre, aqui ou na ilha vizinha de Gilolo, Wallace teve a ideia da seleção natural. De Ternate, mandou um ensaio a Charles Darwin.
- en: Ill with fever, here or on the neighbouring island of Gilolo, Wallace hit on the idea of natural selection. From Ternate he sent an essay to Charles Darwin.
- es: Con fiebre, aquí o en la isla vecina de Gilolo, Wallace tuvo la idea de la selección natural. Desde Ternate envió un ensayo a Charles Darwin.
- fr: Fiévreux, ici ou sur l’île voisine de Gilolo, Wallace eut l’idée de la sélection naturelle. De Ternate, il envoya un essai à Charles Darwin.

**Neste dia: nada a mudar.** 18/06 e 01/07 dizem só que a carta veio de Ternate, e isso está certo. O pedido do RETORNO-1 não se aplica ali.

### 2.4 Bingham: Yale, 2011
CMS e `ferramentas/exploradores/perfis/bingham.py` (linhas 84 a 90 e 96, o número em destaque)
- pt: "Yale começou a devolvê-las em 2012" → "Yale começou a devolvê-las em 2011"
- en: "Yale began returning them in 2012" → "Yale began returning them in 2011"
- es: "Yale empezó a devolverlas en 2012" → "Yale empezó a devolverlas en 2011"
- fr: "Yale commença à les rendre en 2012" → "Yale commença à les rendre en 2011"
- Número em destaque: "2012" → "2011" nas 4 línguas.

### 2.5 Gusmão: 5 e 8 de agosto
CMS e `ferramentas/herois/h_gusmao.py` (linha 16 em pt, 58 em es, e as de en e fr). Trocar a frase inteira que começa em "Nos dias seguintes vieram as tentativas bem-sucedidas" e vai até "cerca de quatro metros."
- pt: Nos dias seguintes vieram as tentativas bem-sucedidas. No dia 5, diante do rei, um pequeno balão de papel aquecido por uma chama subiu cerca de quatro metros. Outra notícia da época fala do dia 8, com subida e descida suaves. O núncio, o cardeal Conti, futuro papa Inocêncio XIII, contou as provas numa carta a Roma.
- en: Successful attempts followed in the next days. On the 5th, before the king, a small paper balloon heated by a flame rose about four metres. Another report of the time speaks of the 8th, with a gentle rise and descent. The papal nuncio, Cardinal Conti, the future Pope Innocent XIII, described the trials in a letter to Rome.
- es: En los días siguientes llegaron los intentos con éxito. El día 5, ante el rey, un pequeño globo de papel calentado por una llama subió unos cuatro metros. Otra noticia de la época habla del día 8, con subida y bajada suaves. El nuncio, el cardenal Conti, futuro papa Inocencio XIII, contó las pruebas en una carta a Roma.
- fr: Les essais réussis suivirent les jours suivants. Le 5, devant le roi, un petit ballon de papier chauffé par une flamme s’éleva d’environ quatre mètres. Un autre récit de l’époque parle du 8, avec une montée et une descente douces. Le nonce, le cardinal Conti, futur pape Innocent XIII, raconta les essais dans une lettre à Rome.
- `globo-tempo-dados.json`, `itens[208]` (`lt-a11`) traz `d` = 1709-08-08. O texto não cita o dia nem os metros. Se o formato aceitar, deixar 1709-08.

### 2.6 Elcano: 18 homens, contando com ele
"A Victoria chegou com 18 homens" está certo e fica (perfis, expedição, linha do tempo, globo). Só destoa "voltou… com 18 homens", que faz 19:
`exploradores-vida-2-{pt,en,es,fr}.json` (`vi.juan-sebastian-elcano[0]`), `mapa-paradas-v3.json` e `rotas-paradas.json` (`pa-juan-sebastian-elcano-0-1`, parada 5); origem `fichas/vida.json`
- pt: "e voltou no comando da Victoria, com 18 homens." → "e voltou no comando da Victoria. Eram 18 homens, contando com ele."
- en: "and returned in command of the Victoria, with 18 men." → "and returned in command of the Victoria. They were 18 men, counting him."
- es: "y volvió al mando de la Victoria, con 18 hombres." → "y volvió al mando de la Victoria. Eran 18 hombres, contándolo a él."
- fr: "et revint aux commandes de la Victoria, avec 18 hommes." (nas paradas: "et est revenu") → "… de la Victoria. Ils étaient 18 hommes, lui compris."
- No perfil de Elcano, linha do tempo: "Volta a Sanlúcar com 18 homens" → "A Victoria volta a Sanlúcar com 18 homens" (The Victoria returns to Sanlúcar with 18 men / La Victoria vuelve a Sanlúcar con 18 hombres / La Victoria rentre à Sanlúcar avec 18 hommes).

### 2.7 Partida: 240 ou 270 homens
Proposta: **cerca de 240** em tudo. É o que já dizem os perfis, a expedição e os mapas, e bate com a relação de embarcados do Archivo General de Indias, que soma 239 ([Archivos Estatales, no Google Arts & Culture](https://artsandculture.google.com/asset/details-and-account-of-the-people-who-helped-magellan-discover-the-spice-islands/vgEB7qtwSBWoWw)). Muitos livros dizem 270. Trocar "270" por "240":
- `neste-dia-dados.json` (09-20, 1519); francês `e03133ec` → `9a6b7d1f`.
- `linha-do-tempo-detalhes.json`: `n530` (`x` e `lx`), `x-magalhaes` (`lx`), `r70` (`lx`), `n503` (`lx`), nas 4 línguas; francês da frase curta em `linha-do-tempo-fr.json`: `91ac1deb` → `e6854e68`.
- `globo-tempo-dados.json`, `itens[116].x`, 4 línguas.
- Refazer o contexto do Neste dia de setembro (`09-{pt,en,es,fr}.json`) pelo gerador.

### 2.8 Ficha do Enrique: "Malega"
`ferramentas/destinos/conta2/exploradores/enrique.py`, seção `origem` (linhas 63 a 72). A ficha não está no índice da busca, então deve estar fora do ar. A pasta é da Conta 2: passar a ela.
- pt: "diz que Enrique era natural de Malaca." → "diz que Enrique era natural de “Malega”, que o transcritor lê, com dúvida, como Malaca."
- en: "will says Enrique was a native of Malacca." → "will says Enrique was a native of “Malega”, which the transcriber reads, with some doubt, as Malacca."
- es: "dice que Enrique era natural de Malaca." → "dice que Enrique era natural de “Malega”, que el transcriptor lee, con dudas, como Malaca."
- fr: "dit Enrique natif de Malacca." → "dit Enrique natif de « Malega », que le transcripteur lit, avec un doute, Malacca." (espaços que não quebram dentro das aspas)
- A nota de fontes da ficha diz que o testamento foi lido em inglês. A transcrição de Cristóbal Bernal está nas fontes do caso: acrescentar.

## 3. Achado a mais: guia de Los Glaciares, linha do tempo, 1959
Diz como fato que Egger "morre na descida". Isso é o relato de Maestri. Maestri morreu em 2021, então "diz" também envelheceu.
- pt: O italiano Cesare Maestri conta ter chegado ao topo do Cerro Torre com Toni Egger, que morre na montanha. A subida nunca foi comprovada.
- en: The Italian Cesare Maestri reports reaching the top of Cerro Torre with Toni Egger, who dies on the mountain. The ascent was never proven.
- es: El italiano Cesare Maestri cuenta que llegó a la cumbre del Cerro Torre con Toni Egger, que muere en la montaña. La ascensión nunca se comprobó.
- fr: L’Italien Cesare Maestri raconte avoir atteint le sommet du Cerro Torre avec Toni Egger, qui meurt sur la montagne. L’ascension n’a jamais été prouvée.
