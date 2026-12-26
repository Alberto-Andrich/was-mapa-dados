"""Decisão 11 (Alberto, 25/12/2026, 23h22): O Arco de Pedras Secas, "final da pandemia, em 2021" vira "Era 2021, em plena pandemia".
Uso, na raiz do repositório: python3 -B ferramentas/respostas-2026-12-25/pedras-secas/monta.py
Texto de hoje = ferramentas/cms/fila/uma-foto-7.json (gravado em 25/12). Só muda a frase, nos campos historia e historia-html. O gênero de Lud Ivo não muda."""
import hashlib, json, os
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQ + '/../../..'); C = ('historia', 'historia-html')
T = {'pt': ('Era o final da pandemia, em 2021, e as restrições ainda eram muitas.', 'Era 2021, em plena pandemia, e as restrições ainda eram muitas.'),
     'en': ('It was the end of the pandemic, in 2021, and there were still many restrictions.', 'It was 2021, in the middle of the pandemic, and there were still many restrictions.'),
     'es': ('Era el final de la pandemia, en 2021, y todavía había muchas restricciones.', 'Era 2021, en plena pandemia, y todavía había muchas restricciones.'),
     'fr': ('C’était la fin de la pandémie, en 2021, et les restrictions étaient encore nombreuses.', 'C’était en 2021, en pleine pandémie, et les restrictions étaient encore nombreuses.')}
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
q = json.load(open('ferramentas/cms/fila/uma-foto-7.json')); vai, volta = [], []
for x in q['itens']:
    if x['slug'] != 'o-arco-de-pedras-secas': continue
    a, d = T[x['lingua']]; velho = {c: x['fieldData'][c] for c in C}; assert all(velho[c].count(a) == 1 for c in C); novo = {c: velho[c].replace(a, d) for c in C}
    b = {k: x[k] for k in ('id', 'cmsLocaleId', 'slug', 'lingua')}; vai.append(dict(b, antes_sha256={c: h(velho[c]) for c in C}, fieldData=novo)); volta.append(dict(b, antes_sha256={c: h(novo[c]) for c in C}, fieldData=velho)); print(x['lingua'], 'ok, 1 vez em cada campo')
assert len(vai) == 4; AV = 'Rodar gravar.py em modo teste, depois ferramentas/uma-foto/confere_trava.py <fila> <backup>; gravar só com PODE GRAVAR.'
for n, i in (('pedras-secas.json', vai), ('pedras-secas-DESFAZER.json', volta)): json.dump({'colecao': q['colecao'], 'aviso': AV, 'itens': i}, open(f'{AQ}/{n}', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
