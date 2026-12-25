"""Gera v1/uma-foto/entrada-<versão>.json (página "Uma foto, uma história"). Uso: python3 ferramentas/uma-foto/gerar_entrada.py [versao]
# ATENÇÃO (25/12): o JSON público só leva as histórias prontas; tirar as "pronta": false antes de enviar.
Fontes: resumos.json (resumo, alt, crédito, endereço), com as correções da SEGUNDA-LEITURA.md, e o nome revisado em historias-2026-12-25-b.json.
LIBERAR UMA HISTÓRIA: pôr o slug em PRONTAS, gerar versão NOVA (ex.: 1.0.1), copiar entrada-1.0.0.js para entrada-1.0.1.js trocando o número,
e trocar o <script> do rodapé. A grade fecha sozinha com qualquer quantidade. Nunca regravar versão já publicada."""
import glob, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQUI)); V = sys.argv[1] if len(sys.argv) > 1 else '1.0.0'
PRONTAS = 'paepalanthus porta-aberta-nas-alturas sol-sob-a-agua vestidos-e-tubaroes o-arco-de-pedras-secas pedalando-na-agua uma-manha-especial'.split()
# ordem da grade: a primeira pode ficar larga (foto grande no Worker); o mesmo autor não fica em cartões seguidos
ORDEM = 'uma-manha-especial porta-aberta-nas-alturas pedalando-na-agua vestidos-e-tubaroes onca-pintada nos-trilhos-da-vida o-arco-de-pedras-secas de-volta-as-origens-da-terra caiaque-vs-lava escoltado-no-iemen sol-sob-a-agua paepalanthus'.split()
# a mesma foto já existe no Worker (v1/leves, 480/960/1600): começo do nome e ponto do assunto, olhados um a um
LEVES = {
 'uma-manha-especial': ('6b0870274471991e841d1781', '38% 50%'),     # 3:2; torres entre 13% e 52% da largura (só corta se o cartão ficar largo)
 'pedalando-na-agua': ('6b086f3d39a16d2427af9038', '45% 50%'),      # 3:2, inteira
 'onca-pintada': ('6b0870164471991e841d1030', '40% 50%'),           # 3:2, inteira: as duas onças aparecem
 'porta-aberta-nas-alturas': ('6b087086af8603712b0c9233', '35% 50%'),  # 16:9: o cume está a 40% da largura
}
ALT = {'onca-pintada': {'pt': 'Duas onças-pintadas (Panthera onca) no capim alto, sob a luz do fim do dia, no Pantanal, em Mato Grosso',
 'en': 'Two jaguars (Panthera onca) in tall grass in late afternoon light, in the Pantanal, Mato Grosso, Brazil',
 'es': 'Dos jaguares (Panthera onca) entre la hierba alta, con la luz del final del día, en el Pantanal, Mato Grosso, Brasil',
 'fr': 'Deux jaguars (Panthera onca) dans les hautes herbes, à la lumière de fin de journée, dans le Pantanal, Mato Grosso, Brésil'}}
# SEGUNDA-LEITURA.md, parte "Resumos": (slug, língua, campo, antes, depois). Se o resumos.json já vier corrigido, nada muda.
LEITURA = [
 ('escoltado-no-iemen', 'pt', 'alt', 'Soldados do exército do Iêmen posam ao redor da bicicleta e no carro que escoltaram Arthur Simões', 'Soldados do exército do Iêmen que escoltaram Arthur Simões posam ao lado da bicicleta e no carro'),
 ('caiaque-vs-lava', 'pt', 'resumo', '. Socci registra tudo', '. Alexandre Socci registra tudo'),
 ('pedalando-na-agua', 'es', 'resumo', 'rutas inundadas', 'carreteras inundadas'),
 ('porta-aberta-nas-alturas', 'fr', 'resumo', ', par -20', ', par environ -20')]
res = {x['slug']: x for x in json.load(open(AQUI + '/resumos.json')) if x['publicar']}
for s, l, c, a, d in LEITURA:
    t = res[s]['linguas'][l]; assert a in t[c] or d in t[c], (s, l, c, t[c])
    if d not in t[c]: t[c] = t[c].replace(a, d)
nome = {(x['slug'], x['lingua']): x['fieldData']['name'] for x in json.load(open(AQUI + '/historias-2026-12-25-b.json'))['itens']}
assert set(res) == set(ORDEM) and len(ORDEM) == len(set(ORDEM)) and set(PRONTAS) <= set(ORDEM), set(res) ^ set(ORDEM)
sai = []
for s in ORDEM:
    x = res[s]; o = {'s': s, 'pronta': s in PRONTAS, 'c': x['credito'], 'f': x['imagem'], 'g': x['imagem_larga']}
    if s in LEVES:
        k, o['pos'] = LEVES[s]; a = glob.glob(f'{R}/v1/leves/{k}*-960.webp'); assert len(a) == 1, (s, a)
        o['w'] = os.path.basename(a[0])[:-9]
        assert all(os.path.exists(f'{R}/v1/leves/{o["w"]}-{n}.webp') for n in (480, 1600))
    for l, d in x['linguas'].items():
        o[l] = {'t': nome[s, l], 'r': d['resumo'].replace(' °C', '\u00a0°C'), 'a': ALT.get(s, {}).get(l) or d['alt'], 'h': d['endereco']}
        assert all(o[l].values()) and not any(c in v for v in o[l].values() for c in '—–'), (s, l)
    sai.append(o)
p = f'{R}/v1/uma-foto/entrada-{V}.json'
open(p, 'w').write(json.dumps({'v': V, 'itens': sai}, ensure_ascii=False, separators=(',', ':')))
print(p, os.path.getsize(p), 'bytes,', len(sai), 'histórias,', len(PRONTAS), 'prontas')
