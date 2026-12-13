"""Lote B1 (13/12/2026): monta o fieldData das 4 línguas. Uso: python3 montar.py gago_coutinho
Grava backup-webflow/exploradores-lote-b1-2026-12-13/<slug>-<lg>.json (usa o gerador do lote A3)."""
import sys, json, importlib, os
aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, aqui); sys.path.insert(0, os.path.join(aqui, '../lote-a3'))
from gerar_a3 import corpo
CDN = 'https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/'
ICONES = {'aviao': '6b0c68bcf373dab5bba6c60d_perereca-aviao.svg', 'travessia': '6b0c68ce5e8ff86f0c37e348_perereca-travessia.svg',
          'caiaque': '6b0c68bd5e8ff86f0c37da73_perereca-caiaque.svg', 'bussola': '6b0c68bc1f0feb4f7f24e900_perereca-bussola.svg'}
m = importlib.import_module(sys.argv[1])
out = os.path.join(aqui, '../../../backup-webflow/exploradores-lote-b1-2026-12-13')
os.makedirs(out, exist_ok=True)
for lg, d in m.D.items():
    nome = d.get('nome', m.NOME)
    c = corpo(nome, d, lg, m.SLUG)
    c = c.replace(', "deathDate": null', '')  # pessoas vivas
    if getattr(m, 'FEM', False):
        for a, b in [('Por que ele é um grande explorador', 'Por que ela é uma grande exploradora'), ('Why he is a great explorer', 'Why she is a great explorer'), ('Por qué es un gran explorador', 'Por qué es una gran exploradora'), ('c’est un grand explorateur', 'c’est une grande exploratrice')]:
            c = c.replace(a, b)
    fd = {'name': nome, 'slug': m.SLUG, 'resumo': d['resumo'], 'titulo-seo': d['titulo_seo'], 'descricao-seo': d['desc_seo'],
          'foto-principal': {'url': d['foto'], 'alt': d['retrato']['alt']},
          'icone-do-cabecalho': {'url': CDN + ICONES[m.ICONE], 'alt': None},
          'categorias': d['categorias'], 'categoria-principal': d['cat_id'], 'corpo': c,
          'paises': d['paises'], 'pais-principal': d['pais'], 'ordem': d['ordem'], 'publicado-em': '2026-12-13T16:00:00',
          'kicker-do-card': d['kicker'], 'atualizado-em': '2026-12-13T16:00:00.000Z'}
    json.dump(fd, open(f'{out}/{m.SLUG}-{lg}.json', 'w'), ensure_ascii=False)
    print(lg, len(fd['corpo']))
