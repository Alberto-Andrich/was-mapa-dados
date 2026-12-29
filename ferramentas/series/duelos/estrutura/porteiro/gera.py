"""Faz porteiro/corpos.js a partir do worker/corpos.js de AGORA (a versão dos Encontros muda) + Duelo de ideias + o bloco de volta no Tribunal.
Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/porteiro/gera.py [versão]   Não escreve em worker/. Se o arquivo do Worker mudou de forma, para e avisa."""
import os,re,sys
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../../..'); V=sys.argv[1] if len(sys.argv)>1 else '1.0.0'
s=open(R+'/worker/corpos.js',encoding='utf8').read()
if 'duel-of-ideas' in s:   # já está no ar: só troca o número, nas duas linhas (SERIES e VOLTA)
    s,n=re.subn(r"('/v1/series/duelos/(?:volta-)?', ')[0-9.]+(')",lambda m:m[1]+V+m[2],s)
    if n!=2: sys.exit(f'worker/corpos.js mudou: achei {n} números, esperava 2')
    open(A+'/corpos.js','w',encoding='utf8').write(s); print('porteiro/corpos.js pronto, versão',V); sys.exit()
def t(a,b,rx=False):
    global s
    n=len(re.findall(a,s)) if rx else s.count(a)
    if n!=1: sys.exit(f'worker/corpos.js mudou, achei {n} vezes: {a}')
    s=re.sub(a,lambda m:m.expand(b),s) if rx else s.replace(a,b)
t(r"(const SERIES = \{.*?\]) \};",r"\1, 'duel-of-ideas': ['was-duelos', '/v1/series/duelos/', '"+V+r"""'] };
// Bloco "No Duelo de ideias" no fim das páginas do Tribunal: [id, começo do arquivo, versão, depois de quê na entrada, depois de quê no caso]. O texto do caso continua no CMS. Desfazer: tirar a linha. Guia: ferramentas/series/duelos/estrutura.
const VOLTA = { 'court-of-history': ['was-duelos-volta', '/v1/series/duelos/volta-', '"""+V+r"""', '#casos', '.w-richtext'] };
const CABECA = 'header.pg-avex-section';""",True)
t("+ (m[1] || 'pt') + '.html'] : null;","+ (m[1] || 'pt') + '.html', CABECA] : null;")
t("  if (!m || !tem(SERIES, m[2])) return null;","  const T = m && [SERIES, VOLTA].find(o => tem(o, m[2])); if (!T) return null;")
t("const [id, pasta, v] = SERIES[m[2]]; return","const [id, pasta, v, naEntrada, noCaso] = T[m[2]]; return")
t("+ v + '-' + (m[1] || 'pt') + '.html'];","+ v + '-' + (m[1] || 'pt') + '.html', (m[3] ? noCaso : naEntrada) || CABECA];")
t(".on('header.pg-avex-section', {",".on(c[2], {")
open(A+'/corpos.js','w',encoding='utf8').write(s); print('porteiro/corpos.js pronto, versão',V)
