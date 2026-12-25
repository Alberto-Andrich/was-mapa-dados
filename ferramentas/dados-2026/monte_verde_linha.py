"""Troca a frase sobre Monte Verde em det.r67.lx[0..3] da Linha do tempo.
python3 monte_verde_linha.py            -> grava a versão nova v1/linha-do-tempo/linha-do-tempo-detalhes-v2.json (refazer se o original mudar)
Na raiz do repositório. Nunca escreve no arquivo publicado."""
import json, re
A = 'v1/linha-do-tempo/linha-do-tempo-detalhes.json'; B = 'v1/linha-do-tempo/linha-do-tempo-detalhes-v2.json'
INI = ('O sítio de Monte Verde', 'The Monte Verde site', 'El sitio de Monte Verde', 'Le site de Monte Verde')
N = ('O sítio de Monte Verde, no sul do Chile, foi datado em cerca de 14.500 anos e virou a prova mais citada de uma chegada rápida ao sul. Em março de 2026, um estudo na revista Science propôs que ele tem no máximo 8.200 anos. A equipe que escavou o lugar contesta, e a disputa segue aberta.',
 'The Monte Verde site, in southern Chile, was dated to about 14,500 years ago and became the most cited evidence of a quick arrival in the south. In March 2026 a study in the journal Science proposed that it is 8,200 years old at most. The team that excavated the site disagrees, and the dispute is still open.',
 'El sitio de Monte Verde, en el sur de Chile, fue datado en unos 14.500 años y se convirtió en la prueba más citada de una llegada rápida al sur. En marzo de 2026, un estudio en la revista Science propuso que tiene como máximo 8.200 años. El equipo que excavó el lugar no está de acuerdo, y la disputa sigue abierta.',
 'Le site de Monte Verde, dans le sud du Chili, a été daté d’environ 14\u202f500\u202fans et est devenu la preuve la plus citée d’une arrivée rapide au sud. En mars 2026, une étude de la revue Science a avancé qu’il avait au plus 8\u202f200\u202fans. L’équipe qui a fouillé le site conteste, et le débat reste ouvert.')
s = open(A, encoding='utf-8').read(); d = json.loads(s); lx = d['det']['r67']['lx']; assert len(lx) == 4
for i in range(4):
    m = re.findall(re.escape(INI[i]) + r'.*?(?=\n\n)', lx[i]); assert len(m) == 1 and '500' in m[0], (i, m)
    print('ANTES ', repr(m[0]))
    esp = re.search(r'14(.)500', m[0]).group(1); lx[i] = lx[i].replace(m[0], N[i].replace('\u202f', esp) if i == 3 else N[i])
t = json.dumps(d, ensure_ascii=False, separators=(',', ':')); open(B, 'w', encoding='utf-8').write(t)
o = json.loads(s); print('fatos', len(o['det']), len(d['det']), 'diferentes:', [k for k in d['det'] if d['det'][k] != o['det'][k]], len(s), len(t))
