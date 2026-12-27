"""Versões novas dos arquivos de v1/ com a WAS por último no crédito. Uso: python3 -B monta_v1.py
Lê v1/ e i18n/, escreve SÓ em v1-novos/ e i18n-novos/ (mesmas pastas). A base é sempre a versão de número mais alto que está em v1/; se alguém publicar outra antes, rode de novo.
A WAS entra onde faltava em "Igor Bely / Rota Polar" (decisão das 19h44); em "Alexandre Socci / Rota Polar" sem WAS, não.
As imagens dos infográficos são feitas antes, por infografico.py; se não estiverem em infograficos/, valem as que já estão em v1-novos/."""
import base64, glob, hashlib, json, os, re, shutil, sys
sys.dont_write_bytecode = True
from regra import *
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(AQ + '/../../v1') + '/'; N = AQ + '/v1-novos/'
I = os.path.abspath(AQ + '/../../i18n/legendas') + '/'; IN = AQ + '/i18n-novos/legendas/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
G = ' Gerador e guia: ferramentas/credito-was-ultimo-2026-12-26/.'
ver = lambda s: tuple(map(int, s.split('.')))
le = lambda f: open(V + f, encoding='utf8', newline='').read()
def base(pasta, nome, ext, pre='', max_=None):
    """versão mais alta em v1/ e a seguinte"""
    vs = [m[1] for f in os.listdir(V + pasta) if (m := re.fullmatch(re.escape(nome) + r'(\d+(?:\.\d+)*)' + re.escape(ext), f)) and m[1].startswith(pre)]
    if max_: vs = [v for v in vs if ver(v) <= ver(max_)]
    a = max(vs, key=ver); b = '.'.join(map(str, ver(a)[:-1] + (ver(a)[-1] + 1,))); return f'{pasta}/{nome}{a}{ext}', f'{pasta}/{nome}{b}{ext}', a, b
def cabec(s):  # comentários do alto (histórico das versões) não mudam
    m = re.match(r'(?:\s*/\*.*?\*/)*', s, re.S); return s[:m.end()], s[m.end():]
def aplica(s): c, r = cabec(s); return c + regra(r)
def troca(s, a, b, n=1): assert s.count(a) == n, (s.count(a), n, a[:90]); return s.replace(a, b)
TAB = []
def grava(novo, s, velho, onde, muda):
    assert not os.path.exists(V + novo), novo + ' já existe em v1/'
    if novo.endswith('.json'): assert len(json.loads(s)) == len(json.loads(le(velho)))
    assert not QUALQUER.search(cabec(s)[1]), novo
    os.makedirs(os.path.dirname(N + novo), exist_ok=True); open(N + novo, 'w', encoding='utf8', newline='').write(s)
    TAB.append({'novo': novo, 'sai': velho, 'onde': onde, 'muda': muda, 'bytes': len(s.encode()), 'sha384': 'sha384-' + base64.b64encode(hashlib.sha384(s.encode()).digest()).decode()})
IMG = {os.path.basename(p).replace('-2-', '-', 1): open(p, 'rb').read() for p in glob.glob(N + 'infograficos/*.webp')}
IMG.update({os.path.basename(p): open(p, 'rb').read() for p in glob.glob(AQ + '/infograficos/*.webp')})
shutil.rmtree(N, ignore_errors=True); shutil.rmtree(AQ + '/i18n-novos', ignore_errors=True)
ORD = '"Roy Rudnick e Michelle Weiss / Mundo por Terra / WAS", "Igor Bely / Rota Polar / WAS", "Alexandre Socci / Rota Polar / WAS"'
J = "[' e ',' and ',' y ',' et '][L]"

