# Conferência das fotos do lote 2 (25/12/2026)
Feita por quem não escolheu as fotos. As 20 folhas foram olhadas uma a uma, os 80 cortes foram desenhados nos dois formatos (galeria 3:2 e mapa 3:4), e 19 fotos com dúvida foram ampliadas.
Lugar: comparado com título, descrição, categorias e posição em `resultados/lote-02.json`. A página do Commons não foi aberta; três casos (ephesus 6, merzouga 3, créditos) foram confirmados em trechos da busca na web.

**Resultado: 80 fotos, 79 aprovadas, 1 reprovada.** Varanasi fica com 3 novas, que já fecham a grade sem espaço vazio; com a reserva volta a 4. Os outros 19 destinos têm 4.
`aprovar.py` não foi rodado. As correções abaixo ainda NÃO foram aplicadas em nenhum JSON.

## Reprovada (em `fora.txt`)
| Guia | n | Motivo |
|---|---|---|
| varanasi | 6 | Propaganda em destaque: faixas repetidas da RUPA e da Reliance Mobile pela escadaria, também no corte do mapa |

### Reserva: varanasi 7
`Varanasi 2010 Munshi Ghat2.jpg`, Marcin Białek, CC BY-SA 3.0, 2658 x 1879. Mesmo assunto (escadaria, templos, barcos), sem faixas grandes de marca à vista. Foco `[0.15, 0.5]`.
Vista só na folha de escolha, em 400 px: depois de gerar, olhar a folha nova, em especial a nitidez e as pessoas na margem.
- pt: Escadaria do Munshi Ghat com templos e prédios altos, vista do rio Ganges, em Varanasi
- en: Steps of Munshi Ghat with temples and tall buildings, seen from the Ganges in Varanasi
- es: Escalinata del Munshi Ghat con templos y edificios altos, vista desde el Ganges, en Varanasi
- fr: Escaliers du Munshi Ghat, avec des temples et de hauts bâtiments, vus depuis le Gange, à Varanasi

Não usar a n 1 (FP): mostra o mesmo palácio da foto atual do guia.

## Correções de alt
**Erradas ou imprecisas (corrigir antes de aprovar)**

| Foto | Por quê |
|---|---|
| giants-causeway 1 | São 3 pessoas na ponte, não 2 |
| arches-canyonlands-moab 14 | Dead Horse Point é parque estadual, fora dos dois parques nacionais |
| dubrovnik 6 | A rua não está vazia: há gente ao fundo, borrada |
| fez-medina 2 | São dois minaretes no arco, não um |
| samarkand-bukhara-khiva 6 | A muralha ao lado da torre é lisa, cor de areia; o tijolo aparece no portão |

giants-causeway 1
- pt: Ponte de corda de Carrick-a-Rede, com três pessoas, entre a costa e uma ilha rochosa
- en: Carrick-a-Rede rope bridge, with three people on it, between the coast and a rocky island
- es: Puente de cuerda de Carrick-a-Rede, con tres personas, entre la costa y un islote rocoso
- fr: Pont de corde de Carrick-a-Rede, avec trois personnes, entre la côte et un îlot rocheux

arches-canyonlands-moab 14
- pt: Curva do rio Colorado vista do parque estadual Dead Horse Point, vizinho de Canyonlands
- en: Bend of the Colorado River seen from Dead Horse Point State Park, next to Canyonlands
- es: Curva del río Colorado vista desde el parque estatal Dead Horse Point, vecino de Canyonlands
- fr: Méandre du Colorado vu du parc d'État de Dead Horse Point, voisin de Canyonlands

dubrovnik 6
- pt: Stradun, a rua principal da cidade velha de Dubrovnik, quase vazia e iluminada à noite
- en: Stradun, the main street of Dubrovnik's old town, almost empty and lit up at night
- es: Stradun, la calle principal del casco antiguo de Dubrovnik, casi vacía e iluminada de noche
- fr: Stradun, la rue principale de la vieille ville de Dubrovnik, presque déserte et illuminée la nuit

fez-medina 2
- pt: Portão azul Bab Bou Jeloud, em Fez, com dois minaretes vistos pelo arco
- en: Blue gate of Bab Bou Jeloud in Fez, with two minarets seen through the arch
- es: Puerta azul Bab Bou Jeloud, en Fez, con dos minaretes vistos a través del arco
- fr: Porte bleue Bab Bou Jeloud, à Fès, avec deux minarets vus à travers l'arche

samarkand-bukhara-khiva 6
- pt: Torre azul do minarete Kalta Minor ao lado de uma muralha cor de areia, em Khiva
- en: Blue tower of the Kalta Minor minaret beside a sand-coloured wall in Khiva
- es: Torre azul del minarete Kalta Minor junto a una muralla de color arena, en Jiva
- fr: Tour bleue du minaret Kalta Minor à côté d'une muraille couleur sable, à Khiva

**Melhorias (opcionais)**

cliffs-of-moher 1: o texto não cita Moher
- pt: Torre O'Brien vista de longe, no topo gramado das falésias de Moher, com o oceano ao lado
- en: O'Brien's Tower seen from a distance on the grassy top of the Cliffs of Moher, beside the ocean
- es: Torre O'Brien vista de lejos, en lo alto cubierto de hierba de los acantilados de Moher, junto al océano
- fr: Tour O'Brien vue de loin, sur le sommet herbeux des falaises de Moher, au bord de l'océan

