"""Thistlegorm, 27/12/2026: fotos escolhidas (principal e reserva), textos nas 4 línguas e ferramentas.
Nada aqui grava no CMS, publica ou usa git. Rodar na raiz do repositório:
  python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-27/fotos.py pedido   -> escolhidas/lote-90.json (pedido de download, só fotos do Commons)
  python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-27/fotos.py corta    -> v1/leves-h/ daqui: tira a faixa verde do pé das fotos do Wikicomman (800 e 1600)
  python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-27/fotos.py fila     -> rascunho-fila.json (aceita trocas pela reserva: fila motos=r caminhao=r)
Desfazer: apagar esta pasta; se o lote 90 já rodou, também escolhidas/lote-90.json, prontas/lote-90.json, conferencia/lote-90 e os webp novos."""
import gzip, hashlib, json, os, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..'))
sys.path.insert(0, os.path.join(R, 'ferramentas', 'fotos-leves'))
LG = ('pt', 'en', 'es', 'fr'); H = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'; CM = 'https://commons.wikimedia.org/wiki/File:'
DD = 'Pecio SS Thistlegorm, mar Rojo, Egipto, 2022-03-29, DD {}.jpg'; MR = 'Thistlegorm-red-sea-mar-rojo-mer-rouge ({}).jpg'
DELSO = ('Diego Delso', 'CC BY-SA 4.0', 8688, 5792); WIKI = ('Wikicomman', 'CC BY-SA 4.0', 3840, 2178); WOODY = 'Woodym555', 'CC BY-SA 3.0'
f = lambda t, cred, fx, fy, leg, alt, corte=None, local=None: dict(t=t, autor=cred[0], lic=cred[1], w=cred[2], h=cred[3], fx=fx, fy=fy, leg=dict(zip(LG, leg)) if leg else None, alt=dict(zip(LG, alt)), corte=corte, local=local)
# lugar: (principal, reserva). leg = legenda sem o ponto final; nos cartões a página não tem legenda, só o alt.
F = {
 'poroes': (  # cartão "Os porões de carga" (sai a wrack1)
  f(DD.format(35), DELSO, 45, 85, None, ('Motocicletas cobertas de sedimento no escuro do Thistlegorm, com partículas suspensas na água', 'Motorcycles coated in sediment in the darkness of the Thistlegorm, with particles suspended in the water', 'Motocicletas cubiertas de sedimento en la oscuridad del Thistlegorm, con partículas en suspensión en el agua', 'Des motos couvertes de sédiments dans l’obscurité du Thistlegorm, avec des particules en suspension dans l’eau')),
  f(MR.format(7), WIKI, 40, 60, None, ('Restos cobertos de sedimento no interior do Thistlegorm, à luz de uma lanterna', 'Remains coated in sediment inside the Thistlegorm, lit by a torch', 'Restos cubiertos de sedimento en el interior del Thistlegorm, a la luz de una linterna', 'Des restes couverts de sédiments à l’intérieur du Thistlegorm, à la lumière d’une lampe'), 'thistlegorm-mer-rouge-7-recorte-was')),
 'motos': (  # galeria "Motos empilhadas" (sai a wrack3)
  f(DD.format('05'), DELSO, 60, 50, ('Rodas entre os destroços', 'Wheels among the wreckage', 'Ruedas entre los restos', 'Des roues parmi les débris'), ('Duas rodas com pneu e barras de metal cobertas de crosta entre os destroços do Thistlegorm', 'Two wheels with tyres and encrusted metal bars among the wreckage of the Thistlegorm', 'Dos ruedas con neumático y barras de metal cubiertas de incrustaciones entre los restos del Thistlegorm', 'Deux roues avec pneu et des barres de métal couvertes de concrétions parmi les débris du Thistlegorm')),
  f(MR.format(5), WIKI, 53, 50, ('Uma roda no escuro', 'A wheel in the dark', 'Una rueda en la oscuridad', 'Une roue dans l’obscurité'), ('Roda coberta de sedimento, iluminada por uma lanterna no Thistlegorm', 'Wheel coated in sediment, lit by a torch on the Thistlegorm', 'Rueda cubierta de sedimento, iluminada por una linterna en el Thistlegorm', 'Roue couverte de sédiments, éclairée par une lampe sur le Thistlegorm'), 'thistlegorm-mer-rouge-5-recorte-was')),
 'caminhao': (  # galeria "Caminhão entre peixes" (sai a wrack2)
  f(MR.format(6), WIKI, 40, 50, ('A cabine de um caminhão', 'The cab of a truck', 'La cabina de un camión', 'La cabine d’un camion'), ('Cabine de um caminhão sem o vidro da janela, coberta de sedimento e iluminada por uma lanterna, no Thistlegorm', 'Truck cab with its window glass gone, coated in sediment and lit by a torch, on the Thistlegorm', 'Cabina de un camión sin el cristal de la ventana, cubierta de sedimento e iluminada por una linterna, en el Thistlegorm', 'Cabine d’un camion sans la vitre de la fenêtre, couverte de sédiments et éclairée par une lampe, sur le Thistlegorm'), 'thistlegorm-mer-rouge-6-recorte-was'),
  # a (8) é a gal-21, que JÁ ESTÁ em /galerias/thistlegorm: só usar se a (6) for reprovada
  f(MR.format(8), WIKI, 50, 50, ('Um caminhão no escuro', 'A truck in the dark', 'Un camión en la oscuridad', 'Un camion dans l’obscurité'), ('Lateral de um caminhão coberto de crosta no interior escuro do Thistlegorm', 'Side of an encrusted truck in the dark interior of the Thistlegorm', 'Lateral de un camión cubierto de incrustaciones en el interior oscuro del Thistlegorm', 'Le flanc d’un camion couvert de concrétions dans l’intérieur sombre du Thistlegorm'), 'thistlegorm-mer-rouge-8-recorte-was', 'v1/leves/6b10db5ef4decfda1f6672c7_6b10dac85659c265afe806f6_thistlegorm-gal-21-1600.webp')),
 'cardume': (  # galeria "Cardume no mastro" (sai a wrack5)
  f('Aft view Thistlegorm.jpg', WOODY + (2816, 2112), 60, 35, ('Peixes entre as vigas do navio', 'Fish among the ship’s beams', 'Peces entre las vigas del barco', 'Des poissons entre les poutres du navire'), ('Peixes entre vigas cobertas de corais no Thistlegorm, com a água azul-turquesa ao fundo', 'Fish among coral-covered beams on the Thistlegorm, with turquoise water behind', 'Peces entre vigas cubiertas de corales en el Thistlegorm, con el agua turquesa al fondo', 'Des poissons entre des poutres couvertes de coraux sur le Thistlegorm, sur fond d’eau turquoise')),
  f('Thistlegorm stern gun.jpg', WOODY + (2816, 1960), 40, 45, ('Cardume junto ao canhão da popa', 'A shoal by the stern gun', 'Cardumen junto al cañón de popa', 'Banc de poissons près du canon de poupe'), ('Silhueta do canhão da popa do Thistlegorm contra a água azul, com um cardume à esquerda', 'Silhouette of the Thistlegorm’s stern gun against blue water, with a shoal on the left', 'Silueta del cañón de popa del Thistlegorm contra el agua azul, con un cardumen a la izquierda', 'Silhouette du canon de poupe du Thistlegorm sur l’eau bleue, avec un banc de poissons à gauche'))),
 'locomotivas': (  # cartão "As locomotivas" (sai a wrack6). O tênder SAI da galeria do guia e vem para cá, então não se repete.
  f(MR.format(2), WIKI, 65, 50, None, ('O tênder de uma locomotiva no Thistlegorm, em água azul', 'A locomotive tender on the Thistlegorm, in blue water', 'El ténder de una locomotora en el Thistlegorm, en agua azul', 'Le tender d’une locomotive sur le Thistlegorm, dans une eau bleue'), 'thistlegorm-mer-rouge-2-recorte-was', 'v1/leves/6b10db5ef4decfda1f667243_6b10dac766c2f7281909d96b_thistlegorm-gal-08-1600.webp'),
  # não mostra locomotiva, e ainda não se sabe o que é a peça: ler a descrição no resultado da busca antes de usar
  f(MR.format(9), WIKI, 45, 50, None, ('Uma peça grande de topo arredondado no convés do Thistlegorm', 'A large round-topped object on the deck of the Thistlegorm', 'Una pieza grande de parte superior redondeada en la cubierta del Thistlegorm', 'Une grande pièce au sommet arrondi sur le pont du Thistlegorm'), 'thistlegorm-mer-rouge-9-recorte-was')),
 'tender': (  # galeria "O tênder da locomotiva": o lugar vago
  f(DD.format(26), DELSO, 70, 45, ('Mergulhador ao lado do casco', 'A diver beside the hull', 'Un buzo junto al casco', 'Un plongeur le long de la coque'), ('Mergulhador nadando ao lado do casco do Thistlegorm, com partes quebradas do navio em primeiro plano', 'Diver swimming beside the hull of the Thistlegorm, with broken parts of the ship in the foreground', 'Buzo nadando junto al casco del Thistlegorm, con partes rotas del barco en primer plano', 'Plongeur nageant le long de la coque du Thistlegorm, avec des parties brisées du navire au premier plan')),
  f(MR.format(1), WIKI, 45, 50, ('O casco e uma coluna de bolhas', 'The hull and a column of bubbles', 'El casco y una columna de burbujas', 'La coque et une colonne de bulles'), ('Casco do Thistlegorm em água azul, com uma coluna de bolhas subindo à esquerda', 'Hull of the Thistlegorm in blue water, with a column of bubbles rising on the left', 'Casco del Thistlegorm en agua azul, con una columna de burbujas que sube a la izquierda', 'La coque du Thistlegorm dans une eau bleue, avec une colonne de bulles qui monte à gauche'), 'thistlegorm-mer-rouge-1-recorte-was'))}
