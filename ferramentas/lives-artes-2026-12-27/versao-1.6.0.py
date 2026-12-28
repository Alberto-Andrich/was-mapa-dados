"""28/12/2026: versão 1.6.0 = 1.5.0 + 6 conversas com arte e sem vídeo achado (o Alberto confirmou às 13h16: todas aconteceram). Nomes, datas e ofícios lidos nas artes.
A abertura da página passa a dizer "quase sempre no Instagram" e cita a conversa de 2022 no YouTube. Uso: python3 -B versao-1.6.0.py PASTA (com <id>.png, 1200x1500)."""
import json, os, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(A + '/../../v1/lives') + '/'; S = os.path.abspath(A + '/../../v1/leves-h/lives') + '/'; N = '\u00a0'
T = lambda p, e, s, f: dict(pt=p, en=e, es=s, fr=f.replace(' :', N + ':').replace(' ?', N + '?'))
d = json.load(open(V + 'lives-1.5.0.json', encoding='utf8')); P = d['pessoas']
P['alesilva'] = dict(n=['Ale Silva'], i='casadepedra', q=T('Montanhista e escalador, dono do ginásio Casa de Pedra, em São Paulo, na época da conversa', 'Mountaineer and climber, owner of the Casa de Pedra climbing gym in São Paulo at the time of the conversation', 'Montañista y escalador, dueño del gimnasio Casa de Pedra, en São Paulo, en la época de la conversación', 'Alpiniste et grimpeur, propriétaire de la salle Casa de Pedra, à São Paulo, au moment de la conversation'))
P['lacaz'] = dict(n=['Pedro Lacaz Amaral'], i='geartipsoutdoor', q=T('Pratica atividades ao ar livre desde 1990; sócio da Gear Tips na época da conversa', 'Active outdoors since 1990; partner at Gear Tips at the time of the conversation', 'Practica actividades al aire libre desde 1990; socio de Gear Tips en la época de la conversación', 'Pratique les activités de plein air depuis 1990 ; associé de Gear Tips au moment de la conversation'))
P['rguedes'] = dict(n=['Rodolfo Guedes'], i='montanero.expedicoes', q=T('Guia de montanha, especialista na Serra da Mantiqueira', 'Mountain guide and specialist in the Serra da Mantiqueira', 'Guía de montaña, especialista en la Serra da Mantiqueira', 'Guide de montagne, spécialiste de la Serra da Mantiqueira'))
P['walsh'] = dict(n=['Abelardo Walsh'], i='abelardowalsh', q=T('Diretor audiovisual de projetos socioambientais', 'Audiovisual director of social and environmental projects', 'Director audiovisual de proyectos socioambientales', 'Réalisateur de projets sociaux et environnementaux'))
P['bely'] = dict(n=['Igor Bely'], i='polaris.kotik', q=T('Velejador que já fez mais de 30 viagens à Antártica', 'Sailor with more than 30 voyages to Antarctica', 'Navegante con más de 30 viajes a la Antártida', 'Navigateur qui compte plus de 30 voyages en Antarctique'), u='/aventureiros-e-exploradores/igor-bely')
P['andrich'] = dict(n=['Alberto Andrich'], i='al_andrich')
L = lambda i, c, k, a, t: dict(id=i, d=i[:10], p=[], c=c, k=k, a=a, t=t, r=1)
novas = [
 L('2020-05-26-ale-silva', ['alesilva'], 'montanha', 'lorneguide', T('Escalando em ginásios', 'Climbing in gyms', 'Escalar en gimnasios', 'Grimper en salle')),
 L('2020-05-27-sergio-espada', ['espada'], 'natureza', 'lorneguide', T('Projeto Parques Nacionais', 'The Parques Nacionais project', 'El proyecto Parques Nacionais', 'Le projet Parques Nacionais')),
 L('2020-05-29-pedro-lacaz-amaral', ['lacaz'], 'trilha', 'lorneguide', T('Equipamentos para trekking', 'Trekking gear', 'Equipos para trekking', 'L’équipement de trekking')),
 L('2020-05-30-rodolfo-guedes', ['rguedes'], 'natureza', 'lorneguide', T('Mínimo impacto', 'Minimum impact', 'Mínimo impacto', 'Impact minimal')),
 L('2020-05-31-abelardo-walsh', ['walsh'], 'natureza', 'marcellaoutdoor', T('Produção audiovisual socioambiental', 'Social and environmental filmmaking', 'Producción audiovisual socioambiental', 'Filmer les enjeux sociaux et environnementaux')),
 L('2022-05-31-rota-polar', ['pandiani', 'bely', 'socci', 'andrich'], 'frio', 'marcellaoutdoor', T('Diálogos da WAS: Rota Polar', 'WAS Dialogues: the Polar Route', 'Diálogos de la WAS: Ruta Polar', 'Dialogues de la WAS : la Route polaire'))]
ids = {l['id'] for l in d['lives']}
for l in novas:
    i = l['id']; assert i not in ids and l['k'] in d['categorias'] and l['a'] in d['anfitrioes']
    im = Image.open(os.path.join(sys.argv[1], i + '.png')).convert('RGB'); assert im.size == (1200, 1500)
    for w in (640, 320): im.resize((w, w * 5 // 4), Image.LANCZOS).save(f'{S}{i}-{w}.webp', 'WEBP', quality=82, method=6)
d['lives'] += novas; s = json.dumps(d, ensure_ascii=False, separators=(',', ':')); assert '\u2014' not in s
open(V + 'lives-1.6.0.json', 'w', encoding='utf8').write(s)
open(V + 'lives-1.6.0.js', 'w', encoding='utf8').write(open(V + 'lives-1.5.0.js', encoding='utf8').read().replace('1.5.0', '1.6.0'))
TR = {
 'pt': [('ao vivo, no Instagram, com', 'ao vivo, quase sempre no Instagram, com'), ('As conversas de abril e do começo de maio ainda não têm vídeo.', 'Muitas conversas de abril e de maio ainda não têm vídeo. Em 2022, os Diálogos da WAS sobre a Rota Polar foram ao ar no YouTube.')],
 'en': [('holding live conversations on Instagram with', 'holding live conversations, mostly on Instagram, with'), ('The conversations from April and early May do not have a video yet.', 'Many of the conversations from April and May do not have a video yet. In 2022, the WAS Dialogues about the Polar Route went out on YouTube.')],
 'es': [('en vivo, en Instagram, con', 'en vivo, casi siempre en Instagram, con'), ('Las conversaciones de abril y principios de mayo todavía no tienen video.', 'Muchas conversaciones de abril y de mayo todavía no tienen video. En 2022, los Diálogos de la WAS sobre la Ruta Polar se transmitieron en YouTube.')],
 'fr': [('en direct, sur Instagram, avec', 'en direct, presque toujours sur Instagram, avec'), ('Les conversations d’avril et du début du mois de mai n’ont pas encore de vidéo.', 'Beaucoup de conversations d’avril et de mai n’ont pas encore de vidéo. En 2022, les Dialogues de la WAS sur la Route polaire ont été diffusés sur YouTube.')]}
for l, tr in TR.items():
    p = open(f'{V}pagina-1.5.0-{l}.js', encoding='utf8').read().replace('lives-1.5.0.js', 'lives-1.6.0.js')
    for a, b in tr: assert p.count(a) == 1, (l, a); p = p.replace(a, b)
    open(f'{V}pagina-1.6.0-{l}.js', 'w', encoding='utf8').write(p)
print(len(d['lives']))
