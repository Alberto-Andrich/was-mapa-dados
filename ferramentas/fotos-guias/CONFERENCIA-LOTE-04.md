# Conferência das fotos do lote 4 (26/12/2026)
Feita por quem não escolheu as fotos. As 203 fotos dos 40 guias foram olhadas uma a uma, inteiras, nos cortes 3:2 (galeria) e 3:4 (mapa) e num pedaço em tamanho real; o corte 9:4 (as duas últimas da galeria de 5) foi olhado marcado sobre a foto. 16 com dúvida foram ampliadas. A Torre de Belém, já escolhida para a capa, foi olhada junto.

**Resultado: 203 fotos, 200 aprovadas, 3 reprovadas.** 3 guias com 6, 35 com 5, `kazbegi-gergeti` com 4 e `gobekli-tepe` com 3.
`aprovar.py 04` rodou sem erro e gravou `escolhidas/mapa-lote-04.json`: 201 fotos em 41 guias, porque a Torre de Belém entra no mesmo arquivo. Nada foi publicado.

**PODE GRAVAR.** Começar pelo teste e por `garden-route-otter-trail`, como manda `LOTE-04.md`.

## Reprovadas (em `fora.txt`)
| Guia | n | Motivo |
|---|---|---|
| manaus-meeting-of-waters | 35 | Embaixo, na foto inteira, há visitantes de frente com o rosto visível. O lustre está estourado e toma o corte da galeria |
| gobekli-tepe | 6 | Harran, perto da fronteira com a Síria. Por cautela |
| kazbegi-gergeti | 8 | Vale Truso, que vai até a linha da Ossétia do Sul. Por cautela |

## Avisos oficiais
| Lugar | O que diz | Fonte |
|---|---|---|
| Turquia | Reino Unido: não ir à faixa de 10 km da fronteira com a Síria. Atualizado em 18/11/2026, vigente em 26/12/2026. Não cita Harran nem Şanlıurfa | https://www.gov.uk/foreign-travel-advice/turkey |
| Turquia | EUA: país em nível 2, de 09/06/2026; nível 4 na faixa de 10 km da Síria e do Iraque. Pede para evitar as áreas perto da fronteira e restringe a viagem de funcionários a Şanlıurfa | https://travel.state.gov/en/international-travel/travel-advisories/turkey.html |
| Geórgia | Reino Unido: não ir à Ossétia do Sul; só viagem essencial às áreas junto da linha, que quase nunca é marcada e pode ter explosivos. Atualizado em 21/12/2026, vigente em 26/12/2026. Não cita o vale Truso | https://www.gov.uk/foreign-travel-advice/georgia |

- **Harran** fica fora da faixa de 10 km: o guia diz uns 19 km. O guia já manda ler a segurança antes. A foto na galeria apareceria sem esse aviso, por isso ficou fora. É decisão de cautela, não proibição: para voltar, apagar a linha de `fora.txt` e rodar `aprovar.py 04`.
- **Truso:** não se sabe em que ponto do vale a foto foi feita, nem a distância até a linha.
- **As outras 3 de gobekli-tepe ficam:** mesquita e museu em Şanlıurfa, e Halfeti, mais longe da fronteira que Harran.
- **Outros países (cópias das páginas de 22 a 26/12):** na lista dos EUA, nenhum dos países do lote passa de nível 2 (África do Sul, Namíbia, Zimbábue, Marrocos, Índia, Filipinas, Equador, Peru, Bolívia, México, Belize, Costa Rica, Maldivas, Brasil, Chile e Uruguai em 2; os demais em 1). No Reino Unido, as áreas vetadas de Índia, Equador, Peru, Bolívia, Filipinas, Tailândia, México e Brasil não citam os lugares do lote.
- **Bolívia:** o Reino Unido fala em estado de emergência e bloqueios de estrada (02/12/2026). **Equador:** o Reino Unido atualizou em 16/12/2026 a parte de estado de emergência. Conferir se `potosi-cerro-rico`, `tiwanaku`, `cotopaxi-volcano` e `chimborazo` já dizem isso.

## Lugar das fotos com dúvida
As páginas dos arquivos no Commons não abriram daqui. Vali-me do que a busca do lote gravou (título, descrição, categorias, posição) e de pesquisa na web.

