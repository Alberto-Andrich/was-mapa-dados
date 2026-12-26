"""Decisão 9 (Alberto, 25/12/2026, 23h22): tirar as 2 fotos Huni Kuin do livro Una Isi Kayawa até confirmar o direito. NADA SE APAGA.
Uso, na raiz do repositório: python3 -B ferramentas/respostas-2026-12-25/livro-huni-kuin/monta.py
Gera: hk-fotos-livro.json (fila que tira), hk-fotos-livro-DESFAZER.json (fila que volta), original.json (guardado) e saida/v1/livros/ (mosaico sem as fotos)."""
import gzip, hashlib, json, os
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQ + '/../../..')
LO = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
CRED = {'pt': 'Capa: Dantes.', 'en': 'Cover: Dantes.', 'es': 'Portada: Dantes.', 'fr': 'Couverture\u00a0: Dantes.'}
CAMPOS = ('foto-1', 'foto-2', 'creditos-do-mosaico'); COL = '64deae254b5dc28b318043cb'
def limpo(v): return {k: v.get(k) for k in ('fileId', 'alt')} if isinstance(v, dict) else v  # igual a ferramentas/uma-foto/confere_trava.py
def h(v): return hashlib.sha256(json.dumps(limpo(v) or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
bk = json.load(gzip.open('backup-webflow/cms-gravar/hk-fora-livro-1326.json.gz', 'rt', encoding='utf-8')); tira, volta, orig = [], [], []
for x in bk:
    f = x['fieldData']; l = LO[x['cmsLocaleId']]; assert f['slug'] == 'una-isi-kayawa' and 'hk-t492' in f['foto-1']['url'] and 'hk-t556' in f['foto-2']['url'] and not (f['foto-3'] or f['foto-4'] or f['foto-5'])
    a = {c: f[c] for c in CAMPOS}; assert a['creditos-do-mosaico'].replace(' :', '\u00a0:').startswith(CRED[l]), (l, a['creditos-do-mosaico'])
    novo = {'foto-1': None, 'foto-2': None, 'creditos-do-mosaico': a['creditos-do-mosaico'].split('. ')[0] + '.'}; b = {'id': x['id'], 'cmsLocaleId': x['cmsLocaleId'], 'slug': f['slug'], 'lingua': l}
    tira.append(dict(b, antes_sha256={c: h(a[c]) for c in CAMPOS}, fieldData=novo)); volta.append(dict(b, antes_sha256={c: h(novo[c]) for c in CAMPOS}, fieldData=a)); orig.append(dict(b, fieldData=a)); print(l, novo['creditos-do-mosaico'])
assert len(tira) == 4
grava = lambda n, o: json.dump(o, open(f'{AQ}/{n}', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
AV = 'Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py <fila> <backup>; gravar só com PODE GRAVAR.'
grava('hk-fotos-livro.json', {'colecao': COL, 'aviso': AV, 'itens': tira}); grava('hk-fotos-livro-DESFAZER.json', {'colecao': COL, 'aviso': AV, 'itens': volta})
# mosaico dos cards (Biblioteca, perfis, reportagens)
t = open('v1/livros/wasmos47.json', encoding='utf-8').read(); d = json.loads(t); m = d['M']['una-isi-kayawa']; trecho = '"una-isi-kayawa"'; assert t.count(trecho) == 1
i = t.index(trecho); j = t.index('[', i); velho, fim = json.JSONDecoder().raw_decode(t[j:]); assert velho == m
novo = [m[0], [], [c.split('. ')[0] + '.' for c in m[2]]]; t2 = t[:j] + json.dumps(novo, ensure_ascii=False, separators=(',', ':')) + t[j + fim:]
css = '.was-mos.so img:first-child{grid-column:1/3}'; assert t2.count('.was-mos-cred{') == 1; t2 = t2.replace('.was-mos-cred{', css + '.was-mos-cred{')
S = AQ + '/saida/v1/livros/'; os.makedirs(S, exist_ok=True); open(S + 'wasmos48.json', 'w', encoding='utf-8').write(t2)
d2 = json.loads(t2); d2['S'] = d2['S'].replace(css, ''); d2['M']['una-isi-kayawa'] = m; assert d2 == d and 'hk-t' not in t2
def uma(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
s = open('v1/livros/wasmosaicolivros-1.2.48.js', encoding='utf-8').read()
s = uma(s, 'v1/livros/wasmos47.json', 'v1/livros/wasmos48.json'); s = uma(s, "d.className='was-mos'+(v?' cv':'')", "d.className='was-mos'+(v?' cv':'')+(u.length<2?' so':'')")
s = '/* wasmosaicolivros 1.2.49 (25/12/2026) = 1.2.48 + dados wasmos48: Una Isi Kayawa só com a capa (as 2 fotos Huni Kuin esperam a confirmação do direito); mosaico de uma foto ocupa o quadro inteiro. Desfazer: voltar para 1.2.48. LEIA: ferramentas/respostas-2026-12-25/LEIA.md */\n' + s
open(S + 'wasmosaicolivros-1.2.49.js', 'w', encoding='utf-8').write(s)
grava('original.json', {'cms': orig, 'mosaico_wasmos47': {'una-isi-kayawa': m}}); print('mosaico', novo)
# quem chama o mosaico: versões novas, só com o número trocado
for p, a, b in (('v1/livros/perfil-livros', '1.0.3', '1.0.4'), ('v1/livros/perfil-livros-explorador', '1.0.3', '1.0.4'), ('v1/livros/reportagem-livros', '1.0.2', '1.0.3'), ('v1/biblioteca/bib-complemento', '1.0.2', '1.0.3')):
    n = p.split('/')[-1]; assert not os.path.exists(f'{p}-{b}.js'); s = uma(open(f'{p}-{a}.js', encoding='utf-8').read(), 'v1/livros/wasmosaicolivros-1.2.48.js', 'v1/livros/wasmosaicolivros-1.2.49.js'); os.makedirs(f'{AQ}/saida/{os.path.dirname(p)}', exist_ok=True)
    open(f'{AQ}/saida/{p}-{b}.js', 'w', encoding='utf-8').write(f'/* {n} {b} (25/12/2026) = {a} + mosaico 1.2.49 (Una Isi Kayawa sem as 2 fotos Huni Kuin). Desfazer: voltar para {a}. */\n' + s); print(n, a, '->', b)
