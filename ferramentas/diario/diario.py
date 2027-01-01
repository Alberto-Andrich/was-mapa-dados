#!/usr/bin/env python3
"""Diário do portal WAS (31/12/2026, pedido do Alberto às 21h55): registra tudo o que entra no site e monta os relatórios.
Uso: diario.py dia [AAAA-MM-DD]              -> fotografia do dia e dossies/diario/dias/AAAA-MM-DD.md (o que entrou, mudou e saiu desde a última)
     diario.py periodo semana|mes|trimestre|ano [AAAA-MM-DD]  -> relatório do período que termina nesse dia
Fonte: v1/busca/indice.json (todas as páginas públicas) e os dados do Plantão, Radar, Recordes, Neste dia e Filmes. Não gasta Webflow. Roda todo dia pelo GitHub (diario.yml)."""
import json, os, re, sys, subprocess, datetime as dt, collections
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
B = 'dossies/diario/'; F = B + 'fotografias/'; S = 'https://www.worldadventuresociety.org'
SEC = [('destinations', 'Guias de destino'), ('explorers', 'Grandes exploradores'), ('indicacoes-de-literatura', 'Livros da Biblioteca'), ('world', 'Reportagens, rotas e páginas de tema'), ('historic-expeditions', 'Expedições históricas'),
 ('duel-of-ideas', 'Duelo de ideias'), ('mishaps', 'Perrengues da Aventura'), ('accidental-discoveries', 'Descobertas por Acaso'), ('encounters', 'Encontros'), ('court-of-history', 'O Tribunal da História'), ('survivors', 'Sobreviventes'),
 ('unsolved-mysteries', 'Mistérios sem Resposta'), ('galerias', 'Galerias de fotos'), ('films', 'Filmoteca histórica'), ('radar', 'Radar WAS'), ('aventureiros-e-exploradores', 'Exploradores da WAS'), ('autores', 'Autores'), ('historias', 'Uma foto, uma história'),
 ('paises', 'Páginas de país'), ('guias-de-destino', 'Guias temáticos'), ('historico-de-atividades', 'Histórico de atividades da WAS'), ('about', 'Sobre a WAS'), ('content', 'Páginas do Acervo'), ('contact', 'Contato')]
NOME = dict(SEC); MES = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
J = lambda p: json.load(open(p, encoding='utf8'))
def data(d): return f'{d.day}{"º" if d.day == 1 else ""} de {MES[d.month-1]} de {d.year}'
def secao(p): x = p.strip('/').split('/'); return NOME.get(x[0], 'Outras páginas') if len(x) > 1 else 'Páginas de serviço e de entrada'
def fotografia():
    pag = {e['p']: [(e['l'].get('pt') or ['?'])[0], sum(1 for l in ('pt', 'en', 'es', 'fr') if e['l'].get(l))] for e in J('v1/busca/indice.json')['itens']}
    n = {}
    def conta(nome, f):
        try: n[nome] = f()
        except Exception as e: print('sem', nome, e)
    conta('Notas do Plantão WAS', lambda: len(J('v1/plantao/notas.json')['notas']))
    conta('Assuntos ativos no Radar', lambda: len(J('v1/radar/radar-dados.json')['ativos']))
    conta('Fatos na Memória do Radar', lambda: len(J('v1/radar/radar-dados.json')['memoria']))
    conta('Recordes e extremos', lambda: len(J('v1/recordes/recordes-dados.json')['r']))
    conta('Fatos do Neste dia na aventura', lambda: len(J('v1/neste-dia/neste-dia-dados.json')['fatos']))
    def filmes():
        c = re.search(r"'/content/film-library': \['[^']*', '/([^']*)'", open('worker/corpos.js').read())[1]; return open(c + 'pt.html').read().count('<article')
    conta('Filmes, séries e vídeos', filmes)
    def lives():
        fs = sorted((x for x in os.listdir('v1/lives') if re.match(r'lives-[\d.]+\.json$', x)), key=lambda x: [int(a) for a in re.findall(r'\d+', x)]); d = J('v1/lives/' + fs[-1]); return len(d if isinstance(d, list) else d.get('lives') or d.get('itens') or next(v for v in d.values() if isinstance(v, list)))
    conta('WAS Lives', lives)
    conta('Fatos na Linha do tempo', lambda: len(J('v1/linha-do-tempo/linha-do-tempo-dados.json')['itens']))
    def ultimo(pasta, re_): return pasta + sorted((x for x in os.listdir(pasta) if re.match(re_, x)), key=lambda x: [int(a) for a in re.findall(r'\d+', x)])[-1]
    conta('Desenhos e ilustrações', lambda: open(ultimo('v1/acervo/desenhos/', r'corpo-[\d.]+-pt\.html$')).read().count('<article'))
    conta('Mapas históricos', lambda: len(J('v1/acervo/mapas.json')['mapas']))
    conta('Alertas em vigor no Alerta WAS', lambda: len(J('v1/alerta/alertas.json')['itens']))
    conta('Países e territórios em Resgate e emergência', lambda: len(J('v1/emergencia/paises-4.json')['paises']))
    return {'paginas': pag, 'numeros': n}
