"""Fila do Puncak Jaya: queda de pedras, segundo o ExplorersWeb (Alberto, 26/12/2026, 21h59: aceita essa fonte). Uso: python3 -B monta_fila.py
Texto de hoje = cópia de antes da gravação das 21h27 (00h27 UTC) + a fila conteudo-solto-5-puncak-jaya, gravada em seguida."""
import gzip, hashlib, json, os
RZ = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..') + '/'; NOME = 'respostas-2159-puncak-jaya'
h = lambda v: hashlib.sha256(json.dumps(v or None, ensure_ascii=False, sort_keys=True).encode()).hexdigest()  # igual ao confere_trava.py
VELHA = json.load(open(RZ + 'ferramentas/cms/fila/conteudo-solto-5-puncak-jaya.json')); BK = {(x['id'], x['cmsLocaleId']): x['fieldData'] for x in json.load(gzip.open(RZ + 'backup-webflow/cms-gravar/conteudo-solto-5-puncak-jaya-0027.json.gz', 'rt', encoding='utf-8'))}
def hoje():
    """fieldData de cada língua como deve estar no CMS agora"""
    S = {}
    for i in VELHA['itens']:
        fd = dict(BK[i['id'], i['cmsLocaleId']]); c = fd['corpo']
        for t in i['trocas']: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
        S[i['id'], i['cmsLocaleId']] = dict(fd, corpo=c, **i['fieldData'])
    return S
N = '\u00a0'; URL = 'https://explorersweb.com/carstensz-pyramid-a-climbers-guide/'; FIM = '<p class="dw-small"><a href="https://www.kehutanan.go.id/s/uploads/SOP_final_JS_13_Agustus_20_34_d35a6577a5.pdf"'
T = {  # (frase de hoje, frase nova), (conferido hoje, novo), texto do link nas Fontes
 'pt': (('Não achamos aviso oficial sobre queda de pedra nesta parede; pergunte à agência.', 'Nesta montanha, a queda de pedras é relativamente comum, segundo o ExplorersWeb, site de notícias de expedições (13 de março de 2025). Não achamos aviso oficial sobre isso; pergunte à agência.'),
        ('Capacete e grau da rota conferidos em', 'Capacete, queda de pedras e grau da rota conferidos em'), 'ExplorersWeb, guia da Pirâmide Carstensz para escaladores, em inglês (13/03/2025)'),
 'en': (('We found no official warning about rockfall on this face; ask your operator.', 'On this mountain, rockfall is somewhat common, according to ExplorersWeb, an expedition news site (13 March 2025). We found no official warning about it; ask your operator.'),
        ('Helmet advice and route grade checked on', 'Helmet advice, rockfall and route grade checked on'), 'ExplorersWeb, climber’s guide to Carstensz Pyramid (13 March 2025)'),
 'es': (('No encontramos ningún aviso oficial sobre caída de piedras en esta pared; pregunta a la agencia.', 'En esta montaña, la caída de piedras es relativamente común, según ExplorersWeb, sitio de noticias de expediciones (13 de marzo de 2025). No encontramos ningún aviso oficial sobre eso; pregunta a la agencia.'),
        ('Casco y grado de la ruta verificados el', 'Casco, caída de piedras y grado de la ruta verificados el'), 'ExplorersWeb, guía de la Pirámide de Carstensz para escaladores, en inglés (13/03/2025)'),
 'fr': ((f'Nous n’avons trouvé aucun avis officiel sur les chutes de pierres dans cette paroi{N}; demandez à l’agence.', f'Sur cette montagne, les chutes de pierres sont relativement fréquentes, selon ExplorersWeb, un site d’actualité des expéditions (13 mars 2025). Nous n’avons trouvé aucun avis officiel à ce sujet{N}; demandez à l’agence.'),
        ('Casque et grade de la voie vérifiés le', 'Casque, chutes de pierres et grade de la voie vérifiés le'), 'ExplorersWeb, guide de la pyramide Carstensz pour les grimpeurs, en anglais (13/03/2025)')}
if __name__ == '__main__':
    H = hoje(); itens = []
    for i in VELHA['itens']:
        l = i['lingua']; fr, cf, tx = T[l]; c = H[i['id'], i['cmsLocaleId']]['corpo']
        tr = [fr, cf, (FIM, f'<p class="dw-small"><a href="{URL}" class="dw-link" target="_blank" rel="noopener">{tx}</a></p>' + FIM)]
        for a, _ in tr: assert c.count(a) == 1, (l, c.count(a), a)
        assert URL not in c
        itens.append({'id': i['id'], 'cmsLocaleId': i['cmsLocaleId'], 'slug': i['slug'], 'lingua': l, 'trocas': [{'antes': a, 'depois': d} for a, d in tr], 'antes_sha256': {'corpo': h(c)}, 'fieldData': {}})
    json.dump({'colecao': VELHA['colecao'], 'aviso': 'Puncak Jaya: queda de pedras segundo o ExplorersWeb. Guia: ferramentas/respostas-2159-2026-12-26/LEIA.md. gravar.py em teste; ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>; gravar só com PODE GRAVAR.', 'itens': itens}, open(f'{RZ}ferramentas/cms/fila/{NOME}.json', 'w'), ensure_ascii=False, indent=1)
    print(NOME, len(itens), 'itens', sum(len(i['trocas']) for i in itens), 'trocas')
