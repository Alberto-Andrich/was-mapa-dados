#!/usr/bin/env python3
"""Gera menu 3.61, wasmosaico 1.0.7 e as 2 filas do CMS. Uso, na raiz do repo: python3 -B ferramentas/filmoteca-e-defeitos-2026-12-26/monta.py. Só escreve nesta pasta."""
import base64, glob, gzip, hashlib, json, os
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, '../..')
le = lambda p: open(os.path.join(R, p), encoding='utf8', newline='').read()
def grava(p, s): open(os.path.join(A, p), 'w', encoding='utf8', newline='').write(s)
def troca(s, a, b): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
s = troca(le('v1/menu/menu-3.60.js'), "if(ev.key==='Escape'){close();dr.hidden=true;", "if(ev.key==='Escape'){close();if(!dr.hidden)ham.click();dr.hidden=true;")
grava('v1/menu/menu-3.61.js', "/* menu-3.61 (26/12/2026): = 3.60 + a tecla Esc, ao fechar a gaveta do celular e do tablet, devolve as 3 linhas ao botão (ficava o X) e o nome \"Abrir menu\". Só isso. Guia: ferramentas/filmoteca-e-defeitos-2026-12-26/LEIA.md. Desfazer: menu-3.60.js. */\n" + s)
s = troca(le('v1/site/wasmosaico-1.0.6.js'), "    function cred(c) { return CR ? c.replace(/Domínio público/g, CR[0])", "    function cred(c) { if (L === 'es') c = c.replace(/\\bvia (?=Wikimedia Commons)/g, 'vía '); return CR ? c.replace(/Domínio público/g, CR[0])")
grava('v1/site/wasmosaico-1.0.7.js', '/* WAS wasmosaico 1.0.7 (26/12/2026) = 1.0.6 + em espanhol, "vía Wikimedia Commons" com acento. Só isso. Desfazer: voltar para wasmosaico-1.0.6.js. Nunca editar: fazer versão nova. */\n' + s)
SL = ['preparativos-kon-tiki', 'en-las-ruinas-de-chan-chan', 'agricultural-explorations-ceylon-sumatra-java']
bk = json.load(gzip.open(sorted(glob.glob(R + '/backup-webflow/cms-gravar/filmes-capas-*.json.gz'))[-1]))
FI = {i['fieldData']['forma-de-exibicao'] for i in bk if not i['fieldData']['link-do-arquivo-de-video']}; assert len(FI) == 1
CP = ('link-do-arquivo-de-video', 'forma-de-exibicao'); LG = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
H = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # a mesma conta de uma-foto/confere_trava.py
VAZIO = {CP[0]: None, CP[1]: min(FI)}; cheio = lambda i: {k: i['fieldData'][k] for k in CP}
def fila(f, slugs, antes): return {'colecao': '6b11bc15e113e6af2fe53f4d', 'itens': [{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'slug': i['fieldData']['slug'], 'lingua': LG[i['cmsLocaleId']], 'antes_sha256': {k: H(v) for k, v in antes(i).items()}, 'fieldData': f(i)} for i in bk if i['fieldData']['slug'] in slugs]}
t = fila(lambda i: VAZIO, SL, cheio); assert len(t['itens']) == 12
grava('fila/filmoteca-sem-player-2026-12-26.json', json.dumps(t, ensure_ascii=False, indent=1))
for s in SL: grava(f'fila/filmoteca-ligar-{s}.json', json.dumps(fila(cheio, [s], lambda i: VAZIO), ensure_ascii=False, indent=1))
for r, _, fs in sorted(os.walk(A + '/v1')):
    for f in sorted(fs): b = open(os.path.join(r, f), 'rb').read(); print(os.path.relpath(os.path.join(r, f), A), len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
