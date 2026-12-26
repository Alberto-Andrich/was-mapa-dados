"""Muda os dados do mapa e das categorias para Beto Pandiani (1957, Santos). Flávio Leão já está com 1947 em tudo. 26/12/2026.
Uso: python3 ferramentas/perfis-anos-2026-12-26/aplicar_dados.py            (teste: grava cópias em ferramentas/perfis-anos-2026-12-26/saida/)
     python3 ferramentas/perfis-anos-2026-12-26/aplicar_dados.py --valer    (muda nascimentos.json e fichas.json no lugar)
Trava: cada trecho antigo precisa existir uma única vez. Não toca em v1/."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI + '/../..'); S = AQUI + '/saida'; os.makedirs(S, exist_ok=True)
valer = '--valer' in sys.argv; M = 'ferramentas/mapa-exploradores/'
def troca(arq, antes, depois):
    t = open(arq, encoding='utf-8').read(); assert t.count(antes) == 1, (arq, t.count(antes)); t = t.replace(antes, depois); json.loads(t)
    open(arq if valer else f'{S}/{os.path.basename(arq)}', 'w', encoding='utf-8').write(t); print('ok', arq if valer else 'cópia de ' + arq)
linha = next(x for x in open(M + 'nascimentos.json', encoding='utf-8').read().split('\n') if '"slug": "beto-pandiani"' in x).rstrip(',')
W = 'https://www.worldadventuresociety.org/explorers/beto-pandiani'
novo = {'slug': 'beto-pandiani', 'precisao': 'cidade', 'pais': 'br', 'lon': -46.333, 'lat': -23.961, 'ponto': 'geonames',
 'lugar': {'pt': 'Santos, São Paulo, Brasil', 'en': 'Santos, São Paulo, Brazil', 'es': 'Santos, São Paulo, Brasil', 'fr': 'Santos, São Paulo, Brésil'},
 'frase': {'pt': 'Nasceu em Santos, São Paulo, Brasil.', 'en': 'Born in Santos, São Paulo, Brazil.', 'es': 'Nació en Santos, São Paulo, Brasil.', 'fr': 'Né à Santos, São Paulo, Brésil.'},
 'fonte': [{'titulo': 'Perfil no site da WAS', 'url': W, 'diz': '1957, Santos (SP)'},
           {'titulo': 'Motonline, 3/2/2004', 'url': 'https://motonline.com.br/noticia/iatismo-pandiani-treina-na-rota-do-aco-com-hobbie-cat/', 'diz': 'velejador santista'}],
 'consulta': '2026-12-26', 'confirmacao': 'sem_confirmacao'}
assert json.loads(linha)['precisao'] == 'pais', 'registro já mudou'
troca(M + 'nascimentos.json', linha, json.dumps(novo, ensure_ascii=False))
troca(M + 'fichas/fichas.json', '"beto-pandiani": {\n  "nasc_ano": null,', '"beto-pandiani": {\n  "nasc_ano": 1957,')
if not valer:  # cartão da galeria por categoria: entra na próxima pasta cat-N (cat-5 já publicada não se edita)
    K = {'pt': ('velejador brasileiro', 'Oceanos e navegação · nascido em 1957'), 'en': ('Brazilian sailor', 'Oceans and navigation · born 1957'), 'es': ('navegante brasileño', 'Océanos y navegación · nacido en 1957'), 'fr': ('navigateur brésilien', 'Océans et navigation · né en 1957')}
    c = json.load(open('v1/exploradores/cat-5/oceanos-e-navegacao.json', encoding='utf-8')); b = json.load(open('ferramentas/exploradores/categorias/base-2026-12-25-w78.json', encoding='utf-8'))
    for i in [x for x in c['itens'] if x['s'] == 'beto-pandiani'] + [x for x in b.values() if x['s'] == 'beto-pandiani']:
        for l, (a, z) in K.items(): assert i['L'][l]['k'].endswith(a); i['L'][l]['k'] = z
    c['v'] = '2026-12-26'
    json.dump(c, open(S + '/oceanos-e-navegacao.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(b, open(S + '/base-2026-12-26-anos.json', 'w', encoding='utf-8'), ensure_ascii=False); print('ok cartões da categoria, 4 línguas')
