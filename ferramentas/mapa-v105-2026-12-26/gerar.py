"""mapa-aventura-v105 = v104 + camada Cavernas em francês (mapa-cavernas-v5), dicionários dados-v5 e 3 textos corrigidos ao carregar, em 4 línguas.
Uso, na raiz do repositório: python3 -B ferramentas/mapa-v105-2026-12-26/gerar.py
Grava v1/mapa-aventura/mapa-aventura-v105.js e copia, byte a byte, os 4 dados v5 de ferramentas/mapas-linguas-2026-12-26/v1/. Não toca em nenhum arquivo antigo. Depois: node teste/teste.js."""
import base64, hashlib, json, os, shutil
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../v1/'; F = A + '/../mapas-linguas-2026-12-26/v1/'
ler = lambda p: open(p, encoding='utf-8').read()
J = lambda p: json.loads(ler(p))
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
LG = ('pt', 'en', 'es', 'fr')
# camada: trocas (antes, depois) em cada língua. O texto inteiro sai dos dados de hoje; aqui só o trecho que muda.
MUDA = {
 'dest': {'pt': ('A maior densidade de onças-pintadas do mundo', 'Uma das maiores densidades de onças-pintadas do mundo'),
          'en': ("The world's highest density of jaguars", 'One of the world’s highest densities of jaguars'),
          'es': ('La mayor densidad de jaguares del mundo', 'Una de las mayores densidades de jaguares del mundo'),
          'fr': ('La plus forte densité de jaguars au monde', 'L’une des plus fortes densités de jaguars au monde')},
 'ew': {'pt': ('cruzaram a Passagem Noroeste no', 'navegaram pela Passagem Noroeste no'),
        'en': ('crossed the Northwest Passage in the', 'sailed in the Northwest Passage on the'),
        'es': ('cruzaron el Paso del Noroeste en', 'navegaron por el Paso del Noroeste en'),
        'fr': ('ont franchi le passage du Nord-Ouest à bord de', 'ont navigué dans le passage du Nord-Ouest à bord de')},
 'rot': {'pt': ('atravessaram a Passagem Noroeste a vela no', 'navegaram a vela pela Passagem Noroeste no'),
         'en': ('sailed through the Northwest Passage on', 'sailed in the Northwest Passage on'),
         'es': ('cruzaron el Paso del Noroeste a vela en', 'navegaron a vela por el Paso del Noroeste en'),
         'fr': ('ont traversé le passage du Nord-Ouest à la voile sur', 'ont navigué à la voile dans le passage du Nord-Ouest sur')},
}
PT = {'dest': [x['fauna'] for x in J(V + 'mapa-aventura/mapa-destaques-v5.json') if MUDA['dest']['pt'][0] in x['fauna']],
      'ew': [i[1] for p in J(V + 'mapa-expedicoes-was.json')['EW']['pontos'] for i in p['info'] if MUDA['ew']['pt'][0] in i[1]],
      'rot': [r['txt'] for r in J(V + 'mapa-rotas.json')['rotas'] if r['id'] == 'rotapolar' and MUDA['rot']['pt'][0] in r['txt']]}
DIC = {l: J(F + f'i18n/dados-v5-{l}.json') for l in LG[1:]}
COR = {}
for k, m in MUDA.items():
    assert len(PT[k]) == 1, (k, PT[k]); velho = PT[k][0]
    COR[k] = [velho, {l: troca(velho if l == 'pt' else DIC[l][velho], *m[l]) for l in LG}]
CAB = '/* mapa-aventura-v105 (26/12/2026): = v104 + camada Cavernas em francês (mapa-cavernas-v5), dicionários dados-v5 (continentes) e 3 textos corrigidos ao carregar, nas 4 línguas (COR105): Beto Pandiani e Igor Bely navegaram pela Passagem Noroeste até Arctic Bay (expedições da WAS e rotas), e o Pantanal tem uma das maiores densidades de onças-pintadas. Gerado por ferramentas/mapa-v105-2026-12-26/gerar.py; LEIA na mesma pasta. Desfazer: voltar para mapa-aventura-v104.js. */\n'
FN = """// v105: textos corrigidos ao carregar, antes da tradução: camada -> [texto antigo em português, texto novo em cada língua]. Se o dado já vier certo, não faz nada.
const COR105=""" + json.dumps(COR, ensure_ascii=False, separators=(',', ':')) + """;
function cor105(k,d){const c=COR105[k];if(!c) return d;const a=c[0],b=c[1][LDAD]||c[1].pt;try{
  if(k==='dest') d.forEach(x=>{if(x.fauna===a) x.fauna=b});
  else if(k==='ew') d.EW.pontos.forEach(p=>(p.info||[]).forEach(i=>{if(i[1]===a) i[1]=b}));
  else if(k==='rot') d.rotas.forEach(r=>{if(r.txt===a) r.txt=b})}catch(_){}return d}
"""
s = ler(V + 'mapa-aventura/mapa-aventura-v104.js')
s = troca(s, "/v1/i18n/dados-v4-'+LDAD+'.json'", "/v1/i18n/dados-v5-'+LDAD+'.json'")
s = troca(s, 'mapa-aventura/mapa-cavernas-v4.json', 'mapa-aventura/mapa-cavernas-v5.json')
s = troca(s, 'const pega=k=>', FN + 'const pega=k=>')
s = troca(s, 'Promise.all([pega0(k),DICD]).then(([d,t])=>t?', 'Promise.all([pega0(k),DICD]).then(([d,t])=>cor105(k,d)&&t?')
saida = V + 'mapa-aventura/mapa-aventura-v105.js'
open(saida, 'w', encoding='utf-8').write(CAB + s)
for p in ('mapa-aventura/mapa-cavernas-v5.json', 'i18n/dados-v5-en.json', 'i18n/dados-v5-es.json', 'i18n/dados-v5-fr.json'):
    if os.path.exists(V + p): assert open(V + p, 'rb').read() == open(F + p, 'rb').read(), p + ' ja existe em v1 e e diferente'
    else: shutil.copyfile(F + p, V + p)
for p in ('mapa-aventura/mapa-aventura-v105.js', 'mapa-aventura/mapa-cavernas-v5.json', 'i18n/dados-v5-en.json', 'i18n/dados-v5-es.json', 'i18n/dados-v5-fr.json'):
    b = open(V + p, 'rb').read(); print(p, len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
if "-v" in __import__("sys").argv: [print(k, *COR[k][1].values(), sep="\n   ") for k in COR]
