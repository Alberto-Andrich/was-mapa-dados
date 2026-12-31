"""Passo 7: junta os textos en, es, fr aos ids que o Webflow deu aos parágrafos novos.
  python3 -B linguas.py ID_DA_PAGINA_NOVA resposta-pt.json > actions.json
resposta-pt.json = a resposta de get_page_content em português (passo 6), do jeito que veio. Não grava nada no Webflow.
Para com erro se o português da página não for exatamente o de textos.json."""
import html, json, os, re, sys
T = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/textos.json', encoding='utf-8')); PG, bruto = sys.argv[1], open(sys.argv[2], encoding='utf-8').read()
assert re.fullmatch('[0-9a-f]{24}', PG), 'id da página'
d = json.JSONDecoder(); x = d.raw_decode(bruto[re.search(r'[\[{]', bruto).start():])[0]
def acha(x):
    if isinstance(x, str) and '"nodes"' in x: x = json.loads(x)
    if isinstance(x, dict):
        if 'nodes' in x: return x['nodes']
        x = list(x.values())
    for y in x if isinstance(x, list) else []:
        r = acha(y)
        if r: return r
N = [n for n in acha(x) if n.get('type') == 'text']
pt = [T['h1']['pt']] + T['textos']['pt']; tem = [n['text']['text'].strip() for n in N]
assert tem == pt, 'texto diferente do esperado:\n' + '\n'.join(f'{a!r} != {b!r}' for a, b in zip(tem, pt) if a != b) + f'\n{len(tem)} de {len(pt)} textos'
assert N[0]['id'] == T['h1_id'], 'id do H1'
def troca(h, t):
    m = re.fullmatch(r'(<(\w+)[^>]*>).*(</\2>)', h.strip(), re.S); assert m, h
    return m[1] + html.escape(t, quote=False) + m[3]
print(json.dumps([{'label': l, 'update_static_content': {'page_id': PG, 'localeId': T['locales'][l], 'nodes': [{'nodeId': n['id'], 'text': troca(n['text']['html'], t)} for n, t in zip(N, [T['h1'][l]] + T['textos'][l])]}} for l in ('en', 'es', 'fr')], ensure_ascii=False, indent=1))