GAL = {'poroes': 'gal-17', 'motos': 'gal-18', 'caminhao': 'gal-22', 'cardume': 'gal-14', 'locomotivas': 'gal-09', 'tender': 'gal-08'}
CART = {'poroes': (('Porões: ', 'Holds: ', 'Bodegas: ', 'Les cales : '), 'wrack1'), 'locomotivas': (('Locomotivas: ', 'Locomotives: ', 'Locomotoras: ', 'Locomotives : '), 'wrack6')}
RECORTE = dict(zip(LG, (' (recorte da WAS)', ' (cropped by WAS)', ' (recorte de la WAS)', ' (recadrée par la WAS)'))); FOTO = dict(zip(LG, ('Foto: ', 'Photo: ', 'Foto: ', 'Photo&nbsp;: ')))
MIKE = 'Mike Fox (Schröckenfuchs), CC0'
def nome(z):
    from commons import chave
    return z['corte'] or chave(z['t'])
def pedido():
    o = []
    for lugar, par in F.items():
        for i, z in enumerate(par):
            if z['local']: continue  # já existe cópia no repositório
            o.append({'t': z['t'], 'autor': z['autor'], 'lic': z['lic'], 'lic_url': 'https://creativecommons.org/licenses/by-sa/' + z['lic'][-3:], 'w': z['w'], 'h': z['h'], 'n': len(o) + 1, 'foco': [z['fx'] / 100, z['fy'] / 100],
                      'chave': nome(z), 'fx': z['fx'], 'fy': z['fy'], 'alt': z['alt'], 'motivo': f"{lugar}: {'reserva' if i else 'principal'}"})
    json.dump({'ss-thistlegorm': o}, open(A + '/escolhidas/lote-90.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('pedido:', len(o), 'fotos')
def corta():
    """A faixa verde tem ~9 px no pé da cópia de 1600 x 908 (a foto do Commons já vem com ela): fica 1600 x 896."""
    from PIL import Image
    from commons import chave
    for par in F.values():
        for z in par:
            if not z['corte']: continue
            p = os.path.join(R, z['local'] or f"v1/leves-h/{chave(z['t'])}-1600.webp")
            if not os.path.exists(p): print('falta baixar:', z['t']); continue
            im = Image.open(p); icc = im.info.get('icc_profile'); im = im.convert('RGB'); im = im.crop((0, 0, im.width, round(im.height * 896 / 908)))
            r, g, b = im.getpixel((im.width // 2, im.height - 1)); assert not (g > 110 and r < 30 and b < 60), 'sobrou faixa verde: ' + z['t']
            for w in (800, 1600):
                x = im if w >= im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); q = f"{A}/v1/leves-h/{z['corte']}-{w}.webp"
                x.save(q, 'WEBP', quality=82, method=6, **({'icc_profile': icc} if icc else {})); print(os.path.basename(q), x.size, os.path.getsize(q))
def corpos():
    """Corpo mais recente conhecido = cópia de segurança das 0347 + as trocas da fila thistlegorm-abertura-b, que foi gravada em seguida."""
    q = json.load(open(R + '/ferramentas/cms/fila/thistlegorm-abertura-b.json', encoding='utf-8')); o = {}
    for a, i in zip(json.load(gzip.open(R + '/backup-webflow/cms-gravar/thistlegorm-abertura-b-0347.json.gz', 'rt', encoding='utf-8')), q['itens']):
        assert a['id'] == i['id'] and a['cmsLocaleId'] == i['cmsLocaleId']; c = a['fieldData']['corpo']
        for t in i['trocas']: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
        o[i['lingua']] = (i, c)
    return q['colecao'], o
def fila(reservas):
    col, C = corpos(); itens = []; faltam = set(); usa = {k: par[k in reservas] for k, par in F.items()}
    if 'locomotivas' in reservas: del usa['tender']  # sem mudar o tênder de lugar, ele continua na galeria do guia
    for l, (i, c) in C.items():
        q = "'" if "class='ds-card-img'" in c else '"'; trocas = []
        for k, z in usa.items():
            p = c.find('thistlegorm-' + GAL[k]); n = nome(z); cartao = k in CART
            s = c.rfind('<img' if cartao else '<figure class=' + q + 'ds-gal-fig', 0, p); e = c.find('>', c.find('loading=', p)) + 1 if cartao else c.find('</figure>', p) + 9
            antes = c[s:e]; cred = f"{z['autor']}, {z['lic']}" + (RECORTE[l] if z['corte'] else ''); url = CM + z['t'].replace(' ', '_')
            for w in (800, 1600):
                if not any(os.path.exists(f'{b}/v1/leves-h/{n}-{w}.webp') for b in (R, A)): faltam.add(f'{n}-{w}.webp')
            img = f"<img src={q}{H}{n}-{800 if cartao else 1600}.webp{q} srcset={q}{H}{n}-800.webp 800w, {H}{n}-1600.webp 1600w{q} sizes={q}{'(max-width: 767px) 100vw, 400px' if cartao else '(max-width: 767px) 100vw, 1200px'}{q} alt={q}{z['alt'][l]}{q} class={q}{'ds-card-img' if cartao else 'ds-gal-img'}{q} loading={q}lazy{q} decoding={q}async{q} style={q}object-position:{z['fx']}% {z['fy']}%{q}>"
            link = f"<a href={q}{url}{q} class={q}dw-link{q} target={q}_blank{q} rel={q}noopener{q}>"
            trocas.append((antes, img if cartao else f"<figure class={q}ds-gal-fig{q}>{img}<figcaption class={q}dw-cap{q}>{z['leg'][l]}. {FOTO[l]}{cred}, via {link}Wikimedia Commons</a>.</figcaption></figure>"))
            if cartao:
                r, wr = CART[k]; r = r[LG.index(l)]; trocas.append((f"{r}{MIKE}, <a href={q}{CM}Thistlegorm_{wr}.png{q}", f"{r}{cred}, <a href={q}{url}{q}"))
        d = c
        for a, b in trocas: assert c.count(a) == d.count(a) == 1, (l, a[:80]); d = d.replace(a, b)
        assert not any(x in d for x in ('wrack', 'Mike Fox', *[f'thistlegorm-{GAL[k]}' for k in usa])), l
        assert d.count('ds-gal-fig') == c.count('ds-gal-fig') and d.count('ds-card-img') == c.count('ds-card-img')
        itens.append({'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'slug': i['slug'], 'lingua': l, 'antes_sha256': {'corpo': hashlib.sha256(json.dumps(c, ensure_ascii=False, sort_keys=True).encode()).hexdigest()}, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': b} for a, b in trocas]})
        open(f'/tmp/thistlegorm-depois-{l}.html', 'w', encoding='utf-8').write(d)
    av = 'Thistlegorm: fotos reais no lugar das 5 da série wrack (Mike Fox), aprovado em 27/12/2026, 11h32.' + (' RASCUNHO, NÃO GRAVAR: faltam as fotos ' + ', '.join(sorted(faltam)) if faltam else ' Conferir 200 nas fotos do Worker antes de gravar.')
    json.dump({'colecao': col, 'aviso': av, 'itens': itens}, open(A + '/rascunho-fila.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print([len(i['trocas']) for i in itens], 'trocas por língua;', 'faltam:', sorted(faltam) or 'nenhuma')
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else ''
    if m == 'fila':
        res = [x[:-2] for x in sys.argv[2:] if x.endswith('=r')]; assert all(x in F for x in res) and len(res) == len(sys.argv) - 2, 'use nomes de: ' + ' '.join(F); fila(res)
    elif m in ('pedido', 'corta'): globals()[m]()
    else: raise SystemExit(__doc__)
