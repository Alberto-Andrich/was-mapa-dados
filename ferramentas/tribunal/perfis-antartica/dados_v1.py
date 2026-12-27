"""Item 2 de OUTROS-LUGARES.md: Neste dia, Linha do tempo e Globo do tempo (27/12/2026).
Uso, na raiz:  python3 -B ferramentas/tribunal/perfis-antartica/dados_v1.py [mostrar|aplicar|desfazer]
Troca só os trechos, sem regravar o resto. No francês entra chave nova e a antiga fica (como na troca de John Davis).
Chave do francês = FNV-1a da frase em PORTUGUÊS: Neste dia usa unidades UTF-16; Linha do tempo usa bytes UTF-8.
Depois de aplicar ou desfazer, refazer o contexto do Neste dia (ver LEIA.md)."""
import json, os, sys
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..') + '/v1/'
ND, NF = 'neste-dia/neste-dia-dados.json', 'neste-dia/neste-dia-fr.json'
LD, LF, GT = 'linha-do-tempo/linha-do-tempo-detalhes.json', 'linha-do-tempo/linha-do-tempo-fr.json', 'globo-tempo/globo-tempo-dados.json'
F27 = [('A expedição russa de Bellingshausen e Lazarev se aproxima da costa e descobre o continente antártico.', 'A expedição russa de Bellingshausen e Lazarev se aproxima da costa e vê o gelo, talvez a primeira vista da Antártica.'),
 ('The Russian expedition of Bellingshausen and Lazarev approaches the coast and discovers the Antarctic continent.', 'The Russian expedition of Bellingshausen and Lazarev approaches the coast and sees the ice, perhaps the first sighting of Antarctica.'),
 ('La expedición rusa de Bellingshausen y Lazarev se acerca a la costa y descubre el continente antártico.', 'La expedición rusa de Bellingshausen y Lazarev se acerca a la costa y ve el hielo, quizá la primera vista de la Antártida.'),
 ('L’expédition russe de Bellingshausen et Lazarev s’approche de la côte et découvre le continent antarctique.', 'L’expédition russe de Bellingshausen et Lazarev s’approche de la côte et voit la glace, peut-être la première vue de l’Antarctique.')]
F30 = [('O britânico Edward Bransfield avista a península Trinity, ponta da Península Antártica, e reivindica a descoberta da Antártica.', 'O britânico Edward Bransfield avista a península Trinity, ponta da Península Antártica, e a põe no mapa.'),
 ('Briton Edward Bransfield sights the Trinity Peninsula, tip of the Antarctic Peninsula, and claims the discovery of Antarctica.', 'Briton Edward Bransfield sights the Trinity Peninsula, tip of the Antarctic Peninsula, and puts it on the chart.'),
 ('El británico Edward Bransfield avista la península Trinidad, extremo de la Península Antártica, y reclama el descubrimiento de la Antártida.', 'El británico Edward Bransfield avista la península Trinidad, extremo de la Península Antártica, y la pone en el mapa.'),
 ('Le Britannique Edward Bransfield aperçoit la péninsule Trinity, à la pointe de la péninsule Antarctique, et revendique la découverte de l’Antarctique.', 'Le Britannique Edward Bransfield aperçoit la péninsule Trinity, à la pointe de la péninsule Antarctique, et la porte sur la carte.')]
LONGOS = {
 'x-bellingshausen': [
  ('Em 28 de janeiro de 1820, os russos viram uma enorme barreira de gelo na costa', 'Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), os russos viram muito gelo na costa'),
  ('On 28 January 1820 the Russians saw a vast ice barrier off', 'On 27 January 1820 (the 28th, the date marked in Russia) the Russians saw a great deal of ice off'),
  ('El 28 de enero de 1820, los rusos vieron una enorme barrera de hielo frente', 'El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia), los rusos vieron mucho hielo frente'),
  ('Le 28 janvier 1820, les Russes virent une immense barrière de glace au large', 'Le 27 janvier 1820 (le 28, à la date que retient la Russie), les Russes virent beaucoup de glace au large')],
 'n48': [
  ('Em 28 de janeiro de 1820, avistaram uma imensa barreira de gelo, hoje identificada como parte do continente antártico.', 'Em 27 de janeiro de 1820 (28, na data comemorada na Rússia), avistaram um gelo que muitos historiadores identificam como a borda do continente antártico.'),
  ('On 28 January 1820 they sighted an immense ice barrier, now identified as part of the Antarctic continent.', 'On 27 January 1820 (the 28th, the date marked in Russia) they sighted ice that many historians identify as the edge of the Antarctic continent.'),
  ('El 28 de enero de 1820 avistaron una inmensa barrera de hielo, hoy identificada como parte del continente antártico.', 'El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia) avistaron un hielo que muchos historiadores identifican como el borde del continente antártico.'),
  ('Le 28 janvier 1820, ils aperçurent une immense barrière de glace, aujourd’hui identifiée comme faisant partie du continent antarctique.', 'Le 27 janvier 1820 (le 28, à la date que retient la Russie), ils aperçurent une glace que beaucoup d’historiens identifient comme le bord du continent antarctique.')],
 'n53': [
  ('Em 27 e 28 de janeiro, encontraram', 'Em 27 de janeiro (28, na data comemorada na Rússia), encontraram'),
  ('On 27 and 28 January they came', 'On 27 January (the 28th, the date marked in Russia) they came'),
  ('El 27 y 28 de enero encontraron', 'El 27 de enero (el 28, en la fecha que celebra Rusia) encontraron'),
  ('Les 27 et 28 janvier, ils rencontrèrent', 'Le 27 janvier (le 28, à la date que retient la Russie), ils rencontrèrent')]}
def fnv(b):
    h = 0x811c9dc5
    for c in b: h = ((h ^ c) * 16777619) & 0xffffffff
    return '%08x' % h
def u16(s): b = s.encode('utf-16-le'); return [b[i] | b[i + 1] << 8 for i in range(0, len(b), 2)]
def u8(s): return s.encode()
le = lambda p: open(R + p, encoding='utf-8', newline='').read()
j = lambda k, t: json.dumps(k) + ':' + json.dumps(t, ensure_ascii=False) + ','
PARES = {ND: F27[:3] + F30[:3], LD: F27[:3] + F30[:3] + [p for v in LONGOS.values() for p in v], GT: F27 + F30}
CHAVES = {NF: u16, LF: u8}
if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'mostrar'; assert modo in ('mostrar', 'aplicar', 'desfazer'); novos = {}
    for p, pares in PARES.items():
        s = le(p)
        for a, b in pares:
            if modo == 'desfazer': a, b = b, a
            assert s.count(a) == 1 and b not in s, (p, s.count(a), a); s = s.replace(a, b)
        novos[p] = s
    for p, un in CHAVES.items():
        s = le(p)
        for f in (F27, F30):
            ka, kb = fnv(un(f[0][0])), fnv(un(f[0][1])); velha, nova = j(ka, f[3][0]), j(kb, f[3][1])
            if modo == 'desfazer': assert s.count(nova) == 1; s = s.replace(nova, '')
            else: assert s.count(velha) == 1 and kb not in s, (p, ka, kb); s = s.replace(velha, nova + velha); print(p, 'francês', ka, '->', kb)
        novos[p] = s
    for p, s in novos.items(): json.loads(s)
    if modo != 'mostrar':
        for p, s in novos.items(): open(R + p, 'w', encoding='utf-8', newline='').write(s)
    print(modo, 'ok', len(novos), 'arquivos')
