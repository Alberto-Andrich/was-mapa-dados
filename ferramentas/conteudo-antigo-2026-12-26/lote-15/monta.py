"""Lote 15: monta as filas e o MUDANCAS.md. Sem rede; não grava no site.
1ª vez: python3 -B monta.py                          -> usa a cópia inteira de fora do repositório (/tmp/lote15-antes-inteiro.json.gz).
2ª vez: python3 -B monta.py <backup expedições> <backup livros>  -> confere tudo contra o que o gravar.py em teste acabou de guardar.
Duas coleções, duas filas: o gravar.py aceita uma coleção por arquivo. Campo inteiro em "fieldData", com "antes_sha256" (confere_trava.py).
E-MAIL: descricao e descricao-html de o-mundo-ao-lado têm um e-mail, e o repositório é público. Esses campos NÃO vão para a fila:
saem inteiros, com a soma do texto anterior, só em /tmp/lote15-descricoes-com-email.json. O programa para se houver "@" em qualquer arquivo do repo."""
import gzip, hashlib, json, os, re, sys
from trocas import *
A = os.path.dirname(os.path.abspath(__file__)) + '/'; RAIZ = os.path.abspath(A + '../../..') + '/'; F = RAIZ + 'ferramentas/cms/fila/'
EXP, LIV = '64deae254b5dc28b3180438f', '64deae254b5dc28b318043cb'
IDS = {S1: '64deae264b5dc28b318047a1', S2: '64deae264b5dc28b318047ed', MPT: '64deae264b5dc28b318046e5', OML: '64deae264b5dc28b318046c1'}
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
FILAS = {EXP: 'lote-15-2026-12-26.json', LIV: 'lote-15-livros-2026-12-26.json'}; PRIV = '/tmp/lote15-descricoes-com-email.json'
SLUG = {v: k for k, v in IDS.items()}; LING = {v: k for k, v in LOC.items()}; NB = '\u00a0'; EMAIL = r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+'
def h(v):
    if isinstance(v, dict): v = {k: v.get(k) for k in ('fileId', 'alt')}  # igual ao confere_trava.py
    return hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def rx(t): return '[ \u00a0\u202f]'.join(re.escape(p) for p in t.split(' '))
def tipo(l, d):  # espaço fixo, fora das etiquetas
    def f(t):
        t = re.sub(r' (?=°C)', NB, t)
        if l == 'fr': t = re.sub(r' (?=[:;!?»])|(?<=«) |(?<=\d) (?=\d{3}\b)', NB, t)
        return t
    return ''.join(p if p.startswith('<') else f(p) for p in re.split(r'(<[^>]+>)', d))
def descola(v): return re.subn(r'(?<=[a-zà-ú0-9][.!?])(?=[A-ZÀ-Ú¿][a-zà-ú]|[A-ZÀ-Ú] )', ' ', v)  # "esportes.Um veleiro"
def cel(v): return re.sub(EMAIL, '(e-mail)', v).replace('|', '\\|').replace('\n', ' ')
arqs = sys.argv[1:] or ['/tmp/lote15-antes-inteiro.json.gz']; at = {}
for p in arqs:
    for x in json.load(gzip.open(p, 'rt', encoding='utf-8')):
        if x['id'] in SLUG:
            assert not x.get('novo'), x['id']; at[SLUG[x['id']], LING[x['cmsLocaleId']]] = x['fieldData']
