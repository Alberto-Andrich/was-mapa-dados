"""Junta a escolha feita à mão com os dados do Commons e grava o arquivo que gerar_fotos.py lê (25/12/2026). Sem rede.
Uso: python3 montar.py 02 escolha.json saida.json
escolha.json (feito por quem OLHOU as folhas): {"slug": [{"n": 5, "foco": [0.5, 0.5], "alt": {"pt": "", "en": "", "es": "", "fr": ""}, "motivo": ""}]}
  n = número na folha; foco = ponto que não pode sair do corte (0 a 1). Sem "alt", vale o rascunho de candidatas.json, se a foto estiver lá.
Título, autor, licença e medidas vêm sempre de resultados/lote-NN.json, nunca da escolha.
Só grava se tudo estiver certo: 4 a 6 fotos novas por guia, 4 línguas, licença livre, sem foto repetida."""
import json, os, re, sys
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); G = os.path.dirname(D); J = lambda p: json.load(open(p, encoding='utf-8'))
LIC = re.compile(r'^(public domain|pd([ -].*)?|cc0( 1\.0)?|cc[ -]by([ -]sa)?([ -][0-9.,-]+( [a-z]{2,3})?)?)$', re.I)
CAMPOS = ('t', 'autor', 'lic', 'lic_url', 'w', 'h', 'n')
def main(lote, escolha, saida, minimo=4, maximo=6):
    R = J(os.path.join(G, 'resultados', f'lote-{lote}.json')); E = J(escolha); O = {}; erro = []; aviso = []; ja = {}
    rasc = {x['t']: x['alt'] for l in J(os.path.join(D, 'candidatas.json'))['guias'].values() for x in l}
    for s, l in E.items():
        if s not in R: erro.append(f'{s}: não está em resultados/lote-{lote}.json'); continue
        por = {x['n']: x for x in R[s]['fotos']}; O[s] = []
        if not minimo <= len(l) <= maximo: erro.append(f'{s}: {len(l)} fotos (o certo é de {minimo} a {maximo})')
        for z in l:
            q = f"{s} {z.get('n')}"; x = por.get(z.get('n'))
            if not x: erro.append(q + ': número não existe na folha'); continue
            alt = z.get('alt') or rasc.get(x['t']) or {}; f = z.get('foco') or []
            if not z.get('alt') and alt: aviso.append(q + ': alt do rascunho, confirmar com a foto: ' + alt['pt'])
            if any(not (alt.get(k) or '').strip() for k in ('pt', 'en', 'es', 'fr')): erro.append(q + ': falta alt em alguma língua')
            if any('\u2014' in v for v in alt.values()): erro.append(q + ': travessão longo no alt')
            if len(f) != 2 or not all(0 <= v <= 1 for v in f): erro.append(q + ': foco tem de ser [x, y] entre 0 e 1')
            if not LIC.match(x['lic'].strip()): erro.append(q + ': licença não aceita: ' + x['lic'])
            if x['lic'].upper().startswith('CC BY') and not x.get('lic_url'): erro.append(q + ': licença CC sem endereço')
            if not (x.get('autor') or '').strip(): erro.append(q + ': sem autor')
            elif len(x['autor']) > 60 or re.search(r'https?:|\btalk\b|please|this photo', x['autor'], re.I): aviso.append(q + ': ver autores.json, autor: ' + x['autor'])
            if x.get('restricoes'): aviso.append(q + ': restrição no Commons: ' + x['restricoes'])
            if x['t'] in ja: erro.append(f"{q}: foto repetida ({ja[x['t']]})")
            ja[x['t']] = q; O[s].append({**{c: x.get(c) for c in CAMPOS}, 'foco': f, 'alt': alt, 'motivo': z.get('motivo', '')})
    for a in aviso: print('ver:', a)
    if erro: raise SystemExit('NADA GRAVADO:\n' + '\n'.join(erro))
    json.dump(O, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f'{sum(map(len, O.values()))} fotos em {len(O)} guias -> {saida}')
if __name__ == '__main__':
    if len(sys.argv) != 4: raise SystemExit(__doc__)
    main(*sys.argv[1:4])
