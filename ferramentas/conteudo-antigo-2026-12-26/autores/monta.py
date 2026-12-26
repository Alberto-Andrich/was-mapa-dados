"""Monta as filas e o MUDANCAS.md do lote 7. Uso: python3 -B monta.py [ids.json]
ids.json (opcional): {"slug-do-autor": "id", ..., "ficha-alvanir": "id"}. Com ele, os itens sem número entram nas filas.
Texto atual: backup cru do CMS para 5 autores (mais as 6 trocas gravadas hoje); índice da busca para os outros."""
import gzip, hashlib, json, os, sys
from trocas import T, FICHA, S, C
R = '/home/claude/was-mapa-dados/'; A = os.path.dirname(os.path.abspath(__file__)) + '/'; F = R + 'ferramentas/cms/fila/'
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
IDS = {'al-andrich': '64deae264b5dc28b3180477b', 'alexandre-socci': '64deae264b5dc28b31804756', 'arthur-simoes': '64deae264b5dc28b3180471c',
 'roy-rudnick-e-michelle-weiss': '64deae264b5dc28b318046e3', 'valter-patrial': '64deae264b5dc28b3180476e', 'varios-fotografos': '64deae264b5dc28b3180468e',
 'pedro-hauck': '64deae264b5dc28b3180473e', 'alvanir-jornada-oliveira': '64deae264b5dc28b31804738', 'tatiana-zanardi': '64deae264b5dc28b318047b0'}
if len(sys.argv) > 1: IDS.update(json.load(open(sys.argv[1])))
h = lambda v: hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
atual, cru = {}, set()
for it in json.load(open(R + 'v1/busca/indice.json'))['itens']:
    if it['p'].startswith('/autores/'):
        for l, v in it['l'].items(): atual[it['p'][9:], l] = {'name': v[0].rsplit(' | ', 1)[0], S: v[1]}
    if it['p'] == '/staff/alvanir-jornada-oliveira': ficha = {l: v[1] for l, v in it['l'].items()}
indice = {k: dict(v) for k, v in atual.items()}
for x in json.load(gzip.open(R + 'backup-webflow/cms-gravar/autores-leitura-2026-12-26-1230.json.gz', 'rt')):
    l = next(k for k, v in LOC.items() if v == x['cmsLocaleId']); f = x['fieldData']; atual[f['slug'], l] = {'name': f['name'], S: f[S]}; cru.add(f['slug'])
for x in json.load(open(F + 'autores-a-revisao-2026-12-26.json'))['itens']: atual[x['slug'], x['lingua']].update(x['fieldData'])
for k in atual:  # o índice das 14h11 já tem as trocas de hoje: tem de bater com o cru
    for c in ('name', S): assert ' '.join(atual[k][c].split(' ')).replace('\n', ' ') == indice[k][c].replace('\n', ' '), (k, c)
itens = {}
for (s, l, c), ts in T.items():
    a = d = atual[s, l][c]
    for x, y, _ in ts:
        assert d.count(x) == 1, (s, l, x, d.count(x)); d = d.replace(x, y)
    assert d != a and '—' not in d and (c == 'name' or len(d) <= 400), (s, l, len(d))
    i = itens.setdefault((s, l), {'id': IDS.get(s), 'cmsLocaleId': LOC[l], 'slug': s, 'lingua': l, 'antes_sha256': {}, 'fieldData': {}})
    i['antes_sha256'][c] = h(a); i['fieldData'][c] = d
AV = ' SÓ COM SEGUNDA LEITURA. gravar.py em teste, depois ferramentas/uma-foto/confere_trava.py; gravar só com PODE GRAVAR.'
def grava(p, col, av, its): json.dump({'colecao': col, 'aviso': av, 'itens': its}, open(p, 'w'), ensure_ascii=False, indent=1); print(os.path.basename(p), len(its))
com = [i for i in itens.values() if i['id']]; sem = [i for i in itens.values() if not i['id']]
grava(F + 'autores-lote7-2026-12-26.json', '64deae254b5dc28b318043d1', 'Lote 7, autores.' + AV, com)
grava(A + 'autores-SEM-ID.json', '64deae254b5dc28b318043d1', 'NÃO RODAR: faltam os ids. Rodar monta.py com ids.json.', sem)
fi = []
for l in LOC:
    n = len(FICHA[l]); assert 150 <= n <= 200 and FICHA[l] != ficha[l], (l, n); print('ficha', l, n)
    fi.append({'id': IDS.get('ficha-alvanir'), 'cmsLocaleId': LOC[l], 'slug': 'alvanir-jornada-oliveira', 'lingua': l, 'antes_sha256': {C: h(ficha[l])}, 'fieldData': {C: FICHA[l]}})
if IDS.get('ficha-alvanir'): grava(F + 'alvanir-ficha-2026-12-26.json', '64deae254b5dc28b318042a4', 'Ficha de Alvanir.' + AV, fi)
else: grava(A + 'alvanir-ficha-SEM-ID.json', '64deae254b5dc28b318042a4', 'NÃO RODAR: falta o id. Rodar monta.py com ids.json.', fi)
m = ['# Lote 7, autores: antes e depois (26/12/2026)', 'Gerado por `monta.py`. Nada foi gravado. **Falta a segunda leitura.** Campo `sobre-o-autor`, salvo onde está escrito `name`.', '']
u = None
for (s, l), i in itens.items():
    if s != u: m += [f'## {s}' + ('' if i['id'] else ' (sem id: fora da fila)'), 'Texto atual: ' + ('cópia crua do CMS' if s in cru else 'índice da busca, 26/12, 14h11 UTC'), '']; u = s
    for c in i['fieldData']:
        m += [f'### {l}, `{c}` ({len(i["fieldData"][c])} letras)', '| Antes | Depois | Motivo |', '|---|---|---|'] + ['| ' + ' | '.join(t) + ' |' for t in T[s, l, c]]
        m += ['', '**Fica:** ' + i['fieldData'][c].replace('\n', ' / '), '']
m += ['## Ficha de equipe: /staff/alvanir-jornada-oliveira (sem id)' if not IDS.get('ficha-alvanir') else '## Ficha de equipe: /staff/alvanir-jornada-oliveira', 'Campo `apresentacao-curta`. **Antes, igual nas 4 línguas:** ' + ficha['pt'], '']
m += [f'- **{l}** ({len(FICHA[l])}): {FICHA[l]}' for l in LOC]
m += ['', '## Sem mudança', 'Lidos nas 4 línguas e deixados como estão: ' + ', '.join(sorted({k[0] for k in atual} - {k[0] for k in itens})) + '. Nos outros autores, a língua que não aparece acima também foi lida e ficou igual.', '', '## Fontes das trocas de fato',
 '- **Sanner Moraes:** [Tribuna de Minas, 15/7/2019](https://tribunademinas.com.br/noticias/esportes/15-07-2019/juiz-foranos-quebram-recordes-sul-americanos-de-saltos-noturnos-em-24-horas.html?amp=1): 111 saltos em 24 horas, acima da marca de 107. A página não diz de quem era a marca de 107.',
 '- **Beto Pandiani:** [Catsailing News](https://www.catsailingnews.com/?p=4131): primeira viagem em 1994. [BandNews FM, 2025](https://www.band.com.br/bandnews-fm/noticias/velejar-saude-preparo-e-estilo-de-vida-no-bandnews-202509201717): 30 anos de travessias. Lidos só pelo resumo da busca.']
open(A + 'MUDANCAS.md', 'w').write('\n'.join(m) + '\n')
print('autores:', len({k[0] for k in itens}), 'itens:', len(itens))
