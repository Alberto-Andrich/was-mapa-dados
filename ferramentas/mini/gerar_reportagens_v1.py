#!/usr/bin/env python3
"""Gera v1/mini/mini-mapa-reportagens-v1.js (24/12/2026): mini-mapa só das reportagens.
Base: código do mini-mapa-v135 + as configs das 14 reportagens com mapa (não leva os perfis nem os destinos).
Aceita /world/<nome novo> e /mundo-was/<nome antigo>, com ou sem /en /es /fr, com ou sem a ponte do tema.
Uso: python3 ferramentas/mini/gerar_reportagens_v1.py   (não sobrescreve: versão nova = arquivo novo)"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAI = R + '/v1/mini/mini-mapa-reportagens-v1.js'
if os.path.exists(SAI) and '--refazer' not in sys.argv: sys.exit('já existe: ' + SAI)
# nome novo (em /world/) -> nome antigo (em /mundo-was/)
NOMES = {'aeropostale': 'a-saga-da-aeropostale', 'portuguese-navigators': 'a-saga-da-navegacao-portuguesa', 'brejoes-connection': 'brejoes-connection',
  'pantanal-fires-2020': 'incendios-do-pantanal-2020', 'inuit': 'inuit', 'world-by-land': 'mundo-por-terra', 'northeast-greenland': 'northeast-greenland',
  'northwest-passage': 'northwest-passage', 'the-leap': 'o-salto', 'pantanal': 'pantanal', 'polar-route': 'rota-polar', 'socotra': 'socotra', 'yellowstone': 'yellowstone', 'antarctica': 'antarctica'}
s = open(R + '/v1/mini/mini-mapa-v135.js', encoding='utf-8').read()
i = s.index('const CFG='); cfg, e = json.JSONDecoder().raw_decode(s[i + 10:])
codigo = s[i + 10 + e:]
novo = {n: cfg['mundo-was--' + a] if 'mundo-was--' + a in cfg else cfg[a] for n, a in NOMES.items()}
# Socotra (24/12): sem as linhas de voo e sem os dois lugares que só existiam por causa delas
m = novo['socotra'][0]
assert len(m['lin']) == 2 and all('Jid' in json.dumps(l['d'], ensure_ascii=False) for l in m['lin'])
del m['lin']
antes = len(m['pts']); m['pts'] = [p for p in m['pts'] if p[2]['pt'] not in ('Jidá (Jeddah)', 'Mukalla')]; assert antes - len(m['pts']) == 2
m['pts'].sort(key=lambda p: p[2]['pt'] != 'Hadibo (capital)')  # a ficha abre em Hadibo, e não em Áden
def troca(a, b):
    global codigo
    assert codigo.count(a) == 1, (codigo.count(a), a[:80]); codigo = codigo.replace(a, b)
troca("const PSLUG=location.pathname.replace(/\\/+$/,'').split('/').pop();",
"""// endereço real da página: a ponte do tema mostra /mundo-was/<nome antigo> durante a carga; aqui valem os dois
const PONTE=window.__wasPonte,CAMI=PONTE&&PONTE.velho===location.pathname?PONTE.novo:location.pathname;
const NOVO=""" + json.dumps({a: n for n, a in NOMES.items() if a != n}, separators=(',', ':')) + """; // nome antigo -> nome novo
const REP=(CAMI.match(/^\\/(?:(?:en|es|fr)\\/)?(?:world|mundo-was)\\/([^\\/]+)\\/*$/)||[])[1],PSLUG=REP&&Object.prototype.hasOwnProperty.call(NOVO,REP)?NOVO[REP]:REP;""")
troca("const C0=(/\\/mundo-was\\//.test(location.pathname)&&CFG['mundo-was--'+PSLUG])||CFG[PSLUG],", "const C0=PSLUG&&Object.prototype.hasOwnProperty.call(CFG,PSLUG)?CFG[PSLUG]:null,")
troca("const p0=location.pathname,", "const p0=CAMI,")
troca("""querySelector('a[href*="mapa-da-aventura"]')""", """querySelector('a[href*="mapa-da-aventura"],a[href*="adventure-map"]')""")
cab = """/* WAS · mini-mapa das reportagens · v1 (24/12/2026). Código do mini-mapa-v135 só com os mapas de 14 reportagens (cerca de 0,4 MB em vez de 2,7 a 2,9 MB).
   Aceita /world/<nome novo> e /mundo-was/<nome antigo>, nas 4 línguas. O mapa (MapLibre e dados) só carrega quando a figura chega a 400 px da tela.
   Socotra: sem as linhas de voo. Gerador: ferramentas/mini/gerar_reportagens_v1.py. Mudou algo? Arquivo novo (v2); nunca editar este: o hash está registrado.
   Desfazer: ver v1/mini/LEIA-reportagens.md. */
(function(){
'use strict';
if(window.__wasMiniRep) return;window.__wasMiniRep=1;
const CFG="""
open(SAI, 'w', encoding='utf-8').write(cab + json.dumps(novo, ensure_ascii=False, separators=(',', ':')) + codigo)
print(SAI, os.path.getsize(SAI))
