"""Versões novas de 26/12/2026, noite: "Igor Bely", rótulo "Explorador WAS" e aviso no cartão dos trilhos. Guia: LEIA.md.
Uso: python3 -B gerar.py. Só lê os arquivos publicados; não grava por cima de arquivo diferente."""
import base64, hashlib, json, os
V = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v1')) + '/'
le = lambda f: open(V + f, encoding='utf8', newline='').read()
def troca(s, a, b, n=1): assert s.count(a) == n, (s.count(a), n, a[:80]); return s.replace(a, b)
def grava(f, s, base):
    if f.endswith('.json'): json.loads(s)
    p = V + f
    if os.path.exists(p): assert open(p, encoding='utf8', newline='').read() == s, f + ' já existe e é diferente'
    else: open(p, 'w', encoding='utf8', newline='').write(s)
    print(f, len(s.encode()), 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode(), '<-', base)
G = 'Gerador e guia: ferramentas/sobras-2026-12-26/. '
def bely(s, n): return troca(s, 'Igor Belly', 'Igor Bely', n)
def rota(s):  # crédito decidido por ele em 26/12, 19h44: "Igor Bely / WAS / Rota Polar" em todas; a mesma regra (V7, 24/12) para o Socci
    for q in ('Igor Bely', 'Alexandre Socci'): assert f'{q} / Rota Polar' in s, q; s = s.replace(f'{q} / Rota Polar', f'{q} / WAS / Rota Polar')
    return s
# 1. Igor Bely nos créditos
grava('legendas/wascredcards-13.json', rota(bely(le('legendas/wascredcards-12.json'), le('legendas/wascredcards-12.json').count('Igor Belly'))), 'wascredcards-12.json')
s = le('legendas/waslegendas-1.0.25.js')
s = troca(s, '/v1/legendas/wascredcards-12.json', '/v1/legendas/wascredcards-13.json')
grava('legendas/waslegendas-1.0.26.js', '/* WASlegendas 1.0.26 (26/12/2026): = 1.0.25 + créditos em wascredcards-13 ("Igor Bely / WAS / Rota Polar"). ' + G + 'Desfazer: registro waslegendas 1.0.25. */\n' + s, 'waslegendas-1.0.25.js')
s = le('livros/wasmos48.json'); grava('livros/wasmos49.json', rota(bely(s, s.count('Igor Belly'))), 'wasmos48.json')
s = troca(le('livros/wasmosaicolivros-1.2.49.js'), 'wasmos48.json', 'wasmos49.json')
grava('livros/wasmosaicolivros-1.2.50.js', '/* wasmosaicolivros 1.2.50 (26/12/2026) = 1.2.49 + dados wasmos49 ("Igor Bely / WAS / Rota Polar"). ' + G + 'Desfazer: voltar para 1.2.49. */\n' + s, 'wasmosaicolivros-1.2.49.js')
s = le('site/wasmosaico-1.0.7.js')
grava('site/wasmosaico-1.0.8.js', '/* WAS wasmosaico 1.0.8 (26/12/2026) = 1.0.7 + crédito "Igor Bely / WAS / Rota Polar". ' + G + 'Desfazer: voltar para wasmosaico-1.0.7.js. */\n' + troca(bely(s, s.count('Igor Belly')), 'Igor Bely / WAS"', 'Igor Bely / WAS / Rota Polar"'), 'wasmosaico-1.0.7.js')
# 2. rótulo dos Exploradores
UM = ['Explorador WAS', 'WAS Explorer', 'Explorador WAS', 'Explorateur WAS']; DOIS = ['Exploradores WAS', 'WAS Explorers', 'Exploradores WAS', 'Explorateurs WAS']
EXPL = ['al-andrich', 'ale-dupont', 'alexandre-socci', 'beto-pandiani', 'coronel-leite', 'cristian-dimitrius', 'guilherme-kodja', 'igor-bely', 'marco-brotto', 'roy-rudnick-e-michelle-weiss', 'valter-patrial']
def rotulos(f, ausentes):
    d = json.loads(le(f)); faltam = [k for k in EXPL if k not in d['P']]; assert faltam == ausentes, faltam
    for k in EXPL:
        if k in d['P']:
            r = DOIS if k.startswith('roy') else UM; assert len(d['P'][k][3]) == 4
            for t, novo in zip(d['P'][k][3], r): assert 'entur' in t[0]; t[0] = novo
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))
# 2b. nove cartões que estavam em português no inglês e no espanhol: (categoria em, es), frase em inglês, frase em espanhol
C = {'c': ('Science', 'Ciencia'), 'o': ('Oceans and navigation', 'Océanos y navegación'), 's': ('Jungles and rainforests', 'Selvas y bosques tropicales')}
NOVE = {
 'alexander-von-frantzius': ('c', 'German physician and naturalist who studied the birds, climate and peoples of Costa Rica from 1853 to 1868 and trained the country’s first great naturalist.', 'Médico y naturalista alemán que estudió las aves, el clima y los pueblos de Costa Rica de 1853 a 1868 y formó al primer gran naturalista del país.'),
 'daniel-janzen': ('c', 'American ecologist who, with Winnie Hallwachs, restored the dry forest and created the Área de Conservación Guanacaste in Costa Rica, a World Heritage Site since 1999.', 'Ecólogo estadounidense que, con Winnie Hallwachs, restauró el bosque seco y creó el Área de Conservación Guanacaste, en Costa Rica, Patrimonio Mundial desde 1999.'),
 'george-vancouver': ('o', 'English navigator who charted the northwest coast of North America from 1791 to 1795 and stopped at Cocos Island on the way home.', 'Navegante inglés que cartografió la costa noroeste de América del Norte de 1791 a 1795 y se detuvo en la isla del Coco al regresar.'),
 'gil-gonzalez-davila': ('o', 'Spanish conquistador who, in 1522 and 1523, was the first European to travel the Pacific coast of Costa Rica and reach Nicaragua.', 'Conquistador español que, en 1522 y 1523, fue el primer europeo en recorrer la costa pacífica de Costa Rica y llegar a Nicaragua.'),
 'henri-pittier': ('c', 'Swiss botanist and geographer who mapped Costa Rica and catalogued its flora from 1887 on; in Venezuela, the first national park bears his name.', 'Botánico y geógrafo suizo que cartografió Costa Rica y catalogó su flora a partir de 1887; en Venezuela, el primer parque nacional lleva su nombre.'),
 'joseph-banks': ('c', 'Naturalist on James Cook’s first voyage, from 1768 to 1771, he brought back thousands of new plants and presided over the Royal Society for 41 years.', 'Naturalista del primer viaje de James Cook, de 1768 a 1771, trajo miles de plantas nuevas y presidió la Royal Society durante 41 años.'),
 'juan-vazquez-de-coronado': ('s', 'Spanish conquistador who founded Cartago in 1563, negotiated with the caciques and crossed Costa Rica from the Pacific to the Caribbean.', 'Conquistador español que fundó Cartago en 1563, negoció con los caciques y cruzó Costa Rica del Pacífico al Caribe.'),
 'william-beebe': ('o', 'American naturalist who took the Arcturus expedition to Cocos Island and the Galápagos in 1925 and went 923 metres down in the sea in the bathysphere in 1934.', 'Naturalista estadounidense que llevó la expedición del Arcturus a la isla del Coco y a Galápagos en 1925 y descendió 923 metros en el mar en la batisfera en 1934.'),
 'william-more-gabb': ('c', 'American geologist and paleontologist who made the first scientific exploration of Talamanca, in Costa Rica, from 1873 to 1876.', 'Geólogo y paleontólogo estadounidense que hizo la primera exploración científica de Talamanca, en Costa Rica, de 1873 a 1876.')}
