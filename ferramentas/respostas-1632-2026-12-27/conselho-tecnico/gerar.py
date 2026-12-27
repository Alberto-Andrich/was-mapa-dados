"""Conselho Técnico em Quem somos: gera conselho-tecnico-1.0.0.js, LISTA.md e antes-e-agora. Fonte: bloco antigo da página (backup-webflow/institucionais-2026-12-26/quem-somos.json).
Rodar: python3 -B gerar.py . Para mudar um nome ou uma área: mexer em FORA, GRAFIA ou AREAS e gerar de novo (depois de publicado, com outro número de versão em VERSAO)."""
import json, os, re, base64, hashlib
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(A, '..', '..', '..')); VERSAO = '1.0.0'
FORA = {'Karina Oliani': 'saiu do site por decisão do Alberto (26/12)', 'Maximo Kausch': 'saiu do site por decisão do Alberto (26/12)', 'Max Fercondini': 'saiu do site por decisão do Alberto (26/12)',
        'Edson Vandeira': 'morreu em 2025, no Artesonraju, no Peru (CNN Brasil, Band, PetaPixel)'}
GRAFIA = {'Fredo Furtado': 'Fred Furtado', 'Baruc Vendito': 'Baruc Venditto', 'Tani Brotto': 'Tania Brotto', 'Sabrinha Paschoal': 'Sabrina Paschoal', 'Carol Schrappe': 'Carolina Schrappe', 'Marianna Menatto': 'Marianna Menato',
          'Ronaldo Alves': 'Ronaldo Alves do Nascimento', 'Ronaldo Alvez Nascimento': 'Ronaldo Alves do Nascimento', 'Junio Zamarioli': 'Junior Zamariolli', 'Alvanir "Jornada" Oliveira': 'Alvanir “Jornada” Oliveira', 'João Paulo "Johnny" Pavani': 'João Paulo “Johnny” Pavani'}
AREAS = {  # como está no bloco antigo -> pt, en, es, fr
 'Aeroespacial': ('Aeroespacial', 'Aerospace', 'Aeroespacial', 'Aérospatial'), 'Audiovisual': ('Audiovisual', 'Audiovisual', 'Audiovisual', 'Audiovisuel'), 'Base Jumping': ('Base jump', 'BASE jumping', 'Salto BASE', 'Base jump'),
 'Canoagem': ('Canoagem', 'Canoeing and kayaking', 'Piragüismo', 'Canoë-kayak'), 'Canionismo': ('Canionismo', 'Canyoning', 'Barranquismo', 'Canyoning'), 'Cicloturismo': ('Cicloturismo', 'Bicycle touring', 'Cicloturismo', 'Cyclotourisme'),
 'Clima': ('Clima', 'Climate', 'Clima', 'Climat'), 'Comunicação': ('Comunicação', 'Communications', 'Comunicación', 'Communication'), 'Editorial': ('Editorial', 'Editorial', 'Editorial', 'Éditorial'),
 'Escalada (rocha/indoor)': ('Escalada em rocha e indoor', 'Rock and indoor climbing', 'Escalada en roca e indoor', 'Escalade en falaise et en salle'), 'Espeleologia': ('Espeleologia', 'Caving', 'Espeleología', 'Spéléologie'), 'Expedições': ('Expedições', 'Expeditions', 'Expediciones', 'Expéditions'),
 'Fotografia e Cinematografia': ('Fotografia e cinematografia', 'Photography and cinematography', 'Fotografía y cinematografía', 'Photographie et image de film'), 'Inclusão': ('Inclusão', 'Inclusion', 'Inclusión', 'Inclusion'), 'Marketing': ('Marketing', 'Marketing', 'Marketing', 'Marketing'),
 'Medicina de Aventura': ('Medicina de aventura', 'Adventure medicine', 'Medicina de aventura', 'Médecine d’aventure'), 'Mergulho': ('Mergulho', 'Diving', 'Buceo', 'Plongée'), 'Montanhismo': ('Montanhismo', 'Mountaineering', 'Montañismo', 'Alpinisme'), 'Náutica': ('Náutica', 'Boating', 'Náutica', 'Nautisme'),
 'Paragliding': ('Parapente', 'Paragliding', 'Parapente', 'Parapente'), 'Paraquedismo': ('Paraquedismo', 'Skydiving', 'Paracaidismo', 'Parachutisme'), 'Rafting': ('Rafting', 'Rafting', 'Rafting', 'Rafting'), 'Rapel': ('Rapel', 'Abseiling', 'Rápel', 'Rappel'),
 'Resgate / SAR': ('Busca e resgate', 'Search and rescue', 'Búsqueda y rescate', 'Recherche et sauvetage'), 'Seguros': ('Seguros', 'Insurance', 'Seguros', 'Assurances'), 'SobrevivÊncia': ('Sobrevivência', 'Survival', 'Supervivencia', 'Survie'),
 'Sustentabilidade': ('Sustentabilidade', 'Sustainability', 'Sostenibilidad', 'Développement durable'), 'Trekking e Hiking': ('Trekking e caminhada', 'Trekking and hiking', 'Trekking y senderismo', 'Trek et randonnée'), 'Turismo': ('Turismo', 'Tourism', 'Turismo', 'Tourisme'), 'VELA': ('Vela', 'Sailing', 'Vela', 'Voile')}
