"""Tribunal, lote 2: ligações de volta e correções nos textos do CMS (27/12/2026). Não usa a rede e não grava no site.
  python3 -B gerar.py leitura                    escreve leitura/lote2-ler-*.json (pedidos de leitura do CMS, um por coleção)
  python3 -B gerar.py ensaio                     confere trocas.json sobre a cópia do repositório (copia.py); não escreve fila
  python3 -B gerar.py montar <leitura.json.gz>…  confere sobre a leitura de verdade e escreve ferramentas/cms/fila/tribunal-lote2-voltas-*.json
Cada "antes" de trocas.json tem de existir UMA vez no texto atual. Se um falhar, mostra todos os que falharam, não escreve nada e sai com 1.
{{caso}} vira a ligação do caso, com o nome da língua tirado de ferramentas/tribunal/saida/<caso>.json."""
import glob, gzip, hashlib, json, os, re, sys
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQUI + '/../../..')
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
COL = {'6b0837c0a87db1ef502abe95': 'exploradores', '6b1914422cd4eee437582df2': 'expedicoes', '6b0aca1b35836e83e4c4dfc8': 'descobertas', '6b0837c81c01a8c7356ac72e': 'destinos', '6b2d948b7ca861adf8e627fd': 'tribunal'}
PAG = json.load(open(AQUI + '/paginas.json')); TRO = json.load(open(AQUI + '/trocas.json'))
CASO = {n: json.load(open(f'{R}/ferramentas/tribunal/saida/{n}.json')) for n in {t['caso'] for p in TRO.values() for x in p.values() for t in x if 'caso' in t}}
SO_LER = {'6b0a4414927d38441aee179b': ('perrengues', {'speke-beetle-ear': '6b1ee40bc9fcd05935684680', 'cherry-garrard-penguin-eggs': '6b1ee40bc9fcd05935684688'})}  # sem cópia do texto no repositório: ler agora, escrever a frase depois
SAIDA = R + '/ferramentas/cms/fila'  # --saida <pasta>: só para teste
LIM = {'descricao-seo': 160, 'resumo': 300}
SOBRAS = {  # palavras antigas que talvez tenham ficado: só aviso, para uma pessoa ler
 'john-hanning-speke': r'[Dd]escobr|[Dd]escob[eu]|[Dd]iscover|[Dd]escub|[Dd]écouv', 'robert-falcon-scott': r'\b18 (km|qu?il)', 'terra-nova-expedition': r'\b18 (km|qu?il)', 'edward-wilson': r'\b18 (km|qu?il)',
 'hiram-bingham': r'\b2012\b', 'alfred-russel-wallace': r'(na ilha de|on the island of|en la isla de|sur l’île de) Ternate', 'bartolomeu-de-gusmao': r'\b8 (de agosto|August|août)'}
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def tags(x): return Counter(re.findall(r'</?[a-z][a-z0-9]*', x))
def lds(x):  # blocos ld+json que não abrem
    r = []
    for m in re.findall(r"<script type=.application/ld\+json.>(.*?)</script>", x, re.S):
        try: json.loads(m)
        except ValueError as e: r.append(f'{e} em …{m[max(0, e.pos - 40):e.pos + 25]}…')
    return r
def liga(caso, l, corpo):
    q = "'" if corpo.count("class='") > corpo.count('class="') else '"'; d = CASO[caso]
    return f"<a href={q}{PRE[l]}/court-of-history/{d['slug']}{q} class={q}dw-link{q}>{d['linguas'][l]['name']}</a>"
def fila(col, aviso, itens): return {'colecao': col, 'aviso': aviso, 'itens': itens}
def leitura():
    os.makedirs(AQUI + '/leitura', exist_ok=True)
    for c, n in COL.items():
        it = [{'id': PAG[s]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'fieldData': {}} for s in TRO if PAG[s]['colecao'] == c for l in LOC]
        json.dump(fila(c, 'SO LEITURA (modo teste): texto atual das páginas que ganham ligação do Tribunal, lote 2', it), open(f'{AQUI}/leitura/lote2-ler-{n}.json', 'w'), ensure_ascii=False, indent=1); print(n, len(it), 'leituras')
    for c, (n, its) in SO_LER.items():
        it = [{'id': i, 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'fieldData': {}} for s, i in its.items() for l in LOC]
        json.dump(fila(c, 'SO LEITURA (modo teste)', it), open(f'{AQUI}/leitura/lote2-ler-{n}.json', 'w'), ensure_ascii=False, indent=1); print(n, len(it), 'leituras')
