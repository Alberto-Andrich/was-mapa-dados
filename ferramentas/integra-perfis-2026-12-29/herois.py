"""v1/herois/herois.json com os 10 artistas (grupo novo "arti"). Endereço fixo: as páginas leem este nome, por isso não é arquivo novo e o instalar.py não o toca.
Na raiz: python3 -B ferramentas/integra-perfis-2026-12-29/herois.py            confere e grava a proposta em saida/trocar/herois.json
         ... herois.py aplicar    parte do v1 de agora, guarda cópia em antes/herois.json e grava      ... herois.py desfazer    tira só os 10 e o grupo"""
import json, os, sys
import comum
from comum import J, R
p = R + '/v1/herois/herois.json'; H = J(p); modo = sys.argv[1] if len(sys.argv) > 1 else ''; assert modo in ('', 'aplicar', 'desfazer'); pro = J(comum.ART + '/saida/herois.json')
novos = [h for h in pro['herois'] if h['g'] == 'arti']; g = next(x for x in pro['grupos'] if x['id'] == 'arti'); sl = {h['slug'] for h in novos}
assert sl == {P['slug'] for P in comum.carrega(comum.LOTES['H']).values()} and len(sl) == 10
for h in novos: k = h['img'].split('/leves-h/')[1][:-10]; assert comum.tem(k) and len(h['resumo']) == len(h['nome']) == 4 and all(h['resumo']), h['slug']
velho = [h for h in H['herois'] if h['slug'] not in sl]; gr = [x for x in H['grupos'] if x['id'] != 'arti']; n0 = len(H['herois'])
if modo == 'desfazer': H.update(v='1.0.0', gerado='2026-12-13', herois=velho, grupos=gr)
else: H.update(v='1.1.0', gerado=comum.DATA, herois=velho + novos, grupos=gr + [g])
t = json.dumps(H, ensure_ascii=False, **(dict(indent=1) if '\n' in open(p, encoding='utf-8').read(200) else dict(separators=(',', ':'))))
if modo == 'aplicar' and n0 == len(velho): os.makedirs(comum.B + '/antes', exist_ok=True); open(comum.B + '/antes/herois.json', 'wb').write(open(p, 'rb').read())
d = p if modo else comum.S + '/trocar/herois.json'; os.makedirs(os.path.dirname(d), exist_ok=True); open(d, 'w', encoding='utf-8').write(t); print(modo or 'proposta', os.path.relpath(d, R), '|', n0, '->', len(H['herois']), 'heróis |', len(H['grupos']), 'grupos')
