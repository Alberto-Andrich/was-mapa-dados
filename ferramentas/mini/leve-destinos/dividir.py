"""Parte um mini-mapa inteiro em motor + um arquivo de dados por página. Uma vez só por série; daqui em diante, somar.py.
python3 -B dividir.py destinos|aventureiros|monta [pasta v1/mini do repositório] [pasta de saída]
  destinos: v93 -> v94 e dados-destinos-1/    aventureiros: v9 -> v10 e dados-aventureiros-1/    monta: v133 -> mini-mapa-monta-v1.js, sem mapa nenhum"""
import json, os, re, sys
from comum_series import *
SERIE = sys.argv[1]; V = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/was-mapa-dados/v1/mini'
S = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'saida/v1/mini'); DATA = '2027-01-01'
X = SERIES.get(SERIE); velho_n = f'mini-mapa-{SERIE}-v{X["de"]}.js' if X else 'mini-mapa-v133.js'; assert X or SERIE == 'monta', __doc__
novo_n = f'mini-mapa-{SERIE}-v{X["de"] + 1}.js' if X else 'mini-mapa-monta-v1.js'
s = open(f'{V}/{velho_n}', encoding='utf-8', newline='').read()

# 1. Tabela CFG: cada página sai com o texto exato que tinha no motor (fatia, sem regravar números)
i = s.index('const CFG=') + 10; fim_l = s.index('\n', i); dec = json.JSONDecoder(); p = i + 1; fatias = {}; assert s[i] == '{'
while True:
    k, p = dec.raw_decode(s, p); assert s[p] == ':' and CHAVE.fullmatch(k) and k not in fatias, k
    v, f = dec.raw_decode(s, p + 1); fatias[k] = (s[p + 1:f], v); p = f + 1
    if s[f] == '}': break
    assert s[f] == ','
assert s[p:fim_l] == ';'
ini = s.index('(function(){'); m = s[ini:i - 10] + '@@DADOS@@' + s[fim_l:]
def troca(a, b):
    """Troca exata: o trecho tem de aparecer uma vez só."""
    global m; assert m.count(a) == 1, (m.count(a), a[:90]); m = m.replace(a, b)
def fim(cab, extra):
    os.makedirs(S, exist_ok=True); p = os.path.join(S, novo_n); open(p, 'w', encoding='utf-8', newline='').write(cab + m); node(p); print(f'{novo_n}: {os.path.getsize(p)} bytes | {extra} | node --check ok')

if not X:   # só WASmini.monta: a tabela sai e nada mais muda
    troca('@@DADOS@@', '// monta-v1: sem mapa de página. Quem usa passa o mapa por WASmini.monta(figura, cfg)\nconst CFG={};')
    fim(f'/* mini-mapa-monta-v1 ({DATA}): = mini-mapa-v133 sem os mapas das páginas (tabela CFG vazia). SÓ para /travel-requirements e as páginas de país, que montam o mapa por WASmini.monta. O resto do código é igual. Desfazer: voltar para mini-mapa-v133.js. */\n', f'saíram {len(fatias)} mapas'); sys.exit()

D1 = X['d']; N = X['de'] + 1; IDX, CASCA, novos = {}, {}, 0
for k, (t, v) in fatias.items():
    b = t.encode(); IDX[k] = h8(b); novos += grava(S, f'{D1}/{k}-{IDX[k]}.json', b); c = casca(v)
    if c is not None: CASCA[k] = c
TXT = {}
for l, T in textos(v for _, v in fatias.values()).items(): b = J(T).encode(); TXT[l] = [h8(b)]; novos += grava(S, f'{D1}/textos-{l}-{TXT[l][0]}.json', b)

# 2. Motor: as mesmas trocas do v158 dos perfis
troca('@@DADOS@@', f'''// v{N}: os mapas ficam em {D1}/<chave>-<versão>.json, um por página, e só vêm quando o mapa chega perto da tela.
// IDX: chave -> versão (início do sha256 do arquivo). CASCA: só as páginas com mais de uma figura ou com marca (figsvg, figtall, esc, px). TXT: textos por língua, para figura com data-mm.
// Não mexer à mão nestas linhas: somar.py --serie {SERIE}
const DADOS='https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/{D1}/';
const IDX={J(IDX)};
const CASCA={J(CASCA)};
const TXT={J(TXT)};
const tem=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);''')
troca("const C0=(/\\/mundo-was\\//.test(location.pathname)&&CFG['mundo-was--'+PSLUG])||CFG[PSLUG],cfgDe=",
      "const CHAVE=/\\/mundo-was\\//.test(location.pathname)&&tem(IDX,'mundo-was--'+PSLUG)?'mundo-was--'+PSLUG:tem(IDX,PSLUG)?PSLUG:'';\n"
      "const C0=CHAVE?(tem(CASCA,CHAVE)?CASCA[CHAVE]:{}):null,cfgDe=")
