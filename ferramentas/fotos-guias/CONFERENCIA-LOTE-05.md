# Conferência das fotos do lote 5 (26/12/2026)
Feita por quem não escolheu as fotos. As 194 fotos dos 39 guias foram olhadas inteiras, nos cortes 3:4 (mapa) e 3:2 ou 9:4 (galeria) e num pedaço em tamanho real. As com dúvida foram ampliadas.

**Resultado: 194 fotos, 187 aprovadas, 7 fora.** 2 reprovadas pela foto e 5 seguradas por aviso de viagem (todas as de `cherrapunji`).
`aprovar.py 05` rodou sem erro e gravou `escolhidas/mapa-lote-05.json`: 187 fotos em 38 guias. 35 guias com 5; `bikini-atoll`, `the-baths` e `vavau-tonga` com 4. Nada foi publicado.

**PODE GRAVAR os 38.** Começar pelo teste e por `rock-of-gibraltar`, como manda `LOTE-05.md`: as 5 fotos dele passaram, sem ressalva de segurança.

`sotano-de-las-golondrinas` não está no lote: não aparece em `escolhidas/lote-05-a.json`. As dúvidas dele em `NOTAS-2.md` ficam para quando voltar.

## Fora (em `fora.txt`)
| Guia | n | Motivo |
|---|---|---|
| the-baths | 28 | Pontezinha de 2015 com tábuas gastas e vãos. O furacão Irma danificou a trilha em 2017 (https://www.virginislandsnewsonline.com/en/news/baths-on-vg-still-closed-some-2-months-plus-after-hurricane-irma) e não achei se ela ainda existe |
| vavau-tonga | 11 | Mole e sem detalhe em tamanho real, céu arroxeado |
| cherrapunji | 15, 7, 1, 3, 14 | Aviso de viagem, segurar. As fotos são boas |

**Cherrapunji:** o lote 4 pulou `palenque` porque o estado está em nível 3 dos EUA, com o país em nível 2. Aqui é o mesmo caso. Depende da pergunta ainda aberta ao Alberto (nível 3 pode ganhar galeria, com aviso?). Se ele disser sim: apagar as 5 linhas de `fora.txt` e rodar `aprovar.py 05`.

## Avisos oficiais
Lidos em cópias das páginas de 25 e 26/12/2026.

| Lugar | O que diz | Fonte |
|---|---|---|
| Índia, Meghalaya | EUA: país em nível 2 (16/06/2025), mas os estados do nordeste em nível 3. Meghalaya é citado nessa seção, na regra que pede autorização para funcionários saírem da capital | https://travel.state.gov/en/international-travel/travel-advisories/india.html |
| Índia, Meghalaya | Reino Unido: não veta; fala em escaramuças na divisa de Assam com Meghalaya e pede consulta às autoridades locais | https://www.gov.uk/foreign-travel-advice/india/regional-risks |
| Madagascar, Tsingy | EUA: nível 2 (05/12/2025). Em nível 3: RN34 de Miandrivazo a Malaimbandy, Menabe ao sul de Morondava, a estrada de Tsiroanomandidy a Maintirano e outras. Não cita Bemaraha | https://travel.state.gov/en/international-travel/travel-advisories/madagascar.html |
| Madagascar, Tsingy | Reino Unido: não veta; pede operador reconhecido entre Besalampy e Morombe, por assalto na estrada, e evitar o rio Tsiribihina, por assalto a barcos | https://www.gov.uk/foreign-travel-advice/madagascar/regional-risks e /safety-and-security |
| Polônia, Białowieża | Reino Unido: entrada proibida em trechos junto à Bielorrússia, inclusive na área do posto de Białowieża. A imprensa polonesa dá a faixa até 29/11/2026; não achei se foi renovada | https://www.gov.uk/foreign-travel-advice/poland/entry-requirements |
| México | EUA: nível 2 (29/05/2026), também em Puebla, Veracruz, Estado do México e Baixa Califórnia Sul; Morelos em 3. Nenhuma foto é de Morelos | https://travel.state.gov/en/international-travel/travel-advisories/mexico.html |
| México, Veracruz | Reino Unido: não veta; pede extrema cautela, por bloqueios ilegais de estrada | https://www.gov.uk/foreign-travel-advice/mexico/regional-risks |
| Moçambique | EUA nível 2 (21/08/2026) e Reino Unido (24/12/2026): vetos só em Cabo Delgado, Nampula e Niassa, no norte. Não citam Bazaruto | https://www.gov.uk/foreign-travel-advice/mozambique |

- **Conferir se o texto dos guias já diz:** `tsingy-de-bemaraha-national-park` (operador, Tsiribihina, estradas), `bialowieza-national-park` (faixa da fronteira), `pico-de-orizaba` (Veracruz).
- **Outros países:** na lista dos EUA, República Dominicana, Maurício, Malaui, Brasil, Espanha, Suécia e Antártida em 2; os demais que vi em 1. Uruguai, Ilhas Cook, Tonga e Reino Unido não apareceram na cópia que li.

## Dúvidas das notas, uma a uma
### NOTAS-1
| Dúvida | Conclusão |
|---|---|
| bikini-atoll com 4; 27 sem data | Fica com 4. O alt da 27 diz "foto antiga", certo. A 24, a 20 e a 22 continuam fora |
| el-yunque 22 | A descrição fala do aviário de Río Abajo. O alt diz só "em Porto Rico". Fica |
| el-yunque 3 | Categoria El Yunque, a 2,5 km do ponto. Fica |
| the-baths 28 | Fora |
| pitons 29 | Escura e um pouco mole, mas o papagaio aparece inteiro e a espécie só vive em Santa Lúcia. Fica, entre as mais fracas |
| to-sua 17 | Outro ângulo, com a escada em destaque; não parece repetida. Fica |
| le-morne 3, 26, 27 e 20 | O alt diz Chamarel nas três primeiras. Na 20 o lugar vem do título e da categoria, e nada na foto contradiz. Ficam |
| vallee-de-mai 15 e 28 | A 15 é escura, mas a lagartixa se vê nítida. A 28 é na entrada, como diz o alt. Ficam |
| cherrapunji 7 | O lugar basta; segurada pelo aviso |
| cradle-mountain 4 e 5 | O alt diz Freycinet e Bay of Fires. Sem assinatura na 5. Ficam |
| stingray-city 1, 8, 10 e 23 | O alt diz Grand Cayman. Ficam |
| aitutaki 23 | Na foto ampliada dá para ler o nome numa lápide, embaixo; na galeria ela não aparece. Fica, com ressalva |
| bazaruto 16, lake-malawi 4 | Pessoas pequenas ou em silhueta, sem rosto reconhecível. Ficam |
| seoraksan 1 | Diferente da atual, por causa do pinheiro e da distância. Fica |
| Buda de Seoraksan; Pitons 30 e 34 | Continuam fora |
| Animais que não cabem inteiros | Rosto inteiro em todos. Ficam |

### NOTAS-2
| Dúvida | Conclusão |
|---|---|
| sotano 26, 12, 17 e 21 | O guia não está no lote |
| volunteer-point 20 e 27 | Mesmo autor, dia e posição da 31, que diz Volunteer Point. Ficam. A 27 tem uma mancha avermelhada do filme à esquerda |
| volunteer-point 35 e 15 | O alt diz Malvina Oriental e Stanley. Na 15 o escuro na areia é alga: nenhum animal morto. Ficam |
| volunteer-point 31 | Basta para a galeria. Fica |
| laguna-san-ignacio 13 | Ossos limpos, sem aspecto de cadáver. Fica |
| laguna-san-ignacio 2 e 10 | O alt diz López Mateos na 2 e só Baixa Califórnia na 10. Ficam |
| skellig-michael 29 | Uma pessoa de costas; as que descem são pequenas e estão na escada. Alt corrigido. Fica |
| klondike 22 | Rosto virado e na sombra, não reconhecível. O alt não fala em cruzar a fronteira. Fica |
| ben-nevis 3 | O alt diz Glenfinnan. Fica |
| rock-of-gibraltar 10 | Banhistas minúsculos, sem rosto reconhecível em tamanho real. Fica |
| iztaccihuatl 1 e 11 | Ano no alt da 1; na 11, gente pequena no alto. Ficam |
| bialowieza 7 | O alt não diz se é solto. Fica |
| rila 2, 8 e 9 | O alt da 2 diz só o mosteiro; título, categoria e paisagem batem nas outras. Ficam |
| lanse-aux-meadows 5 e 19 | HDR forte, aceitável; o alt da 19 diz St. Anthony. Ficam |
| scott-shackleton 18 | A cabana se lê bem, com o Erebus ao fundo. Fica |
| pico-de-orizaba 13 | A segunda ovelha continua cortada no mapa; a primeira e o cume aparecem. Fica |
| jotunheimen 1 | O alt diz "junto a". Fica |

## Cortes corrigidos (campo `foco`)
Desenhados de novo e olhados.

| Foto | Antes | Depois | Por quê |
|---|---|---|---|
| cabo-polonio 16 | [0.7, 0.2] | [0.7, 0.36] | faltavam os lobos-marinhos, que o alt cita |
| stingray-city 8 | [0.9, 0.3] | [0.98, 0.3] | a copa do coqueiro saía cortada no mapa |
| le-morne-brabant 18 | [0.45, 0.5] | [0.72, 0.5] | no mapa a montanha saía cortada |
| le-morne-brabant 3 | [0.3, 0.4] | [0.85, 0.1] | no mapa faltavam as dunas |
| seoraksan-national-park 34 | [0.6, 0.05] | [0.85, 0.05] | o focinho do esquilo encostava na borda |
| aitutaki-lagoon 28 | [0.5, 0.35] | [0.5, 0.9] | na galeria faltavam o mar e a areia, que o alt cita |
| aitutaki-lagoon 19 | [0.5, 0.85] | [0.5, 1] | o tronco saía cortado embaixo |
| nan-madol 8 | [0.77, 0.5] | [0.3, 0.5] | no mapa a muralha sumia |
| jotunheimen-national-park 31 | [0.5, 0.62] | [0.5, 0.8] | a pilha de pedras saía sem a base |
| lanse-aux-meadows 1 | [0.66, 0.5] | [0.83, 0.5] | no mapa uma figura saía pela metade |
| lanse-aux-meadows 2 | [0.4, 0.35] | [0.4, 0.15] | a ponta da escultura saía cortada |
| klondike-chilkoot-trail 26 | [0.5, 0.5] | [0.5, 0.68] | na galeria faltavam as peças enferrujadas, que o alt cita |
| swiss-national-park 12 | [0.61, 0.5] | [0.74, 0.5] | no mapa o telhado saía cortado |
| swiss-national-park 5 | [0.5, 0.2] | [0.5, 0.8] | faltava o riacho, que o alt cita |
| abisko-national-park 18 | [0.1, 0.65] | [0.1, 0.8] | a cabana saía sem a base |
| pico-de-orizaba 13 | [0.22, 0.35] | [0.24, 0.35] | no mapa o cume encostava na borda |
| pico-de-orizaba 11 | [0.32, 0.87] | [0.18, 0.87] | no mapa só aparecia uma das duas torres |
| laguna-san-ignacio 13 | [0.5, 0.98] | [0.5, 0.6] | na galeria faltavam as montanhas, que o alt cita |

## Alts corrigidos

**bialowieza-national-park 35**: o tronco está quebrado e inclinado, não caído
- pt, antes: Tronco caído com musgo entre árvores altas e plantas rasteiras, na reserva estrita de Białowieża
- pt, depois: Tronco quebrado e coberto de musgo entre plantas rasteiras e árvores altas, na reserva estrita de Białowieża
- en, antes: Mossy fallen trunk among tall trees and ground plants, in the strict reserve of Białowieża
- en, depois: Broken, moss-covered trunk among ground plants and tall trees, in the strict reserve of Białowieża
- es, antes: Tronco caído con musgo entre árboles altos y plantas bajas, en la reserva estricta de Białowieża
- es, depois: Tronco roto y cubierto de musgo entre plantas bajas y árboles altos, en la reserva estricta de Białowieża
- fr, antes: Tronc moussu tombé entre de grands arbres et des plantes basses, dans la réserve intégrale de Białowieża
- fr, depois: Tronc brisé et couvert de mousse entre des plantes basses et de grands arbres, dans la réserve intégrale de Białowieża

**skellig-michael 29**: dizia "de costas e ao longe"; os de longe descem de frente
- pt, antes: Escadaria de pedra subindo a encosta verde de Skellig Michael, com visitantes de costas e ao longe
- pt, depois: Escadaria de pedra na encosta verde de Skellig Michael, com um visitante de costas subindo e outros ao longe
- en, antes: Stone stairway climbing the green slope of Skellig Michael, with visitors seen from behind and far off
- en, depois: Stone stairway on the green slope of Skellig Michael, with a visitor seen from behind climbing and others far off
- es, antes: Escalera de piedra que sube la ladera verde de Skellig Michael, con visitantes de espaldas y a lo lejos
- es, depois: Escalera de piedra en la ladera verde de Skellig Michael, con un visitante de espaldas que sube y otros a lo lejos
- fr, antes: Escalier de pierre montant le versant vert de Skellig Michael, avec des visiteurs de dos et au loin
- fr, depois: Escalier de pierre sur le versant vert de Skellig Michael, avec un visiteur de dos qui monte et d'autres au loin

**klondike-chilkoot-trail 26**: a draga fica fora da cidade
- pt, antes: Draga nº 4, usada na mineração de ouro, com peças enferrujadas à frente, em Dawson City
- pt, depois: Draga nº 4, usada na mineração de ouro, com peças enferrujadas à frente, perto de Dawson City
- en, antes: Dredge No. 4, used in gold mining, with rusted parts in front, in Dawson City
- en, depois: Dredge No. 4, used in gold mining, with rusted parts in front, near Dawson City
- es, antes: Draga n.º 4, usada en la minería de oro, con piezas oxidadas delante, en Dawson City
- es, depois: Draga n.º 4, usada en la minería de oro, con piezas oxidadas delante, cerca de Dawson City
- fr, antes: Drague n° 4, utilisée pour extraire l'or, avec des pièces rouillées au premier plan, à Dawson City
- fr, depois: Drague n° 4, utilisée pour extraire l'or, avec des pièces rouillées au premier plan, près de Dawson City

**abisko-national-park 35**: faltava a espiga de flores, que é o centro da foto
- pt, antes: Salgueiro-anão Salix reticulata, de folhas verdes, visto de perto no Parque Nacional de Abisko
- pt, depois: Salgueiro-anão Salix reticulata, com espiga de flores avermelhada e folhas verdes, no Parque Nacional de Abisko
- en, antes: Close view of net-leaved willow, Salix reticulata, with green leaves, in Abisko National Park
- en, depois: Net-leaved willow, Salix reticulata, with a reddish flower spike and green leaves, in Abisko National Park
- es, antes: Sauce enano Salix reticulata, de hojas verdes, visto de cerca en el Parque Nacional de Abisko
- es, depois: Sauce enano Salix reticulata, con espiga de flores rojiza y hojas verdes, en el Parque Nacional de Abisko
- fr, antes: Saule réticulé, Salix reticulata, aux feuilles vertes, vu de près dans le parc national d'Abisko
- fr, depois: Saule réticulé, Salix reticulata, à l'épi de fleurs rougeâtre et aux feuilles vertes, dans le parc national d'Abisko

**laguna-san-ignacio 10**: em espanhol, "percebes" é outro bicho; o da baleia é "balano"
- es, antes: Cabeza de ballena gris con percebes pegados a la piel, en la superficie del agua verde, en Baja California
- es, depois: Cabeza de ballena gris con balanos pegados a la piel, en la superficie del agua verde, en Baja California

## Créditos corrigidos (em `autores.json`)
- Nome de quem fotografou, que a descrição ou o campo de crédito traz: el-yunque 27 (Roy Hewitt/USFWS) e 22 (Preston Keres/USDA Forest Service), nan-madol 8 (Matthew Wingate/NOAA Corps), abisko 21 (Johannes Jansson/norden.org), cherrapunji 15 (Ankan Ghosh Dastider).
- Só a escrita: the-baths 7, nan-madol 19, grytviken 23.
- Licenças relidas no Commons pelo gerador: nenhuma mudou, e todas permitem o uso.

## Aprovadas com ressalva
- **Pessoas ao longe:** rila 2, jotunheimen 3, ben-nevis 31, skellig 13, 29 e 34, abisko 21, bazaruto 16 e 22, iztaccihuatl 11, gibraltar 10.
- **As mais fracas:** pitons 29, vavau 10 (enevoada), the-baths 22 (escura, com um reflexo redondo), rock-islands 25 (água turva).
- **cabo-polonio 29:** conchas e uma estrela-do-mar à venda numa barraca. É a cena do lugar, mas pode soar como incentivo. Se incomodar, `fora.txt`; o guia fica com 4.
- **aitutaki 23:** lápide com nome legível só na foto ampliada (cemitério de igreja).
- **Corte que não cabe inteiro:** volunteer-point 35 (pés, na galeria), gibraltar 16 (farol, na galeria), klondike 3 e grytviken 14 (no mapa), lanse-aux-meadows 1 (só 4 das 6 figuras no mapa).

## Achado fora do lote
- **stingray-city, foto ATUAL do guia:** mostra um mergulhador de joelhos segurando ou alimentando uma raia, contato que `LOTE-05.md` manda evitar. Vale trocar, por exemplo pela n 16.

## Atenção
- As folhas de `conferencia/lote-05/` mostram os cortes antigos. Vale `escolhidas/lote-05-a.json`.
- **Não rodar `montar.py 05` de novo:** apagaria estas correções.
- Ao subir `mapa-lote-05.json`, o mapa passa a mostrar as fotos na rotina das 5h50.

## Não conferido
- As páginas dos arquivos no Commons e o texto dos guias no ar.
- Itamaraty. No Reino Unido, só os países da tabela.
- Se cada lugar está aberto hoje.
- As traduções foram lidas por mim, não por falante nativo.
- Como a galeria fica na página, no claro e no escuro.


**Depois da conferência (conversa principal, 22h25):** o Alberto aceitou mais fotos em guias de área nível 3, com o aviso na página (21h59, resposta 3): as 5 de cherrapunji voltaram. cabo-polonio 29 saiu (estrela-do-mar à venda).
