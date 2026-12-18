"""python3 ferramentas/expedicoes/build_exped.py <dados> : grava v1/expedicoes/mapas/<slug>-mapa-<lang>.svg e backup-webflow/expedicoes-2026-12-18/<slug>-<lang>.json.
Foto principal: depois do primeiro rascunho, salvar backup-webflow/expedicoes-2026-12-18/<slug>-foto.json {fileId,url} e rodar de novo."""
import sys, os, json, importlib, copy
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..', 'exploradores'))
import mapa, gerar_exped as G
R = os.path.join(D, '..', '..')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
P = importlib.import_module('dados.' + sys.argv[1]).P
OUT = os.path.join(R, 'backup-webflow/expedicoes-2026-12-18'); os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(R, 'v1/expedicoes/mapas'), exist_ok=True)
fj = os.path.join(OUT, P['slug'] + '-foto.json')
hosted = json.load(open(fj)) if os.path.exists(fj) else None
for lang in ('pt', 'en', 'es', 'fr'):
    sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = sp['pts'][lang]; sp['titulo'] = G.t(P['mapa']['alt'], lang)
    open(os.path.join(R, f"v1/expedicoes/mapas/{P['slug']}-mapa-{lang}.svg"), 'w').write(mapa.svg(sp))
    img_main = hosted['url'] if hosted else W + 'leves-h/' + P['imgs']['main'] + '-1600.webp'
    img_sec = W + 'leves-h/' + P['imgs']['sec'] + '-1600.webp'
    map_url = W + f"expedicoes/mapas/{P['slug']}-mapa-{lang}.svg"
    alt = G.t(P['foto']['alt'], lang)
    foto = {'fileId': hosted['fileId'], 'url': hosted['url'], 'alt': alt} if hosted else {'url': W + 'leves-h/' + P['imgs']['main'] + '-1600.webp', 'alt': alt}
    fd = G.field_data(P, lang, img_main, img_sec, map_url, foto)
    json.dump(fd, open(os.path.join(OUT, f"{P['slug']}-{lang}.json"), 'w'), ensure_ascii=False, indent=1)
    print(lang, len(fd['corpo']), 'chars corpo')
