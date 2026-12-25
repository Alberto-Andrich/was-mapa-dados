"""Aplica as correções seguras da segunda leitura (SEGUNDA-LEITURA.md).
Lê historias-2026-12-25.json (não altera) e gera historias-2026-12-25-b.json.
Cada "antes" tem de existir UMA vez no campo; se não, para sem gravar nada.
Correção em "historia" vale também para "historia-html" (o mesmo texto, sem marcação).
Uso: python3 aplicar_leitura.py"""
import copy, html, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTRADA = AQUI / 'historias-2026-12-25.json'
SAIDA = AQUI / 'historias-2026-12-25-b.json'
LOCALES = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc',
           'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
H, K = 'historia', 'keywords'

# (língua, slug, campo, antes, depois, motivo)
CORRECOES = [
 # português
 ('pt','paepalanthus',K,'Sempre Viva','Sempre-viva','hífen obrigatório'),
 ('pt','nos-trilhos-da-vida',H,'e pedi para fazer a foto','e pedi que fizesse a foto','"pedi para fazer" deixava dúvida sobre quem fez a foto'),
 ('pt','nos-trilhos-da-vida',H,'e paz, que não era bem a mensagem','e paz, o que não era bem a mensagem','o "que" retoma a frase inteira'),
 ('pt','o-arco-de-pedras-secas',H,'pequenas caverninhas','pequenas cavernas','diminutivo repetido'),
 ('pt','o-arco-de-pedras-secas',H,'sem buscar o colorido que já é a rotina de sempre','sem buscar o colorido de sempre','"rotina de sempre" é redundante e "rotina" já aparece antes'),
 ('pt','o-arco-de-pedras-secas',H,'Na vida marinha mais abundante, podemos citar','Entre a vida marinha mais abundante, podemos citar','regência'),
 ('pt','o-arco-de-pedras-secas',H,'não deixava ninguém se aproximar tanto','não deixava ninguém se aproximar muito','"tanto" pedia uma comparação'),
 ('pt','onca-pintada',H,'que as pesquisas erraram quanto','que as pesquisas tinham errado quanto','tempo verbal'),
 ('pt','onca-pintada',K,'Panthera Onca','Panthera onca','nome científico'),
 ('pt','onca-pintada',K,'Exploração.\n.','Exploração.','ponto e linha sobrando'),
 ('pt','de-volta-as-origens-da-terra',H,'Caminhar, em alguns dos vulcões, por entre os labirintos esculpidos pela erosão natural é uma experiência única.','Em alguns dos vulcões, caminhar por entre os labirintos esculpidos pela erosão natural é uma experiência única.','ordem mais clara'),
 ('pt','de-volta-as-origens-da-terra',H,'uma autêntica aventura de exploração, digna','uma autêntica aventura, digna','"explorar... exploração" na mesma frase'),
 ('pt','caiaque-vs-lava',H,'para pegar uma luz boa para fotografar a lava','para pegar uma luz boa e fotografar a lava','"para... para"'),
 ('pt','caiaque-vs-lava',H,'Foi uma ação de reflexo no momento.','Foi um ato reflexo, do momento.','expressão correta'),
 ('pt','caiaque-vs-lava',H,'mas até hoje ainda a vendo','mas até hoje a vendo','"até hoje ainda" é redundante'),
 ('pt','pedalando-na-agua',H,'até que chegasse um novo cartão do Brasil','até o novo cartão vir do Brasil','repetia "até que chegasse um novo" da frase anterior'),
 ('pt','pedalando-na-agua',H,'eu poderia definir monções como','eu poderia definir as monções como','falta o artigo'),
 ('pt','escoltado-no-iemen',H,'estava ali e era o segundo país com mais armas por habitante do mundo','estava ali e o Iêmen era o segundo país do mundo com mais armas por habitante','do jeito que estava, o sujeito era "o islamismo"'),
 ('pt','escoltado-no-iemen',H,'bastava eu apontar minha câmera para eles para obter sorrisos','bastava eu lhes apontar a câmera para obter sorrisos','"para eles para obter"'),
 ('pt','escoltado-no-iemen',H,'Todos pararam o que estavam fazendo','Eles pararam o que estavam fazendo','repetia o "todos" da frase anterior'),
 # inglês
 ('en','nos-trilhos-da-vida',H,'so I asked for the photo to be taken','so I asked them to take the photo','acompanha o português corrigido'),
 ('en','o-arco-de-pedras-secas',H,'which I didn’t know yet','which I had yet to visit','natural em inglês'),
 ('en','onca-pintada',H,'the research had got the population density','the research had gotten the population density','inglês americano, como no resto'),
 ('en','de-volta-as-origens-da-terra',H,'a genuine adventure of exploration, worthy','a genuine adventure, worthy','acompanha o português corrigido'),
 ('en','caiaque-vs-lava',H,'because there was no water in the waterfalls','because the waterfalls were short of water','o original diz "falta de água", não ausência total'),
 ('en','escoltado-no-iemen',H,'was there, and it had the second-highest number','was there, and Yemen had the second-highest number','"it" ficava ambíguo'),
 ('en','uma-manha-especial',H,'a mixture of conquest, of overcoming limits','a mixture of achievement, of overcoming limits','"conquest" é conquista militar'),
 ('en','uma-manha-especial',H,'what I felt at that dawn','what I felt that dawn','natural em inglês'),
 # espanhol
 ('es','porta-aberta-nas-alturas',H,'adrenalina y arrebato','adrenalina y éxtasis','"arrebato" lembra ataque de raiva'),
 ('es','sol-sob-a-agua',H,'quedó en evidencia y dio','resaltó y dio','"quedar en evidencia" é passar vergonha'),
 ('es','nos-trilhos-da-vida',H,'la paz, que no era precisamente','la paz, lo que no era precisamente','acompanha o português corrigido'),
 ('es','o-arco-de-pedras-secas',H,'con la bellísima Pedras Secas como protagonista, que yo aún no conocía','que tendría como protagonista a la bellísima Pedras Secas, que yo aún no conocía','"que no conocía" ficava ligado a "protagonista"'),
 ('es','o-arco-de-pedras-secas',H,'sin buscar el colorido que ya es la rutina de siempre','sin buscar el colorido de siempre','acompanha o português corrigido'),
 ('es','de-volta-as-origens-da-terra',H,'Caminar, en algunos de los volcanes, entre los laberintos','En algunos de los volcanes, caminar entre los laberintos','acompanha o português corrigido'),
 ('es','de-volta-as-origens-da-terra',H,'una auténtica aventura de exploración, digna','una auténtica aventura, digna','acompanha o português corrigido'),
 ('es','caiaque-vs-lava',H,'un nativo nos llamó para conocer','un lugareño nos invitó a conocer','natural em espanhol; igual a "local" (en) e "habitant" (fr)'),
 ('es','caiaque-vs-lava',H,'para tener buena luz para fotografiar la lava','para tener buena luz y fotografiar la lava','"para... para"'),
 ('es','escoltado-no-iemen',H,'estaba allí y era el segundo país con más armas por habitante del mundo','estaba allí y Yemen era el segundo país del mundo con más armas por habitante','acompanha o português corrigido'),
 ('es','escoltado-no-iemen',H,'Todos dejaron lo que estaban haciendo','Dejaron lo que estaban haciendo','repetia "todos juntos. Todos"'),
 ('es','uma-manha-especial',H,'una mezcla de conquista, superación','una mezcla de logro, superación','"conquista" soa militar'),
 # francês
 ('fr','porta-aberta-nas-alturas',H,'par le dessus','d’en haut','expressão natural'),
 ('fr','vestidos-e-tubaroes',H,'car elle y travaille depuis longtemps','car elle travaille dans ce domaine depuis longtemps','"y" parecia dizer "nas Bahamas"'),
 ('fr','nos-trilhos-da-vida',H,'cette image a pris sa propre vie','cette image s’est mise à vivre sa propre vie','cópia da expressão portuguesa'),
 ('fr','o-arco-de-pedras-secas',H,'une excellente visibilité la plus grande partie de l’année','une excellente visibilité pendant la plus grande partie de l’année','falta a preposição'),
 ('fr','o-arco-de-pedras-secas',H,'sans chercher les couleurs vives qui sont déjà la routine de toujours','sans chercher les couleurs vives de toujours','acompanha o português corrigido'),
 ('fr','de-volta-as-origens-da-terra',H,'se transforment en la fameuse pierre ponce','deviennent la fameuse pierre ponce','"en la" não se usa'),
 ('fr','de-volta-as-origens-da-terra',H,'une authentique aventure d’exploration, digne','une authentique aventure, digne','acompanha o português corrigido'),
 ('fr','uma-manha-especial',H,'un mélange de conquête, de dépassement','un mélange de réussite, de dépassement','"conquête" soa militar'),
]

