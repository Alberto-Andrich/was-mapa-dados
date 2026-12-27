"""Monta as filas avisos-lugar-certo-NN.json a partir de base.json (python3 -B base.py) e dos textos t_*.py. Uso: python3 -B monta.py [NN ...]
Cada guia, nas 4 línguas, só recebe acréscimos: 'nota' (caixa na abertura), 'par' (parágrafo no fim de Situação atual), 'seg' (item ou cartão no fim de Segurança), 'troca' (trecho corrigido), 'fontes' (linhas em Fontes e créditos).
Trava: antes_sha256 do corpo inteiro (e de atualizado-em, quando a cópia traz), igual à do comum.py; confere_trava.py recusa se o CMS mudou."""
import html, importlib, json, os, re, sys
sys.dont_write_bytecode = True
from base import A, R, COL, LS, LOC, h
b = json.load(open(A + '/base.json'))
HOJE = '2026-12-26T12:00:00.000Z'
DATA = dict(zip(LS, ['Outros riscos do lugar conferidos em 26 de dezembro de 2026.', 'Other local risks checked on 26 December 2026.', 'Otros riesgos del lugar verificados el 26 de diciembre de 2026.', 'Autres risques sur place vérifiés le 26 décembre 2026.']))
def q4(s):
    v = [x.strip() for x in s.strip().split('\n') if x.strip()]; assert len(v) == 4, v; return dict(zip(LS, v))
def ajusta(s, l, c):
    if l == 'fr' and '\u00a0:' in c: s = re.sub(r' (?=[:;?!%»])|(?<=«) |(?<=\d) (?=\d{3}\b)', '\u00a0', s)
    if l == 'en' and re.search(r'\bmeters\b', c) and not re.search(r'\bmetres\b', c): s = re.sub(r'\b(kilo)?metres\b', lambda m: (m[1] or '') + 'meters', s); s = s.replace('centre', 'center').replace('harbour', 'harbor').replace('sulphur', 'sulfur').replace('Sulphur', 'Sulfur')
    if '<div class=' not in c.replace("<div class='", ''): s = re.sub(r'<[^>]+>', lambda m: m[0].replace('"', "'"), s)
    return s
def secao(c, rx):
    """(início, fim) da seção cujo h2 bate com rx"""
    m = [m for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>', c) if re.search(rx, m[1])]; assert len(m) == 1, (rx, [x[1] for x in m])
    f = [x for x in (c.find('</section>', m[0].end()), c.find('<h2', m[0].end())) if x > 0]; return m[0].start(), min(f)
SEG = r'^(Dicas de segurança|Segurança|Safety|Safety tips|Seguridad|Consejos de seguridad|Sécurité|Conseils de sécurité)$'
SIT = r'^(Situação atual|Current situation|Situación actual|Situation actuelle)$'
def unico(c, i, p, minimo=60):
    """trecho que termina em p e só existe uma vez no corpo"""
    k = minimo
    while c.count(c[p - k:p]) != 1: k += 20; assert p - k > i - 400
    while c[p - k] not in '<' : k += 1
    return c[p - k:p]
def monta(g, t, l):
    c = b[g]['l'][l]['corpo']; tr = []; aj = lambda s: ajusta(s, l, c)
    for a, d in (t.get('troca') or {}).get(l, []): tr.append((aj(a) if a not in c else a, aj(d)))
    if t.get('nota'):
        m = re.search(r'<div class=(["\'])dw-kicker\1>.*?</div>', c); a = m[0]; assert c.count(a) == 1; tr.append((a, a + aj('<div class="ds-note">' + t['nota'][l] + '</div>')))
    if t.get('par'):
        i, f = secao(c, SIT); p = c.rfind('</p>', i, f) + 4; assert p > i; a = unico(c, i, p); tr.append((a, a + aj('<p class="dw-p">' + t['par'][l] + '</p>')))
    if t.get('seg'):
        i, f = secao(c, SEG); s = c[i:f]; cart = re.search(r'dw-card-h', s)
        if cart:
            marca = '</p></div></div>'; p = i + s.rindex(marca) + len(marca)
            novo = ''.join(f'<div class="ds-card"><div class="ds-card-body"><h3 class="dw-card-h">{x[0][l]}</h3><p class="dw-card-p">{x[1][l]}</p></div></div>' for x in t['seg'])
        else:
            p = i + s.rindex('</li>') + 5; novo = ''.join(f'<li class="ds-li">{x[1][l]}</li>' for x in t['seg'])
        a = unico(c, i, p); tr.append((a, a + aj(novo)))
    k = [m for m in re.finditer(r'<h2[^>]*>[^<]*</h2>', c)][-1].start(); assert re.search('ontes|ources|uentes', c[k:k + 60]), c[k:k + 60]
    p = re.search(r'<p class=.dw-p.>.*?</p>', c[k:])[0]; assert c.count(p) == 1; d = p[:-4] + ' ' + aj(DATA[l] if not t.get('data') else t['data'][l]) + '</p>'; tr.append((p, d))
    fs = ''.join(f'<p class="dw-small"><a href="{html.escape(u)}" class="dw-link" target="_blank" rel="noopener">{x[l]}</a></p>' for u, x in t.get('fontes') or [] if html.escape(u) not in c and u not in c)
    if fs:
        # as fontes de um guia já trocado (troca) não entram: usa a última linha de link que não foi mexida
        u = [x for x in re.findall(r'<p class=.dw-small.>\s*<a [^>]*>[^<]*</a>\s*</p>', c[k:]) if c.count(x) == 1 and not any(z[0] in x for z in tr)][-1]; tr.append((u, u + aj(fs)))
    n = c
    for a, d in tr: assert n.count(a) == 1, (g, l, n.count(a), a[:80]); n = n.replace(a, d)
    at = b[g]['l'][l]['at']; it = {'id': b[g]['id'], 'cmsLocaleId': LOC[l], 'slug': g, 'lingua': l, 'base': b[g]['l'][l]['fonte'], 'antes_sha256': {'corpo': h(c), **({'atualizado-em': h(at)} if at else {})},
          'fieldData': {'atualizado-em': HOJE}, 'trocas': [{'antes': a, 'depois': d} for a, d in tr]}
    return it, n
def filas():
    import glob; o = {}
    for f in sorted(glob.glob(A + '/t_*.py')):
        m = importlib.import_module(os.path.basename(f)[:-3]); o.update(m.FILAS)
    return o
if __name__ == '__main__':
    F = filas()
    for n in sys.argv[1:] or sorted(F):
        its = [monta(g, t, l)[0] for g, t in F[n].items() for l in LS]; assert len(its) <= 40
        json.dump({'colecao': COL, 'aviso': 'Aviso de viagem e de risco no lugar certo (26/12/2026). SEM SEGUNDA LEITURA: não gravar antes dela. Depois: gravar.py em teste; python3 -B ferramentas/releitura-guias/avisos-2026-12-26/base.py <cópia do teste> e monta.py se algum corpo mudou; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': its}, open(f'{R}/ferramentas/cms/fila/avisos-lugar-certo-{n}.json', 'w'), ensure_ascii=False, indent=1)
        print(n, len(its), 'itens', ' '.join(F[n]))
