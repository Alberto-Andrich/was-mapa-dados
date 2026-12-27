"""Frases que se repetem nos guias "não vá"."""
from base import LS
from monta import q4
G = {'eua': q4('Os Estados Unidos\nThe United States\nEstados Unidos\nLes États-Unis')}
R3 = q4("""Os Estados Unidos, o Reino Unido e o Canadá desaconselham qualquer viagem ao país.
The United States, the United Kingdom and Canada advise against all travel to the country.
Estados Unidos, el Reino Unido y Canadá desaconsejan cualquier viaje al país.
Les États-Unis, le Royaume-Uni et le Canada déconseillent tout voyage dans le pays.""")
FIM = {'usted': q4("""Avisos lidos em 26 de dezembro de 2026. Veja a <a href="#ID" class="dw-link">SIT</a> e confirme no aviso do seu governo.
Advisories read on 26 December 2026. See the <a href="#ID" class="dw-link">SIT</a> and check your own government’s advice.
Avisos leídos el 26 de diciembre de 2026. Vea la <a href="#ID" class="dw-link">SIT</a> y confirme en el aviso de su gobierno.
Avis lus le 26 décembre 2026. Voyez la <a href="#ID" class="dw-link">SIT</a> et vérifiez l’avis de votre gouvernement.""")}
FIM['tu'] = dict(FIM['usted'], es='Avisos leídos el 26 de diciembre de 2026. Mira la <a href="#ID" class="dw-link">SIT</a> y confirma en el aviso de tu gobierno.')
SITN = q4('situação atual\ncurrent situation\nsituación actual\nsituation actuelle'); SEGN = q4('seção Segurança\nSafety section\nsección Seguridad\nrubrique Sécurité')
def nota(titulo, texto, trato='usted', id='aviso', nome=SITN):
    a = q4(titulo); t = q4(texto) if isinstance(texto, str) else texto
    return {l: f'<strong>{a[l]}</strong> {t[l]} ' + FIM[trato][l].replace('ID', id, 1).replace('SIT', nome[l]) for l in LS}
OUT = q4('Outros riscos do lugar.\nOther local risks.\nOtros riesgos del lugar.\nAutres risques sur place.')
def par(texto, *mais):
    t = q4(texto); return {l: f'<strong>{OUT[l]}</strong> ' + ' '.join([t[l]] + [m[l] for m in mais]) for l in LS}
_m = """quem precisa ir deve falar antes com um médico sobre o remédio preventivo, usar repelente e mosquiteiro e procurar atendimento na hora se tiver febre, mesmo meses depois de voltar.
anyone who has to go should ask a doctor beforehand about preventive medicine, use repellent and a mosquito net, and get care at once for any fever, even months after returning.
quien tenga que ir debe consultar antes con un médico sobre la medicación preventiva, usar repelente y mosquitero y pedir atención de inmediato si tiene fiebre, incluso meses después de volver.
toute personne obligée de s’y rendre doit consulter un médecin avant le départ au sujet du traitement préventif, utiliser un répulsif et une moustiquaire, et se faire soigner sans attendre en cas de fièvre, même des mois après le retour."""
_m = q4(_m); _p = q4('A malária é um risco no país:\nMalaria is a risk in the country:\nLa malaria es un riesgo en el país:\nLe paludisme est un risque dans le pays :'); _q = q4('Há malária em partes do país:\nMalaria is present in parts of the country:\nHay malaria en partes del país:\nLe paludisme est présent dans certaines régions du pays :')
MAL = {l: _p[l] + ' ' + _m[l] for l in LS}; MALP = {l: _q[l] + ' ' + _m[l] for l in LS}
def canada(slug, nomes, data=None):
    n = q4(nomes); d = (lambda a: f' ({a} {data})') if data else (lambda a: '')
    return ('https://travel.gc.ca/destinations/' + slug, {'pt': f"Governo do Canadá, conselhos de viagem: {n['pt']}{d('atualizado em')}, consultado em 26/12/2026", 'en': f"Government of Canada, travel advice: {n['en']}{d('updated')}, checked 26/12/2026",
            'es': f"Gobierno de Canadá, consejos de viaje: {n['es']}{d('actualizado el')}, consultado el 26/12/2026", 'fr': f"Gouvernement du Canada, conseils aux voyageurs : {n['fr']}{d('mis à jour le')}, consulté le 26/12/2026"})
def fonte(url, s): return (url, q4(s))
CDCCALOR = fonte('https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/heat-and-cold-illness-in-travelers.html', """CDC (Estados Unidos), doenças do calor e do frio em viajantes, consultado em 26/12/2026
CDC (United States), heat and cold illness in travelers, checked 26/12/2026
CDC (Estados Unidos), enfermedades por calor y frío en viajeros, consultado el 26/12/2026
CDC (États-Unis), maladies liées à la chaleur et au froid chez les voyageurs, consulté le 26/12/2026""")
CDCALT = fonte('https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html', """CDC (Estados Unidos), viagem a grande altitude, consultado em 26/12/2026
CDC (United States), high-altitude travel and altitude illness, checked 26/12/2026
CDC (Estados Unidos), viajes a gran altitud, consultado el 26/12/2026
CDC (États-Unis), voyage en haute altitude, consulté le 26/12/2026""")
def s(titulo, texto): return (q4(titulo) if titulo else None, q4(texto))
def comp(antes, novo):
    """completa uma frase que já está em Segurança, sem item novo"""
    a = q4(antes); n = q4(novo); return {l: [(a[l], a[l] + ' ' + n[l])] for l in LS}
ESCALADA = fonte('https://www.nps.gov/subjects/climbing/staying-safe.htm', """Serviço de Parques dos Estados Unidos (NPS), segurança na escalada (7/6/2021), consultado em 26/12/2026
US National Park Service (NPS), climbing safety (7/6/2021), checked 26/12/2026
Servicio de Parques de Estados Unidos (NPS), seguridad en la escalada (7/6/2021), consultado el 26/12/2026
Service des parcs des États-Unis (NPS), sécurité en escalade (7/6/2021), consulté le 26/12/2026""")
FENDA = fonte('https://www.nps.gov/articles/crevasses.htm', """Serviço de Parques dos Estados Unidos (NPS), fendas escondidas em geleiras (2018), consultado em 26/12/2026
US National Park Service (NPS), hidden crevasses in glaciers (2018), checked 26/12/2026
Servicio de Parques de Estados Unidos (NPS), grietas ocultas en glaciares (2018), consultado el 26/12/2026
Service des parcs des États-Unis (NPS), crevasses cachées dans les glaciers (2018), consulté le 26/12/2026""")
CDCMERG = fonte('https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/scuba-diving-decompression-illness-and-other-dive-related-injuries.html', """CDC (Estados Unidos), mergulho e doença descompressiva, consultado em 26/12/2026
CDC (United States), scuba diving and decompression illness, checked 26/12/2026
CDC (Estados Unidos), buceo y enfermedad descompresiva, consultado el 26/12/2026
CDC (États-Unis), plongée et maladie de décompression, consulté le 26/12/2026""")