def tags_ok(t):
    pilha, erros = [], []
    class P(HTMLParser):
        def handle_starttag(self, tag, attrs): pilha.append(tag)
        def handle_endtag(self, tag):
            if not pilha or pilha.pop() != tag: erros.append(tag)
    p = P(); p.feed(t); p.close()
    return not pilha and not erros

def limpo(t):
    return re.sub(r'[\s"“”«»]', '', html.unescape(re.sub('<[^>]+>', '', t)))

def main():
    orig = json.loads(ENTRADA.read_text(encoding='utf-8'))
    nova = copy.deepcopy(orig)
    idx = {(i['slug'], i['lingua']): i for i in nova['itens']}
    falhas = []
    for lingua, slug, campo, antes, depois, _ in CORRECOES:
        fd = idx[(slug, lingua)]['fieldData']
        for c in ([H, 'historia-html'] if campo == H else [campo]):
            n = fd[c].count(antes)
            if n != 1: falhas.append((lingua, slug, c, n, antes)); continue
            fd[c] = fd[c].replace(antes, depois)
    # validação
    if len(nova['itens']) != 48 or len(idx) != 48: falhas.append('não são 48 itens')
    for a, b in zip(orig['itens'], nova['itens']):
        q = (b['slug'], b['lingua'])
        if {k: v for k, v in a.items() if k != 'fieldData'} != {k: v for k, v in b.items() if k != 'fieldData'}: falhas.append((q, 'id, língua, slug ou trava mudou'))
        if list(a['fieldData']) != list(b['fieldData']): falhas.append((q, 'campos mudaram'))
        if set(b['fieldData']) != set(b['antes_sha256']): falhas.append((q, 'campo fora da trava'))
        if b['cmsLocaleId'] != LOCALES[b['lingua']]: falhas.append((q, 'língua e locale não batem'))
        if not tags_ok(b['fieldData'][H]): falhas.append((q, 'HTML quebrado'))
        if limpo(b['fieldData'][H]) != limpo(b['fieldData']['historia-html']): falhas.append((q, 'historia e historia-html diferentes'))
        if re.search('[—–]', json.dumps(b['fieldData'], ensure_ascii=False)): falhas.append((q, 'travessão'))
    if falhas:
        print('FALHOU, nada foi gravado:'); [print(' ', f) for f in falhas]; sys.exit(1)
    SAIDA.write_text(json.dumps(nova, ensure_ascii=False, indent=1), encoding='utf-8')
    json.loads(SAIDA.read_text(encoding='utf-8'))
    mud = sum(a != b for a, b in zip(orig['itens'], nova['itens']))
    print('OK', len(CORRECOES), 'correções,', mud, 'itens mudados,', len(nova['itens']), 'itens em', SAIDA.name)

if __name__ == '__main__': main()
