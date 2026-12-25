"""dados-2026-1-gnus-b.json = fila 1 + "uma das maiores migrações" no Serengeti (African Parks, Sudão do Sul). Substitui a fila 1 inteira. Uso na raiz."""
import json, re
d = json.load(open('ferramentas/cms/fila/dados-2026-1-gnus.json'))
X = {'pt': ('a maior migração de grandes mamíferos da Terra acontece', 'uma das maiores migrações de grandes mamíferos da Terra acontece'),
 'en': ('the largest migration of large mammals on Earth plays out', 'one of the largest migrations of large mammals on Earth plays out'),
 'es': ('la mayor migración de grandes mamíferos de la Tierra ocurre', 'una de las mayores migraciones de grandes mamíferos de la Tierra ocurre'),
 'fr': ('la plus grande migration de grands mammifères de la planète se déroule', 'l’une des plus grandes migrations de grands mammifères de la planète se déroule')}
n = 0
for it in d['itens']:
    if it['slug'] != 'serengeti-national-park': continue
    a, b = X[it['lingua']]; c = it['fieldData']['corpo']; assert c.count(a) == 1, (it['lingua'], c.count(a))
    it['trocas'].append({'antes': a, 'depois': b}); it['fieldData']['corpo'] = c.replace(a, b); n += 1
json.dump(d, open('ferramentas/cms/fila/dados-2026-1-gnus-b.json', 'w'), ensure_ascii=False, indent=1); print(n, sum(len(i['trocas']) for i in d['itens']))
