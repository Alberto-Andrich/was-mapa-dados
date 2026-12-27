"""Galeria /galerias/thistlegorm sem imagem nova no Webflow (27/12/2026), pelo caminho da galeria do Léo Papini: as 7 fotos novas vivem no Worker e entram pelo texto da galeria.
  python3 -B monta.py -> ferramentas/cms/fila/galeria-thistlegorm-1.json (4 línguas), folha.jpg (sai/entra) e as conferências. Não usa rede, git nem CMS."""
import base64, glob, hashlib, html, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..')); W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; CM = 'https://commons.wikimedia.org/wiki/File:'
LG = ('pt', 'en', 'es', 'fr'); LOC = dict(zip(LG, ('64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f')))
GAL = '6b10d92a793e3b42913656d7'; IDS = ['6b10d9ab793e3b42913670' + x for x in '84 89 8e 93 98 9d a2 a7 ac b1 b6 bb c0 c5 ca cf d4 d9 de e3 e8 ed f2 f7 fc'.split()]; assert len(IDS) == 25
DD = 'Pecio SS Thistlegorm, mar Rojo, Egipto, 2022-03-29, DD {}.jpg'; MR = 'Thistlegorm-red-sea-mar-rojo-mer-rouge ({}).jpg'; S4, S3 = 'CC BY-SA 4.0', 'CC BY-SA 3.0'
REC = (' (recorte da WAS)', ' (cropped by WAS)', ' (recorte de la WAS)', ' (recadrée par la WAS)')
# lugar na galeria, arquivo no Worker, título no Commons, autor, licença, título, legenda, texto alternativo
N = [
 (1, 'thistlegorm-mer-rouge-1-recorte-was', MR.format(1), 'Wikicomman', S4, ('Casco', 'Hull', 'Casco', 'Coque'),
  ('O casco do Thistlegorm, com uma coluna de bolhas subindo à esquerda.', 'The hull of the Thistlegorm, with a column of bubbles rising on the left.', 'El casco del Thistlegorm, con una columna de burbujas que sube a la izquierda.', 'La coque du Thistlegorm, avec une colonne de bulles qui monte à gauche.'),
  ('Casco inclinado do Thistlegorm em água azul, com bolhas subindo à esquerda', 'Sloping hull of the Thistlegorm in blue water, with bubbles rising on the left', 'Casco inclinado del Thistlegorm en agua azul, con burbujas que suben a la izquierda', 'Coque inclinée du Thistlegorm dans une eau bleue, avec des bulles qui montent à gauche')),
 (9, 'thistlegorm-mer-rouge-5-recorte-was', MR.format(5), 'Wikicomman', S4, ('Carga', 'Cargo', 'Carga', 'Cargaison'),
  ('Uma roda coberta de sedimento, à luz de uma lanterna.', 'A wheel coated in sediment, lit by a torch.', 'Una rueda cubierta de sedimento, a la luz de una linterna.', 'Une roue couverte de sédiments, à la lumière d’une lampe.'),
  ('Roda coberta de sedimento no escuro, iluminada por uma lanterna', 'Wheel coated in sediment in the dark, lit by a torch', 'Rueda cubierta de sedimento en la oscuridad, iluminada por una linterna', 'Roue couverte de sédiments dans l’obscurité, éclairée par une lampe')),
 (14, 'Aft_view_Thistlegorm-c35b1e24', 'Aft view Thistlegorm.jpg', 'Woodym555', S3, ('Vida marinha', 'Marine life', 'Vida marina', 'Vie marine'),
  ('Peixes entre as vigas do navio, cobertas de corais.', 'Fish among the ship’s coral-covered beams.', 'Peces entre las vigas del barco, cubiertas de corales.', 'Des poissons entre les poutres du navire, couvertes de coraux.'),
  ('Peixes entre vigas cobertas de corais, com a água azul-turquesa ao fundo', 'Fish among coral-covered beams, with turquoise water behind', 'Peces entre vigas cubiertas de corales, con el agua turquesa al fondo', 'Poissons entre des poutres couvertes de coraux, sur fond d’eau turquoise')),
 (17, 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_35-9baf6b60', DD.format(35), 'Diego Delso', S4, ('Motocicletas', 'Motorcycles', 'Motocicletas', 'Motos'),
  ('Motocicletas cobertas de sedimento, com partículas suspensas na água.', 'Motorcycles coated in sediment, with particles suspended in the water.', 'Motocicletas cubiertas de sedimento, con partículas en suspensión en el agua.', 'Des motos couvertes de sédiments, avec des particules en suspension dans l’eau.'),
  ('Rodas de motocicletas cobertas de sedimento no escuro, com partículas suspensas na água', 'Motorcycle wheels coated in sediment in the dark, with particles suspended in the water', 'Ruedas de motocicletas cubiertas de sedimento en la oscuridad, con partículas en suspensión en el agua', 'Roues de motos couvertes de sédiments dans l’obscurité, avec des particules en suspension dans l’eau')),
 (18, 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_05-94aef103', DD.format('05'), 'Diego Delso', S4, ('Destroços', 'Wreckage', 'Restos', 'Débris'),
  ('Rodas com pneu e barras de metal entre os destroços do navio.', 'Wheels with tyres and metal bars among the ship’s wreckage.', 'Ruedas con neumático y barras de metal entre los restos del barco.', 'Des roues avec leurs pneus et des barres de métal parmi les débris du navire.'),
  ('Duas rodas com pneu e barras de metal cobertas de crosta entre os destroços', 'Two wheels with tyres and encrusted metal bars among the wreckage', 'Dos ruedas con neumático y barras de metal cubiertas de incrustaciones entre los restos', 'Deux roues avec leurs pneus et des barres de métal couvertes de concrétions parmi les débris')),
 (22, 'thistlegorm-mer-rouge-6-recorte-was', MR.format(6), 'Wikicomman', S4, ('Caminhão', 'Truck', 'Camión', 'Camion'),
  ('A cabine de um caminhão, iluminada por uma lanterna.', 'The cab of a truck, lit by a torch.', 'La cabina de un camión, iluminada por una linterna.', 'La cabine d’un camion, éclairée par une lampe.'),
  ('Cabine de caminhão sem o vidro da janela, coberta de sedimento e iluminada por uma lanterna', 'Truck cab with its window glass gone, coated in sediment and lit by a torch', 'Cabina de camión sin el cristal de la ventana, cubierta de sedimento e iluminada por una linterna', 'Cabine de camion sans la vitre de la fenêtre, couverte de sédiments et éclairée par une lampe')),
 (23, 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_26-992619c2', DD.format(26), 'Diego Delso', S4, ('Casco', 'Hull', 'Casco', 'Coque'),
  ('Um mergulhador nada ao lado do casco.', 'A diver swims beside the hull.', 'Un buzo nada junto al casco.', 'Un plongeur nage le long de la coque.'),
  ('Mergulhador ao lado do casco, com partes quebradas do navio em primeiro plano', 'Diver beside the hull, with broken parts of the ship in the foreground', 'Buzo junto al casco, con partes rotas del barco en primer plano', 'Plongeur le long de la coque, avec des parties brisées du navire au premier plan'))]
