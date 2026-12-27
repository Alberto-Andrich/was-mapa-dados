"""Radar WAS: corais em 2027 e Reserva Natural Marinha Rei Dom Carlos (27/12/2026). Não usa rede, git nem CMS.
  python3 -B radar.py              -> itens-novos.json (textos e campos), radar-dados-novo.json, radar-fr-novo.json e as conferências
  python3 -B radar.py ID1 ID2      -> também a fila ferramentas/cms/fila/radar-corais-dom-carlos-1.json (ID1 = corais, ID2 = reserva)
Os itens nascem vazios pelo MCP (nome e slug, 4 línguas, rascunho); a fila põe o resto. Ver ../LEIA.md. Os textos estão em textos.py."""
import json, os, re, sys
sys.dont_write_bytecode = True
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..')); sys.path.insert(0, A)
from textos import T, CORAIS, RESERVA
LG = ('pt', 'en', 'es', 'fr')
LOC = dict(pt='64deae2f4b5dc28b318084c2', en='6b084c5316d65d07bf2c66dc', es='6b084c5316d65d07bf2c66dd', fr='6b0db0cbbd280a2da6c9d11f')
SINAL = dict(pos='eff15fe85c319262563189b16df0716d', neg='8c633c5e4c387d9f6774bad1c7d54f8a')
INT = {2: 'deb90cc4c7c54806556fd097400f96a0', 3: 'adaedc97f1d011b7e1f47358a4b304e0'}
MENSAL = '1ebce80c783fd8fc66f6321486411946'; ATIVO = 'dc66e6b7a261b772abab454c36f35822'; ICONE = '6b0982c191196591e3f6112c'
NB = '\xa0'
def frances(h):  # espaço que não quebra antes de : ; ? ! % » e depois de «, só fora das etiquetas
    return ''.join(x if x.startswith('<') else re.sub(r' (?=[:;?!%»])', NB, x).replace('« ', '«' + NB) for x in re.split(r'(<[^>]+>)', h))

