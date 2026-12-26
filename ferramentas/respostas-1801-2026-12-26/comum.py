"""Texto de hoje de cada item = último backup de 26/12 + a fila já gravada, e depois as filas pendentes que vão antes destas.
Uso: from comum import *; ATUAL[slug, colecao, lingua] = (id, fieldData)"""
import copy, gzip, glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) + '/'
sys.path.insert(0, R + 'ferramentas/cms')
import reservada
LING = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
LOC = {v: k for k, v in LING.items()}; LS = ['pt', 'en', 'es', 'fr']; N = '\u00a0'
AV, GAL, LIV, HIS, EXP = '64deae254b5dc28b3180428d', '64deae254b5dc28b318043cd', '64deae254b5dc28b318043cb', '64deae254b5dc28b31804211', '6b0837c0a87db1ef502abe95'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # igual ao confere_trava.py
# só leitura (nada gravado) ou já gravadas, na ordem do relógio (UTC)
GRAVADAS = [('galerias-leitura', '1216', 0), ('galerias-revisao', '1222', 1), ('perfis-anos', '1129', 1), ('historico-a-leitura', '1227', 0), ('historico-a-revisao', '1243', 1),
            ('aventureiros-a', '1722', 1), ('historico-c', '1825', 1), ('aventureiros-b', '1822', 1), ('aventureiros-d', '1902', 1), ('aventureiros-e', '1921', 1),
            ('lote-15-livros', '2010', 1), ('lote-15-descricoes', '2011', 1), ('aventureiros-c', '2056', 1)]
fila = lambda n: json.load(open(f'{R}ferramentas/cms/fila/{n}.json'))

def aplica_item(fd, it):
    fd = dict(fd); c = fd.get('corpo')
    for t in it.get('trocas') or []:
        assert c.count(t['antes']) == 1, (it['slug'], it['lingua'], t['antes'][:50]); c = c.replace(t['antes'], t['depois'])
    if it.get('trocas'): fd['corpo'] = c
    fd.update(it.get('fieldData') or {}); return fd

ATUAL = {}; ONDE = {}
for nome, hora, gravada in GRAVADAS:
    q = f'{nome}-2026-12-26'; d = fila(q); its = {(i['id'], i['cmsLocaleId']): i for i in d['itens']} if gravada else {}
    for x in json.load(gzip.open(f'{R}backup-webflow/cms-gravar/{q}-{hora}.json.gz', 'rt', encoding='utf-8')):
        k = (x['id'], x['cmsLocaleId']); fd = x['fieldData']
        if k in its: fd = aplica_item(fd, its[k])
        ch = (fd['slug'], d['colecao'], LING[k[1]]); ATUAL[ch] = (x['id'], fd); ONDE[ch] = f'{q}-{hora}'
HOJE = {k: (i, dict(fd)) for k, (i, fd) in ATUAL.items()}  # como está no CMS agora, sem as pendentes

def pendente(nome):
    d = fila(nome); its = copy.deepcopy(d['itens']); chs = [(i['slug'], d['colecao'], LING[i['cmsLocaleId']]) for i in its]
    ruins = reservada.aplica(its, [{'fieldData': ATUAL[c][1]} for c in chs]); assert not ruins, ruins
    for it, c in zip(its, chs): ATUAL[c] = (ATUAL[c][0], aplica_item(ATUAL[c][1], it))
PENDENTES = ['nomes-de-filhos-2026-12-26', 'respostas-1754-reservada', 'respostas-1754-aventureiros']
for p in PENDENTES: pendente(p)

marcas = lambda v: re.findall('<[^>]*>', v)
def troca(v, pares, onde):
    """pares [(antes, depois)]: cada antes uma vez só; aspas retas e etiquetas não mudam."""
    n = v
    for a, d in pares:
        assert n.count(a) == 1 and v.count(a) == 1, (onde, n.count(a), a[:70]); assert a != d and not re.search('[—–]', d), (onde, d)
        n = n.replace(a, d)
    assert marcas(v) == marcas(n), onde
    for t in re.findall(r"ld\+json'>(.*?)</script>", n, flags=re.S) + re.findall(r"data-mm='([^']*)'", n): json.loads(t)
    return n

class Fila:
    def __init__(s, nome, col, aviso): s.nome, s.col, s.aviso, s.itens = nome, col, aviso, []
    def corpo(s, slug, l, pares, campos={}):
        i, fd = ATUAL[slug, s.col, l]; troca(fd['corpo'], pares, (slug, l))
        for c, v in campos.items(): assert fd.get(c) != v and fd.get(c)
        s.itens.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {'corpo': h(fd['corpo']), **{c: h(fd[c]) for c in campos}}, 'fieldData': dict(campos), 'trocas': [{'antes': a, 'depois': d} for a, d in pares]})
    def campos(s, slug, l, novos):  # o gravar.py só faz trocas em "corpo": nas outras coleções vai o campo inteiro
        i, fd = ATUAL[slug, s.col, l]
        for c, v in novos.items(): assert fd.get(c) and fd[c] != v and 'fora da copia' not in fd[c] and '@' not in v and 'EMAIL' not in v, (slug, l, c)
        s.itens.append({'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {c: h(fd[c]) for c in novos}, 'fieldData': novos})
    def salva(s):
        assert len({(i['id'], i['cmsLocaleId']) for i in s.itens}) == len(s.itens)
        s.itens.sort(key=lambda i: (i['slug'], LS.index(i['lingua'])))
        json.dump({'colecao': s.col, 'aviso': s.aviso + ' gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': s.itens}, open(f'{R}ferramentas/cms/fila/{s.nome}.json', 'w'), ensure_ascii=False, indent=1)
        print(s.nome, len(s.itens), 'itens', sum(len(i.get('trocas') or []) for i in s.itens), 'trocas')
