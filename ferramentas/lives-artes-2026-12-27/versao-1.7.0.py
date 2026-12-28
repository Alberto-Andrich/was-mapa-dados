"""28/12/2026: versão 1.7.0. Regra do Alberto (14h13): só fica no portal a conversa que tem CAPA CORRETA E VÍDEO. As outras saem até acharmos o material (lista no FORA-DA-PAGINA.md; dados inteiros em v1/lives/lives-1.6.1.json).
Entra a arte de 14/5 (Montanhismo com criança), autorizada por ele às 14h14. Para devolver uma conversa: tirar o id de CORTADAS ou dar arte (r=1) e vídeo (p), e gerar versão nova.
Uso: python3 -B versao-1.7.0.py PASTA (com 2020-05-14-fernando-barros.png)."""
import json, os, re, subprocess, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(A + '/../../v1/lives') + '/'; S = os.path.abspath(A + '/../../v1/leves-h/lives') + '/'
VER = '1.7.0'; N = '\u00a0'
CORTADAS = set("2020-06-30-patiantuness 2020-06-30-pehauck 2020-07-02-mnandamay 2020-07-04-millenapitanguy 2020-07-07-danisilvest 2020-07-07-thomaz 2020-07-08-marcelo 2020-07-09-humbertocostagn02 2020-07-09-jeanouriques 2020-07-09-lukssato 2020-07-10-clubetrekking 2020-07-16-giulianotoniolo 2020-08-05-aretha-duarte 2020-08-07-danielmfpinheiro 2020-04-30-valter-patrial".split())
d = json.load(open(V + 'lives-1.6.1.json', encoding='utf8')); L = {l['id']: l for l in d['lives']}
i = '2020-05-14-fernando-barros'; x = L[i]; x['r'] = 1; x['i'] = i + '-post'; x['c'] = ['fbarros', 'mtenorio']; x['t'] = dict(pt='Montanhismo com criança', en='Mountaineering with a child', es='Montañismo con niños', fr='La montagne avec un enfant')
im = Image.open(os.path.join(sys.argv[1], i + '.png')).convert('RGB'); assert im.size == (1200, 1500)
for w in (640, 320): im.resize((w, w * 5 // 4), Image.LANCZOS).save(f'{S}{i}-post-{w}.webp', 'WEBP', quality=82, method=6)
fica = lambda l: l.get('r') == 1 and l['p'] and l['id'] not in CORTADAS
fora = [l for l in d['lives'] if not fica(l)]; d['lives'] = [l for l in d['lives'] if fica(l)]; n = len(d['lives'])
usa = {c for l in d['lives'] for c in l['c']}; d['pessoas'] = {k: v for k, v in d['pessoas'].items() if k in usa}
cats = {l['k'] for l in d['lives']}
open(V + f'lives-{VER}.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
open(V + f'lives-{VER}.js', 'w', encoding='utf8').write(open(V + 'lives-1.6.1.js', encoding='utf8').read().replace('1.6.1', VER))
no = "const J=require(process.argv[1]),D=JSON.parse(require('fs').readFileSync(process.argv[2]));console.log(JSON.stringify(Object.fromEntries(['pt','en','es','fr'].map(l=>[l,J.ordena(D.lives.map((v,i)=>Object.assign(v,{o:i})),'v').slice(0,12).map((v,i)=>[J.cartao(v,D,l,i),J.titulo(v,D,l),v.id])]))))"
C = json.loads(subprocess.run(['node', '-e', no, V + f'lives-{VER}.js', V + f'lives-{VER}.json'], capture_output=True, text=True, check=True).stdout)
ABRE = {
 'pt': [(r'Aqui estão as gravações que reunimos até agora\..*?</p>', 'Aqui estão as que já têm a gravação e a arte prontas. As outras entram aos poucos.</p>'), (r'\+120 conversas', '+40 conversas')],
 'en': [(r'These are the recordings we have gathered so far\..*?</p>', 'Here are the ones whose recording and artwork are ready. The others will be added over time.</p>'), (r'\+120 conversations', '+40 conversations')],
 'es': [(r'Aquí están las grabaciones que hemos reunido hasta ahora\..*?</p>', 'Aquí están las que ya tienen la grabación y el arte listos. Las demás se irán sumando.</p>'), (r'\+120 conversaciones', '+40 conversaciones')],
 'fr': [(r'Voici les enregistrements réunis jusqu’ici\..*?</p>', 'Voici celles dont l’enregistrement et le visuel sont prêts. Les autres arriveront peu à peu.</p>'), (r'\+120 conversations', '+40 conversations')]}
for l in ('pt', 'en', 'es', 'fr'):
    t = open(f'{V}pagina-1.6.1-{l}.js', encoding='utf8').read().replace('lives-1.6.1.js', f'lives-{VER}.js')
    a = t.index('m.insertAdjacentHTML("beforebegin",') + len('m.insertAdjacentHTML("beforebegin",'); h, fim = json.JSONDecoder().raw_decode(t[a:])
    for p, r in ABRE[l]: h, k = re.subn(p, r.replace('\\', '\\\\'), h, count=1, flags=re.S); assert k == 1, (l, p)
    h, k = re.subn(r'(<ul class="wlv-lista">).*?(</ul>)', lambda m: m.group(1) + '\n' + '\n'.join(c[0] for c in C[l]) + '\n' + m.group(2), h, count=1, flags=re.S); assert k == 1
    for c in ('montanha', 'mar', 'bici', 'trilha', 'natureza', 'inclusao', 'frio', 'outros'):
        if c not in cats: h = re.sub(rf'<option value="{c}">.*?</option>', '', h)
    j = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S); o = json.loads(j.group(1)); e = o.get('mainEntity', o)
    base = e['itemListElement'][0]['url'].split('#')[0]; e['numberOfItems'] = n
    e['itemListElement'] = [{'@type': 'ListItem', 'position': q + 1, 'name': c[1], 'url': base + '#' + c[2]} for q, c in enumerate(C[l])]
    s_ = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    for a_, b_ in (('mais de 120 conversas de aventura de 2020', 'conversas de aventura de 2020'), ('over 120 adventure conversations from 2020', 'adventure conversations from 2020'), ('más de 120 conversaciones de aventura de 2020', 'conversaciones de aventura de 2020'), ('plus de 120 conversations d’aventure de 2020', 'conversations d’aventure de 2020')): s_ = s_.replace(a_, b_)
    assert '120' not in s_, l
    h = h.replace(j.group(1), s_)
    open(f'{V}pagina-{VER}-{l}.js', 'w', encoding='utf8').write(t[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + t[a + fim:])
def falta(l):
    f = []
    if not l.get('r'): f.append('capa')
    elif l['r'] == 2: f.append('capa (hoje é o quadro do vídeo)')
    elif l['id'] in CORTADAS: f.append('capa em formato de post (a que temos é vertical ou cortada)')
    if not l['p']: f.append('vídeo' + (' (há gravação guardada)' if l.get('z') else ''))
    return f
nome = lambda l: ', '.join(q if isinstance(q, str) else q['pt'] for c in l['c'] for q in json.load(open(V + 'lives-1.6.1.json', encoding='utf8'))['pessoas'][c]['n'])
fora.sort(key=lambda l: l['d'])
open(A + '/FORA-DA-PAGINA.md', 'w', encoding='utf8').write(f'# Lives fora do portal até acharmos o material ({len(fora)})\nRegra de 28/12/2026, 14h13: só entra com capa correta e vídeo. No ar: {n}.\n\n| Data | Conversa | Falta |\n|---|---|---|\n' + ''.join(f"| {l['d']} | {(l['t']['pt'] + ', com ' if l.get('t') else '') + nome(l)} | {'; '.join(falta(l))} |\n" for l in fora))
json.dump([{'id': l['id'], 'd': l['d'], 't': l['t']['pt'] if l.get('t') else '', 'n': nome(l), 'falta': falta(l), 'p': l['p'], 'a': d['anfitrioes'].get(l.get('a'), ''), 'r': l.get('r', 0), 'im': (l.get('i') or l['id']) if l.get('r') else ''} for l in fora], open('/home/claude/w80/lives-fora.json', 'w', encoding='utf8'), ensure_ascii=False)
print('no ar', n, 'fora', len(fora), 'categorias', cats)
