"""Mapa parado de Hang Sơn Đoòng, sem a entrada da caverna: mesmos pontos e linha do lote 3 (ferramentas/mapas-desenhados-2026-12-26/lote-3/mapas-lote-3.json). Só nomes próprios: serve às 4 línguas."""
import json, math, os
AQ = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(AQ + '/../mapas-desenhados-2026-12-26/lote-3/mapas-lote-3.json', encoding='utf8'))['hang-son-doong']
X0, X1, Y0, Y1 = 106.17, 106.67, 17.39, 17.66; L = 1200; K = 1 / math.cos(math.radians(17.5)); A = round(L * (Y1 - Y0) * K / (X1 - X0))
px = lambda x, y: (round((x - X0) / (X1 - X0) * L, 1), round((Y1 - y) / (Y1 - Y0) * A, 1))
ROT = {'Gruta de Phong Nha': 'Động Phong Nha', 'Gruta do Paraíso': 'Động Thiên Đường'}  # nome vietnamita: vale nas 4 línguas
LADO = {'Đồng Hới': 'end', 'Hang Én': 'end'}
def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {A}" width="{L}" height="{A}" role="img"><title>Phong Nha–Kẻ Bàng</title><rect width="{L}" height="{A}" fill="#0a1622"/>']
    ln = M['lin'][0]['p']; assert all(y > 17.44 and x > 106.3 for x, y in ln)
    o.append('<polyline fill="none" stroke="#e8d27a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" points="' + ' '.join('%s,%s' % px(*q) for q in ln) + '"/>')
    for q in M['pts']:
        n = q[2]['pt'] if isinstance(q[2], dict) else q[2]; x, y = px(q[0], q[1]); n = ROT.get(n, n); e = LADO.get(n) == 'end'
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{"#d99bff" if q[3] == "poi" else "#ffffff"}" stroke="#0a1622" stroke-width="3"/><text x="{round(x + (-18 if e else 18), 1)}" y="{round(y + 9, 1)}" text-anchor="{"end" if e else "start"}" font-family="Lato,Arial,sans-serif" font-size="28" fill="#fff">{n}</text>')
    o.append(f'<text x="24" y="{A - 24}" font-family="Lato,Arial,sans-serif" font-size="22" fill="#c9d1d9">World Adventure Society</text></svg>\n')
    return ''.join(o)
