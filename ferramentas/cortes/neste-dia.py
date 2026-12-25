# Neste dia na aventura: gera v1/neste-dia/foco-<versão>.json = {hash da chave de v1/leves-c: posição 0 a 100}, só das fotos em que
# o corte pelo meio (miniaturas 88x60 e 112x72, calendário 16:10) tira parte do rosto. Uso: python3 ferramentas/cortes/neste-dia.py 1.0.1
# Foto de pé: a posição é vertical. Foto deitada: é horizontal (o script põe o mesmo número nos dois eixos; só um deles corta).
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rostos import RAIZ, rostos, corte, foco
CAIXA = 1.588
# postos à mão, conferidos nas fotos (o detector não acha) ou pedidos pelo Alberto (Lewis e Clark, Wilkins)
MAO = {'Detail_Lewis___Clark': 16, 'Hubert_Wilkins_1931': 33, 'Handmade_oil_painting': 14, 'Frederick_Catherwood': 0, '26_Cornelis_de_Hout': 14, 'FranciscoMoreno': 14,
 'Marc-Joseph_Marion': 20, 'A_Man_on_the_Moon': 14, 'Frontispice': 14, 'Mercury-Atlas_5_Eno': 14, 'Samchamprifle': 14}
# fotos de pessoa, de pé, SEM miniatura no repositório (vêm do Commons): 14 é o valor do meio dos retratos medidos; não vistas
RETRATO = ['Portraits_d_Antoine_Thompson', 'brigadier_general_Zebulon', 'Portrait_of_Galileo', 'Pavel_Belyayev', 'Gardiner_Greene', 'James_Marshall', 'Luigi_Amedeo', 'Col_Charles_Lindbergh',
 'Lousma', 'Archibald_Menzies', 'Rick_Hansen', 'Brian_Jones_1999', 'Charles-Wilkes', 'Geoffroy_Saint-Hilaire', 'Alexandre_Rodrigues_Ferreira', 'Emmanuel_Hamelin', 'Michael_Collins__S69', 'Scott_Carpenter_1964',
 'Chiaki_Mukai', 'Or_lie_Antoine', 'Dave_Scott_Apollo', 'Frederick_Cook_1917', 'Patrick_Gass', 'Charles_Sturt', 'portrait_of_Pawe', 'S_georgi_ivanov', 'Edward_A__Wilson', 'Muszaphar', 'WaleriBykowski',
 'Robert_Dudley_II', 'Chris_Hadfield', 'Bildnis_Ferdinand_von_Zeppelin', 'ChristaMcAuliffe', 'Pallas_PS', 'Official_NASA_portrait_Charles', 'Ueli_Steck', 'Marc_Garneau', 'Janice_Voss', 'Julie_Payette', 'Aurel_Stein',
 'Portrait_of_Simone_Moro', 'Alice_eastwood', 'Don_Walsh', 'RichardFGordon', 'Fred_Haise', 'Commander_Eileen', 'Frederick_William_Beechey', 'Edward_John_Eyre', 'Roberta_Bondar', 'Arthur_C__Clarke', 'Eivind_Astrup', 'Tournefort_Joseph']

def chave(f):
    f = urllib.parse.unquote(f).replace(' ', '_'); h = 5381; u = f.encode('utf-16-le')
    for i in range(0, len(u), 2): h = ((h * 33) ^ (u[i] | u[i + 1] << 8)) & 0xffffffff
    return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', f))[:60] + '-' + format(h, 'x')

if __name__ == '__main__':
    d = json.load(open(os.path.join(RAIZ, 'v1/neste-dia/neste-dia-dados.json'))); razao = {x['p']['f']: x['p']['r'] for x in d['fatos'] if x.get('p')}
    out, usados, n = {}, set(), dict(medidas=0, mao=0, sem_ver=0)
    for f, r in sorted(razao.items()):
        k = chave(f); p = os.path.join(RAIZ, 'v1/leves-c', k + '-480.webp'); v = None
        m = [x for x in MAO if x in k]
        if m: v = MAO[m[0]]; usados.add(m[0]); n['mao'] += 1
        elif os.path.exists(p):
            a = rostos(p)
            if a and corte(a[0], a[1], CAIXA) > .05: v = foco(a[0], a[1], CAIXA); n['medidas'] += 1
        else:
            m = [x for x in RETRATO if x in k]
            if m and r < 1.2: v = 14; n['sem_ver'] += 1
            usados.update(m)
        if v is not None:
            h = k.rsplit('-', 1)[1]; assert out.get(h, v) == v; out[h] = v
    faltou = [x for x in list(MAO) + RETRATO if x not in usados]
    a = os.path.join(RAIZ, 'v1/neste-dia/foco-%s.json' % sys.argv[1])
    if os.path.exists(a): sys.exit('já existe: ' + a)
    json.dump(out, open(a, 'w'), separators=(',', ':')); print(n, len(out), os.path.getsize(a), 'não casaram:', faltou)
