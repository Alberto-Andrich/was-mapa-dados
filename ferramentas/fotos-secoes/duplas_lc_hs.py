# Fotos de seção (campo fotos-das-secoes) para os perfis separados de Lewis, Clark, Harper e Stuck.
# Fotos copiadas dos itens antigos lewis-and-clark e harper-and-stuck (rascunho). 18/12/2026.
# fs-I-J: I = índice (desde 0) das seções com h2; J = depois do J-ésimo parágrafo.
import json, os
CDN = 'https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/'
VER = {'pt': 'Ver no Commons', 'en': 'View on Commons', 'es': 'Ver en Commons', 'fr': 'Voir sur Commons'}
INTRO = {'pt': 'As imagens têm licença livre ou são de domínio público, com os créditos abaixo.',
         'en': 'The images have a free licence or are in the public domain, with the credits below.',
         'es': 'Las imágenes tienen licencia libre o son de dominio público, con los créditos abajo.',
         'fr': 'Les images sont sous licence libre ou dans le domaine public, avec les crédits ci-dessous.'}
VIA = {'pt': 'via Wikimedia Commons', 'en': 'via Wikimedia Commons', 'es': 'vía Wikimedia Commons', 'fr': 'via Wikimedia Commons'}

FOTOS = {
 'missouri': dict(
  arq='6b0903ef399c5ef270dedec4_lewisclark-missouri-breaks.jpg',
  url='https://commons.wikimedia.org/wiki/File:Upper_Missouri_Breaks_NM_(8914214495).jpg',
  alt={'pt': 'Rio largo e sinuoso entre colinas áridas e falésias claras',
       'en': 'A wide, winding river between bare hills and pale cliffs',
       'es': 'Río ancho y sinuoso entre colinas áridas y acantilados claros',
       'fr': 'Large rivière sinueuse entre des collines arides et des falaises claires'},
  cap={'pt': 'O rio Missouri no Upper Missouri River Breaks, em Montana, trecho que a expedição subiu em maio de 1805.',
       'en': 'The Missouri River in the Upper Missouri River Breaks, Montana, a stretch the expedition travelled up in May 1805.',
       'es': 'El río Misuri en los Upper Missouri River Breaks, en Montana, tramo que la expedición remontó en mayo de 1805.',
       'fr': 'Le Missouri dans les Upper Missouri River Breaks, au Montana, tronçon que l’expédition remonta en mai 1805.'},
  cred={'pt': 'Foto do Bureau of Land Management, dos Estados Unidos', 'en': 'Photo by the US Bureau of Land Management',
        'es': 'Foto del Bureau of Land Management de los Estados Unidos', 'fr': 'Photo du Bureau of Land Management des États-Unis'},
  lic={'pt': 'Domínio público', 'en': 'Public domain', 'es': 'Dominio público', 'fr': 'Domaine public'}),
 'cabo': dict(
  arq='6b0903f0c16ed4feaa4aabf2_lewisclark-cape-disappointment.jpg',
  url='https://commons.wikimedia.org/wiki/File:Cape_Disappointment_and_Cape_Disappointment_Light.jpg',
  alt={'pt': 'Promontório coberto de floresta com um farol branco, diante de ondas fortes',
       'en': 'A forested headland with a white lighthouse, facing heavy surf',
       'es': 'Promontorio cubierto de bosque con un faro blanco, frente a olas fuertes',
       'fr': 'Promontoire boisé avec un phare blanc, face à de fortes vagues'},
  cap={'pt': 'O Cabo Disappointment, na foz do rio Columbia, no Pacífico, que a expedição alcançou em novembro de 1805.',
       'en': 'Cape Disappointment, at the mouth of the Columbia River on the Pacific, which the expedition reached in November 1805.',
       'es': 'El cabo Disappointment, en la desembocadura del río Columbia, en el Pacífico, al que la expedición llegó en noviembre de 1805.',
       'fr': 'Le cap Disappointment, à l’embouchure du Columbia, sur le Pacifique, que l’expédition atteignit en novembre 1805.'},
  cred={'pt': 'Foto de Adbar', 'en': 'Photo by Adbar', 'es': 'Foto de Adbar', 'fr': 'Photo d’Adbar'},
  lic={l: 'CC BY-SA 3.0' for l in VER}),
 'yukon': dict(
  arq='6b08fe2a1e69b66c6a7f3249_harper-rio-yukon.jpg',
  url='https://commons.wikimedia.org/wiki/File:The_Yukon_River,_Alaska_(4904276707).jpg',
  alt={'pt': 'Foto antiga de um rio largo ao entardecer, com barcos e uma ilha escura ao fundo',
       'en': 'Old photo of a wide river at dusk, with boats and a dark island in the background',
       'es': 'Foto antigua de un río ancho al atardecer, con barcos y una isla oscura al fondo',
       'fr': 'Photo ancienne d’un large fleuve au crépuscule, avec des bateaux et une île sombre au fond'},
  cap={'pt': 'O rio Yukon, no Alasca, numa foto antiga. Era a estrada do vale onde Walter Harper cresceu.',
       'en': 'The Yukon River, Alaska, in an old photo. It was the highway of the valley where Walter Harper grew up.',
       'es': 'El río Yukón, en Alaska, en una foto antigua. Era el camino del valle donde creció Walter Harper.',
       'fr': 'Le Yukon, en Alaska, sur une photo ancienne. C’était la route de la vallée où Walter Harper a grandi.'},
  cred={'pt': 'Imagem do acervo da Universidade Estadual do Oregon', 'en': 'Image from the Oregon State University collection',
        'es': 'Imagen del acervo de la Universidad Estatal de Oregón', 'fr': 'Image des collections de l’université d’État de l’Oregon'},
  lic={'pt': 'Domínio público', 'en': 'Public domain', 'es': 'Dominio público', 'fr': 'Domaine public'}),
 'denali': dict(
  arq='6b08fe2aa65c2403d43a4419_harper-denali.jpg',
  url='https://commons.wikimedia.org/wiki/File:Mt._McKinley_-_Denali_National_Park_(14820969513).jpg',
  alt={'pt': 'Grande montanha nevada sob céu azul, acima de um lago e de colinas verdes',
       'en': 'A huge snow-covered mountain under a blue sky, above a lake and green hills',
       'es': 'Gran montaña nevada bajo un cielo azul, sobre un lago y colinas verdes',
       'fr': 'Grande montagne enneigée sous un ciel bleu, au-dessus d’un lac et de collines vertes'},
  cap={'pt': 'O Denali, a montanha de 6.190 metros que Hudson Stuck sonhava subir.',
       'en': 'Denali, the 6,190-metre mountain Hudson Stuck dreamed of climbing.',
       'es': 'El Denali, la montaña de 6190 metros que Hudson Stuck soñaba con subir.',
       'fr': 'Le Denali, la montagne de 6 190 mètres que Hudson Stuck rêvait de gravir.'},
  cred={'pt': 'Foto de Gregory "Slobirdr" Smith', 'en': 'Photo by Gregory "Slobirdr" Smith',
        'es': 'Foto de Gregory "Slobirdr" Smith', 'fr': 'Photo de Gregory "Slobirdr" Smith'},
  lic={l: 'CC BY-SA 2.0' for l in VER}),
 'muldrow': dict(
  arq='6b08fe2ade8ee99239ebaa6d_harper-geleira-muldrow.jpg',
  url="https://commons.wikimedia.org/wiki/File:The_Muldrow_Glacier,_leading_up_to_North_America%27s_tallest_peak,_Denali._(451d35cf-36ae-47be-9d61-c4c77bf8003c).JPG",
  alt={'pt': 'Uma geleira larga e cheia de fendas subindo entre montanhas nevadas',
       'en': 'A wide, crevassed glacier rising between snowy mountains',
       'es': 'Un glaciar ancho y lleno de grietas que sube entre montañas nevadas',
       'fr': 'Un large glacier crevassé qui monte entre des montagnes enneigées'},
  cap={'pt': 'A geleira Muldrow, o caminho da expedição de 1913 rumo ao alto do Denali.',
       'en': 'The Muldrow Glacier, the 1913 expedition’s route towards the top of Denali.',
       'es': 'El glaciar Muldrow, el camino de la expedición de 1913 hacia lo alto del Denali.',
       'fr': 'Le glacier Muldrow, la route de l’expédition de 1913 vers le sommet du Denali.'},
  cred={'pt': 'Foto do Serviço Nacional de Parques dos EUA', 'en': 'Photo by the US National Park Service',
        'es': 'Foto del Servicio de Parques Nacionales de Estados Unidos', 'fr': 'Photo du Service des parcs nationaux des États-Unis'},
  lic={'pt': 'Domínio público', 'en': 'Public domain', 'es': 'Dominio público', 'fr': 'Domaine public'}),
}
# slug: (id, [(foto, I, J)])
PERFIS = {
 'meriwether-lewis': ('6b257925e9dcf51eb005da4b', [('missouri', 1, 1)]),
 'william-clark':    ('6b257925e9dcf51eb005da4d', [('cabo', 1, 2)]),
 'walter-harper':    ('6b25ae65b859bd36378c4d06', [('yukon', 0, 2)]),
 'hudson-stuck':     ('6b25ae65b859bd36378c4d08', [('denali', 1, 2), ('muldrow', 2, 1)]),
}

