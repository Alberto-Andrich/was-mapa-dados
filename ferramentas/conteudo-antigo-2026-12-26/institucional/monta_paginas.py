"""Aplica trocas_paginas.py à leitura das páginas fixas. Sem rede; não grava no site.
Uso: python3 monta_paginas.py <página> <leitura.json> [pasta]     página: conhecendo, o-que-fazemos, quem-somos, onde-estamos, newsletter
leitura.json = respostas de get_page_content no formato de backup-webflow/o-que-fazemos-2026-12-25/textos-antes.json: [{"label": "pt", "result": {"nodes": [...]}}, ...]
Escreve nos-<página>-<língua>.json ([{nodeId, text}]) e LER-<página>.md (4 línguas, já corrigido). Se um trecho não bater, nada é escrito
(nas páginas VELHAS, só avisa: o texto pode ter mudado desde 22/12)."""
import html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from trocas_paginas import *
from monta_cms import rx, simples
def monta(pg, leitura):
    if any((b['result'].get('pagination') or {}).get('total', 0) > len(b['result']['nodes']) for b in leitura): return None, ['leitura incompleta: ler as outras páginas de nós (offset)'], [], []
    saida, erros, avisos, ler = {}, [], [], []
    if {b['label'] for b in leitura} != {'pt', 'en', 'es', 'fr'}: avisos.append('faltam línguas na leitura: ' + str({b['label'] for b in leitura}))
    for b in leitura:
        lg = b['label']; ns = {n['id']: n['text']['html'] for n in b['result']['nodes'] if n['type'] == 'text'}; novo = dict(ns)
        for t in T.get((pg, lg), []):
            a, d, n = t[0], t[1], (t[2] if len(t) > 2 else 1); fa = rx(a); ok = r'\b(?:A )' if d == 'A ' + a else None
            conta = lambda p: sum(len(re.findall(p, v)) for v in novo.values())
            k = conta(fa)
            if ok and conta('A ' + fa) == n: avisos.append(f'{lg}: já estava certo: {d}'); continue
            if k == n:
                for i in novo: novo[i] = re.sub(fa, lambda m: d, novo[i])
            elif k == 0 and conta(rx(d)) >= n: avisos.append(f'{lg}: já estava certo: {d}')
            else: (avisos if pg in VELHAS else erros).append(f'{lg}: {k} vez(es) em vez de {n}: {a}')
        for i in ns:
            if re.findall(r'<[^>]+>', ns[i]) != re.findall(r'<[^>]+>', novo[i]): erros.append(f'{lg} {i}: etiqueta mudou')
        saida[lg] = [{'nodeId': i, 'text': v} for i, v in novo.items() if v != ns[i]]
        ler.append(f'## {lg}\n\n' + '\n\n'.join(simples(v) for v in novo.values() if simples(v) not in ('', '|')))
    return saida, erros, avisos, ler
if __name__ == '__main__':
    pg = sys.argv[1]; assert pg in PAGINAS; saida, erros, avisos, ler = monta(pg, json.load(open(sys.argv[2])))
    for a in avisos: print('AVISO', a)
    if erros: print('NADA FOI ESCRITO:'); [print('  ', e) for e in erros]; sys.exit(1)
    p = sys.argv[3] if len(sys.argv) > 3 else AQUI
    for lg, ns in saida.items():
        if ns: json.dump(ns, open(f'{p}/nos-{pg}-{lg}.json', 'w'), ensure_ascii=False, indent=1); print('escrito', f'nos-{pg}-{lg}.json', len(ns), 'nós')
    open(f'{p}/LER-{pg}.md', 'w').write(f'# {pg}: textos como ficam (para a segunda leitura)\n\n' + '\n\n'.join(ler) + '\n')
