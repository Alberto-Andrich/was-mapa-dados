"""Lote 9, Histórico B: monta a fila e o MUDANCAS.md. Sem rede; não grava no site.
1ª vez: python3 -B monta.py            -> "antes" = cópias do repositório. A fila sai TRAVADA de propósito (24 textos sem cópia exata).
2ª vez: python3 -B monta.py <backup>   -> <backup> = o que o gravar.py em teste guardou. Fila final, com a soma do texto do CMS.
         com --ler, mostra na tela os textos em inglês e espanhol dos 8 itens que ninguém leu neste lote.
Campo inteiro em "fieldData", com "antes_sha256": o gravar.py só faz "trocas" no campo "corpo", que esta coleção não tem."""
import gzip, hashlib, html, json, os, re, sys
from trocas import *
A = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(A + '../../..') + '/'; B = R + 'backup-webflow/'; F = R + 'ferramentas/cms/fila/'
COL = '64deae254b5dc28b31804211'; FILA = F + 'historico-b-2026-12-26.json'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
SLUG = {v: k for k, v in IDS.items()}; LING = {v: k for k, v in LOC.items()}; NB = '\u00a0'
abre = lambda p: json.load(gzip.open(p, 'rt', encoding='utf-8'))
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
ESP = r'(?:\s|&nbsp;|&#160;|\u200d|\u200b)+'
ASP = {"'": r"(?:'|’|&#39;|&#x27;)", '’': r"(?:'|’|&#39;|&#x27;)", '"': r'(?:"|“|”|&quot;)'}
def rx(t): return ''.join(ESP if p.isspace() else ''.join(ASP.get(c, re.escape(c)) for c in p) for p in re.split(r'(\s+)', t) if p)
def tipo(l, d): return re.sub(r' (?=[:;!?»])|(?<=«) ', NB, d) if l == 'fr' else d  # espaço fixo
def descola(v):  # resumo da lista, só em português: "Expo.O evento" -> "Expo. O evento"; "exploração:- Danilo" -> "exploração: - Danilo"
    v, c = re.subn(r'([.!?])"(?=[A-ZÀ-Ú])', lambda m: m[1] + ' "' if m.string[:m.start()].count('"') % 2 == 0 else m[1] + '" ', v)  # aspas que abrem ou que fecham
    v, a = re.subn(r'((?<=[a-zà-ú0-9)])[.!?]["”]?|(?<=WAS)\.)\u200d?(?=[A-ZÀ-Ú][a-zà-ú]|[A-ZÀ-Ú] )', r'\1 ', v)
    v, b = re.subn(r'(?<=[a-zà-ú][.:])(?=- [A-ZÀ-Ú])', ' ', v); return v, a + b + c
tags = lambda v: re.findall(r'<[^>]+>', v)
simples = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()

cru = [a for a in sys.argv[1:] if not a.startswith('--')]; at = {}; exato = set()
if cru:
    for x in abre(cru[0]):
        k = SLUG[x['id']], LING[x['cmsLocaleId']]
        assert not x.get('novo') and not x.get('isDraft'), (k, 'língua faltando ou rascunho')
        at[k] = x['fieldData']; exato.add(k)
