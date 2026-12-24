"""Lote Mariette de Grandes exploradores, sem tocar em arquivo existente: usa o lote.py com pastas próprias. Não usa rede.
Na raiz do repositório:
  python3 -B ferramentas/exploradores/lote-mariette/montar.py --rascunho      confere tudo, menos a segunda leitura, e grava
  python3 -B ferramentas/exploradores/lote-mariette/montar.py                 o mesmo, mas exige a segunda leitura no ANDAMENTO.md
  python3 -B ferramentas/exploradores/lote-mariette/montar.py ids ids.json    põe os ids reais na fila ({"slug": {"id": "..."}})
Grava: mapas/*.svg, fotos-lote-mariette.txt, criar-lote-mariette.json e ferramentas/cms/fila/exploradores-mariette-1.json."""
# cópia do montar.py do lote W75; só muda pastas e a hora de publicação (a do perfil, para não empatar com o lote W75)
import copy, html, json, os, re, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(B))
import lote, gerar, mapa
lote.C2 = B
FILA = os.path.join(lote.FILA, 'exploradores-mariette-1.json')
cfg = lote.le(os.path.join(B, 'lote.json')); Ps = lote.carrega(cfg)

def segunda_leitura():
    t = open(os.path.join(B, 'ANDAMENTO.md'), encoding='utf-8').read().split('## Dúvidas')[0]
    return [l.split('|')[2].strip() for l in t.splitlines() if l.startswith('|') and 'PENDENTE' in l]

def extra():
    "conferências que o lote.py não faz: travessão longo, tamanho de título e descrição, etiqueta solta"
    er = []
    for n, P in Ps.items():
        for cam, o in lote.textos(P):
            for l in lote.LG:
                for x in ([o[l]] if isinstance(o[l], str) else o[l]):
                    if isinstance(x, str) and re.search('—|  |<', x): er.append(f'{n} {cam} {l}: travessão, espaço duplo ou etiqueta: {x[:60]}')
        for l in lote.LG:
            if len(P['seo_t'][l]) > 65: er.append(f"{n} seo_t {l}: {len(P['seo_t'][l])} letras")
            if len(P['seo_d'][l]) > 160: er.append(f"{n} seo_d {l}: {len(P['seo_d'][l])} letras")
    return er

def fila(ids=None):
    itens = [{'id': ids[P['slug']]['id'] if ids else 'ID:' + P['slug'], 'cmsLocaleId': gerar.LOC[l], 'fieldData': {**lote.campos(cfg, n, P, l), 'publicado-em': P['publicado_em']}} for n, P in Ps.items() for l in lote.LG]
    lote.grava(FILA, {'colecao': lote.COL, 'itens': itens})

if __name__ == '__main__':
    pend = segunda_leitura(); rasc = '--rascunho' in sys.argv
    er = [x for x in lote.confere(cfg, Ps) if not (rasc and 'sem registro de quem conferiu' in x)] + extra()
    if er: print('\n'.join('ERRO ' + x for x in er)); raise SystemExit('nada gravado')
    if pend and not rasc: raise SystemExit('falta a segunda leitura de: ' + ', '.join(pend))
    if 'ids' in sys.argv:
        ids = lote.le(sys.argv[sys.argv.index('ids') + 1]); v = [(ids.get(P['slug']) or {}).get('id', '') for P in Ps.values()]
        if len(set(v)) != len(v) or not all(re.fullmatch('[0-9a-f]{24}', x) for x in v): raise SystemExit('ids.json incompleto, repetido ou inválido')
        fila(ids); raise SystemExit
    os.makedirs(B + '/mapas', exist_ok=True)
    for P in Ps.values():
        for l in lote.LG:
            sp = copy.deepcopy(P['mapa']['spec']); sp['pts'] = [[*p[:2], html.escape(p[2]), *p[3:]] for p in sp['pts'][l]]; sp['titulo'] = html.escape(P['mapa']['alt'][l], quote=True)
            open(f"{B}/mapas/{P['slug']}-mapa-{l}.svg", 'w', encoding='utf-8').write(mapa.svg(sp))
    L = [f"# Fotos do lote Mariette de Grandes exploradores ({cfg['data']}). Mesmo formato de ferramentas/fotos-leves/commons-capas-2.txt:", '# 1 nome de arquivo do Commons por linha; # é ignorado. Saída: v1/leves-h/<chave>-1600.webp e -800.webp.', '# Ordem do comentário: perfil, posição | chave | crédito com autor e licença | página no Commons | nota. O Commons não abre daqui: ver a nota de cada foto.']
    import urllib.parse
    for n, P in Ps.items():
        for pos, k, c in zip(('main', 'sec'), lote.chaves(cfg, n, P), P['creditos']):
            u = 'https://commons.wikimedia.org/wiki/File:' + urllib.parse.quote(c['arquivo'].replace(' ', '_'), safe='()_-.')
            L += ['', f"# {P['slug']}, {'principal' if pos == 'main' else 'segunda'} | {k} | {c['txt']['pt']} | {u} | {cfg['notas_fotos'].get(n + '.' + pos, 'sem nota')}", c['arquivo']]
    open(B + '/fotos-lote-mariette.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    lote.grava(B + '/criar-lote-mariette.json', [{'name': lote.nome(cfg, n, P, 'pt'), 'slug': P['slug']} for n, P in Ps.items()])
    fila(); print(len(Ps), 'perfis,', len(Ps) * 4, 'textos e mapas. Segunda leitura pendente:', len(pend))