assert len(at) == 16, len(at)
itens, priv, md, erros, total = {EXP: [], LIV: []}, [], [], [], 0
for s in IDS:
    novo = {l: dict(at[s, l]) for l in LOC}; md += [f'## {s}', '']; mail = {}
    if s == OML: mail = {l: re.search(EMAIL, at[s, l][DH])[0] for l in LOC}
    if s == S2:  # primeiro parágrafo repetido
        for l in LOC:
            v = novo[l][R]; ps = re.findall(r'<p id="">.*?</p>', v)[:2]; assert ps[0] == ps[1] and ps[0].startswith('<p id="">' + DUP[l][0]), l
            novo[l][R] = v.replace(ps[0], '', 1); total += 1
        md += ['**0. O primeiro parágrafo estava repetido, igual, nas 4 línguas:** sai uma das cópias.', '']
    for n, (motivo, ls) in enumerate(T[s], 1):
        md += [f'**{n}. {motivo}**', '', '| | Campo | Antes | Depois |', '|---|---|---|---|']
        for l, lista in ls.items():
            for campos, velho, d in lista:
                total += 1
                for c in campos.split('|'):
                    v = novo[l].get(c)
                    if velho is TUDO:
                        if d == '%DO-HTML%':
                            ps = re.split(r'(?<=[a-zà-ú0-9][.!?])(?=[A-ZÀ-Ú][a-zà-ú])', at[s, l][DH]); x = ''.join(f'<p>{p.strip()}</p>' for p in ps)
                            x = re.sub(r'(?<!<em>)(O Mundo ao Lado|Mundo por Terra – Uma fascinante volta ao mundo de carro)', r'<em>\1</em>', x).replace('Amazon et Livraria Cultura, ', 'Amazon, ')
                        elif isinstance(d, list): x = ''.join(f'<p>{p}</p>' for p in d) if c == D else re.sub('</?em>', '', ' '.join(d))
                        else: x = d
                        if isinstance(x, str) and c in DD: x = tipo(l, x)
                        if mail and c == D: x = re.sub(EMAIL + r'|\(e-mail\)', f'<a href="mailto:{mail[l]}" data-rt-link-type="external">{mail[l]}</a>', x)
                        if mail and c == DH: x = x.replace('(e-mail)', mail[l])
                        if isinstance(v, dict): x = {**v, 'alt': x}
                        novo[l][c] = x
                        am, dm = [(q.get('alt') or 'sem texto') if isinstance(q, dict) else (q or 'vazio') for q in (v, x)]
                        md.append(f'| {l} | {c} | {cel(am)} | {cel(dm)} |'); continue
                    k = len(re.findall(rx(velho), v or ''))
                    if k != 1: erros.append((s, l, c, k, velho[:80])); continue
                    dd = tipo(l, d); novo[l][c] = re.sub(rx(velho), lambda m: dd, v)
                if velho is not TUDO: md.append(f"| {l} | {campos.replace('|', ' e ')} | {cel(velho)} | {cel(d)} |")
        md.append('')
    for l in LOC:  # frases coladas nos resumos em texto corrido
        for c in (H, DH):
            if novo[l].get(c):
                novo[l][c], k = descola(novo[l][c])
                if k: md += [f'- **{l}, `{c}`:** entrou o espaço que faltava depois do ponto em {k} lugar(es).']; total += 1
    md.append('')
    for l in LOC:
        it = {'id': IDS[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}}; pv = json.loads(json.dumps(it))
        for c, v in novo[l].items():
            if v == at[s, l].get(c): continue
            x = pv if s == OML and c in (D, DH) else it
            x['fieldData'][c] = v; x['antes_sha256'][c] = h(at[s, l].get(c))
            if isinstance(v, str) and '<' in v and v.count('<p') != v.count('</p>'): erros.append((s, l, c, 'parágrafo aberto'))
            if isinstance(v, str) and '—' in v: erros.append((s, l, c, 'travessão longo'))
        if it['fieldData']: itens[EXP if s in (S1, S2) else LIV].append(it)
        if pv['fieldData']: priv.append(pv)
if erros: print('NADA FOI ESCRITO:'); [print('  ', *e) for e in erros]; sys.exit(1)
saida = {}
for col, nome in FILAS.items():
    aviso = 'Lote 15. SÓ COM SEGUNDA LEITURA. gravar.py em teste nas duas filas; python3 -B monta.py <backup expedições> <backup livros>; ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.'
    saida[F + nome] = json.dumps({'colecao': col, 'aviso': aviso, 'itens': itens[col]}, ensure_ascii=False, indent=1)
cab = ['# Lote 15, O Salto e dois livros: antes e depois (26/12/2026)', 'Gerado por `monta.py`. **Nada foi gravado. Falta a segunda leitura.** Dúvidas e fontes em `PERGUNTAS.md`.',
 'Cópia usada: texto do CMS de 26/12. O que não aparece aqui foi lido nas 4 línguas e ficou igual.',
 '**`descricao` e `descricao-html` de `o-mundo-ao-lado` não estão na fila**, porque têm um e-mail; aqui ele aparece como "(e-mail)". O texto completo, pronto, sai em `' + PRIV + '`, fora do repositório.', '']
saida[A + 'MUDANCAS.md'] = '\n'.join(cab + md) + '\n'
for p, t in saida.items(): assert not re.search(EMAIL, t), ('e-mail em', p)
for p, t in saida.items(): open(p, 'w', encoding='utf-8').write(t)
json.dump({'colecao': LIV, 'itens': priv}, open(PRIV, 'w'), ensure_ascii=False, indent=1); os.chmod(PRIV, 0o600)
print('trocas', total, '| expedições', len(itens[EXP]), '| livros', len(itens[LIV]), '| fora da fila, com e-mail', len(priv))