else:
    for f in ('historico-fr-2026-12-25-0413', 'historico-resumo-fr-1-1703'):  # CMS de 25/12, francês, antes da gravação das filas abaixo
        for x in abre(B + f'cms-gravar/{f}.json.gz'):
            if x['id'] in SLUG:
                s = SLUG[x['id']]; at[s, 'fr'] = dict(x['fieldData']); exato.add((s, 'fr'))
                if x['fieldData'].get(H): at[s, 'pt'] = {H: x['fieldData'][H]}  # nesse dia o resumo francês ainda era cópia do português
    for f in ('historico-fr-2026-12-25', 'historico-resumo-fr-1'):
        for x in json.load(open(F + f + '.json'))['itens']:
            if x['id'] in SLUG: at[SLUG[x['id']], 'fr'].update(x['fieldData'])
    busca = {i['p'].split('/')[-1]: i['l'] for i in json.load(open(R + 'v1/busca/indice.json'))['itens'] if i['p'].startswith('/historico-de-atividades/')}
    for s in IDS:  # português: página antiga de 22/12, já com o nome do presidente trocado
        p = gzip.open(f'{B}oficial-antigo-2026-12-22/historico-de-atividades_{s}.gz', 'rt', encoding='utf-8').read()
        at.setdefault((s, 'pt'), {}).update({P: html.unescape(re.search(r'(?s)<div[^>]*class="[^"]*w-richtext[^"]*"[^>]*>(.*?</p>)\s*</div>', p)[1]).replace('Al Andrich', 'Alberto Andrich'), S: busca[s]['pt'][1], N: busca[s]['pt'][2]})
        if at[s, 'pt'].get(H): at[s, 'pt'][H] = at[s, 'pt'][H].replace('Al Andrich', 'Alberto Andrich')
    for x in abre(B + 'cms-gravar/seo-descricoes-historico-2026-12-26-1032.json.gz'):  # CMS de 26/12: 6 itens, 4 línguas
        if x['id'] in SLUG: k = SLUG[x['id']], LING[x['cmsLocaleId']]; at[k] = dict(x['fieldData']); exato.add(k)
    for f in ('seo-descricoes-historico-amostra-2026-12-26', 'seo-descricoes-historico-2026-12-26'):  # gravadas depois dessa cópia
        for x in json.load(open(F + f + '.json'))['itens']:
            if x['id'] in SLUG: at[SLUG[x['id']], LING[x['cmsLocaleId']]].update(x['fieldData'])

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
        if k: total += 1; md += [f'**Frases coladas** no resumo da lista, em português: entrou o espaço em {k} lugar(es).', '']
    for l in LOC:
        f = novo.get(l)
        it = {'id': IDS[s], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}}
        if (s, l) in exato:
            for c in (N, S, P, H):
                a, b = at[s, l].get(c), f.get(c)
                if isinstance(a, str) and re.search(r'umblr\.com/redirect|utm_|fbclid|Al Andrich|/ WAS', a): erros.append((s[:30], l, c, 'redirecionador, rastreio ou nome antigo'))
                if isinstance(a, str) and a != b:
                    if tags(a) != tags(b): erros.append((s[:30], l, c, 'etiqueta mudou'))
                    if c == S and len(b) > 158: erros.append((s[:30], l, c, 'descrição longa', len(b)))
                    it['fieldData'][c] = b; it['antes_sha256'][c] = h(a or None)
            if it['fieldData']: itens.append(it)
        elif cru: falta.append((s, l)); assert not any(l in ls for _, ls in T[s]), (s, l)  # o teste não leu e não há troca
        else:  # sem a cópia exata do CMS: entra só para ser lido, com uma soma que nunca bate
            it['antes_sha256'] = {P: 'FALTA-LER-O-CMS'}; itens.append(it)
            if not f or P not in f: falta.append((s, l))
if erros: print('NADA FOI ESCRITO:'); [print('  ', *e) for e in erros]; sys.exit(1)
aviso = 'Lote 9, Histórico B. SÓ COM SEGUNDA LEITURA. gravar.py em teste; python3 -B monta.py <backup do teste>; ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.'
if not cru: aviso = f"TRAVADA DE PROPÓSITO: serve só para o teste, que lê {len(itens)} textos. " + aviso
json.dump({'colecao': COL, 'aviso': aviso, 'itens': itens}, open(FILA, 'w'), ensure_ascii=False, indent=1)
cab = ['# Lote 9, Histórico B, os Adventure Crossroads: antes e depois (26/12/2026)', 'Gerado por `monta.py`. **Nada foi gravado.** Nenhum número de edição mudou: ver `NUMERACAO.md`.',
 'Cópia usada: ' + ('texto do CMS (`' + os.path.basename(cru[0]) + '`).' if cru else 'repositório. CMS de 26/12 nas 4 línguas para I, II, base de Socorro, Vitória, XI e XIII. Nos outros 8: francês do CMS de 25/12; português da página de 22/12 e do resumo de 25/12.'),
 'Campos: `texto-principal` é a página, `texto-html` é o resumo da lista, `name` o título, `subtitulo` a linha de apoio.', '']
if falta and not cru: cab += ['**Inglês e espanhol sem cópia no repositório (não revistos):** ' + '; '.join(TIT[s] for s in IDS if (s, 'en') in falta) + '.', '']
cab += [FONTES.strip(), '']
open(A + 'MUDANCAS.md', 'w').write('\n'.join(cab + md) + '\n')
print('mudanças', total, '| itens-língua na fila', len(itens), '| com texto pronto', sum(bool(i['fieldData']) for i in itens), '| sem cópia', len(falta))
if '--ler' in sys.argv:
    for s in IDS:
        for l in ('en', 'es'):
            if (s, l) in at and s in (I3, I4, I5, I6, I7, I8, I9, AMAN): print(f'\n## {s} · {l}'); [print(f'{c}: {simples(at[s, l][c])}') for c in (N, S, P, H) if at[s, l].get(c)]
