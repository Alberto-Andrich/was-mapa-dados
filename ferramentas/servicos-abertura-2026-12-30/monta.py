# junta abertura.src.js + servicos.js + estilo.css. uso: python3 monta.py 1.0.0 (versão já no ar: nunca regravar)
import sys, os, json, re
A = os.path.dirname(os.path.abspath(__file__)); le = lambda n: open(f'{A}/{n}', encoding='utf-8').read()
css = re.sub(r'(\.\d)00\b', r'\1', re.sub(r'\n', '', le('estilo.css'))).replace(',@ ', ',@ ')
js = le('abertura.src.js').replace('/*SERVICOS*/', le('servicos.js')).replace("/*CSS*/''", json.dumps(css, ensure_ascii=False))
assert '<p' not in re.sub(r'<path', '', js.split('*/', 1)[1]), 'sem <p>: ver cabeçalho'
o = f'{A}/../../v1/servicos-abertura/servicos-abertura-{sys.argv[1]}.js'; open(o, 'w', encoding='utf-8').write(js); print(os.path.getsize(o)); sys.exit(os.system(f'node --check {o}'))