# 1. créditos dos cartões
a, cards, *_ = base('legendas', 'wascredcards-', '.json'); grava(cards, aplica(le(a)), a, 'waslegendas', 'ordem do crédito da Rota Polar')
v, novo, x, _ = base('legendas', 'waslegendas-', '.js'); s = aplica(le(v)); s = troca(s, W + a, W + cards)
s = troca(s, "v=k&&(D[h(k)]||C[k]);return v?v[L]:0}", "v=k&&(D[h(k)]||C[k]),z;if(!v&&k){z=k.replace(/ \\/ (?:WAS \\/ (Rota Polar|Mundo por Terra)|(Rota Polar|Mundo por Terra) \\/ WAS)/g,' / $1$2');if(z!=k&&(v=D[h(z)])&&v[L])return v[L].replace(/ \\/ (Rota Polar|Mundo por Terra)(?! \\/ WAS)/g,' / $1 / WAS')}return v?v[L]:0}")
# legendas traduzidas da Rota Polar (en e es): arquivo de nome novo, chamado pela tabela V; o endereço antigo da página aponta para o mesmo arquivo
LEG = 'world_polar-route'; t0 = open(I + LEG + '.json', encoding='utf8', newline='').read(); t1 = regra(t0); os.makedirs(IN)
assert not os.path.exists(I + LEG + '-2.json') and json.loads(t0) == json.load(open(I + 'mundo-was_rota-polar.json', encoding='utf8')) and list(json.loads(t0)) == list(json.loads(t1)); open(IN + LEG + '-2.json', 'w', encoding='utf8', newline='').write(t1)
s = troca(s, "V={'world_socotra':'world_socotra-2'}", f"V={{'world_socotra':'world_socotra-2','{LEG}':'{LEG}-2','mundo-was_rota-polar':'{LEG}-2'}}")
grava(novo, f'/* WASlegendas (26/12/2026): = {x} + a WAS sempre por último no crédito ({ORD}); créditos em {cards.split("/")[1]}; a tradução das legendas fixas continua achando a frase quando o crédito em português ganha a WAS; legendas da Rota Polar em world_polar-route-2.json.{G} Desfazer: registro waslegendas {x}. */\n' + s, v, 'script registrado waslegendas (site)', 'crédito dos cartões (texto pronto "mpt") e tradução das legendas fixas')
# 2. mosaicos dos livros: páginas de livros (completo) e home (leve)
def mosaico(dados_v, dados_n, v, novo, x, onde):
    d = json.loads(aplica(le(dados_v)))
    home = 'wasmos6' in dados_v
    if home:  # a home em francês mostrava estes créditos em português: entram os textos em francês que a Biblioteca já usa; "Igor Belly" vira "Igor Bely"
        c = json.loads(aplica(le(base('livros', 'wasmos', '.json')[0]))); d['T'].append(c['T'][3]); d = json.loads(json.dumps(d, ensure_ascii=False).replace('Igor Belly', 'Igor Bely'))
        for k, m in d['M'].items():
            f = c['M'][k][2][3]; assert len(m[2]) == 3 and f
            m[2].append(re.sub(r'(Alexandre Socci / Rota Polar) / WAS', r'\1', f))  # o Socci está sem WAS nas outras 3 línguas da home
    grava(dados_n, json.dumps(d, ensure_ascii=False, separators=(',', ':')), dados_v, novo.split('/')[1], 'créditos')
    s = troca(aplica(le(v)), W + dados_v, W + dados_n)
    s = troca(s, "var t=e[1]?e[1]+(l?' ('+l+')':''):l;", f"var n=(e[1]||'').replace(/(Roy Rudnick) e (Michelle Weiss)/,'$1'+{J}+'$2'),t=n?n+(l?' ('+l+')':''):l;")
    if home: s = troca(troca(s, "/^\\/es(\\/|$)/.test(p)?2:0,", "/^\\/es(\\/|$)/.test(p)?2:/^\\/fr(\\/|$)/.test(p)?3:0,"), "return T[3]+': '+", "return T[3]+(L==3?' : ':': ')+")
    grava(novo, f'/* wasmosaicolivros (26/12/2026) = {x} + dados {dados_n.split("/")[1]}: a WAS sempre por último no crédito; "Roy Rudnick e Michelle Weiss" na língua da página.{G} Desfazer: voltar para {x}. */\n' + s, v, onde, 'dados novos; "e" vira and, y, et' + ('; créditos em francês, que saíam em português' if home else ''))
    return novo
