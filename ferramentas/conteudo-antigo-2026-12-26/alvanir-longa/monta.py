"""Monta a cópia do antes, a fila e o TEXTOS.md da ficha longa de Alvanir. Uso: python3 -B monta.py [arquivo-da-leitura-do-CMS]
Sem argumento, usa antes.json (cópia já guardada)."""
import hashlib, html, json, os, re, sys
from textos import TX
R = '/home/claude/was-mapa-dados/'; A = os.path.dirname(os.path.abspath(__file__)) + '/'
ID, SLUG, COL = '64deae264b5dc28b31804737', 'alvanir-jornada-oliveira', '64deae254b5dc28b318042a4'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
C = ('apresentacao-rtf', 'apresentacao')
h = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
if len(sys.argv) > 1:
    for b in json.load(open(sys.argv[1])):
        t = b.get('text', '')
        if t.startswith('{"label":"ficha"'): its = json.JSONDecoder().raw_decode(t)[0]['result']['items']
    json.dump(its, open(A + 'antes.json', 'w'), ensure_ascii=False, indent=1)
its = {i['cmsLocaleId']: i for i in json.load(open(A + 'antes.json'))}
assert set(its) == set(LOC.values()) and all(i['id'] == ID and i['fieldData']['slug'] == SLUG for i in its.values())
forma = [t for t, _ in TX['pt']]; fila = []
md = ['# Ficha longa de Alvanir "Jornada" Oliveira: textos para a segunda leitura (26/12/2026)', 'Gerado por `monta.py` a partir de `textos.py`. Nada foi gravado. O texto antigo está em `antes.json`.', '']
for l in LOC:
    b = TX[l]; assert [t for t, _ in b] == forma, l
    assert not any(re.search('[—–~<>&]', s) for _, s in b), l
    rtf = ''.join(f'<h3>{s}</h3>' if t == 'h' else f'<p>{s}</p>' for t, s in b); txt = '\n\n'.join(s for _, s in b)
    assert html.unescape(re.sub('<[^>]+>', '', rtf)) == txt.replace('\n\n', '')
    novo = dict(zip(C, (rtf, txt))); f = its[LOC[l]]['fieldData']; assert all(f[c] and f[c] != novo[c] for c in C)
    fila.append({'id': ID, 'cmsLocaleId': LOC[l], 'slug': SLUG, 'lingua': l, 'antes_sha256': {c: h(f[c]) for c in C}, 'fieldData': novo})
    md += [f'## {l}', ''] + [x for t, s in b for x in (('### ' if t == 'h' else '') + s, '')]; print(l, len(rtf), len(txt))
json.dump({'colecao': COL, 'aviso': 'Ficha longa de Alvanir. SÓ COM SEGUNDA LEITURA. gravar.py em teste, depois ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.', 'itens': fila}, open(R + 'ferramentas/cms/fila/alvanir-longa-2026-12-26.json', 'w'), ensure_ascii=False, indent=1)
open(A + 'TEXTOS.md', 'w').write('\n'.join(md))
print('antes igual nas 4 línguas:', all(len({its[x]['fieldData'][c] for x in its}) == 1 for c in C))