troca('''let TPT=null;
function completaIdioma(cfg){
''', f'''// v{N}: a tabela vem pronta em textos-<língua>-<versão>.json, e só quando falta mesmo algum texto
let TPT=null,PTX=null;
// duas tentativas, 15 s cada (60 s na tabela de textos, maior); a segunda não usa a cópia guardada no navegador
function baixa(nome,ms){{const uma=o=>{{const c=window.AbortController?new AbortController():null,r=c&&setTimeout(()=>c.abort(),ms||15000);if(c) o.signal=c.signal;
    return fetch(DADOS+nome+'.json',o).then(x=>{{if(!x.ok) throw 0;return x.json()}}).then(j=>{{clearTimeout(r);if(!j||typeof j!=='object') throw 0;return j}},e=>{{clearTimeout(r);throw e}})}};
  return uma({{}}).catch(()=>new Promise(ok=>setTimeout(ok,1000)).then(()=>uma({{cache:'reload'}})))}}
let PDD=null;const dadosPg=()=>PDD||(PDD=baixa(CHAVE+'-'+IDX[CHAVE]));
const textosL=()=>PTX||(PTX=Promise.all((TXT[L]||[]).map(v=>baixa('textos-'+L+'-'+v,60000))).then(ps=>{{TPT=new Map();ps.forEach(p=>Object.entries(p).forEach(([a,b])=>{{if(!TPT.has(a)) TPT.set(a,b)}}))}}));
const faltaL=v=>Array.isArray(v)?v.some(faltaL):!!v&&typeof v==='object'&&(typeof v.pt==='string'&&('en' in v||'es' in v)?!v[L]:Object.values(v).some(faltaL));
function completaIdioma(cfg){{
''')
a = m.index('  if(!TPT){TPT=new Map();const w='); b = m.index('\n', a); assert m[a:b].endswith('w(CFG)}'); m = m[:a] + '  if(!TPT) TPT=new Map();' + m[b:]
# início de cada mapa: o que vem de data-mm segue na hora, como antes; o que vem da página espera o arquivo
a = m.index('function inicia(fig){'); b = m.index('\n   // v71: cfg.cap', a); velho = m[a:b]
quem = "const ct=cfgDe(fig.__mmi);cfg=fig.hasAttribute('data-mm')&&!(ct&&ct.px)?JSON.parse(fig.getAttribute('data-mm')):ct" if X['px'] else "cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)"
assert velho.count('\n') == 2 and '{let cfg;try{' + quem + '}catch(e){falha(fig);return}' in velho and velho.endswith('cfg=completaIdioma(cfg);'), velho
da = "{const c=cfgDe(f.__mmi);return !f.hasAttribute('data-mm')||!!(c&&c.px)}" if X['px'] else "!f.hasAttribute('data-mm')"
m = m[:a] + f'''// v{N}: o arquivo da página não veio: a mesma caixa de quando o motor não vem
const daPagina=f=>{da};
let SEMD=0;function semDados(){{if(SEMD) return;SEMD=1;const F=FIGS.filter(daPagina);
  if(typeof window.wasSemMapa==='function'&&F.length===FIGS.length) window.wasSemMapa();else F.forEach(f=>falha(f))}}
function inicia(fig){{
  // 05/12: data-mm da figura (CMS) vem sem o idioma da página: completa pelas configs do build (texto PT igual) e, se houver, pela config da página
  const vai=cfg=>{{if(L==='pt'||!fig.hasAttribute('data-mm')||!faltaL(cfg)) return segue(fig,cfg);textosL().catch(()=>{{}}).then(()=>segue(fig,completaIdioma(cfg)))}};
  if(!daPagina(fig)){{let cfg;try{{cfg=JSON.parse(fig.getAttribute('data-mm'))}}catch(e){{falha(fig);return}}vai(cfg);return}}
  if(temGL()) carregaML().catch(()=>{{}}); // o MapLibre vem junto com os dados, sem fila
  dadosPg().then(D=>vai(Array.isArray(D)?D[fig.__mmi]:fig.__mmi===0?D:null),semDados)}}
function segue(fig,cfg){{''' + m[b:]
assert not re.search(r'\bCFG\b(?! pelo|\[slug\]|\))', m), 'sobrou uso de CFG'
fim(f'/* mini-mapa-{SERIE}-v{N} ({DATA}): SÓ para o {X["onde"]}. = mini-mapa-{SERIE}-v{N - 1} dividido: aqui só o motor; os mapas das páginas ficam em v1/mini/{D1}/, um arquivo por página. Aparência e comportamento iguais.\n'
    f'   Mapa novo: somar.py --serie {SERIE}. Histórico das versões: cabeçalho do v{N - 1} e v1/mini/LEIA.md. Desfazer: voltar para {velho_n}. */\n', f'páginas {len(IDX)} | com casca {len(CASCA)} | arquivos de dados novos {novos}')
