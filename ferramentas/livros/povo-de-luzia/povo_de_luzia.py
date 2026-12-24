"""O povo de Luzia (Neves e Piló, 2008): ATUALIZA o livro que já está no site desde 07/12/2026. Não cria item. 24/12/2026.
Fontes: FONTES.md. Passo a passo: LEIA.md. Não faz rede e não grava no Webflow.
Uso: python3 -B ferramentas/livros/povo-de-luzia/povo_de_luzia.py                 -> confere e refaz livro-4-linguas.json e a fila, com o marcador
     python3 -B .../povo_de_luzia.py <id do item>                               -> a mesma fila, já com o id
     python3 -B .../povo_de_luzia.py <id do item> sem-tribunal                  -> sem a frase que liga ao caso (se o Tribunal ainda não estiver no ar)"""
import json, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(R))
from livros_lancamento_2026_12_24 import COL, LOC, LANG, esp
MARCA = '__ID_o-povo-de-luzia__'
FILA = os.path.join(R, '../../cms/fila/livro-povo-de-luzia-1.json')
CASO = '/court-of-history/who-reached-brazil-first'; LUND = '/explorers/peter-wilhelm-lund'
PRE = ['', '/en', '/es', '/fr']
ISBN = ('8525044180', '9788525044181')  # só para conferência: o ISBN não aparece no site
FIXO = {'nome-completo': 'O povo de Luzia: em busca dos primeiros americanos', 'ano': '2008', 'edicao-em-portugues': 'pt*', 'editora-no-brasil': 'Editora Globo'}
AUTOR = [f'Walter Alves Neves {e} Luís Beethoven Piló' for e in ('e', 'and', 'y', 'et')]
PQ = [
 'Os primeiros habitantes de Lagoa Santa, contados por Walter Neves, que deu nome a Luzia, e Luís Beethoven Piló. O DNA antigo mudou parte dessa história em 2018.',
 'The first people of Lagoa Santa, Brazil, by Walter Neves, who named Luzia, and Luís Beethoven Piló. Ancient DNA changed part of the story in 2018. In Portuguese.',
 'Los primeros habitantes de Lagoa Santa, por Walter Neves, que dio nombre a Luzia, y Luís Beethoven Piló. El ADN antiguo cambió parte de esa historia en 2018. En portugués.',
 'Les premiers habitants de Lagoa Santa, par Walter Neves, qui a nommé Luzia, et Luís Beethoven Piló. L’ADN ancien a changé une partie du récit en 2018. En portugais.']
AN = [
 '<p>Luzia é o crânio de uma mulher jovem que viveu há cerca de 11 mil anos. Saiu do abrigo Lapa Vermelha IV, em Pedro Leopoldo (MG), nas escavações de 1974 e 1975 dirigidas pela arqueóloga francesa Annette Laming-Emperaire. A partir dela, Neves e o geógrafo Piló contam mais de 150 anos de pesquisa na região, desde <a href="{LUND}">Peter Lund</a>. Pelas medidas dos crânios, defendem duas levas vindas da Ásia: a primeira, há cerca de 14 mil anos, com traços parecidos com os de africanos e de aborígenes australianos; a segunda, com os dos indígenas de hoje. A linguagem é simples. Uma resenha sentiu falta de bibliografia e de mais genética.</p>'
 '<p>Em 2018, dois estudos de DNA antigo mudaram a conversa. Pessoas enterradas na mesma região, mais recentes que Luzia, tinham origem ameríndia, como os indígenas atuais, e não a de uma leva separada. O DNA da própria Luzia não entrou nas análises. O debate continua: um dos estudos indica que aquela linhagem foi em grande parte substituída, a partir de uns 9 mil anos atrás, e seu coautor Mark Hubbe acha que o modelo do livro não cai necessariamente. O outro achou em uma pessoa um sinal genético ligado à Australásia (Austrália e Nova Guiné), sem explicação, que o primeiro não encontrou.</p>',
 '<p>Luzia is the skull of a young woman who lived about 11,000 years ago. It came from the Lapa Vermelha IV rock shelter, in Pedro Leopoldo, Minas Gerais, during the 1974 and 1975 excavations led by the French archaeologist Annette Laming-Emperaire. Starting from her, Neves and the geographer Piló trace more than 150 years of research in the region, beginning with <a href="{LUND}">Peter Lund</a>. From skull measurements, they argue for two waves out of Asia: the first, some 14,000 years ago, with features similar to those of Africans and Aboriginal Australians; the second, with features like those of today’s Indigenous peoples. The language is plain. One reviewer regretted the lack of a bibliography and wanted more genetics.</p>'
 '<p>In 2018, two ancient DNA studies changed the conversation. People buried in the same region, more recent than Luzia, had Native American ancestry, like today’s Indigenous peoples, and not that of a separate wave. Luzia’s own DNA was not part of the analyses. The debate goes on: one study indicates that this lineage was largely replaced from about 9,000 years ago, and its co-author Mark Hubbe thinks the book’s model does not necessarily fall. The other found in one person an unexplained genetic signal linked to Australasia (Australia and New Guinea), which the first did not find.</p>',
 '<p>Luzia es el cráneo de una mujer joven que vivió hace unos 11 000 años. Salió del abrigo de Lapa Vermelha IV, en Pedro Leopoldo (Minas Gerais), en las excavaciones de 1974 y 1975 dirigidas por la arqueóloga francesa Annette Laming-Emperaire. A partir de ella, Neves y el geógrafo Piló cuentan más de 150 años de investigación en la región, desde <a href="{LUND}">Peter Lund</a>. Por las medidas de los cráneos, defienden dos oleadas llegadas de Asia: la primera, hace unos 14 000 años, con rasgos parecidos a los de africanos y aborígenes australianos; la segunda, a los de los indígenas de hoy. El lenguaje es sencillo. Una reseña echó en falta una bibliografía y más genética.</p>'
 '<p>En 2018, dos estudios de ADN antiguo cambiaron la conversación. Personas enterradas en la misma región, más recientes que Luzia, tenían origen amerindio, como los indígenas actuales, y no el de una oleada separada. El ADN de la propia Luzia no entró en los análisis. El debate sigue: uno de los estudios indica que aquel linaje fue en gran medida sustituido desde hace unos 9000 años, y su coautor Mark Hubbe cree que el modelo del libro no cae necesariamente. El otro halló en una persona una señal genética ligada a Australasia (Australia y Nueva Guinea), sin explicación, que el primero no encontró.</p>',
 '<p>Luzia est le crâne d’une jeune femme qui vivait il y a environ 11 000 ans. Il a été mis au jour dans l’abri de Lapa Vermelha IV, à Pedro Leopoldo (Minas Gerais), lors des fouilles de 1974 et 1975 dirigées par l’archéologue française Annette Laming-Emperaire. À partir d’elle, Neves et le géographe Piló racontent plus de 150 ans de recherches dans la région, depuis <a href="{LUND}">Peter Lund</a>. D’après les mesures des crânes, ils défendent l’hypothèse de deux vagues venues d’Asie : la première, il y a environ 14 000 ans, aux traits proches de ceux des Africains et des Aborigènes d’Australie ; la seconde, de ceux des Autochtones d’aujourd’hui. La langue est simple. Un compte rendu a regretté l’absence de bibliographie et le peu de génétique.</p>'
 '<p>En 2018, deux études d’ADN ancien ont changé le débat. Des personnes enterrées dans la même région, plus récentes que Luzia, avaient une origine amérindienne, comme les Autochtones actuels, et non celle d’une vague séparée. L’ADN de Luzia elle-même ne figurait pas dans les analyses. La discussion continue : l’une des études indique que cette lignée a été en grande partie remplacée, un processus commencé il y a environ 9 000 ans, et son coauteur Mark Hubbe estime que le modèle du livre ne tombe pas forcément. L’autre a trouvé chez une personne un signal génétique inexpliqué, lié à l’Australasie (Australie et Nouvelle-Guinée), que la première n’a pas retrouvé.</p>']