dv, dn, *_ = base('livros', 'wasmos', '.json'); v, novo, x, _ = base('livros', 'wasmosaicolivros-', '.js'); velho_mos = v
MOS = mosaico(dv, dn, v, novo, x, 'script registrado wasmosaicolivros (Biblioteca, Grandes exploradores, Destinos, Rota Polar)')
v, novo, x, _ = base('livros', 'wasmosaicolivros-', '.js', max_='1.2.40')
H = mosaico('livros/wasmos6.json', 'livros/wasmos6-2.json', v, novo, x, 'livros-home (home)'); hv = v
v, novo, x, _ = base('home', 'livros-home-', '.js'); grava(novo, f'/* livros-home (26/12/2026) = {x} + mosaico {H.split("/")[1]} (WAS por último no crédito).{G} Desfazer: voltar para livros-home-{x}.js. */\n' + troca(le(v), W + hv if W + hv in le(v) else hv, W + H if W + hv in le(v) else H), v, 'home, rodapé, <script id="was-livros-home-js">', 'chama o mosaico novo')
for pasta, nome, onde in (('livros', 'perfil-livros-', 'modelo Aventureiros, rodapé'), ('livros', 'perfil-livros-explorador-', 'modelo Grandes exploradores, rodapé'), ('livros', 'reportagem-livros-', 'script registrado reportagemlivros (Rota Polar)'), ('biblioteca', 'bib-complemento-', 'script registrado bibcomplemento (Biblioteca)')):
    v, novo, x, _ = base(pasta, nome, '.js'); s = le(v); m = re.findall(r'livros/wasmosaicolivros-[\d.]+\.js', s); assert len(m) == 1
    grava(novo, f'/* {nome[:-1]} (26/12/2026) = {x} + {MOS.split("/")[1]} (antes, {m[0].split("/")[1]}): créditos com a WAS por último.{G} Desfazer: voltar para {x}. */\n' + troca(s, m[0], MOS), v, onde, f'chamava {m[0].split("/")[1]}; passa ao mosaico novo')
