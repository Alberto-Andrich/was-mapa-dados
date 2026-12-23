#!/usr/bin/env python3
"""Junta ferramentas/destinos/conta2/emergencia/*.json num só paises.json (Resgate e emergência, 23/12/2026).

Uso:  python3 junta.py [pasta de entrada] [arquivo de saída]
Entrada: {"br": {...}}, {"paises": {"br": {...}}} ou lista de objetos com "iso".
Campos: policia, ambulancia, bombeiros, geral, resgate_montanha, resgate_mar (texto, dois números com ' / ', lista ou null),
obs ({pt,en,es,fr} ou null), fontes (endereços ou {nome,url}), conferido (AAAA-MM-DD).
Os nomes nas 4 línguas vêm de v1/alerta/paises.json (CLDR); v1/burocracia só tem o nome em inglês.
Entrada com erro não é gravada, e o script termina com código 1. Nada é corrigido nem deduzido aqui.
"""
import datetime, json, re, sys
from pathlib import Path
from urllib.parse import unquote, urlparse

AQUI = Path(__file__).resolve().parent
REPO = AQUI.parents[2]
NUMEROS = ['policia', 'ambulancia', 'bombeiros', 'geral', 'resgate_montanha', 'resgate_mar']
LINGUAS = ['pt', 'en', 'es', 'fr']
CERTO = re.compile(r'[+*]?\d[\d *]*')


def sem_repetir(pares):
    d = {}
    for k, v in pares:
        if k in d:
            raise ValueError(f'chave repetida: {k}')
        d[k] = v
    return d


def confere(c, hoje):
    """Devolve (registro limpo, erros, avisos)."""
    erros, avisos, r = [], [], {}
    for campo in NUMEROS:
        if campo not in c:
            avisos.append(f'{campo} não veio: fica null')
        v = c.get(campo)
        if v is None:
            r[campo] = None
            continue
        if isinstance(v, str) and ' / ' in v:  # a conta 2 separa dois números com ' / '; a ordem fica
            v = v.split(' / ')
        lista = v if isinstance(v, list) else [v]
        for n in lista:
            if not isinstance(n, str) or not CERTO.fullmatch(n.strip()) or len(re.sub(r'\D', '', n)) < 2:
                erros.append(f'{campo}: número inválido {n!r} (só dígitos, espaço, + ou *; vários números vão em lista ou separados por espaço, barra, espaço)')
        if not lista:
            erros.append(f'{campo}: lista vazia (use null)')
        r[campo] = [n.strip() if isinstance(n, str) else n for n in lista] if isinstance(v, list) else (v.strip() if isinstance(v, str) else v)
    obs = c.get('obs')
    if isinstance(obs, dict) and not any(obs.get(g) for g in LINGUAS):
        obs = None  # as 4 línguas vazias: sem observação
    if obs is not None:
        falta = LINGUAS if not isinstance(obs, dict) else [g for g in LINGUAS if not isinstance(obs.get(g), str) or not obs[g].strip()]
        if falta:
            erros.append('obs sem ' + ', '.join(falta))
    r['obs'] = {g: obs[g].strip() for g in LINGUAS} if obs is not None and not falta else None
    r['fontes'] = []
    fontes = c.get('fontes') or []
    for f in fontes if isinstance(fontes, list) else [fontes]:
        url = f.get('url') if isinstance(f, dict) else f
        p = urlparse(url) if isinstance(url, str) else None
        if not p or p.scheme not in ('http', 'https') or '.' not in p.netloc:
            erros.append(f'fonte inválida: {f!r}')
            continue
        nome = f.get('nome') if isinstance(f, dict) else None
        r['fontes'].append({'nome': nome or re.sub(r'^www\.', '', p.netloc), 'url': url})
    # mesmo site em mais de uma fonte: o nome ganha o fim do endereço, para distinguir
    sites = [f['nome'] for f in r['fontes']]
    for f in r['fontes']:
        fim = [x for x in urlparse(f['url']).path.split('/') if x]
        if sites.count(f['nome']) > 1 and fim:
            f['nome'] += ': ' + unquote(fim[-1])[:40]
    if not r['fontes']:
        erros.append('sem fonte')
    try:
        d = datetime.date.fromisoformat(c.get('conferido'))
        if d > hoje:
            erros.append(f'conferido no futuro: {d}')
        r['conferido'] = d.isoformat()
    except (TypeError, ValueError):
        erros.append(f'conferido inválido: {c.get("conferido")!r}')
    sobra = set(c) - set(NUMEROS) - {'obs', 'fontes', 'conferido', 'iso', 'nome', 'pais'}
    if sobra:
        avisos.append('campos ignorados: ' + ', '.join(sorted(sobra)))
    return r, erros, avisos


def main():
    entrada = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / 'ferramentas/destinos/conta2/emergencia'
    saida = Path(sys.argv[2]) if len(sys.argv) > 2 else AQUI / 'paises.json'
    arquivos = sorted(entrada.glob('*.json'))
    if not arquivos:
        print(f'Nenhum arquivo em {entrada}. Nada foi gravado.')
        return 2
    nomes = {k: v['n'] for k, v in json.loads((REPO / 'v1/alerta/paises.json').read_text(encoding='utf-8'))['p'].items()}
    hoje = datetime.date.today()
    paises, origem, ruins = {}, {}, {}
    for arq in arquivos:
        try:
            d = json.loads(arq.read_text(encoding='utf-8'), object_pairs_hook=sem_repetir)
        except ValueError as e:
            ruins[arq.name] = [f'arquivo não lido: {e}']
            continue
        d = d.get('paises', d) if isinstance(d, dict) else d
        itens = d.items() if isinstance(d, dict) else [(c.get('iso') if isinstance(c, dict) else None, c) for c in d]
        for cod, c in itens:
            if not isinstance(c, dict):
                if isinstance(d, dict) and len(str(cod)) != 2:
                    print(f'aviso {arq.name}: "{cod}" não é país, ignorado')
                else:
                    ruins[f'{arq.name}: {cod}'] = ['registro inválido']
                continue
            k = str(cod or '').strip().lower()
            if k not in nomes:
                ruins[f'{arq.name}: {cod}'] = ['código ISO desconhecido']
                continue
            r, erros, avisos = confere(c, hoje)
            for a in avisos:
                print(f'aviso {arq.name}: {k}: {a}')
            if k in origem:
                erros.append(f'país repetido (já veio de {origem[k]}): resolver à mão')
                paises.pop(k, None)
            origem.setdefault(k, arq.name)
            if erros:
                ruins[f'{arq.name}: {k}'] = erros
                continue
            paises[k] = {'nome': dict(zip(LINGUAS, nomes[k])), **r}
    for onde, erros in ruins.items():
        print(f'RECUSADO {onde}: ' + '; '.join(erros))
    if paises:
        fora = {'v': 1, 'gerado': hoje.isoformat(), 'paises': dict(sorted(paises.items()))}
        saida.write_text(json.dumps(fora, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    print(f'{len(paises)} países gravados em {saida}' if paises else 'Nenhum país válido. Nada foi gravado.')
    print(f'{len(ruins)} recusados')
    return 1 if ruins else 0


if __name__ == '__main__':
    sys.exit(main())
