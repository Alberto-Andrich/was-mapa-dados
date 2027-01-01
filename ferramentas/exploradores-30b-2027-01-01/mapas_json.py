"""Os mapas em JSON: mapas-30.json nesta pasta, {slug: config}, em 4 línguas. Config no mesmo formato de sempre (k, bb, vs, pts, lin, cap, kt...). É a entrada de ferramentas/mini/leve/somar.py, que faz o motor novo e os arquivos de dados-1/.
Na raiz: python3 -B ferramentas/exploradores-30b-2027-01-01/mapas_json.py [letras]. Sem letra, os 35. Só os das letras pedidas entram no arquivo: para deixar o D fora do ar, letras ABC. Mostra números diferentes entre línguas, aspas retas e textos compridos, que o somar.py não confere."""
import json, os, re, sys
import comum, mapas
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')); ARQ = comum.B + '/mapas-30.json'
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
    novos = gera(comum.nomes()); open(ARQ, 'w', encoding='utf-8').write(json.dumps(novos, ensure_ascii=False, indent=1)); print('gravado', os.path.basename(ARQ), '|', len(novos), 'mapas |', sum(len(e['pts']) for e in novos.values()), 'pontos |', os.path.getsize(ARQ), 'bytes')