# 3. home: mosaico da galeria e reportagens
v, novo, x, _ = base('site', 'wasmosaico-', '.js'); grava(novo, f'/* WAS wasmosaico (26/12/2026) = {x} + a WAS sempre por último no crédito ({ORD}).{G} Desfazer: voltar para wasmosaico-{x}.js. */\n' + aplica(le(v)), v, 'home, elemento 33052793-ae7c-236c-2a26-1f9da0f724f6', '11 créditos de Roy e Michelle e a Rota Polar')
v, novo, x, _ = base('home', 'wasreportagenshome-', '.js'); grava(novo, f'/* wasreportagenshome (26/12/2026) = {x} + a WAS por último no crédito de Roy e Michelle e no do Igor Bely.{G} Desfazer: voltar para {x}. */\n' + aplica(le(v)), v, 'home, script registrado wasreportagenshome (faixa hoje oculta atrás do rodízio)', 'crédito de Mundo por Terra e da Rota Polar (Igor Bely), 4 línguas')
# 4. linha do tempo: o crédito é acertado no carregamento (o arquivo de 6,8 MB não é copiado)
v, novo, x, _ = base('linha-do-tempo', 'linha-do-tempo-', '.js')
ROYS = ['Roy Rudnick e Michelle Weiss / Mundo por Terra / WAS, uso autorizado', 'Roy Rudnick and Michelle Weiss / Mundo por Terra / WAS, used with permission', 'Roy Rudnick y Michelle Weiss / Mundo por Terra / WAS, uso autorizado', 'Roy Rudnick et Michelle Weiss / Mundo por Terra / WAS, utilisation autorisée']
s = troca(le(v), 'corrige(j.det);DET=j.det', 'corrige(j.det);credito(j.det);DET=j.det')
extra = "if(o.cr=='Igor Bely / Rota Polar')o.cr='Igor Bely / Rota Polar / WAS';" 
s = troca(s, 'function carregaDet(){', '/* crédito com a WAS por último, na língua da página */\nfunction credito(D){var R=' + json.dumps(ROYS, ensure_ascii=False) + "[L];for(var k in D){var o=D[k];if(!o||typeof o.cr!='string')continue;if(o.cr=='Roy Rudnick e Michelle Weiss / Mundo por Terra, uso autorizado')o.cr=R;" + extra + '}}\nfunction carregaDet(){')
grava(novo, f'/* WAS linha do tempo (26/12/2026) = {x} + a WAS por último no crédito de Roy Rudnick e Michelle Weiss (na língua da página) e no do Igor Bely, posto no carregamento.{G} Desfazer: {x}. Base: */\n' + s, v, "home, embed 5dc554ad-87d5-9c37-ce6e-cb8e1a700152 (F='linha-do-tempo-...js')", '2 fatos de Mundo por Terra e 1 da Rota Polar (Igor Bely)')
# 5. infográficos: imagens de nome novo (as publicadas não mudam)
v, novo, x, n = base('infograficos', 'infograficos-', '.js'); s = le(v); c, r = cabec(s); c = c.replace('"Igor Bely / WAS / Rota Polar"', '"Igor Bely / Rota Polar / WAS"')
nomes = re.findall(r"'((?:rota-polar|mundo-por-terra)-[a-z-]+)', (\d+), (\d+)", r); assert len(nomes) == 12
MED = json.load(open(AQ + '/infograficos/medidas.json')) if os.path.exists(AQ + '/infograficos/medidas.json') else {}
for k, lar, alt in nomes:
    if 'tres-barcos' in k: continue  # só diz "Fotos: arquivo": não tem crédito com barra, a imagem fica igual
    assert k in MED, 'rode infografico.py antes'; r = troca(r, f"'{k}', {lar}, {alt}", f"'{k}-2', {lar}, {MED[k][1] // 2}")
    for l in ('pt', 'en', 'es', 'fr'):
        for t in (int(lar), int(lar) * 2):
            os.makedirs(N + 'infograficos', exist_ok=True); f = f'infograficos/{k}-2-{l}-{t}.webp'; assert not os.path.exists(V + f); open(N + f, 'wb').write(IMG[f'{k}-{l}-{t}.webp'])
grava(novo, f'/* WAS infograficos {n} (26/12/2026) = {x} + imagens novas (nome com "-2"), com a WAS por último no crédito.{G} Desfazer: voltar para {x}. */\n' + c.lstrip('\n') + r, v, 'script registrado wasinfograficos (Rota Polar e World by Land)', '80 imagens novas (Três barcos não muda)')
# 6. teaser (sai do ar em 31/12): opcional
v, novo, x, _ = base('teaser', 'teaser-', '.js'); s = aplica(le(v)); s = troca(s, "'</b><span>'+esc(m[3])+'</span></div>'", "'</b><span>'+esc(m[3].replace(/(Roy Rudnick) e (Michelle Weiss)/,'$1'+" + J + "+'$2'))+'</span></div>'")
grava(novo, f'/* teaser (26/12/2026) = {x} + a WAS sempre por último no crédito.{G} Desfazer: voltar para {x}. */\n' + s, v, 'OPCIONAL: teaser, sai do ar em 31/12', '10 fotos do mosaico e 2 reportagens')
json.dump(TAB, open(AQ + '/versoes.json', 'w'), ensure_ascii=False, indent=1)
for t in TAB: print(t['novo'], '<-', t['sai'], t['bytes'], t['sha384'][:20])
