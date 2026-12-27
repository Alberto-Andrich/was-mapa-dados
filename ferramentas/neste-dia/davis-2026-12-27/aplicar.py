"""Neste dia 29/12/1605, John Davis: troca só o trecho do estreito, nas 4 línguas (27/12/2026).
Uso, na raiz do repositório:  python3 -B ferramentas/neste-dia/davis-2026-12-27/aplicar.py [mostrar|aplicar|desfazer|conferir]
Troca texto dentro dos arquivos, sem regravar o resto; pode rodar depois de outro lote ter mudado outros fatos.
No francês entra uma chave nova e a antiga fica, como nos outros lotes.
'conferir' compara v1/ com a cópia de backup-webflow/neste-dia-davis-2026-12-27/."""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
D, F, G = 'v1/neste-dia/neste-dia-dados.json', 'v1/neste-dia/neste-dia-fr.json', 'ferramentas/neste-dia/dezembro-2026-12-15.py'
BK = 'backup-webflow/neste-dia-davis-2026-12-27/'
TROCAS = [  # pt, en, es, fr
 ('explorou o estreito entre a Groenlândia e a ilha de Baffin, que hoje leva seu nome.', 'explorou o mar entre a Groenlândia e a ilha de Baffin, que hoje se chama estreito de Davis em sua homenagem.'),
 ('explored the strait between Greenland and Baffin Island that now bears his name.', 'explored the sea between Greenland and Baffin Island, now called Davis Strait in his honour.'),
 ('exploró el estrecho entre Groenlandia y la isla de Baffin, que hoy lleva su nombre.', 'exploró el mar entre Groenlandia y la isla de Baffin, que hoy se llama estrecho de Davis en su honor.'),
 ('explora le détroit entre le Groenland et l’île de Baffin qui porte aujourd’hui son nom.', 'explora la mer entre le Groenland et l’île de Baffin, qui s’appelle aujourd’hui détroit de Davis en son honneur.')]
le = lambda p: open(os.path.join(R, p), encoding='utf-8', newline='').read()
def grava(p, s): open(os.path.join(R, p), 'w', encoding='utf-8', newline='').write(s)
def fnv(s):
    h = 0x811c9dc5; b = s.encode('utf-16-le')
    for i in range(0, len(b), 2): h = ((h ^ (b[i] | b[i + 1] << 8)) * 16777619) & 0xffffffff
    return '%08x' % h
def davis(s): a = [f for f in json.loads(s)['fatos'] if f['d'] == '12-29' and f['y'] == 1605]; assert len(a) == 1; return a[0]
def troca(s, pares):
    for a, b in pares: assert s.count(a) == 1 and b not in s, ('trecho não achado uma vez só, ou já trocado', a); s = s.replace(a, b)
    return s
j = lambda k, t: json.dumps(k) + ':' + json.dumps(t, ensure_ascii=False)
def conferir():
    a, b = json.loads(le(BK + 'neste-dia-dados.json')), json.loads(le(D)); assert {k: v for k, v in a.items() if k != 'fatos'} == {k: v for k, v in b.items() if k != 'fatos'}
    dif = [(x, y) for x, y in zip(a['fatos'], b['fatos']) if x != y]; assert len(a['fatos']) == len(b['fatos']) and len(dif) == 1
    x, y = dif[0]; assert {k: v for k, v in x.items() if k != 't'} == {k: v for k, v in y.items() if k != 't'}
    assert y['t'] == [t.replace(*p) for t, p in zip(x['t'], TROCAS)]
    fa, fb = json.loads(le(BK + 'neste-dia-fr.json')), json.loads(le(F)); assert {k: v for k, v in fa.items() if k != 't'} == {k: v for k, v in fb.items() if k != 't'}
    ka, kb = fnv(x['t'][0]), fnv(y['t'][0]); assert set(fb['t']) - set(fa['t']) == {kb} and not set(fa['t']) - set(fb['t'])
    assert all(fb['t'][k] == v for k, v in fa['t'].items()) and fb['t'][kb] == fa['t'][ka].replace(*TROCAS[3])
    falta = [f['d'] for f in b['fatos'] if fnv(f['t'][0]) not in fb['t']]; assert not falta
    print('fatos', len(b['fatos']), '| mudou 1 (%s/%s, só o campo t)' % (y['d'], y['y'])); print('francês', len(fa['t']), '->', len(fb['t']), '| chaves que sumiram 0 | nova', kb, '| antiga mantida', ka, '| fatos sem francês 0')
    for t in y['t'] + [fb['t'][kb]]: print('-', t)
modo = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'; assert modo in ('mostrar', 'aplicar', 'desfazer', 'conferir')
if modo == 'conferir': conferir(); sys.exit()
d, f, g = le(D), le(F), le(G); pt = davis(d)['t'][0]
if modo == 'desfazer':
    volta = [(b, a) for a, b in TROCAS]; k = fnv(pt); novo = j(k, json.loads(f)['t'][k]); assert f.count(novo + ',') == 1
    d, f, g = troca(d, volta[:3]), f.replace(novo + ',', ''), troca(g, volta)
else:
    d2 = troca(d, TROCAS[:3]); k0, k1 = fnv(pt), fnv(davis(d2)['t'][0]); t0 = json.loads(f)['t'][k0]; assert k1 not in f and f.count(j(k0, t0)) == 1
    d, f, g = d2, f.replace(j(k0, t0), j(k1, troca(t0, TROCAS[3:])) + ',' + j(k0, t0)), troca(g, TROCAS)
    print('chave do francês', k0, '->', k1)
json.loads(d); json.loads(f); compile(g, G, 'exec')
if modo != 'mostrar':
    for p, s in ((D, d), (F, f), (G, g)): grava(p, s)
print(modo, 'ok')
