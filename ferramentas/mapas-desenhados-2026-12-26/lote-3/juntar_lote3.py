"""Junta mapas-lote-3.json aos mini-mapas. Uso: python3 -B juntar_lote3.py <pasta com v89 e v145> <pasta de saída> [base-destinos novo-destinos base-geral novo-geral]
Sem os 4 nomes: destinos-v89 -> destinos-v90 e v145 -> v146. Não escreve por cima de arquivo que existe. Para se a base mudou alguma das 34 páginas (aí: rodar gera_lote3.py em cima da base nova)."""
import base64, hashlib, json, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); V = A + '/../../../v1/mini/'; E, S = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'
N = sys.argv[3:7] or ['mini-mapa-destinos-v89', 'mini-mapa-destinos-v90', 'mini-mapa-v145', 'mini-mapa-v146']; assert len(N) == 4
D = json.load(open(A + '/dados-lote-3.json')); M = json.load(open(A + '/mapas-lote-3.json')); J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))
def le(f): t = open(f, encoding='utf8', newline='').read(); a = t.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(t[a:]); assert J(C) == t[a:a + n]; return t[:a], C, t[a + n:]
for velho, novo, tipo, origem in ((N[0], N[1], 'destinos', 'mini-mapa-destinos-v88'), (N[2], N[3], 'exploradores', 'mini-mapa-v144')):
    a, C, z = le(E + velho + '.js'); _, O, _ = le(V + origem + '.js'); ks = [k for k in M if D[k]['tipo'] == tipo]; antes = {k: J(v) for k, v in C.items()}
    mud = [k for k in ks if C.get(k) != O[k]]; assert not mud, f'{velho} já mudou {mud}: rodar gera_lote3.py em cima dela antes de juntar'
    for k in ks: C[k] = M[k]
    if tipo == 'destinos':  # 1) tabela_vale: o mapa com px:1 vence o data-mm que está no CMS; 2) cfg.alt: texto para leitor de tela
        for x, y in (("cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)", "const ct=cfgDe(fig.__mmi);cfg=fig.hasAttribute('data-mm')&&!(ct&&ct.px)?JSON.parse(fig.getAttribute('data-mm')):ct"),
                     ("const desc=img&&(img.getAttribute('data-mapa-alt')||img.alt);", "const desc=lo(cfg.alt)||(img&&(img.getAttribute('data-mapa-alt')||img.alt));")):
            if y not in z: assert z.count(x) == 1, x; z = z.replace(x, y)
    else: assert '!(ct&&ct.px)' in z, 'a v145 devia ter o tabela_vale'
    assert set(C) == set(antes) and [k for k in C if J(C[k]) != antes[k]] == [k for k in C if k in ks], 'mudou página fora do lote'
    t = f'/* {novo} (lote 3, 26/12/2026): = {velho} + {len(ks)} mapas com as rotas e os lugares que faltavam. Guia: ferramentas/mapas-desenhados-2026-12-26/lote-3/JUNTAR.md. Desfazer: voltar para {velho}.js. */\n' + a + J(C) + z
    os.makedirs(S, exist_ok=True); assert not os.path.exists(S + novo + '.js'), novo + ' já existe'
    b = t.encode(); open(S + novo + '.js', 'wb').write(b); subprocess.run(['node', '--check', S + novo + '.js'], check=True); print(novo, len(b), len(ks), 'mapas trocados', 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode())
