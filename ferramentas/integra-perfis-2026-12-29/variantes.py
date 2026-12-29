"""Outros nomes dos 22 para o ligador (v1/links/grupos.json). Só soma; repetir não duplica. Só com os perfis no ar.
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/variantes.py [mostrar|aplicar|desfazer] [letras]"""
import json, sys
import comum
V = {'morize': ['Morize', 'Henri Morize', 'Henrique Charles Morize'], 'price': ['Llewellyn Price', 'Llewellyn I. Price', 'Ivor Price'], 'walcott': ['Charles Walcott', 'Charles D. Walcott'], 'brown': [],
 'janssen': ['Pierre Janssen', 'Pierre Jules César Janssen'], 'clack': ['Jenny Clack', 'Jennifer A. Clack'], 'sullivan': ['Kathryn D. Sullivan', 'Kathy Sullivan'], 'lambton': [], 'angrita': ['Ang Rita'], 'yeda': ['Yeda Antonita Pessoa de Castro'],
 'kimeu': ['Kimeu'], 'maryleakey': ['Mary Douglas Leakey', 'Mary Nicol Leakey'],
 'parkinson': [], 'balugani': ['Balugani'], 'zain': ['Zain ud-Din', 'Shaikh Zain al-Din', 'Shaikh Zayn al-Din', 'Shaikh Zainuddin'], 'govindoo': ['Rungiah'], 'keiga': ['Keiga', 'Kawahara Toyosuke'],
 'sakeouse': ['Sakeouse', 'John Sacheuse', 'Sacheuse', 'John Sackhouse', 'Sackhouse', 'Hans Zakæus'], 'freire': [], 'gould': ['Elizabeth Coxen'], 'breton': ['Adela Catherine Breton'], 'hopkins': ['Frances Hopkins']}
# "Zainuddin" e "Zayn al-Din" sozinhos ficaram de fora: são nomes comuns e levariam outras pessoas a este perfil. "Leakey" sozinho também: costuma ser Louis ou Richard.
modo = next((a for a in sys.argv[1:] if a in ('mostrar', 'aplicar', 'desfazer')), 'mostrar')
if __name__ == '__main__':
    p = comum.R + '/v1/links/grupos.json'; t = open(p, encoding='utf-8').read(); g = json.loads(t); dono = {v: u for u, vs in g['v'].items() for v in vs}; nomes = {x: i['p'] for i in comum.J(comum.R + '/v1/busca/indice.json')['itens'] for t4 in i['l'].values() for x in (t4[0], t4[2])}
    for n, P in comum.carrega(comum.nomes(comum.quais())).items():
        u = '/explorers/' + P['slug']
        for v in V[n]: assert dono.get(v, u) == u, (v, 'já leva a', dono[v]); assert nomes.get(v, u) == u, (v, 'é título de', nomes[v])
        if modo == 'desfazer':
            r = [x for x in g['v'].get(u, []) if x not in V[n]]; g['v'].pop(u, None)
            if r: g['v'][u] = r
        elif V[n]: g['v'][u] = list(dict.fromkeys(g['v'].get(u, []) + V[n]))
        print(u, V[n])
    if modo != 'mostrar': open(p, 'w', encoding='utf-8').write(json.dumps(g, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')); print('gravado')
