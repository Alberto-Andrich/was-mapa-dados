"""Galeria /galerias/thistlegorm: tira as 7 fotos com cara de IA e põe 7 reais no mesmo lugar (27/12/2026). Continuam 25: o mosaico não muda. Nada se apaga.
  python3 -B galeria.py               -> fotos-novas.json (mesmo formato de backup-webflow/galeria-astrofotografia-2026-12-15/gal-astro.json), v1/leves-h/ (recortes e capas) e folha.jpg
  python3 -B galeria.py fila LIDO.json -> ferramentas/cms/fila/galeria-thistlegorm-1.json
     LIDO.json = {"galeria": [os 4 itens-língua da galeria, como na cópia do gravar.py], "fotos": [{"id": "...", "texto": "qualquer coisa do item que traga o nome do arquivo"}, ...as 25], "novas": {"thistlegorm-26": "id", ...as 7}}"""
import json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..')); W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'; CM = 'https://commons.wikimedia.org/wiki/File:'
LG = ('pt', 'en', 'es', 'fr'); DD = 'Pecio SS Thistlegorm, mar Rojo, Egipto, 2022-03-29, DD {}.jpg'; MR = 'Thistlegorm-red-sea-mar-rojo-mer-rouge ({}).jpg'
S4, S3 = 'CC BY-SA 4.0', 'CC BY-SA 3.0'
# sai (arquivo de hoje), o que era, arquivo novo, título no Commons, autor, licença, assunto, legenda
N = [
 ('gal-01', 'wrack4', 'thistlegorm-mer-rouge-1-recorte-was', MR.format(1), 'Wikicomman', S4, ('Casco', 'Hull', 'Casco', 'Coque'), ('O casco do Thistlegorm, com uma coluna de bolhas subindo à esquerda.', 'The hull of the Thistlegorm, with a column of bubbles rising on the left.', 'El casco del Thistlegorm, con una columna de burbujas que sube a la izquierda.', 'La coque du Thistlegorm, avec une colonne de bulles qui monte à gauche.')),
 ('gal-09', 'wrack6', 'thistlegorm-mer-rouge-5-recorte-was', MR.format(5), 'Wikicomman', S4, ('Carga', 'Cargo', 'Carga', 'Cargaison'), ('Uma roda coberta de sedimento, à luz de uma lanterna.', 'A wheel coated in sediment, lit by a torch.', 'Una rueda cubierta de sedimento, a la luz de una linterna.', 'Une roue couverte de sédiments, à la lumière d’une lampe.')),
 ('gal-14', 'wrack5', 'Aft_view_Thistlegorm-c35b1e24', 'Aft view Thistlegorm.jpg', 'Woodym555', S3, ('Vida marinha', 'Marine life', 'Vida marina', 'Vie marine'), ('Peixes entre as vigas do navio, cobertas de corais.', 'Fish among the ship’s coral-covered beams.', 'Peces entre las vigas del barco, cubiertas de corales.', 'Des poissons entre les poutres du navire, couvertes de coraux.')),
 ('gal-17', 'wrack1', 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_35-9baf6b60', DD.format(35), 'Diego Delso', S4, ('Motocicletas', 'Motorcycles', 'Motocicletas', 'Motos'), ('Motocicletas cobertas de sedimento, com partículas suspensas na água.', 'Motorcycles coated in sediment, with particles suspended in the water.', 'Motocicletas cubiertas de sedimento, con partículas en suspensión en el agua.', 'Des motos couvertes de sédiments, avec des particules en suspension dans l’eau.')),
 ('gal-18', 'wrack3', 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_05-94aef103', DD.format('05'), 'Diego Delso', S4, ('Destroços', 'Wreckage', 'Restos', 'Débris'), ('Rodas com pneu e barras de metal entre os destroços do navio.', 'Wheels with tyres and metal bars among the ship’s wreckage.', 'Ruedas con neumático y barras de metal entre los restos del barco.', 'Des roues avec leurs pneus et des barres de métal parmi les débris du navire.')),
 ('gal-22', 'wrack2', 'thistlegorm-mer-rouge-6-recorte-was', MR.format(6), 'Wikicomman', S4, ('Caminhão', 'Truck', 'Camión', 'Camion'), ('A cabine de um caminhão, iluminada por uma lanterna.', 'The cab of a truck, lit by a torch.', 'La cabina de un camión, iluminada por una linterna.', 'La cabine d’un camion, éclairée par une lampe.')),
 ('gal-23', 'mesma aparência da série wrack', 'Pecio_SS_Thistlegorm__mar_Rojo__Egipto__2022-03-29__DD_26-992619c2', DD.format(26), 'Diego Delso', S4, ('Casco', 'Hull', 'Casco', 'Coque'), ('Um mergulhador nada ao lado do casco.', 'A diver swims beside the hull.', 'Un buzo nada junto al casco.', 'Un plongeur nage le long de la coque.'))]
RECORTE = (' (recorte da WAS)', ' (cropped by WAS)', ' (recorte de la WAS)', ' (recadrée par la WAS)')
CAPAS = {'thumb': 'thistlegorm-galeria-capa-3x2-was.webp', 'vertical-thumb': 'thistlegorm-galeria-capa-vertical-was.webp', 'thumb-1x1-search': 'thistlegorm-galeria-capa-quadrada-was.webp'}
ALT = ('Quatro mergulhadores descem entre partes do casco do Thistlegorm', 'Four divers descend between sections of the Thistlegorm’s hull', 'Cuatro buzos descienden entre partes del casco del Thistlegorm', 'Quatre plongeurs descendent entre des parties de la coque du Thistlegorm')
TXT = (('as peças de locomotiva espalhadas pelo convés e pela areia', 'um tênder de locomotiva'), ('the locomotive parts scattered across the deck and the sand', 'a locomotive tender'), ('las piezas de locomotora esparcidas por la cubierta y la arena', 'un ténder de locomotora'), ('les pièces de locomotive éparpillées sur le pont et sur le sable', 'un tender de locomotive'))
def acha(n, w): return next(p for p in (f'{A}/v1/leves-h/{n}-{w}.webp', f'{R}/v1/leves-h/{n}-{w}.webp') if os.path.exists(p))
def prepara():
    from PIL import Image, ImageDraw
    os.makedirs(A + '/v1/leves-h', exist_ok=True)
    def grava(im, p, icc): im.save(p, 'WEBP', quality=82, method=6, **({'icc_profile': icc} if icc else {})); print(os.path.basename(p), im.size, os.path.getsize(p))
    for n, velho in (('thistlegorm-mer-rouge-1-recorte-was', 'Thistlegorm-red-sea-mar-rojo-mer-rouge__1_-3b0e2247'), ('thistlegorm-mer-rouge-5-recorte-was', 'Thistlegorm-red-sea-mar-rojo-mer-rouge__5_-31bde2c3')):  # tira a faixa verde do pé, como em 27/12
        im = Image.open(f'{R}/v1/leves-h/{velho}-1600.webp'); icc = im.info.get('icc_profile'); im = im.convert('RGB'); im = im.crop((0, 0, im.width, round(im.height * 896 / 908)))
        r, g, b = im.getpixel((im.width // 2, im.height - 1)); assert not (g > 110 and r < 30 and b < 60), 'sobrou faixa verde'
        for w in (800, 1600): grava(im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS), f'{A}/v1/leves-h/{n}-{w}.webp', icc)
    im = Image.open(R + '/v1/leves-h/Descendiendo_al_Thistlegorm-cor-was-1600.webp'); icc = im.info.get('icc_profile'); im = im.convert('RGB'); L, H = im.size
    for k, prop in (('thumb', 3 / 2), ('vertical-thumb', 3 / 5), ('thumb-1x1-search', 1)):
        w, h = (round(H * prop), H) if H * prop <= L else (L, round(L / prop)); x = min(max(round(L * (.565 if prop < 1 else .545) - w / 2), 0), L - w); y = min(max(round(H * .43 - h / 2), 0), H - h); c = im.crop((x, y, x + w, y + h))
        if c.width > 1200: c = c.resize((1200, round(1200 / prop)), Image.LANCZOS)
        grava(c, f'{A}/v1/leves-h/{CAPAS[k]}', icc)
    o = []
    for i, (sai, era, n, t, autor, lic, ass, leg) in enumerate(N):
        acha(n, 800); corte = n.endswith('recorte-was')
        o.append({'ordem': i + 1, 'entra_no_lugar_de': 'thistlegorm-' + sai, 'arquivo': t, 'url': W + n + '-1600.webp', 'assunto': list(ass), 'credito': autor, 'licenca': [lic + (RECORTE[k] if corte else '') for k in range(4)], 'vertical': False, 'legenda': list(leg), 'link': CM + t.replace(' ', '_'), 'slug': f'thistlegorm-{26 + i}'})
    json.dump(o, open(A + '/fotos-novas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    import glob
    sh = Image.new('RGB', (1000, 7 * 300 + 420), 'white'); d = ImageDraw.Draw(sh)
    for i, z in enumerate(N):
        v = sorted(glob.glob(f'{R}/v1/leves/*thistlegorm-{z[0]}-960.webp'))[0]
        for x, p in ((0, v), (500, acha(z[2], 800))): im = Image.open(p).convert('RGB'); im.thumbnail((490, 275)); sh.paste(im, (x, i * 300)); d.text((x + 4, i * 300 + 278), ('SAI ' + z[0] if x == 0 else 'ENTRA ' + z[2])[:75], fill='black')
    x = 0
    for k, c in CAPAS.items(): im = Image.open(f'{A}/v1/leves-h/{c}').convert('RGB'); im.thumbnail((330, 380)); sh.paste(im, (x, 2100)); d.text((x, 2490), k, fill='black'); x += 335
    sh.save(A + '/folha.jpg', quality=82); print('fotos novas:', len(o))
def fila(arq):
    L = json.load(open(arq, encoding='utf-8')); novas = json.load(open(A + '/fotos-novas.json', encoding='utf-8')); G = L['galeria']; por = {x['cmsLocaleId']: x for x in G}
    LOC = dict(zip(LG, ('64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f'))); base = por[LOC['pt']]; ids = base['fieldData']['fotos-da-galeria']; assert len(ids) == len(set(ids)) == 25, len(ids)
    troca = {}
    for z in novas:
        c = [f['id'] for f in L['fotos'] if z['entra_no_lugar_de'] in json.dumps(f)]; assert len(c) == 1, (z['entra_no_lugar_de'], len(c)); troca[c[0]] = L['novas'][z['slug']]
    assert len(set(troca.values())) == 7 and all(k in ids for k in troca); lista = [troca.get(i, i) for i in ids]; assert len(set(lista)) == 25
    cc0 = any('CC0' in json.dumps(f, ensure_ascii=False) for f in L['fotos'] if f['id'] not in troca); itens = []
    for n, l in enumerate(LG):
        g = por[LOC[l]]; f = g['fieldData']; assert f['slug'] == 'thistlegorm' and f['fotos-da-galeria'] == ids, l; fd = {'fotos-da-galeria': lista}
        for k in ('descricao-rte', 'descricao-html'):
            v = f.get(k) or ''
            if v: assert v.count(TXT[n][0]) == 1, (l, k, 'o texto mudou'); fd[k] = v.replace(*TXT[n])
        if not cc0:
            for k in ('descricao-rte', 'descricao-html'):
                if k in fd: fd[k] = fd[k].replace(', CC0 ', ' ')
            fd['copyright'] = re.sub(r'\s*;\s*CC0', '', f['copyright']); assert 'CC0' not in fd['copyright'], l
        for k, c in CAPAS.items(): fd[k] = {'url': W + c, 'alt': ALT[n]}
        itens.append({'id': g['id'], 'cmsLocaleId': LOC[l], 'slug': 'thistlegorm', 'lingua': l, 'fieldData': fd})
    s = R + '/ferramentas/cms/fila/galeria-thistlegorm-1.json' if not os.environ.get('SAIDA') else os.environ['SAIDA']
    json.dump({'colecao': '64deae254b5dc28b318043cd', 'aviso': 'Galeria do Thistlegorm: 7 fotos reais no lugar das 7 com cara de IA, e capa nova. Aprovado em 27/12/2026, 16h32.', 'itens': itens}, open(s, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('fila:', s, '| outras fotos em CC0:', cc0)
if __name__ == '__main__': fila(sys.argv[2]) if sys.argv[1:2] == ['fila'] else prepara()