def anterior(d, ate=None):
    fs = sorted(x[:-5] for x in os.listdir(F)) if os.path.isdir(F) else []; fs = [x for x in fs if x < (ate or d)]; return fs[-1] if fs else None
def lista(ps, pag):
    g = collections.defaultdict(list)
    for p in sorted(ps): g[secao(p)].append(f'- [{pag[p][0]}]({S}{p})')
    return '\n\n'.join(f'**{k}** ({len(v)})\n' + '\n'.join(v) for k, v in sorted(g.items(), key=lambda x: -len(x[1])))
def totais(f):
    c = collections.Counter(secao(p) for p in f['paginas']); l = ['| O quê | Quantos |', '|---|---:|'] + [f'| {k} | {v} |' for k, v in c.most_common()] + [f'| {k} | {v} |' for k, v in f['numeros'].items()]
    return '\n'.join(l)
def compara(a, b, titulo, sub):
    A, B2 = a['paginas'], b['paginas']; ent, sai = set(B2) - set(A), set(A) - set(B2); mud = [p for p in set(A) & set(B2) if A[p][0] != B2[p][0]]
    t = [f'# {titulo}', sub, f'\n**{len(ent)} páginas novas · {len(mud)} com título novo · {len(sai)} saíram · {len(B2)} no total** (cada página em até 4 línguas)']
    num = [f'- {k}: {v} ({v - a["numeros"].get(k, v):+d})' for k, v in b['numeros'].items() if v != a['numeros'].get(k, v)]
    if num: t += ['\n## Números que mudaram', '\n'.join(num)]
    if ent: t += ['\n## Entrou', lista(ent, B2)]
    if mud: t += ['\n## Título mudou', lista(mud, B2)]
    if sai: t += ['\n## Saiu', lista(sai, A)]
    if not (ent or mud or sai or num): t.append('\nNenhuma mudança nas páginas públicas.')
    return '\n'.join(t)
def trabalho(d0, d1):
    x = subprocess.run(['git', 'log', f'--since={d0}T00:00:00-03:00', f'--until={d1}T23:59:59-03:00', '--no-merges', '--format=%an%x09%s'], capture_output=True, text=True).stdout.splitlines()
    m = [l.split('\t', 1)[1] for l in x if '\t' in l and not re.match(r'(WAS |github-actions|.*bot)', l)]; return list(dict.fromkeys(m))
def escondido():
    return '| Tipo | O quê | O que falta |\n|---|---|---|\n' + '\n'.join('| ' + ' | '.join(i) + ' |' for i in J('ferramentas/diario/escondidos.json')['itens'])
if __name__ == '__main__':
    m = sys.argv[1]; hoje = (dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))).date().isoformat()
    for x in (F, B + 'dias', B + 'relatorios'): os.makedirs(x, exist_ok=True)
    if m == 'dia':
        d = sys.argv[2] if len(sys.argv) > 2 else hoje; f = fotografia(); json.dump(f, open(F + d + '.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
        D = dt.date.fromisoformat(d); a = anterior(d); tr = trabalho(d, d)
        t = compara(J(F + a + '.json'), f, f'Diário do portal: {data(D)}', f'Comparado com {data(dt.date.fromisoformat(a))}.') if a else f'# Diário do portal: {data(D)}\nPrimeiro dia: a fotografia do lançamento. Ver `{B}relatorios/lancamento-2026-12-31.md`.\n\n' + totais(f)
        if tr: t += f'\n\n## Trabalho do dia ({len(tr)} registros)\n' + '\n'.join('- ' + x for x in tr)
        open(B + 'dias/' + d + '.md', 'w', encoding='utf8').write(t + '\n'); print(t[:600])
    elif m == 'periodo':
        tipo = sys.argv[2]; D = dt.date.fromisoformat(sys.argv[3] if len(sys.argv) > 3 else hoje)
        ini = {'semana': D - dt.timedelta(days=6), 'mes': D.replace(day=1), 'trimestre': D.replace(month=(D.month - 1) // 3 * 3 + 1, day=1), 'ano': D.replace(month=1, day=1)}[tipo]
        fim = sorted(x[:-5] for x in os.listdir(F) if x[:-5] <= D.isoformat())[-1]; a = anterior(fim, ini.isoformat()) or sorted(os.listdir(F))[0][:-5]
        nome = {'semana': 'semanal', 'mes': 'mensal', 'trimestre': 'trimestral', 'ano': 'anual'}[tipo]; f = J(F + fim + '.json'); tr = trabalho(ini.isoformat(), D.isoformat())
        t = compara(J(F + a + '.json'), f, f'Relatório {nome} do portal', f'De {data(ini)} a {data(D)}.') + '\n\n## Tudo o que há no portal\n' + totais(f) + '\n\n## Escondido, a caminho de sair\n' + escondido() + f'\n\n## Trabalho do período\n{len(tr)} registros; a lista está nos diários de cada dia.\n'
        p = f'{B}relatorios/{nome}-{D.isoformat()}.md'; open(p, 'w', encoding='utf8').write(t); print(p); print(t[:500])
