"""Lote 10, Histórico C: monta a fila e o MUDANCAS.md. Sem rede; não grava no site.
1ª vez: python3 -B monta.py            -> "antes" = cópias do repositório. A fila sai TRAVADA de propósito.
2ª vez: python3 -B monta.py <backup>   -> <backup> = o que o gravar.py em teste guardou. Fila final, com a soma do texto do CMS.
         com --ler, mostra também na tela os textos em inglês e espanhol, que ninguém leu neste lote.
Por que não há "trocas" na fila: o gravar.py só faz trocas no campo "corpo", que esta coleção não tem; com "trocas" ele para com erro
antes de o robô guardar o backup. Como no lote do Histórico A, vai o campo inteiro em "fieldData", com "antes_sha256"."""
import gzip, hashlib, html, json, os, re, sys, urllib.parse
from trocas import *
A = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(A + '../../..') + '/'; B = R + 'backup-webflow/'
COL = '64deae254b5dc28b31804211'; FILA = R + 'ferramentas/cms/fila/historico-c-2026-12-26.json'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
SLUG = {v: k for k, v in IDS.items()}; LING = {v: k for k, v in LOC.items()}; NB = '\u00a0'
abre = lambda p: json.load(gzip.open(p, 'rt', encoding='utf-8'))
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
ESP = r'(?:\s|&nbsp;|&#160;|\u200d|\u200b)+'
ASP = {"'": r"(?:'|’|&#39;|&#x27;)", '’': r"(?:'|’|&#39;|&#x27;)", '"': r'(?:"|“|”|&quot;)'}
def rx(t): return ''.join(ESP if p.isspace() else ''.join(ASP.get(c, re.escape(c)) for c in p) for p in re.split(r'(\s+)', t) if p)
def tipo(l, d):  # espaço fixo
    d = re.sub(r' (?=°C)', NB, d)
    return re.sub(r' (?=[:;!?»])|(?<=«) ', NB, d) if l == 'fr' else d
def descola(v):  # "ambiente.O campeonato" -> "ambiente. O campeonato" (resumo da lista, só em português)
    v, a = re.subn(r'((?<=[a-zà-ú0-9)])[.!?]["”]?|(?<=WAS)\.)\u200d?(?=[A-ZÀ-Ú][a-zà-ú]|[A-ZÀ-Ú] )', r'\1 ', v)
    return v, a
UMB = r'<a [^>]*href="https://t\.umblr\.com/redirect\?z=([^&"]+)[^"]*"[^>]*>(.*?)</a>'
def troca_link(m):  # destino direto, ou só o texto quando a loja não foi confirmada (LINKS em trocas.py)
    d = urllib.parse.unquote(m[1]); return f'<a id="" href="{d}">{m[2]}</a>' if LINKS[d] else m[2]
def sem_umblr(v): return re.sub(UMB, troca_link, v)
tags = lambda v: re.findall(r'<[^>]+>', v)
simples = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()

cru = [a for a in sys.argv[1:] if not a.startswith('--')]; at = {}; exato = set()
if cru:
    for x in abre(cru[0]):
        k = SLUG[x['id']], LING[x['cmsLocaleId']]
        assert not x.get('novo') and not x.get('isDraft'), (k, 'língua faltando ou rascunho')
        at[k] = x['fieldData']; exato.add(k)
else:
    for x in abre(B + 'cms-gravar/historico-resumo-fr-1-1703.json.gz'):
        if x['id'] in SLUG:
            s = SLUG[x['id']]; at[s, 'fr'] = dict(x['fieldData']); exato.add((s, 'fr'))
            at[s, 'pt'] = {H: x['fieldData'][H]}  # em 25/12 o resumo francês ainda era cópia do português
    for x in json.load(open(R + 'ferramentas/cms/fila/historico-resumo-fr-1.json'))['itens']:
        if x['id'] in SLUG: at[SLUG[x['id']], 'fr'].update(x['fieldData'])
    busca = {i['p'].split('/')[-1]: i['l'] for i in json.load(open(R + 'v1/busca/indice.json'))['itens'] if i['p'].startswith('/historico-de-atividades/')}
    for s in IDS:  # português: página antiga de 22/12, já com o nome do presidente trocado
        p = gzip.open(f'{B}oficial-antigo-2026-12-22/historico-de-atividades_{s}.gz', 'rt', encoding='utf-8').read()
        at[s, 'pt'].update({P: html.unescape(re.search(r'(?s)<div[^>]*class="[^"]*w-richtext[^"]*"[^>]*>(.*?</p>)\s*</div>', p)[1]).replace('Al Andrich', 'Alberto Andrich'), S: busca[s]['pt'][1], N: busca[s]['pt'][2]})
    for x in abre(B + 'creditos-was-2026-12-24-2345/' + COL + '.json.gz'):
        if x['id'] == IDS[PAR] and LING[x['loc']] != 'fr': at.setdefault((PAR, LING[x['loc']]), {})[x['campo']] = x['valor']
    for x in abre(B + 'cms-gravar/seo-descricoes-historico-2026-12-26-1032.json.gz'):
        if x['id'] == IDS[PAD]: k = PAD, LING[x['cmsLocaleId']]; at[k] = x['fieldData']; exato.add(k)