def monta(regs, ensaio):
    atual = {(r['id'], r['cmsLocaleId']): r for r in regs}; erros, avisos, filas, conta = [], [], {}, {}
    for s, linguas in TRO.items():
        for l, ts in linguas.items():
            q = f'{s} [{l}]'; r = atual.get((PAG[s]['id'], LOC[l]))
            if not r or not r.get('fieldData'): erros.append(f'{q}: não está na leitura'); continue
            if r.get('isDraft'): erros.append(f'{q}: está como rascunho no CMS, e gravar publicaria'); continue
            fd = r['fieldData']
            if fd.get('slug') != s: erros.append(f"{q}: a leitura traz outro endereço, {fd.get('slug')}"); continue
            novo, trocas = {}, []
            for t in ts:
                k = t['campo']; v = novo.get(k, fd.get(k) or ''); a, d = t['antes'], t['depois']
                if 'caso' in t: d = d.replace('{{caso}}', liga(t['caso'], l, fd.get('corpo') or ''))
                n = v.count(a)
                if n != 1 or (fd.get(k) or '').count(a) != 1: erros.append(f"{q} campo {k}: {'NÃO EXISTE' if not n else f'aparece {n} vezes'}{' (a troca parece já feita)' if d in v else ''}: {a[:110]}"); continue
                if 'caso' in t and f"/court-of-history/{CASO[t['caso']]['slug']}" in v: erros.append(f'{q}: a página já liga para este caso'); continue
                novo[k] = v.replace(a, d)
                if k == 'corpo': trocas.append({'antes': a, 'depois': d})
                if len(re.findall('[—–]', d)) > len(re.findall('[—–]', a)) or '{{' in d: erros.append(f'{q}: travessão ou marca sobrando em: {d[:90]}')
                conta.setdefault(s, Counter())[t['tipo']] += 1
            for k, v in novo.items():
                if '(e-mail fora da copia)' in v and k != 'corpo': erros.append(f'{q} {k}: a cópia escondeu um e-mail; não dá para regravar o campo inteiro')
                if k in LIM and len(v) > LIM[k]: erros.append(f'{q} {k}: {len(v)} letras, o limite é {LIM[k]}')
            if 'corpo' in novo:
                dif = tags(novo['corpo']); dif.subtract(tags(fd['corpo'])); dif = {k: v for k, v in dif.items() if v}; nl = sum('caso' in t for t in ts)
                if dif != ({'<a': nl, '</a': nl} if nl else {}): erros.append(f'{q}: etiquetas mudaram além da ligação: {dif}')
                ruim = [x and lds(x) for x in (fd['corpo'], novo['corpo'])]
                if ruim[1] and not ruim[0]: erros.append(f'{q}: a troca quebrou os dados do Google (ld+json)')
                if ruim[0] and '[RETIRADO]' not in fd['corpo']: avisos.append(f'{q}: os dados do Google (ld+json) já estão quebrados hoje: {ruim[0][0]}')
            if s in SOBRAS:
                for k, v in {**fd, **novo}.items():
                    if isinstance(v, str):
                        for m in re.finditer(SOBRAS[s], re.sub(r"(href|src|data-orig)=(['\"]).*?\2", '', v)): avisos.append(f"{q} {k}: …{re.sub(r"(href|src|data-orig)=(['\"]).*?\2", '', v)[max(0, m.start() - 45):m.end() + 45]}…")
            it = {'id': PAG[s]['id'], 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {k: h(fd[k]) for k in novo}, 'fieldData': {k: v for k, v in novo.items() if k != 'corpo'}, 'trocas': trocas}
            filas.setdefault(PAG[s]['colecao'], []).append(it)
    for s, c in conta.items(): print(f'{s:46}', ' '.join(f'{k}: {v}' for k, v in c.items()))
    print('total', sum(sum(c.values()) for c in conta.values()), 'trocas em', len(conta), 'páginas')
    for a in dict.fromkeys(avisos): print('LER ', a)
    if erros: print(f'\nPARADO, nada foi escrito. {len(erros)} problema(s):'); [print(' -', e) for e in erros]; sys.exit(1)
    if ensaio: print('\nENSAIO certo: todos os trechos casam uma vez. Nenhuma fila foi escrita.'); return filas
    for c, itens in filas.items():
        p = f'{SAIDA}/tribunal-lote2-voltas-{COL[c]}.json'
        json.dump(fila(c, 'Tribunal, lote 2: ligações de volta e correções (ferramentas/tribunal/lote2-correcoes). Casos já no ar em 27/12/2026.', itens), open(p, 'w'), ensure_ascii=False, indent=1); print('escrita', os.path.relpath(p, R), len(itens), 'itens')
if __name__ == '__main__':
    if '--saida' in sys.argv: i = sys.argv.index('--saida'); SAIDA = sys.argv[i + 1]; del sys.argv[i:i + 2]
    m = sys.argv[1] if len(sys.argv) > 1 else ''
    if m == 'leitura': leitura()
    elif m == 'ensaio': import copia; monta(copia.monta(), True)
    elif m == 'montar' and len(sys.argv) > 2:
        regs = [r for p in sys.argv[2:] for r in json.load(gzip.open(p, 'rt', encoding='utf-8') if p.endswith('.gz') else open(p))]; monta(regs, False)
    else: raise SystemExit(__doc__)