ns = json.load(open(R + '/backup-webflow/institucionais-2026-12-26/quem-somos.json', encoding='utf-8'))[0]['result']['nodes']
i = next(k for k, n in enumerate(ns) if n['id'] == '52f15b72-fdef-5970-df6d-61369c2f176e'); area = None; L = []; fora = []; troca = []
for n in ns[i + 1:]:
    h = (n.get('text') or {}).get('html', '')
    if 'nomefuncao-nome' in h: area = re.sub('<[^>]+>', '', h)
    elif 'nomefuncao-funcao' in h:
        nomes = [x.strip() for x in re.sub(r'\s+', ' ', re.sub(r'<br[^>]*>', ' ', h).replace('<div class="pg-equipe-nomefuncao-funcao">', '').replace('</div>', '')).replace('&#39;', "'").split(',')]
        fica = []
        for x in nomes:
            if x in FORA: fora.append((area, x)); continue
            y = GRAFIA.get(x, x)
            if y != x: troca.append((area, x, y))
            if y not in fica: fica.append(y)
        assert fica, area; L.append((AREAS[area], [x.replace("'", '’') for x in fica]))
assert len(L) == len(AREAS) == 30
js = open(A + '/molde.js', encoding='utf-8').read().replace('__VERSAO__', VERSAO).replace('__DADOS__', json.dumps([[*a, ', '.join(n)] for a, n in L], ensure_ascii=False, separators=(',', ':')))
f = f'{A}/v1/site/conselho-tecnico-{VERSAO}.js'; os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(js)
sri = 'sha384-' + base64.b64encode(hashlib.sha384(js.encode()).digest()).decode()
pessoas = sorted({x for _, n in L for x in n})
md = ['# Conselho Técnico: quem apareceria', '', f'{len(L)} áreas, {len(pessoas)} pessoas. Fonte: o bloco antigo de Quem somos, na cópia de 26/12. **Não vem do CMS:** é texto escrito na própria página, e a coleção de equipe não guarda essas áreas.', '', '| Área | Quem |', '|---|---|'] + [f'| {a[0]} | {", ".join(n)} |' for a, n in L]
md += ['', '## Ficaram de fora', '', '| Nome | Área | Por quê |', '|---|---|---|'] + [f'| {x} | {a} | {FORA[x]} |' for a, x in fora] + ['', 'Max Fercondini não estava neste conselho.', '', '## Grafias trocadas', '', '| Área | Estava | Fica |', '|---|---|---|'] + [f'| {a} | {x} | {y} |' for a, x, y in troca]
open(A + '/LISTA.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n'); open(A + '/integrity.txt', 'w').write(sri + '\n'); print(len(L), 'áreas', len(pessoas), 'pessoas', len(js), 'bytes', sri); print(fora)
