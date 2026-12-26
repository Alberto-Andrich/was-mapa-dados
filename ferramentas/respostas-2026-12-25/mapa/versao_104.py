"""mapa-aventura-v104 (25/12/2026): o cartão do guia mostra também fechamentos e regras (decisão 6 do Alberto, 25/12, 23h22).
Uso, na raiz do repositório: python3 -B ferramentas/respostas-2026-12-25/mapa/versao_104.py           grava em saida/v1/mapa-aventura/ (não toca em v1/)
                             python3 -B ferramentas/respostas-2026-12-25/mapa/versao_104.py --testar  só confere o que está em saida/
Lê v1/mapa-aventura/mapa-aventura-v103.js e regras.json (feito por regras_dos_guias.py, só com frases dos guias).
Grava mapa-aventura-v104.js e guias/regras-1-{pt,en,es,fr}.json. O mapa pede só o da língua da página; se falhar, o cartão fica como na v103.
Frase com fim marcado (ate) some sozinha no dia seguinte. A rotina diária gerar_guias.py não toca nos regras-1-*.json."""
import json, os, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(AQ, '..', '..', '..')); S = AQ + '/saida/v1/mapa-aventura/'; LG = ('pt', 'en', 'es', 'fr')
ler = lambda p: open(p, encoding='utf-8').read()
def troca(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
KILI = {'pt': 'Ascensão ao Uhuru Peak pelas rotas Machame, Lemosho ou Marangu (6 a 9 dias). Ninguém sobe sozinho: o parque exige guia, e a subida só pode ser feita com operadora registrada e licenciada.',
 'en': 'Climbing Uhuru Peak via the Machame, Lemosho or Marangu routes (6 to 9 days). No one climbs alone: the park requires a guide, and the climb must be run by a registered, licensed operator.',
 'es': 'Ascenso al Uhuru Peak por las rutas Machame, Lemosho o Marangu (6 a 9 días). Nadie sube solo: el parque exige guía, y el ascenso solo puede hacerse con un operador registrado y con licencia.',
 'fr': 'Ascension de l’Uhuru Peak par les voies Machame, Lemosho ou Marangu (6 à 9 jours). Personne ne monte seul\u00a0: le parc exige un guide, et l’ascension ne peut se faire qu’avec une agence enregistrée et agréée.'}  # 26/12: fontes em ../SEGUNDA-LEITURA.md
V103 = 'v1/mapa-aventura/mapa-aventura-v103.js'
CAB = '/* mapa-aventura-v104 (25/12/2026): = v103 + caixa "Fechamentos e regras" no cartão do guia (Huascarán, Fuji, Manaslu, Tubbataha e mais 29), lida de guias/regras-1-{língua}.json, e guia obrigatório na ficha do Kilimanjaro. Gerado por versao_104.py; LEIA: ferramentas/respostas-2026-12-25/LEIA.md. Desfazer: voltar para mapa-aventura-v103.js. */\n'
JS = [
 ("pegaJ(GHB+'mapa-aventura/guias/guias-1-'+LDAD+'.json').catch(()=>null)]));", "pegaJ(GHB+'mapa-aventura/guias/guias-1-'+LDAD+'.json').catch(()=>null),pegaJ(GHB+'mapa-aventura/guias/regras-1-'+LDAD+'.json').catch(()=>null)]));"),
 ("nf,cv,cs,ew,gui]])=>{", "nf,cv,cs,ew,gui,reg]])=>{REG=reg&&reg.g||{};if(Array.isArray(dest))dest.forEach(d=>{if(d.q===756790&&d.fazer)d.fazer=KILI104[LDAD]||KILI104.pt});"),
 ("function botGuia(g){", """// v104: fechamentos e regras, com as frases do próprio guia; a frase com fim marcado (item 1) some depois da data
let REG={};
// ficha do Parque Nacional do Kilimanjaro: guia obrigatório
const KILI104=""" + json.dumps(KILI, ensure_ascii=False, separators=(',', ':')) + """;
const TXR={pt:['Fechamentos e regras','Do guia da WAS, atualizado em'],en:['Closures and rules','From the WAS guide, updated on'],es:['Cierres y reglas','De la guía de la WAS, actualizada el'],fr:['Fermetures et règles','Du guide de la WAS, mis à jour le']}[LDAD]||['Fechamentos e regras','Do guia da WAS, atualizado em'];
(function(){const st=document.createElement('style');st.textContent='.wasmapa .g-regra{border:1px solid #e0b04a;border-left-width:5px;border-radius:5px;background:#241d0e;padding:12px 14px;margin:4px 0 12px;color:#fbf3df}.wasmapa .ficha .g-regra b{color:#fff}.wasmapa .ficha .g-regra>b{display:block;font:700 15px/1.3 Montserrat,system-ui,sans-serif;margin:0 0 6px}.wasmapa .ficha .g-regra p{margin:0 0 8px!important;color:#fbf3df;font-size:14px!important;line-height:1.5}.wasmapa .ficha .g-regra p:last-child{margin:0!important}.wasmapa .ficha .g-regra .g-fo{font-size:12px!important;color:#dccfae}';document.head.appendChild(st)})();
function regHtml(s){const r=Object.prototype.hasOwnProperty.call(REG,s)?REG[s]:null;if(!r) return '';const h=new Date(),p2=n=>String(n).padStart(2,'0'),hj=h.getFullYear()+'-'+p2(h.getMonth()+1)+'-'+p2(h.getDate()),l=r.i.filter(x=>!x[1]||hj<=x[1]);if(!l.length) return '';
  const d=new Date(r.d+'T12:00:00').toLocaleDateString({pt:'pt-BR',en:'en-US',es:'es-ES',fr:'fr-FR'}[LDAD]||'pt-BR',{day:'numeric',month:'long',year:'numeric'});
  return '<div class="g-regra" role="note"><b>'+TXR[0]+'</b>'+l.map(x=>'<p>'+(x[2]?'<b>'+esc(x[2])+'.</b> ':'')+esc(x[0])+'</p>').join('')+'<p class="g-fo">'+TXR[1]+' '+esc(d)+'</p></div>'}
function botGuia(g){"""),
 ("+'<p>'+esc(p.t)+'</p>')+(p.g.length?", "+'<p>'+esc(p.t)+'</p>')+regHtml(p.s)+(p.g.length?")]
def mapa(s):
    for a, b in JS: s = troca(s, a, b)
    return CAB + s
def dados():
    R = json.load(open(AQ + '/regras.json', encoding='utf-8'))['guias']
    return {l: json.dumps({'v': 1, 'g': {s: {'d': o['d'], 'i': [[x['t'][l], x['ate']] + ([x['r'][l]] if x['r'] else []) for x in o['i']]} for s, o in R.items()}}, ensure_ascii=False, separators=(',', ':')) for l in LG}
if __name__ == '__main__':
    arq = {'mapa-aventura-v104.js': mapa(ler(V103)), **{f'guias/regras-1-{l}.json': t for l, t in dados().items()}}
    if '--testar' not in sys.argv:
        os.makedirs(S + 'guias', exist_ok=True)
        for p, t in arq.items(): open(S + p, 'w', encoding='utf-8').write(t)
    for p, t in arq.items(): assert ler(S + p) == t, p; print('ok', p, len(t.encode()))
    subprocess.run(['node', '--check', S + 'mapa-aventura-v104.js'], check=True)
    # só muda isso: desfazendo as 4 trocas, volta a v103 inteira
    s = ler(S + 'mapa-aventura-v104.js')[len(CAB):]
    for a, b in JS: s = troca(s, b, a)
    assert s == ler(V103); G = {l: {x['s']: x for x in json.load(open(f'v1/mapa-aventura/guias/guias-1-{l}.json'))['g']} for l in LG}
    for l in LG:
        g = json.loads(ler(S + f'guias/regras-1-{l}.json'))['g']; assert not set(g) - set(G[l]), set(g) - set(G[l]); assert not [k for k in g if G[l][k].get('a')], 'guia com alerta'
    k = [x for x in json.load(open('v1/mapa-aventura/mapa-destaques-v5.json')) if x['q'] == 756790]; assert len(k) == 1 and KILI['pt'].startswith(k[0]['fazer']) and 'mapa-destaques-v5.json' in s
    print('igual à v103 fora das 4 trocas;', len(g), 'guias, todos no mapa e sem alerta de viagem')
