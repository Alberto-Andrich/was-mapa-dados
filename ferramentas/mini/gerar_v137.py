"""v137 (24/12/2026) = v136 + camadas novas (vulcões v4, cumes v3 e as outras seis com aviso) + dicionários dados-v2 + caixa de aviso na ficha.
Ficha com aviso (campo al) não mostra "Melhores meses". Mais nada muda; as configs das páginas são as da v136.
Uso, na raiz: python3 -B ferramentas/mini/gerar_v137.py            -> v1/mini/mini-mapa-v137.js
              python3 -B ferramentas/mini/gerar_v137.py destinos   -> v1/mini/mini-mapa-destinos-v82.js (= destinos-v81 + o mesmo + a regra de acesso, campo rg, numa caixa na ficha do vulcão)
              python3 -B ferramentas/mini/gerar_v137.py reportagens -> v1/mini/mini-mapa-reportagens-v2.js (= reportagens-v1 + o mesmo da v137; tem hash no registro do Webflow)
Terceiro argumento opcional: pasta de saída (para testar sem criar arquivo em v1/). Desfazer: voltar o rodapé para o arquivo anterior."""
import re, sys, os
alvo = sys.argv[1] if len(sys.argv) > 1 else 'v137'
base, nova = {'v137': ('mini-mapa-v136', 'mini-mapa-v137'), 'destinos': ('mini-mapa-destinos-v81', 'mini-mapa-destinos-v82'), 'reportagens': ('mini-mapa-reportagens-v1', 'mini-mapa-reportagens-v2')}[alvo]
saida = sys.argv[2] if len(sys.argv) > 2 else 'v1/mini'
s = open(f'v1/mini/{base}.js', encoding='utf8').read()
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
def t(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
# 1. arquivos novos. Sem a reserva do Webflow: a cópia de lá é a antiga, sem aviso.
for velho, novo in (('destaques-v1', 'destaques-v2'), ('cumes-v1', 'cumes-v3'), ('mergulho-trekking-v1', 'mergulho-trekking-v2'), ('camadas2-v1', 'camadas2-v2'),
                    ('vulcoes-v2', 'vulcoes-v4'), ('fauna-ativ-v1', 'fauna-ativ-v2'), ('naufragios-v1', 'naufragios-v2'), ('cavernas-v3', 'cavernas-v4')):
    assert os.path.isfile(f'v1/mapa-aventura/mapa-{novo}.json')
    s, n = re.subn(r"\['" + re.escape(W) + f"mapa-aventura/mapa-{velho}" + r"\.json',WF\+'[0-9a-f]+_mapa-" + velho + r"\.json'\]", f"['{W}mapa-aventura/mapa-{novo}.json']", s)
    assert n == 1, velho
# 2. dicionários novos; o antigo fica de reserva (os avisos já vêm nas 4 línguas dentro da ficha)
t("pegaU([(L==='fr'?GHF:GHB)+'i18n/dados-'+L+'.json'])", f"pegaU(['{W}i18n/dados-v2-'+L+'.json',(L==='fr'?GHF:GHB)+'i18n/dados-'+L+'.json'])")
# 3. ficha: aviso no lugar dos meses
t("if(d.meses&&d.meses.length&&d.meses.length<12)", "if(!d.al&&d.meses&&d.meses.length&&d.meses.length<12)")
t("// ---------- ficha ----------\n", """// ---------- ficha ----------
// v137: aviso da ficha (campo al), igual ao do Mapa da aventura
const TAL={pt:['Aviso de viagem','Fontes: ','Conferido em','pt-BR'],en:['Travel advisory','Sources: ','Checked on','en-US'],es:['Aviso de viaje','Fuentes: ','Consultado el','es-ES'],fr:['Avis aux voyageurs','Sources\\u00a0: ','Vérifié le','fr-FR']}[L];
function avisoFicha(a){if(!a||!a.t) return '';let q='';if(a.d) try{q=TAL[2]+' '+new Date(a.d+'T12:00:00').toLocaleDateString(TAL[3],{day:'numeric',month:'long',year:'numeric'})}catch(_){}
  const f=(a.f||[]).map(x=>'<a href="'+esc(x[1])+'" target="_blank" rel="noopener">'+esc(x[0])+'</a>').join(' · ');
  return '<div class="wmm-al" role="note"><b>⚠ '+TAL[0]+'</b><p>'+esc(a.t[L]||a.t.pt)+'</p>'+(f||q?'<p class="fo">'+(f?TAL[1]+f:'')+(f&&q?' · ':'')+q+'</p>':'')+'</div>'}
""")
t("(meta?'<div class=\"mt\">'+esc(meta)+'</div>':'')+(tx?'<p>'+esc(tx)+'</p>':'')+(ext?", "(meta?'<div class=\"mt\">'+esc(meta)+'</div>':'')+avisoFicha(d.al)+(tx?'<p>'+esc(tx)+'</p>':'')+(ext?")
t(".wmm-f .aq{", """.wmm-f .wmm-al{border:1px solid #ff8f86;border-left-width:5px;border-radius:5px;background:#2a1214;padding:12px 14px;margin:2px 0}
.wmm-f .wmm-al b{display:block;color:#fff!important;font-size:15px;line-height:1.3;margin:0 0 6px}.wmm-f .wmm-al p{margin:0!important;color:#fbe9e7!important;font-size:14.5px!important;line-height:1.5!important}
.wmm-f .wmm-al .fo{font-size:12.5px!important;color:#e3c9c6!important;margin-top:8px!important}.wmm-f .wmm-al a{color:#ffc9c3!important;text-decoration:underline}.wmm-f .wmm-al a:focus-visible{outline:2px solid #64aaff;outline-offset:2px}
.wmm-f .aq{""")
if alvo == 'destinos':
    # 4. vulcão com regra de acesso e sem aviso (campo rg, posto por vulcoes_v4.py): o "Como fazer" inteiro, com a regra, vai para uma caixa. Os meses ficam: não está fechado.
    t("+avisoFicha(d.al)+", "+(d.al?avisoFicha(d.al):d.rg&&d.fazer?avisoFicha({d:d.rg,t:{[L]:d.fazer}},{pt:'Regras e riscos',en:'Rules and risks',es:'Reglas y riesgos',fr:'Règles et risques'}[L]):'')+")
    t("function avisoFicha(a){", "function avisoFicha(a,tit){")
    t("<b>⚠ '+TAL[0]+'</b>", "<b>⚠ '+(tit||TAL[0])+'</b>")
s = f'/* {nova} (24/12/2026): = {base} + avisos nas fichas (vulcões v4, cumes v3 e as outras camadas com aviso), dicionários dados-v2 e nada de "melhores meses" em ficha com aviso. Gerador: ferramentas/mini/gerar_v137.py. Desfazer: voltar o rodapé para {base}.js. */\n' + s
open(f'{saida}/{nova}.js', 'w', encoding='utf8').write(s); print(f'{saida}/{nova}.js', len(s.encode()))
