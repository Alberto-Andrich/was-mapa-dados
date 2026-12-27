"""Junta dados/*.txt e escreve LISTA.md. Confere cada endereço no índice da busca. Não acessa a internet."""
import glob, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
IDX = json.load(open(os.path.join(AQUI, '../../v1/busca/indice.json'), encoding='utf-8'))
NOAR = {x['p'] for x in IDX['itens']}
TIPOS = [('cart','Cartógrafos e cosmógrafos'),('nav','Navegadores'),('esp','Astronautas'),('pil','Pilotos'),
 ('sert','Sertanistas, indigenistas e exploradores do Brasil'),('arq','Arqueólogos'),('geo','Geólogos, geógrafos e um fotógrafo de expedição'),
 ('nat','Naturalistas'),('mon','Montanhistas'),('pol','Polares'),('cav','Mergulho e cavernas'),
 ('gui','Guias, intérpretes e parceiros que a história esqueceu'),('via','Viajantes')]
regs = []
for f in sorted(glob.glob(os.path.join(AQUI, 'dados/*.txt'))):
    for l in open(f, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'): continue
        c = l.split('|')
        assert len(c) == 10, (f, len(c), c[1])
        regs.append(c)
erros = 0
for c in regs:
    for e in c[5].split(','):
        e = e.strip()
        if e.startswith('/') and e not in NOAR:
            print('FORA DO ÍNDICE:', c[1], e); erros += 1
        if 'livro' in e:
            for p in e.replace(' e ', ' ').split():
                if '-' in p and '/indicacoes-de-literatura/' + p not in NOAR:
                    print('LIVRO FORA:', c[1], p); erros += 1
out = []
n = 0
for k, nome in TIPOS:
    g = sorted([c for c in regs if c[0] == k], key=lambda c: -int(c[7]))
    if not g: continue
    out.append(f'\n## {nome} ({len(g)})\n')
    for c in g:
        n += 1
        out.append(f'**{n}. {c[1]}** ({c[2]}) · nota {c[7]}')
        out.append(f'- **O que fez:** {c[3]}')
        out.append(f'- **Por que cabe:** {c[4]}')
        out.append(f'- **Liga com:** {c[5]}')
        out.append(f'- **Imagem livre:** {c[6]}')
        if c[9]: out.append(f'- **Atenção:** {c[9]}')
        out.append(f'- **Conferido em:** <{c[8]}>\n')
assert n == len(regs)
topo = open(os.path.join(AQUI, 'dados/topo.md'), encoding='utf-8').read().replace('{N}', str(n))
fim = open(os.path.join(AQUI, 'dados/fim.md'), encoding='utf-8').read()
open(os.path.join(AQUI, 'LISTA.md'), 'w', encoding='utf-8').write(topo + '\n'.join(out) + '\n' + fim)
from collections import Counter
print(n, 'nomes;', Counter(c[7] for c in regs), Counter(c[0] for c in regs), 'erros:', erros)