def corpo(p, n):
    l = LG[n]; t = lambda k: T[k][n]; pre = '/fr' if l == 'fr' else ''
    def fig(f, classe, ab):
        ss = f' srcset="{f["srcset"]}" sizes="(max-width: 1380px) 100vw, 1380px"' if f.get('srcset') else ''
        return (f'<figure class="{classe}"><img src="{f["arq"]}"{ss} width="{f["w"]}" height="{f["h"]}" alt="{f["alt"][n]}" class="dw-img" ' + ('fetchpriority="high"' if ab else 'loading="lazy"') +
                f'><figcaption class="dw-cap">{f["leg"][n]} {t("foto")}{f["autor"]}, {t("via")} <a href="{f["url"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')
    bt = lambda b: '<div class="dw-btns">' + ''.join(f'<a href="{pre}{u}" class="dw-btn">{x[n]}</a>' for u, x in b) + '</div>'
    o = ['<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">', fig(p['foto'], 'dw-fig rd-abertura', True),
         f'<div class="dw-kicker">{t("marca")} · {p["ch"][n]}</div><p class="dw-lead">{p["lead"][n]}</p><div class="dw-grid2"><div>', ''.join(f'<p class="dw-p">{x}</p>' for x in p['abre'][n]),
         f'</div><div><h3 class="dw-h3">{t("h3")}</h3><div class="dw-facts">', ''.join(f'<div class="dw-fact-l">{a}</div><div class="dw-fact-v">{b}</div>' for a, b in p['fatos'][n]), '</div></div></div><div class="dw-nav">',
         ''.join(f'<a href="#{s["id"]}" class="dw-nav-a">{s["h"][n]}</a>' for s in p['secoes']), f'<a href="#fontes" class="dw-nav-a">{t("fontes")}</a></div></div></section>']
    for s in p['secoes']:
        o.append(f'<section id="{s["id"]}" class="{"ds-sec-alt" if s["alt"] else "dw-section"}"><div class="dw-wrap"><h2 class="dw-h2">{s["h"][n]}</h2>')
        for a, b in (s['ps'][n] if 'ps' in s else ()): o.append(f'<p class="dw-p">{"<strong>" + a + "</strong> " if a else ""}{b}</p>')
        if 'li' in s: o.append('<ul class="ds-list">' + ''.join(f'<li class="ds-li">{x}</li>' for x in s['li'][n] + (t('confirme'),)) + '</ul>')
        if 'fig' in s: o.append(fig(s['fig'], 'dw-fig', False))
        if 'bt' in s: o.append(bt(s['bt']))
        o.append('</div></section>')
    o.append(f'<section id="fontes" class="{"dw-section" if p["secoes"][-1]["alt"] else "ds-sec-alt"}"><div class="dw-wrap"><h2 class="dw-h2">{t("fontes")}</h2><p class="dw-p">{t("data")}</p>' +
             ''.join(f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{x[n]}</a></p>' for u, x in p['fontes']) + f'<p class="dw-small">{t("fotos")}</p>' +
             bt((('/radar', T['todo']), ('/contact/mailing-list', T['news']))) + '</div></section></div>')
    h = ''.join(o); return frances(h) if l == 'fr' else h

def campos(p, n):
    t = lambda k: T[k][n]; d = lambda x: x + 'T12:00:00.000Z'; f = frances if n == 3 else (lambda x: x)
    return {'name': f(p['nome'][n]), 'slug': p['slug'], 'chapeu': f'{t("marca")} · {p["ch"][n]}', 'resumo': f(p['resumo'][n]), 'titulo-seo': f(f'{p["seo"][n]} | {t("marca")}'), 'descricao-seo': f(p['desc'][n]),
            'credito-da-foto-principal': f(f'{t("foto")}{p["foto"]["autor"]}, {t("via")} Wikimedia Commons'), 'foto-principal': {'url': p['foto']['arq'], 'alt': p['foto']['alt'][n]}, 'publicado-em': d(p['pub']), 'atualizado-em': d(p['pub']),
            'revisar-ate': d(p['rev']), 'situacao': ATIVO, 'sinal': SINAL[p['s']], 'intensidade': INT[p['i']], 'ritmo-de-atualizacao': MENSAL, 'icone-do-cabecalho': ICONE, 'corpo': corpo(p, n)}

def fnv(s):
    h = 0x811c9dc5
    for c in s: h = ((h ^ ord(c)) * 0x01000193) & 0xffffffff
    return f'{h:08x}'

def main():
    ids = sys.argv[1:]; assert len(ids) in (0, 2) and all(re.fullmatch('[0-9a-f]{24}', x) for x in ids), 'dê os 2 ids, corais e reserva'
    P = (CORAIS, RESERVA); idx = json.load(open(R + '/v1/busca/indice.json', encoding='utf-8')); existe = {i['p'] for i in idx['itens']}
    for p in P:  # conferências
        m = []
        for n, l in enumerate(LG):
            c = corpo(p, n); f = campos(p, n); m.append(len(re.sub(r'<[^>]+>', ' ', c).split()))
            for tag in ('div', 'section', 'p', 'a', 'ul', 'li', 'figure', 'figcaption', 'h2', 'h3', 'strong'): assert len(re.findall(f'<{tag}[ >]', c)) == c.count(f'</{tag}>'), (p['slug'], l, tag)
            for u in set(re.findall(r'href="(/[^"]+)"', c)): assert re.sub('^/fr', '', u) in existe or u.endswith(('/radar', '/mailing-list')), u
            for a in re.findall(r'href="#([^"]+)"', c): assert f'id="{a}"' in c
            assert '—' not in c and 'None' not in c, l
            assert len(f['titulo-seo']) <= 70, f['titulo-seo']
            assert len(f['descricao-seo']) <= 190, (l, len(f['descricao-seo']))
            for u in re.findall(r'v1/(leves[^ "]+webp)', c): assert os.path.exists(f'{R}/v1/{u}'), u
        print(p['slug'], 'palavras', dict(zip(LG, m)), 'fontes', len(p['fontes']))
    json.dump({'colecao': '6b0980a99af63138cccd2430', 'itens': [{'slug': p['slug'], 'locales': {l: {'cmsLocaleId': LOC[l], 'fieldData': campos(p, n)} for n, l in enumerate(LG)}} for p in P]}, open(A + '/itens-novos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    D = json.load(open(R + '/v1/radar/radar-dados.json', encoding='utf-8')); F = json.load(open(R + '/v1/radar/radar-fr.json', encoding='utf-8'))
    assert not {p['slug'] for p in P} & {a.get('slug') for a in D['ativos']}, 'já estão em radar-dados.json'
    assert all(fnv(a['t'][0]) in F['t'] for a in D['ativos']), 'a chave do francês mudou de fórmula'
    for p in P:
        D['ativos'].append({'k': 'radar', 'slug': p['slug'], 's': p['s'], 'i': p['i'], 'r': p['r'], 'pub': p['pub'], 'atu': p['atu'], 'ch': list(p['ch'][:3]), 't': list(p['nome'][:3]), 'x': list(p['resumo'][:3]), 'img': p['foto']['arq'].replace('-1600.', '-800.')})
        F['t'][fnv(p['nome'][0])] = [p['ch'][3], frances(p['nome'][3]), frances(p['resumo'][3]), '']
    for x, y in ((D, 'radar-dados-novo.json'), (F, 'radar-fr-novo.json')): json.dump(x, open(f'{A}/{y}', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if ids:
        it = [{'id': i, 'cmsLocaleId': LOC[l], 'slug': p['slug'], 'lingua': l, 'fieldData': campos(p, n)} for i, p in zip(ids, P) for n, l in enumerate(LG)]
        json.dump({'colecao': '6b0980a99af63138cccd2430', 'aviso': 'Radar: corais 2027 e Reserva Natural Marinha Rei Dom Carlos, aprovados em 27/12/2026, 16h32. Os itens já precisam existir nas 4 línguas.', 'itens': it}, open(R + '/ferramentas/cms/fila/radar-corais-dom-carlos-1.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('fila pronta:', len(it), 'itens-língua')
if __name__ == '__main__': main()
