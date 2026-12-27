"""Monta ferramentas/cms/fila/perfis-antartica-2.json: Mikhail Lazarev de acordo com o caso who-saw-antarctica-first-1820 (27/12/2026).
Uso: python3 -B monta_lazarev.py <leitura.json>   (lista de registros do CMS). Depois: python3 -B verifica.py <leitura.json> perfis-antartica-2.json"""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + '/../../..')
SAIDA = RAIZ + '/ferramentas/cms/fila/perfis-antartica-2.json'
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
def h(v): return hashlib.sha256(json.dumps(v, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def lk(pre, texto): return f"<a href='{pre}/court-of-history/who-saw-antarctica-first-1820' class='dw-link'>{texto}</a>"
WAS = {
 'pt': 'A WAS conta essa disputa em ' + lk('', 'O Tribunal da História') + '.',
 'en': 'The WAS tells the story of this dispute in ' + lk('/en', 'The Court of History') + '.',
 'es': 'La WAS cuenta esta disputa en ' + lk('/es', 'El Tribunal de la Historia') + '.',
 'fr': 'La WAS raconte ce débat dans ' + lk('/fr', 'Le Tribunal de l’Histoire') + '.'}
T = {'pt': [
 ("expedição russa que, em 28 de janeiro de 1820, viu pela primeira vez a borda do continente antártico.", "expedição russa apontada por muitos historiadores como a primeira a ver a borda do continente antártico, em 27 de janeiro de 1820 (28, na data comemorada na Rússia)."),
 ("Em 28 de janeiro de 1820, a cerca de 69 graus sul, os dois navios viram uma imensa parede de gelo: a borda de uma plataforma presa ao continente, hoje chamada Fimbul.", "Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), a cerca de 69 graus sul, os dois navios encontraram muito gelo. Para muitos historiadores, era a borda de uma plataforma presa ao continente, hoje chamada Fimbul."),
 (">latitude aproximada da primeira vista do gelo continental<", ">latitude aproximada do gelo visto em janeiro de 1820<"),
 ("A data de 28 de janeiro de 1820 é uma das mais discutidas da história polar, porque três expedições viram terras antárticas em poucos meses.</p>", "O fim de janeiro de 1820 é um dos momentos mais discutidos da história polar, porque três expedições viram terras antárticas em poucos meses. " + WAS['pt'] + "</p>"),
 ("Os diários de bordo registram que, em 28 de janeiro de 1820, os navios de Bellingshausen e Lazarev chegaram a uma barreira de gelo contínua, perto de 69 graus sul.", "Os relatos da expedição contam que, no fim de janeiro de 1820, os navios de Bellingshausen e Lazarev encontraram muito gelo perto de 69 graus sul. Os diários de bordo não chegaram até nós."),
 ("conta como “ver o continente”. Dois dias depois, em 30 de janeiro, o britânico", "conta como “ver o continente”. Rip Bulkeley concluiu em 2019 que os russos só viram a costa de gelo em fevereiro. Em 30 de janeiro, três dias depois da data mais usada para os russos, o britânico"),
 (">Avista a borda do continente antártico em 28 de janeiro.<", ">Avista a borda do continente antártico em 27 de janeiro, segundo muitos historiadores (a Rússia comemora no dia 28).<")],
'en': [
 ("Russian expedition that, on 28 January 1820, first saw the edge of the Antarctic continent.", "Russian expedition that many historians regard as the first to see the edge of the Antarctic continent, on 27 January 1820 (the 28th, the date marked in Russia)."),
 ("On 28 January 1820, at about 69 degrees south, the two ships saw an immense wall of ice: the edge of a shelf attached to the continent, now called the Fimbul Ice Shelf.", "On 27 January 1820 (the 28th, the date marked in Russia), at about 69 degrees south, the two ships met a great deal of ice. For many historians, it was the edge of a shelf attached to the continent, now called the Fimbul Ice Shelf."),
 (">approximate latitude of the first sighting of continental ice<", ">approximate latitude of the ice seen in January 1820<"),
 ("The date of 28 January 1820 is one of the most argued-over in polar history, because three expeditions saw Antarctic land within a few months.</p>", "The end of January 1820 is one of the most argued-over moments in polar history, because three expeditions saw Antarctic land within a few months. " + WAS['en'] + "</p>"),
 ("The logs record that on 28 January 1820 the ships of Bellingshausen and Lazarev reached a continuous ice barrier near 69 degrees south.", "The accounts of the expedition say that at the end of January 1820 the ships of Bellingshausen and Lazarev met a great deal of ice near 69 degrees south. The logbooks have not come down to us."),
 ("counts as “seeing the continent”. Two days later, on 30 January, the Briton", "counts as “seeing the continent”. Rip Bulkeley concluded in 2019 that the Russians saw the coast of ice only in February. On 30 January, three days after the date most often given for the Russians, the Briton"),
 (">Sights the edge of the Antarctic continent on 28 January.<", ">Sights the edge of the Antarctic continent on 27 January, according to many historians (Russia marks the 28th).<")],
'es': [
 ("expedición rusa que, el 28 de enero de 1820, vio por primera vez el borde del continente antártico.", "expedición rusa que muchos historiadores señalan como la primera en ver el borde del continente antártico, el 27 de enero de 1820 (el 28, en la fecha que celebra Rusia)."),
 ("El 28 de enero de 1820, hacia los 69 grados sur, los dos barcos vieron una inmensa pared de hielo: el borde de una plataforma unida al continente, hoy llamada Fimbul.", "El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia), hacia los 69 grados sur, los dos barcos encontraron mucho hielo. Para muchos historiadores, era el borde de una plataforma unida al continente, hoy llamada Fimbul."),
 (">latitud aproximada del primer avistamiento del hielo continental<", ">latitud aproximada del hielo visto en enero de 1820<"),
 ("La fecha del 28 de enero de 1820 es una de las más discutidas de la historia polar, porque tres expediciones vieron tierras antárticas en pocos meses.</p>", "El final de enero de 1820 es uno de los momentos más discutidos de la historia polar, porque tres expediciones vieron tierras antárticas en pocos meses. " + WAS['es'] + "</p>"),
 ("Los diarios de a bordo registran que, el 28 de enero de 1820, los barcos de Bellingshausen y Lázarev llegaron a una barrera de hielo continua, cerca de los 69 grados sur.", "Los relatos de la expedición cuentan que, a finales de enero de 1820, los barcos de Bellingshausen y Lázarev encontraron mucho hielo cerca de los 69 grados sur. Los diarios de a bordo no han llegado hasta nosotros."),
 ("cuenta como “ver el continente”. Dos días después, el 30 de enero, el británico", "cuenta como “ver el continente”. Rip Bulkeley concluyó en 2019 que los rusos no vieron la costa de hielo hasta febrero. El 30 de enero, tres días después de la fecha más usada para los rusos, el británico"),
 (">Avista el borde del continente antártico el 28 de enero.<", ">Avista el borde del continente antártico el 27 de enero, según muchos historiadores (Rusia celebra el día 28).<")],
'fr': [
 ("l’expédition russe qui, le 28 janvier 1820, vit pour la première fois le bord du continent antarctique.", "l’expédition russe que beaucoup d’historiens considèrent comme la première à avoir vu le bord du continent antarctique, le 27 janvier 1820 (le 28, à la date que retient la Russie)."),
 ("Le 28 janvier 1820, vers 69 degrés sud, les deux navires virent un immense mur de glace : le bord d’une plate-forme attachée au continent, aujourd’hui appelée Fimbul.", "Le 27 janvier 1820 (le 28, à la date que retient la Russie), vers 69 degrés sud, les deux navires rencontrèrent beaucoup de glace. Pour beaucoup d’historiens, c’était le bord d’une plate-forme attachée au continent, aujourd’hui appelée Fimbul."),
 (">latitude approximative de la première vue de la glace continentale<", ">latitude approximative de la glace vue en janvier 1820<"),
 ("La date du 28 janvier 1820 est l’une des plus discutées de l’histoire polaire, car trois expéditions virent des terres antarctiques en quelques mois.</p>", "La fin de janvier 1820 est l’un des moments les plus discutés de l’histoire polaire, car trois expéditions virent des terres antarctiques en quelques mois. " + WAS['fr'] + "</p>"),
 ("Les journaux de bord indiquent que, le 28 janvier 1820, les navires de Bellingshausen et de Lazarev atteignirent une barrière de glace continue, près de 69 degrés sud.", "Les récits de l’expédition racontent qu’à la fin de janvier 1820, les navires de Bellingshausen et de Lazarev rencontrèrent beaucoup de glace près de 69 degrés sud. Les journaux de bord ne nous sont pas parvenus."),
 ("revient à « voir le continent ». Deux jours plus tard, le 30 janvier, le Britannique", "revient à « voir le continent ». Rip Bulkeley conclut en 2019 que les Russes ne virent la côte de glace qu’en février. Le 30 janvier, trois jours après la date la plus souvent retenue pour les Russes, le Britannique"),
 (">Aperçoit le bord du continent antarctique le 28 janvier.<", ">Aperçoit le bord du continent antarctique le 27 janvier, selon beaucoup d’historiens (la Russie retient le 28).<")]}
if __name__ == '__main__':
    itens = []
    for i in sorted(json.load(open(sys.argv[1])), key=lambda x: list(LOC).index(x['cmsLocaleId'])):
        fd, l = i['fieldData'], LOC[i['cmsLocaleId']]; assert fd['slug'] == 'mikhail-lazarev'
        itens.append({'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'slug': fd['slug'], 'lingua': l, 'antes_sha256': {'corpo': h(fd['corpo'])}, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in T[l]]})
    aviso = ('Perfil de Mikhail Lazarev de acordo com o caso do Tribunal da História who-saw-antarctica-first-1820, no mesmo dia da perfis-antartica-1. '
             'Gravar e publicar JUNTO com o caso: a ligação nova dá 404 enquanto ele não estiver no ar. Só o corpo muda. Corrige também um erro de fato: os diários de bordo russos não chegaram até nós.')
    json.dump({'colecao': '6b0837c0a87db1ef502abe95', 'aviso': aviso, 'itens': itens}, open(SAIDA, 'w'), ensure_ascii=False, indent=1); print('itens', len(itens), 'trocas', sum(len(x['trocas']) for x in itens))
