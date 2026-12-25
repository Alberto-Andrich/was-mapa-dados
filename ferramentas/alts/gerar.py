"""25/12/2026: gera worker/alts.js, os textos alternativos que o porteiro entrega na língua da página.
Motivo: gravar "alt" pela API do Webflow recria a foto (cópia nova no CDN deles). Aqui nada muda no Webflow.
POR_TEXTO: alt em português que o CMS mostra em outra língua -> tradução. POR_FOTO: foto sem alt -> alt por língua (chave = id do arquivo).
Uso: python3 ferramentas/alts/gerar.py (lê destinos-pt.json, fr-destinos.tsv e ferramentas/uma-foto/historias-2026-12-25-alt.json)"""
import json, os, re
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A))
pt = json.load(open(A + '/destinos-pt.json')); fr = dict(l.rstrip('\n').split('\t') for l in open(A + '/fr-destinos.tsv') if l.strip())
assert set(pt) == set(fr), set(pt) ^ set(fr)
T = {pt[s]: {'fr': fr[s]} for s in pt}
T[pt['wrangel-island']].update(en='Polar bear walking across ice floes on a blue sea', es='Oso polar caminando sobre placas de hielo en un mar azul')
F = {}
for i in json.load(open(R + '/ferramentas/uma-foto/historias-2026-12-25-alt.json'))['itens']:
    for v in i['fieldData'].values():
        # o id que aparece na página é o do nome do arquivo, que nem sempre é o fileId do CMS
        for k in {v['fileId'], *re.findall(r'[0-9a-f]{24}', v['url'])[1:]}: F.setdefault(k, {})[i['lingua']] = v['alt']
grupos = {}
for k, v in F.items(): grupos.setdefault(json.dumps(v, ensure_ascii=False, sort_keys=True), []).append(k)
with open(R + '/worker/alts.js', 'w') as o:
    o.write('// GERADO por ferramentas/alts/gerar.py. Não editar à mão.\nexport const POR_TEXTO = ' + json.dumps(T, ensure_ascii=False, indent=0) + ';\nexport const POR_FOTO = {};\n')
    for v, ks in grupos.items(): o.write("for (const k of '%s'.split(' ')) POR_FOTO[k] = %s;\n" % (' '.join(ks), v))
print(len(T), 'textos;', len(F), 'fotos;', sum(len(v) < 4 for v in F.values()), 'fotos sem as 4 linguas')
