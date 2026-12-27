"""Confere a fila pronta (ferramentas/cms/fila/exploradores-13-1.json): 52 itens, links, fotos no repositório, travessão, dados para o Google, casal Krafft. Na raiz: python3 -B ferramentas/exploradores-13-2026-12-27/conferir_fila.py"""
import json, os, re
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); J = lambda p: json.load(open(f'{R}/{p}', encoding='utf-8')); LN = ('pt', 'en', 'es', 'fr')
F = J('ferramentas/cms/fila/exploradores-13-1.json')['itens']; assert len(F) == 52; B = {x['p'] for x in J('v1/busca/indice.json')['itens']} | {'/explorers/' + i['fieldData']['slug'] for i in F}; est = {}
for i, it in enumerate(F):
    f = it['fieldData']; c = f['corpo']; l = LN[i % 4]; s = f['slug']
    for k, v in f.items():
        if isinstance(v, str): assert v.strip() and not re.search(r'—|undefined|>None<|\[\[|\]\]', v), (s, l, k)
    ld = json.loads(re.search(r"ld\+json'>(.*?)</script>", c)[1]); links = set(re.findall(r"href='(/[^'#]*)'", c)); ruim = [u for u in links if re.sub('^/(en|es|fr)(?=/)', '', u) not in B]; assert not ruim, (s, l, ruim)
    if l != 'pt': assert all(u.startswith(f'/{l}/') for u in links), (s, l, 'link sem língua')
    im = re.findall(r"<img src='([^']+)'", c); assert len(im) == 3 and all(os.path.exists(R + '/v1/' + u.split('/v1/')[1]) for u in im + [f['foto-de-compartilhamento-worker']]), (s, l)
    assert len(f['titulo-seo']) <= 60 and 120 <= len(f['descricao-seo']) <= 160, (s, l, len(f['titulo-seo']), len(f['descricao-seo']))
    if 'krafft' in s: o = {'katia-krafft': 'maurice-krafft', 'maurice-krafft': 'katia-krafft'}[s]; assert any(u.endswith('/explorers/' + o) for u in links), (s, l, 'não aponta para o outro'); est[s] = est.get(s, 0) + 1
    if l == 'pt': print(s, '|', len(links), 'links | nasc', ld['about'].get('birthDate'), 'morte', ld['about'].get('deathDate'), '| guias', len(f.get('lugares-por-onde-passou', [])), '|', f['categorias'], '| id', it['id'][:12])
assert est == {'katia-krafft': 4, 'maurice-krafft': 4}; print('52 itens conferidos, sem erro')