# 2c. Rota Polar é viagem, nunca travessia (ele, 26/12, 17h54)
VIAGEM = (('Beto Pandiani e Igor Bely atravessaram o Ártico canadense', 'Beto Pandiani e Igor Bely navegaram pelo Ártico canadense'), ('Beto Pandiani and Igor Bely crossed the Canadian Arctic', 'Beto Pandiani and Igor Bely sailed through the Canadian Arctic'),
          ('Beto Pandiani e Igor Bely atravesaron el Ártico canadiense', 'Beto Pandiani e Igor Bely navegaron por el Ártico canadiense'), ('Beto Pandiani et Igor Bely ont traversé l’Arctique canadien', 'Beto Pandiani et Igor Bely ont navigué dans l’Arctique canadien'), ('a travessia brasileira Rota Polar', 'a viagem brasileira Rota Polar'))
def viagem(s):
    for a, b in VIAGEM: s = troca(s, a, b)
    return s
def linguas(s):
    d = json.loads(s)
    for k, (c, en, es) in NOVE.items():
        t = d['P'][k][3]; cat, _, anos = t[0][0].partition(' · ')
        for i, f in ((1, en), (2, es)):
            assert t[i][0] == t[0][0] and t[i][2] == t[0][2], k; t[i][0] = C[c][i - 1] + (' · ' + anos if anos else ''); t[i][2] = f
    assert not [k for k, v in d['P'].items() if len(v[3][0][2]) > 20 and v[3][0][2] in (v[3][1][2], v[3][2][2], v[3][3][2])]
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))
grava('sugestoes/wassugestoes05.json', viagem(linguas(rotulos('sugestoes/wassugestoes04.json', []))), 'wassugestoes04.json')
s = troca(le('sugestoes/wascontinue-1.1.5.js'), "/v1/sugestoes/wassugestoes04.json'", "/v1/sugestoes/wassugestoes05.json'")
grava('sugestoes/wascontinue-1.1.6.js', '/* WAS wascontinue 1.1.6 (26/12/2026): = 1.1.5, com os dados em wassugestoes05 (os 11 Exploradores WAS deixam de aparecer como "Aventureiro da WAS"; 9 cartões de Grandes exploradores que estavam em português em inglês e espanhol foram traduzidos; Rota Polar é viagem, não travessia). ' + G + 'Desfazer: 1.1.5. */\n' + s, 'wascontinue-1.1.5.js')
grava('destinos/wasdestav-dados-4.json', rotulos('destinos/wasdestav-dados-3.json', ['ale-dupont', 'coronel-leite', 'guilherme-kodja']), 'wasdestav-dados-3.json')
s = troca(le('destinos/wasdestav-1.0.3.js'), "wasdestav-dados-3.json'", "wasdestav-dados-4.json'")
grava('destinos/wasdestav-1.0.4.js', '/* WAS wasdestav 1.0.4 (26/12/2026): = 1.0.3 com os dados-4 (Exploradores WAS com o rótulo certo). ' + G + 'Desfazer: 1.0.3. */\n' + s, 'wasdestav-1.0.3.js')
# 3. Salar de Uyuni, no mapa: Coronel Leite é Explorador; o rótulo do Antonio Fonseca ainda não foi decidido, por isso só "da WAS"
SAL = {'pt': ('os aventureiros da WAS Antonio Fonseca e Coronel Leite atravessaram', 'Antonio Fonseca, da WAS, e o Explorador WAS Coronel Leite atravessaram'),
       'en': ('WAS adventurers Antonio Fonseca and Coronel Leite crossed', 'Antonio Fonseca, of the WAS, and WAS Explorer Coronel Leite crossed'),
       'es': ('los aventureros de la WAS Antonio Fonseca y Coronel Leite cruzaron', 'Antonio Fonseca, de la WAS, y el Explorador WAS Coronel Leite cruzaron'),
       'fr': ('les aventuriers de la WAS Antonio Fonseca et Coronel Leite ont', 'Antonio Fonseca, de la WAS, et l’Explorateur WAS Coronel Leite ont')}
