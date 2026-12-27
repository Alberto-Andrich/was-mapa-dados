#!/usr/bin/env python3
"""Gera v1/home/guia-destaque-1.json: a lista de guias da capa logo depois de "Antes de sair de casa" (27/12/2026).
A PRIMEIRA da lista e a que aparece na home. Trocar o guia = mudar a ordem de ORDEM (ou somar um guia em G), rodar e enviar o .json.
Uso: python3 -B ferramentas/home/guia-destaque.py"""
import json, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
ORDEM = ['franz-josef-land', 'oymyakon', 'batagaika-crater']
# foto = nome em v1/leves-h sem o -800/-1600; pos = corte no computador; posc = corte no celular (quadro quase quadrado)
# cada lingua: rotulo, titulo, chamada, texto alternativo, credito
G = {
 'franz-josef-land': dict(foto='FRANZ_JOSEF_LAND-_NEAR_CAPE_FLORA__19001494964_-b1afb42b', pos='50% 52%', posc='84% 50%',
  pt=['Guia de destino · Arquipélago polar · Rússia', 'Terra de Francisco José: as ilhas de gelo onde Nansen passou o inverno',
      'São mais de 190 ilhas quase cobertas de gelo, a cerca de 900 km do Polo Norte. Nansen e Johansen passaram ali o inverno de 1895 a 1896, em terra de ursos e morsas. EUA, Reino Unido e Canadá pedem para não viajar à Rússia: este guia é para ler, não é um convite.',
      'Paisagem da Terra de Francisco José perto do cabo Flora, no Ártico russo', 'Foto: Christopher Michel, CC BY 2.0, via Wikimedia Commons.'],
  en=['Destination guide · Polar archipelago · Russia', 'Franz Josef Land: the islands of ice where Nansen spent the winter',
      'More than 190 islands, almost buried in ice, lie some 900 km from the North Pole. Nansen and Johansen spent the winter of 1895 to 1896 here, in a land of bears and walruses. The US, UK and Canada say not to travel to Russia: this guide is for reading, not an invitation.',
      'Landscape of Franz Josef Land near Cape Flora, in the Russian Arctic', 'Photo: Christopher Michel, CC BY 2.0, via Wikimedia Commons.'],
  es=['Guía de destino · Archipiélago polar · Rusia', 'Tierra de Francisco José: las islas de hielo donde Nansen pasó el invierno',
      'Son más de 190 islas casi cubiertas de hielo, a unos 900 km del Polo Norte. Nansen y Johansen pasaron allí el invierno de 1895 a 1896, en tierra de osos y morsas. EE. UU., Reino Unido y Canadá piden no viajar a Rusia: esta guía es para leer, no es una invitación.',
      'Paisaje de la Tierra de Francisco José cerca del cabo Flora, en el Ártico ruso', 'Foto: Christopher Michel, CC BY 2.0, vía Wikimedia Commons.'],
  fr=['Guide de destination · Archipel polaire · Russie', 'Terre François-Joseph\u00a0: les îles de glace où Nansen a passé l’hiver',
      'Plus de 190 îles presque couvertes de glace, à environ 900 km du pôle Nord. Nansen et Johansen y ont passé l’hiver 1895-1896, au pays des ours et des morses. États-Unis, Royaume-Uni et Canada demandent de ne pas voyager en Russie\u00a0: ce guide se lit, ce n’est pas une invitation.',
      'Paysage de la Terre François-Joseph près du cap Flora, dans l’Arctique russe', 'Photo\u00a0: Christopher Michel, CC BY 2.0, via Wikimedia Commons.']),
 'oymyakon': dict(foto='20190228_Oymyakon_Russia-9350c332', pos='50% 50%', posc='54% 50%',
  pt=['Guia de destino · Aldeia do polo do frio · Rússia', 'Oymyakon: viver no polo do frio, na Iacútia',
      'Umas 500 pessoas vivem em Oymyakon, onde a média de janeiro é de −46 °C. O guia conta o recorde de frio, o cavalo que passa o inverno ao ar livre e a estrada aberta por presos do Gulag. EUA e Reino Unido desaconselham qualquer viagem à Rússia: é para ler, não é um convite.',
      'Estrada com neve entre árvores brancas em Oymyakon, no inverno, em fevereiro de 2019', 'Foto: Ilya Varlamov, CC BY-SA 4.0, via Wikimedia Commons.'],
  en=['Destination guide · Village at the Pole of Cold · Russia', 'Oymyakon: life at the Pole of Cold, in Yakutia',
      'Some 500 people live in Oymyakon, where the January average is −46 °C. The guide covers the cold record, the horse that spends winter outdoors and the road built by Gulag prisoners. The US and the UK advise against all travel to Russia: this is for reading, not an invitation.',
      'Snowy road between white trees in Oymyakon, in winter, in February 2019', 'Photo: Ilya Varlamov, CC BY-SA 4.0, via Wikimedia Commons.'],
  es=['Guía de destino · Aldea del Polo del Frío · Rusia', 'Oymyakon: vivir en el Polo del Frío, en Yakutia',
      'Unas 500 personas viven en Oymyakon, donde la media de enero es de −46 °C. La guía cuenta el récord de frío, el caballo que pasa el invierno al aire libre y la carretera abierta por presos del Gulag. EE. UU. y Reino Unido desaconsejan cualquier viaje a Rusia: es para leer, no una invitación.',
      'Carretera con nieve entre árboles blancos en Oymyakon, en invierno, en febrero de 2019', 'Foto: Ilya Varlamov, CC BY-SA 4.0, vía Wikimedia Commons.'],
  fr=['Guide de destination · Village du pôle du froid · Russie', 'Oïmiakon\u00a0: vivre au pôle du froid, en Iakoutie',
      'Environ 500 personnes vivent à Oïmiakon, où la moyenne de janvier est de −46 °C. Le guide raconte le record de froid, le cheval qui passe l’hiver dehors et la route ouverte par les prisonniers du Goulag. États-Unis et Royaume-Uni déconseillent tout voyage en Russie\u00a0: ce guide se lit, ce n’est pas une invitation.',
      'Route enneigée entre des arbres blancs à Oïmiakon, en hiver, en février 2019', 'Photo\u00a0: Ilya Varlamov, CC BY-SA 4.0, via Wikimedia Commons.']),
 'batagaika-crater': dict(foto='Gateway_to_Hell-_Batagaika_Crater_ESA22289466-cfb64b9f', pos='50% 23%', posc='53% 20%',
  pt=['Guia de destino · Solo congelado em colapso · Rússia', 'Cratera de Batagaika: o chão congelado que se abre na Sibéria',
      'O maior buraco de degelo conhecido no mundo fica na Iacútia. A parede recua cerca de 12 metros por ano e expõe restos de animais da era do gelo. EUA e Reino Unido desaconselham qualquer viagem à Rússia: este guia é para ler, não é um convite.',
      'Imagem de satélite da cratera de Batagaika, na Iacútia, feita com o infravermelho próximo', 'Imagem: European Space Agency, CC BY-SA 3.0 IGO, via Wikimedia Commons. Cores do infravermelho, não as naturais.'],
  en=['Destination guide · Collapsing frozen ground · Russia', 'Batagaika Crater: the frozen ground that is opening up in Siberia',
      'The largest known thaw slump in the world lies in Yakutia. Its wall retreats about 12 metres a year and exposes the remains of ice age animals. The US and the UK advise against all travel to Russia: this guide is for reading, not an invitation.',
      'Satellite image of Batagaika Crater in Yakutia, made with near-infrared light', 'Image: European Space Agency, CC BY-SA 3.0 IGO, via Wikimedia Commons. Infrared colours, not natural ones.'],
  es=['Guía de destino · Suelo helado en colapso · Rusia', 'Cráter de Batagaika: el suelo helado que se abre en Siberia',
      'El mayor hundimiento por deshielo que se conoce está en Yakutia. Su pared retrocede unos 12 metros al año y deja a la vista restos de animales de la era del hielo. EE. UU. y Reino Unido desaconsejan cualquier viaje a Rusia: esta guía es para leer, no es una invitación.',
      'Imagen de satélite del cráter de Batagaika, en Yakutia, hecha con infrarrojo cercano', 'Imagen: European Space Agency, CC BY-SA 3.0 IGO, vía Wikimedia Commons. Colores del infrarrojo, no los naturales.'],
  fr=['Guide de destination · Sol gelé qui s’effondre · Russie', 'Cratère de Batagaïka\u00a0: le sol gelé qui s’ouvre en Sibérie',
      'Le plus grand effondrement dû au dégel connu au monde se trouve en Iakoutie. Sa paroi recule d’environ 12 mètres par an et met au jour des restes d’animaux de l’ère glaciaire. États-Unis et Royaume-Uni déconseillent tout voyage en Russie\u00a0: ce guide se lit, ce n’est pas une invitation.',
      'Image satellite du cratère de Batagaïka, en Iakoutie, réalisée en proche infrarouge', 'Image\u00a0: European Space Agency, CC BY-SA 3.0 IGO, via Wikimedia Commons. Couleurs infrarouges, non naturelles.']),
}
L = []
for s in ORDEM:
    g = G[s]; w, h = Image.open(R + f'v1/leves-h/{g["foto"]}-1600.webp').size
    assert os.path.isfile(R + f'v1/leves-h/{g["foto"]}-800.webp'), s
    for l in ('pt', 'en', 'es', 'fr'): assert len(g[l]) == 5 and all(g[l]), (s, l)
    L.append(dict(s=s, foto=g['foto'], w=w, h=h, pos=g['pos'], posc=g['posc'], **{l: g[l] for l in ('pt', 'en', 'es', 'fr')}))
o = {'leia': 'Guia da capa logo depois de "Antes de sair de casa", na home. A primeira da lista aparece; as outras esperam a vez. Feito por ferramentas/home/guia-destaque.py. Lista vazia ou arquivo fora do ar: aparece o Thistlegorm.', 'guias': L}
json.dump(o, open(R + 'v1/home/guia-destaque-1.json', 'w'), ensure_ascii=False, indent=1)
print([(x['s'], x['w'], x['h']) for x in L], os.path.getsize(R + 'v1/home/guia-destaque-1.json'), 'bytes')