def esc(s): return s.replace("'", '&#39;')

def html(slug, l):
    figs, creds = [], []
    for k, i, j in PERFIS[slug][1]:
        f = FOTOS[k]
        figs.append(f"<figure class='dw-fig fs-{i}-{j}' style='max-width:1040px;margin:10px auto 34px'><img src='{CDN}{f['arq']}' loading='lazy' alt='{esc(f['alt'][l])}' class='dw-img'><figcaption class='dw-cap'>{f['cap'][l]} {f['cred'][l]}. {f['lic'][l]}, {VIA[l]}.</figcaption></figure>")
        creds.append(f"<p class='dw-small fs-cred'>{f['alt'][l]}. {f['cred'][l]}. {f['lic'][l]}. <a href='{f['url']}' class='dw-link'>{VER[l]}</a></p>")
    return "<div data-rt-embed-type='true'>" + ''.join(figs) + ''.join(creds) + "</div>"  # sem fs-intro: ela trocaria o 1º parágrafo dos créditos (que diz a data da conferência dos fatos)

if __name__ == '__main__':
    out = {s: {l: html(s, l) for l in VER} for s in PERFIS}
    os.makedirs('backup-webflow/fotos-secoes-duplas-2026-12-18', exist_ok=True)
    json.dump({s: {'id': PERFIS[s][0], 'html': out[s]} for s in PERFIS},
              open('backup-webflow/fotos-secoes-duplas-2026-12-18/depois.json', 'w'), ensure_ascii=False, indent=1)
    print('ok')
