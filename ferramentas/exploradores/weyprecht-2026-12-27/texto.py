"""Grava texto.md: tudo o que o leitor vê, nas 4 línguas. Uso, na raiz: python3 -B ferramentas/exploradores/weyprecht-2026-12-27/texto.py"""
import os, sys
sys.dont_write_bytecode = True
B = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [B, os.path.dirname(B)]
from weyprecht import P; import gerar; G = gerar.LB; t = gerar.t
o = ['# Karl Weyprecht: texto completo para leitura (27/12/2026)', '', 'Gerado por `texto.py`. Não editar aqui: mudar em `weyprecht.py`. Ordem: português, inglês, espanhol, francês.']
for l, nome in zip(('pt', 'en', 'es', 'fr'), ('PORTUGUÊS', 'ENGLISH', 'ESPAÑOL', 'FRANÇAIS')):
    b = G[l]; n = t(P['nome_curto'], l); lk = lambda s: __import__('re').sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', r'[\1](\2)', s)
    o += ['', '---', '', f'# {nome}', '', '**' + P['nome'] + '** · ' + t(P['kicker'], l), '', '> ' + t(P['resumo'], l), '', 'SEO: ' + t(P['seo_t'], l) + ' / ' + t(P['seo_d'], l), '', lk(t(P['lead'], l)), '']
    o += [f'- **{a}:** {t(f, l)}' for a, f in zip(b['f'], P['fatos'])] + ['', '*' + t(P['foto']['cap'], l) + '*']
    for s in P['secoes']:
        o += ['', '## ' + t(s['h2'], l)] + sum([['', lk(x)] for x in t(s['ps'], l)], [])
        if s.get('foto'): o += ['', '*' + t(P['foto2']['cap'], l) + '*']
        if s.get('stats'): o += [''] + [f'- **{t(x, l)}** {t(y, l)}' for x, y in P['stats']]
    o += ['', '## ' + b['cert'], '', b['certi'].format(n=n)]
    for i, k in enumerate(('confirmado', 'nao', 'espec')): o += ['', '**' + b['cc'][i] + '**', ''] + ['- ' + x for x in t(P['certezas'][k], l)]
    m = P['mapa']; o += ['', '## ' + t(m['h2'], l), '', t(m['txt'], l), '', '*' + t(m['cap'], l) + '*', '', '## ' + b['feitos'].format(n=n), ''] + [f'- **{t(x, l)}:** {t(y, l)}' for x, y in P['feitos']]
    o += ['', '## ' + b['tl'], ''] + [f'- **{t(x, l)}** {t(y, l)}' for x, y in P['tl']] + ['', '## ' + b['leg'].format(n=n)] + sum([['', lk(x)] for x in t(P['legado'], l)], [])
    o += ['', '**' + b['por'].format(ele=b['ele']['m']) + '**', '', t(P['porque'], l), '', ' · '.join(f'[{t(x, l)}]({u})' for x, u in P['botoes']), '', '## ' + b['cred'], '', t(P['fontes'], l)] + ['', *['- ' + t(c['txt'], l) for c in P['creditos']]]
open(B + '/texto.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('texto.md', len(o), 'linhas')