SAEM = {n[0] for n in N}; FICAM = [x for i, x in enumerate(IDS, 1) if i not in SAEM]; assert len(FICAM) == 18
TXT = (('as peças de locomotiva espalhadas pelo convés e pela areia, e, dentro', 'um tênder de locomotiva e, dentro'), ('the locomotive parts scattered across the deck and the sand', 'a locomotive tender'), ('las piezas de locomotora esparcidas por la cubierta y la arena', 'un ténder de locomotora'), ('les pièces de locomotive éparpillées sur le pont et sur le sable', 'un tender de locomotive'))
LIC = ((', com licenças livres (CC BY, CC BY-SA, CC0 ou domínio público)', ', com licenças livres'), (', under free licenses (CC BY, CC BY-SA, CC0 or public domain)', ', under free licenses'), (', con licencias libres (CC BY, CC BY-SA, CC0 o dominio público)', ', con licencias libres'), (', sous licences libres (CC BY, CC BY-SA, CC0 ou domaine public)', ', sous licences libres'))
CORTE = (' As fotos vêm', ' The photos come', ' Las fotos provienen', ' Les photos proviennent')
COPY = ('Fotos: Wikimedia Commons, em licenças livres. Autor e licença citados em cada foto.', 'Photos: Wikimedia Commons, under free licenses. Author and license credited on each photo.', 'Fotos: Wikimedia Commons, con licencias libres. Autor y licencia citados en cada foto.', 'Photos\xa0: Wikimedia Commons, sous licences libres. Auteur et licence cités sur chaque photo.')
def onde(n, w): return next(p for p in (f'{R}/v1/leves-h/{n}-{w}.webp', f'{A}/v1/leves-h/{n}-{w}.webp') if os.path.exists(p))
def main():
    from PIL import Image, ImageDraw
    js = open(A + '/v1/site/galeria-corpo-1.2.0.js', 'rb').read(); sri = 'sha384-' + base64.b64encode(hashlib.sha384(js).digest()).decode()
    idx = next(i for i in json.load(open(R + '/v1/busca/indice.json', encoding='utf-8'))['itens'] if i['p'] == '/galerias/thistlegorm'); itens = []; e = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#39;')
    for k, l in enumerate(LG):
        t = idx['l'][l][1]
        for a, b in (TXT[k], LIC[k]): assert t.count(a) == 1 or t.count(b) == 1, (l, a); t = t.replace(a, b)
        assert t.count(CORTE[k]) == 1, l; i = t.index(CORTE[k]); ps = [t[:i], t[i + 1:]]
        fg = ''
        for p, n, com, autor, lic, tit, leg, alt in N:
            w, h = Image.open(onde(n, 800)).size; onde(n, 1600)
            fg += (f"<figure data-p='{p}' data-g='{W}leves-h/{n}-1600.webp' data-l='{e(lic + (REC[k] if 'recorte' in n else ''))}' data-f='{e(CM + com.replace(' ', '_'))}'><img src='{W}leves-h/{n}-800.webp' width='{w}' height='{h}' loading='lazy' alt='{e(alt[k])}'>"
                   f"<figcaption><strong>{tit[k]}</strong> <span>{leg[k]}</span> <small>{autor}</small></figcaption></figure>")
        rte = ("<div data-rt-embed-type='true'><style>.lpg-fonte{display:none}</style><noscript><style>.lpg-fonte{display:block!important}</style></noscript><div class='lpg' data-direitos='soma' data-ficam='18'>" + ''.join(f'<p>{x}</p>' for x in ps) +
               f"<div class='lpg-fonte'>{fg}</div></div><script src='{W}site/galeria-corpo-1.2.0.js' integrity='{sri}' crossorigin='anonymous'></script></div>")
        itens.append({'id': GAL, 'cmsLocaleId': LOC[l], 'slug': 'thistlegorm', 'lingua': l, 'fieldData': {'fotos-da-galeria': FICAM, 'descricao-rte': rte, 'descricao-html': t, 'copyright': COPY[k], 'thumb': None, 'vertical-thumb': None, 'thumb-1x1-search': None}})
    s = json.dumps(itens); assert 'website-files' not in s and 'CC0' not in s and '"url"' not in s
    json.dump({'colecao': '64deae254b5dc28b318043cd', 'aviso': 'Galeria do Thistlegorm: 7 fotos reais pelo Worker no lugar das 7 com cara de IA (ficam 18 do CMS + 7 = 25). Nenhuma imagem nova no Webflow. Aprovado em 27/12/2026, 16h32. SÓ GRAVAR com os 2 recortes e galeria-corpo-1.2.0.js já respondendo 200 no Worker.', 'itens': itens}, open(R + '/ferramentas/cms/fila/galeria-thistlegorm-1.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sh = Image.new('RGB', (1000, 7 * 300), 'white'); d = ImageDraw.Draw(sh)
    for i, z in enumerate(N):
        v = sorted(glob.glob(f'{R}/v1/leves/*thistlegorm-gal-{z[0]:02d}-960.webp'))[0]
        for x, p, r in ((0, v, f'SAI gal-{z[0]:02d}  {IDS[z[0] - 1]}'), (500, onde(z[1], 800), 'ENTRA ' + z[1])): im = Image.open(p).convert('RGB'); im.thumbnail((490, 275)); sh.paste(im, (x, i * 300)); d.text((x + 4, i * 300 + 278), r[:78], fill='black')
    sh.save(A + '/folha.jpg', quality=82); print('fila pronta, 4 línguas;', 'script', sri); print('saem:', {f'gal-{p:02d}': IDS[p - 1] for p in sorted(SAEM)})
if __name__ == '__main__': main()
