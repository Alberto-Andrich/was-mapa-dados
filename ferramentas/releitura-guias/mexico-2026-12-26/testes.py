"""Simula gravar.py + confere_trava.py sem rede. Uso: python3 -B testes.py"""
import gzip, html, json, re, subprocess, sys, tempfile
import monta as M
B, R = M.B, M.R; ARQ = f'{R}/ferramentas/cms/fila/{M.NOME}.json'; q = json.load(open(ARQ)); base = M.atual(M.GUIAS)
def trava(mexe=False):
    bk = [{'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'fieldData': {'corpo': base[i['slug']]['l'][i['lingua']]['corpo'] + ('x' if mexe else '')}} for i in q['itens']]
    with tempfile.NamedTemporaryFile(suffix='.json.gz') as t:
        with gzip.open(t.name, 'wt', encoding='utf-8') as g: json.dump(bk, g, ensure_ascii=False)
        r = subprocess.run([sys.executable, '-B', R + '/ferramentas/uma-foto/confere_trava.py', ARQ, t.name], capture_output=True, text=True); return r.stdout.split('\n')[0]
a, b = trava(), trava(True); print('texto certo:', a, '| texto mexido:', b); assert a.startswith('PODE GRAVAR') and b.startswith('NÃO GRAVE')
sys.path.insert(0, R + '/ferramentas/cms'); import reservada; reservada.confere_formato(q['itens'])
txt = lambda v: html.unescape(re.sub('<[^>]+>', '\n', v)); datas = {}
for i in q['itens']:
    c = novo = base[i['slug']]['l'][i['lingua']]['corpo']
    for t in i['trocas']: assert c.count(t['antes']) == 1 and novo.count(t['antes']) == 1; novo = novo.replace(t['antes'], t['depois'])
    for tag in ('p', 'li', 'ul', 'div', 'section', 'a'): assert len(re.findall(rf'<{tag}[ >]', novo)) == novo.count(f'</{tag}>'), (i['slug'], tag)
    assert re.findall(r"data-mm='[^']*'", c) == re.findall(r"data-mm='[^']*'", novo) and '@' not in ''.join(t['depois'] for t in i['trocas']) and '&' not in ''.join(t['depois'] for t in i['trocas'])
    ns = [t['depois'].replace(t['antes'], '') if t['antes'] in t['depois'] else t['depois'] for t in i['trocas']]; assert not re.search('[—–]', ''.join(ns))
    datas.setdefault(i['slug'], {})[i['lingua']] = (len(i['trocas']), sorted(re.findall(r'\b\d{1,2}[/ ](?:de )?\w+[/ ](?:de )?2026', txt(novo))).__len__(), len(novo) - len(c))
for s, v in datas.items(): assert set(v) == set(B.LS) and len({x[0] for x in v.values()}) == 1 and len({x[1] for x in v.values()}) == 1 or print('conferir datas', s, v); print(s, v)
if '--ver' in sys.argv:
    for i in q['itens']: print('\n##', i['slug'], i['lingua']); [print('-', t['antes'][:150], '\n+', t['depois']) for t in i['trocas']]
print('fim')
