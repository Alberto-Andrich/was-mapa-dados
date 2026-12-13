"""Monta o fieldData das 4 línguas de um perfil. Uso: python3 montar.py wilson
Grava backup-webflow/exploradores-lote-a3-2026-12-13/<slug>-<lg>.json"""
import sys, json, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
from gerar_a3 import corpo
m = importlib.import_module(sys.argv[1])
out = os.path.join(os.path.dirname(__file__), '../../../backup-webflow/exploradores-lote-a3-2026-12-13')
os.makedirs(out, exist_ok=True)
for lg, d in m.D.items():
    nome = d.get('nome', m.NOME)
    fd = {
        'name': nome, 'slug': m.SLUG, 'resumo': d['resumo'], 'titulo-seo': d['titulo_seo'], 'descricao-seo': d['desc_seo'],
        'foto-principal': {'url': d['foto'], 'alt': d['retrato']['alt']},
        'categorias': d['categorias'], 'categoria-principal': d['cat_id'], 'corpo': corpo(nome, d, lg, m.SLUG),
        'paises': d['paises'], 'pais-principal': d['pais'], 'ordem': d['ordem'], 'publicado-em': '2026-12-13T15:00:00',
        'kicker-do-card': d['kicker'], 'atualizado-em': '2026-12-13T12:00:00.000Z',
    }
    json.dump(fd, open(f'{out}/{m.SLUG}-{lg}.json', 'w'), ensure_ascii=False)
    print(lg, len(fd['corpo']))