grava('mapa-expedicoes-was-v3.json', troca(le('mapa-expedicoes-was-v2.json'), *SAL['pt']), 'mapa-expedicoes-was-v2.json')
for l in ('en', 'es', 'fr'): grava(f'i18n/dados-v7-{l}.json', troca(troca(le(f'i18n/dados-v6-{l}.json'), *SAL['pt']), *SAL[l]), f'dados-v6-{l}.json')
s = le('mapa-aventura/mapa-aventura-v108.js'); W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
s = troca(troca(s, "ew:GHB+'mapa-expedicoes-was-v2.json'", "ew:GHB+'mapa-expedicoes-was-v3.json'"), W + "i18n/dados-v6-'", W + "i18n/dados-v7-'")
for l in SAL: s = s.replace(SAL[l][0], SAL[l][1])  # cópia de reserva dentro do script
grava('mapa-aventura/mapa-aventura-v109.js', '/* mapa-aventura-v109 (26/12/2026): = v108 + mapa-expedicoes-was-v3 e dados-v7 (Salar de Uyuni: "Antonio Fonseca, da WAS, e o Explorador WAS Coronel Leite"). Código igual. ' + G + 'Desfazer: voltar para mapa-aventura-v108.js. */\n' + s, 'mapa-aventura-v108.js')
# 4. Uma foto, uma história: aviso no cartão dos trilhos
s = le('uma-foto/entrada-1.1.5.js')
for a, b in (('a foto de Arthur Simões ganhou outro sentido.', 'Não repita: deitar ou andar em trilhos mata.'),
             ('Arthur Simões’s photo took on another meaning.', 'Do not copy this: lying or walking on train tracks kills.'),
             ('la foto de Arthur Simões cobró otro sentido.', 'No lo repitas: acostarse o caminar sobre las vías del tren mata.'),
             ('la photo d’Arthur Simões a pris un autre sens.', 'Ne l’imitez pas\u00a0: s’allonger ou marcher sur une voie ferrée tue.')):
    s = troca(s, a, a + ' ' + b)
grava('uma-foto/entrada-1.1.6.js', '/* uma-foto/entrada 1.1.6 (26/12/2026) = 1.1.5 + aviso de segurança no cartão "Nos Trilhos da Vida", nas 4 línguas. ' + G + 'Desfazer: 1.1.5. */\n' + s, 'entrada-1.1.5.js')