ephesus 6: es e fr já dizem hipocampo, o animal do mito; pt e en falam em cavalo-marinho
- pt: Mosaico das casas em terraço de Éfeso, com uma nereida sobre um hipocampo e um tritão
- en: Mosaic in the Terrace Houses of Ephesus showing a Nereid on a hippocamp and a Triton

## Correções de crédito (linhas prontas para `autores.json`)
O crédito impresso de Luca Galuzzi não atende: a página do arquivo pede "Luca Galuzzi - www.galuzzi.it" junto da imagem, e o nosso sai "Luca Galuzzi (Lucag)". O de Jorge Royan também pede o site, como exigência da licença. O de Bosinus sai em português nas quatro línguas.
```
 "USA 10654 Bryce Canyon Luca Galuzzi 2007.jpg": "Luca Galuzzi - www.galuzzi.it",
 "USA 10638 Bryce Canyon Luca Galuzzi 2007.jpg": "Luca Galuzzi - www.galuzzi.it",
 "India - Varanasi puja ceremony - 1772.jpg": "Jorge Royan / www.royan.com.ar",
 "Xiva kalta minor.jpg": "Bosinus (de.wikipedia)",
```
As duas de Galuzzi e a de Bosinus já existem no arquivo: TROCAR. A de Royan é para acrescentar. Os outros créditos têm autor e licença e estão limpos.

## Cortes do mapa a ajustar (campo `foco`, opcionais)
Desenhados e olhados.
- bryce-canyon-national-park 8: `[0.2, 0.5]`. No atual a trilha, que é o assunto, fica de fora; aparece só o leito seco ao lado.
- madeira-levadas-and-peaks 14: `[0.5, 0.5]`. No atual o arco-íris sai cortado; no novo aparece quase inteiro, e a palmeira perde folhas à esquerda.

## Pontos que pediram atenção
- **varanasi 2: aprovada com ressalva.** O sacerdote pode ser reconhecido. Passou porque oficia uma cerimônia pública, está de perfil e a meia distância, e não é momento íntimo. Há também rostos na plateia. Se a regra for "nenhum rosto reconhecível", reprovar: não há outra foto do aarti nas folhas, e a troca seria a n 13 (Mulagandha Kuti Vihara, em Sarnath, CC0).
- **giants-causeway 1: aprovada.** Ponte turística com corrimão de corda, pessoas minúsculas. Só o alt muda.
- **samarkand 6: aprovada.** É o Kalta Minor, em Khiva; nítida. A data de 2005 é a do envio.
- **arches 14: aprovada com o alt novo.** O USGS descreve o parque estadual como situado entre Canyonlands e Arches: https://www.usgs.gov/media/images/dead-horse-point-state-park-utah
- **ephesus 6: aprovada.** O título e a autora dizem Terrace Houses, e a coleção da Lawrence Technological University descreve o mesmo mosaico na Terrace House 2: Tritão com o tridente na mão esquerda, puxando as rédeas do hipocampo da nereida. É o que se vê na foto. A coordenada do arquivo é que está errada. https://ltuimagecollection.omeka.net/items/show/16666
- **bryce 6 e 8: aprovadas** com o crédito novo.
- **merzouga 3:** nossos dados só diziam "Marrocos"; a descrição do arquivo diz Erg Chebbi, Merzouga. O alt está certo.

## Aprovadas com ressalva
- luang-prabang 7: trabalhador no cais, visto de cima, com o rosto baixo; parece jovem, não dá para dizer a idade. Não é identificável.
- kathmandu-valley 4: multidão; alguns rostos pequenos na frente, nenhum é o assunto. Letreiro pequeno de restaurante.
- kathmandu-valley 6: duas pessoas de costas diante da porta. Sem cremação à vista.
- fez-medina 2: placa de hotel e toldo de refrigerante, pequenos.
- merzouga 1 e 11: nitidez baixa na medida, por serem areia lisa; em tamanho real estão boas.
- pamukkale 8, grand-teton 7 e ephesus 6: no corte do mapa o assunto não cabe inteiro (três arcos, celeiro, tritão). Na galeria cabe.
- delphi-and-olympia 23: a mais fraca do lote, mas correta.
- Falta de assunto: madeira não tem nenhuma levada (não há nas três folhas de escolha). Vale nova busca. Nas novas de ayutthaya não há Sukhothai, mas a foto atual do guia é de lá.

## Não conferido
- As páginas dos arquivos no Commons, e se as licenças mudaram depois do passo de gerar.
- Pedidos de crédito escritos só no texto da página: o passo de gerar lê apenas o campo próprio, e foi por isso que o site de Galuzzi não apareceu nele. Outros autores podem ter pedido parecido.
- A reserva varanasi 7 em tamanho grande.
- Se a Vereda do Areeiro (madeira 12), a trilha das falésias de Moher e a trilha Navajo (bryce 8) estão abertas hoje. As fotos não afirmam isso; o texto dos guias deve mandar confirmar.
- Como a galeria fica na página, no claro e no escuro.
