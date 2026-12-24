"""Testes locais, sem rede: python3 ferramentas/creditos-was/testes.py"""
import html, json, os, re, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import creditos_was as P
from corpus import corpus
from regra import GRUPO, TOK, aplica
CORPUS = [(c, v, s, l) for _, _, _, l, c, v, s in corpus() if isinstance(v, str) and GRUPO.search(html.unescape(v))]

class Regra(unittest.TestCase):
    def muda(self, a, b, **k):
        n, _ = aplica(a, **k); self.assertEqual(n, b); self.assertEqual(aplica(n, **k)[0], b)  # segunda passada não muda nada
    def fica(self, a, classe, **k):
        n, x = aplica(a, **k); self.assertEqual(n, a); self.assertEqual([y['classe'] for y in x], [classe])
    def test_soma(self):
        for a, b in [('Foto: Alexandre Socci.', 'Foto: Alexandre Socci / WAS.'), ('Photo : Valter Patrial', 'Photo : Valter Patrial / WAS'),
            ('Photo&nbsp;: Roy&nbsp;Rudnick et Michelle Weiss.', 'Photo&nbsp;: Roy&nbsp;Rudnick et Michelle Weiss / WAS.'),
            ('Fotos: Roy Rudnick y Michelle Francine Weiss, 2016.', 'Fotos: Roy Rudnick y Michelle Francine Weiss / WAS, 2016.'),
            ('Photos: Roy Rudnick &amp; Michelle Weiss.', 'Photos: Roy Rudnick &amp; Michelle Weiss / WAS.'),
            ('Foto: <a href="/x">Ruver Bandeira</a>.', 'Foto: <a href="/x">Ruver Bandeira</a> / WAS.'),
            ('Svalbard, © Alexandre Socci (reportagem <em>O Salto</em>)', 'Svalbard, © Alexandre Socci / WAS (reportagem <em>O Salto</em>)'),
            ('Fotos: retrato, Fulano; galerias, Alberto Andrich; Brejões, filme', 'Fotos: retrato, Fulano; galerias, Alberto Andrich / WAS; Brejões, filme'),
            ('Foto: Arthur Simões.', 'Foto: Arthur Simões / WAS.'), ('Photo : Igor Bely.', 'Photo : Igor Bely / WAS.'),
            ('Photos: Alberto Andrich, Alexandre Socci and Igor Bely.', 'Photos: Alberto Andrich, Alexandre Socci and Igor Bely / WAS.'), ('Photo: Alberto Andrich, March 2013.', 'Photo: Alberto Andrich / WAS, March 2013.')]: self.muda(a, b)
        self.muda('Alexandre Socci', 'Alexandre Socci / WAS', cru=True)
    def test_nao_mexe(self):
        for a, c in [('Foto: Alexandre Socci/WAS.', 'ja-tem'), ('Foto: Alberto Andrich / WAS, 2013.', 'ja-tem'), ('Foto: Alberto Andrich / World Adventure Society.', 'ja-tem'),
            ('Foto: Alberto Andrich (acervo WAS).', 'ja-tem-outra-forma'), ('Foto: Alexandre Socci / Rota Polar.', 'outra-entidade'),
            ('Foto: arquivo de Alexandre Socci.', 'arquivo'), ('Photo : archives d’Alexandre Socci.', 'arquivo'), ('Photo: Alexandre Socci archive.', 'arquivo'),
            ('Foto: Alberto Andrich, CC BY-SA 4.0, via Wikimedia Commons', 'licenca'), ('Foto: Alberto Andrich e Beto Pandiani.', 'misto'), ('Foto: Beto Pandiani e Alberto Andrich.', 'misto'),
            ('Foto: Alberto Andrich, Max Fercondini.', 'misto'), ('Imagem: Sobre as Asas, 2015 (Alberto Andrich e Max Fercondini).', 'imagem'),
            ('Foto de Alexandre Socci no gelo', 'foto-de'), ('Galeria de fotos: Salar de Uyuni, por Alberto Andrich', 'texto'), ('Direção de fotografia: Alberto Andrich', 'texto'),
            ('Mundo por Terra, livro de Roy Rudnick e Michelle Weiss', 'texto'), ('A foto do navegador é de Alberto Andrich, da World Adventure Society.', 'texto'), ('Foto: Igor Bely / Rota Polar.', 'outra-entidade'), ('Foto: Igor Belly / Rota Polar.', 'outra-entidade'), ('Foto de Igor Bely no mastro', 'foto-de'),
            ('Fotos: Beto Pandiani, Alberto Andrich.', 'lista'), ('Créditos: Alberto Andrich', 'credito-generico')]:
            with self.subTest(a): self.fica(a, c)
        for a in ['Foto: Beto Pandiani.', 'Foto: Valter Patriani.', "<img alt='Foto: Alberto Andrich.'>", '<script type="application/ld+json">{"creditText":"Foto: Alberto Andrich"}</script>',
                  '<div data-mm=\'{"pt": "Foto: Alberto Andrich"}\'></div>']: self.assertEqual(aplica(a), (a, []))
    def test_opcoes(self):
        self.muda('Foto: Alberto Andrich/WAS, 2013.', 'Foto: Alberto Andrich / WAS, 2013.', padronizar=True)
        self.muda('Photo&nbsp;: Alberto Andrich / World Adventure Society.', 'Photo&nbsp;: Alberto Andrich / WAS.', padronizar=True)
        self.muda('Foto: Alexandre Socci / Rota Polar.', 'Foto: Alexandre Socci / WAS / Rota Polar.', outra=True)
        self.muda('Fotos: Igor Bely / Rota Polar; retrato', 'Fotos: Igor Bely / WAS / Rota Polar; retrato', outra=True)
    def test_nome_em_campo_fora(self):
        self.assertEqual(P.trata({'name': 'Foto: Alberto Andrich', 'autor-es': 'Roy Rudnick'}), ({}, []))

