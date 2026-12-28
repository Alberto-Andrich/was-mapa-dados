#!/usr/bin/env python3
"""Ordem das línguas: inglês, português, espanhol, francês (Alberto, 28/12/2026).
Lê os arquivos em uso em v1/ (não os altera) e grava as versões novas em v1-novos/, mais versoes.json.
Cada troca tem de aparecer exatamente 1 vez no arquivo de origem; senão, para. Uso: python3 -B gerar.py"""
import base64, hashlib, json, os
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
ORD = 'inglês, português, espanhol, francês'
IDI = [('v1/site/wasidiomas-1.0.2.js\'', 'v1/site/wasidiomas-1.0.3.js\'')]
SELOS = 'chama wasidiomas-1.0.3.js (selos dos livros na ordem ' + ORD + ')'
# pasta/nome, versão de origem, versão nova, o que mudou, trocas
L = [
 ('menu/menu', '3.68', '3.69', 'línguas na ordem ' + ORD + ', na barra e na gaveta do celular',
  [("var LS=['pt','en','es','fr'],", "var LS=['en','pt','es','fr'],")]),
 ('busca/wasbusca', '1.1.5', '1.1.6', 'dica da busca e aviso "encontrado em" com as línguas na ordem ' + ORD,
  [('em português, inglês, espanhol e francês ao mesmo tempo', 'em inglês, português, espanhol e francês ao mesmo tempo'),
   ('en español, portugués, inglés y francés a la vez', 'en inglés, portugués, español y francés a la vez'),
   ('sur le français, le portugais, l’anglais et l’espagnol', 'sur l’anglais, le portugais, l’espagnol et le français'),
   ('var other = Object.keys(x.lg || {}).filter(function (lg) { return lg !== L; });',
    "var other = ['en', 'pt', 'es', 'fr'].filter(function (lg) { return lg !== L && x.lg && x.lg[lg]; });")]),
 ('literatura/busca-assunto', '1.2.3', '1.2.4', 'caixas de língua do "Monte a sua coleção" na ordem ' + ORD + '; continuam marcadas a língua da página e o inglês',
  [("var LG=[['pt','Português','Portuguese','Portugués','Portugais'],['en','Inglês','English','Inglés','Anglais'],",
    "var LG=[['en','Inglês','English','Inglés','Anglais'],['pt','Português','Portuguese','Portugués','Portugais'],"),
   ("i==L||i==1)", "g[0]==['pt','en','es','fr'][L]||g[0]=='en')")]),
 ('site/o-que-fazemos', '1.1.0', '1.1.1', 'frase das línguas na ordem ' + ORD,
  [('em português, inglês, espanhol e francês.', 'em inglês, português, espanhol e francês.'),
   ('in Portuguese, English, Spanish and French.', 'in English, Portuguese, Spanish and French.'),
   ('en portugués, inglés, español y francés.', 'en inglés, portugués, español y francés.'),
   ('en portugais, anglais, espagnol et français.', 'en anglais, portugais, espagnol et français.')]),
 ('site/wasidiomas', '1.0.2', '1.0.3', 'selos dos livros na ordem ' + ORD + ', depois as outras; a língua original continua em primeiro',
  [("O=K.slice(0,9);", "O='en pt es fr'.split(' ').concat(K.slice(4,9));")]),
 ('livros/perfil-livros', '1.0.8', '1.0.9', SELOS, IDI),
 ('livros/perfil-livros-explorador', '1.0.5', '1.0.6', SELOS, IDI),
 ('livros/reportagem-livros', '1.0.4', '1.0.5', SELOS, IDI),
 ('biblioteca/bib-complemento', '1.0.4', '1.0.5', SELOS, IDI),
 ('home/livros-home', '1.0.5', '1.0.6', SELOS, IDI),
]
saida = []
for nome, de, para, oque, trocas in L:
    s = open(f'{RAIZ}/v1/{nome}-{de}.js', encoding='utf8', newline='').read()
    for a, b in trocas:
        assert s.count(a) == 1, (nome, s.count(a), a)
        s = s.replace(a, b)
    b = nome.split('/')[1]
    s = f'/* {b} {para} (28/12/2026, decisão do Alberto): = {de} + {oque}. Só isso. Gerador e guia: ferramentas/ordem-linguas-2026-12-28/. Desfazer: {b}-{de}.js. */\n' + s
    assert not os.path.exists(f'{RAIZ}/v1/{nome}-{para}.js') or open(f'{RAIZ}/v1/{nome}-{para}.js', encoding='utf8', newline='').read() == s, 'já existe outra versão ' + para + ' de ' + nome
    f = f'{AQUI}/v1-novos/{nome}-{para}.js'; os.makedirs(os.path.dirname(f), exist_ok=True)
    d = s.encode(); open(f, 'wb').write(d)
    saida.append({'novo': f'v1/{nome}-{para}.js', 'sai': f'v1/{nome}-{de}.js', 'integrity': 'sha384-' + base64.b64encode(hashlib.sha384(d).digest()).decode(), 'trocas': trocas})
json.dump(saida, open(f'{AQUI}/versoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for x in saida: print(x['novo'], x['integrity'])
