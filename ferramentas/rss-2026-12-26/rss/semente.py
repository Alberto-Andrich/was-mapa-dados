#!/usr/bin/env python3
"""Semente das datas do RSS. Já rodou uma vez (26/12/2026); não faz parte da rotina. Uso, na raiz do repo: python3 -I <este arquivo> <saida datas.json>
Só entra data com registro escrito: (a) campo "publicado-em" do CMS, nos backups e nas filas, ou (b) linha de página nova em ENTRADAS-NO-SITE.md.
Vale a mais antiga das duas. Conferência: o número do item no Webflow guarda a hora em que ele foi criado; data de publicação anterior à criação (mais de 1 dia) é recusada.
O resto das páginas entra com d = null: conhecida, sem data confiável, fora do RSS."""
import collections, datetime as D, glob, gzip, json, re, sys
COL = {'6b0837c81c01a8c7356ac72e': 'destinations', '6b0837c0a87db1ef502abe95': 'explorers', '64deae254b5dc28b318043cd': 'galerias', '6b0a4414927d38441aee179b': 'mishaps',
       '6b0aca1b35836e83e4c4dfc8': 'accidental-discoveries', '6b11bc15e113e6af2fe53f4d': 'films', '6b1914422cd4eee437582df2': 'historic-expeditions', '6b2dbfd092479ff5b0b93380': 'news-features', '6b0980a99af63138cccd2430': 'radar'}
idx = {e['p'] for e in json.load(open('v1/busca/indice.json'))['itens']}
porslug = collections.defaultdict(list)
for p in idx:
    if p.count('/') == 2: porslug[p.split('/')[2]].append(p)
cms, criado = collections.defaultdict(set), {}
def walk(o, col, arq):
    if isinstance(o, dict):
        col = o.get('colecao') or o.get('collectionId') or col
        f = o.get('fieldData')
        if isinstance(f, dict):
            s = f.get('slug') or o.get('slug')
            if s:
                p = '/%s/%s' % (COL[col], s) if col in COL else (porslug[s][0] if len(porslug[s]) == 1 else None)
                if p in idx:
                    if re.fullmatch('[0-9a-f]{24}', str(o.get('id'))): criado.setdefault(p, set()).add(D.datetime.fromtimestamp(int(o['id'][:8], 16), D.timezone.utc))
                    if f.get('publicado-em'): cms[p].add(f['publicado-em'])
        for v in o.values(): walk(v, col, arq)
    elif isinstance(o, list):
        for v in o: walk(v, col, arq)
for a in sorted(glob.glob('backup-webflow/**/*.json*', recursive=True) + glob.glob('ferramentas/**/*.json', recursive=True)):
    try: walk(json.loads((gzip.open(a).read() if a.endswith('.gz') else open(a, 'rb').read())), None, a)
    except Exception: pass
def dt(s):
    s = s.replace('Z', '+00:00'); d = D.datetime.fromisoformat(s); return d if d.tzinfo else d.replace(tzinfo=D.timezone.utc)
log = collections.defaultdict(set); ano = 2026; velho = False
for l in open('ENTRADAS-NO-SITE.md', encoding='utf-8'):
    if l.startswith('## '): velho = 'antes do índice' in l  # essa seção é um levantamento, não um registro do dia
    m = re.match(r'- (?:(\d\d)/(\d\d)(?:/2026)?|2026-(\d\d)-(\d\d))(?: \d\dh\d\d)? · [^·]+ · [^·]+ · (/[a-z-]+/[a-z0-9-]+)(?: \([^)]*\))? · (alimenta:|perfil novo|guia novo)', l)
    if m:
        d, me = (m[1], m[2]) if m[1] else (m[4], m[3])
        if velho and (me, d) <= ('12', '05'): continue  # linhas novas também foram parar embaixo desse título; só o levantamento fica de fora
        if m[5] in idx: log[m[5]].add('%d-%s-%sT12:00:00+00:00' % (ano, me, d))
# reportagens: o endereço mudou de /mundo-was/ para /world/ em dezembro; uma a uma, com a linha do registro
MAO = {'/world/continents': '2026-12-13', '/world/calculated-risk': '2026-12-06', '/world/weather': '2026-12-06', '/world/adventure-in-education': '2026-12-05',
       '/world/auroras': '2026-12-15', '/world/astrophotography': '2026-12-15', '/world/science-ships': '2026-12-19', '/galerias/astrofotografia': '2026-12-15',
       '/historic-expeditions/apollo-10': '2026-12-18', '/historic-expeditions/artemis-ii': '2026-12-18', '/historic-expeditions/sodebo': '2026-12-18', '/news-features/saqqara-khaemwaset': '2026-12-24'}
for p, d in MAO.items(): assert p in idx, p; log[p].add(d + 'T12:00:00+00:00')
out, rec, dif, tarde = {}, [], [], []
for p in sorted(idx):
    a, b = [dt(x) for x in cms.get(p, ())], [dt(x) for x in log.get(p, ())]
    t = sorted([(x, 'cms') for x in a] + [(x, 'registro') for x in b])
    if t and p in criado:
        c = max(criado[p]) if p.startswith('/destinations') else min(criado[p]); bons = [x for x in t if x[0] >= c - D.timedelta(days=1)]
        if len(bons) < len(t): rec.append((p, str(c)[:16], [str(x[0])[:16] for x in t]))
        t = bons
    if t and p in criado and t[0][0] - max(criado[p]) > D.timedelta(days=2): tarde.append((p, str(max(criado[p]))[:16], str(t[0][0])[:16], t[0][1]))
    if a and b and abs((min(a) - min(b)).total_seconds()) > 2 * 86400: dif.append((p, str(min(a))[:10], str(min(b))[:10]))
    out[p] = {'d': t[0][0].astimezone(D.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'de': t[0][1]} if t else {'d': None}
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, indent=0, sort_keys=True)
c = collections.Counter((p.split('/')[1], bool(v['d'])) for p, v in out.items())
print(sorted(c.items())); print('recusadas', len(rec), rec[:12]); print('cms e registro com mais de 2 dias de diferença', len(dif), dif[:20])
print('publicadas mais de 2 dias depois de criadas', len(tarde), tarde)