class Backups(unittest.TestCase):
    def test_corpos_reais(self):
        self.assertGreater(len(CORPUS), 50)
        for op in ({}, {'padronizar': True}, {'padronizar': True, 'outra': True}):
            for c, v, s, l in CORPUS:
                n, _ = P.trata({c: v}, **op)
                if not n: continue
                d = n[c]
                self.assertEqual([m.group(0) for m in TOK.finditer(v)], [m.group(0) for m in TOK.finditer(d)])  # nenhuma tag, atributo ou script mudou
                tira = lambda t: re.sub(r'\s*/\s*(?:WAS|World Adventure Society)\b', '', t)
                self.assertEqual(tira(v), tira(d))  # só entrou ou mudou a marca da WAS
                self.assertNotRegex(d, r'WAS\s*/\s*W(?:AS|orld)')
                self.assertEqual(P.trata({c: d}, **op)[0], {})

class ApiFalsa(unittest.TestCase):
    """Roda main() e desfazer() inteiros contra uma API de mentira, em pasta temporária."""
    def setUp(self):
        self.volta = os.getcwd(); self.tmp = tempfile.TemporaryDirectory(); os.chdir(self.tmp.name)
        self.db = {(i, l): {'slug': i, 'corpo': f'<p>Foto: {n}.</p>'} for i, n in (('um', 'Alexandre Socci'), ('dois', 'Beto Pandiani'), ('tres', 'Valter Patrial')) for l in 'pesf'}
        self.orig = json.dumps(self.db['um', 'p']); self.patches = 0; self.mexe = None
        self.api, self.sono, self.tok = P.api, P.time.sleep, P.TOK; P.api = self.falsa; P.time.sleep = lambda s: None
    def tearDown(self): P.api, P.time.sleep = self.api, self.sono; os.chdir(self.volta); self.tmp.cleanup()
    def falsa(self, m, c, corpo=None):
        if m == 'PATCH':
            for x in corpo['items']: self.patches += 1; self.db[x['id'], x['cmsLocaleId']].update(x['fieldData'])
            return {}
        if c.endswith('/collections'): return {'collections': [{'id': 'col', 'slug': 'teste'}]}
        if c.startswith('/sites/'): return {'locales': {'primary': {'cmsLocaleId': 'p', 'tag': 'pt'}, 'secondary': [{'cmsLocaleId': x, 'tag': x} for x in 'esf']}}
        l = re.search(r'cmsLocaleId=(\w)', c).group(1); u = re.search(r'/items/(\w+)', c)
        if u:
            if self.mexe == (u.group(1), l): self.db[self.mexe]['corpo'] = 'outra pessoa editou'
            return {'fieldData': dict(self.db[u.group(1), l])}
        return {'items': [{'id': i, 'fieldData': dict(f)} for (i, k), f in self.db.items() if k == l], 'pagination': {'total': 3}}
    def test_teste_nao_grava(self): P.main('teste'); self.assertEqual(self.patches, 0)
    def test_grava_e_desfaz(self):
        self.mexe = ('tres', 'f'); P.main('gravar'); self.assertEqual(self.patches, 7)  # 8 trocas, 1 pulada porque mudou no meio
        self.assertEqual(self.db['um', 'e']['corpo'], '<p>Foto: Alexandre Socci / WAS.</p>'); self.assertEqual(self.db['dois', 'p']['corpo'], '<p>Foto: Beto Pandiani.</p>')
        self.assertEqual(self.db['tres', 'f']['corpo'], 'outra pessoa editou')
        pasta = 'backup-webflow/' + os.listdir('backup-webflow')[0]; P.desfazer(pasta)
        self.assertEqual(json.dumps(self.db['um', 'p']), self.orig); self.assertEqual(self.db['tres', 'f']['corpo'], 'outra pessoa editou')
    def test_limite(self): os.environ['LIMITE'] = '2'; self.addCleanup(os.environ.pop, 'LIMITE'); P.main('gravar'); self.assertEqual(self.patches, 2)

if __name__ == '__main__': unittest.main()
