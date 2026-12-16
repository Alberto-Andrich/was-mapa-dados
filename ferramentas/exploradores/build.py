"""python3 build.py <perfil> : grava v1/exploradores/mapas/<slug>-mapa-<lang>.svg e backup-webflow/exploradores-2026-12-13/<slug>-<lang>.json (fieldData)."""
import sys, os, json, importlib, copy
sys.path.insert(0, os.path.dirname(__file__))
import mapa, gerar
R = os.path.join(os.path.dirname(__file__), '..', '..')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
nome = sys.argv[1]
P = importlib.import_module('perfis.' + nome).P
os.makedirs(os.path.join(R, 'v1/exploradores/mapas'), exist_ok=True)
os.makedirs(os.path.join(R, 'backup-webflow/exploradores-2026-12-13'), exist_ok=True)
hosted = json.load(open(os.path.join(R, 'backup-webflow/exploradores-2026-12-13', P['slug'] + '-foto.json'))) if os.path.exists(os.path.join(R, 'backup-webflow/exploradores-2026-12-13', P['slug'] + '-foto.json')) else None
for lang in ('pt', 'en', 'es', 'fr'):
    sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = sp['pts'][lang]; sp['titulo'] = gerar.t(P['mapa']['alt'], lang)
    open(os.path.join(R, f"v1/exploradores/mapas/{P['slug']}-mapa-{lang}.svg"), 'w').write(mapa.svg(sp))
    img_main = hosted['url'] if hosted else W + 'leves-h/' + P['imgs']['main'] + '-1600.webp'
    img_sec = W + 'leves-h/' + P['imgs']['sec'] + '-1600.webp'
    map_url = W + f"exploradores/mapas/{P['slug']}-mapa-{lang}.svg"
    foto = {'url': W + 'leves-h/' + P['imgs']['main'] + '-1600.webp', 'alt': gerar.t(P['foto']['alt'], lang)} if not hosted else {'fileId': hosted['fileId'], 'url': hosted['url'], 'alt': gerar.t(P['foto']['alt'], lang)}
    fd = gerar.field_data(P, lang, img_main, img_sec, map_url, foto)
    if P.get('genero') == 'f':  # 16/12: perfis de mulheres
        for a_, b_ in [('é um grande explorador', 'é uma grande exploradora'), ('is a great explorer', 'is a great explorer'), ('es un gran explorador', 'es una gran exploradora'), ('est un grand explorateur', 'est une grande exploratrice')]:
            fd['corpo'] = fd['corpo'].replace(a_, b_)
    if lang == 'fr' and P['nome_curto']['fr'][0] in 'AEIOUÉÈÊH':  # 16/12: elisão em francês (de Euclides -> d’Euclides)
        import re; fd['corpo'] = re.sub(r'\bde ' + re.escape(P['nome_curto']['fr']), 'd’' + P['nome_curto']['fr'], fd['corpo'])  # \b: não mexer em 'Gertrude Ederle'
    json.dump(fd, open(os.path.join(R, f"backup-webflow/exploradores-2026-12-13/{P['slug']}-{lang}.json"), 'w'), ensure_ascii=False, indent=1)
    print(lang, len(fd['corpo']), 'chars corpo')
