"""Monta os payloads (JSON) de criação dos 5 perfis do lote A1. Uso: python3 payload_a1.py <slug>
Grava backup-webflow/exploradores-lote-a1-2026-12-13/payload/<slug>-<lang>.json"""
import sys, json, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../fotos-leves')
import gerar_a1, commons
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'
MOD = {'james-weddell': 'conteudo_weddell', 'theodore-roosevelt': 'conteudo_roosevelt', 'aime-bonpland': 'conteudo_bonpland', 'hjalmar-johansen': 'conteudo_johansen', 'buzz-aldrin': 'conteudo_aldrin'}
ICO = {'polos': '6b0c68cd15bd64a9b38aa962_perereca-polo.svg', 'ciencia': '6b0c68c0a39f7805db17b4cf_perereca-descobertas.svg', 'sertao': '6b0c68ceff37db6a7e595099_perereca-trekking.svg', 'espaco': '6b0c68c773543227ac4408ca_perereca-globo.svg'}
LUG = {'theodore-roosevelt': ['6b097e9384c76d636ba9f2bc', '6b085446f3f3bb23434f38e3']}
slug = sys.argv[1]
c = importlib.import_module(MOD[slug]); D = c.D
# 13/12: fotos enviadas como assets do Webflow (baixadas do Commons pelo navegador e postadas no S3 do Webflow)
CDN = 'https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/'
A = {'james-weddell': ('6b1ee1c476a03819d8efd5f8_explorador-james-weddell-retrato.png', '6b1ee1c4db3722ec28001f60_explorador-james-weddell-antarctic-sound.jpg'),
     'theodore-roosevelt': ('6b1ee1c4db3722ec28001f6e_explorador-theodore-roosevelt-retrato.jpg', '6b1ee1c4cda118aa07faa5f4_explorador-theodore-roosevelt-rondon-1914.jpg'),
     'aime-bonpland': ('6b1ee1c5d1657cd473ed920c_explorador-aime-bonpland-retrato.jpg', '6b1ee1c576a03819d8efd64b_explorador-aime-bonpland-chimborazo.jpg'),
     'hjalmar-johansen': ('6b1ee1c5884bd409ec94ad34_explorador-hjalmar-johansen-retrato.jpg', '6b1ee1c5c386f50ff53ddc0b_explorador-hjalmar-johansen-trenos-1896.jpg'),
     'buzz-aldrin': ('6b1ee1c54c22920a9afbb2f2_explorador-buzz-aldrin-lua.jpg', '6b1ee1c54c22920a9afbb300_explorador-buzz-aldrin-bandeira.jpg')}
ret, sec = CDN + A[slug][0], CDN + A[slug][1]
fp = {'fileId': A[slug][0].split('_')[0], 'url': ret}
imgs = {'retrato': ret, 'secao': sec, 'foto_principal': fp, 'mapa': {l: f'{W}exploradores/mapas/{slug}-{l}.svg' for l in ('pt', 'en', 'es', 'fr')}}
out = gerar_a1.monta(D, imgs, LUG.get(slug, ()))
ic = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {'url': 'https://s3.amazonaws.com/webflow-prod-assets/5c8fb586e1e6032286bcf1ef/' + ICO[D['cat']]}
for fd in out.values(): fd['icone-do-cabecalho'] = ic
d = os.path.dirname(os.path.abspath(__file__)) + '/../../../backup-webflow/exploradores-lote-a1-2026-12-13/payload/'
for l, fd in out.items():
    json.dump(fd, open(f'{d}{slug}-{l}.json', 'w'), ensure_ascii=False)
print(ret, sec)
