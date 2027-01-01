"""Os mapas dos 29 em JSON separado: mapas-29.json nesta pasta, {slug: config}. A config é a mesma da tabela CFG do mini-mapa (k, bb, vs, pts, lin, cap, kt...), em 4 línguas.
Serve aos dois jeitos: para o mini-mapa em um arquivo por página, usar este arquivo direto; para o mini-mapa único, rodar gerar_mini.py, que lê daqui. Nada de v1/mini é lido.
Na raiz: python3 -B ferramentas/exploradores-29-2027-01-01/mapas_json.py [letras]. Sem letra, os 29, também o de Patyegarang, que espera no lote C: conferir.py e gerar_mini.py só usam os do lote pedido."""
import json, os, re, sys
import comum, mapas
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')); ARQ = comum.B + '/mapas-29.json'
def gera(ns):
    novos = {P['slug']: mapas.monta(n, P) for n, P in comum.carrega(ns).items()}
    for k, e in novos.items():
        for q in e['pts']: assert all(set(q[i]) == set(comum.LG) and all(q[i].values()) for i in (2, 4, 5)), (k, q[2]); assert -180 <= q[0] <= 180 and -90 <= q[1] <= 90
        assert not re.search("—|  |'", J([e['pts'], e.get('lin', []), e['cap'], e['kt']])), k
        for q in e['pts']:  # os números têm de ser os mesmos nas 4 línguas ("30 mil" e "30,000" contam como iguais)
            nu = [sorted(re.findall(r'\d+', re.sub(r'(?<=\d)[.,\u00a0 ](?=\d{3}(?!\d))', '', re.sub(r'(?<=\d) mil\b', '000', q[5][l] + ' ' + q[4][l])))) for l in comum.LG]
            if len({tuple(x) for x in nu}) > 1: print('  números diferentes', k, q[2]['pt'], nu)
            for l in comum.LG:
                if len(q[5][l]) > 190: print('  texto comprido', k, q[2]['pt'], l, len(q[5][l]))
    return novos
if __name__ == '__main__':
    q = next((a for a in sys.argv[1:] if a and set(a) <= set(comum.LOTES)), ''.join(comum.LOTES)); novos = gera([n for l in comum.LOTES if l in q for n in comum.LOTES[l]]); open(ARQ, 'w', encoding='utf-8').write(json.dumps(novos, ensure_ascii=False, indent=1)); print('gravado mapas-29.json |', len(novos), 'mapas |', sum(len(e['pts']) for e in novos.values()), 'pontos |', os.path.getsize(ARQ), 'bytes')
