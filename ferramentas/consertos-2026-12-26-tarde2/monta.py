"""Gera os arquivos novos deste pacote a partir dos que estão no repositório. Uso, na raiz: python3 -B ferramentas/consertos-2026-12-26-tarde2/monta.py"""
import base64, hashlib, json, os, re, urllib.parse
A = os.path.dirname(os.path.abspath(__file__)) + '/'; R = os.path.abspath(A + '../..') + '/'
le = lambda p: open(R + p, encoding='utf8').read()
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def grava(p, s):
    os.makedirs(os.path.dirname(A + p), exist_ok=True); b = s.encode(); open(A + p, 'wb').write(b)
    print(f'{p} | {len(b)} | sha384-{base64.b64encode(hashlib.sha384(b).digest()).decode()}')

# 1. quadro "Ajude a melhorar"
PRIMEIRA = 'salar-de-uyuni|campanha-adventure-sports-fair-2013|monte-aconcagua-aereo|jalapao|arthur-simoes-pedal-pelo-mundo|arthur-simoes-pedal-pelo-mundo-ii|roy-rudnick-e-michelle-weiss-russia|roy-rudnick-e-michelle-weiss-afeganistao|roy-rudnick-e-michelle-weiss-manguistau'
OUTRAS = 'alberto-andrich-a-beleza-oculta-da-natureza|alberto-andrich-santorini|alexandre-socci-caiaques-no-artico|alexandre-socci-svalbard|mike-oshea-explorador-polar|ruver-bandeira-abismo-anhumas|valter-patrial|valter-patrial-onca-pintada|valter-patrial-patagonia'
s = le('v1/melhorar/melhorar-1.0.5.js')
s = '''/* melhorar-1.0.6 (26/12/2026): = 1.0.5 + o aviso de IA sai das páginas em que ele era falso ou não tem prova. Três textos novos (relato de autor, galeria assinada, neutro) nas 4 línguas; nas outras páginas nada muda. Lista e provas: ferramentas/consertos-2026-12-26-tarde2/LEIA.md. Desfazer: 1.0.5. */
''' + s
s = troca(s, "}[L];\nfunction esc(s)", '''}[L];
/* 1.0.6: que texto vai em cada página. Página que não está aqui continua com o aviso de IA. */
var N={pt:'Viu um erro, um dado desatualizado ou tem algo a acrescentar? Envie sua colaboração: ajuda a manter o acervo da World Adventure Society mais preciso.',
 en:'Spotted an error or outdated information, or have something to add? Send us a contribution: it helps keep the World Adventure Society archive accurate.',
 es:'¿Viste un error o un dato desactualizado, o tienes algo que añadir? Envíanos tu colaboración: ayuda a mantener más preciso el acervo de la World Adventure Society.',
 fr:'Vous avez repéré une erreur ou une information obsolète, ou vous avez quelque chose à ajouter ? Envoyez-nous votre contribution : elle aide à garder plus précises les archives de la World Adventure Society.'}[L];
var H=[
 /* cada história: o mesmo texto que uma-foto/historia já põe nesta caixa */
 [/^\\/historias\\/[^\\/]+$/,{pt:'Relato do autor, revisado com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'Written by the author, edited and translated with the help of artificial intelligence. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'Relato del autor, revisado y traducido con apoyo de inteligencia artificial. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Récit de l’auteur, relu et traduit avec l’aide de l’intelligence artificielle. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 [/^\\/world\\/one-photo-one-story$/,{pt:'Relatos e fotos são dos autores. Os textos foram revisados com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'The stories and photos are the authors’ own. The texts were edited and translated with the help of artificial intelligence. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'Los relatos y las fotos son de los autores. Los textos se revisaron y tradujeron con apoyo de inteligencia artificial. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Les récits et les photos sont des auteurs. Les textes ont été relus et traduits avec l’aide de l’intelligence artificielle. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 /* galerias com texto em primeira pessoa, assinado pelo fotógrafo */
 [/^\\/galerias\\/(@PRIMEIRA@)$/,{pt:'Texto e fotos são de quem assina a galeria. O texto foi revisado com apoio de inteligência artificial. Viu um erro ou tem algo a acrescentar? Envie sua colaboração.',
  en:'The original text and the photos are by the photographers credited in this gallery. Spotted a mistake, or have something to add? Send us a contribution.',
  es:'El texto original y las fotos son de quienes firman la galería. ¿Viste un error o tienes algo que agregar? Envía tu colaboración.',
  fr:'Le texte original et les photos sont des photographes crédités dans cette galerie. Vous avez repéré une erreur ou souhaitez ajouter quelque chose ? Envoyez votre contribution.'}],
 /* sem prova de quem escreveu: convite neutro, sem falar de IA nem de autoria */
 [/^\\/galerias\\/(@OUTRAS@)$/,0],
 [/^\\/(autores|historico-de-atividades|waslives|staff|parceiros-institucionais|paises|expedicoes|departamentos|especialidades-do-staff|conteudo-geral|videos|galerias-de-videos)(\\/|$)/,0],
 [/^\\/about\\/(activity-history|meet-the-was|presidents-message|what-we-do|where-we-are|who-we-are)$/,0],
 [/^\\/(world\\/explorers-and-adventurers|content\\/photo-galleries|downloads\\/was-logo|indicacoes-de-literatura\\/(mundo-por-terra|o-mundo-ao-lado)|aventureiros-e-exploradores\\/(silvio-martins|fernando-barros))$/,0]
];
/* a ponte do tema mostra o endereço antigo em português enquanto a página carrega (/mundo-was/..., /sobre-a-was/...): aqui vale o endereço de verdade */
var Q=(window.__wasPonte&&window.__wasPonte.novo||location.pathname).replace(/^\\/(en|es|fr)(?=\\/|$)/,'').replace(/\\/$/,'');
for(var hi=0;hi<H.length;hi++)if(H[hi][0].test(Q)){T.p=H[hi][1]?H[hi][1][L]:N;break}
function esc(s)'''.replace('@PRIMEIRA@', PRIMEIRA).replace('@OUTRAS@', OUTRAS))
grava('v1/melhorar/melhorar-1.0.6.js', s)
s = troca(le('v1/tema/tema-1.1.37.js'), "'melhorar/melhorar-1.0.5.js'", "'melhorar/melhorar-1.0.6.js'")
grava('v1/tema/tema-1.1.38.js', '/* tema-1.1.38 (26/12/2026): = 1.1.37 + melhorar-1.0.6 (o aviso de IA sai das páginas de texto humano ou sem prova). Só isso. Desfazer: tema-1.1.37.js. */\n' + s)
for de, v, ant in (('v1/uma-foto/historia-1.0.3.js', '1.0.5', '1.0.3'), ('ferramentas/uma-foto/caiaque-vs-lava/historia-1.0.4.js', '1.0.6', '1.0.4')):
    s = troca(le(de), 'Relato do autor, revisado e traduzido com apoio', 'Relato do autor, revisado com apoio')
    s = troca(s, f'v{ant}, ', f'v{v}, '); i = s.index('\n') + 1
    grava(f'v1/uma-foto/historia-{v}.js', s[:i] + f'   {v} = {ant} + a caixa do fim, em português, não fala mais de tradução. Desfazer: {ant}.\n' + s[i:])