| Foto | Conclusão |
|---|---|
| drakensberg 11 | Título: Giant's Castle. A posição gravada é a da garganta do Tugela, onde a mesma pessoa fotografou no mesmo dia. O alt diz só "vale verde do Drakensberg", certo nos dois casos. Fica |
| alter-do-chao 34 | Categoria "Alter do Chão (Brazil)", e árvore de raízes altas, de mata tropical. O alt diz "na região". Fica |
| chimborazo 14 | Fotografada a uns 100 km do Chimborazo, na área do Cotopaxi. A espécie está certa; a garganta toda roxa é da forma mais espalhada, não da forma do Chimborazo. O alt diz "nos Andes do Equador". Fica |
| skeleton-coast 11 | O navio está em Conception Bay, ao sul de Walvis Bay, fora do parque. O alt diz "na costa da Namíbia". Fica |
| skeleton-coast 12 | As categorias dizem Costa dos Esqueletos; o ponto exato não se sabe. O alt diz "na costa da Namíbia". Fica |
| gobi 27 | Descrição "Flaming Cliffs" e categoria Bayanzag; a forma e a cor batem. Fica |
| kuelap 28 e 32 | De 2008, nas duas o título diz "parte interior". Não mostram a face de fora da muralha sul, que caiu em 2022 e, segundo a imprensa peruana, foi recuperada e reaberta em 2026. Não consegui dizer qual é a passagem da 28. Ficam |
| gobekli-tepe 1, 2 e 25 | Halfeti, mesquita Rizvaniye e Homem de Urfa: título, categoria e imagem batem. O alt diz o lugar de cada uma. Ficam |

## Cortes corrigidos (campo `foco`)
Desenhados de novo e olhados.

| Foto | Antes | Depois | Por quê |
|---|---|---|---|
| carretera-austral 33 | [0.5, 0.4] | [0.5, 0.33] | a geleira encostava no alto |
| petar-caves 34 | [0.5, 0.5] | [0.5, 0.7] | faltava o poço, que o alt cita |
| colonia-del-sacramento 10 | [0.16, 0.5] | [0.4, 0.5] | no mapa a rua sumia |
| potosi-cerro-rico 24 | [0.5, 0.26] | [0.5, 0.1] | a torre saía sem o topo |
| kuelap-chachapoyas 16 | [0.5, 0.36] | [0.5, 0.2] | só aparecia uma das duas quedas inteira |
| cueva-de-las-manos 30 | [0.5, 0.32] | [0.5, 0.29] | a pessoa ficava na borda |
| sac-actun 4 | [0.48, 0.5] | [0.35, 0.5] | o focinho da cutia encostava na borda |
| arenal-monteverde 36 | [0.5, 0.3] | [0.5, 0.65] | faltavam as pedras do rio, que o alt cita |
| toubkal-national-park 30 | [0.5, 0.35] | [0.5, 0.15] | faltava a neve, que o alt cita |
| sapa-and-fansipan 24 | [0.5, 0.41] | [0.5, 0.3] | a roda saía sem o topo |
| jeju-hallasan 5 | [0.24, 0.5] | [0.8, 0.5] | uma estátua saía pela metade no mapa |
| kumano-kodo 29 | [0.5, 0.44] | [0.5, 0.22] | a estátua saía sem a cabeça |
| baa-atoll-hanifaru-bay 7 | [0.37, 0.5] | [0.28, 0.5] | o focinho do peixe encostava na borda |
| kazbegi-gergeti 29 | [0.5, 0.23] | [0.5, 0.12] | o pico saía cortado |
| kazbegi-gergeti 23 | [0.5, 0.4] | [0.5, 0.12] | a cruz saía cortada |
| gobekli-tepe 25 | [0.5, 0.23] | [0.5, 0.12] | a estátua saía sem o alto da cabeça |
| gobi-gurvansaikhan-national-park 6 | [0.5, 0.5] | [0.8, 0.5] | no mapa dois camelos saíam pela metade |

## Alts corrigidos

