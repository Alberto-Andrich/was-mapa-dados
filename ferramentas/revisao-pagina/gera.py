"""Gera paginas.json da página "Revisão do portal" (artifact do Alberto) a partir de v1/busca/indice.json (24/12/2026, chat 75).
Uso: python3 -B gera.py saida.json. Depois republicar o arquivo no artifact, modo patch. As marcações ficam no banco do artifact (coleção revisoes), não aqui."""
import json, re, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')
S = {'explorers': ('Exploradores', 'Grandes exploradores'), 'aventureiros-e-exploradores': ('Exploradores', 'Exploradores da WAS'),
 'destinations': ('Destinos', 'Guias de destino'), 'guias-de-destino': ('Destinos', 'Páginas por tema'), 'historic-expeditions': ('Destinos', 'Expedições históricas'), 'expedicoes': ('Destinos', 'Expedições da WAS'), 'paises': ('Destinos', 'Países'),
 'mishaps': ('Histórias', 'Perrengues da Aventura'), 'accidental-discoveries': ('Histórias', 'Descobertas por Acaso'), 'survivors': ('Histórias', 'Sobreviventes'), 'unsolved-mysteries': ('Histórias', 'Mistérios sem Resposta'), 'court-of-history': ('Histórias', 'O Tribunal da História'), 'news-features': ('Histórias', 'Destaques do Plantão'), 'historias': ('Histórias', 'Uma foto, uma história'), 'on-this-day': ('Histórias', 'Páginas únicas'), 'records': ('Histórias', 'Páginas únicas'), 'conteudo-geral': ('Histórias', 'Crônicas e textos'),
 'indicacoes-de-literatura': ('Acervo', 'Livros'), 'films': ('Acervo', 'Filmes'), 'galerias': ('Acervo', 'Galerias de fotos'), 'content': ('Acervo', 'Páginas do acervo'), 'autores': ('Acervo', 'Autores'),
 'radar': ('Serviços', 'Radar WAS'), 'about': ('A WAS', 'Quem somos'), 'contact': ('A WAS', 'Contato'), 'staff': ('A WAS', 'Equipe'), 'historico-de-atividades': ('A WAS', 'Histórico de atividades'), 'parceiros-institucionais': ('A WAS', 'Parceiros'), 'downloads': ('A WAS', 'Contato'), '': ('Início', 'Página inicial')}
def onde(p, s):
    if s == 'world':
        if 'great-explorers' in p or p.endswith(('unsung-heroes', 'explorers-and-adventurers', 'highlight-of-the-day')): return 'Exploradores', 'Páginas por tema'
        if p.endswith(('adventure-map', 'adventure-territories', 'routes-and-trails', '/expeditions', 'partner-expeditions', 'historic-expeditions', 'itineraries')): return 'Destinos', 'Páginas de entrada'
        return 'Histórias', 'Grandes reportagens'
    if s.startswith('travel-requirements'): return 'Serviços', 'Antes de embarcar'
    return S.get(s, ('Serviços', 'Páginas de serviço'))
d = json.load(open(R + '/v1/busca/indice.json')); o = []
for x in d['itens']:
    t = re.split(r'\s[|]\s|\s·\s(?=Literatura|Filmoteca|Film)', x['l']['pt'][0])[0].strip() or x['p']
    if x['p'] == '/travel-requirements' and t.startswith('Burocracia'): t = 'Antes de embarcar: visto, passaporte e entrada por país'  # nome novo; o índice da busca ainda pode trazer o velho
    o.append([x['p'], t, *onde(x['p'], x['s'])])
ja = {x[0] for x in o}
for a in (json.load(open(R + '/ferramentas/revisao-pagina/extras.json')) if os.path.exists(R + '/ferramentas/revisao-pagina/extras.json') else []):
    if a[0] not in ja: o.append(a)
G = ['Início', 'Histórias', 'Destinos', 'Exploradores', 'Serviços', 'Acervo', 'A WAS']; o.sort(key=lambda x: (G.index(x[2]), x[3], x[1].lower()))
open(sys.argv[1], 'w').write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in o) + '\n]\n'); print(len(o), d['gerado'])