LIGA = [
 '<p>Este livro entra no caso <a href="{CASO}">Quem chegou primeiro ao Brasil?</a>, da série O Tribunal da História.</p>',
 '<p>This book is part of the case <a href="{CASO}">Who Reached Brazil First?</a>, in the series The Court of History.</p>',
 '<p>Este libro forma parte del caso <a href="{CASO}">¿Quién llegó primero a Brasil?</a>, de la serie El Tribunal de la Historia.</p>',
 '<p>Ce livre accompagne l’affaire <a href="{CASO}">Qui est arrivé le premier au Brésil ?</a>, de la série Le Tribunal de l’Histoire.</p>']
def campos(i, tribunal=True):
    a = AN[i] + (LIGA[i] if tribunal else '')
    a = a.replace('{LUND}', PRE[i] + LUND).replace('{CASO}', PRE[i] + CASO)
    return {**FIXO, 'autor-es': AUTOR[i], 'por-que-ler': esp(PQ[i], i), 'analise': esp(a, i)}
def confere():
    e = []; a, b = ISBN
    if sum((10 - k) * (10 if c == 'X' else int(c)) for k, c in enumerate(a)) % 11: e.append('ISBN-10')
    if sum(int(c) * (3 if k % 2 else 1) for k, c in enumerate(b)) % 10 or b[3:12] != a[:9]: e.append('ISBN-13')
    idx = {x['p'] for x in json.load(open(R + '/../../../v1/busca/indice.json'))['itens']}
    for p in ('/indicacoes-de-literatura/o-povo-de-luzia', LUND):
        if p not in idx: e.append('não está no índice: ' + p)
    for i, l in enumerate(LANG):
        f = campos(i); t = f['analise'] + f['por-que-ler']
        if len(f['por-que-ler']) > 200: e.append((l, 'por-que-ler', len(f['por-que-ler'])))
        if re.search('[—–{}]', t) or t.count('<p>') != 3 or t.count('</p>') != 3 or t.count('<a ') != t.count('</a>'): e.append((l, 'texto'))
        if any(not h.startswith(PRE[i] + '/') for h in re.findall('href="([^"]+)"', t)): e.append((l, 'língua da ligação'))
    return e
if __name__ == '__main__':
    er = confere(); print('erros:', er or 'nenhum')
    if er: raise SystemExit(1)
    iid = sys.argv[1] if len(sys.argv) > 1 else MARCA; trib = 'sem-tribunal' not in sys.argv[2:]
    if iid != MARCA and not re.fullmatch('[0-9a-f]{24}', iid): raise SystemExit('id inválido: ' + iid)
    d = {l: campos(i, trib) for i, l in enumerate(LANG)}
    json.dump(d, open(R + '/livro-4-linguas.json', 'w'), ensure_ascii=False, indent=1)
    json.dump({'colecao': COL, 'itens': [{'id': iid, 'cmsLocaleId': LOC[l], 'fieldData': d[l]} for l in LANG]}, open(FILA, 'w'), ensure_ascii=False)
    print({l: (len(d[l]['por-que-ler']), len(re.sub('<[^>]+>', '', d[l]['analise']))) for l in LANG}, 'id:', iid, 'tribunal:', trib)