**cotopaxi-volcano 20**: dizia "visto de Quito", e o Commons só traz "Quito" como cidade de onde saiu a notícia
- pt, antes: Cotopaxi soltando cinza e vapor em agosto de 2015, visto de Quito
- pt, depois: Cotopaxi soltando cinza e vapor durante a erupção de agosto de 2015
- en, antes: Cotopaxi releasing ash and steam in August 2015, seen from Quito
- en, depois: Cotopaxi releasing ash and steam during the August 2015 eruption
- es, antes: El Cotopaxi emitiendo ceniza y vapor en agosto de 2015, visto desde Quito
- es, depois: El Cotopaxi emitiendo ceniza y vapor durante la erupción de agosto de 2015
- fr, antes: Le Cotopaxi rejetant cendres et vapeur en août 2015, vu de Quito
- fr, depois: Le Cotopaxi rejetant cendres et vapeur pendant l'éruption d'août 2015

**carretera-austral 10**: a reserva virou parque nacional em 2018
- pt, antes: Montanhas coloridas acima da mata e da estrada, na Reserva Nacional Cerro Castillo
- pt, depois: Montanhas coloridas acima da mata e da estrada, no Parque Nacional Cerro Castillo
- en, antes: Colourful mountains above the forest and the road, in Cerro Castillo National Reserve
- en, depois: Colourful mountains above the forest and the road, in Cerro Castillo National Park
- es, antes: Montañas de colores sobre el bosque y la carretera, en la Reserva Nacional Cerro Castillo
- es, depois: Montañas de colores sobre el bosque y la carretera, en el Parque Nacional Cerro Castillo
- fr, antes: Montagnes colorées au-dessus de la forêt et de la route, dans la réserve nationale Cerro Castillo
- fr, depois: Montagnes colorées au-dessus de la forêt et de la route, dans le parc national Cerro Castillo

**kuelap-chachapoyas 32**: a casa é reconstrução; sem dizer, parece original
- pt, antes: Casa redonda com telhado de palha em cone entre ruínas de pedra, em Kuélap
- pt, depois: Casa redonda reconstruída, com telhado de palha em cone, entre ruínas de pedra, em Kuélap
- en, antes: Round house with a conical thatched roof among stone ruins, in Kuélap
- en, depois: Reconstructed round house with a conical thatched roof among stone ruins, in Kuélap
- es, antes: Casa redonda con techo cónico de paja entre ruinas de piedra, en Kuélap
- es, depois: Casa redonda reconstruida, con techo cónico de paja, entre ruinas de piedra, en Kuélap
- fr, antes: Maison ronde au toit de chaume conique parmi des ruines de pierre, à Kuélap
- fr, depois: Maison ronde reconstruite, au toit de chaume conique, parmi des ruines de pierre, à Kuélap

**choquequirao 35**: são duas lhamas, não uma
- pt, antes: Lhama desenhada com pedras brancas num muro de Choquequirao, vista de perto
- pt, depois: Duas lhamas desenhadas com pedras brancas num muro de Choquequirao, vistas de perto
- en, antes: Close view of a llama figure made of white stones in a wall at Choquequirao
- en, depois: Close view of two llama figures made of white stones in a wall at Choquequirao
- es, antes: Llama dibujada con piedras blancas en un muro de Choquequirao, vista de cerca
- es, depois: Dos llamas dibujadas con piedras blancas en un muro de Choquequirao, vistas de cerca
- fr, antes: Lama dessiné avec des pierres blanches dans un mur de Choquequirao, vu de près
- fr, depois: Deux lamas dessinés avec des pierres blanches dans un mur de Choquequirao, vus de près

**cueva-de-las-manos 30**: faltava a pessoa na outra ponta
- pt, antes: Ponte pênsil estreita de metal sobre o rio Pinturas, entre árvores
- pt, depois: Ponte pênsil estreita de metal sobre o rio Pinturas, entre árvores, com uma pessoa na outra ponta
- en, antes: Narrow metal suspension bridge over the Pinturas River, among trees
- en, depois: Narrow metal suspension bridge over the Pinturas River, among trees, with a person at the far end
- es, antes: Puente colgante estrecho de metal sobre el río Pinturas, entre árboles
- es, depois: Puente colgante estrecho de metal sobre el río Pinturas, entre árboles, con una persona en el otro extremo
- fr, antes: Étroit pont suspendu en métal sur le río Pinturas, entre les arbres
- fr, depois: Étroit pont suspendu en métal sur le río Pinturas, entre les arbres, avec une personne à l'autre bout