TIT = {MET: 'Exposição no metrô (2016)', CAC: 'Luzes do Norte (2017)', CRE: 'Sport Expo Show (2016)', PAR: 'Aquele Abraço (2019)', BOU: 'Boulder na Índia (2016)', LIV: 'Lives (2020)', PAD: 'PADI Dive Festival (2016)', ROR: 'Monte Roraima (2018)'}
itens, md, erros, total, falta = [], [], [], 0, []
for s in IDS:
    novo = {k[1]: dict(v) for k, v in at.items() if k[0] == s}; md += [f'## {TIT[s]}', f'`{s}`', '']
    for n, (motivo, ls) in enumerate(T[s], 1):
        md += [f'**{n}. {motivo}**', '', '| | Campo | Antes | Depois |', '|---|---|---|---|']
        for l, lista in ls.items():
            for campos, a, d in lista:
                total += 1; d = tipo(l, d); assert not re.search('[—–]', d), d
                for c in campos.split('|'):
                    v = novo.get(l, {}).get(c); k = len(re.findall(rx(a), v or ''))
                    if k == 0 and v and re.search(rx(d), v): print('já estava certo', s[:30], l, c, '|', d[:60]); continue
                    if k != 1: erros.append((s[:30], l, c, k, a)); continue
                    novo[l][c] = re.sub(rx(a), lambda m: d, v)
                md.append(f"| {l} | {campos.replace('|', ' e ')} | {a} | {d} |")
        md.append('')
    if novo['pt'].get(H):
        novo['pt'][H], k = descola(novo['pt'][H])
        if k: total += 1; md += [f'**Frases coladas** no resumo da lista, em português: entrou o espaço depois do ponto em {k} lugar(es).', '']
    if s == ROR and cru:
        md += ['**Links que passavam pelo redirecionador do Tumblr (`t.umblr.com`), com código de rastreio: 12 em cada língua**', '', '| Destino | Fica |', '|---|---|']
        md += [f"| {d} | {'link direto' if ok else 'só o texto, sem link (não confirmado)'} |" for d, ok in LINKS.items()] + ['']
        for l in LOC:
            v, k = re.subn(UMB, troca_link, novo[l][P]); total += k; novo[l][P] = v
            if k != 12 or 'umblr' in v: erros.append((s[:30], l, P, k, 'links do Tumblr'))
    for l in LOC:
        f = novo.get(l)
        it = {'id': IDS[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}}
        if (s, l) in exato:
            for c in (N, S, P, H):
                a, b = at[s, l].get(c), f.get(c)
                if isinstance(a, str) and a != b:
                    if tags(sem_umblr(a)) != tags(b): erros.append((s[:30], l, c, 'etiqueta mudou'))
                    it['fieldData'][c] = b; it['antes_sha256'][c] = h(a or None)
            if it['fieldData']: itens.append(it)
        elif cru: falta.append((s, l)); assert not any(l in ls for _, ls in T[s]), (s, l)  # o teste não leu e não há troca
        else:  # sem a cópia exata do CMS: entra só para ser lido, com uma soma que nunca bate
            it['antes_sha256'] = {P: 'FALTA-LER-O-CMS'}; itens.append(it)
            if not f or P not in f: falta.append((s, l))
if erros: print('NADA FOI ESCRITO:'); [print('  ', *e) for e in erros]; sys.exit(1)
aviso = 'Lote 10, Histórico C. SÓ COM SEGUNDA LEITURA. gravar.py em teste; python3 -B monta.py <backup do teste>; ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.'
if not cru: aviso = 'TRAVADA DE PROPÓSITO: serve só para o teste, que lê 31 textos. ' + aviso
json.dump({'colecao': COL, 'aviso': aviso, 'itens': itens}, open(FILA, 'w'), ensure_ascii=False, indent=1)
cab = ['# Lote 10, Histórico C: antes e depois (26/12/2026)', 'Gerado por `monta.py`. **Nada foi gravado.** ' + ('Segunda leitura feita: ver `SEGUNDA-LEITURA.md`.' if cru else 'Falta a segunda leitura.'),
 'Cópia usada: ' + ('texto do CMS (`' + os.path.basename(cru[0]) + '`).' if cru else 'repositório. Português: página de 22/12 e resumo de 25/12. Francês: CMS de 25/12. PADI: CMS de 26/12, 4 línguas.'),
 'Campos: `texto-principal` é a página, `texto-html` é o resumo da lista, `name` o título, `subtitulo` a linha de apoio.', '']
if falta and not cru: cab += ['**Inglês e espanhol sem cópia no repositório (não revistos):** ' + '; '.join(TIT[s] for s in IDS if (s, 'en') in falta) + '.', '']
cab += [FONTES.strip(), '']
open(A + 'MUDANCAS.md', 'w').write('\n'.join(cab + md) + '\n')
print('mudanças', total, '| itens-língua na fila', len(itens), '| com texto pronto', sum(bool(i['fieldData']) for i in itens), '| sem cópia', len(falta))
if '--ler' in sys.argv:
    for s in IDS:
        for l in ('en', 'es'):
            if (s, l) in at: print(f'\n## {s} · {l}'); [print(f'{c}: {simples(at[s, l][c])}') for c in (N, S, P, H) if at[s, l].get(c)]
