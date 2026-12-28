import json, os
D = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(os.path.join(D, 'obras.json'), encoding='utf8'))['obras']
M = {}  # os pontos a conferir foram resolvidos na segunda leitura: ver SEGUNDA-LEITURA.md
s = ['# Fontes', '', 'Atualizado em 28/12/2026, depois da segunda leitura. Dados dos arquivos (nome, licença, tamanho): base do Wikimedia Commons, lida na primeira etapa. Fatos: museus, bibliotecas e universidades primeiro; Wikipédia como apoio. O que mudou e o que ficou sem fonte de museu está em SEGUNDA-LEITURA.md.', '']
for o in O:
    s += [f"## {o['id']}", f"- Arquivo: {o['pagina']}", f"- {o['licenca']}, {o['w']} x {o['h']}"] + [f'- {f}' for f in o['fontes'] if f != o['pagina'] and 'commons.wikimedia' not in f]
    if o['id'] in M: s.append('- A conferir ou origem do fato: ' + M[o['id']])
    s.append('')
open(os.path.join(D, 'FONTES.md'), 'w', encoding='utf8').write('\n'.join(s)); print(len(M), set(M) - {o['id'] for o in O})
