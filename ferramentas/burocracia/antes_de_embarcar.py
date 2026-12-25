#!/usr/bin/env python3
"""24/12/2026 (Alberto, 20h16 a 20h18): "Burocracia de viagem" passa a se chamar "Antes de embarcar"; frase dos 4 idiomas; teaser 3.1.14.
O menu (3.55) e a home (1.1.0) recebem o nome nas próprias fontes: ferramentas/home/menu-355.py e src/novas.js.
Gera só versões novas, a partir das que estão prontas. Rodar da raiz do repo, ANTES de publicar (se a base mudar, rodar de novo).
Depois de publicado, nunca regravar: usar o número seguinte.
A frase do teaser foi escolhida pelo Alberto (20h28). Para trocar: mudar FRASE_200 aqui e rodar de novo (ou editar a linha "var FRASE_200" do teaser 3.1.14 enquanto ela não estiver no ar)."""
import json, sys
FRASE_200 = ['países e territórios com visto e passaporte explicados', 'countries and territories with visa and passport rules explained',
             'países y territorios con visado y pasaporte explicados', 'pays et territoires avec visa et passeport expliqués']
NOME = ['Antes de embarcar', 'Before you board', 'Antes de embarcar', 'Avant d’embarquer']
SUB = ['Visto, passaporte e regras de entrada em cada país e território', 'Visa, passport and entry rules for each country and territory',
       'Visado, pasaporte y reglas de entrada en cada país y territorio', 'Visa, passeport et règles d’entrée dans chaque pays et territoire']
IDIOMAS = ['Conteúdo próprio em 4 idiomas: português, inglês, espanhol e francês.', 'Original content in 4 languages: Portuguese, English, Spanish and French.',
           'Contenido propio en 4 idiomas: portugués, inglés, español y francés.', 'Contenu original en 4 langues : portugais, anglais, espagnol et français.']
VELHO = ['Burocracia de viagem', 'Travel paperwork', 'Burocracia de viaje', 'Formalités de voyage']
q = lambda a, s="'": '[' + ','.join(s + x + s for x in a) + ']'
qe = lambda a: '[' + ', '.join("'" + x + "'" for x in a) + ']'
le = lambda p: open(p, encoding='utf-8').read()
def faz(de, para, cab, trocas):
    s = le(de)
    for a, b, *n in trocas:
        n = n[0] if n else 1
        assert s.count(a) == n, (de, s.count(a), a[:90]); s = s.replace(a, b)
    open(para, 'w', encoding='utf-8').write((cab + '\n' if cab else '') + s); print(para, len(s))
V = 'v1/'
def cab(novo, velho, txt): return f'/* {novo} (24/12/2026, pedido do Alberto 20h18): = {velho} + {txt} Gerado por ferramentas/burocracia/antes_de_embarcar.py. Desfazer: voltar para {velho}. */'

faz(V+'burocracia/burocracia-1.0.23.js', V+'burocracia/burocracia-1.0.24.js', cab('burocracia-1.0.24', 'burocracia-1.0.23.js', 'a seção passa a se chamar "Antes de embarcar".'),
    [('h1:' + q(VELHO), 'h1:' + q(NOME))])

faz(V+'servicos/outros-servicos-1.0.10.js', V+'servicos/outros-servicos-1.0.11.js', cab('outros-servicos-1.0.11', 'outros-servicos-1.0.10.js', 'o card da Burocracia passa a se chamar "Antes de embarcar".'), [
    ('n: ' + qe(VELHO), 'n: ' + qe(NOME)),
    ("t: ['O que você precisa para entrar em cada país', 'What you need to enter each country', 'Lo que necesitas para entrar en cada país', 'Ce qu’il faut pour entrer dans chaque pays']", 't: ' + qe(SUB)),
    ("'Visto, validade do passaporte, vacinas exigidas, seguro e formulários, com fonte oficial e data, para o seu passaporte.', 'Visa, passport validity, required vaccinations, insurance and forms, with official source and date, for your passport.', 'Visado, validez del pasaporte, vacunas exigidas, seguro y formularios, con fuente oficial y fecha, para tu pasaporte.', 'Visa, validité du passeport, vaccins exigés, assurance et formulaires, avec source officielle et date, pour votre passeport.'",
     "'O que vale para o seu passaporte: validade, vacinas exigidas, seguro e formulários, com fonte oficial e data.', 'What applies to your passport: validity, required vaccinations, insurance and forms, with official source and date.', 'Lo que vale para tu pasaporte: validez, vacunas exigidas, seguro y formularios, con fuente oficial y fecha.', 'Ce qui vaut pour votre passeport : validité, vaccins exigés, assurance et formulaires, avec source officielle et date.'"),
    ("b: ['Abrir a Burocracia', 'Open Travel paperwork', 'Abrir la Burocracia', 'Ouvrir les Formalités']", "b: ['Ver as regras de entrada', 'See the entry rules', 'Ver las reglas de entrada', 'Voir les règles d’entrée']")])

VEJA = ("vejaB: ['Visto e documentos na Burocracia de viagem', 'Visas and documents in Travel paperwork', 'Visado y documentos en Burocracia de viaje', 'Visa et documents dans les Formalités de voyage']",
        "vejaB: ['Antes de embarcar: visto e documentos', 'Before you board: visas and documents', 'Antes de embarcar: visado y documentos', 'Avant d’embarquer : visa et documents']")
faz(V+'emergencia/emergencia-1.0.3.js', V+'emergencia/emergencia-1.0.4.js', cab('emergencia-1.0.4', 'emergencia-1.0.3.js', 'o botão para a Burocracia usa o nome novo, "Antes de embarcar".'), [VEJA])
faz(V+'saude/saude-1.0.6.js', V+'saude/saude-1.0.7.js', cab('saude-1.0.7', 'saude-1.0.6.js', 'o botão para a Burocracia usa o nome novo, "Antes de embarcar".'), [VEJA])

A, B = '3.1.13', '3.1.14'
FIM = [', em quatro idiomas.', ', in four languages.', ', en cuatro idiomas.', ', en quatre langues.']
ANT = ['livros e filmes', 'books and films', 'libros y películas', 'livres et films']
faz(f'v1/teaser/teaser-{A}.js', f'v1/teaser/teaser-{B}.js', '', [
    (f'v{A} ·', f'v{B} ·'),
    ('["países e territórios na Burocracia de viagem","countries and territories in Travel paperwork","países y territorios en Burocracia de viaje","pays et territoires dans Formalités de voyage"]', 'FRASE_200'),
    ('var N=[[', '/* a frase do "200+": trocar só aqui (pt, en, es, fr) */\nvar FRASE_200=' + json.dumps(FRASE_200, ensure_ascii=False) + ';\nvar N=[['),
    ('"t":["Burocracia de viagem","Travel paperwork","Burocracia de viaje","Formalités de voyage"]', '"t":' + json.dumps(NOME, ensure_ascii=False)),
    ('Confira antes de embarcar.', 'Confira antes de viajar.'), ('Consúltalo antes de embarcar.', 'Consúltalo antes de viajar.'),
    *[(ANT[i] + FIM[i], ANT[i] + '. ' + IDIOMAS[i]) for i in range(4)]])
faz(f'v1/teaser/teaser-{A}.css', f'v1/teaser/teaser-{B}.css', '', [])
for x in ('head', 'footer'):
    s = le(f'ferramentas/teaser/{x}-{A}.html'); open(f'ferramentas/teaser/{x}-{B}.html', 'w', encoding='utf-8').write(s.replace(A, B))
