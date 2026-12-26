"""Filas do CMS com as descrições aprovadas na segunda leitura (25/12/2026). Uso, na raiz: python3 ferramentas/seo-2026-12-26/descricoes/monta_fila.py
Lê descricoes.json, tira as retidas e escreve uma fila por coleção em ferramentas/cms/fila/. Não grava no CMS.
antes_sha256 é a soma que ferramentas/uma-foto/confere_trava.py compara: o gravar.py sozinho NÃO confere o valor de antes nestes campos."""
import gzip, hashlib, json
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
B = 'backup-webflow/cms-gravar/'
def h(v): return hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
D = json.load(open('ferramentas/seo-2026-12-26/descricoes/descricoes.json')); I = {x['p']: x for x in json.load(open('v1/busca/indice.json'))['itens']}
lido, ids = {}, {}
for f in ['uma-foto-7-1350', 'historias-liberadas-2026-12-25-2257', 'historico-fr-2026-12-25-0413', 'historico-resumo-fr-1-1703']:
    for x in json.load(gzip.open(B + f + '.json.gz', 'rt')): lido[x['id'], x['cmsLocaleId']] = x['fieldData']; ids[x['fieldData']['slug']] = x['id']
AV = ('LER O CMS ANTES. Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py com esta fila e o backup que o teste guardou; gravar só com PODE GRAVAR. '
      'Isto muda a descrição que o Google lê; ver uma página antes de gravar todas. ')
FILAS = {'/historias/': ('64deae254b5dc28b318043ce', 'leading-de-destaque-do-texto', 'seo-descricoes-historias-2026-12-26', AV + 'antes_esperado lido nos backups de 25/12, nas 4 línguas.'),
         '/historico-de-atividades/': ('64deae254b5dc28b31804211', 'subtitulo', 'seo-descricoes-historico-2026-12-26', AV + 'antes_esperado em francês lido nos backups de 25/12; em pt, en e es deduzido do índice da busca de 25/12 (página sem descrição = campo vazio).')}
for pre, (col, campo, nome, aviso) in FILAS.items():
    its = []
    for p, d in D.items():
        if not p.startswith(pre) or d['situacao'] != 'no ar': continue
        s = p[len(pre):]; assert d['campo'] == campo and s in ids and p in I
        for l, loc in LOC.items():
            r = lido.get((ids[s], loc)); fd = 'historias/' in pre or l == 'fr'; assert bool(r) == fd, (s, l)
            v = r.get(campo) if r else ('Pedra Bela Vista' if I[p]['l'][l][1] == 'Pedra Bela Vista' else None)
            if r is None and v is None: assert I[p]['l'][l][1].endswith(('…', '.')), (p, l)
            assert (v or None) in (None, 'Pedra Bela Vista') and 120 <= len(d[l]) <= 155
            its.append({'id': ids[s], 'cmsLocaleId': loc, 'slug': s, 'lingua': l, 'antes_esperado': {campo: v or None}, 'antes_sha256': {campo: h(v)}, 'fieldData': {campo: d[l]}})
    t = json.dumps({'colecao': col, 'aviso': aviso, 'itens': its}, ensure_ascii=False, indent=1)
    assert not any(x in t for x in ('caiaque-vs-lava', 'escoltado-no-iemen', 'um-amigo-na-fronteira', '—'))
    open(f'ferramentas/cms/fila/{nome}.json', 'w').write(t); print(nome, len(its), 'itens,', len(its) // 4, 'páginas; com valor antes:', sum(1 for i in its if i['antes_esperado'][campo]))
