"""Simula o gravar.py + confere_trava.py, sem rede. Uso: python3 -B testes.py"""
import subprocess, tempfile
from comum import *
MINHAS = ['exploradores-rotulo', 'exploradores-cartoes', 'galerias-aviso', 'galerias-textos', 'livros-trilhos', 'beto-pandiani-seo', 'historico-filmes', 'brejoes-direcao']
def trava(nome, est):
    d = fila(nome); bk = [{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'fieldData': est[i['slug'], d['colecao'], i['lingua']][1]} for i in d['itens']]
    with tempfile.NamedTemporaryFile(suffix='.json.gz') as t:
        with gzip.open(t.name, 'wt', encoding='utf-8') as g: json.dump(bk, g, ensure_ascii=False)
        r = subprocess.run([sys.executable, '-B', R + 'ferramentas/uma-foto/confere_trava.py', f'{R}ferramentas/cms/fila/{nome}.json', t.name], capture_output=True, text=True, cwd=R)
    return r.returncode == 0, r.stdout.strip().split('\n')
for m in MINHAS:
    n = m + '-2026-12-26'; ok, s = trava(n, ATUAL); ok0, s0 = trava(n, HOJE)
    print(('ok ' if ok else 'ERRO '), n, '| na ordem:', s[0], '| se gravar já, sem as pendentes:', 'PODE GRAVAR' if ok0 else f'NÃO GRAVE ({len(s0) - 1})'); assert ok
    d = fila(n)
    for i in d['itens']:  # cada troca existe uma vez, com e sem as pendentes; resultado válido
        for est in (ATUAL, HOJE): novo = aplica_item(est[i['slug'], d['colecao'], i['lingua']][1], i)
        velho = ATUAL[i['slug'], d['colecao'], i['lingua']][1]
        for c in [k for k in novo if novo[k] != velho.get(k)]:
            a, b = velho[c], novo[c]; assert '@' not in ''.join(t['depois'] for t in i.get('trocas') or []) and b.count('<p') == b.count('</p>') if c != 'corpo' and '<p' in b else True, (i['slug'], c)
            assert not re.search('[—–]', b.replace(a[:len(a)], '')) or c == 'corpo' or b.count('—') + b.count('–') <= a.count('—') + a.count('–'), (i['slug'], c)
        if d['colecao'] == AV and m == 'exploradores-rotulo' and i['slug'] not in ('alvanir-jornada-oliveira', 'ruver-bandeira'):
            t = re.sub('<[^>]+>', '¶', re.sub(r"(href|src)='[^']*'", '', novo['corpo'])); sobra = re.findall(r'(?:Aventur|aventur|Adventurer|adventurer)[a-zé]* (?:de la |da )?WAS|WAS [Aa]dventurers?', t)
            if sobra and i['lingua'] == 'pt': print('   sobra', i['slug'], sobra)
    langs = {}
    for i in d['itens']: langs.setdefault(i['slug'], set()).add(i['lingua'])
    assert all(v == set(LS) for v in langs.values())
print('fim')