**great-blue-hole 31**: faltava o Buraco Azul, que é o assunto do guia e aparece na foto
- pt, antes: Recife Lighthouse visto do espaço, mancha azul-clara no mar escuro, em Belize
- pt, depois: Recife Lighthouse visto do espaço, com o Grande Buraco Azul como um ponto escuro perto do centro, em Belize
- en, antes: Lighthouse Reef seen from space, a light blue shape in the dark sea, in Belize
- en, depois: Lighthouse Reef seen from space, with the Great Blue Hole as a dark dot near its centre, in Belize
- es, antes: Arrecife Lighthouse visto desde el espacio, mancha azul claro en el mar oscuro, en Belice
- es, depois: Arrecife Lighthouse visto desde el espacio, con el Gran Agujero Azul como un punto oscuro cerca del centro, en Belice
- fr, antes: Récif Lighthouse vu de l'espace, tache bleu clair dans la mer sombre, au Belize
- fr, depois: Récif Lighthouse vu de l'espace, avec le Grand Trou bleu, point sombre près du centre, au Belize

**arenal-monteverde 7**: "venimeuse" é bicho que pica ou morde; a rã é tóxica ao toque
- fr, antes: Grenouille venimeuse rouge aux pattes bleues sur une feuille, dans la région de l'Arenal
- fr, depois: Petite grenouille toxique rouge aux pattes bleues sur une feuille, dans la région de l'Arenal

## Créditos corrigidos (em `autores.json`)
- Nome de quem fotografou, que a descrição pede ou informa: manaus 16 (Mário Oliveira), anavilhanas 7 (Ana Claudia Jatahy), cotopaxi 20 (Carlos Rodríguez), baa-atoll 1 (Andrew Shiva, pedido no campo de crédito).
- Sem cidade, país ou apelido repetido: colonia 13, great-blue-hole 36, alter-do-chao 11, tortuguero 8, khao-sok 17, el-nido 18, bonaire 8, chimborazo 1.
- Licenças relidas no Commons pelo gerador: nenhuma mudou, e todas permitem o uso.

## Aprovadas com ressalva
- **Pessoas ao longe:** garden-route 26, sapa 12 (há crianças pequenas na ponte, sem rosto reconhecível em tamanho real), kumano 10, cueva 33 (de costas) e 30 (de lado, rosto minúsculo), petar 15 (de capacete), el-nido 18 (silhueta), sac-actun 11, gobi 27, sao-luis 22, belem 9.
- **As mais fracas:** choquequirao 34 e potosi 24 (moles em tamanho real, boas no tamanho da galeria), cotopaxi 29 (granulada), carretera 25 (luz estourada entre as árvores), sapa 32 (cinza), fish-river 36 (só 1280 px de largura).
- **Cor carregada:** anavilhanas 7, great-blue-hole 30, fish-river 8, monte-alban 34.
- **petar 34:** há uma placa de perigo na pedra, à direita da cachoeira. A foto não mostra ninguém na água.
- **cotopaxi 20:** erupção de 2015, vista de longe, com a data no alt.
- **Corte que não cabe inteiro:** kumano 29 (boi e cavalo, na galeria), kazbegi 23 (telhado vermelho, na galeria), tortuguero 9 e 12, baa 7, khao-sok 1 e 26 (no mapa). Tocando na foto da galeria, ela abre inteira.

## Atenção
- As folhas de `conferencia/lote-04/` mostram os cortes antigos. Vale `escolhidas/lote-04-a.json`.
- **Não rodar `montar.py 04` de novo:** ele refaria `lote-04-a.json` a partir de `escolha.json` e apagaria estas correções.

## Não conferido
- As páginas dos arquivos no Commons, e pedidos de crédito escritos só no texto delas.
- Itamaraty: não abri.
- Reino Unido: Namíbia e Zimbábue, só a página de entrada, que não traz área vetada. Marrocos, África do Sul, Belize e os demais, só pela lista dos EUA.
- Se cada lugar está aberto hoje, e se é citado no texto do guia.
- As traduções foram lidas por mim, não por falante nativo de cada língua.
- Como a galeria fica na página, no claro e no escuro.