# 2. fotos leves
G = 'https://uploads-ssl.webflow.com/5c923f7917f49d6c349d9483/'
FOTOS = {'vestidos-e-tubaroes': '5cb7649027e778a59aae9629_AleSocci-GreenPixel_Bahamas-8090.jpg', 'nos-trilhos-da-vida': '5cb745476a197654ecddafd1_Boli%CC%81via%20-%20Salar%20de%20Uyuni.jpg',
  'de-volta-as-origens-da-terra': '5cfc766471000ae19450a75f_WAS_EXPOMETRO_AL%20ANDRICH%20-%2001.jpg', 'sol-sob-a-agua': '5cb764ec61ced2039b4994fb_AleSocci-GreenPixel_Kaiak_HAWAII2013-0445.jpg',
  'o-arco-de-pedras-secas': '64ffac1fbf1516259b8d62cb_Ruver%20Bandeira%20DSC_2003%20(2400px).jpg', 'paepalanthus': '64fa230dea0a8bbd1f082a5a_aa_20050421_103243-Enhanced-NR%20(16x9).jpg', 'caiaque-vs-lava': '5cb7c02779853b2120808d07_AleSocci-GreenPixel_Kayak_13-3939.jpg'}
def chave(u): return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', urllib.parse.unquote(u.split('?')[0].rsplit('/', 1)[-1])))  # igual a ferramentas/fotos-leves/webflow.py
open(A + 'galerias-lista-ACRESCENTAR.txt', 'w').write(''.join(G + u + '\n' for u in FOTOS.values()))
for de, v, ant, n in (('v1/uma-foto/entrada-1.1.0.js', '1.1.2', '1.1.0', 6), ('ferramentas/uma-foto/sorteio/entrada-1.1.1.js', '1.1.3', '1.1.1', 7)):
    s = troca(le(de), f'/* uma-foto/entrada {ant} ', f'/* uma-foto/entrada {v} '); k = 0; L = s.split('\n')
    for i, l in enumerate(L):
        m = re.match(r'    (\{"s":"([^"]+)".*\})(,?)$', l)
        if m and m[2] in FOTOS:
            x = json.loads(m[1]); assert 'w' not in x; x['w'] = chave(FOTOS[m[2]]); L[i] = '    ' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) + m[3]; k += 1
    assert k == n, k; s = '\n'.join(L)
    s = troca(s, '   Gerado por ferramentas/uma-foto/sorteio/monta.py.', f'   {v} = {ant} + as fotos que vinham do Webflow agora vêm da Cloudflare, em 480, 960 e 1600. SÓ usar depois de elas existirem em v1/leves. Desfazer: {ant}.\n   Gerado por ferramentas/consertos-2026-12-26-tarde2/monta.py, a partir de ferramentas/uma-foto/sorteio/monta.py.')
    grava(f'v1/uma-foto/entrada-{v}.js', s)

# 4. Grass
s = le('v1/filmes/filmes-capa-1.0.2.js')
s = '/* WAS · filmes-capa 1.0.3 · 26/12/2026 = 1.0.2 + Grass: no próprio quadro do filme o chapéu encosta no alto, e a faixa larga ampliava isso. De 768 px para cima, essa capa aparece inteira, sobre fundo preto. As outras 13 não mudam. Desfazer: filmes-capa-1.0.2.js. Nunca editar: fazer versão nova. */\n' + s
s = troca(s, "max-height:46vh}}';", "max-height:46vh}}@media (min-width:768px){html:not(#fc1):not(#fc2):not(#fc3):not(#fc4):not(#fc5):not(#fc6):not(#fc7) .fmf-capa img.fmf-inteira{object-fit:contain!important;background:#000!important}}';")
s = troca(s, "f.innerHTML='<img src=", "f.innerHTML='<img '+(s==='grass'?'class=\"fmf-inteira\" ':'')+'src=")
grava('v1/filmes/filmes-capa-1.0.3.js', s)
