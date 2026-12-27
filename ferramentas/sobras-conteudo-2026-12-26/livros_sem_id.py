"""Livros que não têm cópia no repositório: falta o id. Monta conteudo-solto-7-livros-2.json quando a conversa principal trouxer os ids.
Uso: python3 -B livros_sem_id.py my-life-at-the-limit=<id> two-sides-of-the-moon=<id> [o-povo-de-luzia=6b1675564b69e5480aa95e2b]
(o terceiro só se a página ainda mostrar "e" em inglês: a fila livro-povo-de-luzia-1 já trazia o autor certo).
O "antes" é o autor em português, visto no site em 26/12 (LEIA-106.md). A língua que já estiver certa faz a trava recusar: tire-a com -en, -es ou -fr depois do id (ex.: slug=<id>-es)."""
from comum import *
AU = {'my-life-at-the-limit': ('Reinhold Messner', 'Thomas Hüetlin'), 'two-sides-of-the-moon': ('David Scott', 'Alexei Leonov'), 'o-povo-de-luzia': ('Walter Alves Neves', 'Luís Beethoven Piló')}
E = {'en': 'and', 'es': 'y', 'fr': 'et'}
itens = []
for a in sys.argv[1:]:
    slug, i = a.split('='); i, *fora = i.split('-'); assert re.fullmatch('[0-9a-f]{24}', i), 'id estranho: ' + i
    x, y = AU[slug]
    itens += [{'id': i, 'cmsLocaleId': LOC[l], 'slug': slug, 'lingua': l, 'antes_sha256': {'autor-es': h(f'{x} e {y}')}, 'fieldData': {'autor-es': f'{x} {e} {y}'}} for l, e in E.items() if l not in fora]
assert itens, __doc__
json.dump({'colecao': '64deae254b5dc28b318043cb', 'aviso': 'Autores ligados por "e" fora do português. gravar.py em teste; confere_trava.py; gravar só com PODE GRAVAR.', 'itens': itens}, open(R + 'ferramentas/cms/fila/conteudo-solto-7-livros-2.json', 'w'), ensure_ascii=False, indent=1)
print(len(itens), 'itens')
