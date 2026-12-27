"""Marca quem revisou e quem humanizou uma página. Só escreve em v1/revisao/assinados.json (o arquivo que o site lê).
  python3 -B marcar.py /destinations/aconcagua revisou "Nome Sobrenome" 2027-01-05            (leu em português e é do Conselho Editorial)
  python3 -B marcar.py /destinations/aconcagua humanizou "Nome Sobrenome" 2027-01-05
  opções: --lingua en (a língua que a pessoa leu)   --fora (não é do Conselho)   --tirar (desfaz a marca)   --lista (mostra tudo)
Só marcar com o SIM da pessoa: o nome dela vai a público. Se o texto mudar muito depois, tirar a marca e pedir nova leitura."""
import datetime, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = next(x for x in (os.path.normpath(os.path.join(A, *['..'] * k)) for k in range(1, 6)) if os.path.exists(x + '/wrangler.jsonc'))
F = os.environ.get('ASSINADOS', R + '/v1/revisao/assinados.json'); a = sys.argv[1:]
D = json.load(open(F, encoding='utf-8')) if os.path.exists(F) else {'v': 1, 'paginas': {}}; P = D['paginas']
if '--lista' in a or not a:
    for k in sorted(P): print(k, '; '.join(f"{'revisou' if x['f'] == 'r' else 'humanizou'}: {' e '.join(x['n'])} ({x['l']}, {x['d']})" for x in P[k]))
    print(len(P), 'páginas'); sys.exit()
l = a[a.index('--lingua') + 1] if '--lingua' in a else 'pt'
if '--lingua' in a: i = a.index('--lingua'); del a[i:i + 2]
fora, tirar = '--fora' in a, '--tirar' in a; a = [x for x in a if not x.startswith('--')]
assert len(a) == 4 and a[1] in ('revisou', 'humanizou') and l in ('pt', 'en', 'es', 'fr'), __doc__
cam, f, nome, data = a[0].rstrip('/'), a[1][0], a[2].strip(), a[3]; datetime.date.fromisoformat(data)
existe = {i['p'] for i in json.load(open(R + '/v1/busca/indice.json', encoding='utf-8'))['itens']}
assert cam in existe, 'endereço não existe na busca do site (use o português, sem /en, /es ou /fr): ' + cam
assert re.fullmatch(r"[^\W\d_][^<>@\d]{4,60}", nome) and ' ' in nome, 'nome completo, sem e-mail nem número: ' + nome
g = P.setdefault(cam, []); k = next((x for x in g if x['f'] == f and x['l'] == l), None)
if tirar:
    assert k and nome in k['n'], 'essa marca não existe'
    k['n'].remove(nome)
    if not k['n']: g.remove(k)
    if not g: del P[cam]
elif k:
    if nome not in k['n']: k['n'].append(nome)
    k['d'] = max(k['d'], data)
else: g.append({'f': f, 'n': [nome], 'l': l, 'd': data, 'c': 0 if fora or f == 'h' else 1})
os.makedirs(os.path.dirname(F), exist_ok=True); json.dump(D, open(F, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('ok:', cam, P.get(cam, 'sem marca'))
